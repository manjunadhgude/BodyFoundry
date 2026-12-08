# B022 — independent reproduction of B021 reduced drainage

Date: 2026-12-08
Branch: `research/biomechanics-validation`
Parent experiment: [B021 implementation](https://github.com/manjunadhgude/BodyFoundry/commit/a7085f2dafa0dead1c1f468b6fbcd3156c6524c8)

## Purpose and scope

Reimplemented the B021 one-dimensional, dimensionless linear confined-compression surrogate in Python using only the standard library. This is an independent-language numerical reproduction of the finite-volume/backward-Euler calculation and its truncated Fourier-series reference. It is **not** a tissue-specific cartilage model and does not validate human or bovine tissue behavior.

Executable test:
`python3 research/experiments/022_independent_reproduction.py`

## Results

| Cells | Time step | Maximum mass-balance error | Force error at t=0.01 | Pressure RMSE at t=0.01 |
|---:|---:|---:|---:|---:|
| 20 | 0.001 | 1.9984e-15 | 3.29155e-3 | 8.68086e-3 |
| 40 | 0.00025 | 2.8866e-15 | 7.99786e-4 | 2.14719e-3 |
| 80 | 0.0000625 | 1.1324e-14 | 1.98737e-4 | 5.35563e-4 |

Across all five sampled times (0.01, 0.05, 0.1, 0.5, 1.0), force error decreased monotonically with refinement. Maximum mass-balance error stayed below 1.14e-14. Both executable assertions passed: conservation threshold and monotonic force-error reduction at every sampled time.

## Interpretation

This independently checks the numerical implementation and internal reference convergence for the reduced problem. The Fourier series is the benchmark reference used by the experiment, not an independent measured dataset. The experiment therefore closes a **numerical verification** subtask only; it does not close empirical cartilage validation, contact mechanics, or any clinical/physiological acceptance gate.

## Provenance and dependencies

- B021 source and recorded run: commit `a7085f2dafa0dead1c1f468b6fbcd3156c6524c8`.
- B022 code: this branch, `research/experiments/022_independent_reproduction.py`.
- Runtime: Python 3 standard library; no external packages or data files.
- Data license: none applicable; no third-party data were downloaded or redistributed.
- Code license: repository-level license was not found in the inspected research branch paths; do not assume a license grant for reuse until the repository's licensing terms are verified.

## Failures and limitations

- No empirical tissue dataset was available to this run, so no measured force/displacement/frequency validation was possible.
- The 1-D homogeneous surrogate omits 3-D geometry, anisotropy, nonlinear solid response, biphasic/poroelastic coupling beyond this reduced diffusion form, heterogeneous cartilage layers, realistic contact, and joint boundary conditions.
- The 100-term Fourier truncation is a numerical reference approximation; no independent symbolic or external solver cross-check was performed.
- No human motion, muscle deformation, tendon/ligament constitutive behavior, animation review, or integrated joint contact was tested.
- V20 release source archive was not fetched. The GitHub connector did not expose a release-assets retrieval action in this run; do not infer APK source availability from the release page alone.

## Next empirical gate

Obtain the Dryad cartilage dataset's exact version manifest and raw CSV files, record file checksums and metadata, then formulate a parameter-identification/holdout test with measured quantities kept separate from the fitting subset. Dryad's general reuse guidance says datasets are CC0, but the DOI-specific metadata and files were not retrieved here, so this report makes no dataset-specific license or access claim.
