"""No network or upstream rows. Synthetic sources exercise real streaming and SQLite."""
import hashlib
import json
from datetime import timedelta

import pytest

from mgsv_mcp import lookup, lookup_git as git, lookup_index as ix, lookup_store as store
from mgsv_mcp.config import Config


class Source:
    def __init__(self):
        self.data = {}
        self.reads = []
        self.files = {}
        self.heads = dict(zip(git.OWNERS, ["1" * 40, "2" * 40]))

    def add(self, rev, path, data=b"", mode="100644"):
        oid = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
        self.data[oid] = data
        self.files.setdefault(rev, []).append((path, mode, oid, len(data)))

    def chunks(self, oid, size):
        self.reads.append(oid)
        assert size == len(self.data[oid])
        data = self.data[oid]
        for pos in range(0, size, 65536):
            yield data[pos:pos + 65536]

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


@pytest.fixture
def local(tmp_path, monkeypatch):
    cfg = Config(root=tmp_path)
    src = Source()
    for owner, rev in src.heads.items():
        src.add(rev, "Strings/gz-parts.txt", b"/Assets/tpp/fake_room_01.fmdl\r\nStairs\r")
        src.add(rev, "Strings/ssd-parts.txt", b"/Assets/tpp/fake_room_01.fmdl\r\nStairs\r")
        src.add(rev, "LangTool/lang_dictionary_HashStringMatches.txt",
                b"12345 SharedName\n21 \n" + (b"43 OneName\n" if owner == "TinManTex"
                                             else b"79 Extra\n43 AnotherName\n"))
        src.add(rev, "GzsTool/Hashes/mgo_unique_unmatchedHashes.txt", b"1a02bc9\n")
        src.add(rev, "bnk/Dictionaries/TPP/GameParameter_Collisions.txt", b"513 Sky||Sea\n")
        src.add(rev, "scripts/do.bat", b"NEVER_EXECUTE")
        src.add(rev, "test.bin", b"UNKNOWN")
        src.add(rev, "Empty.txt")
        src.add(rev, "link.txt", b"somewhere", "120000")
    monkeypatch.setattr(git, "heads", lambda: dict(src.heads))
    monkeypatch.setattr(git, "acquire", lambda repo, owner, rev: "a" * 40)
    monkeypatch.setattr(git, "entries", lambda repo, rev: iter(src.files[rev]))
    monkeypatch.setattr(git, "Reader", lambda repo: src)
    yield cfg, src


def test_coverage_titles_filters_and_credentials(local):
    cfg, src = local
    assert lookup.status(cfg)["status"] == "unavailable"
    assert lookup.search(cfg, "room")["results"] == []
    assert store.maintain(cfg, "refresh")["changed"]
    # Distinct content is read once, including the zero-byte text blob. Binary
    # formats, scripts and non-regular entries must never reach the row parser.
    expected = {oid for files in src.files.values() for path, mode, oid, _ in files
                if mode == "100644" and path.endswith(".txt")}
    assert sorted(src.reads) == sorted(expected)
    result = lookup.search(cfg, "fake_room_01.fmdl", title="Ground Zeroes", format=".fmdl")
    assert len(result["results"]) == 1
    row = result["results"][0]
    assert row["game"] == "GZ" and row["evidence"] == "raw-string"
    assert [s["owner"] for s in row["provenance"]] == list(git.OWNERS)
    assert all(s["url"].endswith("gz-parts.txt#L1") and s["credit"] for s in row["provenance"])
    assert lookup.trace(cfg, row["id"])["provenance"] == row["provenance"]
    assert lookup.search(cfg, "fake_room_01.fmdl", title="TPP")["results"] == []
    assert lookup.compare(cfg, "fake_room_01.fmdl")["comparison"]["observed_titles"] == ["GZ", "SSD"]
    assert lookup.search(cfg, "fake_room_01.fmdl", owner="kapuragu", title="survive")["results"][0]["game"] == "SSD"
    assert lookup.search(cfg, "NEVER_EXECUTE")["results"] == []
    assert lookup.inventory(cfg, offset=8, limit=3)["next_offset"] == 11
    files = lookup.inventory(cfg, owner="TinManTex")["files"]
    assert {row["status"] for row in files} == {"empty", "excluded", "unsupported", "indexed"}
    assert all(row["credit"] for row in files)


def test_conflicting_unresolved_empty_and_fork_specific(local):
    cfg, src = local
    store.maintain(cfg, "refresh")
    for q in ("0x2b", "OneName", "AnotherName"):
        item = lookup.search(cfg, q)["results"][0]
        assert item["ambiguous"] and lookup.trace(cfg, item["id"])["ambiguous"]
        assert len(item["candidates"]) == 1  # no alternate without its attribution
    extra = lookup.search(cfg, "Extra")["results"][0]
    assert extra["relation"] == "fork-only-row"
    assert lookup.search(cfg, "0x15")["results"][0]["evidence"] == "empty-name"
    assert lookup.search(cfg, "0x201", scheme="FNV1Hash32")["results"][0]["candidates"] == ["Sky", "Sea"]
    assert lookup.search(cfg, "513", scheme="fnv1hash32")["results"][0]["ambiguous"]
    assert lookup.search(cfg, "0x1a02bc9")["results"][0]["evidence"] == "unresolved-hash"
    assert lookup.search(cfg, "0x1a02bc9", scheme="PathCode64Gz")["results"] == []
    assert lookup.search(cfg, "SharedName")["results"][0]["relation"] == "shared-row"
    with pytest.raises(ValueError):
        lookup.trace(cfg, "lookup:../../unsafe")


def test_low_impact_change_failure_recovery_and_hold(local, monkeypatch):
    cfg, src = local
    first = store.maintain(cfg, "refresh")
    before = list(src.reads)
    assert not store.maintain(cfg, "refresh")["changed"]
    assert src.reads == before
    key = lookup.search(cfg, "Extra")["results"][0]["id"]
    new = src.heads["kapuragu"] = "3" * 40
    src.add(new, "Strings/gz-parts.txt", src.data[src.files["1" * 40][0][2]])
    src.add(new, "Strings/tpp-fox2.txt", b"AfterChange\n")
    assert store.maintain(cfg, "check")["status"] == "stale"
    assert src.reads == before
    assert store.maintain(cfg, "refresh")["changed"] and len(src.reads) == len(before) + 1
    assert lookup.search(cfg, "AfterChange")["results"][0]["game"] == "TPP"
    assert store.maintain(cfg, "verify")["status"] == "ready"
    with pytest.raises(ValueError):
        lookup.trace(cfg, key)
    bad = src.heads["kapuragu"] = "4" * 40
    src.add(bad, "broken.txt", b"x\x00y")
    with pytest.raises(ValueError):
        store.maintain(cfg, "refresh")
    assert lookup.status(cfg)["status"] == "stale"
    assert lookup.search(cfg, "AfterChange")["results"]
    src.heads["kapuragu"] = new
    assert store.maintain(cfg, "refresh")["status"] == "ready"
    assert store.maintain(cfg, "rollback")["revisions"] == first["revisions"]
    assert lookup.trace(cfg, key)["relation"] == "fork-only-row"
    src.heads["TinManTex"] = "8" * 40
    with pytest.raises(ValueError, match="hold"):
        store.maintain(cfg, "refresh")
    monkeypatch.setattr(git, "heads", lambda: (_ for _ in ()).throw(OSError("offline")))
    with pytest.raises(OSError):
        store.maintain(cfg, "check")
    assert lookup.search(cfg, "Extra")["results"]


def test_stale_and_broken_monitor_does_not_hide_results(local):
    cfg, _ = local
    store.maintain(cfg, "refresh")
    path = store.home(cfg) / "monitor.json"
    for val in ([], None, {"checked_at": "bad"}, {"checked_at": (store.now() - timedelta(days=10)).isoformat()}):
        path.write_text(json.dumps(val))
        data = lookup.search(cfg, "Stairs")
        assert data["status"] == "stale" and data["results"]
        assert store.maintain(cfg, "check")["status"] == "ready"


def test_lines_and_large_blob(local):
    cfg, src = local
    assert list(git.lines([b"\xef\xbb\xbfA\r", b"\nB\rC\nD"])) == ["A", "B", "C", "D"]
    with pytest.raises(ValueError):
        list(git.lines([b"x" * (git.MAX_LINE + 1)]))
    src.add("2" * 40, "Strings/ssd-fox2.txt", (b"filler " * 500 + b"\r") * 700 + b"LargeTail\n")
    store.maintain(cfg, "refresh")
    row = lookup.search(cfg, "LargeTail")["results"][0]
    assert row["provenance"][0]["line"] == 701
    assert lookup.status(cfg)["coverage"]["kapuragu"]["large_files_indexed"] == 1


@pytest.mark.parametrize("path,expected", [
    ("rdf/Dictionaries/rdf_dialogueevent_dictionary.txt", "FNV1Hash32"),
    ("spch/Dictionaries/spch_voiceevent_dictionary.txt", "FNV1Hash32"),
    ("fmdl/Dictionaries/fmdl_texturepath_dictionary.txt", "PathCode64"),
    ("GzsTool/qar_dictionary_PathCode64Gz_HashStringMatches.txt", "PathCode64Gz"),
    ("fv2/Dictionaries/SSD/ModelPath_HashStringMatches.txt", "PathFileNameCode64"),
    ("LangTool/lang_dictionary-collisionStrings.txt", "StrCode32"),
])
def test_reviewed_scheme(path, expected):
    assert ix.describe(path)[2] == expected
