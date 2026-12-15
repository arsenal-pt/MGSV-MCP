"""Private row index. One parsed object can serve many paths and both histories."""
from __future__ import annotations

from collections import Counter
import json
import re

from . import lookup_git as git

SHIFT = 26  # one-based physical line within a bounded blob
MASK = (1 << SHIFT) - 1
SCHEMA_VERSION = 1

SCHEMA = """
CREATE TABLE IF NOT EXISTS state(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS sources(id INTEGER PRIMARY KEY, owner TEXT, revision TEXT,
 tree TEXT, summary TEXT, UNIQUE(owner,revision));
CREATE TABLE IF NOT EXISTS blobs(id INTEGER PRIMARY KEY, sha TEXT, parser TEXT, bytes INTEGER,
 lines INTEGER, indexed INTEGER, issues INTEGER, status TEXT, reason TEXT, UNIQUE(sha,parser));
CREATE TABLE IF NOT EXISTS files(sid INTEGER, path TEXT, mode TEXT, bid INTEGER, game TEXT,
 family TEXT, scheme TEXT, evidence TEXT, PRIMARY KEY(sid,path));
CREATE INDEX IF NOT EXISTS by_blob ON files(bid,sid);
CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY, raw TEXT NOT NULL, code TEXT);
CREATE VIRTUAL TABLE IF NOT EXISTS terms USING fts5(raw, content='records', content_rowid='id',
 detail=none, columnsize=0, tokenize='unicode61 remove_diacritics 0');
"""

# Reviewed *_hash_types.json files in the two source trees. No upstream config is executed.
TYPES = {
    "bnk": "FNV1Hash32", "fcnp": "StrCode32", "fmdl": "StrCode64",
    "fpk": "Md5HashText", "frld": "StrCode32", "frt": "StrCode32",
    "fv2": "StrCode32", "lba": "StrCode32", "rdf": "StrCode32",
    "spch": "StrCode32", "subp": "StrCode32", "vfx": "StrCode32",
}
TITLE = re.compile(r"(?:^|[/_.-])(tpp|gz|mgo|ssd|pt|sh)(?=[/_.-]|$)")
HEX = re.compile("[0-9a-fA-F]{1,32}")
PRIORITY = {"mapping": 0, "raw-string": 1, "dictionary": 2, "observed-hash": 3,
            "unresolved-hash": 4, "collision-list": 5, "research-note": 6, "candidate": 7}


def describe(path):
    s = path.lower()
    parts = s.split("/")
    root, name = parts[0], parts[-1]
    # In particular, GZ source files often contain the literal directory /Assets/tpp/.
    origin = s.partition("/assets/")[0]
    games = TITLE.findall(origin)
    title = games[-1].upper() if games else "mixed"
    if "groundzeroes" in s or "pathcode64gz" in s or name == "gzs_dictionary.txt":
        title = "GZ"
    elif name.startswith(("ihstringsexe.txt", "mgsvtppstrings")):
        title = "TPP"
    elif name.startswith("mgsvmgostrings"):
        title = "MGO"
    family = root.removesuffix("tool")
    scheme = "unknown"
    if root == "strings":
        family = name.split("-")[1].split(".")[0] if title != "mixed" and "-" in name else "strings"
    elif root == "gzstool":
        family = "qar"
        scheme = "extension" if "extension" in s else ("PathCode64Gz" if title == "GZ" else "PathCode64")
    elif root == "mtartool":
        scheme = "PathCode64Gz" if title == "GZ" else "PathCode64"
    elif root == "langtool":
        scheme = "StrCode32"
    elif root == "fmdltool":
        scheme = "PathCode64" if ("pathcode64" in s or "texture_dictionary" in s) else "StrCode64"
    elif root == "lbatool":
        scheme = "PathFileNameCode32" if "dataset" in s else "StrCode32"
    elif root in TYPES:
        field = (parts[3] if len(parts) > 3 else name.removeprefix(root + "_"))
        field = field.split("_")[0].split(".")[0]
        scheme = TYPES[root]
        if root == "spch" and field == "face":
            scheme = "unknown"
        if root == "fmdl" and field == "texturepath":
            scheme = "PathCode64"
        if root == "fv2" and field in ("modelpath", "frdvpath", "simpath", "texturepath"):
            scheme = "PathFileNameCode64"
        if root == "lba" and field == "dataset":
            scheme = "PathFileNameCode32"
        if ((root == "rdf" and field in ("dialogueevent", "voicetype", "voiceevent", "voiceid")) or
                (root == "spch" and field in ("voiceevent", "voiceid"))):
            scheme = "FNV1Hash32"
    if root == "mtartool" and name == "mtar_dictionary.txt":
        scheme = "unknown"  # combined PathCode64 and PathCode64Gz
    if name.endswith("_hashstringmatches.txt"):
        evidence = "mapping"
    elif "stats" in name or name.endswith("info.txt") or "research" in parts or len(parts) == 1:
        evidence, scheme = "research-note", "unknown"
    elif name.endswith(("-collisionstrings.txt", "_collisions.txt")):
        evidence = "collision-list"
    elif "collision" in name or "workflow" in parts:
        evidence, scheme = "research-note", "unknown"
    elif "manual" in name:
        evidence = "candidate"
    elif "hashes" in parts:
        evidence = "unresolved-hash" if "unmatched" in name else "observed-hash"
    elif "words" in parts or "brutegen" in parts or "unmatchedstrings" in name:
        evidence = "candidate"
    elif root == "strings" or "strings" in parts or root == "pathfilename":
        evidence, scheme = "raw-string", "unknown"
    else:
        evidence = "dictionary"
    parser = "text"
    if evidence == "collision-list":
        parser = "map16" if name.endswith("-collisionstrings.txt") else "map10"
    elif evidence in ("mapping", "observed-hash", "unresolved-hash"):
        base = 16 if scheme in ("PathCode64", "PathCode64Gz", "Md5HashText") or root == "exe" else 10
        parser = ("map" if evidence == "mapping" else "hash") + str(base)
    return title, family, scheme, evidence, parser


def policy(path, mode, size, parser):
    if mode not in ("100644", "100755"):
        return "excluded", "non-regular tree entry"
    if size > git.MAX_BLOB:
        return "unsupported", "blob exceeds lookup size bound"
    if path.lower().endswith((".bat", ".cmd", ".ps1", ".sh", ".json")) or path.startswith("."):
        return "excluded", "configuration or script"
    if not path.lower().endswith(".txt"):
        return "unsupported", "unknown format"
    if path.lower() == "frt/research/snippetsdump/frtsnippet_unique.txt":
        return "unsupported", "binary control data in text container"
    return parser, ""


def code_of(raw, parser):
    fields = raw.split(None, 1)
    if not fields:
        return None
    token = fields[0].lower().removeprefix("0x")
    if not HEX.fullmatch(token):
        return None
    base = 16 if parser.endswith("16") or not token.isdecimal() or fields[0].lower().startswith("0x") else 10
    return f"{int(token, base):x}"


def ingest(db, reader, bid, oid, size, parser, incremental):
    batch = []
    count = issues = number = 0

    def flush():
        db.executemany("INSERT INTO records VALUES(?,?,?)", batch)
        if incremental:
            db.executemany("INSERT INTO terms(rowid,raw) VALUES(?,?)", ((i, r) for i, r, _ in batch))
        batch.clear()

    for number, raw in enumerate(git.lines(reader.chunks(oid, size)), 1):
        if "\0" in raw or number > MASK:
            raise ValueError("Unsupported NUL or excessive line count in " + oid)
        if not raw.strip():
            continue
        code = None
        if parser != "text":
            code = code_of(raw, parser)
            issues += int(code is None)
        count += 1
        batch.append(((bid << SHIFT) + number, raw, code))
        if len(batch) == 8192:
            flush()
    if batch:
        flush()
    return number, count, issues


def add_source(db, owner, rev, tree, items, reader, incremental):
    old = db.execute("SELECT id,tree FROM sources WHERE owner=? AND revision=?", (owner, rev)).fetchone()
    if old:
        if old[1] != tree:
            raise ValueError("Unexpected tree for cached commit")
        return old[0]
    sid = db.execute("INSERT INTO sources(owner,revision,tree) VALUES (?,?,?)",
                     (owner, rev, tree)).lastrowid
    blobs = {(sha, parser): (bid, lines, indexed, issues, status)
             for bid, sha, parser, lines, indexed, issues, status in db.execute(
                 "SELECT id,sha,parser,lines,indexed,issues,status FROM blobs")}
    counts = Counter()
    coverage = Counter()
    files = []
    for path, mode, oid, size in items:
        title, family, scheme, evidence, parser = describe(path)
        parser, reason = policy(path, mode, size, parser)
        if (oid, parser) not in blobs:
            bid = db.execute("INSERT INTO blobs(sha,parser,bytes) VALUES(?,?,?)",
                             (oid, parser, size)).lastrowid
            if reason:
                n = rows = bad = 0
                status = parser
            else:
                n, rows, bad = ingest(db, reader, bid, oid, size, parser, incremental)
                status = "indexed" if rows else "empty"
                counts["new_blobs"] += 1
            db.execute("UPDATE blobs SET lines=?,indexed=?,issues=?,status=?,reason=? WHERE id=?",
                       (n, rows, bad, status, reason, bid))
            blobs[oid, parser] = bid, n, rows, bad, status
        bid, n, rows, bad, status = blobs[oid, parser]
        files.append((sid, path, mode, bid, title, family, scheme, evidence))
        if len(files) >= 8192:
            db.executemany("INSERT INTO files VALUES(?,?,?,?,?,?,?,?)", files)
            files.clear()
        counts["files"] += 1
        counts["bytes"] += size
        counts["lines"] += n
        counts["indexed_rows"] += rows
        counts["unparsed_hash_rows"] += bad
        counts["large_files_indexed"] += int(size > 2_000_000 and rows > 0)
        coverage[status] += 1
    db.executemany("INSERT INTO files VALUES(?,?,?,?,?,?,?,?)", files)
    if not counts["indexed_rows"]:
        raise ValueError("Refusing an empty lookup source")
    summary = dict(counts, coverage=dict(coverage), owner=owner, revision=rev, tree=tree)
    db.execute("UPDATE sources SET summary=? WHERE id=?", (json.dumps(summary), sid))
    return sid


def state(db, key="active"):
    row = db.execute("SELECT value FROM state WHERE key=?", (key,)).fetchone()
    return json.loads(row[0]) if row else None


def activate(db, selection):
    old = state(db)
    if old:
        db.execute("INSERT OR REPLACE INTO state VALUES('previous',?)", (json.dumps(old),))
    db.execute("INSERT OR REPLACE INTO state VALUES('active',?)", (json.dumps(selection),))


def build(db, sources, reader):
    """All-or-nothing publication. Keep previous IDs and reuse existing object rows."""
    version = db.execute("PRAGMA user_version").fetchone()[0]
    if version not in (0, SCHEMA_VERSION):
        raise ValueError("Incompatible lookup schema")
    db.execute("PRAGMA cache_size=-65536")
    db.executescript(SCHEMA)
    with db:
        db.execute("BEGIN IMMEDIATE")
        incremental = state(db) is not None
        selected = {}
        for owner in git.OWNERS:
            rev, tree, items = sources[owner]
            sid = add_source(db, owner, rev, tree, items, reader, incremental)
            selected[owner] = json.loads(db.execute("SELECT summary FROM sources WHERE id=?",
                                                    (sid,)).fetchone()[0])
            selected[owner]["sid"] = sid
        if not incremental:
            db.execute("CREATE INDEX codes ON records(code) WHERE code IS NOT NULL")
            db.execute("INSERT INTO terms(terms) VALUES('rebuild')")
        db.execute(f"PRAGMA user_version={SCHEMA_VERSION}")
        validate(db, selected)
        activate(db, selected)
    return selected


def validate(db, selected, full=False):
    if not selected or set(selected) != set(git.OWNERS):
        raise ValueError("Incomplete source pair")
    for owner, src in selected.items():
        row = db.execute("SELECT owner,revision,tree FROM sources WHERE id=?", (src["sid"],)).fetchone()
        if not row or tuple(row) != (owner, src["revision"], src["tree"]):
            raise ValueError("Source metadata mismatch")
        total = db.execute("SELECT count(*) FROM files WHERE sid=?", (src["sid"],)).fetchone()[0]
        if src["files"] != total or total != sum(src["coverage"].values()):
            raise ValueError("File inventory mismatch")
    if db.execute("PRAGMA quick_check").fetchone()[0] != "ok":
        raise ValueError("Lookup integrity check failed")
    if full:
        db.execute("INSERT INTO terms(terms,rank) VALUES('integrity-check',1)")
    return True
