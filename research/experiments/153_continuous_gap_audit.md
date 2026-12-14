# B153 — piecewise-linear continuous surface gap audit

Date: 2026-12-15. Baseline remains V20; latest published prerelease freshly verified as V21.0.0-research (2026-12-05).

## Question
Do nodally constrained contact profiles remain non-penetrating between radial surface nodes?

## Method
Re-executed the B152 axisymmetric Q4 linear-elastic contact formulation for all 12 combinations: n={8,16,32} and domain={10,30,60,120} analytical contact radii. Parameters: E=1 N/mm², nu=0.30, indenter radius=100 mm, indentation=0.01 mm. For the top boundary, evaluated the piecewise-linear interpolation of FE nodal vertical displacement against the exact quadratic obstacle at 2,001 equally spaced samples per radial element.

## Result
All 12 nodal active-set solutions converged and passed the residual/force-balance checks, but all 12 have negative interpolated gap between nodes. Maximum penetrations by mesh are:
- n=8: 1.953125e-5 mm
- n=16: 4.8828125e-6 mm
- n=32: 1.220703125e-6 mm

The penetration is located near the axis in the first few radial segments and is independent of domain size at fixed mesh for this setup. This is consistent with the interpolation mismatch between a piecewise-linear displacement trace and a curved quadratic obstacle, not evidence of cartilage contact behaviour.

Sampling stability was checked at 101, 1,001, 2,001 and 10,001 samples/segment for (n=8,L=10), (n=16,L=60), and (n=32,L=120). The reported maxima were identical at the displayed precision for all four sample densities.

## Important scope limitation
This test evaluates the piecewise-linear trace of the nodal displacement field. It does not evaluate the full isoparametric Q4 surface interpolation or a higher-order/continuous contact formulation. The next solver improvement must use consistent geometric interpolation/contact integration rather than simply adding more samples. Synthetic isotropic elasticity only; not a cartilage benchmark and not biological validation.

## Artifacts
- [B153 script](153_continuous_gap_audit.py)
- [B153 results](153_continuous_gap_results.json)

No APK, production release, or exercise animation changed. No external people contacted and no money spent.
