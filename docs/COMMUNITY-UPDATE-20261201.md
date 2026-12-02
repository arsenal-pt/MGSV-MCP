# Community sources reviewed on 2026-12-01

MGSV MCP 0.3.4 builds on the curated 0.3.3 source. New references improve retrieval, not the set of trusted executable adapters. Publisher claims, historical interpretations, local unit tests and native gameplay proof stay distinct.

## Full documentation refresh

- [FoxRE](https://github.com/WannabeCoderLuc/foxre-wiki/tree/6923a407ccc66237823f42f5a7b03219a93090ad) at `6923a407ccc66237823f42f5a7b03219a93090ad`: 82 documentation Markdown pages, README and 13 redirects; 96 selected files / 905,933 bytes. The private MCP 1.6.0, executable backend, database and private reports are described, not distributed or installed. [B] can mark a reconstructed build; [D] has context-dependent design/data meanings. The wiki has no license file in this reviewed tree; full text stays in private cache, outside this source repository.
- [MGSV Modding Wiki](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/tree/edb80ca12f98e23e3424b9254e6cd74bcd4d7a38) at `edb80ca12f98e23e3424b9254e6cd74bcd4d7a38`: expanded V Framework API/outfit/route/UI guides, localization/font links and cassette conversion. Existing YAML aliases preserve old V Framework URLs. Caplag's [cassette guide](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/edb80ca12f98e23e3424b9254e6cd74bcd4d7a38/wiki/Fixing_fast_forwarding_for_custom_cassette_tapes.md) links the Wwise WWU XML preset. The preset is indexed as read-only text and never executed.

## Utilities and creator roles

### Fox_Parser format toolkit

Fox_Parser, also known as Fox Parser or FoxParser, is the publisher's CLI/drag-drop format toolkit for scoped archive and texture edits. The README describes FTEX/DDS metadata sidecars, partial-mip gathering, loose high-mip indexing, header-first scans, scoped texture propagation and non-destructive dictionary merges. Credits upstream Fox_Parser, GzsTool, FtexTool, datfpk and community dictionaries. Publisher fidelity/regression assurances are source claims; this MCP has not built or executed it.

Creators/contributors: captainzero93 (publisher); upstream Fox_Parser contributors. No license file found in the reviewed repository; do not infer redistribution permission.

[Reviewed source](https://github.com/captainzero93/Fox_Parser/blob/e889474b7aa80a2dacc08e2cca6a997baad2f013/README.md) (`e889474b7aa80a2dacc08e2cca6a997baad2f013`).

### MGSV TextureStreamerFixes

Runtime Infinite Heaven plugin for Steam TPP 1.0.15.4 EN. Publisher describes reading VRAM from the game's D3D11 device, streamer reconfiguration, cap/degrade patches, texture-upgrade changes and a small-pool fallback. Its documented ceiling is 4095 MB and the 4880-texture handle limit remains. Build/timestamp/original-byte checks are documented guards, not our local safety or performance proof. This is an in-game plugin, not a texture container converter.

Creators/contributors: captainzero93 (GitHub publisher and MIT copyright); Choom Raider (Nexus creator display name); ChoomRaider (Nexus uploader); ClearEdge (device/adapter VRAM method); Infinite Heaven and MGSV_HookSample contributors; TsudaKageyu / MinHook. MIT at the reviewed commit; underlying game assets remain separately governed.

[Reviewed source](https://github.com/captainzero93/MGSV-TextureStreamerFixes/blob/9d27b597affe7fceb4066f09ea3e150621d480c9/README.md) (`9d27b597affe7fceb4066f09ea3e150621d480c9`). [Related evidence](https://www.nexusmods.com/metalgearsolidvtpp/mods/2622).

### Obj2Nav2 NAV2 authoring utility

Converts a Wavefront OBJ walkable surface into output.nav2. OldBanana12's documented workflow uses game scale and coordinates, triangulated simple surfaces, clearance around obstacles, Blender Z/game Y awareness and actor spawns above the mesh. GEOMS geometry can serve as a placement/boundary guide; Nav2Parser can inspect the result. Native pathing tests are still required. This is a verified public utility reference, not an identification of the unresolved Rollin tool.

Creators/contributors: oldbanana12 / OldBanana12. No license file found in the reviewed repository.

[Reviewed source](https://github.com/oldbanana12/Obj2Nav2/blob/ecad569749ed673fc6de711187da8a2a8388d29a/README.md) (`ecad569749ed673fc6de711187da8a2a8388d29a`). [Related evidence](https://github.com/oldbanana12/Nav2Parser). [Related evidence](https://github.com/oldbanana12/GeomsParser).

### Nav2Parser (OldBanana12 fork)

NAV2 inspector that exports mesh/graph OBJ and PNG views and offers interactive CLI inspection. The README explicitly credits the original BobDoleOwndU project. Some structures remain uncertain, and projected graph views are awkward for vertically layered maps. Inspection/export does not establish NAV2 authoring or a round-trip writer.

Creators/contributors: oldbanana12 / OldBanana12; BobDoleOwndU (explicit original project credit). No license file found in the reviewed fork.

[Reviewed source](https://github.com/oldbanana12/Nav2Parser/blob/e90a3e9d218a04fb04ad5c0a52effc584aa38987/README.md) (`e90a3e9d218a04fb04ad5c0a52effc584aa38987`). [Related evidence](https://github.com/BobDoleOwndU/Nav2Parser). [Related evidence](https://github.com/oldbanana12/Nav2).

### NAV2 format notes and 010 Editor template

Historical NAV2 format research and a 010 Editor template, linking Obj2Nav2 and Nav2Parser. Mesh groups, segments, navigation graphs and encoded coordinates are described alongside explicitly uncertain fields. Keep these historical interpretations separate from FoxRE's separately pinned evidence.

Creators/contributors: oldbanana12 / OldBanana12. No license file found in the reviewed repository.

[Reviewed source](https://github.com/oldbanana12/Nav2/blob/c97659afd9aaf5d9d33353fa9c3afa4f58e45497/README.md) (`c97659afd9aaf5d9d33353fa9c3afa4f58e45497`). [Related evidence](https://github.com/oldbanana12/Obj2Nav2). [Related evidence](https://github.com/oldbanana12/Nav2Parser).

### nav2_blender visualization add-on

JinMar's Fox Engine NAV2 Blender importer as maintained by kapuragu. The README credits OldBanana12's research and the community's binary templates. Source metadata names Blender 3.3.0. The inspected import operator provides visualization geometry; an authoring exporter and compatibility with newer Blender versions are not established.

Creators/contributors: JinMar (original add-on, README); kapuragu (maintainer and MIT copyright); OldBanana12, sai, Bob and other credited format contributors. MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/nav2_blender/blob/b9b9f96aab9a65f32ba339b21b6d451ed0add8f3/README.md) (`b9b9f96aab9a65f32ba339b21b6d451ed0add8f3`). [Related evidence](https://github.com/oldbanana12/Obj2Nav2).

### GeomsParser geometry inspector

OldBanana12's GEOMS inspector exports geometry to geoms.obj. The author calls it a naive parser that ignores unknown structures. Obj2Nav2 links it as an optional guide for map boundaries/collision when constructing a walkable surface; this is geometry reference, not a GEOMS writer or native collision test.

Creators/contributors: oldbanana12 / OldBanana12. MIT at the reviewed commit.

[Reviewed source](https://github.com/oldbanana12/GeomsParser/blob/e83fd086affe552b120b32f83e2c0b46ed2fdea0/README.md) (`e83fd086affe552b120b32f83e2c0b46ed2fdea0`). [Related evidence](https://github.com/oldbanana12/Obj2Nav2).

### RouteSetTool FRT source reference

Documented FRT/XML converter with format 3 for TPP/Survive and optional format 2 for GZ. The README describes GZ event conversion, route/reference whitelisting and file combination; the reviewed v1 release notes add parameter JSON/user dictionary support. These are publisher capabilities, requiring owned-file round trips and runtime route checks before use as proof.

Creators/contributors: kapuragu; youarebritish (FoxKit Route Builder and FoxLib credit). MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/RouteSetTool/blob/dd0cf37d7a05584a537d6e5c3eb711d6183b646d/README.md) (`dd0cf37d7a05584a537d6e5c3eb711d6183b646d`). [Related evidence](https://github.com/youarebritish/FoxKit). [Related evidence](https://github.com/youarebritish/FoxLib). [Related evidence](https://github.com/kapuragu/RouteSetTool/releases/tag/v1).

### TrapTool publisher source

Publisher source for TRAP GeoTrap/XML conversion, based on youarebritish's LbaTool. The documented tag list retains unnamed hashes and uncertain behavior. This source reference complements the existing traptool adapter; it does not upgrade its separately recorded installed binary or add a second executable route.

Creators/contributors: kapuragu; youarebritish (LbaTool source credit). MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/TrapTool/blob/db64e59e41c96f4c91b4f44654f41acb71dc29b8/README.md) (`db64e59e41c96f4c91b4f44654f41acb71dc29b8`).

### TcvpTool publisher source

Publisher source for TppCoverPoint TCVP/XML conversion, credited to youarebritish's LbaTool. The v0.6 release distinguishes TPP short parameters from GZ byte parameters, so XML/game version matters. This source review complements the existing tcvptool adapter without changing its installed release.

Creators/contributors: kapuragu; youarebritish (LbaTool source and help credit). MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/TcvpTool/blob/6e3c961f838cbc117dca17e17783337d922a753f/README.md) (`6e3c961f838cbc117dca17e17783337d922a753f`). [Related evidence](https://github.com/kapuragu/TcvpTool/releases/tag/v0.6).

### TwpfXmlTool weather parameter utility

Public TWPF Weather Parameter/XML reader and writer. Reviewed v1.1 release notes correct the swapped density_noise0_ratio and density_envelope0_add names. This supersedes historical advice that no weather writer exists; retain that earlier advice as dated history. No local conversion or weather behavior is proved by indexing the source.

Creators/contributors: kapuragu. MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/TwpfXmlTool/blob/f15c365a2ae2169003a0effe30c7b5540a1a3113/README.md) (`f15c365a2ae2169003a0effe30c7b5540a1a3113`). [Related evidence](https://github.com/kapuragu/TwpfXmlTool/releases/tag/v1.1).

### GrxArrayTool publisher source

Publisher source for GRXLA/GRXOC light-array decompilation and compilation, based on LbaTool. The reviewed v0.2 release corrects terminology and limits multiple LightArea/IrradiationPoint structures. This reference complements the existing grxarraytool adapter without silently replacing its binary.

Creators/contributors: kapuragu; youarebritish (LbaTool source and help credit). MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/GrxArrayTool/blob/3c5008c827b84d54cec882571770fea430ff9269/README.md) (`3c5008c827b84d54cec882571770fea430ff9269`). [Related evidence](https://github.com/kapuragu/GrxArrayTool/releases/tag/v0.2).

### LpshTool experimental lighting research

Experimental Light Probe Spherical Harmonics tool. The README explicitly labels it experimental and no release was identified. Its exact read/write behavior and local correctness remain unverified; retain it as a research source rather than a qualified automated converter.

Creators/contributors: kapuragu. MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/LpshTool/blob/e235a9943f61ae303f3131a599d27bcc7da167fc/README.md) (`e235a9943f61ae303f3131a599d27bcc7da167fc`).

### V Framework publisher source

Publisher framework source corresponding to the expanded current wiki guides for route events, UI, buddy outfits, custom weapons and outfits. It includes build-specific native hooks and Lua support. Publisher README and current wiki installation placement differ; this entry preserves both sources rather than selecting an unverified deployment path.

Creators/contributors: Yazed0071; MinHook contributors; Lua 5.1 contributors. MIT at the reviewed commit.

[Reviewed source](https://github.com/Yazed0071/V_Framework/blob/2df0ae5457c467eeeb44691dcb1b617c9788c759/README.md) (`2df0ae5457c467eeeb44691dcb1b617c9788c759`).

### fntTool glyph/atlas source reference

FNT/XML glyph and atlas inspection/conversion source. This .fnt utility is distinct from the existing .ffnt adapter; neither the file format nor its executable is an alias for ffnttool.

Creators/contributors: Yazed0071. Apache-2.0 at the reviewed commit.

[Reviewed source](https://github.com/Yazed0071/fntTool/blob/d09479b8bb151c3a4e0b81e1e87ecf714604347a/README.md) (`d09479b8bb151c3a4e0b81e1e87ecf714604347a`).

### FoxEngine.TranslationTool maintained fork

Translation-tool fork linked by the current wiki Localization guide, with release v0.2.9 / asset v0.2.9b and credited sorting research. The README warns that missing XML values can crash repacking. Keep this latest source/documentation separate from the older pinned translation executables used by existing adapters.

Creators/contributors: kapuragu (fork maintainer); TinManTex (fork parent); Atvaark (original source); Joey (sorting research credit). MIT at the reviewed commit.

[Reviewed source](https://github.com/kapuragu/FoxEngine.TranslationTool/blob/fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2/README.md) (`fbd91e5d6d69bedcfb829f2bcb3fe1c50ffd73a2`). [Related evidence](https://github.com/kapuragu/FoxEngine.TranslationTool/releases/tag/v0.2.9).

## Map methods and permissions

### Desert Base custom-map reference

Ventos's unfinished FoxKit experiment reuses MGO afn0 terrain/OBR/OBRB with custom lighting and Infinite Heaven. The publisher warns that soldier route/navmesh behavior is incorrect. Broad reuse/improvement permission on that item does not grant rights to underlying game assets. Reference only; no archive mirrored or native test.

Creators/contributors: Ventos (creator); laranjinho (uploader); JimLafleur (models/textures); CapLag (tools/research); Joey, Sai, TinManTex, JinMar and Modders' Heaven (publisher credits). [Publisher item](https://www.nexusmods.com/metalgearsolidvtpp/mods/1237?tab=description).

### Florest FoxKit showcase reference

FoxKit showcase by Ventos and JimLafleur, uploaded by laranjinho, using Infinite Heaven, location 68/free-roam 30119. Publisher describes FMDL/GEOM/PARTS, OBR, lighting, reused NAV2/NTA/cover points, TRAP, VFX, TWPF, GPFP, FSTB and LBA. First-load crashes are a documented possibility. Restrictive per-item permission requires author approval for reupload, modification, conversion or asset use; no mod assets are mirrored.

Creators/contributors: Ventos; JimLafleur; laranjinho (uploader); Jimlafleur89 (asset credit). [Publisher item](https://www.nexusmods.com/metalgearsolidvtpp/mods/2151).

### Tower vanilla-navmesh map workflow

Ventos's Tower v1.0 (2025-03-15) describes building FoxKit terrain/models around a vanilla navmesh so soldiers can walk. It depends on Infinite Heaven and uses location 69/free-roam 30120. This is documented navmesh reuse, not a new NAV2 baker or our own pathing result. The item permits modification/added missions subject to its per-item terms and underlying asset rights; no archive or assets are mirrored.

Creators/contributors: Ventos (creator); laranjinho (uploader). [Publisher item](https://www.nexusmods.com/metalgearsolidvtpp/mods/2188).

## Unreviewed and deferred coverage

No readable posts were obtained from the five supplied Discord channels, so they were not inventoried, mirrored or claimed consolidated:

- https://discord.com/channels/364177293133873153/1076639049902727240
- https://discord.com/channels/364177293133873153/364177978315374592
- https://discord.com/channels/364177293133873153/364178190588968970
- https://discord.com/channels/364177293133873153/1021242945522905208
- https://discord.com/channels/364177293133873153/583418208585908225

The user explicitly said **Skip those for now** for the exact Rollin/NavMesh utility and fire-support/APOM project identities. Obj2Nav2 and the other verified public utilities are not silently substituted for those names.

Confirmed handles Arsenal4242, Arsenal-pt and arsenalpt are excluded case-insensitively from newly mined tool entries in the specified community sources. Existing approved catalog IDs, owned research and original document text/links are preserved; no additional identity aliases are inferred.

## Execution and provenance limits

The 20 existing converters and their recorded versions remain unchanged. New repository entries expose source, credits, requirements and limitations with execution_supported=false unless a separate adapter is qualified. No new utility/plugin was installed or run; no game assets or saves changed. Editorial review commits are recorded separately from any later automatically refreshed repository HEAD, so a refresh does not silently revalidate old claims/licenses. Historical attribution and failed attempts remain evidence. Detailed Fox_Parser animation/format notes and TextureStreamerFixes research are indexed as upstream claims, not our reproduced native tests.

Anonymous GitHub REST calls can be quota-limited. This update retained the 403 attempt and used authenticated connector tree metadata plus raw commit-pinned text with independent Git blob/size checks. Cached retrieval is verified separately from online source browsing; no new credential flow or automatic quota-bypass claim is introduced.
