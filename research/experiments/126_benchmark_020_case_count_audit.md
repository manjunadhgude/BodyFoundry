# B126 — V21 benchmark_020 experiment-count metadata audit

Date: 2026-12-13. Research-only; no production, APK or animation changes.

## Prior state inspected
- Retrieved the live research ledger through B125 from `research/biomechanics-validation`.
- Retrieved B125 source-access reconciliation.
- Retrieved the complete V21 candidate `research/experiments/benchmark_020.py` (blob SHA `286194ac2ed6ca8e9ff81be3746b799447ca8309`).
- Confirmed the only matching research branch returned by GitHub branch search is `research/biomechanics-validation`.
- Rechecked the official releases page/API route. Browser access to both the Releases page and REST URL failed in this run; therefore no newer-release claim is made. B125 remains the last successful release verification (V21 prerelease, V20 requested baseline).

## New reproducibility finding
Static control-flow/count audit of the retrieved benchmark source:

### Compression matrix
The loops enumerate:
- 2 formulations: standard and B-bar
- 3 Poisson ratios: 0.30, 0.45, 0.49
- 2 meshes: (3,3), (9,7)
- 2 boundary conditions: unconfined and confined

Expected compression cases = 2 × 3 × 2 × 2 = **24**.

### Hertz/contact matrix
The source appends:
- 4 contact-radius mesh refinements
- 2 domain-extent comparisons
- 1 alternative active-set initialization
- 2 additional Poisson-ratio cases
- 1 large-domain finest-mesh case
- 6 near-incompressible standard/B-bar comparisons (three Poisson ratios × two formulations)

Expected Hertz cases = 4 + 2 + 1 + 2 + 1 + 6 = **16**.

Expected total numerical cases = **40**.

However, the result dictionary writes `experiment=20`. The source also prints the compression count separately, but the top-level experiment-count metadata is inconsistent with the actual loops. This is a concrete provenance/reporting defect; it does not by itself invalidate the numerical arrays or prove a solver defect.

The audit was derived directly from the complete fetched Python source. It is a static loop-count verification, not execution of the benchmark. The binary V21 source ZIP remains unmaterialized; a direct raw-source download attempt in the container failed with DNS resolution error (`Temporary failure in name resolution`).

## Reproduction implications
Any downstream report or aggregator that trusts the top-level `experiment` field will undercount the actual combined matrix by 50%. A corrected result schema should report separate counts (`compression_case_count=24`, `hertz_case_count=16`, `total_case_count=40`) and retain `experiment` only if its meaning is explicitly defined.

Before changing the solver, the next execution should run the exact candidate script in a pinned Python/NumPy/SciPy environment and assert that the serialized array lengths equal 24 and 16 and that total_count equals 40. Do not silently rewrite historical V21 result files.

## Scope and limits
- No finite-element solver execution was possible in this run.
- No numerical accuracy, contact convergence or biological validation result is added.
- This audit does not resolve continuous between-node contact penetration.
- No release binary was downloaded, locally hashed, extracted or built.
- No independent animation review or new tissue-dataset analysis.
- No production/APK/animation changes, external contact or expenditure.

## Sources
- V21 candidate source: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020.py
- V21 release and attached source archive: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- Research ledger: https://github.com/manjunadhgude/BodyFoundry/blob/research/biomechanics-validation/research/README.md
