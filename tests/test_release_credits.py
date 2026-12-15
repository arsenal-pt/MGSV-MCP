"""Coverage checks independent of any live upstream or workstation state."""
import json
from pathlib import Path
import runpy
import shutil

import pytest

from mgsv_mcp import attribution

ROOT = Path(__file__).resolve().parents[1]
CHECKS = runpy.run_path(str(ROOT / "scripts/check_release.py"))


def test_source_credit_coverage():
    count = CHECKS["validate_credits"](ROOT)
    assert count == 229
    data = json.loads((ROOT / "additional-resources.json").read_bytes())
    for item in data["sources"] + data["web_references"]:
        credit = attribution.describe(item["id"])
        assert credit["source"].startswith("https://") and credit["credit"]
    assert "KnochenGott" in attribution.describe("mgsv-wiki", "wiki/Sight_Check_System.md")["credit"]
    assert "Yazed0071" in attribution.describe("repo:joey35233/foxkit-3")["credit"]
    assert "unknown321" in attribution.describe("repo:alicealys/tpp-server-emulator")["credit"]
    assert "Joey" in attribution.describe("repo:kapuragu/foxengine.translationtool")["credit"]
    assert not attribution.describe("future:unreviewed")["reviewed"]
    assert "Sergeanur" in attribution.describe("mgsv-qar-tool")["credit"]
    assert "youarebritish" in attribution.describe("mgsv-wiki", "wiki/FoxKit.md")["project"]["credit"]
    fork = attribution.describe("repo:tinmantex/gzstool")
    assert fork["lineage"]["parent"] == "BobDoleOwndU/GzsTool"
    assert fork["lineage"]["upstream"] == "Atvaark/GzsTool"
    assert attribution.describe("repo:josephzoeller/soc")["moved_to"]["github_id"] == 109474983
    assert attribution.describe("repo:ryochan7/ds4windows")["unavailable_at_review"]


def test_new_source_requires_credited_role(tmp_path):
    for name in ("additional-resources.json", "docs/tool-attribution.json", "docs/LOOKUP-CREDITS.md",
                 "docs/TOOL-AUTHORS.md", "CREDITS.md", "LICENSE-SCOPE.md"):
        target = tmp_path / name
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(ROOT / name, target)
    path = tmp_path / "additional-resources.json"
    registry = json.loads(path.read_bytes())
    registry["sources"].append({"id": "repo:example/new", "name": "New project"})
    path.write_text(json.dumps(registry), encoding="utf-8")
    with pytest.raises(ValueError, match="Uncredited source repo:example/new"):
        CHECKS["validate_credits"](tmp_path)


@pytest.mark.parametrize("entry", ["data/index.sqlite3", "docs/../../secrets.txt",
                                   "workspace/test.md", "config.local.json", "src/cache.txt"])
def test_package_manifest_rejects_private_material(tmp_path, entry):
    shutil.copyfile(ROOT / "VERSION", tmp_path / "VERSION")
    version = (tmp_path / "VERSION").read_text().strip()
    (tmp_path / "source-manifest.json").write_text(json.dumps(
        {"version": version, "files": [{"path": entry}]}))
    with pytest.raises(ValueError, match="release path|release source file"):
        CHECKS["validate_manifest"](tmp_path)
