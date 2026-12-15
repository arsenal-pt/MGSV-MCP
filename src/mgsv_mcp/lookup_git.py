"""Read two fixed GitHub repositories as objects only. Nothing is checked out."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import re
import subprocess
import tempfile

OWNERS = ("TinManTex", "kapuragu")
PINS = dict(zip(OWNERS, ("0d50b08a0e348e270abfff1c97cebf4454ac2b83",
                         "5762c20fb248fcef67946e0869704fabb99893eb")))
MAX_FILES = 450_000
MAX_BYTES = 1_200_000_000
MAX_BLOB = 64 * 1024 * 1024
MAX_LINE = 256 * 1024  # FRT parameter logs have lines up to 151,218 bytes.


def valid_oid(value):
    if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{40}", value):
        raise ValueError("Expected a full Git object ID")
    return value


def remote(owner):
    if owner not in OWNERS:
        raise ValueError("Unknown lookup owner")
    return f"https://github.com/{owner}/mgsv-lookup-strings.git"


def _command(*args):
    # Explicit HTTPS only. Do not inherit a superproject, filters or object replacements.
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1", GIT_ALLOW_PROTOCOL="https",
               GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    cmd = ["git", "-c", "core.hooksPath=" + os.devnull, "-c", "credential.helper=",
           "-c", "protocol.version=2", "-c", "http.followRedirects=false", *map(str, args)]
    return cmd, dict(env=env, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))


def git(*args, timeout=40, check=True, output=subprocess.PIPE):
    cmd, kw = _command(*args)
    result = subprocess.run(cmd, stdout=output, stderr=subprocess.PIPE, timeout=timeout,
                            stdin=subprocess.DEVNULL, **kw)
    if check and result.returncode:
        raise RuntimeError(f"Git read failed ({result.returncode}): " +
                           result.stderr.decode("utf8", "replace")[-300:])
    return result


def heads():
    return {o: valid_oid(git("ls-remote", "--exit-code", remote(o), "HEAD", timeout=25)
                         .stdout.decode("ascii").split("\t")[0]) for o in OWNERS}


def acquire(repo: Path, owner, revision):
    url = remote(owner)
    rev = valid_oid(revision)
    if not repo.exists():
        git("init", "--bare", "--quiet", "--template=", repo)
    if git("-C", repo, "rev-parse", "--is-bare-repository").stdout.strip() != b"true":
        raise ValueError("Expected a private bare cache")
    if git("-C", repo, "cat-file", "-e", rev + "^{commit}", check=False).returncode:
        git("-C", repo, "-c", "fetch.fsckObjects=true", "-c", "fetch.unpackLimit=1",
            "fetch", "--no-tags", "--no-recurse-submodules", "--no-auto-maintenance",
            "--depth=1", "--quiet", url, f"{rev}:refs/pins/{owner}/{rev}", timeout=480)
    actual = git("-C", repo, "rev-parse", rev + "^{commit}").stdout.decode().strip()
    if actual != rev:
        raise ValueError("Pin did not resolve to the requested commit")
    return valid_oid(git("-C", repo, "rev-parse", rev + "^{tree}").stdout.decode().strip())


def entries(repo, revision):
    """Walk complete trees, including non-regular entries, without GitHub API truncation."""
    with tempfile.TemporaryFile() as f:
        git("-C", repo, "ls-tree", "-r", "-l", "-z", valid_oid(revision), output=f, timeout=120)
        if f.tell() > 256 * 1024 * 1024:
            raise ValueError("Lookup inventory exceeded safety bound")
        f.seek(0)
        pending = b""
        total = count = 0
        while chunk := f.read(1024 * 1024):
            *items, pending = (pending + chunk).split(b"\0")
            for item in items:
                fields, name = item.split(b"\t", 1)
                mode, kind, oid, size = fields.decode("ascii").split()
                path = name.decode("utf8")
                n = int(size) if kind == "blob" else 0
                count += 1
                total += n
                if count > MAX_FILES or total > MAX_BYTES or len(name) > 4096:
                    raise ValueError("Lookup inventory exceeded safety bound")
                yield path, mode, valid_oid(oid), n
        if pending or not count:
            raise ValueError("Empty or incomplete Git tree")


class Reader:
    """One cat-file process, with blob boundary, size and Git digest checks."""

    def __init__(self, repo):
        cmd, kw = _command("-C", repo, "cat-file", "--batch")
        self.process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, **kw)

    def __enter__(self):
        return self

    def __exit__(self, typ, *_):
        p = self.process
        if typ:
            p.kill()
        p.stdin.close()
        p.stdout.close()
        if p.wait(timeout=10) and not typ:
            raise RuntimeError("Git blob reader stopped unexpectedly")

    def chunks(self, oid, size):
        p = self.process
        p.stdin.write((valid_oid(oid) + "\n").encode())
        p.stdin.flush()
        if p.stdout.readline(128).split() != [oid.encode(), b"blob", str(size).encode()]:
            raise ValueError("Unexpected Git blob header")
        digest = hashlib.sha1(f"blob {size}\0".encode(), usedforsecurity=False)
        remaining = size
        while remaining:
            chunk = p.stdout.read(min(remaining, 256 * 1024))
            if not chunk:
                raise EOFError("Truncated Git blob")
            digest.update(chunk)
            remaining -= len(chunk)
            yield chunk
        if p.stdout.read(1) != b"\n" or digest.hexdigest() != oid:
            raise ValueError("Git blob integrity check failed")


def lines(chunks):
    """Split LF, CRLF and old CR word lists, including split CRLF, in bounded memory."""
    tail = b""
    first = True
    for chunk in chunks:
        buf = tail + chunk
        end = len(buf) - int(buf.endswith(b"\r"))
        pieces = buf[:end].replace(b"\r\n", b"\n").replace(b"\r", b"\n").split(b"\n")
        tail = pieces.pop() + buf[end:]
        if len(tail) > MAX_LINE or any(len(row) > MAX_LINE for row in pieces):
            raise ValueError("Oversized lookup line")
        for row in pieces:
            yield row.decode("utf-8-sig" if first else "utf8")
            first = False
    if tail:
        yield tail.removesuffix(b"\r").decode("utf-8-sig" if first else "utf8")
