---
name: cosmo-dark-energy-modified-gravity
description: Use when reviewing, planning or fact-checking dark-energy or modified-gravity claims — w, w0wa/CPL, pivot, figure of merit, thawing quintessence, phantom crossing, DESI DR1/DR2 evidence for dynamical dark energy and its critiques (SN sample, low-z anchor, priors, tau, negative neutrino mass), mu-Sigma-eta, growth index gamma, EFT of dark energy, Horndeski after GW170817, f(R), screening, E_G, Bayes factor versus Delta chi2 or DIC.
---

# Dark energy and modified gravity — expert reference

Snapshot 2026-10-14. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| CPL, pivot, models, μ–Σ–η, γ, EFT, screening, `E_G`, statistics, codes | `references/physics-and-methods.md` |
| Data-set roles, releases, next data | `references/surveys-and-data.md` |
| `w0`–`wa`, Bayes factors, μ0, Σ0, `f_R0`, `E_G`, history | `references/results.md` |
| Fake signals, sizes, tests, referee checklist | `references/systematics.md` |
| Critiques, replies, MG debates, stale claims | `references/open-questions.md` |
| Bibliography with roles | `references/sources.tsv` |
| Reconstructing w(z) | `deep/wz-reconstruction.md` |
| Interacting dark energy | `deep/interacting-dark-energy.md` |
| Non-linear scales beyond ΛCDM | `deep/nonlinear-beyond-lcdm.md` |
| Measuring `E_G`: estimators, `beta`, errors | `deep/eg-statistic.md` |
| Stage-IV forecasts, FoM, requirements | `deep/forecasts-stage-iv.md` |
| `f(R)`, nDGP bounds: how built | `deep/fr-screening.md` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- DESI DR2 BAO prefers `w0wa` at 1.7σ alone, 3.1σ with CMB, 2.8 / 3.8 /
  4.2σ with Pantheon+ / Union3 / DESY5 (arXiv:2503.14738, Sect. VII.1,
  Table 6); the last three superseded.
- After the supernova revisions: DES-Dovekie 3.2σ (arXiv:2511.07517,
  abstract); Union3.1 3.4σ, Dovekie rerun 3.4σ, corrected Pantheon+ 3.2σ
  (arXiv:2601.19424, abstract); Unite 3.3σ, "only weak" Bayesian evidence
  (arXiv:2609.05053, abstract); DES Y6 + DESI + CMB 3.0σ (arXiv:2605.27221,
  abstract).
- No single data set shows it: DESI clustering without CMB gives 1.4σ; the
  bispectrum weakens it (arXiv:2602.18761, arXiv:2606.23936; both abstract).
- The preference is a slope, not an offset: `w_p = −0.954 ± 0.024` at
  `z_p = 0.31` (arXiv:2503.14738, Sect. VII.1; arXiv:2404.08056).
- Statistics can disagree in sign: Pantheon+ with DR2 + CMB gives 2.8σ
  (arXiv:2503.14738, Table 6) but `ln B = −0.66 ± 0.44` (arXiv:2503.14743,
  App. A, Table 4).
- Compressed CMB priors give 2.4σ, primary CMB 2.7σ, lensing 3.1σ
  (arXiv:2503.14738, Table 6). A `tau = 0.09` prior leaves 1.4σ
  (arXiv:2504.16932, Sect. III.2).
- The BAO + CMB tension lies in null-energy-condition-violating
  directions (arXiv:2412.13894). Thawing models beat Λ only with supernovae
  and lose to CPL (arXiv:2503.14743, arXiv:2512.20832).
- Phantom crossing is preferred within CPL, not established: 3.2% of
  non-crossing mocks imitate it (arXiv:2506.15091, abstract).
- Negative neutrino mass, interacting dark energy and non-minimal coupling
  absorb the same data mismatch as `w0wa` (arXiv:2407.10965,
  arXiv:2601.07361, arXiv:2503.19898).
- Perturbations agree with GR: `mu0 = 0.05 ± 0.22`,
  `Sigma0 = 0.008 ± 0.045`; the Planck PR3 Σ0 tension is a likelihood
  artefact (arXiv:2411.12026).
- GW170817: `abs(c_g/c − 1) ≤ 5 × 10^-16`; only conformally coupled
  Horndeski terms survive (arXiv:1710.05901, arXiv:1710.05877).
- Hu–Sawicki `f_R0 < 1.4 × 10^-8` (1σ) from galaxies (arXiv:2009.08743,
  abstract, Sect. V); `log10 abs(f_R0) < −4.59` (95%) from DESI DR1
  clustering (arXiv:2604.26915, abstract).
- `E_G` at z = 0.555, GR value 0.401: 0.36 (+0.06/−0.05) with Planck
  lensing (arXiv:2401.12971, abstract), 0.31 (+0.06/−0.05) with ACT DR6,
  0.34 ± 0.05 with both (arXiv:2405.12795, abstract). The low 2015 value is
  superseded.
- `w0waCDM` lowers `H0` (arXiv:2503.14738).

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

Supernova sample and calibration version; fit without the `z < 0.1`
anchor; shared supernovae between compilations; CMB experiment, likelihood,
lensing and τ; which BAO bins carry the signal; MAP against posterior mean
for full-shape fits; prior edges on `w0`, `wa`; non-crossing model fit;
data-set consistency under ΛCDM before combining; for μ–Σ the convention,
background, scale cuts and CMB lensing likelihood; stability priors in EFT
fits; source of `Omega_m` in `E_G`.

## Errors that recur
<!-- key: errors-that-recur -->

- Quoting 4.2σ (DESI DR2 + CMB + DESY5 before Dovekie; arXiv:2503.14738,
  Table 6), or "DESI alone", for evolving dark energy.
- Presenting a `Delta chi2` significance as Bayesian evidence, or the reverse.
- Reading the CPL best fit as proof of `w < −1` at high redshift.
- Saying the data favour quintessence.
- Counting three supernova compilations as independent confirmations.
- Quoting a `w0wa` significance without naming the CMB data.
- Treating a 3σ alternative-model fit to the same data as new evidence.
- Mixing `mu0`, `Sigma0` conventions (GR at 0 or 1) or `Delta DIC` signs.
- Citing the Planck PR3 Σ0 anomaly, or the low 2015 `E_G`, as current.
- Quoting the cosmological `f(R)` bound as the strongest.
- Citing a DESI DR2 full-shape or modified-gravity result: none exists.

## Related skills
<!-- key: related-skills -->

- `cosmo-supernovae`: calibration, low-z anchor, sample definitions.
- `cosmo-galaxy-clustering`, `cosmo-lyman-alpha`: BAO and full shape.
- `cosmo-cmb`: τ, `A_L`, lensing, P-ACT versus CMB-SPA.
- `cosmo-weak-lensing`, `cosmo-cmb-lss-cross-correlations`: `S8`, 3×2pt, Σ, `E_G`.
- `cosmo-peculiar-velocities`: low-redshift `f sigma8`.
- `cosmo-neutrinos-dark-matter`, `cosmo-tensions-anomalies`,
  `cosmo-distance-ladder-h0`: neutrino mass, early dark energy, `H0`.
- `cosmo-statistics-inference`, `cosmo-theory-foundations`: evidence and
  tension metrics; scalar–tensor theory.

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

Sizes, in thousands of tokens: L1 4k; open 9k; methods 11k; results 11k; surveys 4k; systematics 10k; deep/eg-statistic 8k; deep/forecasts-stage-iv 7k; deep/fr-screening 6k; deep/interacting-dark-energy 10k; deep/nonlinear-beyond-lcdm 7k; deep/wz-reconstruction 8k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-dark-energy-modified-gravity`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-dark-energy-modified-gravity/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
