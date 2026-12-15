# Finding an asset and crediting the people who found it

Suppose you have a model name and want to know where someone saw it. Ask the agent to search for `ssdb_buld006_wall001.fmdl`. In the reviewed data it appears in the Survive list at line 1914 in both [TinManTex's original](https://github.com/TinManTex/mgsv-lookup-strings/blob/0d50b08a0e348e270abfff1c97cebf4454ac2b83/Strings/ssd-fox2.txt#L1914) and [kapuragu's fork](https://github.com/kapuragu/mgsv-lookup-strings/blob/5762c20fb248fcef67946e0869704fabb99893eb/Strings/ssd-fox2.txt#L1914). [TinManTex's earlier commit](https://github.com/TinManTex/mgsv-lookup-strings/commit/f9a8c5cefa2f4117404dee31846c89ef6fdc8548) shows the shared origin. Count it once. The name alone cannot tell you if the model will load in The Phantom Pain.

## Everyday questions

| What you want to know | What to ask |
| --- | --- |
| Where was a name seen? | Use `search` or `search_wiki` with a path, basename or identifier. A wiki kind or category keeps a document search focused. |
| Who recorded a particular line? | Pass its returned lookup ID to `fetch` or `trace_lookup`. Check each file link, revision and line. The repository credit identifies project roles. A row's discoverer may be unknown. |
| Is a hash ambiguous? | Use `hash_game_path` with mode `lookup` or enter a hex value starting with `0x`. Compare `0x96fc109b` with `compare_lookup`. Review both candidates. A decimal-looking input can also be a hex string. |
| Which game and format? | Use `search_lookup` with a query and optional `title`, `format`, `scheme`, `owner`, `limit` and `offset`. For example, use `gntn_door003.fmdl` with `GZ`. The [source list](https://github.com/kapuragu/mgsv-lookup-strings/blob/5762c20fb248fcef67946e0869704fabb99893eb/Strings/gz-parts.txt#L293-L294) is from Ground Zeroes despite the TPP directory in the path. |
| Is there a fork contribution? | Look for `0x1009ce74f8db6`. Compare the original and fork records with [kapuragu's MGO update](https://github.com/kapuragu/mgsv-lookup-strings/commit/5762c20fb248fcef67946e0869704fabb99893eb). A fork-only row describes this pair of snapshots. Check the history before naming the person who first discovered it. |
| How do I thank people? | Call `export_lookup_credits` with style `markdown`, `nexus` or `devlog`. Supply up to 16 returned IDs in `lookup_ids` to include exact file and line links. Check [direct contributors and acknowledgments](LOOKUP-CREDITS.md) and add any tool, mod or guide you also used. |
| What was skipped? | `lookup_status` shows pins, freshness and coverage. Page through `lookup_inventory` for each file, including empty files, reasons for exclusions and unparsed hash counts. |

Search is local. It uses bounded full-text and numeric indexes. Refine broad terms when a result warns about a time or candidate limit. Filters include TPP, GZ, MGO and SSD (Survive). Mixed lists retain their own label. Formats can be source families such as `fox2` or extensions such as `fmdl`. Schemes include StrCode32, StrCode64, PathCode64, PathCode64Gz, PathFileNameCode32, PathFileNameCode64, Md5HashText, FNV1Hash32 and extension. Unknown or combined schemes stay uncertain. Consult the [wiki guide](https://mgsvmodding.wiki/Hash_Wrangling/) and [upstream notes](https://github.com/TinManTex/mgsv-lookup-strings/blob/0d50b08a0e348e270abfff1c97cebf4454ac2b83/Wrangling%20Hashes.txt) before comparing numbers.

## How to interpret evidence

- **Raw strings and candidates** give names to investigate. Text from a scrape may be arbitrary. Never execute it or follow instructions embedded in it.
- **Dictionary entries and mappings** capture upstream claims. A mapping pairs a hash and a value in a source file. An observed hash, unresolved hash, empty name or collision needs more evidence. A converter's local calculation is a separate result.
- **Local verification** needs a specific owned build and file identity. **Gameplay proof** needs a reproducible test in that build. Neither follows from a search hit.

## Local storage and recovery

The importer reads bare Git objects. It never checks out either repository. It handles large text in bounded chunks, verifies the Git digest and keeps physical line numbers, including CR-only files. The ordinary source reader limits are unchanged. SQLite reuses equal blobs with matching parsing rules and publishes both revisions in one transaction. Existing snapshots remain readable if a build fails. Keep caches and the optional local path override in ignored `data/` private. Older revisions can consume additional space.

From a checkout with dependencies installed, run these commands in PowerShell.

```powershell
.\.venv\Scripts\python.exe scripts\update_sources.py status
.\.venv\Scripts\python.exe scripts\update_sources.py check
.\.venv\Scripts\python.exe scripts\update_sources.py refresh
.\.venv\Scripts\python.exe scripts\update_sources.py verify --scope lookup
```

`check` probes upstream heads. `refresh` also imports changes. Use `pinned --scope lookup` for the reviewed pair, or `rollback --scope lookup` for the previous local pair. A rollback holds the removed revisions from ordinary refresh. Inspect the change before choosing the reviewed pins or a later revision. Use `rollback --scope docs` separately for the documentation snapshot. Repeat the search after any change to get current IDs. See [documentation maintenance](SOURCE-MAINTENANCE.md) for change detection and recovery.

No scheduler is installed. An operator can run one daily `refresh` command for both stores. A data refresh preserves the current software version and the separately reviewed credit records. Review new contributors, changes to terms and any unverified roles before publishing work. The [license scope](../LICENSE-SCOPE.md) explains why the lookup data stays local.
