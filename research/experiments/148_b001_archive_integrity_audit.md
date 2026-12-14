# B148 — B001 compact archive integrity and evidence-class audit

Date: 2026-12-14 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: `458c16612714fc52514d1d14200c354bb1d105da`

## Fresh release check
The official Releases API was queried during this run. The newest returned release is `v21.0.0-research`, published 2026-12-05 and marked prerelease; the next is `v20.0.0-development`, also prerelease. V21 release notes say its 16 synthetic contact configurations all fail the continuous-gap gate. V20 is the requested baseline, not the latest release. The V20 release notes expose important pre-existing work: 2,989/3,000 supported muscle–tendon equilibrium states, 30 volume-invariance checks, seven homogeneous tissue specimen models, 329 cases, 52 source-recorded rehabilitation motion samples and 25 source-annotated incorrect samples. Those labels belong to the original source annotators, not reviewers of BodyFoundry's derived playback.

## Historical records inspected
Read the current research ledger, B147 correction, BATCH_METHODOLOGY.md, batch_001_120.md, all four B001 compact case JSON files and batch_001_120_results.json from the research branch.

## New execution: archive-level consistency audit
All 120 archived B001 case records were parsed in an isolated JavaScript runtime. This is the same deterministic set of assertions implemented in the committed Python CLI script. It is an archive-integrity audit, not a rerun of the original Python/NumPy/SciPy model or data fitting.

Results:
- 120 records and 120 unique IDs.
- 61 numerical records classified `pass`; 59 empirical records classified `evaluated`.
- 60 cartilage coupled solid-fluid numerical records; all 60 are marked pass.
- 59 empirical records across tendon flexor (13), tendon extensor (5), muscle subject holdout (33), and ligament donor holdout (8); all remain `evaluated`, never promoted to numerical pass.
- Maximum archived normalized cartilage pressure discrepancy: 0.004309215322223836.
- Maximum archived normalized mass-balance residual: 5.218603327250548e-13.
- Nine archive-level assertions passed.

The family totals exactly reconcile to 120. The summary counts match the four compact case files.

## Interpretation / correction
This independently verifies internal consistency of the committed B001 compact records, not that the underlying solvers or model fits can be reproduced. It does not verify the recorded source SHA-256 values because the source files are absent from the inspected directory and were not downloaded. The 59 empirical records are retrospective evaluations on previously explored cohorts; their status remains evaluated, not validated or passed.

The V20 release notes also disclose pre-existing incorrect-form rehabilitation motion: 52 source-recorded samples, including 25 annotated incorrect by original independent annotators. This is distinct from the V21 release statement that no independently reviewed gym-form animations were added. Source labels do not constitute review of BodyFoundry's rendered animations or loaded gym technique.

## Checks
1. 120 records.
2. 120 unique B001 IDs.
3. IDs conform to B001 numbering.
4. Status counts match summary JSON.
5. 60 cartilage records.
6. All cartilage numerical cases marked pass.
7. 59 empirical records.
8. All empirical cases remain evaluated.
9. Family counts sum to 120.

## Limits
- No B001 model or fitting code was rerun.
- No source workbook/CSV was acquired or rehashed.
- No new biological evidence or independent animation review.
- No V20/V21 binary source archive was extracted.
- No production APK, release or animation changed; no external contact or expenditure.

## Reproduction
Run the committed script with the four compact case JSON files and summary JSON as positional arguments. It uses Python standard library only and exits nonzero if any assertion fails.
