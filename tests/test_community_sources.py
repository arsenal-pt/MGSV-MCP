import json
from pathlib import Path

import pytest

from mgsv_mcp import supplements
from mgsv_mcp.catalog import ADAPTERS, Catalog, community_catalog_policy
from mgsv_mcp.config import Config
from mgsv_mcp.knowledge import Knowledge, rebuild

REVIEW = "a" * 40
SNAPSHOT = "b" * 40
SOURCE = "repo:community/tool"


@pytest.fixture
def community_library(tmp_path, monkeypatch):
    config = Config(root=tmp_path)
    wiki = config.upstream / "wiki"
    wiki.mkdir(parents=True)
    (wiki / "Prior.md").write_text(
        "# Prior\nExisting research https://github.com/Arsenal-pt/existing-research\n", encoding="utf-8")
    monkeypatch.setattr("mgsv_mcp.knowledge.git", lambda *args: "wiki123")
    source = {"id": SOURCE, "kind": "repository", "repository": "Community/Tool",
              "name": "Community tool", "url": "https://github.com/Community/Tool",
              "origin": "community-update-2026-12-01", "tags": ["Community Tools"],
              "summary": "Reviewed source, not a local runtime test.",
              "authors": ["Example creator"], "license_note": "Example license reviewed at the editorial commit.",
              "requirements": ["Example host requirement"], "limitations": ["No local execution proof"],
              "reviewed_revision": REVIEW,
              "reviewed_source_url": "https://github.com/Community/Tool/blob/" + REVIEW + "/README.md"}
    owned = {"id": "owned-research", "kind": "web-reference", "name": "Approved owned research",
             "url": "https://github.com/arsenal-pt/immersive-mother-base", "origin": "approved-prior-research",
             "tags": ["Owned Research"], "summary": "Existing approved research stays available.",
             "reviewed_at": "2026-11-30", "coverage_note": "Prior approved source"}
    manifest = {"schema_version": 1, "sources": [source], "web_references": [owned],
                "community_catalog_policy": {
                    "excluded_repository_owners": ["Arsenal4242", "Arsenal-pt", "arsenalpt"],
                    "source_ids": [SOURCE],
                    "preserved_catalog_ids": ["repo:arsenalpt/approved-prior"]}}
    (tmp_path / "additional-resources.json").write_text(json.dumps(manifest), encoding="utf-8")
    body = "# Source\n" + "\n".join(
        "https://github.com/" + owner + "/new-tool" for owner in ["ArSeNaL4242", "ARSENAL-PT", "ArSeNaLpT"])
    body += "\nhttps://github.com/arsenalpt/approved-prior\nhttps://github.com/OtherAuthor/UsefulTool\n"
    supplements.save_snapshot(config, SOURCE, {"source_id": SOURCE, "revision": SNAPSHOT,
        "documents": [{"path": "README.md", "body": body,
                       "url": "https://github.com/Community/Tool/blob/" + SNAPSHOT + "/README.md"}]})
    rebuild(config)
    return config, source, body


@pytest.mark.parametrize("owner", ["arsenal4242", "arsenal-pt", "arsenalpt"])
def test_only_new_scoped_owned_tools_are_filtered(community_library, owner):
    config, _, body = community_library
    ids = {e["id"] for e in Catalog(config).all()}
    assert "repo:" + owner + "/new-tool" not in ids
    assert "repo:arsenalpt/approved-prior" in ids
    assert "repo:arsenal-pt/existing-research" in ids
    assert "repo:arsenal-pt/immersive-mother-base" in ids
    assert "repo:otherauthor/usefultool" in ids
    kb = Knowledge(config)
    doc = kb.fetch("source:" + SOURCE + "/README.md")
    assert all(url in doc["text"] for url in body.splitlines() if url.startswith("https://"))
    assert len(kb.page_links(doc["id"])["links"]) == 5
    assert kb.fetch("resource:owned-research")["source_id"] == "owned-research"


def test_review_credit_and_limits_are_retrievable_without_promoting_snapshot_head(community_library):
    config, source, _ = community_library
    kb = Knowledge(config)
    summary = kb.fetch("resource:" + SOURCE)
    assert "Example creator" in summary["text"]
    assert "Example license" in summary["text"]
    assert "Example host requirement" in summary["text"]
    assert "No local execution proof" in summary["text"]
    assert "Curated review revision: " + REVIEW in summary["text"]
    assert summary["source_revision"] == SNAPSHOT
    assert kb.search("Example creator")["results"]
    tool = Catalog(config).get(SOURCE)
    assert tool["authors"] == source["authors"]
    assert tool["reviewed_revision"] == REVIEW
    assert tool["source_revision"] == SNAPSHOT
    assert tool["execution_supported"] is False
    assert tool["installed"] is None


@pytest.mark.parametrize("policy", [[], {"excluded_repository_owners": "Arsenal4242"},
    {"excluded_repository_owners": ["../Arsenal4242"]}, {"source_ids": [None]}])
def test_malformed_community_policy_is_rejected_before_catalog_write(tmp_path, policy):
    config = Config(root=tmp_path)
    (tmp_path / "additional-resources.json").write_text(
        json.dumps({"schema_version": 1, "sources": [], "community_catalog_policy": policy}), encoding="utf-8")
    with pytest.raises(ValueError, match="Community|community"):
        community_catalog_policy(config)
    assert not (config.data / "catalog.json").exists()


def test_community_manifest_preserves_existing_research_and_has_no_new_owned_tools():
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "additional-resources.json").read_text(encoding="utf-8"))
    sources = manifest["sources"] + manifest["web_references"]
    new = [s for s in sources if s.get("origin") == "community-update-2026-12-01"]
    assert len(new) == 19
    assert sum(s["kind"] == "repository" for s in new) == 16
    blocked = {"arsenal4242", "arsenal-pt", "arsenalpt"}
    assert all(s["repository"].split("/")[0].casefold() not in blocked
               for s in new if s["kind"] == "repository")
    owned = next(s for s in sources if s["id"] == "imb-motherbase-research")
    assert owned["reviewed_revision"] == "8afd8fbde553563e26d7e704482d3c411e441f9a"
    fox = next(s for s in sources if s["id"] == "repo:wannabecoderluc/foxre-wiki")
    assert len(set(fox["documents"])) == 82
    assert fox["reviewed_revision"] == "6923a407ccc66237823f42f5a7b03219a93090ad"
    parser = next(s for s in new if s["id"] == "repo:captainzero93/fox_parser")
    assert {"HANDOFF_GZ_ANIM.md", "IHHOOK_TEXTURE_OVERRIDE.md", "MOG_FORMAT.md", "MOTIONPOINTS.md",
            "MTAR_FORMAT.md", "MgsvModBldr.Tools.Ui/FORMATS.md"} <= set(parser["documents"])
    assert len(ADAPTERS) == 20


def test_wwu_preset_is_read_only_text_with_its_own_wiki_revision(tmp_path, monkeypatch):
    config = Config(root=tmp_path)
    (config.upstream / "wiki").mkdir(parents=True)
    (config.upstream / "wiki/Test.md").write_text("# Test", encoding="utf-8")
    preset = config.upstream / "assets/Fox Conversion Settings.wwu"
    preset.parent.mkdir(parents=True)
    preset.write_text('<?xml version="1.0"?><Preset SeekTable="true" Granularity="8192"/>', encoding="utf-8")
    def git(_, *args):
        return "wiki123" if args == ("rev-parse", "HEAD") else "assets/Fox Conversion Settings.wwu"
    monkeypatch.setattr("mgsv_mcp.knowledge.git", git)
    rebuild(config)
    kb = Knowledge(config)
    result = kb.search("SeekTable")["results"][0]
    assert result["kind"] == "attachment"
    assert result["source_revision"] == "wiki123"
    assert "/wiki123/assets/Fox%20Conversion%20Settings.wwu" in result["source_url"]
    assert "Granularity" in kb.fetch(result["id"])["text"]
    assert kb.status()["text_attachments_indexed"] == 1
