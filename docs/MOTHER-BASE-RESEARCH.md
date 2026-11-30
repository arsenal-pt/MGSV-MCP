# Mother Base training and navigation research

This note carries reusable lessons from the separately maintained [Immersive Mother Base WIP](https://github.com/arsenal-pt/immersive-mother-base/tree/8afd8fbde553563e26d7e704482d3c411e441f9a/experimental-sdk/command-platform-wip). Use `modding_workflow(topic="motherbase")` and search `resource:imb-motherbase-research` after indexing. The MCP supplies research and staged conversion. The game mod, live staff dashboard and floor planner have their own runtime and deployment.

## Locate the correct stock scene

The [pinned TppMbFreeDemo source](https://github.com/TinManTex/InfiniteHeaven/blob/b0bfab4c0cebc7b8945c4efa4481020bedaec696/tpp/data1_dat-lua-ih/Assets/tpp/script/lib/TppMbFreeDemo.lua#L13-L20) maps `LongTimeNoSee_DDSoldier` to `p51_010060_000_final` and `MoraleOfMBIsLow` to `p51_010040_000_final`. Credit the Infinite Heaven maintainers and original game authors. Scene labels guide investigation of the referenced training and low-morale sequences. Identify the actual archive, cast, tracks, props and individual motions before claiming a complete scene or reusable ordinary NPC action.

## Preserve motion and physical recovery

Record exact archive/member identities, actor type, motion role and root transforms. Paired contact depends on both actors' origins, facing, deck support, timing and the observed models. A decoded pose, packed archive or successful playback command alone does not establish alignment.

The owned controller work uses forward-playing motions and ordinary walking returns. Observe departure, intermediate movement, settled marks and each actor's matching completion event. Swapping a logical role flag does not establish a physical swap. A repeated command to the same standing route may leave the actor latched at its current event. Different compatible walking routes can establish departure and approach, subject to actual telemetry and footage.

The [pinned gameplay status](https://github.com/arsenal-pt/immersive-mother-base/blob/8afd8fbde553563e26d7e704482d3c411e441f9a/experimental-sdk/command-platform-wip/gameplay-status.json) records four drill classes with four rounds and two role cycles at each of two stations on the saved Command 1 controller. Kick recovery remains open. Facing, contact and footwork retain their separate visual acceptance. Those results apply to the recorded build, actors, routes and platform.

## Keep planner geometry and navigation separate

The [published planner geometry scripts](https://github.com/arsenal-pt/immersive-mother-base/tree/8afd8fbde553563e26d7e704482d3c411e441f9a/companion/floor-planner-wip/Geometry) project horizontal faces from 45 saved stock NAV2 OBJ exports, then apply platform/component transforms and height offsets. They generate planner display/surface data. CQC walking changes authored FRT routes. Baking and loading a new NAV2 for an authored floor remains separate work requiring native walking and support evidence.

Check world axes and orientation against known stock landmarks and live player coordinates. A matching 2D outline does not validate collision, wall clearance, standability or reachability on another floor.

## Manual inspection and remaining work

[FoxBrowser](https://www.nexusmods.com/metalgearsolidvtpp/mods/2531), by **HeyImBlue5909**, is a publisher-obtained manual archive/asset viewer. Its [author posts](https://www.nexusmods.com/metalgearsolidvtpp/mods/2531?tab=posts) describe selecting a model, choosing an animation and exporting. These are publisher instructions. The MCP has no FoxBrowser execution adapter or automatic Nexus downloader. Validate exported rigs, weights and clips before use.

Keep new recruits, schedules, normal duty return, queues, range shooting, story actors and platform variants in the owning mod's [current and long-term roadmap](https://github.com/arsenal-pt/immersive-mother-base/blob/8afd8fbde553563e26d7e704482d3c411e441f9a/experimental-sdk/command-platform-wip/Long-Term-Roadmap.md). Planned systems remain proposals until implemented and tested. Preserve game assets and saves privately. No raw animation, native game archive or live telemetry is distributed with this MCP.
