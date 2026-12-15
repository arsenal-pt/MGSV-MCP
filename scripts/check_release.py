"""Validate the reviewed authorship register and an explicit source-only manifest."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from mgsv_mcp import __version__, lookup_credits


def require(condition, message):
    if not condition:
        raise ValueError(message)


def credit_page(records):
    lines = [
        "# Current source credits", "",
        "Thank you to the authors, maintainers, wiki editors and testers who share this work. "
        "Each entry links to a project or evidence for that role. Project credit cannot establish "
        "the individual discoverer of every name. A link grants no additional rights.", "",
        "See [lookup contributions](LOOKUP-CREDITS.md), [the historical tool index](TOOL-AUTHORS.md), "
        "[the structured register](tool-attribution.json) and [credit corrections](../CONTRIBUTING.md#credit-corrections).",
        "", "Reviewed " + records["current_review"] + ". The table includes the 55 configured sources, "
        "two additional catalog references, the Modding Wiki and its new guide.", "",
        "| Source | Credited roles | Evidence |", "| --- | --- | --- |"]
    for row in sorted(records["current"], key=lambda r: r["name"].casefold()):
        name = row["name"].replace("|", "\\|")
        people = row["credit"].replace("|", "\\|")
        lines.append(f"| {name} | {people} | [Source]({row['source']}) |")
    review = records["repository_review"]
    lines.extend([
        "", "## Original repositories and forks", "",
        f"We checked all {len(review['catalog_ids'])} repository entries against public GitHub metadata on "
        f"{review['date']}. The {len(review['forks'])} forks below link to the immediate parent and the upstream "
        "repository identified by GitHub. A fork can contain both inherited discoveries and new work. "
        "Use the [catalog](../TOOL_CATALOG.md) and the projects' own credits for individual roles.", "",
        "| Fork | Direct parent | Upstream project | Evidence |", "| --- | --- | --- | --- |"])
    for item in review["forks"].values():
        links = [f"[{item[k]}](https://github.com/{item[k]})" for k in ("repository", "parent", "upstream")]
        lines.append("| " + " | ".join(links) + f" | [GitHub record]({item['evidence']}) |")
    lines.extend(["", "## Moved or unavailable projects", "",
                  "These older links point to the same GitHub repository IDs as their current destinations.", ""])
    for key, item in review["redirects"].items():
        dest = item["destination"]
        lines.append(f"- [{key[5:]}](https://github.com/{key[5:]}) moved to [{dest}](https://github.com/{dest}) "
                     f"([repository {item['github_id']}](https://api.github.com/repos/{dest})).")
    lines.extend(["", "GitHub returned 404 for these historical references at review time. "
                  "We retained the earlier credits. The current locations and maintainers remain unverified.", ""])
    for key in review["unavailable"]:
        lines.append(f"- [{key[5:]}](https://github.com/{key[5:]})")
    return "\n".join(lines) + "\n"


def validate_credits(root):
    lookup_credits.validate_release(root)
    data = json.loads((root / "docs/tool-attribution.json").read_bytes())
    for section in ("entries", "current"):
        ids = set()
        for row in data[section]:
            key = row["id"]
            require(key not in ids, "Duplicate attribution " + key)
            ids.add(key)
            require(row["credit"].strip() and row["attribution_type"].strip() and
                    row["source"].startswith(("https://", "http://")), "Missing source credit " + key)
            if section == "current":
                require(row.get("license_note"), "Missing terms or uncertainty for " + key)
    current = {r["id"]: r for r in data["current"]}
    records = {r["id"]: r for r in data["entries"]} | current
    registry = json.loads((root / "additional-resources.json").read_bytes())
    for item in registry["sources"] + registry["web_references"]:
        key = item["id"]
        require(key in current and item.get("authors"), "Uncredited source " + key)
        row = current[key]
        if key.endswith("/mgsv-lookup-strings"):
            owner = item["repository"].split("/")[0]
            require(row["credit"] == lookup_credits.credit(owner, lookup_credits.REVIEWED[owner])["credit"],
                    "Lookup role mismatch " + key)
            for handle in [owner, "TinManTex", *lookup_credits.credit(owner, "")["contributors"]]:
                require(any(handle in a for a in item["authors"]), "Missing contributor " + handle)
        else:
            require(", ".join(item["authors"]) == row["credit"], "Credit drift " + key)
        if "reviewed_revision" in item:
            require(item["reviewed_revision"] == row.get("reviewed_revision")
                    and item["reviewed_revision"] in row["source"], "Credit revision drift " + key)
    catalog = (root / "TOOL_CATALOG.md").read_text(encoding="utf-8")
    table_ids = re.findall(r"^\| ([^|]+?) \|", catalog, re.M)[1:]
    require(len(table_ids) == len(set(table_ids)) and len(table_ids) >= 200, "Invalid catalog table")
    review = data["repository_review"]
    require(sorted(k for k in table_ids if k.startswith("repo:")) == review["catalog_ids"],
            "Recheck repository coverage and fork relationships")
    for key, info in review["forks"].items():
        require(key in records and key in review["catalog_ids"] and
                info["evidence"] == "https://api.github.com/repos/" + info["repository"],
                "Missing fork evidence " + key)
        for role in ("repository", "parent", "upstream"):
            owner = info[role].split("/")[0]
            require(owner and owner.casefold() in records[key]["credit"].casefold(),
                    "Missing " + role + " credit " + key)
    for key in table_ids:
        require(key in records, "Uncredited catalog entry " + key)
        line = next(line for line in catalog.splitlines() if line.startswith("| " + key + " |"))
        require(records[key]["credit"].replace("|", "\\|") in line, "Catalog credit missing " + key)
    require(credit_page(data) == (root / "docs/SOURCE-CREDITS.md").read_text(encoding="utf8"),
            "Regenerate docs/SOURCE-CREDITS.md with --render-credits")
    for name in ("README.md", "CREDITS.md", "CHANGELOG.md", "docs/RELEASE-0.4.0.md"):
        text = (root / name).read_text(encoding="utf-8")
        for label in ("TinManTex", "kapuragu", "LOOKUP-CREDITS.md"):
            require(label in text, f"Missing {label} in {name}")
    return len(table_ids)


def validate_manifest(root):
    manifest = json.loads((root / "source-manifest.json").read_bytes())
    require(manifest["version"] == __version__ == (root / "VERSION").read_text().strip(),
            "Release version mismatch")
    paths = set()
    for row in manifest["files"]:
        name = row["path"]
        rel = PurePosixPath(name)
        require(name not in paths and name.isascii() and re.fullmatch(r"[A-Za-z0-9._/-]+", name)
                and not rel.is_absolute() and ".." not in rel.parts and rel.as_posix() == name,
                "Invalid or duplicate release path " + name)
        require((len(rel.parts) == 1 or rel.parts[0] in {"docs", "scripts", "src", "tests"})
                and (name in {"LICENSE", "VERSION", ".gitignore", "requirements.lock"} or
                     rel.suffix in {".md", ".py", ".ps1", ".json", ".toml"})
                and name not in {"mcp.client.json", "config.local.json", "source-manifest.json"},
                "Not a release source file " + name)
        path = root / name
        require(path.resolve().is_relative_to(root.resolve()) and not path.is_symlink(), "Unexpected link")
        body = path.read_bytes()
        require(row["bytes"] == len(body) and row["sha256"] == hashlib.sha256(body).hexdigest(),
                "Manifest mismatch " + name)
        paths.add(name)
    required = {"CREDITS.md", "CONTRIBUTORS.md", "LICENSE-SCOPE.md", "LICENSE", "README.md",
                "docs/TOOL-AUTHORS.md", "docs/LOOKUP-CREDITS.md", "docs/SOURCE-CREDITS.md",
                "docs/tool-attribution.json", "additional-resources.json", "CHANGELOG.md",
                "docs/RELEASE-0.4.0.md", "src/mgsv_mcp/lookup_credits.py", "src/mgsv_mcp/attribution.py"}
    require(required <= paths, "Package missing credits, notices or distribution records")
    return sorted(paths | {"source-manifest.json"})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-credits", action="store_true")
    parser.add_argument("--zip", type=Path)
    args = parser.parse_args()
    if args.render_credits:
        meta = json.loads((ROOT / "docs/tool-attribution.json").read_bytes())
        (ROOT / "docs/SOURCE-CREDITS.md").write_bytes(credit_page(meta).encode())
        return
    count = validate_credits(ROOT)
    names = validate_manifest(ROOT)
    if args.zip:
        with zipfile.ZipFile(args.zip, "x", compression=zipfile.ZIP_DEFLATED) as archive:
            for name in names:
                archive.write(ROOT / name, "MGSV-MCP-" + __version__ + "/" + name)
    print(f"{__version__}: {count} catalog entries credited, {len(names)} source files verified")


if __name__ == "__main__":
    main()
