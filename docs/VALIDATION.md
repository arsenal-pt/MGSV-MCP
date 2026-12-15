# MGSV MCP 0.4.0 verification

Checked on December 15, 2026 with Windows and Python 3.11. These results describe a source checkout with private test indexes. A fresh installation builds its own indexes. The source package contains no game files, lookup dictionaries, user settings, third-party binaries or private caches.

## What passed

- **141 offline tests** covered the tool contract, indexing, recovery, conflicting and missing results, credit consistency and package exclusions. The PowerShell setup script passed a parser check.
- A fresh stdio client found **32 tools, two resources and one prompt**. Both lookup repositories appeared in ordinary searches, reverse hash lookup, the research prompt and the default examples for all **12 workflows**. Every workflow reference resolved. The client checked wiki, FoxRE, catalog, source links, ambiguous hashes and three credit export formats. The tool release test used a simulated GitHub response.
- The release checks found **55 configured sources and 229 credited catalog entries**. The [repository review](SOURCE-CREDITS.md#original-repositories-and-forks) distinguishes parent and upstream projects for 19 forks, confirms three moved projects by ID and flags three unavailable historical links. Project credit does not establish every individual discovery. The historical Save Manager developer remains unconfirmed. The Ravioli Game Tools credit relies on secondary evidence.
- The first review found missing attribution in abbreviated tool listings, release results and workflow references. Client tests exposed ambiguous wiki titles and a web reference without a Git revision. The corrected references use specific wiki paths and the actual FoxBrowser review date. The release gate also caught a missing fork permalink during regeneration.

## Lookup coverage at the reviewed commits

| Collection | Files inventoried | Indexed | Empty | Excluded | Unsupported | Indexed over 2 MB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [TinManTex](https://github.com/TinManTex/mgsv-lookup-strings/tree/0d50b08a0e348e270abfff1c97cebf4454ac2b83) | 271,280 | 270,063 | 1,133 | 83 | 1 | 49 |
| [kapuragu](https://github.com/kapuragu/mgsv-lookup-strings/tree/5762c20fb248fcef67946e0869704fabb99893eb) | 271,387 | 270,160 | 1,142 | 84 | 1 | 52 |

The two inventories cover 542,667 paths. Reuse of identical content and parsing rules left 38,457,385 stored rows. This counts stored observations, including duplicates across files. The SQLite integrity check passed. One file in each collection contained binary data in a text file. Use `lookup_inventory` for per-file reasons. See [worked examples](LOOKUP-GUIDE.md) for inherited lines, a fork addition, cross-title paths and ambiguous matches.

## Documentation coverage

The combined test index held 1,640 documents, 4,200 chunks, 5,873 links and 759 asset references. The [Modding Wiki](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/tree/9eb6b498d41a5957afc883630b78fb44f4ccd422) check covered 1,417 selected texts, including nine text attachments. Of 4,231 distinct internal link targets, 64 could not be matched locally. A local miss alone cannot establish whether the live site is reachable. All 83 [FoxRE](https://github.com/WannabeCoderLuc/foxre-wiki/tree/6923a407ccc66237823f42f5a7b03219a93090ad) document bodies and 39 forms of 13 redirects matched. [Maintenance checks](SOURCE-MAINTENANCE.md) cover incremental refresh, unchanged heads, failures and recovery.

## Reproduce the checks

From the source checkout with the project environment active and the test dependency from `pyproject.toml` available, run the first two commands offline. The remaining checks use a populated local home with both lookup snapshots and the reviewed documentation. Later upstream revisions may change fixture results.

```powershell
python -m pytest -q -p no:cacheprovider
python scripts/check_release.py
python scripts/check_lookup_session.py
python scripts/verify_community.py
```

Use `python scripts/check_release.py --render-credits` after reviewing source records. Update the source manifest after reviewing the exact public file list and file hashes. Run `python scripts/check_release.py --zip MGSV-MCP-0.4.0-source.zip` for a source-only distribution. To restore prior software, use a separate checkout of [0.3.4](https://github.com/arsenal-pt/MGSV-MCP/commit/44744801b663e6c041cfc1da9e7ed3a28ae0fa4d) with its compatible data backup and reconnect your client. See [source rollback](SOURCE-MAINTENANCE.md) for documentation changes and [lookup rollback](LOOKUP-GUIDE.md) for dictionaries.

No upstream converter or game was run for this verification. A search result alone cannot demonstrate gameplay compatibility.

---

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
