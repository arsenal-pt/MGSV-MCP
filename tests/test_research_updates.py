import json
from pathlib import Path

from mgsv_mcp.config import Config
from mgsv_mcp.catalog import Catalog
from mgsv_mcp.knowledge import Knowledge, rebuild
from mgsv_mcp.workflows import workflow


def library(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "additional-resources.json").read_text(encoding="utf-8"))
    selected = {"foxbrowser", "imb-motherbase-research", "repo:wannabecoderluc/foxre-wiki"}
    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    for name in ["FRT", "NAV2"]:
        (wiki / (name + ".md")).write_text("# " + name + "\n", encoding="utf-8")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *args: "wiki-fixture")
    chosen = {key: [s for s in manifest.get(key, []) if s["id"] in selected]
              for key in ["sources", "web_references"]}
    (tmp_path / "additional-resources.json").write_text(
        json.dumps({"schema_version": 1, **chosen}), encoding="utf-8")
    profiles = json.loads((root / "tool-profiles.json").read_text(encoding="utf-8"))
    (tmp_path / "tool-profiles.json").write_text(
        json.dumps({"foxbrowser": profiles["foxbrowser"]}), encoding="utf-8")
    rebuild(config)
    return config


def test_manual_foxbrowser_reference_is_searchable_without_executable(tmp_path, monkeypatch):
    config = library(tmp_path, monkeypatch)
    kb = Knowledge(config)
    assert any(r["id"] == "resource:foxbrowser" for r in kb.search("FoxBrowser")["results"])
    doc = kb.fetch("resource:foxbrowser")
    assert doc["source_url"] == "https://www.nexusmods.com/metalgearsolidvtpp/mods/2531"
    assert doc["source_revision"] is None
    entry = Catalog(config).get("Fox Browser")
    assert entry["id"] == "foxbrowser"
    assert entry["execution_supported"] is False
    assert entry["installed"] is None
    assert "executable" not in entry


def test_motherbase_workflow_resolves_its_pinned_research_and_sources(tmp_path, monkeypatch):
    config = library(tmp_path, monkeypatch)
    kb = Knowledge(config)
    doc = kb.fetch("resource:imb-motherbase-research")
    assert doc["source_revision"] == "8afd8fbde553563e26d7e704482d3c411e441f9a"
    assert "/8afd8fbde553563e26d7e704482d3c411e441f9a/" in doc["source_url"]
    assert any(r["id"] == doc["id"] for r in kb.search("physical walking")["results"])
    plan = workflow(kb, "motherbase")
    assert plan["workflow"] == "motherbase"
    assert not any(r.get("search_required") for r in plan["references"])
    assert {"resource:imb-motherbase-research", "resource:repo:wannabecoderluc/foxre-wiki",
            "resource:foxbrowser", "wiki/FRT.md", "wiki/NAV2.md"} == {r["id"] for r in plan["references"]}
