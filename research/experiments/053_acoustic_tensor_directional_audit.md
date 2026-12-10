# B053 — Deterministic acoustic-tensor directional audit

Date: 2026-12-10 (Asia/Kolkata)
Baseline: V20; research-only analysis of B003 tendon_ligament state 3.
Prior checkpoint inspected: B052 (commit 31805d2040b09edd69e6e3546b84449ba894f46a).

## Question
Does the negative unrestricted 9x9 material-energy Hessian eigenvalue at the B003 tendon/ligament combined-load state correspond to a negative rank-one/acoustic-tensor direction?

## Method
Recovered the exact synthetic constitutive energy and parameter tuple from B052. Constructed the finite-difference Hessian with four central-difference steps (2e-4, 1e-4, 5e-5, 2e-5). For each Hessian, formed the 3x3 acoustic tensor Q_ik(n) = C_iJkL n_J n_L and scanned 30,000 deterministic Fibonacci-sphere propagation directions. The minimum eigenvalue of the symmetrized Q was retained. A separate local Nelder-Mead refinement was run from the best grid direction using SciPy 1.17.0.

Committed executable script: [053_acoustic_tensor_directional_audit.py](053_acoustic_tensor_directional_audit.py). It uses NumPy only and deterministic directions. Result data: [053_acoustic_tensor_directional_results.json](053_acoustic_tensor_directional_results.json).

## Results
NumPy 2.3.5; SciPy 1.17.0 for local refinement.

| Hessian step | Minimum sampled acoustic eigenvalue | Negative directions |
|---:|---:|---:|
| 2e-4 | 0.1567216919 | 0 / 30,000 |
| 1e-4 | 0.1567216815 | 0 / 30,000 |
| 5e-5 | 0.1567216704 | 0 / 30,000 |
| 2e-5 | 0.1567216483 | 0 / 30,000 |

The spread across step sizes is 4.36e-8. Local angular refinement converged to 0.1567155501 at direction approximately (-0.00000290, -0.27363147, -0.96183461).

## Interpretation and limits
This finite directional scan and local refinement did not find a negative acoustic eigenvalue at this one homogeneous material point. It therefore weakens the hypothesis that the B052 unrestricted-Hessian negative modes imply a rank-one instability at this specific state. It does NOT prove strong ellipticity over the continuum, across other deformation states, or for all polarizations; the angular refinement is local. It does not explain the assembled finite-element tangent's negative eigenvalues or reproduce B003-033/035/036. No mesh, boundary conditions, load continuation, contact, or human tissue data were involved.

## Acceptance
- 4 finite-difference steps: passed nonnegative sampled-direction check.
- Step sensitivity: passed (<1e-6 spread; observed 4.36e-8).
- Solver/FE diagnosis: still open.
- Biological validation: not performed.
