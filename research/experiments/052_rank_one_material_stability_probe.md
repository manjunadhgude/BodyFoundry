# B052 — Material-point rank-one stability probe

Date: 2026-12-10 (Asia/Kolkata)
Parent checkpoint: B051
Source model: `research/experiments/batch_003_120.py` on `research/v21-candidate`
Original constitutive coefficients and five homogeneous states copied from that source.

## Question

B051 found negative eigenvalues in the assembled FE tangent for the synthetic tendon/ligament combined-load state. Does the constitutive energy itself show negative curvature along sampled rank-one perturbations at the homogeneous material point?

## Method

Implemented the B003 scalar reference energy independently in `052_rank_one_material_stability_probe.py`. At each of three material families and five deformation states:

- estimated the unrestricted 9×9 Hessian by central mixed finite differences (step 2e-4);
- sampled 5,000 unit-vector pairs (a,n) using fixed seed 20261210;
- evaluated the second variation for rank-one perturbations D = a ⊗ n at step 1e-4;
- for tendon/ligament state 3, repeated 3,000 probes at steps 1e-3, 3e-4, 1e-4 and 3e-5.

Runtime used Python NumPy 2.3.5. The experiment is deterministic for the recorded NumPy RNG implementation/version. No SciPy or pandas required.

## Results

### Tendon/ligament combined state 3

| Diagnostic | Result |
|---|---:|
| Minimum unrestricted 9×9 Hessian eigenvalue | -0.19775719 |
| Negative unrestricted Hessian modes | 4 |
| Rank-one samples | 5,000 |
| Minimum sampled rank-one second variation | +0.16588634 |
| 1st percentile | +0.20598694 |
| Negative rank-one samples (< -1e-6) | 0 |

Step sensitivity (3,000 new deterministic probes per step):

| Finite-difference step | Minimum sampled second variation | 1st percentile | Negative samples (< -1e-5) |
|---:|---:|---:|---:|
| 1e-3 | +0.17051797 | +0.19646015 | 0 |
| 3e-4 | +0.16368473 | +0.22283138 | 0 |
| 1e-4 | +0.17015395 | +0.21013638 | 0 |
| 3e-5 | +0.16441863 | +0.20246450 | 0 |

Across all five states, all three material families, 75,000 random rank-one probes were positive. This is a sampled diagnostic, not a proof of strong ellipticity.

### Cross-family unrestricted Hessian versus sampled rank-one curvature

At state 3:

| Family | Minimum full-Hessian eigenvalue | Negative full-Hessian modes | Minimum sampled rank-one curvature |
|---|---:|---:|---:|
| Active muscle | -0.03021758 | 2 | +0.11399663 |
| Tendon/ligament | -0.19775719 | 4 | +0.16588634 |
| Cartilage solid | +0.03084191 | 0 | +0.38872069 |

## Interpretation and direction change

The unrestricted 9-dimensional Hessian and rank-one (Legendre–Hadamard) perturbations test different things. A negative unrestricted Hessian eigenvalue can correspond to a non-rank-one perturbation and does not alone establish loss of strong ellipticity. The positive finite rank-one sample therefore weakens the simplistic claim that B051's negative global tangent eigenvalue directly proves local material rank-one instability.

It does **not** clear the FE solver:
- random sampling can miss narrow negative directions;
- a homogeneous material-point test does not reproduce the mesh, constraints, dead-traction load path or assembled tangent;
- no exact acoustic-tensor minimization over the unit sphere was performed;
- no continuation or independent equilibrium solve was performed.

The next discriminating experiment should compute the smallest eigenvalue of the acoustic tensor Q(a;n) over propagation directions n for each polarization a (or directly minimize the Legendre–Hadamard quotient), then compare that material-point result with the assembled FE tangent under the same state and boundary constraints. Also verify the consistent tangent by independent energy directional derivatives.

## Reproduction

```bash
python research/experiments/052_rank_one_material_stability_probe.py > research/experiments/052_results.json
```

Dependencies: Python 3.10+, NumPy 2.3.5 (recorded execution). The code pins the RNG seed; install NumPy 2.3.5 for closest numerical reproduction.

## Limits

Synthetic coefficients only. No human tissue data, measured benchmark, anatomical geometry, contact, continuation, or exercise animation review. This is numerical material-point analysis, not clinical or biological validation.
