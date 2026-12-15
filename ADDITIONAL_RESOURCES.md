# Additional MGSV resources

The repositories and tool references are preserved in `additional-resources.json`, together with reviewed publisher sources and author wikis. This file describes the locally cached snapshot; use `list_additional_sources` for current retrieval times and coverage.

Search both lookup collections and the documentation with `search` or `search_wiki`. Fetch a source summary using `resource:<source-id>`. `repository_source` reads any catalogued repository at a cited commit; it does not compile or run that project.

The index includes 55 configured sources and 168 cached source documents. These can include repository text and documentation bundled in pinned packages. 14 web references provide reviewed descriptions and links; any bundled documents are identified by their archive hash. NucleusGameFixes has no root README; its MGSV directories are available through source browsing. Profiles and topic pages supply discovery metadata rather than full repository mirrors.

Run `python scripts/update_sources.py refresh` for routine updates. Refresh all GitHub source summaries with `python server.py sync-resources`, or select one source with `--source-id`. Wiki refreshes preserve these additions. Individual failures retain previous snapshots. Curated web references retain their actual review date; they are not scraped automatically. No emulator service or Unity/GUI editor is launched by indexing.

## FoxRE Fox Engine reverse engineering library

ID: `repo:wannabecoderluc/foxre-wiki` · [Source](https://github.com/WannabeCoderLuc/foxre-wiki)

Credit — WannabeCoderLuc / Luc (FoxRE), FoxRE contributors and cited community researchers. [Evidence](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/mcp-server.md)

Full public FoxRE library reviewed at 6923a407ccc66237823f42f5a7b03219a93090ad: 82 documentation pages plus README and 13 redirect records. Engine, format, ModAPI/toolkit, soldier/world/navigation and private MCP 1.6.0 descriptions retain their source [V]/[I]/[B]/[D] qualifications. [B] may refer to a reconstructed build rather than retail gameplay; [D] has context-dependent design/data meanings. The private server, database, executable backend and assets are not distributed by this wiki or installed by indexing.

Origin: user-request-2026-10-28. Cached documents: 83. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T01:19:24.740471+00:00`. Revision (commit or package hash): `6923a407ccc66237823f42f5a7b03219a93090ad`.

- [README.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/README.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/README.md`
- [docs/engine/claims-contradictions.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/claims-contradictions.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/claims-contradictions.md`
- [docs/engine/claims.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/claims.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/claims.md`
- [docs/engine/core-architecture.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/core-architecture.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/core-architecture.md`
- [docs/engine/entities.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/entities.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/entities.md`
- [docs/engine/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/index.md`
- [docs/engine/messages.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/messages.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/messages.md`
- [docs/engine/mod-api.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/mod-api.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/mod-api.md`
- [docs/engine/mod-toolkit.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/mod-toolkit.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/mod-toolkit.md`
- [docs/engine/modules.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/modules.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/modules.md`
- [docs/engine/native.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/native.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/native.md`
- [docs/engine/navigation.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/navigation.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/navigation.md`
- [docs/engine/reflection.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/reflection.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/reflection.md`
- [docs/engine/resources.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/resources.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/resources.md`
- [docs/engine/scheduler.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/scheduler.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/scheduler.md`
- [docs/engine/script-host.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/script-host.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/script-host.md`
- [docs/engine/soldier-ai.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/soldier-ai.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/soldier-ai.md`
- [docs/engine/world.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/engine/world.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/engine/world.md`
- [docs/explain/classes-and-entities.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/classes-and-entities.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/classes-and-entities.md`
- [docs/explain/frame-loop.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/frame-loop.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/frame-loop.md`
- [docs/explain/game-data.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/game-data.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/game-data.md`
- [docs/explain/idroid.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/idroid.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/idroid.md`
- [docs/explain/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/index.md`
- [docs/explain/mission-load.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/mission-load.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/mission-load.md`
- [docs/explain/mod-api.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/mod-api.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/mod-api.md`
- [docs/explain/native-backend.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/native-backend.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/native-backend.md`
- [docs/explain/path-finding.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/path-finding.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/path-finding.md`
- [docs/explain/routes-and-navmeshes.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/routes-and-navmeshes.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/routes-and-navmeshes.md`
- [docs/explain/script-blocks.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/script-blocks.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/script-blocks.md`
- [docs/explain/script-host.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/script-host.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/script-host.md`
- [docs/explain/soldier-ai.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/soldier-ai.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/soldier-ai.md`
- [docs/explain/terrain-and-collision.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/terrain-and-collision.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/terrain-and-collision.md`
- [docs/explain/verification.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/verification.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/verification.md`
- [docs/explain/world-streaming.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/explain/world-streaming.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/explain/world-streaming.md`
- [docs/formats/fox2.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/fox2.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/fox2.md`
- [docs/formats/foxdata.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/foxdata.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/foxdata.md`
- [docs/formats/fpk.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/fpk.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/fpk.md`
- [docs/formats/frt.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/frt.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/frt.md`
- [docs/formats/geom.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/geom.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/geom.md`
- [docs/formats/htre.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/htre.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/htre.md`
- [docs/formats/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/index.md`
- [docs/formats/nav2.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/nav2.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/nav2.md`
- [docs/formats/qar.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/formats/qar.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/formats/qar.md`
- [docs/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/index.md`
- [docs/library/background.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/background.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/background.md`
- [docs/library/captures.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/captures.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/captures.md`
- [docs/library/external.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/external.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/external.md`
- [docs/library/fixtures.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/fixtures.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/fixtures.md`
- [docs/library/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/index.md`
- [docs/library/mcp-server.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/mcp-server.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/mcp-server.md`
- [docs/library/sources.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/sources.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/sources.md`
- [docs/library/tooling.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/tooling.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/tooling.md`
- [docs/library/tools.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/tools.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/tools.md`
- [docs/library/topics.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/library/topics.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/library/topics.md`
- [docs/mods/add-a-package.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/add-a-package.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/add-a-package.md`
- [docs/mods/archives-and-hashes.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/archives-and-hashes.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/archives-and-hashes.md`
- [docs/mods/claims.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/claims.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/claims.md`
- [docs/mods/collision-files.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/collision-files.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/collision-files.md`
- [docs/mods/editing-datasets.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/editing-datasets.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/editing-datasets.md`
- [docs/mods/for-modders.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/for-modders.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/for-modders.md`
- [docs/mods/foxtrace.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/foxtrace.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/foxtrace.md`
- [docs/mods/ground-height.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/ground-height.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/ground-height.md`
- [docs/mods/idroid-tables.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/idroid-tables.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/idroid-tables.md`
- [docs/mods/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/index.md`
- [docs/mods/locators-and-blocks.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/locators-and-blocks.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/locators-and-blocks.md`
- [docs/mods/lua-from-packages.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/lua-from-packages.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/lua-from-packages.md`
- [docs/mods/lua-natives.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/lua-natives.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/lua-natives.md`
- [docs/mods/messages-and-commands.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/messages-and-commands.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/messages-and-commands.md`
- [docs/mods/mod-api.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/mod-api.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/mod-api.md`
- [docs/mods/navigation-and-routes.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/navigation-and-routes.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/navigation-and-routes.md`
- [docs/mods/script-blocks.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/script-blocks.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/script-blocks.md`
- [docs/mods/soldier-ai.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/soldier-ai.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/soldier-ai.md`
- [docs/mods/where-things-stand.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/mods/where-things-stand.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/mods/where-things-stand.md`
- [docs/start/conventions.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/conventions.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/conventions.md`
- [docs/start/glossary.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/glossary.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/glossary.md`
- [docs/start/how-to-read.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/how-to-read.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/how-to-read.md`
- [docs/start/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/index.md`
- [docs/start/modder-start.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/modder-start.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/modder-start.md`
- [docs/start/overview.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/start/overview.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/start/overview.md`
- [docs/status/index.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/status/index.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/status/index.md`
- [docs/status/log.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/status/log.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/status/log.md`
- [docs/status/numbers.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/status/numbers.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/status/numbers.md`
- [docs/status/roadmap.md](https://github.com/WannabeCoderLuc/foxre-wiki/blob/6923a407ccc66237823f42f5a7b03219a93090ad/docs/status/roadmap.md) — fetch ID: `source:repo:wannabecoderluc/foxre-wiki/docs/status/roadmap.md`

## MGSV emulator (historical)

ID: `repo:unknown321/mgsv_emulator` · [Source](https://github.com/unknown321/mgsv_emulator)

Credit — unknown321 and project contributors. [Evidence](https://github.com/unknown321/mgsv_emulator)

Historical Python client/server emulator and protocol research. The README describes the project as unfinished and abandoned and directs readers to unknown321/fuse. Consult current alternatives before using its setup instructions.

Origin: user. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:08.525925+00:00`. Revision (commit or package hash): `adb0f91db5077ed9ad260b288e9bc76bd3d2805d`.

- [README.md](https://github.com/unknown321/mgsv_emulator/blob/adb0f91db5077ed9ad260b288e9bc76bd3d2805d/README.md) — fetch ID: `source:repo:unknown321/mgsv_emulator/README.md`

## TPP server emulator

ID: `repo:alicealys/tpp-server-emulator` · [Source](https://github.com/alicealys/tpp-server-emulator)

Credit — alicealys and project contributors, unknown321 (acknowledged MGSV emulator project). [Evidence](https://github.com/alicealys/tpp-server-emulator/tree/2b291d43447e7f042289935ab379cb8eabcf7d0c)

Reimplementation of the TPP backend server. Read usage, Lua command scripting, and the command implementation progress table together; documented coverage is not proof of complete game compatibility.

Origin: user. Cached documents: 4. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-15T11:44:32.683187+00:00`. Revision (commit or package hash): `2b291d43447e7f042289935ab379cb8eabcf7d0c`.

- [README.md](https://github.com/alicealys/tpp-server-emulator/blob/2b291d43447e7f042289935ab379cb8eabcf7d0c/README.md) — fetch ID: `source:repo:alicealys/tpp-server-emulator/README.md`
- [docs/usage.md](https://github.com/alicealys/tpp-server-emulator/blob/2b291d43447e7f042289935ab379cb8eabcf7d0c/docs/usage.md) — fetch ID: `source:repo:alicealys/tpp-server-emulator/docs/usage.md`
- [docs/scripting.md](https://github.com/alicealys/tpp-server-emulator/blob/2b291d43447e7f042289935ab379cb8eabcf7d0c/docs/scripting.md) — fetch ID: `source:repo:alicealys/tpp-server-emulator/docs/scripting.md`
- [docs/progress.md](https://github.com/alicealys/tpp-server-emulator/blob/2b291d43447e7f042289935ab379cb8eabcf7d0c/docs/progress.md) — fetch ID: `source:repo:alicealys/tpp-server-emulator/docs/progress.md`

## Nucleus Game Fixes: MGSV research

ID: `repo:mxmstr/nucleusgamefixes` · [Source](https://github.com/mxmstr/NucleusGameFixes)

Credit — mxmstr and project contributors. [Evidence](https://github.com/mxmstr/NucleusGameFixes)

A wider Nucleus Co-op fixes repository containing MGSV-specific experiments. Start with MGSVOPython (command handlers and protocol code) and MGSVOfflineTest (native test project). The repository does not provide a root README. These sources alone do not establish working MGSV cooperative multiplayer.

Origin: user. Cached documents: 0. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:11.056410+00:00`. Revision (commit or package hash): `7143781ca33d0c6a430aba4606366cd507eb818c`.

## MGSV GitHub topic

ID: `topic:mgsv` · [Source](https://github.com/topics/mgsv)

Credit — Individual repository authors in the MGSV topic, GitHub hosts discovery. [Evidence](https://github.com/topics/mgsv)

Discovery index of public repositories tagged mgsv. Topic membership is supplied by repository maintainers and is not a compatibility, quality, or completeness endorsement. Repository descriptions are searchable; source code can be read on demand.

Origin: user. Cached documents: 0. Discovered repositories: 33.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:12.550753+00:00`. Revision (commit or package hash): `none`.

Discovery results are local. Check each project's contributor history before using its work.

## FoxKit 3

ID: `repo:joey35233/foxkit-3` · [Source](https://github.com/Joey35233/FoxKit-3)

Credit — Joey35233 and FoxKit 3 contributors, Yazed0071 (texture import and shader support), youarebritish (original FoxKit). [Evidence](https://github.com/Joey35233/FoxKit-3/tree/45169ba3ecb93b215caf98303e83a13b66c780b0)

FoxKit 3 Unity project. Its README is minimal; use the checked-in ProjectVersion file for the required editor version and repository_source to inspect implementation details. Keep this project distinct from the older youarebritish/FoxKit repository.

Origin: user. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-15T11:48:18.208629+00:00`. Revision (commit or package hash): `45169ba3ecb93b215caf98303e83a13b66c780b0`.

- [README.md](https://github.com/Joey35233/FoxKit-3/blob/45169ba3ecb93b215caf98303e83a13b66c780b0/README.md) — fetch ID: `source:repo:joey35233/foxkit-3/README.md`
- [FoxKit/ProjectSettings/ProjectVersion.txt](https://github.com/Joey35233/FoxKit-3/blob/45169ba3ecb93b215caf98303e83a13b66c780b0/FoxKit/ProjectSettings/ProjectVersion.txt) — fetch ID: `source:repo:joey35233/foxkit-3/FoxKit/ProjectSettings/ProjectVersion.txt`

## Joey35233 MGSV projects

ID: `profile:joey35233` · [Source](https://github.com/Joey35233)

Credit — joey35233. [Evidence](https://github.com/Joey35233)

Public project discovery for FoxKit, FoxLib, model/animation editors and Fox Engine format tools. Forks retain separate identities so their code and compatibility can be compared.

Origin: user. Cached documents: 0. Discovered repositories: 14.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:29:05.791023+00:00`. Revision (commit or package hash): `none`.

Profile relevance filter: `fox|mgsv|metal gear|mtar|trap|twpf|geom|sqar|makebite|mspm|obr`. Unrelated projects are excluded from this profile listing.

Discovery results are local. Check each project's contributor history before using its work.

## FoxKit (youarebritish)

ID: `repo:youarebritish/foxkit` · [Source](https://github.com/youarebritish/FoxKit)

Credit — youarebritish and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/FoxKit.md)

General-purpose Fox Engine data editor. The README documents Route Builder for importing, exporting, editing and creating AI route (.frt) files. Check the ProjectVersion file before opening the Unity project.

Origin: user. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:17.553463+00:00`. Revision (commit or package hash): `8fa6fea83d1b3fc959a12b3b71ceff38c5fede88`.

- [README.md](https://github.com/youarebritish/FoxKit/blob/8fa6fea83d1b3fc959a12b3b71ceff38c5fede88/README.md) — fetch ID: `source:repo:youarebritish/foxkit/README.md`
- [FoxKit/ProjectSettings/ProjectVersion.txt](https://github.com/youarebritish/FoxKit/blob/8fa6fea83d1b3fc959a12b3b71ceff38c5fede88/FoxKit/ProjectSettings/ProjectVersion.txt) — fetch ID: `source:repo:youarebritish/foxkit/FoxKit/ProjectSettings/ProjectVersion.txt`

## youarebritish MGSV projects

ID: `profile:youarebritish` · [Source](https://github.com/youarebritish)

Credit — youarebritish. [Evidence](https://github.com/youarebritish)

Public project discovery for FoxKit, FoxLib and examples, terrain/weather/lighting/VFX tools, and MGSV hash dictionaries.

Origin: user. Cached documents: 0. Discovered repositories: 12.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:18.019378+00:00`. Revision (commit or package hash): `none`.

Profile relevance filter: `fox|mgsv|metal gear|htre|twpf|lba|vfx|luminaire`. Unrelated projects are excluded from this profile listing.

Discovery results are local. Check each project's contributor history before using its work.

## SideOp Companion (SOC)

ID: `repo:morbidslinky/soc` · [Source](https://github.com/morbidslinky/SOC)

Credit — Morbidslinky and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/SideOp_Companion.md)

SideOp Companion is a .NET 8 UI tool for authoring custom sideops. The author moved usage guidance to the repository wiki. Infinite Heaven is required to play its custom sideops and use the QuickMenu preset.

Origin: user. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:19.422466+00:00`. Revision (commit or package hash): `f81a435f2765f96fcac679fc009b96c1fe7b1b61`.

- [README.md](https://github.com/morbidslinky/SOC/blob/f81a435f2765f96fcac679fc009b96c1fe7b1b61/README.md) — fetch ID: `source:repo:morbidslinky/soc/README.md`

## SideOp Companion guides

ID: `wiki:morbidslinky/soc` · [Source](https://github.com/morbidslinky/SOC/wiki)

Credit — Morbidslinky and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/SideOp_Companion.md)

SOC author's setup, details, scripting, building/testing, QuickMenu, patrol route and notification guides, indexed from the public GitHub wiki with its own commit provenance.

Origin: linked-documentation. Cached documents: 8. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:21.756677+00:00`. Revision (commit or package hash): `e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f`.

- [Guide:-Custom-Notifications.md](https://github.com/morbidslinky/SOC/wiki/Guide%3A-Custom-Notifications/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Guide:-Custom-Notifications.md`
- [Guide:-Enemy-Patrol-Routes.md](https://github.com/morbidslinky/SOC/wiki/Guide%3A-Enemy-Patrol-Routes/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Guide:-Enemy-Patrol-Routes.md`
- [Guide:-In‐Game-QuickMenu.md](https://github.com/morbidslinky/SOC/wiki/Guide%3A-In%E2%80%90Game-QuickMenu/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Guide:-In‐Game-QuickMenu.md`
- [Home.md](https://github.com/morbidslinky/SOC/wiki/Home/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Home.md`
- [Step-1:-Setup.md](https://github.com/morbidslinky/SOC/wiki/Step-1%3A-Setup/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Step-1:-Setup.md`
- [Step-2:-Details.md](https://github.com/morbidslinky/SOC/wiki/Step-2%3A-Details/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Step-2:-Details.md`
- [Step-3:-Scripting.md](https://github.com/morbidslinky/SOC/wiki/Step-3%3A-Scripting/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Step-3:-Scripting.md`
- [Step-4:-Building,-Saving,-Loading.md](https://github.com/morbidslinky/SOC/wiki/Step-4%3A-Building%2C-Saving%2C-Loading/e53258907b6d7a17ddf6f42c2f30c6d3cd13b09f) — fetch ID: `source:wiki:morbidslinky/soc/Step-4:-Building,-Saving,-Loading.md`

## fuse

ID: `repo:unknown321/fuse` · [Source](https://github.com/unknown321/fuse)

Credit — unknown321 and project contributors. [Evidence](https://github.com/unknown321/fuse)

Successor reference explicitly linked at the top of the archived unknown321/mgsv_emulator README. Consult this repository's own documentation for current scope and requirements.

Origin: linked-successor. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-07T08:25:23.330787+00:00`. Revision (commit or package hash): `4aa4c14c71d50b4045da8cf9f2a42335367866ea`.

- [README.md](https://github.com/unknown321/fuse/blob/4aa4c14c71d50b4045da8cf9f2a42335367866ea/README.md) — fetch ID: `source:repo:unknown321/fuse/README.md`

## File Monolith toolset

ID: `repo:morbidslinky/filemonolith` · [Source](https://github.com/morbidslinky/FileMonolith)

Credit — Morbidslinky and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/File_Monolith.md)

Publisher's .NET 8 WinForms suite: Archive Unpacker, Mass Texture Converter, File Proliferator, Filename Updater, Archive Transferrer, Texture Aggregator and Regex File Copier. Refreshable README documents all seven components. Archive Transferrer affects game files and needs a separate, explicit game-workflow decision; inclusion here does not execute it.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:35.133689+00:00`. Revision (commit or package hash): `cd5440857238c21aa9e6174803d211cf3543b630`.

- [README.md](https://github.com/morbidslinky/FileMonolith/blob/cd5440857238c21aa9e6174803d211cf3543b630/README.md) — fetch ID: `source:repo:morbidslinky/filemonolith/README.md`

## FMDL Studio V2 publisher source

ID: `repo:bobdoleowndu/fmdl-studio-v2` · [Source](https://github.com/BobDoleOwndU/FMDL-Studio-v2)

Credit — BobDoleOwndU, Joey35233, youarebritish (sai), Tex, Highflex, revel8n, Jayveerk, cra0kalo, HeartlessSeph. [Evidence](https://github.com/BobDoleOwndU/FMDL-Studio-v2/blob/d580b94215cc007df6c38bdb0bfce6a0f30e4701/README.md)

Fox Engine model importer/exporter hosted in Unity, with a documented Blender interchange workflow. It is not a standalone Blender add-on. Read the author's setup wiki and current Collada compatibility issue before selecting Blender/Unity versions.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:36.470936+00:00`. Revision (commit or package hash): `d580b94215cc007df6c38bdb0bfce6a0f30e4701`.

- [README.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/blob/d580b94215cc007df6c38bdb0bfce6a0f30e4701/README.md) — fetch ID: `source:repo:bobdoleowndu/fmdl-studio-v2/README.md`

## FvTwool publisher source

ID: `repo:bobdoleowndu/fvtwool` · [Source](https://github.com/BobDoleOwndU/FvTwool)

Credit — BobDoleOwndU and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/FvTwool.md)

GUI editor for MGSV .fv2 form variations. Publisher notes cover string/hash fields, external file paths with extensions, and hexadecimal variable types. The existing downloaded GUI executable is tracked separately from runnable converter adapters.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:37.670199+00:00`. Revision (commit or package hash): `948a7cf6ceca5ff4bae6a06a0a8d13c95500924a`.

- [README.md](https://github.com/BobDoleOwndU/FvTwool/blob/948a7cf6ceca5ff4bae6a06a0a8d13c95500924a/README.md) — fetch ID: `source:repo:bobdoleowndu/fvtwool/README.md`

## SnakeBite and MakeBite source

ID: `repo:tinmantex/snakebite` · [Source](https://github.com/TinManTex/SnakeBite)

Credit — topher-au, TinManTex, Morbidslinky, ZipfsLaw, project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/SnakeBite_Mod_Manager.md)

Established mod manager and included MakeBite package builder. README documents .mgsv packages and command-line entry points, but this MCP does not install/uninstall mods in a game directory. Open issue reports include game-build and locale compatibility concerns; match releases against the user's exact executable before installation.

Origin: tool-audit-2026-10-10. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:39.440283+00:00`. Revision (commit or package hash): `c27745707777254b5a4842d78c6e3ba51d5bc80b`.

- [README.md](https://github.com/TinManTex/SnakeBite/blob/c27745707777254b5a4842d78c6e3ba51d5bc80b/README.md) — fetch ID: `source:repo:tinmantex/snakebite/README.md`
- [Developers.txt](https://github.com/TinManTex/SnakeBite/blob/c27745707777254b5a4842d78c6e3ba51d5bc80b/Developers.txt) — fetch ID: `source:repo:tinmantex/snakebite/Developers.txt`

## Infinite Heaven source

ID: `repo:tinmantex/infiniteheaven` · [Source](https://github.com/TinManTex/InfiniteHeaven)

Credit — TinManTex and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/Infinite_Heaven.md)

Gameplay and mod-development framework documented by the MGSV wiki. Useful for custom missions, Lua loading and development workflows. Documentation describes particular game/framework versions; current compatibility requires matching the user's installation.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:40.745321+00:00`. Revision (commit or package hash): `b0bfab4c0cebc7b8945c4efa4481020bedaec696`.

- [ReadMe.txt](https://github.com/TinManTex/InfiniteHeaven/blob/b0bfab4c0cebc7b8945c4efa4481020bedaec696/ReadMe.txt) — fetch ID: `source:repo:tinmantex/infiniteheaven/ReadMe.txt`

## IHHook source and developer notes

ID: `repo:tinmantex/ihhook` · [Source](https://github.com/TinManTex/IHHook)

Credit — TinManTex, ZipfsLaw, project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/IHHook.md)

Infinite Heaven companion native hook with Lua extensions, logging, named pipes and Ghidra development scripts. Hook addresses are executable-version-dependent. Source inspection is available; no DLL is injected or deployed by this MCP integration.

Origin: tool-audit-2026-10-10. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:42.925325+00:00`. Revision (commit or package hash): `71801f1cb861a1e1ebad051be222e34a5355b4fc`.

- [README.md](https://github.com/TinManTex/IHHook/blob/71801f1cb861a1e1ebad051be222e34a5355b4fc/README.md) — fetch ID: `source:repo:tinmantex/ihhook/README.md`
- [Developers.txt](https://github.com/TinManTex/IHHook/blob/71801f1cb861a1e1ebad051be222e34a5355b4fc/Developers.txt) — fetch ID: `source:repo:tinmantex/ihhook/Developers.txt`

## Zeta framework source

ID: `repo:zipfslaw/zeta` · [Source](https://github.com/ZipfsLaw/Zeta)

Credit — ZipfsLaw and project contributors. [Evidence](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/2326cdf753a6fcfefb1867dd66ed97a078d4d114/wiki/Zeta.md)

Infinite Heaven add-on that expands MGSV modding capabilities. Useful reference for custom equipment/content and Lua extension development; follow its dependency and build requirements.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:44.180856+00:00`. Revision (commit or package hash): `2d7465d763f2738c670e9ca6ad7eb6083ac4a84d`.

- [README.md](https://github.com/ZipfsLaw/Zeta/blob/2d7465d763f2738c670e9ca6ad7eb6083ac4a84d/README.md) — fetch ID: `source:repo:zipfslaw/zeta/README.md`

## Fox Engine MTAR Tools for Blender

ID: `repo:mctrollin/fox_engine_mtar_tools_blender` · [Source](https://github.com/mctrollin/fox_engine_mtar_tools_blender)

Credit — mctrollin and project contributors. [Evidence](https://github.com/mctrollin/fox_engine_mtar_tools_blender)

Blender add-on for importing/exporting MGSV GZ/TPP MTAR animation data, mapping tracks to custom rigs, and handling GANI1/GANI2. Author states actually supported Blender versions are 4.4+, documents unsupported track types and warns repeated round trips can degrade data. MtarTool is the archive converter; this add-on is the animation-authoring host integration.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:45.408676+00:00`. Revision (commit or package hash): `7fa90e589349ad4ba87102f0061a8d8d343a8bf4`.

- [README.md](https://github.com/mctrollin/fox_engine_mtar_tools_blender/blob/7fa90e589349ad4ba87102f0061a8d8d343a8bf4/README.md) — fetch ID: `source:repo:mctrollin/fox_engine_mtar_tools_blender/README.md`

## MGSV Normal Map Channels Converter

ID: `repo:chocmake/mgsv-normal-map-channels-converter` · [Source](https://github.com/chocmake/MGSV-Normal-Map-Channels-Converter)

Credit — chocmake and project contributors. [Evidence](https://github.com/chocmake/MGSV-Normal-Map-Channels-Converter)

Publisher script for converting DDS channel layouts between Fox Engine and regular normal maps. Requires ImageMagick 7+. This complements FTEX container conversion; no arbitrary batch script execution is exposed through MCP.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:46.589730+00:00`. Revision (commit or package hash): `ad51fe7200cba6320e7482e362d4c1ab6ef666c7`.

- [README.md](https://github.com/chocmake/MGSV-Normal-Map-Channels-Converter/blob/ad51fe7200cba6320e7482e362d4c1ab6ef666c7/README.md) — fetch ID: `source:repo:chocmake/mgsv-normal-map-channels-converter/README.md`

## MGSV lookup dictionaries · TinManTex original

ID: `repo:tinmantex/mgsv-lookup-strings` · [Source](https://github.com/TinManTex/mgsv-lookup-strings)

Credit — TinManTex (original repository creator and maintainer) with youarebritish, secaproject, unknown321 and community contributors. [Evidence](https://github.com/TinManTex/mgsv-lookup-strings/blob/0d50b08a0e348e270abfff1c97cebf4454ac2b83/Readme.txt)

TinManTex maintains the original collection of Fox Engine dictionaries, hash dumps and raw candidate strings. Query both local indexes with search_lookup or search_wiki. Trace the exact file, title, scheme and line before reuse. Installed converter dictionaries stay unchanged.

Origin: tool-audit-2026-10-10. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:48.025138+00:00`. Revision (commit or package hash): `0d50b08a0e348e270abfff1c97cebf4454ac2b83`.

- [Readme.txt](https://github.com/TinManTex/mgsv-lookup-strings/blob/0d50b08a0e348e270abfff1c97cebf4454ac2b83/Readme.txt) — fetch ID: `source:repo:tinmantex/mgsv-lookup-strings/Readme.txt`

## MGSV lookup dictionaries · kapuragu fork

ID: `repo:kapuragu/mgsv-lookup-strings` · [Source](https://github.com/kapuragu/mgsv-lookup-strings)

Credit — kapuragu (fork maintainer and contributor) of TinManTex's original project with unknown321 and community contributors. [Evidence](https://github.com/kapuragu/mgsv-lookup-strings/blob/5762c20fb248fcef67946e0869704fabb99893eb/Readme.txt)

kapuragu maintains this fork of TinManTex’s original. It adds and revises dictionary material, including MGO PFTXS hash observations. Query both local indexes with search_lookup or search_wiki. Trace the exact file, title, scheme and line before reuse. Installed converter dictionaries stay unchanged.

Origin: lookup-pair-2026-12-15. Cached documents: 1. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-15T22:08:49.986374+00:00`. Revision (commit or package hash): `5762c20fb248fcef67946e0869704fabb99893eb`.

- [Readme.txt](https://github.com/kapuragu/mgsv-lookup-strings/blob/5762c20fb248fcef67946e0869704fabb99893eb/Readme.txt) — fetch ID: `source:repo:kapuragu/mgsv-lookup-strings/Readme.txt`

## wwiser Wwise bank inspector

ID: `repo:bnnm/wwiser` · [Source](https://github.com/bnnm/wwiser)

Credit — bnnm and project contributors. [Evidence](https://github.com/bnnm/wwiser)

Wwise .bnk parser and inspector with CLI/GUI support and TXTP generation. Author explicitly states it cannot modify banks. Use for bank/event research alongside the existing audio converters; source/documentation is indexed, but no new executable adapter is claimed.

Origin: tool-audit-2026-10-10. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-10T18:52:49.146019+00:00`. Revision (commit or package hash): `08e937b649bc7007c234bbd59e34a41d5eef3b38`.

- [README.md](https://github.com/bnnm/wwiser/blob/08e937b649bc7007c234bbd59e34a41d5eef3b38/README.md) — fetch ID: `source:repo:bnnm/wwiser/README.md`
- [doc/WWISER.md](https://github.com/bnnm/wwiser/blob/08e937b649bc7007c234bbd59e34a41d5eef3b38/doc/WWISER.md) — fetch ID: `source:repo:bnnm/wwiser/doc/WWISER.md`

## FMDL Studio V2 author guides

ID: `wiki:bobdoleowndu/fmdl-studio-v2` · [Source](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki)

Credit — BobDoleOwndU, Joey35233, youarebritish (sai), Tex, Highflex, revel8n, Jayveerk, cra0kalo, HeartlessSeph. [Evidence](https://github.com/BobDoleOwndU/FMDL-Studio-v2/blob/d580b94215cc007df6c38bdb0bfce6a0f30e4701/README.md)

Author-maintained setup and model editing/export guides. These are indexed at the wiki's own commit, separately from the Unity source repository.

Origin: linked-documentation. Cached documents: 8. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-10-11T20:08:29.360393+00:00`. Revision (commit or package hash): `2cdaa4eefe9b8f57357e865870d902e961fb82d9`.

- [Converting-an-Fmdl-to-COLLADA.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Converting-an-Fmdl-to-COLLADA/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Converting-an-Fmdl-to-COLLADA.md`
- [Copy-Mesh-Settings-Tool.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Copy-Mesh-Settings-Tool/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Copy-Mesh-Settings-Tool.md`
- [Exporting-an-Fmdl.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Exporting-an-Fmdl/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Exporting-an-Fmdl.md`
- [Home.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Home/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Home.md`
- [Important-Bone-List.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Important-Bone-List/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Important-Bone-List.md`
- [Importing-an-Fmdl.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Importing-an-Fmdl/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Importing-an-Fmdl.md`
- [Setting-up-Fmdl-Studio-v2.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Setting-up-Fmdl-Studio-v2/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Setting-up-Fmdl-Studio-v2.md`
- [Using-the-Material-Preset-Editor.md](https://github.com/BobDoleOwndU/FMDL-Studio-v2/wiki/Using-the-Material-Preset-Editor/2cdaa4eefe9b8f57357e865870d902e961fb82d9) — fetch ID: `source:wiki:bobdoleowndu/fmdl-studio-v2/Using-the-Material-Preset-Editor.md`

## Fox_Parser format toolkit

ID: `repo:captainzero93/fox_parser` · [Source](https://github.com/captainzero93/Fox_Parser)

Credit — captainzero93 (publisher); upstream Fox_Parser contributors. [Evidence](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/README.md)

Fox_Parser, also known as Fox Parser or FoxParser, is the publisher's CLI/drag-drop format toolkit for scoped archive and texture edits. The README describes FTEX/DDS metadata sidecars, partial-mip gathering, loose high-mip indexing, header-first scans, scoped texture propagation and non-destructive dictionary merges. Credits upstream Fox_Parser, GzsTool, FtexTool, datfpk and community dictionaries. Publisher fidelity/regression assurances are source claims; this MCP has not built or executed it.

Origin: community-update-2026-12-01. Cached documents: 8. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:04.400884+00:00`. Revision (commit or package hash): `e889474b7aa80a2dacc08e2cca6a997baad2f013`.

- [README.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/README.md) — fetch ID: `source:repo:captainzero93/fox_parser/README.md`
- [MgsvModBldr.Tools.App/MgsvModBldr.Tools.App.csproj](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/MgsvModBldr.Tools.App/MgsvModBldr.Tools.App.csproj) — fetch ID: `source:repo:captainzero93/fox_parser/MgsvModBldr.Tools.App/MgsvModBldr.Tools.App.csproj`
- [HANDOFF_GZ_ANIM.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/HANDOFF_GZ_ANIM.md) — fetch ID: `source:repo:captainzero93/fox_parser/HANDOFF_GZ_ANIM.md`
- [IHHOOK_TEXTURE_OVERRIDE.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/IHHOOK_TEXTURE_OVERRIDE.md) — fetch ID: `source:repo:captainzero93/fox_parser/IHHOOK_TEXTURE_OVERRIDE.md`
- [MOG_FORMAT.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/MOG_FORMAT.md) — fetch ID: `source:repo:captainzero93/fox_parser/MOG_FORMAT.md`
- [MOTIONPOINTS.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/MOTIONPOINTS.md) — fetch ID: `source:repo:captainzero93/fox_parser/MOTIONPOINTS.md`
- [MTAR_FORMAT.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/MTAR_FORMAT.md) — fetch ID: `source:repo:captainzero93/fox_parser/MTAR_FORMAT.md`
- [MgsvModBldr.Tools.Ui/FORMATS.md](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/MgsvModBldr.Tools.Ui/FORMATS.md) — fetch ID: `source:repo:captainzero93/fox_parser/MgsvModBldr.Tools.Ui/FORMATS.md`

## MGSV TextureStreamerFixes

ID: `repo:captainzero93/mgsv-texturestreamerfixes` · [Source](https://github.com/captainzero93/MGSV-TextureStreamerFixes)

Credit — captainzero93 (GitHub publisher and MIT copyright), Choom Raider (Nexus creator display name), ChoomRaider (Nexus uploader), ClearEdge (device/adapter VRAM method), Infinite Heaven and MGSV_HookSample contributors, TsudaKageyu / MinHook. [Evidence](https://github.com/captainzero93/MGSV-TextureStreamerFixes/blob/9d27b597affe7fceb4066f09ea3e150621d480c9/README.md)

Runtime Infinite Heaven plugin for Steam TPP 1.0.15.4 EN. Publisher describes reading VRAM from the game's D3D11 device, streamer reconfiguration, cap/degrade patches, texture-upgrade changes and a small-pool fallback. Its documented ceiling is 4095 MB and the 4880-texture handle limit remains. Build/timestamp/original-byte checks are documented guards, not our local safety or performance proof. This is an in-game plugin, not a texture container converter.

Origin: community-update-2026-12-01. Cached documents: 3. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:05.070086+00:00`. Revision (commit or package hash): `9d27b597affe7fceb4066f09ea3e150621d480c9`.

- [README.md](https://github.com/captainzero93/MGSV-TextureStreamerFixes/blob/9d27b597affe7fceb4066f09ea3e150621d480c9/README.md) — fetch ID: `source:repo:captainzero93/mgsv-texturestreamerfixes/README.md`
- [RESEARCH.md](https://github.com/captainzero93/MGSV-TextureStreamerFixes/blob/9d27b597affe7fceb4066f09ea3e150621d480c9/RESEARCH.md) — fetch ID: `source:repo:captainzero93/mgsv-texturestreamerfixes/RESEARCH.md`
- [LICENSE](https://github.com/captainzero93/MGSV-TextureStreamerFixes/blob/9d27b597affe7fceb4066f09ea3e150621d480c9/LICENSE) — fetch ID: `source:repo:captainzero93/mgsv-texturestreamerfixes/LICENSE`

## Obj2Nav2 NAV2 authoring utility

ID: `repo:oldbanana12/obj2nav2` · [Source](https://github.com/oldbanana12/Obj2Nav2)

Credit — oldbanana12 / OldBanana12. [Evidence](https://github.com/oldbanana12/Obj2Nav2/blob/ecad569749ed673fc6de711187da8a2a8388d29a/README.md)

Converts a Wavefront OBJ walkable surface into output.nav2. OldBanana12's documented workflow uses game scale and coordinates, triangulated simple surfaces, clearance around obstacles, Blender Z/game Y awareness and actor spawns above the mesh. GEOMS geometry can serve as a placement/boundary guide; Nav2Parser can inspect the result. Native pathing tests are still required. This is a verified public utility reference, not an identification of the unresolved Rollin tool.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:05.630703+00:00`. Revision (commit or package hash): `ecad569749ed673fc6de711187da8a2a8388d29a`.

- [README.md](https://github.com/oldbanana12/Obj2Nav2/blob/ecad569749ed673fc6de711187da8a2a8388d29a/README.md) — fetch ID: `source:repo:oldbanana12/obj2nav2/README.md`
- [Obj2Nav2/Obj2Nav2.csproj](https://github.com/oldbanana12/Obj2Nav2/blob/ecad569749ed673fc6de711187da8a2a8388d29a/Obj2Nav2/Obj2Nav2.csproj) — fetch ID: `source:repo:oldbanana12/obj2nav2/Obj2Nav2/Obj2Nav2.csproj`

## Nav2Parser (OldBanana12 fork)

ID: `repo:oldbanana12/nav2parser` · [Source](https://github.com/oldbanana12/Nav2Parser)

Credit — oldbanana12 / OldBanana12, BobDoleOwndU (explicit original project credit). [Evidence](https://github.com/oldbanana12/Nav2Parser/blob/e90a3e9d218a04fb04ad5c0a52effc584aa38987/README.md)

NAV2 inspector that exports mesh/graph OBJ and PNG views and offers interactive CLI inspection. The README explicitly credits the original BobDoleOwndU project. Some structures remain uncertain, and projected graph views are awkward for vertically layered maps. Inspection/export does not establish NAV2 authoring or a round-trip writer.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:06.157156+00:00`. Revision (commit or package hash): `e90a3e9d218a04fb04ad5c0a52effc584aa38987`.

- [README.md](https://github.com/oldbanana12/Nav2Parser/blob/e90a3e9d218a04fb04ad5c0a52effc584aa38987/README.md) — fetch ID: `source:repo:oldbanana12/nav2parser/README.md`
- [Nav2Parser.csproj](https://github.com/oldbanana12/Nav2Parser/blob/e90a3e9d218a04fb04ad5c0a52effc584aa38987/Nav2Parser.csproj) — fetch ID: `source:repo:oldbanana12/nav2parser/Nav2Parser.csproj`

## NAV2 format notes and 010 Editor template

ID: `repo:oldbanana12/nav2` · [Source](https://github.com/oldbanana12/Nav2)

Credit — oldbanana12 / OldBanana12. [Evidence](https://github.com/oldbanana12/Nav2/blob/c97659afd9aaf5d9d33353fa9c3afa4f58e45497/README.md)

Historical NAV2 format research and a 010 Editor template, linking Obj2Nav2 and Nav2Parser. Mesh groups, segments, navigation graphs and encoded coordinates are described alongside explicitly uncertain fields. Keep these historical interpretations separate from FoxRE's separately pinned evidence.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:06.705479+00:00`. Revision (commit or package hash): `c97659afd9aaf5d9d33353fa9c3afa4f58e45497`.

- [README.md](https://github.com/oldbanana12/Nav2/blob/c97659afd9aaf5d9d33353fa9c3afa4f58e45497/README.md) — fetch ID: `source:repo:oldbanana12/nav2/README.md`
- [nav2.bt](https://github.com/oldbanana12/Nav2/blob/c97659afd9aaf5d9d33353fa9c3afa4f58e45497/nav2.bt) — fetch ID: `source:repo:oldbanana12/nav2/nav2.bt`

## nav2_blender visualization add-on

ID: `repo:kapuragu/nav2_blender` · [Source](https://github.com/kapuragu/nav2_blender)

Credit — JinMar (original add-on, README), kapuragu (maintainer and MIT copyright), OldBanana12, sai, Bob and other credited format contributors. [Evidence](https://github.com/kapuragu/nav2_blender/blob/b9b9f96aab9a65f32ba339b21b6d451ed0add8f3/README.md)

JinMar's Fox Engine NAV2 Blender importer as maintained by kapuragu. The README credits OldBanana12's research and the community's binary templates. Source metadata names Blender 3.3.0. The inspected import operator provides visualization geometry; an authoring exporter and compatibility with newer Blender versions are not established.

Origin: community-update-2026-12-01. Cached documents: 3. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:07.339734+00:00`. Revision (commit or package hash): `b9b9f96aab9a65f32ba339b21b6d451ed0add8f3`.

- [README.md](https://github.com/kapuragu/nav2_blender/blob/b9b9f96aab9a65f32ba339b21b6d451ed0add8f3/README.md) — fetch ID: `source:repo:kapuragu/nav2_blender/README.md`
- [LICENSE](https://github.com/kapuragu/nav2_blender/blob/b9b9f96aab9a65f32ba339b21b6d451ed0add8f3/LICENSE) — fetch ID: `source:repo:kapuragu/nav2_blender/LICENSE`
- [__init__.py](https://github.com/kapuragu/nav2_blender/blob/b9b9f96aab9a65f32ba339b21b6d451ed0add8f3/__init__.py) — fetch ID: `source:repo:kapuragu/nav2_blender/__init__.py`

## GeomsParser geometry inspector

ID: `repo:oldbanana12/geomsparser` · [Source](https://github.com/oldbanana12/GeomsParser)

Credit — oldbanana12 / OldBanana12. [Evidence](https://github.com/oldbanana12/GeomsParser/blob/e83fd086affe552b120b32f83e2c0b46ed2fdea0/README.md)

OldBanana12's GEOMS inspector exports geometry to geoms.obj. The author calls it a naive parser that ignores unknown structures. Obj2Nav2 links it as an optional guide for map boundaries/collision when constructing a walkable surface; this is geometry reference, not a GEOMS writer or native collision test.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:07.826852+00:00`. Revision (commit or package hash): `e83fd086affe552b120b32f83e2c0b46ed2fdea0`.

- [README.md](https://github.com/oldbanana12/GeomsParser/blob/e83fd086affe552b120b32f83e2c0b46ed2fdea0/README.md) — fetch ID: `source:repo:oldbanana12/geomsparser/README.md`
- [LICENSE](https://github.com/oldbanana12/GeomsParser/blob/e83fd086affe552b120b32f83e2c0b46ed2fdea0/LICENSE) — fetch ID: `source:repo:oldbanana12/geomsparser/LICENSE`

## RouteSetTool FRT source reference

ID: `repo:kapuragu/routesettool` · [Source](https://github.com/kapuragu/RouteSetTool)

Credit — kapuragu, youarebritish (FoxKit Route Builder and FoxLib credit). [Evidence](https://github.com/kapuragu/RouteSetTool/blob/dd0cf37d7a05584a537d6e5c3eb711d6183b646d/README.md)

Documented FRT/XML converter with format 3 for TPP/Survive and optional format 2 for GZ. The README describes GZ event conversion, route/reference whitelisting and file combination; the reviewed v1 release notes add parameter JSON/user dictionary support. These are publisher capabilities, requiring owned-file round trips and runtime route checks before use as proof.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:08.369092+00:00`. Revision (commit or package hash): `dd0cf37d7a05584a537d6e5c3eb711d6183b646d`.

- [README.md](https://github.com/kapuragu/RouteSetTool/blob/dd0cf37d7a05584a537d6e5c3eb711d6183b646d/README.md) — fetch ID: `source:repo:kapuragu/routesettool/README.md`
- [LICENSE](https://github.com/kapuragu/RouteSetTool/blob/dd0cf37d7a05584a537d6e5c3eb711d6183b646d/LICENSE) — fetch ID: `source:repo:kapuragu/routesettool/LICENSE`

## TrapTool publisher source

ID: `repo:kapuragu/traptool` · [Source](https://github.com/kapuragu/TrapTool)

Credit — kapuragu, youarebritish (LbaTool source credit). [Evidence](https://github.com/kapuragu/TrapTool/blob/db64e59e41c96f4c91b4f44654f41acb71dc29b8/README.md)

Publisher source for TRAP GeoTrap/XML conversion, based on youarebritish's LbaTool. The documented tag list retains unnamed hashes and uncertain behavior. This source reference complements the existing traptool adapter; it does not upgrade its separately recorded installed binary or add a second executable route.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:08.809801+00:00`. Revision (commit or package hash): `db64e59e41c96f4c91b4f44654f41acb71dc29b8`.

- [README.md](https://github.com/kapuragu/TrapTool/blob/db64e59e41c96f4c91b4f44654f41acb71dc29b8/README.md) — fetch ID: `source:repo:kapuragu/traptool/README.md`
- [LICENSE](https://github.com/kapuragu/TrapTool/blob/db64e59e41c96f4c91b4f44654f41acb71dc29b8/LICENSE) — fetch ID: `source:repo:kapuragu/traptool/LICENSE`

## TcvpTool publisher source

ID: `repo:kapuragu/tcvptool` · [Source](https://github.com/kapuragu/TcvpTool)

Credit — kapuragu, youarebritish (LbaTool source and help credit). [Evidence](https://github.com/kapuragu/TcvpTool/blob/6e3c961f838cbc117dca17e17783337d922a753f/README.md)

Publisher source for TppCoverPoint TCVP/XML conversion, credited to youarebritish's LbaTool. The v0.6 release distinguishes TPP short parameters from GZ byte parameters, so XML/game version matters. This source review complements the existing tcvptool adapter without changing its installed release.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:09.266511+00:00`. Revision (commit or package hash): `6e3c961f838cbc117dca17e17783337d922a753f`.

- [README.md](https://github.com/kapuragu/TcvpTool/blob/6e3c961f838cbc117dca17e17783337d922a753f/README.md) — fetch ID: `source:repo:kapuragu/tcvptool/README.md`
- [LICENSE](https://github.com/kapuragu/TcvpTool/blob/6e3c961f838cbc117dca17e17783337d922a753f/LICENSE) — fetch ID: `source:repo:kapuragu/tcvptool/LICENSE`

## TwpfXmlTool weather parameter utility

ID: `repo:kapuragu/twpfxmltool` · [Source](https://github.com/kapuragu/TwpfXmlTool)

Credit — kapuragu. [Evidence](https://github.com/kapuragu/TwpfXmlTool/blob/f15c365a2ae2169003a0effe30c7b5540a1a3113/README.md)

Public TWPF Weather Parameter/XML reader and writer. Reviewed v1.1 release notes correct the swapped density_noise0_ratio and density_envelope0_add names. This supersedes historical advice that no weather writer exists; retain that earlier advice as dated history. No local conversion or weather behavior is proved by indexing the source.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:10.071302+00:00`. Revision (commit or package hash): `f15c365a2ae2169003a0effe30c7b5540a1a3113`.

- [README.md](https://github.com/kapuragu/TwpfXmlTool/blob/f15c365a2ae2169003a0effe30c7b5540a1a3113/README.md) — fetch ID: `source:repo:kapuragu/twpfxmltool/README.md`
- [LICENSE](https://github.com/kapuragu/TwpfXmlTool/blob/f15c365a2ae2169003a0effe30c7b5540a1a3113/LICENSE) — fetch ID: `source:repo:kapuragu/twpfxmltool/LICENSE`

## GrxArrayTool publisher source

ID: `repo:kapuragu/grxarraytool` · [Source](https://github.com/kapuragu/GrxArrayTool)

Credit — kapuragu, youarebritish (LbaTool source and help credit). [Evidence](https://github.com/kapuragu/GrxArrayTool/blob/3c5008c827b84d54cec882571770fea430ff9269/README.md)

Publisher source for GRXLA/GRXOC light-array decompilation and compilation, based on LbaTool. The reviewed v0.2 release corrects terminology and limits multiple LightArea/IrradiationPoint structures. This reference complements the existing grxarraytool adapter without silently replacing its binary.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:10.507516+00:00`. Revision (commit or package hash): `3c5008c827b84d54cec882571770fea430ff9269`.

- [README.md](https://github.com/kapuragu/GrxArrayTool/blob/3c5008c827b84d54cec882571770fea430ff9269/README.md) — fetch ID: `source:repo:kapuragu/grxarraytool/README.md`
- [LICENSE](https://github.com/kapuragu/GrxArrayTool/blob/3c5008c827b84d54cec882571770fea430ff9269/LICENSE) — fetch ID: `source:repo:kapuragu/grxarraytool/LICENSE`

## LpshTool experimental lighting research

ID: `repo:kapuragu/lpshtool` · [Source](https://github.com/kapuragu/LpshTool)

Credit — kapuragu. [Evidence](https://github.com/kapuragu/LpshTool/blob/e235a9943f61ae303f3131a599d27bcc7da167fc/README.md)

Experimental Light Probe Spherical Harmonics tool. The README explicitly labels it experimental and no release was identified. Its exact read/write behavior and local correctness remain unverified; retain it as a research source rather than a qualified automated converter.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:11.370662+00:00`. Revision (commit or package hash): `e235a9943f61ae303f3131a599d27bcc7da167fc`.

- [README.md](https://github.com/kapuragu/LpshTool/blob/e235a9943f61ae303f3131a599d27bcc7da167fc/README.md) — fetch ID: `source:repo:kapuragu/lpshtool/README.md`
- [LICENSE](https://github.com/kapuragu/LpshTool/blob/e235a9943f61ae303f3131a599d27bcc7da167fc/LICENSE) — fetch ID: `source:repo:kapuragu/lpshtool/LICENSE`

## V Framework publisher source

ID: `repo:yazed0071/v_framework` · [Source](https://github.com/Yazed0071/V_Framework)

Credit — Yazed0071, MinHook contributors, Lua 5.1 contributors. [Evidence](https://github.com/Yazed0071/V_Framework/blob/2df0ae5457c467eeeb44691dcb1b617c9788c759/README.md)

Publisher framework source corresponding to the expanded current wiki guides for route events, UI, buddy outfits, custom weapons and outfits. It includes build-specific native hooks and Lua support. Publisher README and current wiki installation placement differ; this entry preserves both sources rather than selecting an unverified deployment path.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:11.821023+00:00`. Revision (commit or package hash): `2df0ae5457c467eeeb44691dcb1b617c9788c759`.

- [README.md](https://github.com/Yazed0071/V_Framework/blob/2df0ae5457c467eeeb44691dcb1b617c9788c759/README.md) — fetch ID: `source:repo:yazed0071/v_framework/README.md`
- [LICENSE](https://github.com/Yazed0071/V_Framework/blob/2df0ae5457c467eeeb44691dcb1b617c9788c759/LICENSE) — fetch ID: `source:repo:yazed0071/v_framework/LICENSE`

## fntTool glyph/atlas source reference

ID: `repo:yazed0071/fnttool` · [Source](https://github.com/Yazed0071/fntTool)

Credit — Yazed0071. [Evidence](https://github.com/Yazed0071/fntTool/blob/d09479b8bb151c3a4e0b81e1e87ecf714604347a/README.md)

FNT/XML glyph and atlas inspection/conversion source. This .fnt utility is distinct from the existing .ffnt adapter; neither the file format nor its executable is an alias for ffnttool.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:12.340717+00:00`. Revision (commit or package hash): `d09479b8bb151c3a4e0b81e1e87ecf714604347a`.

- [README.md](https://github.com/Yazed0071/fntTool/blob/d09479b8bb151c3a4e0b81e1e87ecf714604347a/README.md) — fetch ID: `source:repo:yazed0071/fnttool/README.md`
- [LICENSE](https://github.com/Yazed0071/fntTool/blob/d09479b8bb151c3a4e0b81e1e87ecf714604347a/LICENSE) — fetch ID: `source:repo:yazed0071/fnttool/LICENSE`

## FoxEngine.TranslationTool maintained fork

ID: `repo:kapuragu/foxengine.translationtool` · [Source](https://github.com/kapuragu/FoxEngine.TranslationTool)

Credit — kapuragu (fork maintainer), TinManTex (fork parent), Atvaark (original source), Joey (sorting research credit). [Evidence](https://github.com/kapuragu/FoxEngine.TranslationTool/blob/fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2/README.md)

Translation-tool fork linked by the current wiki Localization guide, with release v0.2.9 / asset v0.2.9b and credited sorting research. The README warns that missing XML values can crash repacking. Keep this latest source/documentation separate from the older pinned translation executables used by existing adapters.

Origin: community-update-2026-12-01. Cached documents: 2. Discovered repositories: 0.
Coverage: `cached-upstream`. Retrieved: `2026-12-02T00:56:12.845416+00:00`. Revision (commit or package hash): `fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2`.

- [README.md](https://github.com/kapuragu/FoxEngine.TranslationTool/blob/fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2/README.md) — fetch ID: `source:repo:kapuragu/foxengine.translationtool/README.md`
- [LICENSE](https://github.com/kapuragu/FoxEngine.TranslationTool/blob/fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2/LICENSE) — fetch ID: `source:repo:kapuragu/foxengine.translationtool/LICENSE`

## Ninja Ripper 1.7.1 (free legacy)

ID: `ninja-ripper` · [Source](https://cgig.ru/ninjaripper/)

Credit — black_ninja / blackninja (Ninja Ripper), 3Doomer (GIMS Evo), Tosyk (guide). [Evidence](https://cgig.ru/2012/10/ho-to-use-ninja-ripper/comment-page-19/)

Ninja Ripper 1.7.1 is the free public legacy version selected for this MCP. The original author support thread links the CG in Games release page; the current publisher FAQ also identifies 1.7.1 as the public alternative to paid 2.x. The author-linked package contains x64/x86 Windows GUIs, Blender/Noesis/3ds Max and GIMS importer packages, ripdump.exe and text help. Capture writes legacy .rip meshes and .dds textures; 2.x .nr import instructions and modern graphics API claims must not be applied to this version. Its help describes Direct3D 11/9/8/7/6, target executable and output-directory settings, and injection/wrapper modes. Some vertex blend attributes may be available, but usable rig, animation and game-format reconstruction are not guaranteed. The original Blender importer is legacy. This local package is installed and inventoried, with three bundled text documents cached under the archive SHA-256. GUI capture and bundled helper execution are not automated or verified in MGSV. No game-side wrapper or registry setting was changed.

Origin: tool-audit-2026-10-10. Cached documents: 3. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `2026-10-10T19:27:10.477887+00:00`. Revision (commit or package hash): `sha256:19fb1f20d4f435a35056380bb07f3736467b1f30a0c727fb9c6a754897782d55`.

Reviewed: 2026-10-10. Reviewed publisher links and version-specific notes, plus bundled text documentation from the pinned free 1.7.1 archive. Package source_revision is an archive SHA-256, not a Git commit. Automatic refresh does not scrape or upgrade this package.

- [help_en.txt](https://www.mediafire.com/file/z1w91t5keytvq3r/ninjaripper1.7.1_with_new_script.7z) — fetch ID: `source:ninja-ripper/help_en.txt`
- [whats_new.txt](https://www.mediafire.com/file/z1w91t5keytvq3r/ninjaripper1.7.1_with_new_script.7z) — fetch ID: `source:ninja-ripper/whats_new.txt`
- [tools/3dmax_maxscript_importer/readme_for_ninja_importerb7_cl69.txt](https://www.mediafire.com/file/z1w91t5keytvq3r/ninjaripper1.7.1_with_new_script.7z) — fetch ID: `source:ninja-ripper/tools/3dmax_maxscript_importer/readme_for_ninja_importerb7_cl69.txt`

## MGSV Batch Unpacker

ID: `mgsv-batch-unpacker` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/358)

Credit — CantStoptheBipBop, upstream file credits retained. [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/358)

Nexus publisher describes a batch-file wrapper around Atvaark's unpacking tools, programmed for TPP, and estimates 80 GB for a full unpack. The MCP already provides the underlying GzsTool/FoxTool/FtexTool and translation adapters. This entry records the original utility; its batch file is not downloaded or auto-executed.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Reviewed source description and curated integration notes; source page is linked, not mirrored. Refresh preserves this review date and does not scrape the site.

## MGSV Lua Modding Tutorial

ID: `tutorial:mgsv-lua-nexus139` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/139)

Credit — The Iron Rose (creator), Vazeron1 (uploader). [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/139)

Historical community tutorial for modifying The Phantom Pain's Lua files. It is documentation, not an executable tool. Check current wiki, Infinite Heaven and IHHook guidance before applying older direct-archive editing steps.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Reviewed source description and curated integration notes; source page is linked, not mirrored. Refresh preserves this review date and does not scrape the site.

## MGSV TPP Model File Locations (Steam guide)

ID: `steam:547190360` · [Source](https://steamcommunity.com/sharedfiles/filedetails/?id=547190360)

Credit — Detective Sadist (guide), Kaz also credited for a model-location contribution. [Evidence](https://steamcommunity.com/sharedfiles/filedetails/?id=547190360)

Detective Sadist's incomplete model-location guide, last updated in 2016 according to the page. It groups NPC models by chunk/archive and acknowledges uncertain and crashing cases. Useful historical reference, not a current compatibility guarantee or downloadable converter.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Reviewed source description and curated integration notes; source page is linked, not mirrored. Refresh preserves this review date and does not scrape the site.

## MGSV model collection for Source Filmmaker

ID: `steam:883495538` · [Source](https://steamcommunity.com/sharedfiles/filedetails/?id=883495538)

Credit — pm58790 (collection), Smug Bastard, LowRider, Majora, mars (listed item creators), original game authors retain asset credit. [Evidence](https://steamcommunity.com/sharedfiles/filedetails/?id=883495538)

A Source Filmmaker Workshop collection of seven MGSV-derived model/prop items. This is an SFM asset collection, not an MGSV modding utility or installer. No Workshop assets are downloaded or redistributed by this integration.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Reviewed source description and curated integration notes; source page is linked, not mirrored. Refresh preserves this review date and does not scrape the site.

## Nexus Modders Resources and Tutorials discovery

ID: `nexus:modders-resources` · [Source](https://www.nexusmods.com/games/metalgearsolidvtpp/mods?categoryName=Modders+Resources+and+Tutorials)

Credit — Individual tutorial/mod authors, Nexus Mods hosts discovery. [Evidence](https://www.nexusmods.com/games/metalgearsolidvtpp/mods?categoryName=Modders+Resources+and+Tutorials)

User-supplied category discovery links for pages one and two. The research fetch did not expose a complete usable listing, and page two was inaccessible. Individual linked mod pages were reviewed separately. This reference does not assert that every item in the category has been indexed, vetted or installed.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Discovery links only; category contents are not mirrored. No bulk Nexus crawl. Review date records the access attempt, not verification of the listing's contents.

## MGSV QAR Tool (Sergeanur, legacy)

ID: `mgsv-qar-tool` · [Source](https://github.com/Atvaark/TPP.FileFormats)

Credit — Sergeanur (original QAR Tool v1.3), Atvaark (format research and reference). [Evidence](https://github.com/Atvaark/TPP.FileFormats/blob/57909d78ee6090723882311190c381843b1b4814/README.md#L15-L17)

Historical MGSV QAR Tool v1.3 by Sergeanur, identified in Atvaark's format-research references. The original QAR Tool binary is not installed. For executable MCP archive workflows use gzstool for TPP .dat and gzstool-gz (v0.2) for GZ .g0s. They are distinct tools, not aliases for the original binary.

Origin: tool-audit-2026-10-10. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-10-10. Reviewed source description and curated integration notes; source page is linked, not mirrored. Refresh preserves this review date and does not scrape the site.

## Adding Player Motions (choc / chocmake)

ID: `choc-adding-player-motions` · [Source](https://chocmake.github.io/guides/mgsv-adding-player-motions/#usage)

Credit — choc / chocmake (guide), BobDoleOwndU, amars464 and Shigu (separately credited resources). [Evidence](https://github.com/chocmake/chocmake.github.io/blob/2301912bd8694e5abd81044b0e9b15c811cb5772/guides/mgsv-adding-player-motions/index.html)

Authored summary of choc / chocmake's player-motion guide: this.packages identifies FPK load paths; this.motions identifies GANI playback paths. Runtime GANI references use a leading /Assets/ and .gani extension. Keep those separately from extensionless extraction/hash names. Motion groups organize sequences but do not prove paired contact or NPC compatibility. Infinite Heaven uses its Motions/Play motion and configurable Quick Menu; unknown321's alternative controls are a separate setup. Hold may loop a supported clip or freeze another on its last frame. MtarTool -n records an extraction's order, but even an otherwise unchanged repack can reorder entries. Keep archive hash, tool/dictionary revision, exact member path/hash and original ordinal together. Check loaded FPKs, paths/groups, dictionaries and XML/member consistency when troubleshooting; successful packing can still use alternate hashed names. These are source-documented player workflows, not new gameplay tests or an established base-versus-layer decoding contract.

Origin: user-animation-reference-review-2026-10-15. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `2301912bd8694e5abd81044b0e9b15c811cb5772`.

Reviewed: 2026-10-15. Primary guide/source reviewed at pinned commit; concise authored summary, no full guide mirrored. Guide last edited 2026-06-05. The guide credits animation-note contributors separately. No native player or NPC test performed; controls depend on the selected mod/configuration.

## BossQuiet2_layers GANI descriptions (BobDoleOwndU)

ID: `bobdoleowndu-bossquiet2-layers-notes` · [Source](https://chocmake.github.io/guides/mgsv-adding-player-motions/files/gani-descriptions/BobDoleOwndU/BossQuiet2_layers.txt)

Credit — BobDoleOwndU (notes), choc / chocmake (host guide). [Evidence](https://github.com/chocmake/chocmake.github.io/blob/2301912bd8694e5abd81044b0e9b15c811cb5772/guides/mgsv-adding-player-motions/files/gani-descriptions/BobDoleOwndU/BossQuiet2_layers.txt)

BobDoleOwndU's description reference is credited in choc / chocmake's resource table. Its own source chain is chunk2.dat > Assets/tpp/pack/mission2/story/s10050/s10050_area.fpk > Assets/tpp/motion/mtar/bossquiet2/BossQuiet2_layers.mtar. This is a logical source-container chain, not a local installation or deployment directory. Match the exact archive/version and GANI path/hash before attaching a description to a catalogue entry. Ordinal IDs alone are insufficient. The supplied note has no archive or clip payload hashes; its filename does not establish a layer/base animation contract. The list is linked rather than copied. Current Immersive Mother Base CQC/LMG catalogue matching is recorded in that project's research; this source does not describe every animation or imply NPC compatibility.

Origin: user-animation-reference-review-2026-10-15. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `2301912bd8694e5abd81044b0e9b15c811cb5772`.

Reviewed: 2026-10-15. Primary note and guide attribution reviewed. Notes blob cc849df018389da78f0d5f76f224eedec174d63e; 122 path/index mappings. Directory header is evidence only for this source archive. No description-list redistribution, source extraction, binary-equivalence claim or native test.

## FoxBrowser

ID: `foxbrowser` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/2531)

Credit — HeyImBlue5909 (creator). [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/2531)

FoxBrowser is a manual Fox Engine archive and asset browser by HeyImBlue5909. The publisher lists model previews, animation playback and export. Version 9 is the reviewed local installation. Obtain it from Nexus and retain its publisher terms. The MCP supplies reference lookup only. No FoxBrowser binary, downloader, GUI automation or verified asset-conversion adapter is included. Exported model, rig, animation and game compatibility require their own review.

Origin: user-tool-request-2026-11-18. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-11-30. Publisher listing and author posts reviewed for identity, version and manual usage. The local installation receipt identifies version 9. No publisher page, binary or game asset is mirrored. Broad export claims remain publisher claims, with no new independent conversion or gameplay test.

## Immersive Mother Base training, routes and planner research

ID: `imb-motherbase-research` · [Source](https://github.com/arsenal-pt/immersive-mother-base/tree/8afd8fbde553563e26d7e704482d3c411e441f9a/experimental-sdk/command-platform-wip)

Credit — arsenal-pt (project direction and research), OpenAI Codex (AI assistance), TinManTex and Infinite Heaven contributors (framework). [Evidence](https://github.com/arsenal-pt/immersive-mother-base/blob/8afd8fbde553563e26d7e704482d3c411e441f9a/experimental-sdk/command-platform-wip/gameplay-status.json)

Owned Command 1 research separates stock cutscene identities, ordinary NPC motion, physical walking returns and per-actor completion telemetry. Four tested drill classes recorded four rounds and two role cycles at each of two stations on the saved controller. Kick recovery and final visual acceptance remain open. Planner geometry projects horizontal surfaces from existing stock NAV2 exports and applies platform transforms. This does not bake new navigation data for custom floors. See the pinned WIP source and gameplay status for exact scope.

Origin: owned-research-handoff-2026-11-30. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `8afd8fbde553563e26d7e704482d3c411e441f9a`.

Reviewed: 2026-11-30. Authored summary of the owned, pinned public WIP source and its bounded saved gameplay evidence. Counts apply to that controller and Command 1. No game assets, raw telemetry, private archives or new gameplay results are bundled. Other platforms, kick recovery and complete visual acceptance remain separate work.

## Desert Base custom-map reference

ID: `web:ventos/desert-base` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/1237?tab=description)

Credit — Ventos (creator), laranjinho (uploader), JimLafleur (models/textures), CapLag (tools/research), Joey, Sai, TinManTex, JinMar and Modders' Heaven (publisher credits). [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/1237?tab=description)

Ventos's unfinished FoxKit experiment reuses MGO afn0 terrain/OBR/OBRB with custom lighting and Infinite Heaven. The publisher warns that soldier route/navmesh behavior is incorrect. Broad reuse/improvement permission on that item does not grant rights to underlying game assets. Reference only; no archive mirrored or native test.

Origin: community-update-2026-12-01. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-12-01. Reviewed publisher description and credited roles; concise authored reference, not a site/archive mirror. Native behavior and asset permissions are not independently reproduced.

## Florest FoxKit showcase reference

ID: `web:ventos/florest` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/2151)

Credit — Ventos, JimLafleur, laranjinho (uploader), Jimlafleur89 (asset credit). [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/2151)

FoxKit showcase by Ventos and JimLafleur, uploaded by laranjinho, using Infinite Heaven, location 68/free-roam 30119. Publisher describes FMDL/GEOM/PARTS, OBR, lighting, reused NAV2/NTA/cover points, TRAP, VFX, TWPF, GPFP, FSTB and LBA. First-load crashes are a documented possibility. Restrictive per-item permission requires author approval for reupload, modification, conversion or asset use; no mod assets are mirrored.

Origin: community-update-2026-12-01. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-12-01. Reviewed publisher description and credited roles; concise authored reference, not a site/archive mirror. Native behavior and asset permissions are not independently reproduced.

## Tower vanilla-navmesh map workflow

ID: `web:ventos/tower` · [Source](https://www.nexusmods.com/metalgearsolidvtpp/mods/2188)

Credit — Ventos (creator), laranjinho (uploader). [Evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/2188)

Ventos's Tower v1.0 (2025-03-15) describes building FoxKit terrain/models around a vanilla navmesh so soldiers can walk. It depends on Infinite Heaven and uses location 69/free-roam 30120. This is documented navmesh reuse, not a new NAV2 baker or our own pathing result. The item permits modification/added missions subject to its per-item terms and underlying asset rights; no archive or assets are mirrored.

Origin: community-update-2026-12-01. Cached documents: 0. Discovered repositories: 0.
Coverage: `curated-reference`. Retrieved: `None`. Revision (commit or package hash): `none`.

Reviewed: 2026-12-01. Reviewed publisher description and credited roles; concise authored reference, not a site/archive mirror. Native behavior and asset permissions are not independently reproduced.
