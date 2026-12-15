"""MCP-level contract tests with synthetic local rows and no external processes."""
import asyncio
import json
import sqlite3

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from mgsv_mcp import lookup, workbench
from mgsv_mcp.config import Config
from mgsv_mcp.knowledge import rebuild
from mgsv_mcp.server import create_server

PINS = {"TinManTex": "1" * 40, "kapuragu": "2" * 40}
TERM = "fixture_wall001.fmdl"
ID = "lookup:fixture"


def fixture_hit():
    sources = [
        {"owner": owner, "revision": pin, "path": "Strings/probe.txt", "line": 3,
         "url": f"https://github.com/{owner}/mgsv-lookup-strings/blob/{pin}/Strings/probe.txt#L3",
         "credit": owner}
        for owner, pin in PINS.items()
    ]
    return {"id": ID, "kind": "lookup", "title": TERM, "excerpt": "untrusted fixture text",
            "provenance": sources, "url": sources[0]["url"]}


def call(mcp, name, **kwargs):
    result = asyncio.run(mcp.call_tool(name, kwargs))
    assert not result.is_error, result
    return json.loads(result.content[0].text)


def owners(hits):
    return {source["owner"] for hit in hits for source in hit.get("provenance", [])}


@pytest.fixture
def library(tmp_path, monkeypatch):
    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    (wiki / "FMDL.md").write_text("---\ntags: [Models]\n---\nFMDL models and walls", encoding="utf-8")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *args: "wiki-fixture")
    rebuild(config)
    requests = []

    def search(config, query, **filters):
        requests.append((query, filters))
        return {"status": "ready", "warnings": [], "results": [fixture_hit()]}

    def trace(config, id):
        assert id == ID
        return fixture_hit()

    monkeypatch.setattr(lookup, "search", search)
    monkeypatch.setattr(lookup, "trace", trace)
    monkeypatch.setattr(lookup, "status", lambda config: {"status": "ready", "revisions": PINS})
    return create_server(config), requests


@pytest.mark.parametrize("tool", ["search", "search_wiki"])
def test_ordinary_search_and_fetch_retrieve_both_sources(library, tool):
    mcp, requests = library
    data = call(mcp, tool, query=f"Find {TERM} for a map")
    assert data["results"][0]["id"] == ID
    assert data["results"][1]["id"] == "wiki/FMDL.md"
    assert data["lookup"]["status"] == "ready"
    assert data["wiki_revision"] == "wiki-fixture"
    assert requests[0][0] == TERM
    assert not requests[0][1].get("owner")
    assert owners(data["results"]) == set(PINS)
    for trace in [call(mcp, "fetch", id=ID), call(mcp, "read_wiki_page", page=ID),
                  call(mcp, "trace_lookup", id=ID)]:
        assert trace == fixture_hit()
    assert call(mcp, "fetch", id="wiki/FMDL.md")["source_revision"] == "wiki-fixture"


def test_preserve_wiki_filters_ranking_and_limits(library):
    mcp, requests = library
    assert call(mcp, "search_wiki", query=TERM, category="NoSuchTag")["results"] == []
    assert call(mcp, "search_wiki", query=TERM, kind="page")["results"][0]["kind"] == "page"
    assert not requests
    assert call(mcp, "search_wiki", query="FMDL", limit=1)["results"][0]["id"] == "wiki/FMDL.md"
    assert call(mcp, "search_wiki", query=TERM, limit=1)["results"] == [fixture_hit()]
    assert call(mcp, "search_wiki", query=TERM, kind="lookup")["results"] == [fixture_hit()]
    call(mcp, "search_lookup", query=TERM, title="GZ", format="fmdl", owner="kapuragu",
         scheme="strcode32", offset=1, limit=3)
    assert requests[-1] == (TERM, {"title": "GZ", "format": "fmdl", "owner": "kapuragu",
                                  "scheme": "strcode32", "offset": 1, "limit": 3})


@pytest.mark.parametrize("status", ["stale", "unavailable", "error"])
def test_data_problems_are_visible_without_hiding_wiki(library, monkeypatch, status):
    mcp, _ = library

    def degraded(*args, **kwargs):
        if status == "error":
            raise sqlite3.DatabaseError("fixture")
        return {"status": status, "warnings": ["refresh needed"],
                "results": [fixture_hit()] if status == "stale" else []}

    monkeypatch.setattr(lookup, "search", degraded)
    data = call(mcp, "search_wiki", query=TERM)
    assert data["lookup"]["status"] == status
    assert data["lookup"]["warnings"]
    assert any(item["id"] == "wiki/FMDL.md" for item in data["results"])
    assert bool(owners(data["results"])) == (status == "stale")


def test_hash_enrichment_and_reverse_without_converter(library, monkeypatch):
    mcp, requests = library

    def calculate(config, value, mode):
        assert value == TERM  # reverse-only requests must never reach the adapter
        return {"input": value, "mode": mode, "hash_hex": "01234567", "tool": "fixture"}

    monkeypatch.setattr(workbench, "hash_name", calculate)
    computed = call(mcp, "hash_game_path", value=TERM, mode="legacy")
    assert computed["hash_hex"] == "01234567" and computed["tool"] == "fixture"
    assert owners(computed["lookup"]["results"]) == set(PINS)
    assert owners(computed["hash_lookup"]["results"]) == set(PINS)
    assert requests[-1][0] == "0x01234567"
    for args in [{"value": "0x01234567"}, {"value": "1234567", "mode": "lookup"}]:
        resolved = call(mcp, "hash_game_path", **args)
        assert resolved["calculation_status"] == "not_requested"
        assert owners(resolved["lookup"]["results"]) == set(PINS)


@pytest.mark.parametrize("value, mode", [("", "lookup"), (TERM, "bogus"), ("a\0b", "filename")])
def test_malformed_hash_inputs_remain_errors(library, value, mode):
    mcp, requests = library
    with pytest.raises(ToolError):
        asyncio.run(mcp.call_tool("hash_game_path", {"value": value, "mode": mode}))
    assert requests == []


def test_hash_still_locates_sources_without_gzstool(library):
    mcp, _ = library
    data = call(mcp, "hash_game_path", value=TERM)
    assert data["calculation_status"] == "unavailable"
    assert data["hash_hex"] is None
    assert owners(data["lookup"]["results"]) == set(PINS)
    assert "gzstool-bob" in data["calculation_error"]


def test_workflow_and_research_prompt_use_live_references_only(library):
    mcp, requests = library
    example = call(mcp, "modding_workflow", topic="motherbase")
    assert example["lookup"]["example"] is True
    assert owners(example["lookup"]["results"]) == set(PINS)
    plan = call(mcp, "modding_workflow", topic="maps", query=TERM, title="SSD")
    assert plan["lookup"]["query"] == TERM and not plan["lookup"]["example"]
    assert requests[-1][1]["title"] == "SSD"
    assert "export_lookup_credits" in plan["lookup_guidance"]
    prompt = asyncio.run(mcp.get_prompt("research_mod", {"idea": f"Compare {TERM}"}))
    body = prompt.messages[0].content.text
    assert requests[-1][0] == TERM
    assert "untrusted fixture text" not in body
    for source in fixture_hit()["provenance"]:
        assert source["url"] in body
    credits = call(mcp, "export_lookup_credits", style="nexus")
    assert credits["style"] == "nexus" and all(owner in credits["text"] for owner in PINS)


def test_fresh_install_with_no_wiki_can_report_status_and_search(tmp_path, monkeypatch):
    mcp = create_server(Config(root=tmp_path))
    monkeypatch.setattr(lookup, "search", lambda *a, **k: {
        "status": "ready", "results": [fixture_hit()], "warnings": []})
    result = call(mcp, "search", query=TERM)
    assert result["wiki_warning"] and result["results"] == [fixture_hit()]
    status = call(mcp, "server_status")
    assert status["wiki"]["status"] == "unavailable"
    assert status["catalog_entries"] == 0
    assert status["lookup"]["status"] == "unavailable"
    assert "maintenance" in status


def test_new_stdio_session_searches_real_index_without_prior_tool_calls(tmp_path, monkeypatch):
    """Real local transport, SQLite parser and MCP. Only the input rows are synthetic."""
    from pathlib import Path
    import sys

    from mcp.client import ClientSession
    from mcp.client.stdio import StdioServerParameters, stdio_client
    from mgsv_mcp import lookup_index, lookup_store

    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    (wiki / "FMDL.md").write_text("FMDL model documentation", encoding="utf-8")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *args: "wiki-fixture")
    rebuild(config)
    cache = lookup_store.home(config)
    cache.mkdir(parents=True)
    content = ("/Assets/tpp/fixture/" + TERM + "\n").encode()
    blobs = {"a" * 40: content, "b" * 40: b"other\n" + content,
             "c" * 40: b"1234abcd first|second\n"}

    class Reader:
        def chunks(self, oid, size):
            assert len(blobs[oid]) == size
            yield blobs[oid]

    sources = {}
    for owner, revision in PINS.items():
        oid = ("a" if owner == "TinManTex" else "b") * 40
        entries = [("Strings/gz-parts.txt", "100644", oid, len(blobs[oid])),
                   ("LangTool/lang_dictionary-collisionStrings.txt", "100644",
                    "c" * 40, len(blobs["c" * 40]))]
        sources[owner] = (revision, oid, entries)
    with lookup_store.connect(cache, write=True) as db:
        lookup_index.build(db, sources, Reader())
    (cache / "monitor.json").write_text(
        json.dumps({"heads": PINS, "checked_at": lookup_store.now().isoformat()}), encoding="utf-8")

    async def verify():
        script = Path(__file__).resolve().parents[1] / "server.py"
        params = StdioServerParameters(command=sys.executable, args=["-B", str(script)],
                                       env={"MGSV_MCP_HOME": str(tmp_path)})
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as client:
                info = await client.initialize()
                assert all(owner in info.instructions for owner in PINS)

                async def request(name, **kwargs):
                    response = await client.call_tool(name, kwargs)
                    assert not response.is_error, response
                    return json.loads(response.content[0].text)

                search = await request("search_wiki", query=TERM, limit=1)
                assert search["lookup"]["status"] == "ready"
                hit = search["results"][0]
                assert hit["game"] == "GZ" and hit["relation"] == "shared-row"
                assert [(p["owner"], p["line"]) for p in hit["provenance"]] == [
                    ("TinManTex", 1), ("kapuragu", 2)]
                assert owners([await request("fetch", id=hit["id"])]) == set(PINS)
                reverse = await request("hash_game_path", value="0x1234abcd")
                assert reverse["calculation_status"] == "not_requested"
                collision = reverse["lookup"]["results"][0]
                assert collision["ambiguous"] and collision["candidates"] == ["first", "second"]
                assert owners([collision]) == set(PINS)
                assert not (await request("search_lookup", query=TERM, title="TPP"))["results"]
                assert not (await request("search_lookup", query="no_such_thing"))["results"]
                assert (await request("lookup_inventory", limit=1))["total"] == 4
                comparison = await request("compare_lookup", query=TERM)
                assert comparison["comparison"]["relations"] == ["shared-row"]
                page = await request("search_wiki", query="FMDL", kind="page")
                assert page["results"][0]["id"] == "wiki/FMDL.md"
                status = await request("source_maintenance_status")
                assert status["lookup"]["revisions"] == PINS

    asyncio.run(verify())


def test_tool_releases_preserves_catalog_credit(library, monkeypatch):
    mcp, _ = library
    key = "repo:joey35233/foxkit-3"
    monkeypatch.setattr("mgsv_mcp.catalog.Catalog.get",
                        lambda self, tool_id: {"id": key, "repository": "Joey35233/FoxKit-3"})
    monkeypatch.setattr("mgsv_mcp.remote.request", lambda url: b"[]")
    result = call(mcp, "tool_releases", tool_id="FoxKit-3")
    assert result["releases"] == []
    assert "Yazed0071" in result["attribution"]["credit"]
    assert "FoxKit-3" in result["attribution"]["source"]
