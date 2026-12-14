# B137 — equilibrium residual check for B135 negative modes

Date: 2026-12-14. Research-only. Python 3.13, NumPy 2.3.5.

## Why this test
B135 described negative eigenvalues of an assembled tangent at prescribed homogeneous affine deformation as global FE stability failures. Before assigning a stability interpretation, check whether those affine states are equilibria under the actual boundary conditions. B135 fixes all nodes on x=0 and leaves the rest free; it does not apply balancing tractions to the other free faces.

## Method
Reproduced B135's n=2 mesh (48 tetrahedra), constitutive energy and analytical first-Piola stress. Assembled the same material tangent and fixed-DOF set. For each negative minimum eigenmode, calculated the assembled internal-force residual on all free DOFs. Then independently evaluated the second difference of total mesh energy along the normalized mode at six perturbation sizes and compared it with the tangent Rayleigh curvature under the same normalization.

## Results
| Material / B135 state (0-based) | Minimum tangent eigenvalue | Free residual L2 | Direct energy curvature at h=5e-4 | Tangent Rayleigh curvature | Absolute difference |
|---|---:|---:|---:|---:|---:|
| Active muscle / 4 | -0.00910794 | 0.0786207 | -0.16836097 | -0.16836920 | 8.23e-6 |
| Tendon/ligament / 3 | -0.01108674 | 0.4656604 | -0.15811092 | -0.15812087 | 9.95e-6 |
| Tendon/ligament / 4 | -0.02594111 | 0.1579671 | -0.49380802 | -0.49382665 | 1.86e-5 |
| Cartilage solid / 4 | -0.03405659 | 0.2563934 | -0.61937335 | -0.61939750 | 2.42e-5 |

All four negative-mode cases have nonzero free-DOF internal-force residuals. The direct energy second differences converge toward the assembled tangent Rayleigh curvature as perturbation size decreases. All four programmed assertions passed; no numerical assertion failed.

## Interpretation — important correction to B135
The tested affine configurations are **not force-balanced equilibria** under B135's displacement-only boundary condition. Therefore, their negative Hessian directions are valid negative curvature at those nonstationary states, but they are not by themselves evidence of an unstable equilibrium or a failed tissue material. B135's phrase “global FE stability failure” was too strong; reinterpret those observations as non-equilibrium tangent indefiniteness.

This does not prove the constitutive law is stable at equilibrium, nor does it rule out assembly, boundary, dead-traction, contact or nonlinear branch problems in the original B003 solve. B098's dead-traction nonlinear solve remains the relevant equilibrium test and shows initialization/branch sensitivity. The next valid test must compare tangent eigenmodes only at converged, force-balanced states and report residual norms alongside eigenvalues.

No material parameters were changed. No biological data, tissue accuracy or clinical conclusions are involved. No production, APK or animation changes.
