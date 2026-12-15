"""Attribution travels with public results. Keep historical and current roles distinct."""
from functools import lru_cache
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


@lru_cache(maxsize=1)
def _records():
    source = ROOT / "docs/tool-attribution.json"
    if not source.exists():
        return {}
    data = json.loads(source.read_text(encoding="utf-8"))
    records = {row["id"]: row for row in [*data["entries"], *data["current"]]}
    review = data["repository_review"]
    for key, info in review["forks"].items():
        records[key]["lineage"] = info
    for key, info in review["redirects"].items():
        records[key]["moved_to"] = info
    for key in review["unavailable"]:
        records[key]["unavailable_at_review"] = review["date"]
    return records


def describe(key, document="", revision=""):
    records = _records()
    row = records.get(key, {})
    if key == "mgsv-wiki" and document == "wiki/Sight_Check_System.md":
        row = records.get("mgsv-wiki:sight-check", row)
    if not row:
        return {"credit": "Creator credit pending review. Consult the linked upstream source.",
                "reviewed": False}
    pin = row.get("reviewed_revision", "")
    result = {
            "credit": row["credit"], "source": row["source"],
            "basis": row["attribution_type"], "reviewed_revision": pin or None,
            "reviewed_at": row.get("reviewed_at"),
            "revision_matches_review": pin == revision if pin and revision else None}
    for field in ("lineage", "moved_to", "unavailable_at_review", "license_note"):
        if field in row:
            result[field] = row[field]
    if key == "mgsv-wiki":
        # A guide's editors and the creators of a tool it describes have separate roles.
        project = {
            "wiki/FoxKit.md": "foxkit", "wiki/GzsTool.md": "gzstool",
            "wiki/FMDL_Studio_V2.md": "fmdl-studio-v2", "wiki/IHHook.md": "ihhook",
            "wiki/V_Framework/V_Framework.md": "v-framework",
            "wiki/Metal_Gear_Solid_V_Save_Manager.md": "metal-gear-solid-v-save-manager",
        }.get(document)
        if project:
            result["project"] = describe(project)
    return result
