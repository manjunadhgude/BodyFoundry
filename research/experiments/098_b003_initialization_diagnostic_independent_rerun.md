# B098 — independent rerun of B003 nonlinear initialization diagnostic

Date: 2026-12-12. Research-only; no production changes.

## Question
Do the archived B003 initialization-sensitive nonlinear FE outcomes reproduce in the current Python/NumPy/SciPy environment when the committed algorithm is independently reconstructed from the retrieved source?

## Provenance and method
Fetched and inspected:
- `research/experiments/batch_003_120.py` from `research/biomechanics-validation` (B003 solver source; includes the `diagnostic` mode before the Kelp CSV loading path).
- `batch_003_120_diagnostic.json`
- `batch_003_120.md`
- `051_b003_tendon_ligament_failure_diagnosis.md`

Reconstructed the B003 `material`, tetrahedral unit-cube mesh, reference traction integration, fixed-x=0 boundary, sparse Newton solve, central-difference tangent, Armijo line search and 100-iteration diagnostic loop in an isolated Python analysis cell. This was a faithful independent reimplementation, **not execution of the fetched source file unchanged**. The implementation included the source's inverted-element guard.

Runtime: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. pandas 2.2.3 was installed but not needed by the diagnostic path. No Kelp CSV or external tissue data were required.

## Results
All eight combinations (four mesh sizes × two initializations) completed. Four reached the manufactured affine target gates; four did not.

| n | Start | Converged | Iterations | Max coordinate error | Normalized residual | Energy error |
|---:|---|---:|---:|---:|---:|---:|
| 2 | undeformed | no | 99 | 3.2448663e-6 | 2.2028115e-7 | 6.3725486e-8 |
| 2 | near-affine | yes | 3 | 5.8107245e-11 | 2.1086618e-13 | 6.0221897e-12 |
| 3 | undeformed | yes | 11 | 6.0408109e-11 | 9.8712946e-14 | 5.5072960e-12 |
| 3 | near-affine | yes | 4 | 1.1394446e-10 | 2.1200522e-11 | 6.5583546e-12 |
| 4 | undeformed | no | 99 | 0.39906737 | 9.0064627e-3 | 0.04461352 |
| 4 | near-affine | yes | 4 | 1.0895351e-10 | 3.1245402e-15 | 4.2837817e-12 |
| 5 | undeformed | residual-converged, wrong branch | 13 | 0.40084485 | 3.4553872e-11 | 0.07362163 |
| 5 | near-affine | no | 99 | 4.7760662e-4 | 6.2986701e-6 | 8.0711853e-6 |

The independent values reproduce the archived diagnostic to the displayed precision (small residual-level differences arise from numerical assembly/solve details). In particular, mesh n=5 undeformed initialization again reaches a tiny residual while missing the manufactured coordinates by about 0.401 cube-side units and energy by 7.36%.

## Interpretation
1. The initialization sensitivity is reproducible in a second, independently reconstructed execution.
2. Residual-only convergence remains demonstrably unsafe: n=5 undeformed is the clearest false acceptance.
3. Near-affine initialization recovers the target on n=2,3,4 but not n=5 within 100 iterations.
4. This is still the same synthetic material, homogeneous target deformation and mixed fixed-displacement/dead-traction boundary setup. It is not a displacement-control versus traction-control continuation experiment, does not isolate a unique cause, and is not evidence of biological tendon/ligament instability.

## Reproducibility path
The original committed script supports a diagnostic mode before the empirical CSV section:
```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python batch_003_120.py INPUT_ROOT OUTPUT_DIR diagnostic
```
The repository script itself and stored diagnostic JSON remain the authoritative executable/reference artifacts. This checkpoint records an independent reimplementation, not a source-file execution claim.

## Next technical gate
Implement an actual incremental load-path experiment with:
- displacement-controlled boundary protocol and traction-controlled protocol defined consistently;
- load-factor history and continuation step adaptation;
- lowest constrained global tangent eigenvalue at every converged increment;
- residual, energy, force/moment balance and manufactured-coordinate error;
- branch identity and explicit rejection of residual-only false convergence.

Do not infer physical instability from the current synthetic setup. No measured tissue data, animation review, APK build or production modification. No external contact or expenditure.
