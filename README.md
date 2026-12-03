# cosmoskill

**Observational-cosmology skills for Claude: they work in Claude Code and in
the Claude app (web, Desktop, Cowork), from this one repository.**

Ask Claude about a measurement, a survey or a method, and the skills give it
the current values, where each comes from, what a referee checks, and which
statements still in circulation are out of date. Every number names the paper
and the place it was read: when it matters, Claude reads the paper again
rather than trusting the skill.

One hub skill and 28 domain skills · 5,062 sources checked against arXiv ·
168 specialist dossiers · literature snapshot 26 October 2026 · version 1.1.0
(`CHANGELOG.md`).

## Install

The same plugin installs in both hosts. Pick one per Claude account (see
[Both hosts on one account](#both-hosts-on-one-account)).

### In the Claude app

Paid plan (Pro, Max, Team, Enterprise).

1. **Customize → Plugins → Add → Add marketplace → Add from a repository**
   (in French: Personnaliser → Plugins → Ajouter → Ajouter une place de marché
   → Ajouter à partir d'un référentiel).
2. Enter `corentinravoux/cosmoskill`, then install **cosmoskill**.
3. Turn on code execution, which skills need: **Settings → Capabilities →
   Create and edit files** (Paramètres → Capacités → « Créer et modifier des
   fichiers »). On a Team or Enterprise account, the owner turns it on under
   Organization settings → Plugins & skills → Policy.
4. To let Claude read the cited papers (level 4, below), turn on **web search**
   in the chat.

### In Claude Code

```
/plugin marketplace add corentinravoux/cosmoskill
/plugin install cosmoskill@cosmoskill
```

Update with `claude plugin update cosmoskill@cosmoskill`.

<details>
<summary>Without the plugin system: link the skills</summary>

Link each skill (skills named `cosmo-cmb`):

```bash
git clone https://github.com/corentinravoux/cosmoskill
for d in cosmoskill/plugin/skills/*/; do
    ln -s "$(realpath "$d")" ~/.claude/skills/"$(basename "$d")"
done
```

Update with `git pull`. Linked before 1.0.3, when the skills were in
`skills/`? The links break on `git pull`: remove them and run the loop again.
</details>

### In other agents (Codex, Gemini CLI, Cursor, Copilot, …)

The skills follow the open [Agent Skills](https://agentskills.io) format and
install with the [skills](https://skills.sh) command:

```
npx skills add corentinravoux/cosmoskill --skill '*'
```

Install all of them: every domain skill calls the hub's scripts in
`observational-cosmology`. Update with `npx skills update`. Layers and
`cosmoskill-refine` need a persistent home directory.

### What each host can do

| | Claude Code | Claude app |
|---|---|---|
| Skills, reference files, dossiers (levels 1–3) | yes | yes |
| Read the cited paper (level 4) | yes, with `fetch_paper.py` | with web search on; or `fetch_paper.py` if `arxiv.org`, `export.arxiv.org` and `ar5iv.labs.arxiv.org` are allowed domains |
| Personal and project layers, `cosmoskill-refine` | yes | no: the app starts each chat with an empty disk |
| Adapters: arXiv MCP, Valency (optional) | both | Valency only (arXiv MCP is a local server) |

Without access to papers, the skills still answer from levels 1 to 3, and say
when a question needed level 4.

### What it runs and contacts

The skills are text; the scripts run only when Claude calls them, use the
Python standard library only, and send arXiv identifiers to arXiv, nothing
else. That holds for the scripts, not for the optional adapters below: with
arXiv MCP, search queries and paper identifiers go to arXiv, and its
`citation_graph` sends paper identifiers to Semantic Scholar; with Valency,
search queries and paper identifiers go to Valency, under your account. The
full list of hosts and cache paths is in
[`plugin/README.md`](plugin/README.md#what-it-runs-and-contacts).

### Both hosts on one account

Claude Code 2.1.273 and later also loads the plugins of the Claude account it
is signed in with. If you install in the app, do not also install in Claude
Code (every skill would load twice), or set `"syncClaudeAiSkills": false` in
Claude Code's settings.

## Suggested companions

Two MCP servers extend what cosmoskill reaches beyond its snapshot. Both are
optional: without them cosmoskill works as before, and it never mentions a
missing one. Ask "cosmoskill status" to see which ones it can use.

- **arXiv MCP ([arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server)) — suggested.**
  Live arXiv search, reading papers that have no HTML rendering (PDF and
  LaTeX source), search inside a paper, topic alerts and a citation graph.
  In Claude Code:
  `claude plugin marketplace add blazickjp/arxiv-mcp-server`, then
  `claude plugin install arxiv-mcp-server@arxiv-mcp`; in any other MCP host,
  the stdio server `uvx arxiv-mcp-server` (both read from its README on
  2026-11-10). It needs `uv`, and does not run in the Claude app, which takes
  no local server. A paper that arXiv holds only as PDF is read only with the
  server's PDF extra, `arxiv-mcp-server[pdf]` (for example
  `uvx --from "arxiv-mcp-server[pdf]" arxiv-mcp-server`). Its citation graph uses Semantic Scholar: a free
  `SEMANTIC_SCHOLAR_API_KEY` (https://www.semanticscholar.org/product/api#api-key),
  set in the server's environment, is recommended for heavy use of
  `cosmoskill-refine`, optional otherwise. Keep the key out of any git
  repository.
- **Valency ([valency.io/bond](https://www.valency.io/bond/)) — optional.**
  Coverage after the snapshot across arXiv and journals, the papers that
  cite a given paper, and broad semantic sweeps. It needs a Valency account.
  In Claude Code:
  `claude plugin marketplace add valency-oss/valency-connectors --scope user`,
  `claude plugin install valency@valency-claude-plugin --scope user`, then
  `claude mcp login plugin:valency:valency` (read from
  [valency-connectors](https://github.com/valency-oss/valency-connectors) on
  2026-11-10); in the Claude app, connect Valency as an MCP connector of your
  Claude account.

Day-to-day answers cost the same with or without them: the adapters are
used for a question that asks for newer papers, for citing papers or for
papers not on arXiv, for a paper `fetch_paper.py` cannot read, and in an
extension run of `cosmoskill-refine`, which grows a layer from the recent
literature, only when you ask for one.

## How it answers

Claude answers at the shallowest level that answers the question, and says
which one it used:

| Level | Claude reads | Enough for |
|---|---|---|
| L1 | the skill's `SKILL.md` | where a domain stands, the headline values, what to watch for |
| L2 | one reference file | another value, its history, a systematic, a referee point |
| L3 | a dossier in `deep/` | how a result is obtained, which method to choose |
| L4 | the cited paper | a number about to go into a manuscript, a proposal or a referee report |

Each answer ends with a line such as
`[cosmoskill L2 · base · cosmo-cmb/results#optical-depth]`, which points to
the section used.

## What is grounded, and how far to trust it

- **Every number carries its source**: `[src: Sect. 4.2]` when read in the
  cited paper, `[sec: …]` when read in a named secondary source, `[doc: page,
  date]` for a code or facility fact. No number is computed by the model.
  `tools/check_numbers.py` enforces this on every file.
- **Every citation is checked**: `verify_sources.py` compares each arXiv
  identifier's title and first author with arXiv, and flags citations without
  a bibliography row and rows never cited.
- **A paper index** (`observational-cosmology/references/coverage/`) lists
  every astro-ph.CO paper on arXiv (ID, first author, year, title; arXiv
  metadata, CC0, harvested 2026-12-01) and, for the papers the skills cite,
  where they cite them. Claude looks up an arXiv ID there before answering:
  a cited ID that is not the paper a text describes is a wrong citation. A
  paper the skills do not cite is answered as without the skills, marked
  `memory, not read`.
- **Values were compared with their papers by sample**, not exhaustively
  (in the maintainers' gate log). Re-read the paper before a number goes
  into a manuscript: that is what L4 is for.
- **Each file lists what could not be verified**, under "Not verified".
- **The field moves monthly**; the snapshot is October 2026.
- **Out of scope**: dark-matter particle searches (direct, indirect,
  colliders) and high-energy particle astrophysics.

The skills were written by Claude research agents in October 2026, never from
model memory, and each domain was gated by a second session. The level tests
run during the build were self-tests, not evidence of quality.

## Benchmark

[cosmobench](https://github.com/corentinravoux/cosmobench) v5 checks the
citations of a cosmology manuscript: 158 items, 632 claims, each true to its
paper's abstract or altered (a value, a data set, a conclusion, or the arXiv
ID swapped for a similar paper), graded mechanically. A verdict scores +1 if
right, −p if wrong, 0 for "cannot verify". Claude Code 2.1.322, December 2026,
one run per arm:

| Score at p = 1 (p = 9) | Papers the skills cite | Papers they do not cite | Recent results | New papers |
|---|---|---|---|---|
| Opus 5.5, no plugin | +0.56 (−0.72) | +0.40 (−0.88) | 0.00 (0.00) | 0.00 (0.00) |
| Opus 5.5, cosmoskill 1.1.0 | +0.80 (+0.32) | +0.30 (−0.86) | +0.83 (+0.70) | 0.00 (0.00) |
| Opus 5.5, cosmoskill 1.3.0 | +0.84 (+0.40) | +0.65 (+0.09) | +0.83 (+0.76) | +0.20 (+0.20) |
| Haiku 5.5, no plugin | +0.12 (−0.24) | 0.00 (−0.32) | 0.00 (0.00) | 0.00 (0.00) |
| Haiku 5.5, cosmoskill 1.3.0 | +0.63 (+0.11) | +0.15 (+0.08) | +0.67 (+0.21) | +0.17 (+0.09) |

Read with care: the 1.2 rule change was written after reading these items;
on papers the skills do not cite, most of the gain is the arXiv-ID check,
which covers astro-ph.CO papers only; "recent results" and "new papers"
postdate the models' training, so without the plugin they abstain.

## Domains

| Skill | Covers | Sources |
|---|---|---|
| `observational-cosmology` | hub: routes to the others; conventions; cross-probe digest | 107 |
| `cosmo-cmb` | CMB spectra and lensing, Planck / ACT / SPT, τ, A_L | 153 |
| `cosmo-galaxy-clustering` | BAO, RSD, full shape, DESI DR1/DR2 | 192 |
| `cosmo-lyman-alpha` | Lyα BAO and AP, P1D, tomography, IGM | 214 |
| `cosmo-weak-lensing` | cosmic shear, 3×2pt, S8 | 243 |
| `cosmo-supernovae` | SN Ia Hubble diagram and compilations | 182 |
| `cosmo-distance-ladder-h0` | H0: ladder, masers, time delays, inverse ladder | 209 |
| `cosmo-peculiar-velocities` | velocity surveys and estimators, fσ8 at low redshift, bulk flows | 173 |
| `cosmo-clusters` | cluster counts and mass calibration | 169 |
| `cosmo-cmb-lss-cross-correlations` | CMB lensing × LSS, kSZ, tSZ, ISW | 215 |
| `cosmo-beyond-two-point` | bispectrum, voids, field-level inference, SBI | 264 |
| `cosmo-dark-energy-modified-gravity` | w0wa evidence and critiques, μ–Σ, E_G | 168 |
| `cosmo-neutrinos-dark-matter` | Σmν, N_eff, warm / fuzzy / interacting dark matter | 199 |
| `cosmo-inflation-primordial` | n_s, r, f_NL, curvature, birefringence | 164 |
| `cosmo-tensions-anomalies` | cross-probe synthesis: H0, S8, dipole, CMB anomalies | 228 |
| `cosmo-surveys-facilities` | instruments, releases, dates, status | 159 |
| `cosmo-statistics-inference` | covariance, blinding, priors, tension metrics, SBI | 142 |
| `cosmo-simulations-mocks` | N-body, hydro, fast mocks, emulators, constrained simulations | 264 |
| `cosmo-reionization-21cm` | reionisation history, 21 cm, intensity mapping | 227 |
| `cosmo-multimessenger` | standard sirens, FRBs, lensed transients | 179 |
| `cosmo-software-ecosystem` | codes, their units, defaults and status | 132 |
| `cosmo-theory-foundations` | definitions and formulae with the paper fixing each | 137 |
| `cosmo-photometry-photoz` | photometric calibration, photo-z, n(z) calibration | 150 |
| `cosmo-galaxy-halo-connection` | HOD, SHAM, stellar-to-halo mass, assembly bias, halo model | 162 |
| `cosmo-data-pipelines` | spectroscopic, imaging and CMB pipelines; masks, randoms, validation | 129 |
| `cosmo-bbn` | primordial abundances, nuclear rates, BBN codes, Ω_b h² prior | 104 |
| `cosmo-machine-learning` | emulators, neural compression, SBI, generative models, robustness | 140 |
| `cosmo-cosmic-web` | web classification, filaments, environment, filament gas, protoclusters | 126 |
| `cosmo-early-universe-exotica` | PTA background, PBHs, defects, EDE, spectral distortions | 131 |

Each domain skill has the same shape: a `SKILL.md`, five reference files
(`physics-and-methods`, `surveys-and-data`, `results`, `systematics`,
`open-questions`), a bibliography `sources.txt`, and six dossiers in `deep/`.

## Your own layer (Claude Code)

Add your own notes, papers, dossiers, or a different value for one section,
without editing the package. They live in `~/.cosmoskill/` (personal) or
`.cosmoskill/` in a project, and the skills say when an answer uses them.
In a conversation, just ask: "note, for my cluster work, that …", "add this
paper to my layer", "for me, use this value instead"; the `cosmoskill-refine`
skill runs the commands. By hand:

```bash
S=plugin/skills/observational-cosmology/scripts
python3 $S/layers.py init
python3 $S/layers.py note cosmo-weak-lensing results#the-cmb-reference-values "quote S8 differences against both CMB references"
python3 $S/sync_layers.py        # after an update: entries whose section changed
```

Format: `docs/layers.md`; specification: `docs/layers-v1.md`.

## Maintaining

Refresh a domain every few months, never from memory: the procedure is in
`plugin/skills/observational-cosmology/references/suite-conventions.md`, and asking
Claude to update a domain loads it. `python3 tools/refresh_status.py --due 90`
lists what is due. After editing:

```bash
python3 tools/assign_keys.py && python3 tools/sync_blocks.py && python3 tools/build_coverage.py
python3 plugin/skills/observational-cosmology/scripts/verify_sources.py plugin/skills/cosmo-<domain>
python3 tools/check_keys.py --against <last release>
python3 tools/check_numbers.py --skill cosmo-<domain> --list   # must print nothing
python3 -m pytest -q
```

At a release, `tools/make_release_manifest.py` writes `releases/<version>.tsv`,
the sections added, changed, moved or retired. Contributions follow
`CONTRIBUTING.md`. Scripts need Python 3.9+ and the standard library only.

## Repository layout

The plugin is in `plugin/` (manifest, skills, licence, scripts). `directory/` is the
copy submitted to Anthropic's plugin directory, written by `tools/build_directory.py`: it is
`plugin/` without the scripts, until the organisation is verified. The rest of the repository (docs, tests, tools,
release manifests) is for maintainers.

## Licence

MIT, for the text and for the scripts. See `LICENSE`.
