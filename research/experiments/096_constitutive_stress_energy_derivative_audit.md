# B096 — Independent constitutive stress/energy derivative consistency audit

Date: 2026-12-12 (Asia/Kolkata)
Baseline: V20; research-only synthetic material-point check.
Prior state inspected: B094/B095, B050–B054, B051 failure diagnostics, B003 FE source and diagnostic JSON.

## Question
Before attributing the three assembled tendon/ligament FE failures to load-path or branch instability, is the B003 analytical first-Piola stress consistent with the scalar constitutive energy from which it is intended to derive?

## Reproducible method
Reimplemented the exact B003 synthetic tendon_ligament parameter tuple (0.12, 0.05, 10, 3, 5, 0) and combined-load deformation gradient
F=[[1.08,0.07,0.01],[0.025,0.96,0.03],[0,0.02,1.02]].
The determinant is 1.0551080000000002. Independently differentiated the scalar energy W(F) by central differences to obtain all nine stress components and compared them with the analytical stress expression used in batch_003_120.py. Also compared a mixed directional second derivative of W against the directional derivative of analytical stress.

Runtime: Python scientific stack (NumPy); exact NumPy version was not captured in this execution, so version-pinned reproduction remains outstanding. No external data or source download was needed for the equations, which were transcribed from the retrieved committed B003 source.

## Results

### Energy-gradient versus analytical stress
| Central-difference step | Maximum absolute component error | Frobenius error |
|---:|---:|---:|
| 1e-4 | 5.61531456e-8 | 7.75792214e-8 |
| 1e-5 | 5.63498137e-10 | 7.75557375e-10 |
| 1e-6 | 7.42593764e-11 | 8.21816120e-11 |
| 1e-7 | 7.75543629e-10 | 1.20526907e-9 |

The error decreases to a minimum near 1e-6 and rises at 1e-7, consistent with the expected truncation/roundoff trade-off. The 1e-6 maximum component discrepancy is 7.43e-11.

### Mixed second-derivative cross-check
For fixed seeded non-axis-aligned matrices A and B, compared A : [dP(F)[B]] with the four-point mixed energy difference d²W[A,B].

| Step | A:dP[B] | Mixed d²W[A,B] | Absolute discrepancy |
|---:|---:|---:|---:|
| 2e-4 | 17.2176707604 | 17.2176714555 | 6.9504e-7 |
| 1e-4 | 17.2176710318 | 17.2176712058 | 1.7397e-7 |
| 5e-5 | 17.2176710996 | 17.2176711444 | 4.4727e-8 |
| 2e-5 | 17.2176711187 | 17.2176711972 | 7.8453e-8 |

Best discrepancy: 4.47e-8 at step 5e-5. This supports local first-stress/energy derivative consistency at this one synthetic state.

## Interpretation
This check makes a gross first-Piola stress-formula error at the selected homogeneous material point less likely. It does not validate the spatial finite-element assembly, geometric stiffness, boundary-face traction integration, global tangent symmetry, branch selection, or load continuation. In particular, it does not resolve B003-033/035/036 and cannot establish the physical correctness of the constitutive law.

The archived B051 failures remain important: mesh 5's undeformed-start solve had normalized residual 3.4554e-11 while max coordinate error was 0.400845 and energy error 0.073622. Residual-only acceptance remains unsafe.

## Acceptance and limitations
- Four energy-gradient step sizes evaluated: passed as a numerical consistency check.
- Four mixed second-derivative step sizes evaluated: passed qualitative convergence check; no hard pass threshold claimed.
- Full FE rerun, displacement/traction continuation, global tangent eigenpair tracking: not performed.
- No measured tendon/ligament data used.
- No APK, production code, or animation changed; no external contact or expenditure.

Next discriminating experiment should compare assembled FE directional energy curvature with the assembled tangent action on the same mesh and admissible perturbation, before changing constitutive parameters. This localizes assembly/tangent inconsistency separately from nonlinear branch/load-path sensitivity.
