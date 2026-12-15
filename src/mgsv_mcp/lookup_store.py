"""Explicit lookup maintenance. No network or index builds on MCP reads."""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4

from . import lookup_git as git, lookup_index as index
from .config import Config

MAX_AGE = timedelta(days=8)


def home(config):
    # A local-only pointer lets the workstation keep multi-GB indexes off a synced drive.
    override = config.data / "lookup-home.json"
    if not override.is_file():
        return config.data / "lookups"
    root = Path(json.loads(override.read_text(encoding="utf-8-sig"))["directory"])
    if not root.is_absolute():
        raise ValueError("Use an absolute, private lookup cache directory")
    root = root.resolve()
    if any(root.is_relative_to(p) or p.is_relative_to(root)
           for p in [config.workspace, *config.game_roots]):
        raise ValueError("Keep the lookup cache separate from workspace and game directories")
    return root


def now():
    return datetime.now(timezone.utc)


@contextlib.contextmanager
def connect(root, *, write=False):
    path = root / "index.sqlite3"
    if write:
        db = sqlite3.connect(path, timeout=10)
    else:
        db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=2)
        db.execute("PRAGMA query_only=ON")
        db.row_factory = sqlite3.Row
    try:
        if not write:
            db.execute("BEGIN")  # pin one consistent pair for the whole request
        yield db
    finally:
        db.close()


@contextlib.contextmanager
def exclusive(root):
    # OS lock releases on crash. Never break a different writer's lock by age.
    with (root / "writer.lock").open("a+b") as stream:
        if not stream.tell():
            stream.write(b"0")
            stream.flush()
        stream.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def monitor(root):
    file = root / "monitor.json"
    if not file.exists():
        return {}
    try:
        info = json.loads(file.read_text(encoding="utf8"))
        if not isinstance(info, dict) or not isinstance(info.get("hold") or {}, dict):
            raise ValueError("Invalid monitor schema")
        if info.get("checked_at") and not datetime.fromisoformat(info["checked_at"]).tzinfo:
            raise ValueError("Naive monitor timestamp")
        return info
    except (ValueError, TypeError, OSError):
        return {"error": "Monitor record unreadable. Recheck upstream heads.", "invalid": True}


def _save(root, data):
    path = root / "monitor.json"
    stage = path.with_suffix(f".{uuid4().hex}.tmp")
    try:
        stage.write_text(json.dumps(data, indent=2), encoding="utf8")
        stage.replace(path)
    finally:
        stage.unlink(missing_ok=True)


def revisions(active):
    return {o: item["revision"] for o, item in (active or {}).items()}


def health(root, active):
    info = monitor(root)
    warnings = []
    if info.get("error"):
        warnings.append(info["error"])
    if not active:
        warnings.append("No usable lookup pair. Run lookup_store refresh.")
        return "unavailable", warnings, info
    if info.get("heads") and info["heads"] != revisions(active):
        warnings.append("Indexed revisions differ from the last observed upstream heads.")
    if not info.get("checked_at") or now() - datetime.fromisoformat(info["checked_at"]) > MAX_AGE:
        warnings.append("Both heads have not been confirmed in the last eight days.")
    return ("stale" if warnings else "ready"), warnings, info


def _update(root, targets):
    repo = root / "git"
    sources = {owner: (rev, git.acquire(repo, owner, rev), git.entries(repo, rev))
               for owner, rev in targets.items()}
    with connect(root, write=True) as db, git.Reader(repo) as reader:
        return index.build(db, sources, reader)


def maintain(config, action="check"):
    """One bounded run. Refresh only changed revisions. Rollback never fetches."""
    if action not in ("check", "refresh", "pinned", "verify", "rollback"):
        raise ValueError("Unknown lookup maintenance action")
    root = home(config)
    root.mkdir(parents=True, exist_ok=True)
    with exclusive(root):
        info = monitor(root)
        active = None
        try:
            if (root / "index.sqlite3").is_file():
                with connect(root) as db:
                    if db.execute("PRAGMA user_version").fetchone()[0]:
                        active = index.state(db)
            before = revisions(active)
            if action == "rollback":
                if not active:
                    raise ValueError("No lookup index")
                with connect(root, write=True) as db, db:
                    db.execute("BEGIN IMMEDIATE")
                    old = index.state(db, "previous")
                    if not old:
                        raise ValueError("No prior lookup pair")
                    index.validate(db, old)
                    index.activate(db, old)
                    active = old
                info["rolled_back_at"] = now().isoformat()
                info["hold"] = {o: rev for o, rev in before.items()
                                if revisions(active).get(o) != rev}
            elif action == "verify":
                if not active:
                    raise ValueError("No lookup index")
                with connect(root, write=True) as db, db:
                    index.validate(db, active, full=True)
                info["verified_at"] = now().isoformat()
                if info.get("error", "").startswith("verify failed"):
                    info.pop("error")
            else:
                targets = git.PINS if action == "pinned" else git.heads()
                if action != "pinned":
                    info.update(heads=targets, checked_at=now().isoformat())
                info.pop("error", None)
                info.pop("invalid", None)
                if action in ("refresh", "pinned") and targets != before:
                    if action == "refresh" and any(targets.get(o) == rev for o, rev in
                                                   (info.get("hold") or {}).items()):
                        raise ValueError("Rolled-back revisions on hold. Review before re-applying.")
                    active = _update(root, targets)
                    info.update(refreshed_at=now().isoformat(), hold=None)
            _save(root, info)
            return dict(action=action, changed=before != revisions(active),
                        revisions=revisions(active), status=health(root, active)[0], monitor=info)
        except Exception as exc:
            info.update(failed_at=now().isoformat(),
                        error=f"{action} failed ({type(exc).__name__}): {str(exc)[:400]}")
            _save(root, info)
            raise


def readme_changes(config):
    """Stage small README snapshots at the exact row pins for the wiki publisher."""
    from . import supplements
    root = home(config)
    if not (root / "index.sqlite3").is_file():
        return {}
    with connect(root) as db:
        active = index.state(db)
    changes = {}
    for item in supplements.sources(config):
        owner, _, repo = item.get("repository", "").partition("/")
        if repo != "mgsv-lookup-strings" or owner not in (active or {}):
            continue
        rev = active[owner]["revision"]
        old = supplements.cached(config, item["id"])
        if old.get("revision") == rev and old.get("documents"):
            continue
        name = "Readme.txt"
        obj = git.git("-C", root / "git", "ls-tree", git.valid_oid(rev), "--", name).stdout
        if not obj.startswith(b"100644 blob "):
            raise ValueError("Lookup README absent or not regular. Review source layout.")
        oid = obj.split()[2].decode("ascii")
        size = int(git.git("-C", root / "git", "cat-file", "-s", git.valid_oid(oid)).stdout)
        if size > 2_000_000:
            raise ValueError("Oversized lookup README")
        with git.Reader(root / "git") as reader:
            body = b"".join(reader.chunks(oid, size)).decode("utf-8-sig")
        if "\x00" in body:
            raise ValueError("Binary lookup README")
        url = f"https://github.com/{owner}/{repo}"
        snap = {"source_id": item["id"], "revision": rev, "retrieved_at": now().isoformat(),
                "documents": [{"path": name, "body": body, "url": f"{url}/blob/{rev}/{name}"}],
                "metadata": {"full_name": f"{owner}/{repo}", "html_url": url},
                "readme_found": True}
        rel = supplements.cache_path(config, item["id"]).relative_to(config.data).as_posix()
        changes[rel] = json.dumps(snap, ensure_ascii=False).encode("utf8")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check", "refresh", "pinned", "verify", "rollback", "status"])
    args = parser.parse_args()
    cfg = Config.load()
    if args.action == "status":
        from .lookup import status
        result = status(cfg)
    else:
        result = maintain(cfg, args.action)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
