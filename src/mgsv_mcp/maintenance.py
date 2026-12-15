"""Bounded polling and reversible, data-only maintenance of the documentation index."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sqlite3
import subprocess
import tempfile
import time
from contextlib import closing, contextmanager
from contextvars import ContextVar
from datetime import datetime, timedelta, timezone
from pathlib import Path, PurePosixPath
from types import SimpleNamespace
from urllib.parse import quote, unquote, urlsplit

from . import knowledge, remote, repository_documents, supplements
from .config import Config

WIKI = "mgsv-wiki"
WIKI_REPO = "mgsvmoddingwiki/mgsvmoddingwiki.github.io"
FOXRE = "repo:wannabecoderluc/foxre-wiki"
BATCH = 2
_DEADLINE = ContextVar("maintenance_deadline", default=None)
CORE_TTL = timedelta(days=3)
ROTATION_TTL = timedelta(days=30)
GENERATED = ("assets.json", "catalog.json", "wiki.sqlite3")
SHA = re.compile(r"[0-9a-f]{40}")


def _budget():
    deadline = _DEADLINE.get()
    if deadline is not None and time.monotonic() >= deadline:
        raise TimeoutError("Documentation request budget reached. Retry the failed source later.")


def _now():
    return datetime.now(timezone.utc)


def _private(config):
    return config.data / "maintenance"


def _state(config):
    path = _private(config) / "state.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _save(config, state):
    supplements.restore_file(_private(config) / "state.json", json.dumps(state, indent=2).encode())


@contextmanager
def _process_lock():
    if not knowledge._sync_lock.acquire(blocking=False):
        raise RuntimeError("Documentation maintenance is already running.")
    try:
        yield
    finally:
        knowledge._sync_lock.release()


@contextmanager
def writer(config, *, recover=False):
    """Serialize manual refresh, reindex and scheduled runs, even across processes."""
    folder = _private(config)
    folder.mkdir(parents=True, exist_ok=True)
    with _process_lock(), (folder / "writer.lock").open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise RuntimeError("Documentation maintenance is already running.") from exc
        if not recover and (folder / "pending.sqlite3").exists():
            raise RuntimeError("Interrupted publication. Inspect status and run rollback.")
        yield


def _head(repo):
    _budget()
    # Resolve HEAD once. Do not check out, import, source or run repository files.
    if not re.fullmatch(supplements.REPO_PATTERN, repo) or {".", ".."} & set(repo.split("/")):
        raise ValueError("Expected a GitHub repository.")
    try:
        result = subprocess.run(
            ["git", "-c", "credential.helper=", "-c", "credential.interactive=false",
             "-c", "http.followRedirects=false", "ls-remote", "--exit-code",
             "https://github.com/" + repo + ".git", "HEAD"],
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, timeout=20, capture_output=True)
    except (OSError, subprocess.TimeoutExpired):
        result = None
    if result is not None and not result.returncode:
        match = re.fullmatch(rb"([a-f0-9]{40})\s+HEAD", result.stdout.strip())
        if not match:
            raise ValueError("Invalid GitHub HEAD.")
        return match.group(1).decode()
    # Some environments allow HTTPS API traffic but block Git's smart protocol.
    _budget()
    commits = supplements.api(f"/repos/{repo}/commits?per_page=1")
    if not isinstance(commits, list) or len(commits) != 1 or not SHA.fullmatch(commits[0].get("sha", "")):
        raise ValueError("Invalid GitHub API commit.")
    return commits[0]["sha"]


def _tree(repo, revision):
    _budget()
    tree = supplements.api(f"/repos/{repo}/git/trees/{revision}?recursive=1")
    if tree.get("truncated") is not False or not isinstance(tree.get("tree"), list):
        raise ValueError("Incomplete tree. Retained previous documentation.")
    entries = {entry["path"]: entry for entry in tree["tree"]}
    if len(entries) != len(tree["tree"]):
        raise ValueError("Duplicate Git tree entry.")
    return tree, entries


def _git_id(raw):
    return hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()


def _validate(entry, limit):
    repository_documents.relative_path(entry["path"])
    if (entry.get("type") != "blob" or entry.get("mode") not in {"100644", "100755"}
            or type(entry.get("size")) is not int or not 0 <= entry["size"] <= limit
            or not SHA.fullmatch(entry.get("sha", ""))):
        raise ValueError("Invalid or oversized documentation blob: " + entry["path"])


def _verify(entry, raw):
    if _git_id(raw) != entry["sha"] or len(raw) != entry["size"] or b"\0" in raw:
        raise ValueError("Invalid documentation bytes: " + entry["path"])
    return raw.decode("utf-8")


def _download(repo, revision, entry):
    _budget()
    path = quote(entry["path"], safe="/")
    url = f"https://raw.githubusercontent.com/{repo}/{revision}/{path}"
    # Only this known wiki attachment exceeds the ordinary 2 MB document bound.
    if repo == WIKI_REPO and entry["path"] == "assets/Export_Symbols/Tpp_edb_win64.xml":
        return remote.request(url, maximum=4_000_000)
    return remote.request(url)


def _bootstrap(config, selected):
    """Reuse regular blobs from the original sparse checkout without updating it."""
    if not (config.upstream / ".git").exists():
        return {}
    ids = sorted({e["sha"] for e in selected})
    process = subprocess.run(
        ["git", "-C", str(config.upstream), "cat-file", "--batch"],
        input=("\n".join(ids) + "\n").encode(), timeout=75, capture_output=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_NO_REPLACE_OBJECTS": "1"},
        check=True)
    data = process.stdout
    results, offset = {}, 0
    for oid in ids:
        end = data.index(b"\n", offset)
        header = data[offset:end].decode().split()
        offset = end + 1
        if header == [oid, "missing"]:
            continue
        if header[:2] != [oid, "blob"]:
            raise ValueError("Unexpected local Git object.")
        size = int(header[2])
        results[oid] = data[offset:offset + size]
        offset += size + 1
    return results


def load_wiki(path):
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not SHA.fullmatch(payload["revision"]) or payload["ids"].keys() != payload["files"].keys():
        raise ValueError("Incomplete wiki snapshot.")
    for name, content in payload["files"].items():
        if _git_id(content.encode()) != payload["ids"][name]:
            raise ValueError("Damaged wiki snapshot: " + name)
    return payload


def _wiki(config, revision):
    _, entries = _tree(WIKI_REPO, revision)
    assets, selected = [], []
    for path, entry in sorted(entries.items()):
        suffix = PurePosixPath(path).suffix.lower()
        if path.startswith("assets/") and entry["type"] == "blob" and not path.endswith(".gitkeep"):
            assets.append(path)
        if (path == "README.md" or path.startswith("wiki/") and suffix in {".md", ".txt"}
                or path.startswith("assets/") and suffix in knowledge.TEXT_ASSETS):
            _validate(entry, 4_000_000 if path == "assets/Export_Symbols/Tpp_edb_win64.xml" else 2_000_000)
            selected.append(entry)
    if (not any(e["path"].startswith("wiki/") for e in selected) or len(selected) > 5000
            or sum(e["size"] for e in selected) > 40_000_000):
        raise ValueError("Wiki tree is empty or too large for automatic maintenance.")
    path = config.data / "wiki-source.json"
    if path.exists():
        old = load_wiki(path)
        reuse = {old["ids"][p]: text.encode() for p, text in old["files"].items()}
    else:
        reuse = _bootstrap(config, selected)
    missing = {e["sha"] for e in selected} - reuse.keys()
    if len(missing) > 128:
        raise ValueError("More than 128 new wiki blobs. Review the change and bootstrap a fresh checkout.")
    files, ids = {}, {}
    for entry in selected:
        oid, name = entry["sha"], entry["path"]
        if oid not in reuse:
            reuse[oid] = _download(WIKI_REPO, revision, entry)
        files[name] = _verify(entry, reuse[oid])
        ids[name] = oid
    return {"revision": revision, "files": files, "ids": ids, "assets": assets}, len(missing)


def _repository(item, revision, previous):
    """Import only publisher documentation and explicit paths from the local registry."""
    repo = item["repository"]
    tree, entries = _tree(repo, revision)
    old = {doc["path"]: doc["body"].encode() for doc in previous.get("documents", [])}
    reads = 0

    def blob(path):
        nonlocal reads
        entry = entries[path]
        raw = old.get(path)
        if raw is None or _git_id(raw) != entry["sha"]:
            if reads >= 128:
                raise ValueError("Excessive upstream changes. Review this source manually.")
            raw = _download(repo, revision, entry)
            reads += 1
        return raw

    readmes = sorted(p for p in entries if re.fullmatch(r"readme(?:\.(?:md|rst|txt|markdown))?", p, re.I))
    explicit = ([readmes[0]] if readmes else []) + item.get("documents", [])
    spec = repository_documents.policy(item)
    if spec:
        explicit = [p for p in explicit if not any(p.startswith(r + "/") for r in spec["roots"])]
        snapshot = repository_documents.discover(
            item, revision, lambda _: tree,
            lambda url: blob(unquote(urlsplit(url).path.split("/", 4)[4])), explicit)
    else:
        docs = []
        selected = [entries[path] for path in dict.fromkeys(explicit)]
        if not selected and previous.get("documents"):
            raise ValueError("No documentation left. Review upstream deletions.")
        for entry in selected:
            _validate(entry, 2_000_000)
        if len(selected) > 64 or sum(e["size"] for e in selected) > 20_000_000:
            raise ValueError("Documentation exceeds the maintenance budget.")
        for entry in selected:
            path = entry["path"]
            body = _verify(entry, blob(path)).removeprefix("\ufeff")
            docs.append({"path": path, "body": body, "blob_sha": entry["sha"],
                         "url": f"https://github.com/{repo}/blob/{revision}/{quote(path)}"})
        snapshot = {"documents": docs}
    snapshot.update(source_id=item["id"], revision=revision, retrieved_at=_now().isoformat(),
                    readme_found=bool(readmes), metadata={"full_name": repo, "html_url": item["url"]})
    return snapshot, reads


def _digest(raw):
    return hashlib.sha256(raw).hexdigest() if raw is not None else None


def _read(path):
    return path.read_bytes() if path.exists() else None


def _backup(path, before, after):
    with closing(sqlite3.connect(path)) as db, db:
        db.execute("CREATE TABLE files(name TEXT PRIMARY KEY, previous BLOB, old_sha TEXT, new_sha TEXT)")
        db.executemany("INSERT INTO files VALUES (?,?,?,?)",
                       [(name, before[name], _digest(before[name]), _digest(body)) for name, body in after.items()])


def _valid_target(config, name):
    if name not in (*GENERATED, "wiki-source.json") and not re.fullmatch(r"additional-sources/[a-f0-9]{64}\.json", name):
        raise ValueError("Unexpected maintenance target.")
    path = config.data / name
    if not path.resolve().is_relative_to(config.data.resolve()) or path.is_symlink():
        raise ValueError("Maintenance target leaves private data.")
    return path


def _restore(config, backup, partial=False):
    with closing(sqlite3.connect(backup.as_uri() + "?mode=ro", uri=True)) as db:
        records = db.execute("SELECT name,previous,old_sha,new_sha FROM files").fetchall()
    if not set(GENERATED).issubset({row[0] for row in records}):
        raise ValueError("Incomplete rollback journal.")
    changes = []
    for name, raw, old, new in records:
        path = _valid_target(config, name)
        current = _digest(_read(path))
        if _digest(raw) != old or not (current == new or partial and current == old):
            raise ValueError("Rollback would overwrite an independent change or damaged backup: " + name)
        if current != old:
            changes.append((path, raw))
    for path, raw in changes:
        supplements.restore_file(path, raw)


def _check_db(cfg):
    with closing(sqlite3.connect(cfg.db.as_uri() + "?mode=ro", uri=True)) as db:
        if db.execute("PRAGMA quick_check").fetchone()[0] != "ok":
            raise ValueError("SQLite integrity failure.")
        stats = json.loads(db.execute("SELECT value FROM metadata WHERE key='status'").fetchone()[0])
        if (stats["text_attachments_expected"] != stats["text_attachments_indexed"]
                or stats["pages"] != db.execute("SELECT count(*) FROM pages").fetchone()[0]
                or stats["chunks"] != db.execute("SELECT count(*) FROM chunks").fetchone()[0]
                or stats["links"] != db.execute("SELECT count(*) FROM links").fetchone()[0]):
            raise ValueError("Index coverage mismatch.")
        db.execute("SELECT rowid FROM chunks WHERE chunks MATCH 'the' LIMIT 1").fetchone()
        return stats


def _publish(config, changed):
    """Validate a separate index, journal prior bytes, then publish the database last."""
    folder = _private(config)
    before = {name: _read(_valid_target(config, name)) for name in (*changed, *GENERATED)}
    if config.db.exists():
        _check_db(config)
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        data = Path(tmp)
        stage = SimpleNamespace(root=config.root, data=data, upstream=config.upstream, db=data / "wiki.sqlite3")
        for path in [config.data / "wiki-source.json", *(config.data / "additional-sources").glob("*.json")]:
            if path.exists():
                name = path.relative_to(config.data).as_posix()
                if name not in changed:
                    _valid_target(config, name)
                    supplements.restore_file(data / name, path.read_bytes())
        for name, body in changed.items():
            supplements.restore_file(data / name, body)
        knowledge.rebuild(stage)
        stats = _check_db(stage)
        after = changed | {name: (data / name).read_bytes() for name in GENERATED}
        pending = folder / "pending.sqlite3"
        _backup(data / "previous.sqlite3", before, after)
        if any(_read(config.data / name) != body for name, body in before.items()):
            raise RuntimeError("Documentation changed independently while staging.")
        (data / "previous.sqlite3").replace(pending)
        try:
            for name, body in after.items():
                supplements.restore_file(config.data / name, body)
            if _check_db(config) != stats:
                raise ValueError("Published index differs from staged index.")
            pending.replace(folder / "previous.sqlite3")
        except Exception:
            _restore(config, pending, partial=True)
            pending.unlink()
            raise
    return stats


def _sources(config):
    items = {WIKI: {"id": WIKI, "repository": WIKI_REPO}}
    for item in supplements.sources(config):
        if item["kind"] == "repository" and not item["repository"].lower().endswith("/mgsv-lookup-strings"):
            items[item["id"]] = item
    return items


def status(config, *, details=False):
    """Local-only. An observed HEAD need not be the revision in the current index."""
    folder = _private(config)
    pending = (folder / "pending.sqlite3").exists()
    try:
        state = _state(config)
        sources = _sources(config)
        records = {}
        for key in sources:
            record = state.get("sources", {}).get(key, {})
            checked = record.get("checked_at")
            ttl = CORE_TTL if key in {WIKI, FOXRE} else ROTATION_TTL
            stale = not checked or _now() - datetime.fromisoformat(checked) > ttl
            records[key] = record | {"stale": stale or record.get("state") != "current"}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        return {"ok": False, "stale": True, "recovery_needed": pending, "errors": [str(exc)]}
    core = {k: v for k, v in records.items() if k in {WIKI, FOXRE}}
    return {"ok": not pending and not state.get("errors") and config.db.exists(),
            "stale": pending or not config.db.exists() or any(r["stale"] for r in core.values()),
            "checked_at": state.get("checked_at"), "last_action": state.get("last_action"),
            "sources": records if details else core, "monitored": len(records),
            "stale_or_pending": sum(r["stale"] for r in records.values()),
            "failed_sources": [k for k, v in records.items() if v.get("state") == "failed"],
            "errors": state.get("errors", []), "recovery_needed": pending,
            "rollback_available": pending or (folder / "previous.sqlite3").exists()}


def _local(config, key):
    if key == WIKI:
        return knowledge.Knowledge(config).status()["revision"] if config.db.exists() else None
    return supplements.cached(config, key).get("revision")


def _poll(config, apply, wiki_only):
    state = _state(config)
    items = _sources(config)
    extra = [key for key in items if key not in {WIKI, FOXRE}]
    cursor = state.get("cursor", 0) % max(1, len(extra))
    selected = [WIKI]
    records = state.setdefault("sources", {})
    retry = None
    if not wiki_only:
        if FOXRE in items:
            selected.append(FOXRE)
        # One failed secondary can retry once without starving the rotation.
        retry = next((k for k in extra if records.get(k, {}).get("state") == "failed"
                      and not records[k].get("retried")), None)
        if retry:
            selected.append(retry)
        rotated = [k for k in extra[cursor:] + extra[:cursor] if k != retry][:BATCH - bool(retry)]
        selected.extend(rotated)
        if apply and rotated:
            state["cursor"] = (extra.index(rotated[-1]) + 1) % len(extra)
    checked_at = _now().isoformat()
    changes, errors, updates, expected = {}, [], [], {}
    for key in selected:
        item = items[key]
        record = records[key] = {"checked_at": checked_at}
        try:
            local = record["local"] = _local(config, key)
            head = record["head"] = _head(item["repository"])
            if head == local:
                record["state"] = "current"
                continue
            record["state"] = "pending"
            if not apply:
                continue
            name = ("wiki-source.json" if key == WIKI else
                    supplements.cache_path(config, key).relative_to(config.data).as_posix())
            expected[name] = _digest(_read(_valid_target(config, name)))
            if _local(config, key) != local:
                raise RuntimeError("Source changed while checking upstream.")
            if key == WIKI:
                data, reads = _wiki(config, head)
            else:
                data, reads = _repository(item, head, supplements.cached(config, key))
            changes[name] = json.dumps(data, ensure_ascii=False).encode()
            record["downloaded_files"] = reads
            updates.append(key)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError, sqlite3.Error, subprocess.SubprocessError) as exc:
            record.update(state="failed", error=str(exc)[:300], retried=key == retry)
            errors.append(f"{key}: {record['error']}")
    index = None
    if apply and not wiki_only:
        try:
            from .lookup_store import readme_changes
            readmes = readme_changes(config)
            for name in readmes:
                expected[name] = _digest(_read(_valid_target(config, name)))
            changes.update(readmes)
        except Exception as exc:
            errors.append("Lookup README synchronization failed: " + str(exc)[:300])
    if changes:
        try:
            if any(_digest(_read(config.data / name)) != expected[name] for name in changes):
                raise RuntimeError("Source changed independently during fetch.")
            index = _publish(config, changes)
            for key in updates:
                records[key].update(local=records[key]["head"], state="current")
        except Exception as exc:
            errors.append("Index publication failed: " + str(exc)[:300])
            for key in updates:
                records[key].update(state="failed", error=errors[-1])
            updates = []
    state.update(checked_at=checked_at, errors=errors, last_action="refresh" if apply else "check")
    _save(config, state)
    return {"ok": not errors, "checked_at": checked_at, "errors": errors, "updated": updates,
            "sources": {key: records[key] for key in selected}, "index": index}


def check(config, apply=False, *, wiki_only=False):
    """Check two primary sources and a bounded rotation of configured repositories."""
    try:
        with writer(config):
            deadline = _DEADLINE.set(time.monotonic() + 240)
            try:
                return _poll(config, apply, wiki_only)
            finally:
                _DEADLINE.reset(deadline)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, sqlite3.Error) as exc:
        return {"ok": False, "errors": [str(exc)[:300]], "updated": []}


def rollback(config):
    """Undo the last successful data publication or recover an interrupted write."""
    try:
        with writer(config, recover=True):
            folder = _private(config)
            pending, previous = folder / "pending.sqlite3", folder / "previous.sqlite3"
            interrupted = pending.exists()
            if not interrupted:
                if not previous.exists():
                    raise ValueError("No previous documentation snapshot.")
                previous.replace(pending)
            try:
                _restore(config, pending, partial=True)
            except ValueError:
                if not interrupted:
                    pending.replace(previous)
                raise
            pending.unlink()
            _save(config, {"last_action": "rollback"})
            return {"ok": True, "errors": [], "recovered_interruption": interrupted,
                    "index": _check_db(config) if config.db.exists() else None}
    except (OSError, ValueError, KeyError, RuntimeError, sqlite3.Error) as exc:
        return {"ok": False, "errors": [str(exc)[:300]]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("check", "refresh", "status", "rollback"))
    args = parser.parse_args()
    config = Config.load()
    if args.command == "status":
        result = status(config, details=True)
    elif args.command == "rollback":
        result = rollback(config)
    else:
        result = check(config, apply=args.command == "refresh")
    print(json.dumps(result, indent=2))
    if not result["ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
