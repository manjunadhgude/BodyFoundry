# B031 — Independent time-step and grid-refinement audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent observed: 8ed489dc12ce9322a75009ffc2505a6e0829b472
Scope: inspect B030, B029 and B022; run a new numerical experiment that separates temporal from spatial refinement. No production changes.

## New issue found in B022 reporting

The B022 variable named `force_error` is actually the absolute difference between numerical and analytical **mean pressure** (`abs(mean_p-exact_mean)`). It is not a force error. The B022 script also computes a cell-pressure RMSE. This report preserves the original results but corrects the interpretation; no force quantity was calculated by that code.

## New experiment

Added `031_refinement_axis_audit.py`, standard-library Python. It independently varies time step at fixed grid (40 cells) and grid resolution at fixed time step (0.00025), comparing cell pressure against the same 500-term analytical Fourier reference at t=0.1.

### Results

Temporal refinement, n=40:

| dt | Pressure RMSE |
|---:|---:|
| 0.002 | 0.0018115799158 |
| 0.001 | 0.0009829979911 |
| 0.0005 | 0.0005690039150 |
| 0.00025 | 0.0003636372618 |
| 0.000125 | 0.0002626999782 |

Spatial refinement, dt=0.00025:

| Cells | Pressure RMSE |
|---:|---:|
| 20 | 0.0008553274125 |
| 40 | 0.0003636372618 |
| 80 | 0.0002459069224 |
| 160 | 0.0002176871309 |

Both sweeps are strictly decreasing and the executable assertions passed.

## Interpretation and limitations

This is a better numerical verification than the prior coupled refinement sweep because time and space resolution are varied independently. It is still a dimensionless 1-D drainage surrogate compared with its analytical reference. It is not a validation against cartilage measurements, and it says nothing about cartilage contact mechanics or clinical accuracy.

The B022 label correction matters: report pressure error/RMSE, not force error. No tendon, ligament, muscle, motion-animation, or contact empirical dataset was downloaded in this run.

## Repository/release inspection

Fetched and inspected B030 full IntelliRehabDS audit, B029 Dryad/release access audit, B022 source, and research branch README. B030 documents the 2,589-recording IntelliRehabDS corpus and the failed 199 MB archive retrieval. B029's last API verification recorded V21.0.0-research as newest, with V20.0.0-development previous. A fresh releases API response could not be independently retrieved in this run; do not treat B029's observation as a new release check.

The V21 source archive remains listed in B029 but its binary contents remain uninspected. No APK or production release changed. No external people contacted; no money spent.

## Reproduction

```bash
python3 research/experiments/031_refinement_axis_audit.py
```
No third-party dependencies.
