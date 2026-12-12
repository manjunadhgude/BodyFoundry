# B095 — Independent rerun of B053 acoustic-direction screen

Date: 2026-12-12 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Baseline: V20; research-only. No production files changed.

## Prior-state inspection

Re-read the B094 report and ledger, the B050 audit, B051 failure diagnosis, B053 executable script/results, and B054 direct energy-curvature cross-check. The official Releases API was queried again: V21.0.0-research (published 2026-12-05, prerelease) remains the newest returned release; V20.0.0-development remains the requested baseline. V21's release notes state that all 16 synthetic continuous-gap configurations fail; no production readiness is implied.

The research branch head before this checkpoint was `1d6bed60a92b9b648ba3bbc759bd99d6f63c6a64`. The B094 report and ledger were retrievable. B050 establishes that the 360 records are heterogeneous: 232 numerical passes, 3 numerical failures, and 125 empirical evaluations, not a biological accuracy percentage. In particular, the B003 tendon/ligament cases B003-033, B003-035 and B003-036 remain synthetic FE failures; B051 documents initialization/path dependence and residual-only false acceptance.

## New execution

Independently reran the already committed `053_acoustic_tensor_directional_audit.py` from the research branch using Python 3.12 runtime and NumPy 2.3.5. The script is NumPy-only. It reconstructs the B003 synthetic tendon/ligament state-3 constitutive energy, computes a central finite-difference 9x9 Hessian at four steps, then scans 30,000 deterministic Fibonacci-sphere propagation directions for the minimum eigenvalue of the 3x3 acoustic tensor.

### Results

| Hessian step | Minimum sampled acoustic eigenvalue | Negative directions / 30,000 | Minimum unrestricted Hessian eigenvalue |
|---:|---:|---:|---:|
| 2e-4 | 0.15672169191799604 | 0 | -0.1977571923871186 |
| 1e-4 | 0.15672168146373610 | 0 | -0.19775753472053015 |
| 5e-5 | 0.15672167044009022 | 0 | -0.19775763812560230 |
| 2e-5 | 0.15672164828380053 | 0 | -0.19775762009330883 |

Minimum-eigenvalue spread across finite-difference steps: 4.36341955e-8. Runtime: 5.972 s. The two numerical assertions in the script passed: no negative sampled acoustic directions at all four steps, and step spread below 1e-6.

## Interpretation

The independent rerun reproduces B053's numerical screen. It confirms that a negative eigenvalue of the unrestricted 9x9 Hessian (approximately -0.19776) coexists with positive acoustic eigenvalues on this finite 30,000-direction grid at this one synthetic material point. This is a useful warning against diagnosing rank-one instability from the unrestricted Hessian alone.

It does **not** prove strong ellipticity over the continuum, over other states, or in the assembled finite-element problem. It does not resolve B003-033/035/036, establish correct FE tangent assembly, test boundary/load continuation, or validate a real tendon or ligament. No measured tissue data were involved.

## Newly exposed historical evidence and correction

B050–B054 are substantive prior work that must not be lost behind the later B087–B094 acquisition notes. The earlier batches include retrospective empirical analyses:
- Kelp muscle ultrasound cohort: 33 subject folds / 255 records; B001 reports condition-model thickness-change mean fold MAE 5.581 percentage points versus 9.853 for a fixed radial proxy. This is ultrasound-conditioned thickness prediction, not whole-muscle 3D deformation.
- Fontanella tendon force-relaxation cohort: 18 within-series holdouts; this is retrospective same-cohort evidence, not new-subject force–elongation validation.
- Ashton ligament data: 8 donor folds / 32 measurements; descriptive property prediction, not a force–strain constitutive or joint-level validation.
- Achilles bilateral holdout: 24 evaluations; reported subject MAE 1.763 mm versus 4.192 mm population-side baseline, still retrospective cohort evidence.
- B002 squat classifier: conservative nested threshold accepted 5 correct and 0 incorrect while withholding 186/191 examples; selective coverage is extremely low and does not review rendered animations.
- B003 coupled Biot numerical cases pass stated residual/energy gates but have maximum reference-field relative L2 errors 0.1096 (pressure) and 0.2131 (displacement); conservation is not field accuracy.

These figures are prior archived outcomes inspected here, not rerun in B095. Their raw input files were not present in the inspected experiment directory and their source hashes/licences need renewed verification before a clean rerun.

## Execution limitations

- No external biological source files were acquired.
- No B003 FE solver rerun or load continuation was performed.
- No cartilage experimental fit/contact-pressure comparison was performed.
- No rendered gym animation was independently reviewed.
- No APK/source archive downloaded or built; no production change.
- No external contact or expenditure.

All six acceptance gates remain open. This checkpoint adds one independent numerical reproduction, not a biological validation claim.
