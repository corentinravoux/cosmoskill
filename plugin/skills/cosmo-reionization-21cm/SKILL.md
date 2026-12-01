---
name: cosmo-reionization-21cm
description: Use when reviewing, planning or fact-checking reionisation or 21 cm work — reionisation history, optical depth tau, Gunn-Peterson troughs, dark pixels, Lyα damping wings, Lyα emitter fractions, patchy kSZ, neutral fraction x_HI, EDGES and SARAS global signal, 21 cm power-spectrum limits (HERA, LOFAR, MWA, NenuFAR), foreground wedge, HI intensity mapping (CHIME, MeerKAT, Tianlai, HIRAX, CHORD, SKA), line-intensity mapping (CO, [CII], COMAP, SPHEREx), JWST early galaxies.
---

# Reionisation, 21 cm and line-intensity mapping — expert reference

Snapshot 2026-10-13. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Values, history: τ, x_HI(z), kSZ, 21 cm, HI, lines, JWST | `references/results.md` |
| Observables, equations, wedge, estimators, codes | `references/physics-and-methods.md` |
| Experiments, data, status, next steps | `references/surveys-and-data.md` |
| Systematics; referee checklist | `references/systematics.md` |
| τ debate, late end, EDGES, forecasts, stale claims | `references/open-questions.md` |
| 21 cm limits to astrophysics | `deep/eor-inference-modelling.md` |
| x_HI from Lyα equivalent widths | `deep/lya-emitters.md` |
| CO, [CII], Hα maps to L(M_h), ρ_H2 | `deep/line-intensity-mapping.md` |
| Photon budget: ξ_ion, f_esc, cutoff, clumping | `deep/ionising-photon-budget.md` |
| 21 cm × galaxies, [CII], kSZ at z > 6 | `deep/eor-cross-correlations.md` |
| Single-dish HI: calibration to Ω_HI b_HI | `deep/hi-intensity-mapping.md` |
| Bibliography | `references/sources.tsv` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- Planck-based τ: 0.054 ± 0.007 (Planck 2018; arXiv:1807.06209, abstract), 0.059 ± 0.006 (SRoll2 maps; arXiv:1908.09856, abstract), 0.051 ± 0.006 (NPIPE; arXiv:2007.04997, abstract; see `cosmo-cmb`); likelihood variants in arXiv:2103.14378, Table 3. The value 0.090 ± 0.012 is CMB + DESI without low-ℓ EE, not a measurement (arXiv:2504.16932, abstract).
- Reionisation probes in place of low-ℓ EE give τ = 0.067 ± 0.011 (arXiv:2607.26373, abstract). τ = 0.09 sits ≈ 2σ from SPT patchy-kSZ limits (arXiv:2505.15899, abstract); exotic ionisation adds ≤ 0.008 (arXiv:2608.01919, abstract).
- Reionisation ends late: dark gaps persist to z ≃ 5.3 (arXiv:2109.06295, abstract); x_HI = 0.19 ± 0.07 at z = 5.6 (arXiv:2405.12273, abstract). Background fluctuations remain an alternative (arXiv:2312.08464).
- The mean free path falls from 9.33 to 0.81 proper Mpc over z = 5.08–5.93 (arXiv:2308.04614, abstract).
- Near z ~ 7 the probes give x_HI = 0.48 (+0.26/−0.26) at z = 7.09 (quasar damping wing; arXiv:1802.06066, abstract), 0.65 (+0.27/−0.35) at z ~ 7 (galaxy damping wings; arXiv:2504.04683, abstract) and 0.38 (+0.14/−0.38) at z ~ 7 (Lyα fractions, EW > 25 Å; arXiv:2609.40363, abstract).
- kSZ: SPT-3G D1 finds D_3000 = 1.75 ± 0.86 μK² and Δz(25–75%) < 3.8 (arXiv:2601.20551, abstract); ACT gives Δz < 4.4 (arXiv:2506.06274, abstract). "Δz = 1.0" is superseded (arXiv:2002.06197, abstract).
- EDGES (78 MHz, 0.5 K; arXiv:1810.05912, abstract) is unconfirmed; SARAS 3 rejects its profile at 95.3% (arXiv:2112.06778, abstract); its depth moves from 370 to 670 mK with the beam correction (arXiv:1910.03165, Sect. 2.1.3). EDGES data are public since 2026 (arXiv:2605.16643).
- No 21 cm power spectrum is detected at z > 6. Deepest 2σ limits: HERA Phase I 457 mK² (z = 7.9, k = 0.34 h/Mpc; arXiv:2210.04912, abstract), MWA (23.0 mK)² east–west and (21.7 mK)² = 470 mK² north–south (z = 6.5; arXiv:2508.04164, abstract), LOFAR (54.3 mK)² (z = 9.1; arXiv:2503.05576, abstract), NenuFAR 4.6 × 10⁵ mK² (z = 20.3; arXiv:2507.10533, abstract). HERA Phase II is limited by mutual coupling (arXiv:2511.21289).
- HI intensity mapping has auto-spectra: CHIME, 12.5σ at z ~ 1 (arXiv:2511.19620, abstract); MeerKLASS, S/N 6.2 at z = 0.42 (arXiv:2610.12158, abstract). No BAO.
- An amplitude is Ω_HI b_HI r (cross), Ω_HI b_HI (auto) or CHIME's A_HI, never Ω_HI (arXiv:1208.0331, arXiv:2202.01242).
- No other line is detected on clustering scales: COMAP sets limits (arXiv:2406.07511); COPSS and mmIME see CO shot noise (arXiv:1605.03971, arXiv:2008.08087); mean CO (7σ) and [CII] (3σ) backgrounds come from tomographic cross-correlation (arXiv:2602.02658).
- JWST: the baryon-limit argument used photometric candidates (arXiv:2208.01611); ΛCDM models fit luminosity functions to z = 14 (arXiv:2604.18683, abstract). The photon-budget excess (arXiv:2404.07250) shrinks with mass-complete samples (arXiv:2409.01286).

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

- τ: low-ℓ likelihood, reionisation parametrisation, measured or prior.
- x_HI: weighting, topology model, limit or measurement; continuum and lifetime; local absorbers (arXiv:2501.13899).
- 21 cm limits: confidence level, k, z; signal-loss test (arXiv:1810.05175); sky-model calibration (arXiv:1603.00607).
- Global signal: foreground-model uniqueness, beam chromaticity (arXiv:1805.01421).
- Intensity mapping: transfer function (arXiv:2302.07034); null tests between subsets.
- kSZ: late-time template, tSZ–CIB model, definition of Δz.

## Errors that recur
<!-- key: errors-that-recur -->

- Claiming EDGES detected cosmic dawn or HERA detected heating.
- Quoting τ ≈ 0.09 (arXiv:2504.16932, abstract) as measured, or "reionisation ended at z = 6".
- Ranking 21 cm limits taken at different k, or mixing mK² with (mK)².
- Citing PAPER-64 limits from before the 2019 re-analysis (arXiv:1909.02085).
- Reading a dark trough as a neutral-fraction measurement (arXiv:2510.25829).
- Stating that 21 cm has only cross-correlation detections.
- Reading "blind" foreground cleaning as analysis blinding.
- Comparing the tanh midpoint (z_re = 8.14 ± 0.61; arXiv:1908.09856, abstract) with model-based midpoints (z_50 = 7.16 (+0.15/−0.12); arXiv:2504.09725, abstract).

## Related skills
<!-- key: related-skills -->

- `cosmo-cmb`: low-ℓ likelihoods, τ in parameter fits.
- `cosmo-lyman-alpha`: forest at z < 5, thermal history.
- `cosmo-cmb-lss-cross-correlations`: late-time kSZ, patchy screening.
- `cosmo-tensions-anomalies`, `cosmo-neutrinos-dark-matter`, `cosmo-dark-energy-modified-gravity`: consequences of τ.
- `cosmo-surveys-facilities`, `cosmo-simulations-mocks`: facility facts; simulation suites.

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

Sizes, in thousands of tokens: L1 4k; open 6k; methods 13k; results 14k; surveys 5k; systematics 12k; deep/eor-cross-correlations 7k; deep/eor-inference-modelling 8k; deep/hi-intensity-mapping 12k; deep/ionising-photon-budget 8k; deep/line-intensity-mapping 11k; deep/lya-emitters 7k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-reionization-21cm`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-reionization-21cm/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
