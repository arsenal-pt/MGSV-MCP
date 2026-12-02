# Validation of version 0.3.4

Checked on Windows/Python 3.11 on December 1, 2026.

- All **81 synthetic unit tests passed** in 16.60 seconds. The new cases cover the three confirmed owner aliases, preserving approved owned research and original source links, retrievable credits/requirements/limitations, separate editorial-review and cached-HEAD provenance, malformed policy rejection and read-only Wwise WWU indexing. Existing discovery bounds, redirect validation and refresh rollback tests still pass.
- A fresh real stdio MCP client reported **0.3.4, 25 tools, two resources, one prompt and 20 unchanged adapter definitions**. It checked all 16 newly reviewed repositories' pinned citations, credits and `execution_supported=false`; format, texture, NAV2, GEOMS, TWPF and map-method searches; old GzsTool/BossQuiet knowledge; all three migrated V Framework aliases; and the authored WWU preset as indexed text.
- The staged combined index contains **1,637 documents, 4,193 chunks, 5,863 links, 54 configured sources, 229 catalog entries and nine of nine expected text attachments**. The official wiki is pinned to `edb80ca12f98e23e3424b9254e6cd74bcd4d7a38`; other retained sources keep their individual cached revisions rather than receiving a false global freshness date.
- FoxRE is pinned to `6923a407ccc66237823f42f5a7b03219a93090ad`. All **96 selected regular text files / 905,933 bytes** matched their Git blob SHA1 and declared size: 82 documentation Markdown files plus README, and 13 validated HTML redirects. Its actual root tree `aaed60442feb89152e3bd34583a2527396d5c998` was reconstructed and independently reviewed. All 40 selected text documents from the 16 added repositories were also blob/size checked; their bodies and source revisions match the rebuilt index.
- Existing converter definitions and recorded versions were preserved. No new upstream utility/plugin was installed or run, no game or save changed, and no native gameplay/performance/format round trip was claimed. Source caches and full upstream documents remain private and excluded from publication.
- Anonymous GitHub REST metadata requests returned a quota-related HTTP 403. The saved failure was not retried identically; reviewed connector tree metadata plus commit-pinned raw text completed the bounded cache verification. The stdio test proves cached retrieval, not unrestricted online source browsing or fresh-machine setup.
- The supplied Discord channels remain unreviewed. The user explicitly deferred the unresolved Rollin/NavMesh and fire-support/APOM identities; verified public tools are not relabeled as those projects.

Run `python -m pytest -q` for unit tests and, after preparing the documented current source cache, `python scripts/verify_community.py` for this focused real-protocol check. The saved verification describes its actual revisions; future source refreshes can change those snapshots.

## Historical version 0.3.3 validation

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
