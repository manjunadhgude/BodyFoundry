# B162 — weak-gap moments and exact continuous-gap separation

## Purpose
Test whether element-local linear mortar multiplier moments alone prevent continuous penetration for a straight piecewise-linear boundary trace against an exact circular-sagitta obstacle. Then test an exact-minimum separation-cut augmentation.

## Model and dependencies
Python 3.x; NumPy 2.3.5. A 1D elastic-foundation chain has 16 segments over [-2,2] mm, diagonal foundation stiffness 2, edge stiffness 320, nodal load 0.01, obstacle radius 100 mm and indentation 0.01 mm. Two P1 multiplier moments are integrated per segment with Gauss orders 2, 3, 4 and 8.

The exact minimum on each segment is computed analytically. For trace slope m, the unconstrained stationary point for the gap is r* = -m R / sqrt(1+m²), clamped to the segment.

## Findings
Weak moments alone gave near-zero weak constraint gaps, positive multipliers, stationarity around 1.1–1.5e-15 and complementarity around 1e-19. Nevertheless, the exact continuous minimum gap was approximately -2.09792e-5 mm for every quadrature order.

Adding exact-minimum pointwise separation cuts required seven cuts for each quadrature order. The resulting minimum continuous gaps were between -7.40e-12 and -7.38e-12 mm; stationarity remained below 1.6e-15, multipliers remained positive, and complementarity remained below 5.3e-19. Each run required 13 iterations in its final active-set QP.

## Interpretation
This is a useful counterexample: enforcing only two weak P1 multiplier moments per segment is not sufficient to guarantee pointwise nonpenetration for this discrete trace/obstacle pair. Exact-gap separation cuts repair the observed violation to the 1e-10 mm stopping tolerance.

The enriched method is a hybrid cutting-plane prototype, not a completed production mortar finite-element method. The multiplier moments are element-local and the pointwise cuts supplement the weak constraints. The model is a reduced 1D elastic-foundation system, not a 2D/3D continuum FE contact benchmark. No Hertz force validation or biological tissue inference is made.

## Reproducibility
Run `python 162_weak_mortar_separation.py`. Expected dependencies: Python 3.x, NumPy 2.3.5. The script contains assertions for weak-only continuous infeasibility, cut-enriched continuous feasibility, stationarity, dual feasibility and complementarity. Full numerical values are in the adjacent JSON.

## Limitations
No measured tissue data, no independent implementation comparison, no curved finite-element surface, no friction, no dynamic contact, and no validated force/pressure field. This is numerical verification only.
