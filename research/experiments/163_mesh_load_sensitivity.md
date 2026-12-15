# B163 — mesh/load sensitivity and active-set failure audit

## Purpose
Extend B162's exact-gap separation-cut prototype across mesh resolution, indentation and uniform nodal load. This is a synthetic 1-D elastic-foundation chain, not a continuum FE model, Hertz benchmark, or tissue model.

## Reproducibility
- Python 3.13.5; NumPy 2.3.5.
- Four-point Gauss integration for two element-local P1 weak moments.
- Run: `python 163_mesh_load_sensitivity.py`.
- Matrix: 4 segment counts × 3 indentations × 3 loads = 36 attempted cases.

## Results
30/36 cases completed. Six failed:
- 16 segments, indentation 0.02 mm, load 0.005: singular KKT matrix.
- 16 segments, indentation 0.02 mm, load 0.01: active-set iteration limit.
- 32 segments, indentation 0.01 mm, load 0.01: active-set iteration limit.
- 64 segments, indentation 0.005 mm, load 0.005: active-set iteration limit.
- 64 segments, indentation 0.02 mm, load 0.005: active-set iteration limit.
- 64 segments, indentation 0.02 mm, load 0.02: active-set iteration limit.

All 30 completed cases passed the coded continuous-gap tolerance, stationarity, dual-feasibility, complementarity and nonnegative-reaction checks. The full-matrix completion and no-failure gates failed.

## Interpretation
Mesh/load variation exposed robustness problems not visible in B162's single operating point. The observed failure modes are a singular active-set KKT matrix and iteration-limit exhaustion. Rank-aware constraint management and more robust active-set transitions are required before trusting the method's mesh/load envelope.

## Scope
No analytical Hertz force comparison is made. Reaction sums are model-specific and not physiological forces. No experimental tissue data or independent implementation was used. No biological, clinical or exercise-safety claims follow. Full per-case results and failures are preserved in the executable script's JSON output.
