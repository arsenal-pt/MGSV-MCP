"""Real FTS indexes and file transactions. All public network calls use test doubles."""
import json
from datetime import timedelta
from types import SimpleNamespace

import pytest

from mgsv_mcp import knowledge, maintenance as m, supplements
from mgsv_mcp.config import Config

OLD = "a" * 40
NEW = "b" * 40
FOX_REPO = "WannabeCoderLuc/foxre-wiki"
SITE = "https://wannabecoderluc.github.io/foxre-wiki/"
BASE = {"wiki/Start.md": "---\nredirect_from: /Former/\n---\nThe start."}


def source(repo):
    return {"id": "repo:" + repo.lower(), "repository": repo, "kind": "repository",
            "name": repo, "url": "https://github.com/" + repo, "summary": "Test", "tags": [], "origin": "fixture"}


def snapshot(files, revision=OLD):
    return {"revision": revision, "files": files, "assets": [p for p in files if p.startswith("assets/")],
            "ids": {p: m._git_id(body.encode()) for p, body in files.items()}}


def generated(cfg):
    return {name: (cfg.data / name).read_bytes() for name in (*m.GENERATED, "wiki-source.json")}


@pytest.fixture
def library(tmp_path, monkeypatch):
    cfg = Config(root=tmp_path)
    cfg.data.mkdir()
    (cfg.data / "wiki-source.json").write_text(json.dumps(snapshot(BASE)))
    fox = source(FOX_REPO) | {"document_discovery": {
        "roots": ["docs"], "include_redirects": True, "site_url": SITE}}
    items = [fox, source("Example/One"), source("Example/Two"), source("Example/Three"),
             source("TinManTex/mgsv-lookup-strings"), source("kapuragu/mgsv-lookup-strings")]
    (cfg.root / "additional-resources.json").write_text(json.dumps({"schema_version": 1, "sources": items}))
    for item in items:
        supplements.save_snapshot(cfg, item["id"], {"revision": OLD, "documents": []})
    knowledge.rebuild(cfg)
    heads = {s["repository"]: OLD for s in m._sources(cfg).values()}
    files, reads, polls = {}, [], []

    def head(repo):
        polls.append(repo)
        return heads[repo]

    def tree(repo, revision):
        assert revision == heads[repo]
        entries = {name: {"path": name, "mode": "100644", "type": "blob", "sha": m._git_id(raw),
                          "size": len(raw)} for name, raw in files[repo].items()}
        return {"tree": list(entries.values()), "truncated": False}, entries

    def download(repo, revision, entry):
        reads.append((repo, entry["path"]))
        return files[repo][entry["path"]]

    monkeypatch.setattr(m, "_head", head)
    monkeypatch.setattr(m, "_download", download)
    monkeypatch.setattr(m, "_tree", tree)
    return SimpleNamespace(cfg=cfg, kb=knowledge.Knowledge(cfg), heads=heads, files=files, reads=reads, polls=polls)


def test_status_uninitialized_and_malformed(tmp_path):
    cfg = Config(root=tmp_path)
    assert m.status(cfg)["stale"] and not cfg.data.exists()
    m._private(cfg).mkdir(parents=True)
    (m._private(cfg) / "state.json").write_text("invalid")
    assert not m.status(cfg)["ok"]
    assert not m.check(cfg)["ok"]


def test_unchanged_bounded_rotation_skip_dedicated_dictionaries_and_report_age(library):
    x = library
    before = generated(x.cfg)
    assert m.status(x.cfg)["stale"]
    result = m.check(x.cfg, apply=True)
    assert result["ok"] and result["updated"] == [] and not x.reads
    assert not m.status(x.cfg)["stale"]
    assert x.polls == [m.WIKI_REPO, FOX_REPO, "Example/One", "Example/Two"]
    m.check(x.cfg)
    assert x.polls[-4:] == [m.WIKI_REPO, FOX_REPO, "Example/Three", "Example/One"]
    assert generated(x.cfg) == before
    state = m._state(x.cfg)
    state["sources"][m.WIKI]["checked_at"] = (m._now() - timedelta(days=4)).isoformat()
    m._save(x.cfg, state)
    assert m.status(x.cfg)["stale"]


def test_changed_wiki_only_fetches_missing_blobs_and_restores(library):
    x = library
    x.heads[m.WIKI_REPO] = NEW
    x.files[m.WIKI_REPO] = {
        "wiki/Start.md": BASE["wiki/Start.md"].encode(),
        "wiki/Added.md": b"The new term. [Back](https://mgsvmodding.wiki/Former/#heading)",
        "assets/Hello.wwu": b"ExampleAttachment", "assets/photo.png": b"unread",
        ".github/workflows/test.yml": b"unread", "outside.py": b"unread"}
    before = generated(x.cfg)
    result = m.check(x.cfg)
    assert result["sources"][m.WIKI]["state"] == "pending" and m.status(x.cfg)["stale"]
    assert not x.reads and before == generated(x.cfg)
    result = m.check(x.cfg, apply=True)
    assert result["updated"] == [m.WIKI] and result["index"]["revision"] == NEW
    assert sorted(p for _, p in x.reads) == ["assets/Hello.wwu", "wiki/Added.md"]
    assert x.kb.fetch("https://mgsvmodding.wiki/Former/#heading")["id"] == "wiki/Start.md"
    assert x.kb.page_links("Start", incoming=True)["links"][0]["page_id"] == "wiki/Added.md"
    assert x.kb.search("ExampleAttachment")["results"][0]["source_revision"] == NEW
    assert x.kb.assets()["total"] == 2
    assert m.status(x.cfg)["rollback_available"]
    assert m.rollback(x.cfg)["ok"] and generated(x.cfg) == before
    assert x.kb.status()["revision"] == OLD and m.status(x.cfg)["stale"]
    assert not m.rollback(x.cfg)["ok"]


def test_reindex_and_manual_sync_preserve_maintained_revision(library, monkeypatch):
    x = library
    x.heads[m.WIKI_REPO] = NEW
    x.files[m.WIKI_REPO] = {"wiki/Fresh.md": b"Test"}
    assert knowledge.sync(x.cfg)["revision"] == NEW
    monkeypatch.setattr(knowledge.subprocess, "run", lambda *a, **k: pytest.fail("unexpected Git call"))
    assert knowledge.sync(x.cfg, fetch=False)["revision"] == NEW
    assert x.kb.fetch("https://mgsvmodding.wiki/Fresh#test")["id"] == "wiki/Fresh.md"
    assert x.polls == [m.WIKI_REPO]


def test_foxre_discovery_reuses_verified_text_and_checks_redirects(library):
    x = library
    x.heads[FOX_REPO] = NEW
    x.files[FOX_REPO] = {
        "README.md": b"Test", "docs/now.md": b"Latest",
        "docs/was/index.html": b'<link rel="canonical" href="../now/">',
        "docs/tool.exe": b"unread"}
    supplements.save_snapshot(x.cfg, m.FOXRE, {"revision": OLD, "documents": [
        {"path": "README.md", "body": "Test", "url": SITE}]})
    result = m.check(x.cfg, apply=True)
    assert result["updated"] == [m.FOXRE], result
    assert (FOX_REPO, "README.md") not in x.reads and len(x.reads) == 2
    assert x.kb.fetch(SITE + "was/")["source_revision"] == NEW
    assert x.kb.fetch(SITE + "was/index.html")["text"] == "1: Latest"
    before = generated(x.cfg)
    x.heads[FOX_REPO] = "c" * 40
    x.files[FOX_REPO]["docs/was/index.html"] = b'<link rel="canonical" href="https://outside.invalid/">'
    assert not m.check(x.cfg, apply=True)["ok"]
    assert generated(x.cfg) == before and x.kb.fetch(SITE + "was/")["source_revision"] == NEW


def test_secondary_readme_changed_and_unavailable_sources_remain_distinct(library):
    x = library
    x.heads["Example/One"] = NEW
    x.files["Example/One"] = {"README.md": b"NewEvidence", "bad.cmd": b"unread"}
    del x.heads[FOX_REPO]
    result = m.check(x.cfg, apply=True)
    assert not result["ok"] and result["updated"] == ["repo:example/one"]
    assert m.status(x.cfg)["failed_sources"] == [m.FOXRE]
    assert x.kb.search("NewEvidence")["results"][0]["source_revision"] == NEW
    assert x.reads == [("Example/One", "README.md")]
    x.heads[FOX_REPO] = OLD
    assert m.check(x.cfg)["ok"] and m.status(x.cfg)["failed_sources"] == []


def test_invalid_tree_rejected_before_read(monkeypatch):
    monkeypatch.setattr(supplements, "api", lambda _: {"tree": [], "truncated": True})
    with pytest.raises(ValueError, match="Incomplete"):
        m._tree("a/b", NEW)
    for mode in ["120000", "160000"]:
        with pytest.raises(ValueError, match="Invalid"):
            m._validate({"path": "wiki/evil.md", "mode": mode, "type": "blob", "size": 1, "sha": OLD}, 20)
    with pytest.raises(ValueError):
        m._validate({"path": "../data", "mode": "100644", "type": "blob", "size": 1, "sha": OLD}, 20)


def test_blob_failure_retains_old_index_and_recovers(library, monkeypatch):
    x = library
    x.heads[m.WIKI_REPO] = NEW
    x.files[m.WIKI_REPO] = {"wiki/Updated.md": b"Upgraded"}
    before = generated(x.cfg)
    with monkeypatch.context() as patch:
        patch.setattr(m, "_download", lambda *args: b"tampered")
        result = m.check(x.cfg, apply=True)
        assert not result["ok"] and not result["updated"]
        assert m.status(x.cfg)["stale"] and generated(x.cfg) == before
    assert m.check(x.cfg, apply=True)["ok"] and x.kb.status()["revision"] == NEW


def test_publication_failure_rolls_back_and_preserves_last_good(library, monkeypatch):
    x = library
    x.heads[m.WIKI_REPO] = NEW
    x.files[m.WIKI_REPO] = {"wiki/Changed.md": b"Changed"}
    original = generated(x.cfg)
    assert m.check(x.cfg, apply=True)["ok"]
    before = generated(x.cfg)
    previous = (m._private(x.cfg) / "previous.sqlite3").read_bytes()
    x.heads[m.WIKI_REPO] = "c" * 40
    x.files[m.WIKI_REPO] = {"wiki/Later.md": b"Later"}
    real = supplements.restore_file

    def fail_database(path, raw):
        if path == x.cfg.db:
            raise PermissionError("Simulated open database")
        real(path, raw)

    with monkeypatch.context() as patch:
        patch.setattr(supplements, "restore_file", fail_database)
        result = m.check(x.cfg, apply=True)
        assert not result["ok"] and "Simulated" in result["errors"][0]
        assert generated(x.cfg) == before
        assert (m._private(x.cfg) / "previous.sqlite3").read_bytes() == previous
    assert m.rollback(x.cfg)["ok"] and generated(x.cfg) == original


def test_interruption_requires_recovery_and_concurrent_edits_are_not_lost(library):
    x = library
    before = generated(x.cfg)
    after = before | {"catalog.json": b"[]"}
    m._private(x.cfg).mkdir(exist_ok=True)
    m._backup(m._private(x.cfg) / "pending.sqlite3", before, after)
    catalog = x.cfg.data / "catalog.json"
    catalog.write_bytes(b"unexpected")
    assert m.status(x.cfg)["recovery_needed"] and not m.check(x.cfg)["ok"]
    assert not m.rollback(x.cfg)["ok"] and catalog.read_bytes() == b"unexpected"
    catalog.write_bytes(b"[]")
    assert m.rollback(x.cfg)["recovered_interruption"] and generated(x.cfg) == before


def test_duplicate_writer_is_refused_without_polling(library):
    x = library
    with m.writer(x.cfg):
        assert not m.check(x.cfg)["ok"] and not x.polls
    assert m.check(x.cfg)["ok"]


def test_timeout_precedes_transfer(monkeypatch):
    monkeypatch.setattr(m.time, "monotonic", lambda: 100)
    deadline = m._DEADLINE.set(99)
    try:
        with pytest.raises(TimeoutError):
            m._download("Test/Test", OLD, {"path": "file"})
    finally:
        m._DEADLINE.reset(deadline)


def test_independent_update_during_fetch_is_preserved(library, monkeypatch):
    x = library
    x.heads[m.WIKI_REPO] = NEW
    x.files[m.WIKI_REPO] = {"wiki/Fresh.md": b"The latest"}
    path = x.cfg.data / "wiki-source.json"
    external = json.dumps(snapshot({"wiki/User.md": "Independent"})).encode()
    original = x.cfg.db.read_bytes()

    def concurrent(repo, revision, entry):
        path.write_bytes(external)
        return x.files[repo][entry["path"]]

    monkeypatch.setattr(m, "_download", concurrent)
    assert not m.check(x.cfg, apply=True)["ok"]
    assert path.read_bytes() == external and x.cfg.db.read_bytes() == original


def test_single_api_fallback_after_git_failure(monkeypatch):
    calls = []

    def latest(path):
        calls.append(path)
        return [{"sha": NEW}]

    monkeypatch.setattr(m.subprocess, "run", lambda *a, **k: SimpleNamespace(returncode=1))
    monkeypatch.setattr(supplements, "api", latest)
    assert m._head("Example/Repo") == NEW
    assert calls == ["/repos/Example/Repo/commits?per_page=1"]
    monkeypatch.setattr(supplements, "api", lambda _: [])
    with pytest.raises(ValueError, match="Invalid GitHub API"):
        m._head("Example/Repo")


def test_failed_secondary_gets_one_early_retry(library):
    x = library
    del x.heads["Example/One"]
    assert not m.check(x.cfg, apply=True)["ok"]
    x.heads["Example/One"] = OLD
    assert m.check(x.cfg, apply=True)["ok"]
    assert x.polls[-2:] == ["Example/One", "Example/Three"]
    assert not m.status(x.cfg)["failed_sources"]
