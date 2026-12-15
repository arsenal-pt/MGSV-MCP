"""Check both lookup sources in a new stdio server without launching any converters.

Run with the Python environment used for the server. Set MGSV_MCP_HOME to an
already populated local installation if testing a second copy of the source.
Only compact verification metadata is printed. No lookup data is exported.
"""
import asyncio
import json
import sys
from pathlib import Path

from mcp.client import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

from verify_sources import payload

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from mgsv_mcp import __version__
from mgsv_mcp.config import Config
from mgsv_mcp.workflows import LOOKUP_EXAMPLES, WORKFLOWS

OWNERS = {"TinManTex", "kapuragu"}
ASSET = "ssdb_buld006_wall001.fmdl"
HASH = "0x100007a3efdcc"


def verify_citations(rows, pins, source_file):
    origins = [p for row in rows for p in row.get("provenance", []) if p["path"] == source_file]
    assert {p["owner"] for p in origins} == OWNERS, f"Missing dual citations for {source_file}"
    for src in origins:
        owner, revision, line = src["owner"], src["revision"], src["line"]
        assert revision == pins[owner] and src["credit"] and line > 0
        assert src["url"] == f"https://github.com/{owner}/mgsv-lookup-strings/blob/{revision}/{source_file}#L{line}"
    return origins


async def verify():
    root = Config.load().root
    params = StdioServerParameters(command=sys.executable, args=[str(ROOT / "server.py")],
                                   env={"MGSV_MCP_HOME": str(root)})
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as client:
            info = await client.initialize()
            assert info.server_info.version == __version__
            assert all(owner in info.instructions for owner in OWNERS)
            tools = {tool.name: tool for tool in (await client.list_tools()).tools}
            for name in ("search_lookup", "compare_lookup", "trace_lookup", "lookup_inventory",
                         "lookup_status", "source_maintenance_status", "export_lookup_credits"):
                assert tools[name].annotations.read_only_hint

            async def call(name, **kwargs):
                result = await client.call_tool(name, kwargs)
                assert not result.is_error, name
                return payload(result)

            status = await call("lookup_status")
            assert status["status"] == "ready", "Refresh the lookup index before verification."
            pins = status["revisions"]
            assert all(len(pins[o]) == 40 for o in OWNERS)
            for name in ("search", "search_wiki"):
                data = await call(name, query=ASSET)
                assert data["results"][0]["kind"] == "lookup"
                citations = verify_citations(data["results"], pins, "Strings/ssd-fox2.txt")
                key = data["results"][0]["id"]
                assert (await call("fetch", id=key)) == (await call("trace_lookup", id=key))

            data = await call("hash_game_path", value=HASH)
            assert data["calculation_status"] == "not_requested"
            verify_citations(data["lookup"]["results"], pins, "GzsTool/qar_dictionary_PathCode64_HashStringMatches.txt")
            assert set(LOOKUP_EXAMPLES) == set(WORKFLOWS)
            for topic in WORKFLOWS:
                workflow = await call("modding_workflow", topic=topic)
                for ref in workflow["references"]:
                    assert not ref.get("search_required"), ref["title"]
                    assert ref["source_url"] and ref["attribution"]["credit"] and ref["attribution"]["source"]
                    if ref["id"] == "resource:foxbrowser":
                        assert ref["attribution"]["reviewed_at"] and "HeyImBlue5909" in ref["attribution"]["credit"]
                    else:
                        assert ref["source_revision"], ref["id"]
                evidence = workflow["lookup"]
                assert evidence["status"] == "ready" and evidence["example"]
                rows = evidence["results"]
                assert {p["owner"] for row in rows for p in row["provenance"]} == OWNERS, topic
                if topic == "motherbase":
                    verify_citations(rows, pins, "Strings/tpp-fox2.txt")
            plan = await call("modding_workflow", topic="maps", title="GZ", query="gntn_door003.fmdl")
            verify_citations(plan["lookup"]["results"], pins, "Strings/gz-parts.txt")
            prompt = await client.get_prompt("research_mod", {"idea": f"Check {ASSET}"})
            text = prompt.messages[0].content.text
            assert all(src["url"] in text for src in citations)
            wiki = await call("search_wiki", query="Hash Wrangling", kind="page", limit=1)
            assert wiki["results"][0]["id"] == "wiki/Hash_Wrangling.md"
            listing = await call("list_modding_tools", query="FoxKit")
            assert listing["tools"] and all(row["attribution"]["credit"] for row in listing["tools"])
            sight = await call("read_wiki_page", page="wiki/Sight_Check_System.md", max_lines=1)
            assert all(name in sight["attribution"]["credit"] for name in ("KnochenGott", "chocmake"))
            fox = await call("read_wiki_page", page="source:repo:wannabecoderluc/foxre-wiki/docs/formats/qar.md",
                             max_lines=1)
            assert "WannabeCoderLuc" in fox["attribution"]["credit"]
            links = await call("wiki_links", page="wiki/FoxKit.md")
            assert "youarebritish" in links["attribution"]["project"]["credit"]
            resources = (await call("external_resources", query="github.com", limit=3))["resources"]
            assert resources and all(item["source_attribution"]["credit"] for item in resources)
            assert (await call("wiki_assets", limit=1))["source_attribution"]["credit"]
            collision = await call("compare_lookup", query="0xf73297b2")
            assert collision["comparison"]["ambiguous"]
            for style in ("markdown", "nexus", "devlog"):
                credits = await call("export_lookup_credits", style=style, lookup_ids=[key])
                assert set(credits["citations"]) == {p["url"] for p in citations}
                assert all(url in credits["text"] for url in credits["citations"])
                assert all(owner in credits["text"] and pins[owner] in credits["text"] for owner in OWNERS)
            return {"version": info.server_info.version, "tools": len(tools), "revisions": pins,
                    "wiki_revision": wiki["wiki_revision"], "dual_source_checks": [
                        "search", "search_wiki", "hash_game_path", "motherbase", "maps/GZ",
                        "research_mod", "export_lookup_credits"],
                    "workflow_defaults_verified": list(LOOKUP_EXAMPLES),
                    "credit_checks": ["list_modding_tools", "workflow references", "Sight Check", "FoxRE"],
                    "ambiguous_hash_verified": True, "trace_and_fetch_agree": True, "converter_or_game_actions": False}


if __name__ == "__main__":
    print(json.dumps(asyncio.run(verify()), indent=2))
