---
name: cosmo-bbn
description: Use when reviewing, planning or fact-checking big-bang nucleosynthesis — primordial D/H from quasar absorbers, Y_P from metal-poor H II regions (LBT Y_p, EMPRESS, Izotov), helium-3, Spite plateau and the lithium problem, d(p,γ)³He and d+d rates, LUNA, n_TOF, neutron lifetime bottle versus beam, PRIMAT, PArthENoPE, AlterBBN, PRyMordial, LINX, BBN prior on Ω_b h², N_eff or N_ν from BBN, lepton asymmetry, decaying relics.
---

# Big-bang nucleosynthesis — expert reference

Snapshot 2026-10-16. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Standard calculation, sensitivities, weak rates, τ_n, nuclear rates, codes, likelihood, conventions | `references/physics-and-methods.md` |
| Who measures D/H, Y_P, ³He, ⁷Li; laboratories, τ_n experiments, codes, abundance compilations, next data | `references/surveys-and-data.md` |
| Abundances, predictions, BBN Ω_b h², N_ν and new-physics limits, code comparison, history | `references/results.md` |
| Size of each abundance, rate, τ_n, code systematic; referee checklist | `references/systematics.md` |
| D/H tension, d(p,γ) dispute, τ_n anomaly, lithium, helium spread, H0 tension, forecasts, stale claims | `references/open-questions.md` |
| D/H fit and combination: selection, continuum, blinding, error, sample mean | `deep/deuterium.md` |
| Y_P fit per H II region and extrapolation; LBT vs EMPRESS vs Izotov | `deep/helium-4.md` |
| d(p,γ), d+d rates from S-factor data: GP, polynomial, ab-initio fits | `deep/nuclear-reaction-rates.md` |
| Code physics: weak-rate corrections, network stages, agreement at aligned inputs | `deep/bbn-codes.md` |
| ΔN_eff, ξ_ν, thermal or decaying relics in BBN and joint fits | `deep/neff-new-physics.md` |
| Building and using a BBN Ω_b h² prior for BAO and CMB | `deep/baryon-density.md` |
| Title, first author, year of a source | `references/sources.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- (D/H)_P = (2.527 ± 0.030) × 10⁻⁵ from seven absorbers (arXiv:1710.11129)
  [src: abstract]; (2.533 ± 0.024) × 10⁻⁵ from all 17 literature values
  (arXiv:2401.12797) [src: abstract; Sect. 5].
- The BBN prediction error on D/H now exceeds the observational one; the
  deuterium-burning rates set it (arXiv:2011.13874, arXiv:2604.16600).
- Light-element Ω_b h² depends on the rate philosophy: 0.02236 ± 0.00034
  (PArthENoPE v3) against 0.02195 ± 0.00021 (PRIMAT rates)
  [src: Sect. 4.1]; 0.02218 ± 0.00055 with rates marginalised
  (arXiv:2401.15054) [src: abstract].
- Ab-initio and Gaussian-process rates put the D/H prediction below
  observation at the CMB baryon density: a ≃1.8σ tension
  (arXiv:2011.11320) [src: abstract]; 1.70σ, or 1.98σ with the Planck +
  ACT + SPT baryon density (arXiv:2604.16600) [src: abstract]; data-driven
  polynomial fits find concordance (arXiv:2011.13874).
- Y_P = 0.2458 ± 0.0013 (LBT Y_p Project, arXiv:2601.22238) against
  0.2402 ± 0.0040 (EMPRESS XV, arXiv:2506.24050), both [src: abstract]; the
  spread across groups exceeds every quoted error.
- Predicted Y_P = 0.24709 ± 0.00017 (PRIMAT, arXiv:1801.08023)
  [src: abstract]; τ_n dominates its theory error (arXiv:2303.04140).
- τ_n: bottles 879.4(6) s against beams 888.0(2.0) s (arXiv:1802.01804)
  [src: abstract]; UCNτ 877.75 s (arXiv:2106.10375) [src: abstract]; the
  electron-counting J-PARC beam agrees with bottles (arXiv:2412.19519).
- N_ν = 2.925 ± 0.082 from LBT Y_P + D/H + CMB (arXiv:2601.22239)
  [src: abstract]; N_eff = 2.990 ± 0.070 adding ACT, SPT and DESI
  (arXiv:2603.13226) [src: abstract]; both fixed one reaction network
  (arXiv:2609.12065).
- ⁷Li still shows a "factor ∼3 discrepancy" (arXiv:2011.11320, Sect. 1); n_TOF
  closed the main nuclear routes (arXiv:1606.09420, arXiv:1803.05701).
- Any new-physics fix of lithium must keep D/H, Y_P and ³He/⁴He standard
  (arXiv:2203.11256).
- Early-time Hubble-tension models raise ω_b and clash with deuterium
  (arXiv:2604.05095, arXiv:2607.20635).

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

1. D/H sample (seven systems, arXiv:1710.11129 [src: abstract]; 13,
   arXiv:1706.09512 [src: abstract]; nine or 17, arXiv:2401.12797
   [src: Sect. 5]), continuum and interloper treatment.
2. Y_P sample, weighted average or regression, emissivities, He I 10830.
3. Spite-plateau T_eff scale and depletion assumptions.
4. d(p,γ)³He, d(d,n)³He, d(d,p)t evaluation; rates marginalised or not.
5. Code and version; N_eff assumed in tabulated Y_P.
6. τ_n adopted and beam–bottle spread.
7. N_ν versus N_eff baseline.
8. BBN-only, CMB-only and joint results separated; compressed or full BBN likelihood.

## Errors that recur
<!-- key: errors-that-recur -->

- Quoting a "BBN prior" on ω_b without code, rate set and abundances.
- Calling the D/H–CMB offset a tension or a concordance without saying
  which deuterium-burning rates were used.
- Mixing N_ν (baseline 3) from BBN with N_eff (baseline 3.044,
  arXiv:2603.13226 [src: abstract]) from the CMB.
- Comparing a regression Y_P with a weighted-average Y_P as if equivalent.
- Citing Izotov et al. 2014 (Y_P = 0.2551, N_eff = 3.58; arXiv:1408.6953
  [src: abstract]) as current.
- Treating the neutron-lifetime puzzle as evidence for dark decays.
- Combining a low EMPRESS Y_P with D/H at ΔN_eff = 0 without noting the
  incompatibility (arXiv:2401.15054, Sect. 4.3).

## Related skills
<!-- key: related-skills -->

- `cosmo-neutrinos-dark-matter`: synthesis of N_eff and neutrino-mass bounds.
- `cosmo-galaxy-clustering`, `cosmo-distance-ladder-h0`: how BAO uses the
  BBN prior to calibrate r_d; BAO + BBN H0.
- `cosmo-cmb`: Y_P and N_eff from the damping tail; CMB Ω_b h².
- `cosmo-tensions-anomalies`: Hubble tension status.
- `cosmo-early-universe-exotica`: phase transitions, primordial black holes,
  varying constants beyond BBN limits.
- `cosmo-statistics-inference`: tension metrics, marginalisation.

<!-- cosmoskill:block:start — generated by tools/sync_blocks.py, do not edit by hand -->
## Levels and layers
<!-- key: levels-and-layers -->

Answer at the lowest level that answers the question, then stop.

| Level | Read | Holds |
|---|---|---|
| L1 | this file only | the headline values, the state of the domain, the list a referee checks, the errors that recur |
| L2 | one file of `references/` | what this file does not hold: other values, their history, the size of each systematic, methods, releases |
| L3 | one dossier of `deep/` | how a result is obtained and how to choose a method |
| L4 | the cited paper itself | what L1 to L3 quote; required before a value is written as checked into a manuscript, a proposal or a referee report, and when two statements of the skills disagree |

Sizes, in thousands of tokens: L1 4k; open 4k; methods 5k; results 6k; surveys 4k; systematics 4k; deep/baryon-density 6k; deep/bbn-codes 8k; deep/deuterium 7k; deep/helium-4 6k; deep/neff-new-physics 7k; deep/nuclear-reaction-rates 6k.

Not swept for newer papers since the snapshot at the top of this file.

- L2: when the file map names several files, search them for the term
  before reading, and read only the passage.
- L4 starts from the L2 entry: its citation and flag say where to look. Read
  the paper with
  `python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/fetch_paper.py <arXiv id>`
  (`--abstract`, `--outline`, `--section`, `--grep`). `${CLAUDE_SKILL_DIR}` is
  the folder of this file; if it reaches you unexpanded, write that folder's
  path in its place. If the script reports that the paper has no HTML
  rendering, and a tool named `get_paper_latex` or `read_paper` is among
  your tools (loaded or deferred), read the paper with that tool. Otherwise,
  if the script cannot run, or reports that arXiv cannot be reached, do not
  run it again: read `https://arxiv.org/abs/<id>` or
  `https://arxiv.org/html/<id>` with a web tool if you have one. If the paper
  cannot be read, say that L4 was not done.
- Look up a paper: Grep its arXiv ID in the directory
  `"${CLAUDE_SKILL_DIR}"/../*observational-cosmology/references/coverage/`
  before answering from memory. A line gives the paper (ID, first author,
  year, title), then the places of the skills that cite it, lowest level
  first: read the one the question needs. A place settles a check at its
  level, named with its file and key; L4 confirms it.
- Check the ID against its line: if the title, first author or year show
  that the ID is not the paper the text describes, the citation is wrong,
  whatever you recall of the result. The line tells which paper an ID is,
  not what the paper found.
- A line without places, or no line: the skills do not cite the paper,
  which is no evidence about it (the index holds the papers the skills cite
  and every astro-ph.CO paper). Answer as you would without the skills: what you know of the paper,
  marked `memory, not read`, with how sure you are (50–100 %), and what to
  read to settle it. If you do not know the paper, say you cannot verify
  it; a guess is not a verdict. An arXiv ID recalled from memory is often
  wrong: be less sure of the ID than of the result.
- A value from memory never goes into a manuscript, a proposal or a
  referee report as checked: write it there as "to check against <paper>".
  If the asker wants strict provenance, give no content from memory.
- When you check claims, give each verdict its source (L1–L3 with the file
  and key, L4 with the paper and place, or `memory, not read`) and how sure
  you are.
- Papers newer than the sweep date above, papers that cite a given paper,
  and papers not on arXiv are outward tasks. Only when the question asks for
  them, follow `references/adapters.md` of the hub `observational-cosmology`.
  Never name a tool that is not among your tools.
- Quote a number only with its paper and the place it was read, or, for a
  code or facility fact, its `[doc]` page and read date, as the skill gives
  them; the skill holds no number of its own making. A formula
  may be applied to the asker's numbers; label the result as derived.

Local layers: if a directory `.cosmoskill/` exists in the working directory,
in one of its parents, or in the home directory, or if `COSMOSKILL_HOME` is
set, run
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-bbn`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-bbn/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
