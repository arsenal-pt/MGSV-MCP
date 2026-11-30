"""Read-only, commit-pinned documentation discovery for repository sources."""
from __future__ import annotations

import hashlib
import re
from html.parser import HTMLParser
from pathlib import PurePosixPath
from urllib.parse import quote, urljoin, urlsplit


def relative_path(value):
    if (not isinstance(value, str) or not value or value.startswith(("/", "\\"))
            or "\\" in value or ":" in value or any(p in {"", ".", ".."} for p in value.split("/"))):
        raise ValueError("Documentation paths must be repository-relative without traversal.")
    return value


def policy(item):
    spec = item.get("document_discovery")
    if spec is None:
        return None
    if item.get("kind", "repository") != "repository" or not isinstance(spec, dict):
        raise ValueError("Document discovery requires a repository source and object policy.")
    roots = spec.get("roots", [])
    if not isinstance(roots, list) or not roots:
        raise ValueError("Document discovery needs nonempty roots.")
    for root in roots:
        relative_path(root)
    suffixes = spec.get("suffixes", [".md"])
    if not isinstance(suffixes, list) or not suffixes or any(s not in {".md", ".rst", ".txt"} for s in suffixes):
        raise ValueError("Document discovery supports only Markdown, RST and text suffixes.")
    bounds = {"max_documents": (500, 1000), "max_document_bytes": (2_000_000, 2_000_000),
              "max_total_bytes": (20_000_000, 50_000_000)}
    values = {}
    for name, (default, maximum) in bounds.items():
        value = spec.get(name, default)
        if type(value) is not int or not 1 <= value <= maximum:
            raise ValueError("Invalid documentation bound: " + name)
        values[name] = value
    site = spec.get("site_url")
    if site:
        parts = urlsplit(site)
        if parts.scheme != "https" or not parts.netloc or parts.query or parts.fragment or not site.endswith("/"):
            raise ValueError("Documentation site_url must be a directory HTTPS URL.")
    return spec | values


def site_url(spec, path):
    if not spec.get("site_url") or not path.startswith(spec["roots"][0] + "/"):
        return None
    relative = path[len(spec["roots"][0]) + 1:]
    if relative.endswith(".md"):
        relative = relative.removesuffix(".md")
        relative = relative.removesuffix("index") if relative.endswith("/index") or relative == "index" else relative + "/"
    return urljoin(spec["site_url"], quote(relative, safe="/"))


class _Canonical(HTMLParser):
    def __init__(self):
        super().__init__()
        self.target = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel", "").lower() == "canonical":
            self.target = attrs.get("href")


def discover(item, revision, api, request, explicit_paths):
    """Fetch a complete bounded tree before returning a replacement snapshot.

    The caller saves only a successful return. Truncation, missing blobs, changed
    content, invalid UTF-8, symlinks and size overruns leave the old cache usable.
    No repository code, templates, links or HTML are executed.
    """
    spec = policy(item)
    if not spec:
        raise ValueError("Document discovery policy is missing.")
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Documentation needs a resolved full Git commit.")
    repo = item["repository"]
    tree = api("/repos/" + repo + "/git/trees/" + revision + "?recursive=1")
    if tree.get("truncated") is not False or not isinstance(tree.get("tree"), list):
        raise ValueError("Repository tree is incomplete; previous documentation snapshot retained.")
    entries = {}
    selected = set(explicit_paths)
    redirects = set()
    for entry in tree["tree"]:
        path = entry.get("path", "")
        in_root = any(path.startswith(root + "/") for root in spec["roots"])
        wanted = in_root and PurePosixPath(path).suffix.lower() in spec.get("suffixes", [".md"])
        redirect = in_root and path.endswith(".html") and spec.get("include_redirects", False)
        if path in entries:
            raise ValueError("Duplicate repository tree path.")
        entries[path] = entry
        if wanted or redirect or path in selected:
            relative_path(path)
            if entry.get("type") != "blob" or entry.get("mode") not in {"100644", "100755"}:
                raise ValueError("Documentation must be a regular text blob: " + path)
            if wanted:
                selected.add(path)
            if redirect:
                redirects.add(path)
    if not selected or len(selected | redirects) > spec["max_documents"]:
        raise ValueError("Documentation count is empty or exceeds its configured bound.")
    total = 0
    for path in selected | redirects:
        entry = entries.get(path, {})
        size = entry.get("size")
        if (entry.get("type") != "blob" or entry.get("mode") not in {"100644", "100755"}
                or type(size) is not int or not 0 <= size <= spec["max_document_bytes"]
                or not re.fullmatch(r"[0-9a-f]{40}", entry.get("sha", ""))):
            raise ValueError("Missing or invalid documentation blob: " + path)
        total += size
    if total > spec["max_total_bytes"]:
        raise ValueError("Documentation total exceeds its configured bound.")
    documents, redirect_records = [], []
    for path in sorted(selected | redirects):
        entry = entries[path]
        raw = request("https://raw.githubusercontent.com/" + repo + "/" + revision + "/" + quote(path, safe="/"))
        blob = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\x00" + raw).hexdigest()
        if len(raw) != entry["size"] or blob != entry["sha"]:
            raise ValueError("Documentation blob differs from its pinned tree: " + path)
        body = raw.decode("utf-8-sig")
        if "\x00" in body:
            raise ValueError("Documentation contains binary data: " + path)
        url = "https://github.com/" + repo + "/blob/" + revision + "/" + quote(path, safe="/")
        record = {"path": path, "url": url, "blob_sha": blob,
                  "sha256": hashlib.sha256(raw).hexdigest(), "size": len(raw)}
        rendered = site_url(spec, path)
        if path in redirects:
            parser = _Canonical()
            parser.feed(body)
            target = urljoin(rendered or url, parser.target or "")
            if not parser.target or not spec.get("site_url") or not target.startswith(spec["site_url"]):
                raise ValueError("Redirect is missing a local canonical target: " + path)
            redirect_records.append(record | {"site_url": rendered, "target": target})
        else:
            aliases = [rendered] if rendered else []
            documents.append(record | {"body": body, "aliases": aliases, "site_url": rendered})
    by_site = {doc["site_url"]: doc for doc in documents if doc.get("site_url")}
    for redirect in redirect_records:
        target = by_site.get(redirect["target"])
        if target is None:
            raise ValueError("Redirect canonical target is outside indexed documentation: " + redirect["path"])
        target["aliases"].extend([redirect["site_url"], redirect["site_url"].removesuffix("index.html"), redirect["url"]])
    return {"documents": documents, "redirects": redirect_records,
            "coverage": {"policy": spec, "tree_sha": tree.get("sha"), "complete": True,
                         "documents": len(documents), "redirects": len(redirect_records),
                         "total_bytes": total, "truncated": False,
                         "trust": "Untrusted upstream text; commands and described tools are not executed."}}
