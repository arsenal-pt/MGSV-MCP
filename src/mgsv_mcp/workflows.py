from . import attribution


WORKFLOWS = {
    "motherbase": {"pages":["resource:imb-motherbase-research","resource:repo:wannabecoderluc/foxre-wiki","resource:foxbrowser","FRT","NAV2"],"steps":["Start with the MGSV Modding Wiki, FoxRE and the pinned owned research. Record executable, framework, archive/member and controller identities.","Use TppMbFreeDemo scene labels to locate a stock demo, then identify its actual cast, motions, props and packages. A demo label does not identify every clip or prove ordinary NPC playback.","Preserve forward motion and real physical returns. Measure each role's root transform, deck support, planted feet, facing and paired contact before accepting a cycle.","Release animation ownership into ordinary walking when repositioning. Require observed departure, intermediate travel, settled marks and both actors' matching completion events at both stations after role swaps.","Treat planner surfaces decoded from stock NAV2 as visualization inputs. FRT walking routes and a newly baked and loaded NAV2 have separate acceptance.","Inspect assets manually in publisher-obtained FoxBrowser where useful. Keep game assets private and retain exact source/member provenance.","Check release to normal routines, new recruits, streaming, story actors, player interaction and performance. Apply Command 1 findings to other platforms only after their own evidence."]},
    "animations": {'pages': ['resource:choc-adding-player-motions', 'resource:bobdoleowndu-bossquiet2-layers-notes', 'MtarTool', 'MTAR', 'Infinite Heaven'], 'steps': ['Read the credited, pinned player-motion guide and the exact archive-specific description source before selecting a clip.', 'Record the game/archive SHA-256, converter and dictionary revision, exact member path/hash and original extraction ordinal. Repacking may change order; an ordinal alone is not an identity.', 'Use prepare_tool_job with mtartool on copied inputs when extraction is needed; retain source MTAR/XML and required companions. Reuse previously hash-verified members where appropriate.', 'Keep the FPK load path, MTAR container path, virtual GANI directory and runtime GANI playback path in separate fields; runtime guide examples use leading /Assets/ and .gani.', 'Attach a community description only after an exact source/member match and retain its author, URL, revision and match status. Otherwise label an authored observation or unknown.', 'Keep clean visual evidence before titles. A decoded preview, a successful pack and the documented IH/alternative player controls do not establish ordinary NPC compatibility or paired behavior.', 'For a separately authorized native test, verify package availability, exact motion/groups, hold behavior, dictionary resolution and XML/member consistency. Record the tested build and actor type.']},
    "ninja-ripper": {"pages":["resource:ninja-ripper","source:ninja-ripper/help_en.txt","source:ninja-ripper/whats_new.txt","FMDL Studio V2"],"steps":["Use get_modding_tool('ninja-ripper') to locate the installed free 1.7.1 x64/x86 GUIs and bundled importers.","Read the bundled legacy help and record the target executable, renderer and importer versions; this installation has not been tested against MGSV.","Choose a dedicated capture output folder in the workbench in the GUI. Capture/injection and wrapper deployment are manual, not MCP converter jobs.","Import legacy .rip meshes and .dds textures with a compatible importer; do not apply Ninja Ripper 2 .nr instructions.","Check scale, UVs, normals and any captured blend attributes. Complete skeletons and animation are not guaranteed; use the normal FMDL/MTAR authoring tools for game-ready assets."]},
    "lua": {"pages":["Lua","Infinite Heaven","IHHook","Loading Lua files externally using IH","Messages","GameObject types"],"steps":["Record the game executable version and installed framework versions.","Locate the relevant Lua library/function and its documented message or callback.","Keep edits in a separate mod project; validate the Lua syntax with the appropriate host tooling.","Load through the framework's documented mechanism and verify its logs and behavior in game."]},
    "textures": {"pages":["Unpacking and Organizing Game Files","GzsTool","FtexTool","Converting Between FTEX and DDS","Working With DDS Files","AutoPftxsTool"],"steps":["Unpack a copy of the relevant archive.","Gather FTEX and all FTEXS sidecars before DDS conversion.","Preserve pixel format, alpha, mipmaps and dimensions when editing.","Convert back, rebuild containing texture packs/archives, then package with MakeBite and verify visually."]},
    "models": {"pages":["FMDL","FMDL Studio V2","Using FMDL Studio with Blender","FV2","FvTwool"],"steps":["Confirm the supported Unity/Blender versions in the tool documentation.","Inspect model materials, skeleton and texture references.","Edit/export with FMDL Studio or the documented plugin workflow.","Repack a copy, package, and verify the model and animations in game."]},
    "maps": {"pages":["FoxKit","Create a Custom Map","Create a Custom Mission","SideOp Companion","FRT","NAV2","Entity Reference"],"steps":["Select FoxKit generation and compatible Unity version.","Identify location/mission IDs and required packs.","Author geometry, routes, entities and mission scripts.","Test loading, navmesh, objectives, restart behavior and logs."]},
    "audio": {"pages":["wiki/Sound.md","Wwise","How To Find & Change Audio Files","Creating a Custom Sound Bank","wiki/How_to_replace_sounds.md","FsmTool"],"steps":["Identify the container, event, language and Wwise soundbank version.","Use the Wwise version documented for the target game.","Convert and rebuild the soundbank and containing packs.","Verify event playback, duration and language variants in game."]},
    "localization": {"pages":["Lang","LangTool","SubpTool","FfntTool","How to create custom lang entries"],"steps":["Extract the language file and locate its keys using current dictionaries.","Convert to XML in a workbench job, retaining original encoding and format.","Edit values and font/subtitle companions as needed.","Rebuild, round-trip compare, package and test rendering in game."]},
    "native-code": {"pages":["EXE","IHHook","V Framework","wiki/V_Framework/Lua_API.md","Ghidra tips","Ghidra version tracking"],"steps":["Fingerprint the executable and match the framework/hook build.","Read primary source and version-specific evidence for each target symbol.","Implement changes in a local source project and review the diff.","Build with the upstream toolchain and validate in a separate game test setup."]},
    "tool-development": {"pages":["File Formats","Files","Hash Wrangling","Links to Useful Github Repos","Unsolved problems"],"steps":["Find the exact format page, entity references and existing parser implementation.","Use repository_source to inspect code pinned to a commit.","Design a parser/converter with bounds checks and a reversible round-trip fixture.","Compare output with an established utility before testing in game."]},
    "packaging": {"pages":["SnakeBite Mod Manager","File Monolith","Troubleshooting"],"steps":["Create the documented game-relative folder structure.","Review required dependencies and file conflicts.","Use MakeBite to create the installable MGSV package.","Test install/uninstall and inspect SnakeBite logs in a backed-up test environment."]},
}


# Short search examples, never payloads to install or evidence of compatibility.
LOOKUP_EXAMPLES = {
    "motherbase": "mtbs_buld018.fmdl",
    "models": "mtbs_room001.fmdl",
    "maps": "gntn_door003.fmdl",
    "animations": "ocepbud_c_slt_ed",
    "textures": "default_reflection.ftex",
    "audio": "Init.bnk",
    "native-code": "TppGameObject",
    "ninja-ripper": "mtbs_room001.fmdl",
    "lua": "TppMissionList.lua",
    "localization": "ability_0000",
    "packaging": "EdDemoEditTools.fpk",
    "tool-development": "0x100007a3efdcc",
}


def workflow(knowledge,name):
    if name not in WORKFLOWS:
        return {"available":list(WORKFLOWS)}
    item=WORKFLOWS[name]
    references=[]
    for title in item["pages"]:
        try:
            doc=knowledge.resolve(title)
            reference = {key: doc[key] for key in ("id", "title", "url", "source_revision", "source_url")}
            reference["attribution"] = attribution.describe(doc["source_id"], doc["id"], doc["source_revision"])
            references.append(reference)
        except ValueError:
            references.append({"title":title,"search_required":True})
    return {"workflow":name,"steps":item["steps"],"references":references,
            "note":"Navigation checklist, not a claim that a mod or every linked tool was tested in game."}
