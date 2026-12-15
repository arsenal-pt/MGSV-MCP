"""Reviewed repository credits. No lookup rows or untrusted text become templates."""

import json
from pathlib import Path
import re

ORIGINAL = "TinManTex"
FORK = "kapuragu"
REVIEWED = {
    ORIGINAL: "0d50b08a0e348e270abfff1c97cebf4454ac2b83",
    FORK: "5762c20fb248fcef67946e0869704fabb99893eb",
}
# Keep the historical review independent of the locally indexed commits. A source
# refresh must never confer review or permission on newly fetched material.
_ROLES = {
    ORIGINAL: "original repository creator and maintainer",
    FORK: "fork maintainer and contributor",
}
_CONTRIBUTORS = {
    ORIGINAL: ("youarebritish", "secaproject", "unknown321"),
    FORK: ("unknown321",),
}
# Preserve distinct spellings in upstream records without inferring identities.
_ACKNOWLEDGMENTS = {
    ORIGINAL: (
        "meowsandstuff", "meowsanstuff", "cap", "lambda", "Half Way Lambda", "bob", "morb",
        "Morbidslinky", "caplag", "callibratedmisshap", "Trikzme", "sai",
        "emoose", "Mana", "MGSV-QAR-Dictionary-Project contributors", "bobdoleowndu",
    ),
    FORK: ("Bob", "Joey", "joey", "sai", "retali8", "Highflex", "unknown"),
}
_RELATED = {
    "cstBipBop (dictionary generation methods)": "Wrangling%20Hashes.txt#L93-L100",
    "kapuragu (RdfTool) and TinManTex (tool fork)": "rdf/Info.txt#L2-L4",
    "kapuragu (SpchTool) and TinManTex (tool fork)": "spch/Info.txt#L2-L6",
}
_LICENSE = "No license identified at the reviewed pins. No redistribution permission inferred."


def _owner(value: str) -> str:
    for owner in REVIEWED:
        if isinstance(value, str) and value.casefold() == owner.casefold():
            return owner
    raise ValueError("Expected TinManTex or kapuragu")


def _url(owner: str) -> str:
    return f"https://github.com/{owner}/mgsv-lookup-strings"


def credit(owner: str, revision: str) -> dict:
    """Describe one source. An empty revision denotes an unavailable snapshot."""
    owner = _owner(owner)
    if not isinstance(revision, str) or (revision and not re.fullmatch("[0-9a-fA-F]{40}", revision)):
        raise ValueError("Expected a full Git commit ID or an empty revision")
    revision = revision.lower()
    reviewed = REVIEWED[owner]
    base = _url(owner)
    line = f"{owner} ({_ROLES[owner]})"
    if owner == FORK:
        line += " of TinManTex's original project"
    line += " with " + ", ".join(_CONTRIBUTORS[owner]) + " and community contributors"
    return {
        "owner": owner,
        "repository": f"{owner}/mgsv-lookup-strings",
        "revision": revision,
        "url": f"{base}/tree/{revision}" if revision else base,
        "role": _ROLES[owner],
        "credit": line,
        "original": ORIGINAL,
        "contributors": list(_CONTRIBUTORS[owner]),
        "inherited_contributors": list(_CONTRIBUTORS[ORIGINAL]) if owner == FORK else [],
        "acknowledgments": list(_ACKNOWLEDGMENTS[owner]),
        "related_work": {
            name: f"{_url(ORIGINAL)}/blob/{REVIEWED[ORIGINAL]}/{path}" for name, path in _RELATED.items()
        } if owner == ORIGINAL else {},
        "license": _LICENSE,
        "reviewed_revision": reviewed,
        "review_current": revision == reviewed,
        "evidence": {
            "project": f"{base}/blob/{reviewed}/Readme.txt#L1-L16",
            "history": f"{base}/commits/{reviewed}",
            "origin": f"{_url(ORIGINAL)}/commit/1b621dd0bc4c96535bb489d5edf7727df3a7054e",
        },
    }


def export(revisions: dict[str, str], style: str = "markdown") -> dict:
    """Return citation text for both repositories without exporting dictionary data."""
    if style not in ("markdown", "nexus", "devlog"):
        raise ValueError("Expected markdown, nexus or devlog")
    pins = {}
    for key, value in revisions.items():
        owner = _owner(key)
        if owner in pins:
            raise ValueError(f"Duplicate source {owner}")
        pins[owner] = value
    sources = [credit(owner, pins.get(owner, "")) for owner in REVIEWED]
    title = "MGSV lookup research credits"
    lines = [{
        "markdown": f"### {title}",
        "nexus": f"[b]{title}[/b]",
        "devlog": title,
    }[style]]
    lines.append("Thank you to everyone who found, tested, corrected and shared these names.")
    for source in sources:
        name, url = source["credit"], source["url"]
        if style == "markdown":
            lines.append(f"- [{name}]({url})")
        elif style == "nexus":
            lines.append(f"[url={url}]{name}[/url]")
        else:
            lines.append(f"{name} — {url}")
        if not source["review_current"]:
            status = "Unreviewed revision" if source["revision"] else "Snapshot unavailable"
            lines.append(f"  {status}. Historical credits based on {source['evidence']['history']}")
        lines.append("  Upstream acknowledgments include " + ", ".join(source["acknowledgments"]) + ".")
    lines.append("Contributor history and supporting links at "
                 "https://github.com/arsenal-pt/MGSV-MCP/blob/main/docs/LOOKUP-CREDITS.md")
    lines.append("Related work includes " + ", ".join(sources[0]["related_work"]) + ".")
    lines.extend([
        "These credits cover repository history. Individual discoveries may have different authors.",
        _LICENSE,
    ])
    return {
        "style": style,
        "text": "\n".join(lines),
        "sources": sources,
        "incomplete": any(not source["review_current"] for source in sources),
    }


def validate_release(root: Path) -> None:
    """Reject missing or mismatched credits before packaging a source distribution."""
    index = json.loads((root / "docs/tool-attribution.json").read_text(encoding="utf-8"))
    guide = (root / "docs/LOOKUP-CREDITS.md").read_text(encoding="utf-8")
    catalog = (root / "docs/TOOL-AUTHORS.md").read_text(encoding="utf-8")
    credits = (root / "CREDITS.md").read_text(encoding="utf-8")
    scope = (root / "LICENSE-SCOPE.md").read_text(encoding="utf-8")
    for owner, revision in REVIEWED.items():
        record = credit(owner, revision)
        key = "repo:" + record["repository"].lower()
        rows = [row for row in index["entries"] if row["id"] == key]
        if len(rows) != 1 or rows[0].get("lookup") != record or rows[0].get("credit") != record["credit"]:
            raise ValueError(f"Missing or inconsistent credit record for {owner}")
        links = rows[0].get("contribution_evidence", {})
        for name in [owner, *record["contributors"], *record["acknowledgments"]]:
            link = links.get(name, "")
            if not re.fullmatch(re.escape(_url(owner)) + r"/commit/[0-9a-f]{40}", link) or link not in guide:
                raise ValueError(f"Missing {owner} contribution evidence for {name}")
        if any(link not in guide for link in record["related_work"].values()):
            raise ValueError(f"Missing {owner} related project citation")
        if any(record["url"] not in doc for doc in (catalog, credits, guide)) or owner not in scope:
            raise ValueError(f"Missing {owner} source or license notice")
