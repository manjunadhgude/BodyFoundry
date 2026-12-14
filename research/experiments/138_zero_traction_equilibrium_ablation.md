# B138 — controlled zero-traction equilibrium ablation

Date: 2026-12-14. Research-only. Python 3.13, NumPy 2.3.5.

## Question
B137 showed the B135 affine states were not equilibria under displacement-only constraints. This experiment asks whether a small, explicitly defined traction-free relaxation problem converges to force-balanced states and what tangent spectrum is obtained there.

## Reproducible setup
- Reuses the three synthetic B003 material parameter tuples and all five B003 deformation matrices.
- Unit cube split into six tetrahedra using the six axis permutations.
- Initial placement is the prescribed affine map X @ F.T.
- Displacement on the x=0 face is fixed; all other DOFs are free.
- No applied traction on the remaining faces (zero-traction ablation).
- Damped Newton solve; first-Piola tangent by central finite difference (dh=1e-6); residual-decrease backtracking, maximum 30 iterations.
- Python 3.13, NumPy 2.3.5. No external dataset or fitted parameter.

## Results
15/15 cases converged. All final free-DOF residual norms were below 1e-9. All 15 constrained tangent minimum eigenvalues at the converged states were positive.

| Material | State | Newton iterations | Initial residual | Final residual | Minimum tangent eigenvalue |
|---|---:|---:|---:|---:|---:|
| Active muscle | 0 | 5 | 0.0608588 | 3.56e-16 | 0.0325030 |
| Active muscle | 1 | 4 | 0.0189291 | 4.17e-15 | 0.0346230 |
| Active muscle | 2 | 4 | 0.0288243 | 6.12e-12 | 0.0335087 |
| Active muscle | 3 | 6 | 0.2646462 | 3.36e-10 | 0.0329694 |
| Active muscle | 4 | 5 | 0.0860547 | 6.85e-16 | 0.0328982 |
| Tendon/ligament | 0 | 5 | 0.2231253 | 1.22e-13 | 0.0501213 |
| Tendon/ligament | 1 | 3 | 0.0138805 | 7.98e-10 | 0.0345902 |
| Tendon/ligament | 2 | 4 | 0.0151951 | 1.69e-10 | 0.0332064 |
| Tendon/ligament | 3 | 6 | 0.5647504 | 2.46e-13 | 0.0370712 |
| Tendon/ligament | 4 | 4 | 0.1746754 | 5.21e-14 | 0.0458981 |
| Cartilage solid | 0 | 4 | 0.0602539 | 1.62e-14 | 0.0753712 |
| Cartilage solid | 1 | 4 | 0.0342750 | 5.14e-15 | 0.0841060 |
| Cartilage solid | 2 | 3 | 0.0375409 | 1.44e-10 | 0.0812011 |
| Cartilage solid | 3 | 6 | 0.7200432 | 1.07e-15 | 0.0798245 |
| Cartilage solid | 4 | 4 | 0.2929427 | 9.22e-13 | 0.0782879 |

Worst final residual: 7.98e-10. Smallest converged minimum eigenvalue: +0.0325030 (active muscle, state 0).

## Failed tests
No numerical acceptance assertion failed in this 15-case ablation. This does not mean the original B003 dead-traction solve passed; that separate load case was not reproduced here.

## Interpretation
The B135 negative modes were observed at non-equilibrium affine states. In this deliberately simplified zero-traction relaxation, the free nodes relax and all tested cases reach force balance with positive constrained tangent minima. This supports the need to evaluate stability only at converged equilibria and demonstrates that boundary/load conditions materially affect the result.

It does not isolate the original B003 dead-traction branch sensitivity, prove uniqueness, establish global stability, or validate any tissue biologically. The combined tendon/ligament law remains synthetic and cannot be interpreted as separate tissue calibration. The one-cube mesh is a controlled ablation, not the original multi-element mesh/load path.

No coefficients were tuned. No production, APK or animation changes. No external contact or expenditure.
