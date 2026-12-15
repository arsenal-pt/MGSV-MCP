"""Offline checks for attribution, pinned evidence and downstream credit exports."""

import json
from pathlib import Path
import shutil

import pytest

from mgsv_mcp.lookup_credits import REVIEWED, credit, export, validate_release

ROOT = Path(__file__).resolve().parents[1]


def test_original_and_fork_have_distinct_roles_and_historical_credits():
    original = credit("tinmantex", REVIEWED["TinManTex"])
    fork = credit("kapuragu", REVIEWED["kapuragu"])
    assert original["role"] == "original repository creator and maintainer"
    assert {"youarebritish", "secaproject", "unknown321"} <= set(original["contributors"])
    assert "emoose" in original["acknowledgments"]
    assert "fork" in fork["role"]
    assert fork["original"] == "TinManTex"
    assert "TinManTex" in fork["credit"]
    assert "unknown321" in fork["contributors"]
    assert "retali8" in fork["acknowledgments"]
    for row in (original, fork):
        assert row["review_current"]
        assert row["url"].endswith(row["revision"])
        assert "No license identified" in row["license"]
        assert row["revision"] in row["evidence"]["project"]
        assert "#L1-L16" in row["evidence"]["project"]


@pytest.mark.parametrize("style,marker", [
    ("markdown", "### MGSV"), ("nexus", "[url=https://github.com/"), ("devlog", " — https://github.com/"),
])
def test_export_preserves_both_pins_credits_and_uncertainty(style, marker):
    report = export(REVIEWED, style)
    assert report["style"] == style and not report["incomplete"]
    assert marker in report["text"]
    assert len(report["sources"]) == 2
    for row in report["sources"]:
        for name in [row["credit"], row["url"], row["license"], *row["acknowledgments"]]:
            assert name in report["text"]


def test_missing_and_unreviewed_pins_never_claim_review():
    new = "f" * 40
    out = export({"kapuragu": new})
    assert out["incomplete"] and all(not row["review_current"] for row in out["sources"])
    assert "Snapshot unavailable" in out["text"] and "Unreviewed revision" in out["text"]
    assert new in out["text"] and all(pin in out["text"] for pin in REVIEWED.values())
    assert out["sources"][0]["revision"] == ""
    assert out["sources"][1]["revision"] == new
    assert export({})["text"].count("Snapshot unavailable") == 2


def test_export_rejects_unknown_metadata_and_markup_injection():
    with pytest.raises(ValueError):
        export(REVIEWED, "html")
    with pytest.raises(ValueError):
        export({"unreviewed": ""})
    with pytest.raises(ValueError):
        export({"kapuragu": "", "Kapuragu": ""})
    with pytest.raises(ValueError):
        export({"TinManTex": "a" * 40 + "[/url]"})


def test_release_contains_reviewed_evidence():
    validate_release(ROOT)


@pytest.mark.parametrize("damage", ["credit", "link", "duplicate", "role", "license"])
def test_packaging_rejects_incomplete_attribution(tmp_path, damage):
    for name in ["docs/LOOKUP-CREDITS.md", "docs/TOOL-AUTHORS.md", "CREDITS.md", "LICENSE-SCOPE.md",
                 "docs/tool-attribution.json"]:
        dest = tmp_path / name
        dest.parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
    source = tmp_path / "docs/tool-attribution.json"
    data = json.loads(source.read_text(encoding="utf-8"))
    entry = next(x for x in data["entries"] if x["id"] == "repo:kapuragu/mgsv-lookup-strings")
    if damage == "credit":
        entry["credit"] = "omitted"
    elif damage == "link":
        del entry["contribution_evidence"]["unknown321"]
    elif damage == "duplicate":
        data["entries"].append(entry)
    elif damage == "role":
        entry["lookup"]["role"] = "original author"
    else:
        (tmp_path / "LICENSE-SCOPE.md").write_text("", encoding="utf-8")
    source.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        validate_release(tmp_path)
