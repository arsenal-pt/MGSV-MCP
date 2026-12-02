import copy
import hashlib
import json
from urllib.parse import unquote

import pytest

from mgsv_mcp import repository_documents as docs, supplements
from mgsv_mcp.config import Config
from mgsv_mcp.knowledge import Knowledge, rebuild

REV = "a" * 40


def blob(path, body, mode="100644"):
    raw = body.encode("utf-8")
    sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
    return {"path": path, "type": "blob", "mode": mode, "sha": sha, "size": len(raw)}


@pytest.fixture
def corpus():
    bodies = {"README.md": "# Source\n", "docs/index.md": "# Home\n",
              "docs/engine/core.md": "# Core\nUniqueRuntimeSymbol\n[Home](../index.md)\n",
              "docs/legacy/index.html": '<link rel="canonical" href="../engine/core/">',
              "docs/style.css": "ignore", "scripts/run.py": "raise AssertionError"}
    tree = {"sha": "b" * 40, "truncated": False, "tree": [blob(p, b) for p, b in bodies.items()]}
    item = {"id": "repo:owner/wiki", "kind": "repository", "repository": "Owner/Wiki",
            "name": "Example wiki", "url": "https://github.com/Owner/Wiki", "summary": "Research", "origin": "test",
            "tags": ["FoxRE"], "documents": ["docs/index.md", "docs/engine/core.md"],
            "document_discovery": {"roots": ["docs"], "suffixes": [".md"], "include_redirects": True,
                                   "site_url": "https://example.com/wiki/"}}
    calls = []
    def api(path):
        calls.append(path)
        assert "/git/trees/" + REV + "?recursive=1" in path
        return tree
    def request(url):
        assert "/" + REV + "/" in url
        return bodies[unquote(url.split("/" + REV + "/", 1)[1])].encode()
    return item, bodies, tree, api, request, calls


def run(corpus, explicit=None):
    item, _, _, api, request, _ = corpus
    return docs.discover(item, REV, api, request, explicit or ["README.md"])


def test_full_discovery_citations_redirects_and_no_execution(corpus):
    result = run(corpus)
    assert {d["path"] for d in result["documents"]} == {"README.md", "docs/index.md", "docs/engine/core.md"}
    assert result["coverage"]["complete"] is True
    assert result["coverage"]["documents"] == 3
    assert result["coverage"]["redirects"] == 1
    core = next(d for d in result["documents"] if d["path"].endswith("core.md"))
    assert core["url"] == "https://github.com/Owner/Wiki/blob/" + REV + "/docs/engine/core.md"
    assert "https://example.com/wiki/legacy/" in core["aliases"]
    assert "https://example.com/wiki/engine/core/" in core["aliases"]
    assert all(len(d["sha256"]) == 64 and len(d["blob_sha"]) == 40 for d in result["documents"])
    assert corpus[-1] == ["/repos/Owner/Wiki/git/trees/" + REV + "?recursive=1"]


@pytest.mark.parametrize("change,match", [
    (lambda t: t.update(truncated=True), "incomplete"),
    (lambda t: t["tree"].append(copy.deepcopy(t["tree"][0])), "Duplicate"),
    (lambda t: t["tree"].append(blob("docs/../bad.md", "bad")), "traversal"),
    (lambda t: t["tree"].append(blob("docs/link.md", "target", "120000")), "regular"),
    (lambda t: t["tree"].append(blob("docs/large.md", "x" * 101)), "invalid"),
])
def test_incomplete_unsafe_or_oversized_tree_fails_before_download(corpus, change, match):
    item, _, tree, _, _, _ = corpus
    item["document_discovery"]["max_document_bytes"] = 100
    change(tree)
    requested = []
    with pytest.raises(ValueError, match=match):
        docs.discover(item, REV, corpus[3], lambda u: requested.append(u), ["README.md"])
    assert not requested


@pytest.mark.parametrize("field,value", [("roots", ["../docs"]), ("roots", ["C:/docs"]),
    ("roots", ["docs\\bad"]), ("max_documents", True), ("max_total_bytes", 50_000_001),
    ("suffixes", [".py"]), ("site_url", "http://example.com/")])
def test_policy_rejects_invalid_configuration(corpus, field, value):
    item = corpus[0]
    item["document_discovery"][field] = value
    with pytest.raises(ValueError):
        docs.policy(item)


@pytest.mark.parametrize("limit,value", [("max_documents", 2), ("max_total_bytes", 1)])
def test_count_and_total_bounds(corpus, limit, value):
    corpus[0]["document_discovery"][limit] = value
    with pytest.raises(ValueError, match="bound"):
        run(corpus)


def test_changed_blob_and_missing_explicit_document(corpus):
    with pytest.raises(ValueError, match="differs"):
        docs.discover(corpus[0], REV, corpus[3], lambda u: b"changed", ["README.md"])
    with pytest.raises(ValueError, match="Missing"):
        run(corpus, ["missing.md"])


@pytest.mark.parametrize("body,error", [("bad\x00text", ValueError), ("unused", UnicodeDecodeError)])
def test_binary_or_invalid_utf8_is_rejected(corpus, body, error):
    raw = body.encode() if error is ValueError else b"\xff\xfe"
    tree = corpus[2]
    entry = blob("docs/bad.md", body)
    entry["size"] = len(raw)
    entry["sha"] = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\x00" + raw).hexdigest()
    tree["tree"] = [entry]
    with pytest.raises(error):
        docs.discover(corpus[0], REV, corpus[3], lambda _: raw, [])


@pytest.mark.parametrize("target", ["https://elsewhere.example/", "../unknown/"])
def test_redirect_requires_indexed_local_target(corpus, target):
    corpus[1]["docs/legacy/index.html"] = '<link rel="canonical" href="' + target + '">'
    corpus[2]["tree"] = [blob(p, b) for p, b in corpus[1].items()]
    with pytest.raises(ValueError, match="canonical"):
        run(corpus)


def test_next_commit_discovers_new_document_and_removes_deleted_document(corpus):
    corpus[1]["docs/new.md"] = "# New"
    corpus[2]["tree"].append(blob("docs/new.md", "# New"))
    assert "docs/new.md" in {d["path"] for d in run(corpus)["documents"]}
    del corpus[1]["docs/new.md"]
    corpus[2]["tree"] = [e for e in corpus[2]["tree"] if e["path"] != "docs/new.md"]
    assert "docs/new.md" not in {d["path"] for d in run(corpus)["documents"]}


def test_failure_retains_snapshot_search_citations_aliases_and_crosslinks(corpus, tmp_path, monkeypatch):
    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    (wiki / "Test.md").write_text("# Base wiki")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *a: "wiki123")
    item = corpus[0]
    (tmp_path / "additional-resources.json").write_text(json.dumps({"schema_version": 1, "sources": [item]}))
    snapshot = run(corpus) | {"revision": REV, "source_id": item["id"], "retrieved_at": "2026-10-28T00:00:00Z"}
    supplements.save_snapshot(config, item["id"], snapshot)
    rebuild(config)
    kb = Knowledge(config)
    hit = kb.search("UniqueRuntimeSymbol")["results"][0]
    assert hit["source_revision"] == REV
    assert kb.fetch("https://example.com/wiki/legacy/")["source_revision"] == REV
    assert kb.page_links(hit["id"])["links"][0]["url"].endswith("/" + REV + "/docs/index.md")
    corpus[2]["truncated"] = True
    monkeypatch.setattr(supplements, "repository_snapshot", lambda _: run(corpus))
    result = supplements.refresh(config, item["id"])
    assert result["sources"][0]["status"] == "error"
    assert result["sources"][0]["previous_snapshot_retained"] is True
    assert supplements.cached(config, item["id"]) == snapshot
    assert Knowledge(config).search("UniqueRuntimeSymbol")["results"]
    assert supplements.inventory(config)[0]["documentation_coverage"]["complete"] is True


def test_foxre_registry_keeps_current_full_doc_list_for_older_connected_servers():
    from pathlib import Path
    manifest = json.loads((Path(__file__).resolve().parents[1] / "additional-resources.json").read_text())
    fox = next(s for s in manifest["sources"] if s["id"] == "repo:wannabecoderluc/foxre-wiki")
    assert len(fox["documents"]) == 82
    assert len(set(fox["documents"])) == 82
    assert all(p.startswith("docs/") and p.endswith(".md") for p in fox["documents"])
    assert fox["document_discovery"]["include_redirects"] is True


@pytest.mark.parametrize("existing", [True, False])
def test_rebuild_failure_restores_exact_caches_sqlite_catalog_assets(corpus, tmp_path, monkeypatch, existing):
    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    (wiki / "Test.md").write_text("# Original\nOriginalWikiSymbol")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *a: "wiki123")
    item = corpus[0]
    manifest = {"schema_version": 1, "sources": [item] if existing else []}
    (tmp_path / "additional-resources.json").write_text(json.dumps(manifest))
    if existing:
        old = run(corpus) | {"revision": REV, "source_id": item["id"]}
        supplements.save_snapshot(config, item["id"], old)
    rebuild(config)
    paths = [supplements.cache_path(config, item["id"]), config.db,
             config.data / "catalog.json", config.data / "assets.json"]
    before = {p: p.read_bytes() if p.exists() else None for p in paths}
    manifest["sources"] = [item]
    (tmp_path / "additional-resources.json").write_text(json.dumps(manifest))
    new = run(corpus) | {"revision": "c" * 40}
    new["documents"][1]["body"] = "NewUnacceptedSymbol"
    monkeypatch.setattr(supplements, "repository_snapshot", lambda _: new)
    def fail_after_real_rebuild(cfg):
        rebuild(cfg)
        (cfg.data / "catalog.json").write_text("changed catalog")
        (cfg.data / "assets.json").write_text("changed assets")
        raise RuntimeError("injected failure after commit")
    monkeypatch.setattr("mgsv_mcp.knowledge.rebuild", fail_after_real_rebuild)
    with pytest.raises(RuntimeError, match="injected"):
        supplements.refresh(config, item["id"])
    assert {p: p.read_bytes() if p.exists() else None for p in paths} == before
    assert Knowledge(config).fetch("wiki/Test.md")["source_revision"] == "wiki123"
    assert not Knowledge(config).search("NewUnacceptedSymbol")["results"]


def test_discovery_adapter_uses_static_in_root_docs_as_legacy_fallback_only(corpus, monkeypatch):
    item, _, tree, _, request, _ = corpus
    item["documents"].append("docs/deleted.md")
    def api(path):
        if "/git/trees/" in path:
            return tree
        if "/commits/" in path:
            return {"sha": REV}
        if "/readme?" in path:
            return {"path": "README.md"}
        return {"default_branch": "main"}
    monkeypatch.setattr(supplements, "api", api)
    monkeypatch.setattr(supplements.remote, "request", request)
    assert "docs/deleted.md" not in {d["path"] for d in supplements.repository_snapshot(item)["documents"]}


def test_generated_artifact_backup_read_failure_precedes_all_cache_mutations(corpus, tmp_path, monkeypatch):
    from pathlib import Path
    config = Config(root=tmp_path)
    item = corpus[0]
    (tmp_path / "additional-resources.json").write_text(json.dumps({"schema_version": 1, "sources": [item]}))
    supplements.save_snapshot(config, item["id"], {"revision": "original"})
    before = supplements.cache_path(config, item["id"]).read_bytes()
    config.db.write_bytes(b"original-index")
    real_read = Path.read_bytes
    def fail(path):
        if path == config.db:
            raise OSError("injected backup read")
        return real_read(path)
    calls = []
    monkeypatch.setattr(Path, "read_bytes", fail)
    monkeypatch.setattr(supplements, "repository_snapshot", lambda _: calls.append("fetch"))
    with pytest.raises(OSError, match="backup read"):
        supplements.refresh(config, item["id"])
    assert real_read(supplements.cache_path(config, item["id"])) == before
    assert not calls


@pytest.mark.parametrize("body,expected", [
    ("(see [claims](../engine/claims.md));", "https://github.com/Owner/Wiki/blob/" + REV + "/engine/claims.md"),
    ("[balanced](https://example.com/Foo_(bar));", "https://example.com/Foo_(bar)"),
    ("(see [balanced](https://example.com/Foo_(bar)));", "https://example.com/Foo_(bar)"),
])
def test_parenthetical_markdown_links_preserve_only_balanced_url_parentheses(body, expected):
    from mgsv_mcp.knowledge import links
    result = list(links(body, "https://github.com/Owner/Wiki/blob/" + REV + "/docs/page.md"))
    assert [link["url"] for link in result] == [expected]
