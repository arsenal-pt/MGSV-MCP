# Documentation maintenance

Use one local schedule to keep the [MGSV Modding Wiki](https://mgsvmodding.wiki/), [FoxRE](https://wannabecoderluc.github.io/foxre-wiki/) and selected repository documentation fresh. The MCP runs no polling loop. Starting a server, opening a project or searching an index makes no maintenance requests. Installing this source distribution creates no schedule.

## One command for the documentation and both lookup sources

From the checkout with its Python environment active, run `python scripts/update_sources.py refresh`. It checks both dictionary heads, makes any new lookup README snapshots available to the documentation publisher, and runs one documentation rotation. If a source fails, inspect the per-store result and exit code. A later run can recover. For an ongoing check, point one local daily job at this command. Do not create another job for each source. No background schedule or software update is installed by this distribution.

## Operator commands

Run the initial wiki sync as described in [INSTALL.md](../INSTALL.md). From the checkout root, use its Python environment and the same `MGSV_MCP_HOME` as the server. Leave that variable unset for the default home.

```powershell
$env:PYTHONPATH = (Resolve-Path .\src).Path
.\.venv\Scripts\python.exe -m mgsv_mcp.maintenance status
.\.venv\Scripts\python.exe -m mgsv_mcp.maintenance check
.\.venv\Scripts\python.exe -m mgsv_mcp.maintenance refresh
```

| Command | Network | Local effect |
| --- | --- | --- |
| `status` | None | Read detailed freshness, failed source IDs and rollback availability. |
| `check` | HEAD probes | Write observations only. The existing search index stays intact. |
| `refresh` | HEAD probes, then changed sources | Verify and publish valid documentation changes locally. Advance the rotation. |
| `rollback` | None | Restore the preceding publication or recover an interrupted write. |

Schedule **refresh once daily**, without a preceding check. A single local scheduler can run the dedicated [lookup source](LOOKUP-CREDITS.md) updater alongside this command. Keep the two stores and rollback operations separate. Notifications belong to the scheduler. Report failed checks and actionable changes without sending an update for every unchanged revision. A suspended machine or unavailable scheduler leaves the last searchable data in place.

Each refresh checks the primary wiki and FoxRE, then up to two more repository sources from [the registry](../additional-resources.json). The reviewed registry has 33 such additional repositories, so 17 successful daily runs cover a rotation. After a failed check, one secondary source can use a slot on the next pass for an early retry. The two lookup repositories have their own updater. Refresh also synchronizes cached lookup README references to the installed dictionary revisions. Profile and topic discovery, GitHub project wikis, curated websites, package records and issue tracking use the existing manual review workflows. A documentation check makes no claim about a website's live availability or the current status of an executable release.

Read `checked_at` in UTC. The compact status reports primary-source `stale` after three days, an unsuccessful check or a pending change. `stale_or_pending` also counts unobserved secondary sources and secondary observations older than 30 days. The detailed status shows the last observed local and remote revisions per source. A source can be current while a reviewed tool summary still cites an earlier version. Keep editorial review dates, creator acknowledgments and compatibility testing separate from a new upstream commit.

## Data integrity and recovery

The updater resolves GitHub HEAD with [git ls-remote](https://git-scm.com/docs/git-ls-remote). If Git transport fails, the updater makes one [GitHub API request](https://docs.github.com/en/rest/commits/commits#list-commits) for the latest default-branch commit. On a changed head it reads a commit-pinned tree, rejects truncation and verifies the size and Git blob ID of each selected file. It reuses matching local text. On the first wiki change it can read existing sparse checkout objects with [git cat-file](https://git-scm.com/docs/git-cat-file). It leaves that checkout intact. Future reindexes prefer the verified private `data/wiki-source.json` snapshot.

Requests are sequential. Each HEAD probe has a 20-second timeout and each HTTP request a 30-second timeout. No further requests start once the four-minute network budget expires. Verification and local indexing may take longer. The wiki importer accepts at most 5,000 selected documents totaling 40 MB, with at most 128 new blobs per pass. The known [wiki export-symbol XML](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/blob/9eb6b498d41a5957afc883630b78fb44f4ccd422/assets/Export_Symbols/Tpp_edb_win64.xml) has a 4 MB importer limit. The normal text reader retains its 2 MB limit. FoxRE follows its configured discovery policy. Other repositories contribute a root README and explicitly listed text files. An incomplete tree, invalid text or an oversized change requires review. Untrusted text stays data. The updater never runs downloaded commands, follows instructions in documents, upgrades converters or installs software.

A writer lock coordinates manual and scheduled refreshes across current processes. The updater stages the complete search index, checks SQLite integrity, verifies attachment and table counts and publishes the database last. It keeps private source snapshots, a single previous generation and a recovery journal under `data/`. Keep them outside Git and release archives.

If a source fails, inspect the JSON `errors` and `updated` arrays. Healthy sources may advance independently. A rejected publication restores the previous files. A nonzero process exit signals an error. If `recovery_needed` is true, or a verified change proves unsuitable, run the following once.

```powershell
.\.venv\Scripts\python.exe -m mgsv_mcp.maintenance rollback
.\.venv\Scripts\python.exe -m mgsv_mcp.maintenance status
```

The rollback guard checks file digests before writing. An intervening manual rebuild, independent edit or damaged backup can cause a refusal. Preserve the affected files and inspect the mismatch before continuing. After rollback, `status` reports stale until the next check. Pause the external schedule while investigating a rejected upstream revision. A later successful refresh can reapply it.

## Verification record for 2026-12-15

- The [MGSV Modding Wiki community](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/tree/9eb6b498d41a5957afc883630b78fb44f4ccd422) added one page since the [previous snapshot](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/compare/edb80ca12f98e23e3424b9254e6cd74bcd4d7a38...9eb6b498d41a5957afc883630b78fb44f4ccd422). [KnochenGott authored the Sight Check System guide](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/commit/8514e653c5b6deabdd95e92747b196c572fcc371). [chocmake merged it](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/commit/9eb6b498d41a5957afc883630b78fb44f4ccd422). The isolated refresh reused 1,416 text files and downloaded one. It indexed all nine text attachments and resolved the new page through both wiki domains and the three earlier V Framework aliases through the public site.
- [WannabeCoderLuc's FoxRE](https://github.com/WannabeCoderLuc/foxre-wiki/tree/6923a407ccc66237823f42f5a7b03219a93090ad) remained at the prior revision. All 83 indexed document bodies and source links matched the pinned cache. All 13 redirects resolved across 39 legacy alias forms. The private FoxRE services remain external to this package.
- The rotation advanced documentation for [alicealys and contributors](https://github.com/alicealys/tpp-server-emulator/tree/2b291d43447e7f042289935ab379cb8eabcf7d0c) and [Joey35233 and FoxKit 3 contributors](https://github.com/Joey35233/FoxKit-3/tree/45169ba3ecb93b215caf98303e83a13b66c780b0). The next check found unchanged heads and left the database digest intact. These tests establish documentation retrieval only.
- [Offline tests](../tests/test_maintenance.py) cover changes, stale observations, interrupted publication, a bad blob, malformed redirects, concurrent changes and recovery. Run `python -m pytest tests/test_maintenance.py` in the project test environment.

## Release decisions

A data refresh changes source revisions independently of the server version. Follow [semantic versioning](https://semver.org/) when preparing a reviewed release. Treat compatible fixes as patch changes and additive tools, workflow or indexing capabilities as minor changes. Require an explicit migration and compatibility review for breaking interface changes, including during pre-1.0 development. Reserve major releases for an approved stable interface or incompatible changes to that interface. Review licenses, credits, tests, package contents, rollback and release notes before publishing. No maintenance action publishes a release.

See [community credits](../CREDITS.md) and [license scope](../LICENSE-SCOPE.md). Preserve creator roles and source permalinks when using research in a mod or development log.
