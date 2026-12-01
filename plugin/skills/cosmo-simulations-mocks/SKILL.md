---
name: cosmo-simulations-mocks
description: Use when reviewing, planning or fact-checking simulations and mocks behind a cosmological analysis — N-body codes and their agreement, initial conditions, AbacusSummit, Uchuu, Quijote, Euclid Flagship, hydrodynamical suites (IllustrisTNG, FLAMINGO, CAMELS, Nyx, PRIYA), baryonic suppression of P(k), COLA, FastPM, EZmocks, GLASS, HOD, SHAM, assembly bias, light-cones, emulators, constrained simulations, BORG, Manticore, digital twins, neutrino or modified-gravity simulations.
---

# Cosmological simulations and mocks — expert reference

Snapshot 2026-10-13. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Methods, founding papers, suite set-ups | `references/physics-and-methods.md` |
| Suites, survey mocks, constrained projects | `references/surveys-and-data.md` |
| Code, emulator, fast-mock accuracy; baryons; mock counts | `references/results.md` |
| Limits of simulations; referee checklist | `references/systematics.md` |
| Debates, Stage-IV requirements, misconceptions | `references/open-questions.md` |
| Bibliography | `references/sources.tsv` |
| Fast mocks: COLA, FastPM, EZmocks | `deep/fast-mocks.md` |
| Light-cones and lensing maps | `deep/light-cones-survey-mocks.md` |
| Feedback calibration, convergence, variants | `deep/hydro-subgrid-calibration.md` |
| Finders, unbinding, merger trees, cleaning | `deep/halo-finding.md` |
| Constrained resimulations | `deep/constrained-simulations.md` |
| Softening, time steps, convergence tests | `deep/nbody-codes-convergence.md` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- N-body codes agree on P(k) to 1% at k ≤ 1 h/Mpc and, at z ≤ 1, 3% at k ≤ 10 at standard settings (arXiv:1503.05920 [src: abstract]); 1% to k = 10 needs tuned settings (arXiv:2112.09138, arXiv:2605.28581 [src: abstract of each]).
- 1% on P(k) needs L ≥ 0.5 Gpc/h and m_p ≤ 10⁹ M_⊙/h (arXiv:1503.05920 [src: abstract]); 1% on halo statistics needs 500 particles per halo (arXiv:1804.05865 [src: abstract]).
- Zel'dovich starts at z = 49 lose about 2, 4 and 8% of non-linear power at z = 0, 1 and 3 (arXiv:astro-ph/0606505 [src: abstract]); advice is late-start 3LPT (arXiv:2008.09588), as in FLAMINGO at z = 31 (arXiv:2306.04024 [src: Sect. 2.4]). Flagship 2 (3600 Mpc/h, 16,000³) used 1LPT at z = 99 (arXiv:2405.13495 [src: Sect. 2.1]).
- Baryons remove power: 10% at k = 1 h/Mpc in OWLS-AGN (arXiv:1104.1174 [src: abstract]), 20% up to k ≈ 10 h/Mpc in IllustrisTNG (arXiv:1707.03397 [src: abstract]). The group baryon fraction drives it (arXiv:1906.00968) without fixing it (arXiv:2410.17109).
- Data give 10 ± 2% at k = 1 h/Mpc from kSZ and eROSITA, 5 ± 4% from the HSC-XXL X-ray gas fractions (arXiv:2512.02954 [src: abstract]). Fiducial FLAMINGO is > 8σ from the combined kSZ data in one analysis (arXiv:2509.10455 [src: abstract]) and most closely tracks the gas profiles of another (arXiv:2609.22466).
- Emulator errors are interpolation errors: EuclidEmulator2 1% to k = 10 h/Mpc, z ≤ 3 (arXiv:2010.11288 [src: abstract]); Mira-Titan 2–3% (arXiv:2207.12345 [src: abstract]); BACCO 2% in ΛCDM, 3% with dynamical dark energy and massive neutrinos (arXiv:2004.06245 [src: abstract]).
- COLA with 40 steps: P(k) to 1% at k ≲ 1 h/Mpc, halo mass function to 5% (arXiv:1509.04685 [src: abstract]). Twenty steps do not converge cluster masses (arXiv:2304.09193).
- Approximate-mock covariances give parameter errors within 10% of N-body (arXiv:1806.09497 [src: abstract]).
- DESI DR1: 1000 EZmocks per cap, tuned to AbacusSummit HOD mocks; BAO covariance analytic, full-shape from mocks rescaled by 10 to 40% (arXiv:2411.12027 [src: Sects. 2.1 and 4]). DESI-PV: 675 mocks (arXiv:2512.03228 [src: abstract]).
- A mass-only HOD misses 15% of TNG300 clustering (arXiv:1911.02610 [src: abstract]); HOD choice often shifts DESI full-shape parameters by more than 20% of the statistical error (arXiv:2411.12023 [src: abstract]).
- Lyα: 20 kpc/h cells and L > 40 Mpc/h for 1%; splicing good to 10% (arXiv:1406.6361 [src: abstract]). Nyx and SPH agree to 1% with tessellated density (arXiv:2207.05023 [src: abstract]). Ignoring AGN feedback shifts σ_8 by 2% (arXiv:2002.02822 [src: abstract]).
- Fixed-and-paired boxes cannot provide a covariance (arXiv:1603.05253, arXiv:1811.02111).
- Constrained simulations: ensembles valid above the constraint scale, 4 Mpc/h over (4 Gpc/h)³ in Manticore-Deep (arXiv:2606.10020). SIBELIUS-DARK finds a 5% local underdensity, Manticore-Local none (arXiv:2202.04099, arXiv:2505.10682).
- Neutrino implementations agree below 1% (arXiv:2211.12457); modified-gravity codes to 1% on the ratio to ΛCDM (arXiv:1506.06384).

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

Particle mass and box against the statistic; LPT order, starting redshift;
convergence for the statistic used; fast-mock steps, mesh factor;
hydrodynamical variant, calibration data; baryon prior; emulator range,
error; second occupation model; mock count, calibration,
replication; Lyα resolution, mean flux, splicing; constraint scale, ensemble
size.

## Errors that recur
<!-- key: errors-that-recur -->

- "Codes agree to 1%" without the k range and settings.
- Naming FLAMINGO or BAHAMAS without the variant.
- Reading a P(k) suppression from a 25 Mpc/h CAMELS box (arXiv:2010.00619 [src: abstract]).
- Citing a 1% emulator as a 1% theory error.
- Treating COLA, FastPM or EZmocks as N-body on small scales.
- Attributing DESI BAO errors to mock covariances.
- Calling agreement of data with data-calibrated mocks a validation.
- Assuming Lyα BAO mocks are hydrodynamical.
- Quoting one constrained run as an observation.
- Comparing k_max in Mpc⁻¹, h/Mpc and s/km unconverted.

## Related skills
<!-- key: related-skills -->

- `cosmo-lyman-alpha`: forest analyses and mocks.
- `cosmo-weak-lensing`, `cosmo-cmb-lss-cross-correlations`: baryons in S8; kSZ, tSZ.
- `cosmo-galaxy-clustering`: DESI covariance, HOD systematics.
- `cosmo-beyond-two-point`: simulation-based and field-level inference.
- `cosmo-statistics-inference`: mock-count corrections, emulator error.
- `cosmo-peculiar-velocities`: velocity reconstructions.
- `cosmo-neutrinos-dark-matter`, `cosmo-dark-energy-modified-gravity`, `cosmo-software-ecosystem`, `observational-cosmology`.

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

Sizes, in thousands of tokens: L1 4k; open 7k; methods 29k; results 9k; surveys 9k; systematics 15k; deep/constrained-simulations 15k; deep/fast-mocks 8k; deep/halo-finding 9k; deep/hydro-subgrid-calibration 10k; deep/light-cones-survey-mocks 7k; deep/nbody-codes-convergence 8k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-simulations-mocks`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-simulations-mocks/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
