# B161 — quadrature-point unilateral contact QP diagnostic

## Question
Does enforcing non-penetration only at selected Gauss points guarantee non-penetration everywhere along a piecewise-linear boundary trace against an exact circular obstacle?

## Model and scope
A synthetic 1D elastic-foundation chain (16 straight segments, 17 displacement DOFs) is used. The displacement trace is piecewise linear. The rigid obstacle is the exact circular sagitta with radius 100 mm and central indentation 0.01 mm. The quadratic energy uses nearest-neighbour edge stiffness 320, foundation diagonal 2, and uniform nodal load 0.010 in synthetic model units.

Unilateral constraints C u >= d are imposed at Gauss–Legendre points with Lagrange multipliers. This is a quadrature-point constrained QP diagnostic, **not an integrated mortar multiplier method**, not a Q4 continuum FE contact solve, and not a Hertz benchmark.

## Results
- q=1: minimum quadrature gap +5.20e-18 mm; dense continuous minimum -3.53388e-5 mm.
- q=2: +1.73e-18 mm; continuous minimum -1.13134e-6 mm.
- q=3: +1.73e-18 mm; continuous minimum -1.17188e-5 mm.
- q=4: -5.20e-18 mm (roundoff); continuous minimum -3.26691e-6 mm.
- q=16: -1.73e-18 mm (roundoff); continuous minimum -1.42433e-7 mm.
- q=8 failed to converge within 500 active-set iterations and is retained as a failed case.

For successful cases, stationarity infinity norm was below 1.6e-15, active multipliers were nonnegative, and active-set complementarity was below 1.4e-18. These checks apply only to the discrete point-constraint QP. Dense sampling found penetration in every successful case.

## Interpretation
The discrete QP can satisfy its sampled constraints and KKT equations while the interpolated boundary still penetrates between constraint points. Increasing quadrature order did not monotonically reduce continuous penetration (q=3 was worse than q=2 and q=4); q=8 failed in this active-set implementation. Merely increasing quadrature order is not a sufficient continuous-contact acceptance strategy.

## Reproduction
Run `python b161_contact_qp_audit.py`. Dependency: NumPy 2.3.5. The script catches and records solver failures. The continuous minimum is checked using 10,001 samples per segment, not an analytic minimizer.

## Limitations
No friction, nonlinear material law, curved FE boundary, pressure calibration, Hertz force comparison, tissue data, or independent animation review. No clinical, physiological, or exercise-safety inference is supported.
