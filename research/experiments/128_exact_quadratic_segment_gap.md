# B128 — exact segment-gap minimum primitive

Date: 2026-12-13. Research-only; no production or exercise guidance.

## Motivation
V21 benchmark_020.py applies unilateral constraints at surface nodes, then samples the interpolated surface separately at 4,001 radial points. The research ledger correctly notes that nodal nonpenetration does not imply continuous nonpenetration.

A focused primitive was implemented for one restricted but useful case: linear interpolation of nodal displacement against a quadratic obstacle. The resulting gap is quadratic on the segment:
g(t)=(1-t)g0+t*g1+k*t*(1-t), 0<=t<=1.
Its exact minimum is at an endpoint or at the stationary point -b/(2a), if that point lies inside the segment.

## Executed tests
Python 3.11-compatible, standard-library-only source: 5 deterministic cases.
- Safe linear gap: minimum 0.1 at t=0.
- Symmetric hidden penetration despite zero endpoint gaps: -0.1 at t=0.5.
- Positive interior bulge: minimum 0 at endpoint.
- Endpoint minimum case: 0 at t=0.
- Asymmetric hidden penetration: -0.06 at t=0.4.

All 5 exact-value assertions passed at absolute tolerance 1e-12.

A separate seeded randomized cross-check evaluated 10,000 coefficient triples and compared the analytic minimum to a 1,001-point dense grid. There were 0 penetration-sign mismatches; maximum analytic-vs-grid minimum discrepancy was 1.188764773840667e-7 (the grid is an approximation and can only miss a sharper interior minimum).

## Scope and failed/limited tests
This is not a contact solver. It does not enforce the minimum inside FE equilibrium, assemble consistent contact tangents, compute multipliers/reactions, or prove complementarity/energy consistency. It only gives an exact gap check for the stated quadratic segment model. It must not be applied unchanged to curved/high-order surface interpolation or a general nonquadratic obstacle.

## Next integration gate
For V21's axisymmetric Q1 surface with a parabolic obstacle, derive the exact segment gap coefficients from the current nodal radial coordinates and vertical displacements. Add a violated-segment constraint at the analytic minimizer, re-solve equilibrium, and verify convergence of gap, reaction sign, force balance, free residual, complementarity, energy identity and positive deformation Jacobian across the archived Hertz cases. Keep dense sampling as an independent audit, not the enforcement mechanism.

## Scientific context
Areias, Sukumar & Ambrósio (2023), "Continuous gap contact formulation based on the screened Poisson equation", Computational Mechanics 72:707–723, DOI 10.1007/s00466-023-02309-8. This paper proposes a continuous approximate-distance-function field and mixed contact treatment; the present scalar segment primitive is not an implementation or reproduction of that method.
