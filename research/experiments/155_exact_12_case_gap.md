# B155 — exact 12-case straight-Q4-edge gap audit

Date: 2026-12-15

## Question
Do the B153 sampled between-node penetration maxima persist when the exact minimum of each straight Q4 top-boundary edge is calculated?

## Method
Re-executed the axisymmetric Q4 linear-elastic nodal-contact solver for the full crossed matrix: mesh resolutions 8, 16 and 32 elements per contact radius; domains 10, 30, 60 and 120 contact radii. Fixed E=1 N/mm², nu=0.30, indenter radius=100 mm and indentation=0.01 mm.

For each top boundary edge, Q4 edge interpolation reduces to linear displacement interpolation. Against the parabolic obstacle, the gap is a convex quadratic. Its stationary point is calculated analytically and clamped to the edge endpoints. Each exact edge minimum was compared with 2,001-point sampling.

## Results

| Mesh | Exact maximum penetration (mm) | Worst radius (mm) |
|---:|---:|---:|
| 8 | 1.95312500000009e-5 | 0.0625 |
| 16 | 4.88281250000109e-6 | 0.40625 |
| 32 | 1.22070312500106e-6 | 0.328125 |

All 12 configurations reproduce positive between-node penetration. At fixed mesh, the maximum is invariant across the four domain extents. Refining the mesh by 2x reduces the maximum penetration by 4x.

The largest exact-versus-dense-sampled minimum discrepancy across all cases was 4.5062e-19 mm (floating-point roundoff). Force error ranged from 0.90609775% (mesh 32, domain 120) to 10.80377168% (mesh 8, domain 10). Maximum free-DOF residual was below 9.22e-15 N; maximum global force imbalance was below 3.88e-13 N. Complementarity residual was zero at reported precision for active constrained nodes. All eight acceptance assertions passed.

## Comparison with B153
The exact penetration maxima reproduce the previously reported B153 values (1.953125e-5, 4.8828125e-6 and 1.220703125e-6 mm) to floating-point precision. Thus B153's sampled maxima happened to locate the exact minima for these configurations; B155 removes sampling dependence and supplies the exact worst-edge coordinate.

## Limitations
Synthetic homogeneous isotropic small-strain linear-elastic contact only. Exactness applies to a straight Q4 boundary edge with linear edge displacement interpolation and a parabolic rigid obstacle. It does not establish validity for curved boundaries, higher-order elements, continuous contact integration, cartilage biphasic mechanics or physiological tissue. This is a standalone reproduction of the documented solver formulation, not a local rebuild of the full Android source archive.

## Reproduction
```bash
python -m pip install numpy scipy
python 155_exact_12_case_gap.py
```
The script writes the JSON results and asserts all eight acceptance checks.
