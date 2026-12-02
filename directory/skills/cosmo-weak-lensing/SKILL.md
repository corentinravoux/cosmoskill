---
name: cosmo-weak-lensing
description: Use when reviewing, planning or fact-checking cosmic shear, galaxy-galaxy lensing, 3x2pt or 6x2pt work - S8 values and the S8 tension, shear calibration (metacalibration, metadetection, lensfit), PSF, blending, photo-z calibration (SOM, clustering redshifts, shear ratio), intrinsic alignments (NLA, TATT), baryonic feedback, xi+/-, COSEBIs, pseudo-Cl, covariance, blinding; surveys CFHTLenS, KiDS, DES, HSC, DECADE, UNIONS, Euclid, Rubin LSST, Roman.
---

# Weak lensing — expert reference

Snapshot 2026-10-12. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Current S8 from survey X, its model, what it superseded | `references/results.md` |
| Is the S8 tension resolved; who disagrees; stale claims | `references/open-questions.md` |
| Size of a systematic; what a referee asks | `references/systematics.md` |
| Estimators, statistics, theory model, covariance, blinding, codes, conventions | `references/physics-and-methods.md` |
| Area, density, release status; Euclid, Rubin, Roman today | `references/surveys-and-data.md` |
| Title, first author, year of a cited paper | `references/sources.txt` |
| Making m and its prior: metacalibration, metadetection, image simulations | `deep/shear-calibration.md` |
| Choosing an IA model; building its priors | `deep/intrinsic-alignments.md` |
| Setting baryon scale cuts or a feedback model; emulators | `deep/baryonic-feedback.md` |
| γ_t or ΔΣ for 3×2pt: lens sample, point mass, magnification | `deep/ggl-3x2pt.md` |
| Measuring ξ±, COSEBIs, pseudo-Cℓ; ΔS8 between statistics | `deep/two-point-statistics.md` |
| Blinding shifts, unblinding tests, consistency splits | `deep/blinding-consistency.md` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- KiDS-Legacy cosmic shear: S8 = 0.815 +0.016/−0.021 (marginal mode); Hellinger distance to Planck Legacy 0.73σ in Σ8 and 0.76σ in S8 (arXiv:2503.19441) [src: Sect. 7] (the abstract attaches 0.73σ to S8); the rise from KiDS-1000 (0.759, arXiv:2007.15633) is attributed mainly to redshift calibration [src: abstract of each].
- DES Y6 cosmic shear: 0.798 +0.014/−0.015 with NLA, 0.783 +0.019/−0.015 with TATT; 2.0σ and 2.3σ in S8 from Planck + ACT DR6 + SPT-3G (arXiv:2602.10065, abstract).
- DES Y6 3×2pt: S8 = 0.789 ± 0.012, 2.6σ in S8 but 1.8σ in the full parameter space (arXiv:2601.14559, abstract). Reduced, not gone; metric-dependent.
- HSC Y3 moves from 0.769 to 0.804 +0.019/−0.018 with DESI clustering redshifts (arXiv:2511.18134) [src: abstract]; metacalibration on KiDS-1000 changes nothing (arXiv:2510.01122). Redshifts, not shapes, drove the old lows.
- CMB references differ: KiDS uses Planck alone (0.834 ± 0.016, arXiv:2503.19441) [src: Sect. 7], DES Planck + ACT + SPT (0.836 +0.012/−0.013), close centres, the DES one tighter; against Planck 2018 alone the DES Y6 3×2pt full-parameter difference is 1.0σ (arXiv:2601.14559) [src: Sect. V.2, Sect. VIII]; see also arXiv:2602.12238.
- IA model choice: 0.6σ in S8 between NLA and TATT (arXiv:2602.10065) [src: Sect. VI.1], and IA and baryon-feedback model choices move S8 by up to 1σ [src: abstract]; the bluest galaxies show no detectable alignment (arXiv:2507.11530) [src: abstract].
- Baryonic feedback strength is disputed: kSZ, X-ray, tSZ and the KiDS-Legacy P(k) favour strong suppression (arXiv:2609.09144, arXiv:2509.08365, arXiv:2506.07432); DES Y3 6×2pt favours weak (arXiv:2510.25596).
- External IA and baryon calibration moves DES Y3 to 0.832 +0.013/−0.017 (arXiv:2512.04209, abstract).
- Scale cuts saturate: all scales plus a free baryon model gain almost nothing (arXiv:2509.03582); LSST year 10 barely beats year 1 without better baryon and redshift priors (arXiv:2602.21863, forecast) [src: abstract of each].
- Mean and MAP of S8 differ through projection effects: 0.790 vs 0.801 in DES Y3 + KiDS-1000 (arXiv:2305.17173, abstract).
No Stage-IV cosmic-shear cosmology exists. Euclid DR1 lensing products: mid-2027. Rubin LSST began on 29 June 2026 [doc: https://survey-strategy.lsst.io/progress/index.html, 2026-10-26]; Roman launched 30 August 2026 [doc: https://www.nasa.gov/news-release/nasas-dark-universe-seeking-nancy-grace-roman-space-telescope-launches/, 2026-10-26].
- UNIONS-3500: first results non-tomographic, S8 = 0.831 +0.067/−0.078 (arXiv:2605.13547) [src: abstract].

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

1. Redshift calibration: two independent methods, agreement per bin.
2. Shear calibration m per bin, with blending.
3. PSF leakage; B-mode null tests in more than one statistic.
4. IA model and priors; shift of S8 under the alternative.
5. Baryons: cuts or model, prior, residual bias.
6. Covariance construction; goodness of fit.
7. Blinding level and post-unblinding changes.
8. Projection effects on the point estimate.
9. CMB data set and tension metric.
10. Magnification and non-linear bias in galaxy–galaxy lensing.

## Errors that recur
<!-- key: errors-that-recur -->

- Quoting the KiDS-1000 and DES Y3 cosmic-shear values as current: S8 = 0.759 in each, 3σ and 2.3σ from the CMB they used (arXiv:2007.15633, arXiv:2105.13543) [src: abstract of each].
- Writing that the tension is "resolved" without the DES Y6 3×2pt figure.
- Citing 0.772 as the DES Y3 cosmic-shear result; it is the optimised-scale variant, the fiducial is 0.759 (arXiv:2105.13543, abstract).
- Citing CFHTLenS tomography σ8 = 0.799 as lensing-only; it includes WMAP7, BOSS, an H0 prior (arXiv:1303.1808, abstract).
- Treating November 2026 as the Euclid lensing release; it is DR1-Foundation.
- Comparing S8 values defined with different exponents (α = 0.45 or 0.5 in arXiv:1809.09148, α = 0.58 for Σ8 in arXiv:2503.19441) [src: abstract of each], point estimates or CMB references.

## Related skills
<!-- key: related-skills -->

- `cosmo-beyond-two-point`: peaks, PDFs, third-order shear, field-level lensing.
- `cosmo-cmb-lss-cross-correlations`: CMB lensing × galaxies, kSZ, tSZ.
- `cosmo-tensions-anomalies`: S8 across all probes; tension metrics.
- `cosmo-clusters`: cluster lensing masses and cluster S8.
- `cosmo-dark-energy-modified-gravity`: Σ, μ, E_G, w0wa.
- `cosmo-statistics-inference`: covariance corrections, projection effects.
- `cosmo-simulations-mocks`, `cosmo-surveys-facilities`: simulations; instruments.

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

Sizes, in thousands of tokens: L1 4k; open 5k; methods 9k; results 8k; surveys 6k; systematics 14k; deep/baryonic-feedback 6k; deep/blinding-consistency 6k; deep/ggl-3x2pt 8k; deep/intrinsic-alignments 6k; deep/shear-calibration 8k; deep/two-point-statistics 6k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-weak-lensing`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-weak-lensing/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
