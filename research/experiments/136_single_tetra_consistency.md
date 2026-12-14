# B136 — single-tetra element consistency and constraint audit

Date: 2026-12-14. Research-only. Python 3.13; NumPy 2.3.5.

## Method
Reimplemented the B003 synthetic energy and first Piola stress. At B003 state 3, formed one reference tetrahedron; compared its stress-differentiated 12×12 tangent (central step 1e-6) with a direct total-element-energy Hessian (displacement step 2e-4). Tested all 24 vertex permutations for each of three material families (72 permutations). Compared the unconstrained spectrum with the three free DOFs when the x=0 face is clamped. Also compared the negative mode's direct energy curvature with its best Frobenius rank-one affine-gradient projection.

## Results
| Family | Max energy-Hessian difference | Unconstrained minimum | Face-clamped minimum |
|---|---:|---:|---:|
| Active muscle | 1.23471e-7 | -0.00695907 | +0.03046736 |
| Tendon/ligament | 4.04816e-7 | -0.04983312 | +0.06489008 |
| Cartilage solid | 3.74831e-7 | -2.32e-10 (near zero) | +0.06515130 |

- All 72 vertex permutations preserved eigenvalue spectra; worst absolute discrepancy 4.87762e-10.
- Direct energy curvature of unconstrained negative modes: muscle -0.01832049; tendon/ligament -0.14835261.
- Best rank-one Frobenius projection curvatures: muscle +2.65280; tendon/ligament +3.67815. This is diagnostic only, not an exhaustive rank-one search.
- All three face-clamped one-vertex spectra are positive.

## Interpretation and limitations
The single-element stress tangent agrees with an independently differentiated energy Hessian to <4.1e-7; vertex ordering does not explain this element's spectrum. A simple face clamp removes the negative modes in this patch. This weakens a basic element-indexing/permutation bug hypothesis and shows constraints materially affect the spectrum.

It does not isolate the multi-element B003 instability: this is one homogeneous tetrahedron, not the full mesh or its load path. The next diagnosis must compare the exact multi-element constrained Hessian with direct total-energy curvature and inspect boundary/free-DOF construction. Synthetic coefficients have no verified physical units; no biological validation is claimed.

## Reproduction
`python -m pip install numpy==2.3.5`
`python 136_single_tetra_consistency.py`
