# B050 — Audit of pre-existing 360-case tissue research batches

Date: 2026-12-10 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent: `5b785e415530c0b94d3548c2fe03d96dd4a1b93b`

## Why this checkpoint exists

The B049 ledger described the six workstreams mainly as blocked on raw data acquisition. A fresh audit of the published V21 candidate's research/experiments directory found three substantial pre-existing batch experiments (B001–B003) that were not summarized in the active research ledger. This is a provenance/status correction, not a claim that their underlying experiments were newly run today.

## Fresh release check

Queried the official GitHub Releases API. V21.0.0-research is still the newest returned published release, published 2026-12-05, and is explicitly a prerelease. It targets `research/v21-candidate`. Its source ZIP is listed at 220,406,092 bytes with release-asset digest SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`. V20.0.0-development is also a prerelease and remains the requested baseline. The API provides metadata and download URL; this run did not retrieve/extract the binary ZIP.

## Newly surfaced prior work (not new reruns)

Read:
- `research/experiments/BATCH_METHODOLOGY.md`
- `batch_001_120.md` and `batch_001_120_results.json`
- `batch_002_120_results.json`
- `batch_003_120_results.json`
- B001 registry, source hash manifest and executable script.

Across the three batch summaries: 360 case records total; 232 numerical cases marked pass; 3 numerical cases marked fail; 125 empirical cases marked evaluated (not pass); zero execution errors reported in B001, while B002/B003 summaries do not establish a combined zero-error count. These are heterogeneous cases, not 360 independent studies or a biological accuracy percentage.

### Tissue evidence already present

**B001 (120 cases):**
- Cartilage: 60 one-dimensional linear confined solid-fluid numerical verification cases; worst normalized mean-pressure discrepancy falls from 0.00430922 (16 cells) to 0.00006094 (128 cells); worst normalized mass-balance residual 5.22e-13. This is not 3D biphasic tissue validation.
- Tendon: 18 retrospective within-series force-relaxation holdouts from Fontanella et al. DOI 10.25430/researchdata.cab.unipd.it.00001897. Stretched/double exponential MAE ranges are reported, but the same cohort had prior exposure and no force-elongation or new-subject validation.
- Muscle: 33 subject folds, 255 records, Kelp et al. DOI 10.6084/m9.figshare.23164502 v1. Measured fascicle change predicts measured thickness change; the condition model mean fold MAE is 5.581 percentage points vs 9.853 for the fixed radial proxy. Not whole-muscle 3D deformation or prediction without ultrasound input.
- Ligament: 8 donor folds, 32 measurements, Ashton dataset DOI 10.7910/DVN/XUTODT v3.1. Class median area baseline outperforms or is comparable to more complex length/class ridge depending on target; no force-strain constitutive or joint-level validation.

B001 registry records source SHA-256:
- padua-tendon.xlsx: `55e367b6fc3f204b03a6f749ffcfe3495a1c0a765e71005fc0ddfa42f1e680c3`
- kelp-isometric.csv: `4fdf5f69fc8bdafe829e71d722dc43a52d045b299a415eeed5b6536475a8ee8d`
- ashton-ligaments.xlsx: `a59f9cd203029f4cd62e18e91d6deb3b5126f5d704e5958ab0e3fe6247d05def`

The actual input files are not in the inspected experiments directory; these hashes are recorded provenance fingerprints, not hashes independently recalculated in this run. Dataset license/access metadata still needs a source-by-source audit before redistribution.

**B002 (120 cases):**
- 30 active-muscle, cartilage-solid, and tendon/ligament constitutive numerical invariance checks passed.
- 24 Achilles bilateral holdout evaluations: opposite-side prediction mean subject MAE 1.763 mm vs population-side mean 4.192 mm; these are empirical descriptive results, not clinical force validation.
- 9 nested squat classification evaluations over 130 correct and 61 incorrect labels. Conservative nested threshold accepted 5 correct and 0 incorrect, while withholding 186/191 examples. This is a selective classifier trade-off on the source cohort, not independent review of rendered BodyFoundry animations.

**B003 (120 cases):**
- 20 active muscle and 20 cartilage-solid numerical cases passed.
- 27 coupled Biot numerical cases passed their stated residual/energy gates, but max nodal pressure and displacement relative L2 errors against their chosen reference were 0.1096 and 0.2131; max net outflow error 0.01589. Passing conservation gates does not mean field accuracy is high.
- 20 tendon/ligament numerical cases: 17 pass, 3 fail. Worst coordinate error 0.4008, force error 0.8895, normalized free residual 0.00592, energy error 0.07362. The three failures must remain visible and require case-level triage.
- 33 muscle subject folds, 255 records, report three measured output channels (thickness, fascicle length, pennation) and retrospective model errors. These reuse the previously explored Kelp cohort and are not independent replication.

## New computations performed in this audit

Parsed the three compact result JSON summaries and calculated aggregate counts:
- Total cases: 360.
- Numerical pass: 232.
- Numerical fail: 3.
- Empirical evaluated: 125.

Checked arithmetic consistency of each batch total (120 each) and status totals (B001 61+59, B002 87+33, B003 84+3+33). All three sum to 120. This is a metadata consistency audit, not a rerun of solver scripts or data fits.

## Direction change

The next work should not start by designing more synthetic tissue models or rediscovering already-used datasets. It should:
1. Recover and hash the exact B001 input files, licenses and download versions; rerun the empirical fits in a clean environment with source hashes enforced.
2. Triage the three B003 tendon/ligament numerical failures by case ID and inspect whether the large residual/energy errors are solver convergence, geometry, or constitutive tangent defects.
3. Treat B003's coupled Biot field errors as a separate accuracy failure despite conservation gates.
4. Keep the animation gate open: B002 source labels and selective classification do not constitute independent expert review of the actual rendered animations.
5. Continue V21 contact continuous-gap work independently; this audit does not map UI case IDs.

## Limits

No source archive or raw biological dataset was downloaded in this run. No B001/B002/B003 solver or empirical script was rerun. No human or independent expert animation review occurred. No clinical accuracy claim, injury prediction, or exercise guidance is supported. No production APK/release changed and no external person was contacted.
