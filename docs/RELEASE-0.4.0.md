# MGSV MCP 0.4.0

December 15, 2026

## Start with a name

Ask your agent where a model name or hash came from. Standard search, hash lookup, research prompts and all twelve modding workflows now check two local collections. Each lookup result points to the source file and line. If a fork kept the original row, you can see both links and count it as one observation. Conflicting matches stay visible.

**Thank you to [TinManTex](https://github.com/TinManTex/mgsv-lookup-strings/tree/0d50b08a0e348e270abfff1c97cebf4454ac2b83)** for starting the original collection, **[kapuragu](https://github.com/kapuragu/mgsv-lookup-strings/tree/5762c20fb248fcef67946e0869704fabb99893eb)** for maintaining and expanding the fork, and **youarebritish, secaproject and unknown321** for direct contributions. We appreciate everyone who tested a guess, corrected a spelling or shared an obscure filename. The [contribution history](LOOKUP-CREDITS.md) traces individual additions and acknowledgments. Use `export_lookup_credits` to carry the credit into a mod description or development log.

## More community research

- **KnochenGott** wrote the [Sight Check System guide](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/commit/8514e653c5b6deabdd95e92747b196c572fcc371). **chocmake** [merged it](https://github.com/mgsvmoddingwiki/mgsvmoddingwiki.github.io/commit/9eb6b498d41a5957afc883630b78fb44f4ccd422). Thank you to the MGSV Modding Wiki editors, researchers and testers for making these findings accessible.
- **WannabeCoderLuc / Luc and FoxRE contributors** maintain the [public FoxRE library](https://github.com/WannabeCoderLuc/foxre-wiki/tree/6923a407ccc66237823f42f5a7b03219a93090ad). All 83 indexed documents and 13 redirects were checked. Its private research services remain separate.
- **Joey35233 and the FoxKit 3 team**, including [Yazed0071's texture and shader work](https://github.com/Joey35233/FoxKit-3/commit/2be77bf16785736af0d6ccae5c00f7df70aee6a8), build on community research. **youarebritish** created the [original FoxKit](https://github.com/youarebritish/FoxKit). **alicealys and contributors** maintain the [TPP server project](https://github.com/alicealys/tpp-server-emulator/blob/2b291d43447e7f042289935ab379cb8eabcf7d0c/README.md#L51-L52), which thanks **unknown321**.

The [fork table](SOURCE-CREDITS.md#original-repositories-and-forks) connects 19 forks with the projects they build on. We also corrected the [legacy QAR Tool credit](https://github.com/Atvaark/TPP.FileFormats/blob/57909d78ee6090723882311190c381843b1b4814/README.md#L15-L17). **Sergeanur** created the tool and **Atvaark** preserved the reference in the format research.

See the [source register](SOURCE-CREDITS.md), [tool credits](TOOL-AUTHORS.md) and [acknowledgments](../CREDITS.md) for all reviewed roles. If we missed you or described your work incorrectly, please [suggest a correction](../CONTRIBUTING.md#credit-corrections).

## Upgrade and checks

Use the [installation guide](../INSTALL.md) for a new checkout. For an existing setup, keep your local configuration and run `python scripts/update_sources.py refresh` in its virtual environment. Open a fresh client session to load the new code. Check `server_status` for 0.4.0 and `lookup_status` for both pins. A failed or stale lookup is reported separately from wiki results.

The 32 MCP tools include seven new read-only tools. All 20 converter definitions remain separate. A source refresh installs no converter or game assets. The distribution excludes upstream dictionaries and private caches. See [verification](VALIDATION.md), [lookup examples](LOOKUP-GUIDE.md), [recovery](SOURCE-MAINTENANCE.md) and [license scope](../LICENSE-SCOPE.md).
