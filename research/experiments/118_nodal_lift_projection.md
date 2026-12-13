# B118 — continuous-gap-feasible nodal lift projection

Date: 2026-12-13. Research-only; no production changes.

## Inputs and provenance
Fetched V21 candidate commit `9e6acaf2b15e9212b7a76b76abbed70a35d7f908`:
- `benchmark_020_profiles.json` blob `6a170623ef124ddc1a04a368ed904f72bafe8753`
- `benchmark_020_results.json` blob `133dce24793b8b7b2d1cafb75ec6e35b51b82473`
- Existing solver `benchmark_020.py` uses Q1 axisymmetric elements and nodal unilateral contact; its top boundary displacement is linearly interpolated between radial nodes.

Prior B117's "minimum local lift" was a scalar maximum-gap amount, not a continuous FE correction field. Lifting a single interior point is not representable by the existing Q1 top-edge interpolation without adding a degree of freedom or a constraint. A curved obstacle description alone also does not change the linear interpolation of the deformable boundary.

## New executable experiment
Added `b118_nodal_lift_projection.py`. For each of the 16 archived top-boundary profiles, it:
1. analytically evaluates the maximum gap on every linear segment (endpoints plus the stationary point);
2. finds the globally worst interval;
3. raises both endpoint nodal displacements by that exact violation;
4. repeats until every interval satisfies the continuous-gap tolerance (1e-12 mm).

This is a monotone geometry-only projection on the archived profile, not an FE solver modification. It preserves piecewise-linear continuity but changes the displacement field and therefore would change strain, stress, reactions and energy if accepted as a new equilibrium.

## Executed results
The same algorithm was executed against all 16 fetched archived profiles:
- 16/16 reached the 1e-12 mm continuous-gap tolerance.
- Maximum initial gap: 7.8125e-5 mm.
- Maximum final gap: 1.734723475976807e-18 mm (floating-point roundoff).
- Maximum individual nodal lift: 1.220703125e-4 mm (case 0).
- Iterations: 4 (case 0), 6 (case 1), 10 (most 16-node cases), 20 (65-node cases).
- The largest nodal lift exceeds the initial maximum gap because neighbouring intervals can become newly violating; the algorithm rechecks the entire profile after every pair lift.

All 16 cases terminated; no iteration-limit failure. The archived force-relative errors are carried through unchanged as provenance, not recalculated post-correction forces.

## Interpretation and failure boundary
This demonstrates that a continuous piecewise-linear boundary can be made geometrically gap-feasible using nodal corrections without adding midside nodes. It does NOT establish a mechanically admissible correction or solve the V21 acceptance failure. The procedure has no stiffness weighting and is not proven minimum-energy or minimum-norm. It does not rerun the FE solver and cannot claim:
- force balance or reaction-force accuracy after lifting;
- strain-energy/work consistency;
- contact complementarity or active-set convergence;
- acceptable deformation Jacobian after correction;
- cartilage mechanics or experimental validity.

## Reproduction
Use the exact V21 profile/result files above:
```bash
python b118_nodal_lift_projection.py benchmark_020_profiles.json benchmark_020_results.json b118_results.json
```
Standard library only. Input archives remain the V21 synthetic benchmark artifacts; no biological data or external package was downloaded.

## Next valid solver experiment
The correction must be introduced as a constrained FE solve, not applied after solving. A defensible next variant is a cutting-plane/contact constraint at the exact stationary point of each active linear segment, with the constraint row assembled from the segment's Q1 shape weights and the active set iterated as the maximizing location changes. Re-equilibrate all 16 cases and re-evaluate gap, reactions, free residual, energy identity, complementarity, Jacobian and force error against unchanged gates. If this cannot be implemented without changing the source FE formulation, report the blocker rather than calling a post-process a solver fix.

No measured cartilage validation, APK build, animation review, production release or clinical claim.
