# Validation of version 0.3.3

Checked on Windows/Python 3.11 on November 30, 2026.

- All **71 synthetic unit tests passed**. These include bounded documentation discovery, invalid/missing blobs, symlinks, redirects, refresh rollback, version/tool contracts and the new reference/workflow lookups.
- The initial run exposed two Windows rollback failures. The rebuild transaction committed without closing SQLite, so a retained connection prevented replacing the database after a later exception. Explicit connection closing fixed both existing regression cases. The reader and folder permissions were unchanged.
- A fresh real stdio MCP connection reported **0.3.3, 25 tools, two resources, one prompt and 20 adapter definitions**. It resolved the FoxRE page through a saved alias, returned its exact source revision, searched FoxBrowser, reported that manual reference without an executable adapter, and resolved the Mother Base workflow references.
- The protocol check used an isolated authored wiki fixture and the accepted October 28 FoxRE cache at f14a8a1575671e483d66a613b9a8d2c2c42d3d72, containing 56 source documents and 13 redirects. This verifies the new server against that saved snapshot and does not claim a fresh upstream refresh.
- No native converter, game launch, live server migration or full new-machine setup was performed. Downloaded upstream documentation and private test fixtures are excluded from publication.

Run the unit suite with `python -m pytest -q`. After source setup and FoxRE synchronization, run `python scripts/verify_research.py` for the focused stdio check. The other verify scripts retain their own data/tool prerequisites.

## Historical initial snapshot

# Validation of the initial public snapshot

Public source0.3.2 was checked on Windows/Python3.11 on2026-10-15.

- **34 synthetic unit tests passed**, including version consistency and the25-tool contract.
- A separate real stdio MCP client initialized0.3.2, listed25tools/tworesources/oneprompt, wrote/read an authored fixture, rejected a stale-hash overwrite and an out-of-workspace path, and reported an uninitialized index clearly. No native converter or game action was run in that check.
- Pinned Python requirements resolved through uv without installing into or changing the running MCP environment.
- PowerShell setup parsed successfully. A fresh complete online setup, all publisher downloads and converter/game compatibility on a different machine are not established by these checks.
- Source publication scans exclude caches, local configuration, installed tools, workbench jobs, game files, binaries and credentials.

Earlier local tests included synthetic converter round trips and fuller indexed-source protocol checks. Their dated scope is in TOOL_COVERAGE.md. They do not establish every format/version or general native game compatibility.

Run `python -m pytest -q` from this checkout after installing test dependencies. Optional `scripts/verify_*.py` require their documented local data/tool prerequisites and can execute trusted native converters.
