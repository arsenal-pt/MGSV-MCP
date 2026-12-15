"""Export the current local catalog and additional source coverage as Markdown."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from mgsv_mcp import attribution
from mgsv_mcp.catalog import Catalog
from mgsv_mcp.config import Config
from mgsv_mcp.knowledge import Knowledge
from mgsv_mcp.supplements import cached, inventory


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def export():
    config = Config.load()
    status = Knowledge(config).status()
    catalog = Catalog(config).all()
    lines = ["# MGSV tool and reference catalog", "",
             f"Snapshot exported from wiki commit `{status['revision']}` and cached additional sources. {len(catalog)} entries. Only **executable-adapter** entries have callable converters.", "",
             "Thank you to the creators, maintainers and community researchers. [Detailed credits](CREDITS.md) and [role evidence](docs/SOURCE-CREDITS.md).", "",
             "| ID | Name | Integration | Credit | Evidence | Publisher/source |", "|---|---|---|---|---|---|"]
    for entry in catalog:
        evidence = (entry["wiki_pages"] + entry["source_pages"])[0]
        url = (entry["urls"] or [evidence])[0]
        credited = entry["attribution"]
        reference = credited.get("source") or evidence
        lines.append(f"| {cell(entry['id'])} | {cell(entry['name'])} | {entry['integration']} | {cell(credited['credit'])} | [Credit]({reference}) | [Source]({url}) |")
    (config.root / "TOOL_CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    items = inventory(config)
    cached_count = sum(s["cached_documents"] for s in items)
    web_count = sum(s["kind"] == "web-reference" for s in items)
    lines = ["# Additional MGSV resources", "",
             "The repositories and tool references are preserved in `additional-resources.json`, together with reviewed publisher sources and author wikis. This file describes the locally cached snapshot; use `list_additional_sources` for current retrieval times and coverage.", "",
             "Search both lookup collections and the documentation with `search` or `search_wiki`. Fetch a source summary using `resource:<source-id>`. `repository_source` reads any catalogued repository at a cited commit; it does not compile or run that project.", "",
             f"The index includes {len(items)} configured sources and {cached_count} cached source documents. These can include repository text and documentation bundled in pinned packages. {web_count} web references provide reviewed descriptions and links; any bundled documents are identified by their archive hash. NucleusGameFixes has no root README; its MGSV directories are available through source browsing. Profiles and topic pages supply discovery metadata rather than full repository mirrors.", "",
             "Run `python scripts/update_sources.py refresh` for routine updates. Refresh all GitHub source summaries with `python server.py sync-resources`, or select one source with `--source-id`. Wiki refreshes preserve these additions. Individual failures retain previous snapshots. Curated web references retain their actual review date; they are not scraped automatically. No emulator service or Unity/GUI editor is launched by indexing.", ""]
    for source in items:
        ref = attribution.describe(source["id"])
        evidence = ref.get("source", source["url"])
        lines.extend([f"## {source['name']}", "", f"ID: `{source['id']}` · [Source]({source['url']})", "", f"Credit — {ref['credit']}. [Evidence]({evidence})", "", source["summary"], "",
                      f"Origin: {source['origin']}. Cached documents: {source['cached_documents']}. Discovered repositories: {source['discovered_repositories']}.",
                      f"Coverage: `{source['coverage']}`. Retrieved: `{source['retrieved_at']}`. Revision (commit or package hash): `{source['revision'] or 'none'}`.", ""])
        if source["kind"] == "web-reference":
            lines.extend([f"Reviewed: {source['reviewed_at']}. {source['coverage_note']}", ""])
        snapshot = cached(config, source["id"])
        if source.get("include_pattern"):
            lines.extend([f"Profile relevance filter: `{source['include_pattern']}`. Unrelated projects are excluded from this profile listing.", ""])
        for doc in snapshot.get("documents", []):
            lines.append(f"- [{doc['path']}]({doc['url']}) — fetch ID: `source:{source['id']}/{doc['path']}`")
        if snapshot.get("documents"):
            lines.append("")
        if snapshot.get("repositories"):
            lines.append("Discovery results are local. Check each project's contributor history before using its work.")
            lines.append("")
    (config.root / "ADDITIONAL_RESOURCES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Exported {len(catalog)} catalog entries and {len(items)} source records.")


if __name__ == "__main__":
    export()
