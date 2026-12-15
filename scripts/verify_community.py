"""Verify the currently reviewed community corpus through a real MCP stdio client."""
import asyncio
import os
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from mcp.client import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

ROOT = Path(__file__).resolve().parents[1]


def payload(result):
    values = [json.loads(c.text) for c in result.content if c.type == "text"]
    assert values, "Missing JSON tool content"
    return values[0] if len(values) == 1 else values


async def verify():
    manifest = json.loads((ROOT / "additional-resources.json").read_text(encoding="utf-8"))
    expected = [s for s in manifest["sources"] if s.get("origin") == "community-update-2026-12-01"]
    params = StdioServerParameters(
        command=sys.executable, args=[str(ROOT / "server.py")],
        env={"MGSV_MCP_HOME": os.environ.get("MGSV_MCP_HOME", str(ROOT)), "PYTHONIOENCODING": "utf-8"})
    checks = []
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as client:
            info = await client.initialize()
            async def call(name, arguments):
                response = await client.call_tool(name, arguments)
                assert not response.is_error, (name, response)
                return payload(response)
            sources = await call("list_additional_sources", {})
            by_id = {s["id"]: s for s in sources}
            fox = by_id["repo:wannabecoderluc/foxre-wiki"]
            assert fox["revision"] == "6923a407ccc66237823f42f5a7b03219a93090ad"
            assert fox["cached_documents"] == 83 and fox["cached_redirects"] == 13
            for source in expected:
                observed = by_id[source["id"]]
                assert observed["revision"] == source["reviewed_revision"], source["id"]
                doc = await call("read_wiki_page", {"page": "source:" + source["id"] + "/README.md", "max_lines": 5})
                assert doc["source_revision"] == source["reviewed_revision"], source["id"]
                assert "/" + source["reviewed_revision"] + "/" in doc["source_url"]
                tool = await call("get_modding_tool", {"tool_id": source["id"]})
                assert tool["execution_supported"] is False
                assert tool["authors"] == source["authors"]
                assert tool["reviewed_revision"] == source["reviewed_revision"]
            checks.append("All 16 new repository sources are cached/cited/credited; none claims a new executable adapter")
            queries = [("buildmgsv", "repo:captainzero93/fox_parser"),
                       ("smallPoolFallback", "repo:captainzero93/mgsv-texturestreamerfixes"),
                       ("Obj2Nav2", "repo:oldbanana12/obj2nav2"),
                       ("GeomsParser", "repo:oldbanana12/geomsparser"),
                       ("TwpfTool", "repo:kapuragu/twpfxmltool"),
                       ("Ventos", "web:ventos/tower")]
            for query, source_id in queries:
                found = await call("search_wiki", {"query": query, "limit": 50})
                assert any(r["source_id"] == source_id for r in found["results"]), (query, source_id)
            checks.append("Format/texture/NAV2/GEOMS/TWPF and map-method knowledge is searchable")
            for alias in ["V_Framework_Lua_API", "V_Framework_Custom_Outfits", "V_Framework_Custom_Weapons"]:
                doc = await call("read_wiki_page", {"page": "https://mgsvmoddingwiki.github.io/" + alias + "/", "max_lines": 3})
                assert doc["source_revision"] == "9eb6b498d41a5957afc883630b78fb44f4ccd422"
            preset = await call("read_wiki_page", {"page": "assets/Fox Conversion Settings.wwu", "max_lines": 5})
            assert preset["kind"] == "attachment"
            assert preset["source_revision"] == "9eb6b498d41a5957afc883630b78fb44f4ccd422"
            checks.append("Old V Framework URLs resolve after migration; authored WWU preset is indexed as text")
            for query in ["GzsTool", "BossQuiet2"]:
                assert (await call("search_wiki", {"query": query}))["results"]
            status = await call("server_status", {})
            assert len(status["executable_adapters"]) == 20
            tool_list = await client.list_tools()
            resources = await client.list_resources()
            prompts = await client.list_prompts()
            return {"verified_at": datetime.now(timezone.utc).isoformat(),
                    "server_version": info.server_info.version, "tools": len(tool_list.tools),
                    "resources": len(resources.resources), "prompts": len(prompts.prompts),
                    "wiki": status["wiki"], "catalog_entries": status["catalog_entries"],
                    "new_repository_sources": len(expected), "checks": checks,
                    "upstream_tools_executed": False, "native_gameplay_proof": False,
                    "network_source_browsing_tested": False,
                    "network_note": "Cached retrieval is tested. Anonymous GitHub REST requests can hit quota limits; no retry/authentication claim."}


if __name__ == "__main__":
    result = asyncio.run(verify())
    target = Path(os.environ.get("MGSV_MCP_HOME", ROOT)) / "data/community-verification.json"
    target.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
