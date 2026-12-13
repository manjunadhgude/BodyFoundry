# B135 — assembled FE Hessian versus local acoustic stability

Date: 2026-12-14. Research-only.

## Prior-state and release inspection
Re-read B134 source/report/results and the research ledger, including B050 and the original B003 implementation. Fresh official Releases API query confirms V21.0.0-research (published 2026-12-05) remains the newest returned release and is a prerelease; V20.0.0-development remains the requested baseline. V21 source ZIP is listed at 220,406,092 bytes with GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. Binary archive was not downloaded or locally hashed.

## Experiment
Reproduced B003's `affine_stability` method independently from its published script:
- three synthetic material families;
- five original B003 deformation states;
- four tetrahedral mesh resolutions (n=2,3,4,5);
- central finite difference of analytical first Piola stress with h=1e-6;
- assembled global tangent using the same tetrahedral gradient contraction and x=0 displacement constraint;
- minimum global eigenvalue and count below -1e-8;
- local acoustic minimum separately scanned over 2,048 deterministic Fibonacci-sphere directions at each family/state.
Python 3.13, NumPy 2.3.5.

## Results
- 60 assembled FE cases executed.
- 16/60 cases contain at least one negative global tangent eigenvalue.
- Negative cases are restricted to B003 states 3 and 4:
  - active_muscle: 4 cases, state 4, one negative mode at each mesh.
  - tendon_ligament: 8 cases, states 3 and 4; state 3 has 1,1,2,3 negative modes across n=2..5; state 4 has one at each mesh.
  - cartilage_solid: 4 cases, state 4; negative counts 1,1,2,2.
- Worst global minimum: cartilage_solid, state 4, n=2: -0.03405659094.
- Tendon_ligament state 3 n=2: -0.01108673620.
- Active_muscle state 4 n=2: -0.00910794060.
- For those same deformation states, minimum sampled local acoustic eigenvalues across 2,048 directions remain positive: state 3: muscle 0.1128609, tendon/ligament 0.1567405, cartilage 0.3876603; state 4: muscle 0.1207751, tendon/ligament 0.1701052, cartilage 0.4203600.
- Major symmetry discrepancy of assembled symmetric matrix is identically zero by construction; this is not an independent symmetry test.
- Direct second difference of total strain energy along the computed n=2 negative eigenmodes confirms negative curvature: tendon/ligament state 3 -0.1580811; cartilage state 4 -0.6193009; active muscle state 4 -0.1683363 (displacement perturbation normalized to max component 1).

## Interpretation
This is the first direct, reproducible comparison explaining why B134's local sampled acoustic scan did not close the B003 assembled FE stability gate. Positive Legendre-Hadamard/acoustic checks on rank-one directions do not guarantee positive curvature for every admissible multi-node displacement perturbation. The negative modes are global FE perturbations, not single rank-one plane waves. They may reflect non-quasiconvex energy, boundary/mesh formulation, or an assembly issue; this experiment does not yet isolate which. It is not sufficient to claim a material model is unstable in vivo.

The exact B003 state matrices are used; B134's four states were not identical to B003's five states, so the earlier scan did not cover all of these cases.

## Reproduction
`python -m pip install numpy==2.3.5`
`python 135_assembled_vs_acoustic_stability.py`

No production, APK, animation or parameter changes. No external contact or expenditure.
