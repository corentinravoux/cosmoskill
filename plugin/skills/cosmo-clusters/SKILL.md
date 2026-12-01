---
name: cosmo-clusters
description: Use when reviewing, planning or fact-checking galaxy-cluster cosmology — cluster counts, halo mass function, mass calibration (weak lensing, hydrostatic bias, CMB lensing), 1−b, richness–mass relation, projection effects, selection functions, cluster clustering, gas-mass fraction, splashback radius, cluster S8; eROSITA eRASS1, SPT, ACT, Planck SZ, DES redMaPPer, KiDS AMICO, HSC, XXL, Euclid Q1 clusters.
---

# Galaxy-cluster cosmology — expert reference

Snapshot 2026-10-14. Numbers carry provenance flags ([src] / [sec] / [der]);
re-verify against the cited paper before a number enters a manuscript.

## File map
<!-- key: file-map -->

| Question | Load |
|---|---|
| Current S8, Ω_m, w, 1−b from sample X; what it superseded | `references/results.md` |
| Cluster S8 spread, Planck mass bias, eRASS1 outlier, forecasts, stale claims | `references/open-questions.md` |
| Size of a systematic; what a referee asks | `references/systematics.md` |
| Mass function, mass definitions, likelihoods, lensing calibration, splashback, codes | `references/physics-and-methods.md` |
| Catalogue sizes, areas, lensing data, simulations, status | `references/surveys-and-data.md` |
| Cited paper's title, first author, year | `references/sources.tsv` |
| SZ detection, ξ–ζ and optimisation bias, completeness, purity | `deep/sz-selection-function.md` |
| X-ray selection function: build, validate | `deep/x-ray-selection-function.md` |
| Cluster clustering: measurement, model | `deep/cluster-clustering.md` |
| CMB-lensing masses: estimators, SZ removal, use in counts | `deep/cmb-cluster-lensing.md` |
| Optical projection and lensing selection-bias models | `deep/optical-selection-projection.md` |
| f_gas model, depletion and mass-calibration priors | `deep/gas-mass-fraction.md` |

## What an expert holds in mind
<!-- key: what-an-expert-holds-in-mind -->

- There is no single cluster S8: eRASS1 0.86 ± 0.01 (arXiv:2402.08458), DES Y3 0.864 ± 0.035 (arXiv:2503.13632), SPT 0.795 ± 0.029 (arXiv:2401.02075), Planck + DES shear 0.791 (arXiv:2509.02068), KiDS AMICO 0.74 ± 0.03 (arXiv:2507.14285); abstract of each.
- The eRASS1 high S8 and its growth index γ = 1.19 ± 0.21 are one feature of the data (arXiv:2410.09499, abstract); in that cosmology Planck would count 1098 clusters, not 439 (arXiv:2509.08673, abstract).
- DES Y1 clusters gave S8 = 0.65 ± 0.04, blind and wrong: lensing-model systematics (arXiv:2002.11124, abstract).
- Richness selection biases stacked lensing high by 20–60% on large scales (arXiv:2203.05416, abstract; arXiv:2002.03867).
- (1 − b) depends on its reference: 0.89 against Chandra, 0.76 against XMM, same lensing (arXiv:2402.04006). Lensing of the Planck scale gives 0.688 ± 0.072 (arXiv:1402.2670), 0.76 ± 0.05 ± 0.06 (arXiv:1502.01883) and 0.71 ± 0.10 from CMB lensing (arXiv:1904.07887); matching the Planck CMB needs 0.61 ± 0.03 (arXiv:2403.19542). Abstract of each.
- Planck clusters are now 1.6σ from the CMB (arXiv:2509.02068); the 3.7σ of 2015 was the top of a prior-dependent range (arXiv:1502.01597). Abstract of each.
- Simulated hydrostatic bias, (M_HSE − M)/M, is about −0.1 for groups to −0.2 for clusters in FLAMINGO (arXiv:2409.07849, abstract) and depends on temperature weighting (arXiv:2404.08539).
- Tinker 2008 is good to ≲ 5% at z = 0 and not universal (arXiv:0803.2706); baryons matter for eROSITA-like thresholds only (arXiv:1502.07357); the Euclid fit is sub-percent but halo-finder dependent (arXiv:2208.02174).
- Weak-lensing mass is biased: 5–10% for NFW fits (arXiv:1011.1681), −14.6% in Euclid-like conditions (arXiv:2409.02783). The SPT lensing systematic grows from 1% to 10% between z = 0.25 and 0.95 (arXiv:2310.12213). Abstract of each.
- The best-constrained amplitude is not S8: SPT has σ8(Ω_m/0.3)^0.25 = 0.805 ± 0.016 (arXiv:2401.02075, abstract).
- A Poisson count likelihood underestimates errors for Rubin- or Euclid-like samples (arXiv:2210.11093).
- No counts cosmology exists from ACT DR6 (10040 clusters, arXiv:2507.21459, abstract) or SPT-3G five-year data (7190 clusters, arXiv:2607.01175, abstract).
- Splashback radii were low for optical samples (arXiv:1601.06063), not for SZ-selected ones (arXiv:1811.06081) nor KiDS AMICO (arXiv:2602.07114).

## Systematics a referee checks
<!-- key: systematics-a-referee-checks -->

1. Mass definition, mass units and the reference of any (1 − b).
2. Lensing calibration: data, redshift range, systematic floor.
3. Lensing-mass to halo-mass relation and its baryon term.
4. Selection function, purity, contaminants.
5. Optical samples: projection model, scales, richness cut, SZ or X-ray cross-check.
6. Miscentring model.
7. Mass function, neutrinos, baryons.
8. Free mass and redshift slopes; correlated scatter.
9. Sample variance in the likelihood.
10. Blinding and post-unblinding changes.
11. Exponent of the amplitude combination; CMB reference.

## Errors that recur
<!-- key: errors-that-recur -->

- Writing "clusters prefer low σ8" without naming the sample.
- Quoting DES Y1 0.65 as a measurement (arXiv:2002.11124, abstract).
- Comparing (1 − b) values with different reference relations, or simulation b_HSE with opposite sign.
- Differencing amplitudes with exponents 0.17 (arXiv:1407.4516), 0.2 (arXiv:1812.01679), 0.25 (arXiv:2401.02075), 0.3 (arXiv:1303.5080) and the 0.5 of S8; abstract of each.
- Calling eRASS1 all-sky: it is one hemisphere, six months (arXiv:2402.08452).
- Citing ACT cluster cosmology newer than 2013 (arXiv:1301.0816).
- Treating f_gas as a growth probe (arXiv:2111.09343).
- Quoting CMB-S4 cluster yields as upcoming (arXiv:2107.10250).
- Mixing M_sun, M_sun/h and M_sun/h70 mass limits.

## Related skills
<!-- key: related-skills -->

- `cosmo-weak-lensing`: shear and redshift calibration, cosmic-shear S8.
- `cosmo-cmb-lss-cross-correlations`: tSZ and kSZ spectra, CMB lensing × galaxies.
- `cosmo-cmb`: the CMB reference of any tension.
- `cosmo-tensions-anomalies`: S8 across probes.
- `cosmo-dark-energy-modified-gravity`, `cosmo-neutrinos-dark-matter`: f(R), w, Σm_ν readings.
- `cosmo-simulations-mocks`, `cosmo-surveys-facilities`: simulations; schedules.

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

Sizes, in thousands of tokens: L1 4k; open 6k; methods 11k; results 10k; surveys 5k; systematics 12k; deep/cluster-clustering 7k; deep/cmb-cluster-lensing 9k; deep/gas-mass-fraction 10k; deep/optical-selection-projection 11k; deep/sz-selection-function 7k; deep/x-ray-selection-function 6k.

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
`python3 "${CLAUDE_SKILL_DIR}"/../*observational-cosmology/scripts/layers.py cosmo-clusters`
and read what it prints before answering. A note applies when its subject is
the question's; you need not open the section it is attached to. An
override replaces its base section for this researcher: use it, and quote
the base value beside it, both labelled. A suppressed section is left out
and named as suppressed; use it only when the question asks for that
section's own content, and then say that the layer hides it. Say which
statements come from a local layer.

End the answer with one line, `<file>` being `skill` for this file or the
name of the reference file without extension:
`[cosmoskill L<level> · <base, personal, project, or several joined by +> · cosmo-clusters/<file>#<key>]`
The key is the comment under the heading of the section used; leave `#<key>`
out if you did not read that heading. At L4, put the paper and the place
read instead: `arXiv:<id>, <abstract or section>`. For an answer from
memory, write `[cosmoskill — not cited by the skills; memory, not read]`.
<!-- cosmoskill:block:end -->
