# B150 — fixed-mesh domain-extent confound correction

Date: 2026-12-14. Research-only; no production changes.

## Why this follow-up was necessary
B149 described the 3.335% finest-mesh error at extent=30 contact radii as a possible fixed-configuration error floor and suggested domain truncation as one hypothesis. The earlier B070 audit had already inspected domain-extent profiles, but B149 did not bring the same-mesh comparison into its conclusion. This checkpoint explicitly corrects that interpretation.

## Source and method
Input: archived V21 candidate `research/experiments/benchmark_020_results.json` and the matching profile set `benchmark_020_profiles.json` (profile blob SHA `6a170623ef124ddc1a04a368ed904f72bafe8753`). Solver mapping is from `benchmark_020.py`: Hertz half-space, E=1 N/mm², nu=.30, R=100 mm, indentation=.01 mm. Compare archived top-surface nodal reaction sums with the analytical half-space force. The fixed-mesh n=16 domain triplet is extent 10, 30 and 60 contact radii. The extent=120 result uses n=32 and is reported separately, not as part of the controlled comparison.

## Recomputed results
For n=16:
- extent=10: computed force 0.0161913959469021 N; error 10.50627734%.
- extent=30: computed force 0.015149461695774871 N; error 3.39507607%.
- extent=60: computed force 0.014908581466172837 N; error 1.75106851%.
- analytic reference: 0.01465201465201465 N.

At fixed n=16, increasing domain extent from 10 to 60 radii reduces absolute force error by 83.3331%; from 30 to 60 radii it reduces error by 48.4233%. The n=32, extent=120 case has 0.90609775% error, but both mesh and domain differ, so it cannot isolate either variable.

Four deterministic assertions passed: same-mesh triplet identified, errors decrease monotonically across the three extents, extent=60 error is below 2%, and the extent=120 case is explicitly flagged as a different mesh.

## Interpretation and correction
The archived data show a strong finite-domain sensitivity at fixed n=16. Therefore B149's phrase "significant fixed-configuration error floor" is too strong if read as an intrinsic mesh error floor. The 3.335% value is specific to n=32 at extent=30; a larger domain is associated with substantially smaller force error in the archived cases. This does not prove the residual at extent=60 or 120 is purely discretization error: the archive lacks a full factorial n × extent grid at matched settings and no new solver runs were performed.

The correct next contact study is a crossed mesh/domain matrix (at least n=8,16,32 × extents 10,30,60,120) with identical material, contact and boundary conditions, followed by continuous-gap and force checks. If the solver is rerun, record element/node counts, active-set iterations, force error, pressure profile error, free residual, complementarity and sampled inter-node penetration for every cell.

## Scope and limits
This is a deterministic re-analysis of stored synthetic V21 output, not a solver execution, empirical tissue benchmark, cartilage validation or physiological contact claim. It does not change V21's 16/16 continuous-gap failure status. No APK/source archive was downloaded or built, no tissue data or animation was modified, and no production release changed.

## Reproduction
The arithmetic and assertions are recorded in `150_fixed_mesh_domain_extent_correction_results.json`. Source archived data and method are in the repository files named above.
