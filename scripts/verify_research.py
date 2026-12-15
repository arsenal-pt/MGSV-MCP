"""Verify indexed research over real stdio MCP, without converters or game actions."""
import asyncio
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from mcp.client import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client
from mgsv_mcp.config import Config
from mgsv_mcp import __version__
from verify_sources import payload


async def verify():
    config = Config.load()
    params = StdioServerParameters(
        command=sys.executable, args=[str(ROOT / "server.py")],
        env={"MGSV_MCP_HOME": str(config.root)})
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as client:
            info = await client.initialize()
            assert info.server_info.version == __version__
            tools = (await client.list_tools()).tools
            assert len(tools) == 32
            assert len((await client.list_resources()).resources) == 2
            assert len((await client.list_prompts()).prompts) == 1
            async def call(name, arguments):
                result = await client.call_tool(name, arguments)
                assert not result.is_error, (name, result)
                return payload(result)
            inventory = await call("list_additional_sources", {})
            fox = next(s for s in inventory if s["id"] == "repo:wannabecoderluc/foxre-wiki")
            assert fox["documentation_coverage"]["complete"] is True, "Sync FoxRE documentation first."
            assert len(fox["revision"]) == 40
            doc = await call("read_wiki_page", {
                "page": "source:repo:wannabecoderluc/foxre-wiki/docs/library/mcp-server.md",
                "max_lines": 5})
            assert doc["source_revision"] == fox["revision"]
            assert doc["aliases"]
            alias = await call("read_wiki_page", {"page": doc["aliases"][-1], "max_lines": 5})
            assert alias["id"] == doc["id"]
            results = await call("search_wiki", {"query": "FoxBrowser", "kind": "resource"})
            assert any(r["id"] == "resource:foxbrowser" for r in results["results"])
            browser = await call("get_modding_tool", {"tool_id": "Fox Browser"})
            assert browser["id"] == "foxbrowser" and browser["execution_supported"] is False
            owned = await call("read_wiki_page", {"page": "resource:imb-motherbase-research"})
            assert owned["source_revision"] == "8afd8fbde553563e26d7e704482d3c411e441f9a"
            plan = await call("modding_workflow", {"topic": "motherbase"})
            assert all(not r.get("search_required") for r in plan["references"])
            status = await call("server_status", {})
            assert len(status["executable_adapters"]) == 20
            return {"version": info.server_info.version, "tools": len(tools), "resources": 2,
                    "prompts": 1, "adapters": 20, "foxreRevision": fox["revision"],
                    "foxreDocuments": fox["cached_documents"],
                    "foxreRedirects": fox["cached_redirects"],
                    "canonicalAliasResolved": True, "foxBrowserReferenceOnly": True,
                    "ownedResearchRevision": owned["source_revision"],
                    "motherbaseWorkflowReferencesResolved": True,
                    "nativeConverterOrGameActions": False}


if __name__ == "__main__":
    print(json.dumps(asyncio.run(verify()), indent=2))
