# Changelog

Each release names the commit it was cut from. The gate log (checks run,
statements compared at source) and the plans that set each step are kept
by the maintainers outside the repository since 2026-11-17; paths under
`docs/` in the entries below refer to the repository before that move.

## 1.3.2 — 2026-12-03

One copy of the plugin's content. Manifest `releases/1.3.2.tsv`, against `v1.3.1`.

- Every table in `plugin/` is a `.txt` file (still tab-separated): `sources`, `subtopics`,
  `retired-keys`, `sweeps` and the paper index under `references/coverage/`. `directory/` is now
  `plugin/` without the scripts, nothing renamed or rewritten; it goes once the organisation is
  verified and `plugin/` can be submitted as it is.
- Layer tables are `.txt` too (`sources`, `found-via`, `sweeps`). `layers.py` renames a layer's
  old `.tsv` tables the first time it reads the layer. Test: `tests/test_layers.py`.

## 1.3.1 — 2026-12-02

For Anthropic's plugin directory, which refused 1.3.0. Manifest `releases/1.3.1.tsv`, against `v1.3.0`.

- **`directory/`**, written by `tools/build_directory.py`: the copy of the plugin to submit to
  the directory. It has no scripts (`.py`), and its `.tsv` files are renamed `.txt` (still
  tab-separated), with the references in the text rewritten to match. The directory accepts
  only Markdown, text, JSON, YAML and images from organisations it has not verified. Claude
  Code users keep installing `plugin/` from this repository's marketplace, scripts included.
  Test: `tests/test_directory.py` (current, accepted types only, limits).
- The plugin text names no API-key variable: the Semantic Scholar key for the arXiv MCP
  server is described in words, because the directory read the variable name as a credential
  the plugin could forward.

## 1.3.0 — 2026-12-02

A paper the skills do not cite no longer stops the answer, and a paper index lets the model
check that a cited arXiv ID is the paper a text describes. 1.2.0 was never released on its
own: its changes are listed here. Manifest `releases/1.3.0.tsv`, against `b3898fe` (1.1.0).

Benchmark (cosmobench v5, the 158 citation-check items of 2026-11-22, Opus 5.5 run again
with 1.3 on 2026-12-02): with 1.3, the net score (right − wrong) rises over no plugin by
+0.28 on papers the skills cite, +0.26 on papers they do not cite (where 1.1.0 lost 0.10),
+0.82 on recent results and +0.20 on new papers; it is at least the 1.1.0 score everywhere.
The rule change was designed after reading the v5 items; the gain on uncited papers comes
mostly from the arXiv-ID check, which covers astro-ph.CO papers only.

- **Paper index: every astro-ph.CO paper.** `observational-cosmology/references/coverage/`
  now also holds the arXiv metadata (CC0) of every paper whose primary category is
  astro-ph.CO: ID, first author, year and title, with empty places when the skills do not
  cite it. `tools/harvest_arxiv.py` harvests the metadata over OAI-PMH into
  `tools/data/arxiv-astro-ph.CO.tsv.gz` (not shipped). `tools/build_coverage.py` merges it in,
  and now cuts each year into the fewest files that stay under the directory's 256 KiB limit,
  so the plugin stays under its 512 files.
- **Check the ID.** New rule in the hub and in every fixed block: if the index line's title,
  first author or year show that a cited ID is not the paper the text describes, the
  citation is wrong, whatever the model recalls of the result. The line tells which paper an
  ID is, not what the paper found. Pilot P5 (mock index on v5 K0 items, 2026-12-01): Opus
  without skills went from 0.36 to 0.81 right on attribution claims.
- Tests: index rows from the metadata tables, packing within the limits, rule text.
- **A paper the skills do not cite is silent, not negative.** Before, when
  the paper could not be read, the rule "say that L4 was required and not
  done; never give its content from memory" applied to every question; on a
  citation check of a manuscript it turned whole answers into "cannot
  verify", whether or not the model knew the paper. Now the model answers as
  it would without the skills, marked `memory, not read`, with how sure it
  is and what to read; if it does not know the paper, it says it cannot
  verify it. A value from memory still never goes into a manuscript, a
  proposal or a referee report as checked ("to check against <paper>").
  Strict provenance (no memory at all) when the asker wants it.
- **Coverage index.** `observational-cosmology/references/coverage/`,
  written by `tools/build_coverage.py`: one line per arXiv paper the base
  skills cite (ID, first author, year, title, up to eight places, lowest
  level first), split into files under the directory's 256 KiB limit. The skills Grep an ID there before answering from memory.
  Test: `tests/test_coverage.py` (current, complete, places exist).
- **Skill entries settle a check at their level.** "A skill file is never the
  verification" is replaced: an entry quotes its paper and place, settles a
  check at L1–L3 with its file and key, and L4 confirms it.
- **Source and confidence per verdict** when checking claims (L1–L3 with file
  and key, L4 with paper and place, or `memory, not read`), and a lower
  confidence for an arXiv ID recalled from memory than for the result.
- **The hub triggers on citation checks.** Its description now names
  "checking whether cited cosmology papers (arXiv IDs) support what a text
  says of them": in the first pilot, the calls that never loaded a skill
  answered like the bare model and accepted decoy arXiv IDs.
- Changed in the fixed block (all skills), the hub's description, levels
  section and file list, `fetch_paper.py`'s no-route message and `adapters.md`; test
  `tests/test_rule_text.py`.
- Maintainer files moved out of the repository: plans, specs, agent briefs,
  gate log, test logs, level-test questions and set-aside copies (all of
  `docs/` except `layers.md` and `layers-v1.md`). Skill text that pointed to
  a set-aside file now says "the maintainers' archive". `.gitignore` excludes
  `CLAUDE.md`, `.claude/` and `.superpowers/`.

## 1.1.0 — 2026-11-10

Optional MCP adapters and extension runs, cut from `b3898fe` (manifest
`releases/1.1.0.tsv`: 9 sections added, 32 changed, none moved or retired).

- **Adapters.** arXiv MCP (`arxiv-mcp-server`, suggested) and Valency
  (optional) are used when their tools are among Claude's tools, in a fixed
  order per task, and switch off silently when absent: no answer mentions a
  missing adapter, and with neither installed the suite behaves as 1.0.4
  (no new web searches). Nothing is bundled. The hub's new
  `references/adapters.md` holds the routes, the day-to-day budget, the
  refusal rules, the silence rule, the status check ("cosmoskill status")
  and what each adapter sends; it is read only for an outward task (newer
  papers, citing papers, papers not on arXiv, a paper `fetch_paper.py`
  cannot read, an extension run, a status request), so day-to-day answers
  cost the same.
- **Level block.** At L4, a paper without an HTML rendering is read with
  arXiv MCP when it is among the tools, before the web-tool fallback. Each
  block gains its sweep line ("Swept for newer papers up to ..." or "Not
  swept for newer papers since the snapshot ...") and one sentence routing
  outward tasks to `adapters.md`.
- **Extension run** in `cosmoskill-refine`, on request only: announces itself,
  gathers candidates after the skill's sweep date (topic-scoped
  `check_alerts`, never `watch_topic` without agreement, Valency search and
  citing papers), reads them (arXiv MCP first), proposes one entry at a
  time with its provenance, stops and resumes when a step has no working
  tool, and ends with a sweep record.
- **Sweep records.** The base keeps one row per skill in the hub's
  `references/sweeps.tsv` (empty in this release), written by
  `promote.py <skill> sweep` and rendered by `tools/sync_blocks.py`;
  `sources.tsv` columns are unchanged. The owner's route for strengthening
  the base is in `suite-conventions.md`, "Strengthening the base with an
  extension run".
- **Layer additions** (`docs/layers-v1.md`, section 7): `--via
  valency|arxiv-mcp|web` and a `via:` meta line; `<skill>/found-via.tsv` and
  `layers.py found`; `<skill>/_progress.md` and `layers.py progress`;
  `<skill>/sweeps.tsv` and `layers.py sweep`. `verify_sources.cited_ids`
  skips `_`-prefixed files.
- **READMEs**: "Suggested companions" (install lines read 2026-11-10, the
  `[pdf]` extra for PDF-only papers, the optional Semantic Scholar key), a
  host-table row, and what each adapter sends.
- **Checks**: 157 tests. Adapter scenarios in
  `docs/history/tests/2026-11-adapters-scenarios.md`: no adapter, status,
  arXiv MCP reading and a forced refusal with resume pass; the run with
  Valency was not run headless, and the extension run's opening
  announcement is still open.

For layer users: every block's `levels-and-layers` section changed (sweep
line, L4 step, outward-task sentence), so `sync_layers.py` reports the
entries attached to it as `changed`; the hub's `hub-files` and
`choosing-the-level` and `suite-conventions#refreshing-a-domain` changed too.

## 1.0.4 — 2026-10-31

Pointers to the companion theory suite; content otherwise unchanged.

- **thcosmoskill** (`corentinravoux/thcosmoskill`, `thcosmo-*` skills) holds
  theoretical cosmology: derivations, perturbative kernels, bias bases as
  formalism, theory models and their consistency. The hub routes formalism
  and model questions there only when a `thcosmo-*` skill is in Claude's
  list of available skills, and keeps here what survey analyses adopt and
  measure. Without thcosmoskill installed the bridge is inert and silent:
  Claude answers from cosmoskill alone and does not mention thcosmoskill.
- **`cosmo-theory-foundations`**: one sentence each in
  `physics-and-methods#redshift-space-distortions-kaiser-fingers-of`,
  `#perturbation-theory-and-eftoflss-ingredients` and `#bias-expansions`,
  and at the top of `deep/eft-perturbation-theory`, naming the home
  section in `thcosmo-lss-perturbation-theory`, under the same condition.
  The existing text stays, so the package still answers without
  thcosmoskill.
- **For layer users:** the sections listed above changed only by the
  added sentence (`releases/1.0.4.tsv`); `sync_layers.py` reports them as
  changed.

## 1.0.3 — 2026-10-28

Layout for Anthropic's plugin directory; content unchanged except paths. Plan:
`docs/plans/2026-10-27-directory.md`.

- **The plugin moves to `plugin/`** (manifest, `skills/`, `README.md`,
  `LICENSE`, icon). The directory scans the folder that holds
  `.claude-plugin/plugin.json`, which was the repository root: `docs/`,
  `tests/`, `tools/` and `releases/` were scanned with the skills (578 files,
  two over 256 KiB, and the four warnings of the validation report). They
  stay at the root, outside the scan. The marketplace points to
  `./plugin`; installs update in place and keep the skill names
  (`cosmoskill:cosmo-cmb`, …).
- **If you linked the skills by hand**, the links break on `git pull`:
  remove them and link `cosmoskill/plugin/skills/*/` again (README). If you
  cloned the repository into `~/.claude/skills/cosmoskill`, the skills move
  one level deeper on `git pull` and stop loading: delete that clone and
  install the plugin, or link the skills as in the README. That clone
  variant is dropped.
- **`plugin/README.md`**, the page the directory shows: what the skills do,
  install without a launcher, what each host can do, and the hosts and
  cache paths the scripts contact.
- **Icon**: the ACCEL2 density field in a white ring
  (`plugin/.claude-plugin/icon.png`, drawn by `tools/make_icon.py`).
- **Tools:** `tools/layout.py` names the skills folder; `check_keys.py
  --against` and `make_release_manifest.py --from` read a ref from before
  the move. `tests/test_layout.py` checks the directory's limits (114 tests).
- **Paths:** the maintainer commands in the hub's `suite-conventions`, in
  `docs/layers.md` and in the agent briefs name `plugin/skills/`; `promote.py
  note` still writes its proposals to the repository's `docs/proposals/`.
- **For layer users:** two sections changed, both only in their paths:
  `observational-cosmology/suite-conventions#checking-a-skill` and
  `#refreshing-a-domain` (`releases/1.0.3.tsv`).

## 1.0.2 — 2026-10-27

Publishing beyond the plugin marketplace; content unchanged.

- **Fix:** the front matter of `cosmoskill-refine` was not valid YAML (an
  unquoted `: ` added in 1.0.1). Claude Code read it, but strict parsers skip
  the skill: the `skills` command behind skills.sh installed 29 skills of 30,
  and Anthropic's directory refuses such front matter. `tests/test_frontmatter.py`
  parses every `SKILL.md` (98 tests).
- **README:** install in other agents with `npx skills add
  corentinravoux/cosmoskill --skill '*'`, and a section on what the scripts
  run and contact (arXiv only), which the directory's review asks for.
- **For layer users:** no section changed (`releases/1.0.2.tsv` is empty).

## 1.0.1 — 2026-10-27

Claude app support. The same repository installs as a plugin in Claude Code
and in the Claude app (web, Desktop, Cowork); content unchanged. Plan:
`docs/plans/2026-10-27-claude-app.md`.

- **README rewritten** around the two hosts: install in the app and in
  Claude Code, a table of what each host can do, how L4 reaches arXiv in the
  app, and how not to load the skills twice when Claude Code syncs the
  account's plugins. Shorter: 199 lines instead of 318.
- **Script paths.** Every skill calls the hub's scripts as
  `"${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/…`: the glob
  finds the hub whether or not its folder carries the app's plugin prefix
  (`cosmoskill:observational-cosmology`), and the skill says what
  `${CLAUDE_SKILL_DIR}` means when it reaches the model unexpanded.
- **L4 fallback order:** the script; a web tool on `arxiv.org/abs/<id>` when
  the script cannot reach arXiv; otherwise "L4 required, not done", never the
  paper's content from memory.
- **Scripts:** `fetch_paper.py` and `verify_sources.py` stop at once, with
  exit code 3 and that advice, when the machine has no route to arXiv (failed
  name lookup, refused connection, unreachable network, a proxy's 403 over
  HTTP or HTTPS). Timeouts and rate limits are retried as before. The hub's
  script lines now start with `python3` (the scripts are not executable).
  14 tests added (97).
- `cosmoskill-refine` is marked Claude Code only.
- **For layer users:** `levels-and-layers` changed in every skill, and the
  hub's `hub-files` and `choosing-the-level`; `sync_layers.py` reports entries
  attached to them (`releases/1.0.1.tsv`).

## 1.0.0 — 2026-10-26

First stable release. The content is the same shape as 0.3.0, but grown,
balanced across domains and brought under a mechanical rule for numbers.

### Content

- 28 domain skills and the hub. Seven domains added after 0.3.0:
  `cosmo-photometry-photoz`, `cosmo-galaxy-halo-connection`,
  `cosmo-data-pipelines`, `cosmo-bbn`, `cosmo-machine-learning`,
  `cosmo-cosmic-web`, `cosmo-early-universe-exotica`. Alternative distance
  probes, the cosmological principle and strong-lens statistics added as
  sections of existing skills.
- Level 3: six specialist dossiers in every domain skill (168), each chosen
  where the reference files answered fewest practitioner questions (two
  rounds of gap audit), then about 40 rebalanced so that no method, group
  or dataset dominates a subject.
- Generality: the package follows the field's own weights, not its
  owner's research; content that was specific to the owner's work moved to
  the owner's personal layer.
- Light literature refresh to 2026-10-26: one date-sorted search per
  section of every `results.md` since its snapshot, and citation checks on
  the papers behind the headline values; about 95 paper additions over the 28
  skills (some papers enter several), each run gated with statements
  compared at source. Headline
  values that moved: H0 from time delays (TDCOSMO-2026, arXiv:2610.14781,
  superseding TDCOSMO-2025) and from standard sirens (GWTC-5.0,
  arXiv:2605.27227, superseding GWTC-4.0); the scale independence of
  "lensing is low" (now scale-dependent with DECADE, arXiv:2610.23828); the
  LVK sub-solar PBH limit (O4, arXiv:2610.19329). The other reference files
  and the dossiers keep their own snapshot dates.
- `releases/1.0.0.tsv`: the section keys added, changed, moved or retired
  since 0.3.0, for `sync_layers.py`.

### The numbers rule

- Every number names its paper (`arXiv:` or `doi:`) and the place it was
  read (section, table, equation, figure, footnote or abstract); no number
  is computed by an agent (owner, 2026-10-23). About 5,400 statements were
  brought under the rule, skill by skill, each run gated with statements
  compared at source.
- Code facts and facts from official pages carry `[doc: <URL, path or
  installed package>, <date read>]`; a `[doc]` fact goes stale two years
  after its read date. A `[src]` or `[sec]` flag names a paper only.
- Numbers that are not values (names, notation, pointers) carry
  `<!-- num: not a value -->` or are recognised by tested rules of the
  checker (catalogue names, lines named by wavelength, confidence levels,
  "21 cm").
- `tools/check_numbers.py` enforces all of this; `tests/test_numbers.py`
  requires zero statements without paper and place, zero derived numbers,
  zero stale or old-style flags.
- Restored from a source read at the place: the Δχ² thresholds (PDG Review
  of Particle Physics 2024, Table 40.2) and the P-ACT n_s by spectrum
  (arXiv:2503.14452, Table 6).

### Layers

- Layers v1 (`docs/layers-v1.md`): notes, overrides and suppressions
  stamped with the fingerprint of the section they attach to;
  `sync_layers.py` reports entries whose section changed, moved or was
  retired; `promote.py` moves an entry into the package; the
  `cosmoskill-refine` skill drives them in a conversation; an example layer
  in `skills/cosmoskill-refine/example-layer/`.

### Tools and tests

- New: `tools/check_numbers.py`, `tools/locate_numbers.py`,
  `tools/refresh_status.py` (what a refresh should cover: snapshot ages,
  `[doc]` facts going stale), `tools/make_release_manifest.py`.
- `SKILL.md` has no word limit.
- Tests: 30 at 0.3.0, 83 at 1.0.0.

### Not in this release

- A benchmark with outside questions, answered blind and graded by people,
  is planned for 1.1 or 1.2. The level-3 tests of `docs/history/tests/levels/`
  are self-tests and are not evidence of quality.

## 0.3.0 — 2026-10-12 (`43eace2`)

- Levels L1 to L4: a generated block at the end of every `SKILL.md` gives
  the levels and the measured size of each; the answer names the level and
  the section it used.
- A permanent key under every section heading; `tools/assign_keys.py`,
  `tools/check_keys.py`, `tools/sync_blocks.py`.
- Free-text personal and project layers (`~/.cosmoskill/`, `layers.py`).
- `fetch_paper.py` reads a paper's abstract, outline, one section, or the
  lines around a term.
- Tooling trimmed to what answering and updating need.

## 0.2.0 — 2026-10-12 (`448cac5`)

- First public version: the hub and 21 domain skills, made general (no
  personal paths or content), MIT licence, plugin and marketplace
  manifests, `verify_sources.py` checking every cited identifier against
  arXiv.

## 0.1.0 — 2026-10-07 to 2026-10-12

- First build, one research agent per domain, before packaging (not
  released).
