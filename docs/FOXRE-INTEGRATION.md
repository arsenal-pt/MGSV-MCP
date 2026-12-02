# FoxRE documentation integration

MGSV MCP now indexes the public [FoxRE wiki](https://wannabecoderluc.github.io/foxre-wiki/) as an additional documentation source. Credit belongs to **WannabeCoderLuc / Luc and the FoxRE contributors**.

The reviewed October 28, 2026 snapshot at [f14a8a1575671e483d66a613b9a8d2c2c42d3d72](https://github.com/WannabeCoderLuc/foxre-wiki/tree/f14a8a1575671e483d66a613b9a8d2c2c42d3d72) contained 55 Markdown pages, its README and 13 HTML redirects. Those are historical snapshot counts. The configured refresh discovers the current complete documentation tree within explicit limits.

## Use it

- Call `list_additional_sources` and find `repo:wannabecoderluc/foxre-wiki` for the indexed revision, retrieval time and coverage.
- Search `search_wiki` for Fox Engine systems, commands, formats, routes, NAV2 or specific symbols.
- Read matching results through `read_wiki_page`. Results preserve their own source revision, URL and aliases.
- Refresh only this source with `python server.py sync-resources --source-id repo:wannabecoderluc/foxre-wiki`.
- Rebuild an existing cache with `python server.py reindex`. Restart the client's MCP connection after updating Python source.

Fresh setup downloads the documentation. No cached upstream documents are distributed in this repository.

## Discovery and failure handling

The importer resolves a full Git commit, reads its complete repository tree and selects configured text files. It checks regular-file mode, paths, content lengths and Git blob identities before accepting the snapshot. The policy limits the number of files, each file's size and total bytes. Symlinks, incomplete trees, missing blobs, binary text and unmatched redirect targets fail the refresh.

HTML redirect files supply aliases to indexed canonical pages. Their HTML and scripts are never executed. Deleted or renamed in-root documents disappear only after a complete successful refresh. The explicit document list remains a compatibility fallback for older connected servers.

Individual fetch errors retain the previous snapshot. A failed combined index rebuild restores the saved source caches, SQLite index, catalog and asset index. Tests exercise both existing and previously absent snapshots, and a backup-read failure before mutations. This protects the handled failure paths and does not claim an operating-system crash transaction.

## Evidence boundaries

FoxRE describes another project's private engine research and MCP implementation. Indexing its public documentation supplies cited reference knowledge. Its private server, engine, knowledge databases, runtime adapters and reported tests are not installed by this update. See the [pinned MCP guide](https://github.com/WannabeCoderLuc/foxre-wiki/blob/f14a8a1575671e483d66a613b9a8d2c2c42d3d72/docs/library/mcp-server.md) and [project background](https://github.com/WannabeCoderLuc/foxre-wiki/blob/f14a8a1575671e483d66a613b9a8d2c2c42d3d72/docs/library/background.md).

For every MGSV task, start with the MGSV Modding Wiki, FoxRE and relevant supplied sources. Keep upstream claims, owned build measurements, offline tests and actual gameplay results distinct. Include source revisions and the outstanding evidence question in a research handoff.


## 2026-12-01 review

The earlier import above is retained history. Current reviewed source is `6923a407ccc66237823f42f5a7b03219a93090ad`: 82 documentation pages plus README and 13 redirects. [Community update](COMMUNITY-UPDATE-20261201.md) records newer ModAPI/toolkit, soldier/world/navigation and private MCP/backend descriptions, evidence qualifiers and coverage limits. Full imported text remains private cache; no private upstream server or runtime implementation is bundled.
