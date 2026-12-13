# B127 — Correction to B126 experiment-field interpretation

Date: 2026-12-13. Research-only; no production, APK or animation changes.

## Prior state inspected
- Retrieved the live research ledger through B126 from `research/biomechanics-validation`.
- Retrieved the complete V21 candidate `research/experiments/benchmark_020.py` (blob SHA `286194ac2ed6ca8e9ff81be3746b799447ca8309`).
- Confirmed the research branch exists: `research/biomechanics-validation`.
- Attempted a fresh official Releases API read; the web retrieval endpoint returned an access error. Therefore no new release-version claim is made; V125's recorded V21 prerelease / V20 baseline remains the last successful release verification.

## Material correction to B126
B126 correctly counted the source's generated case arrays:
- Compression matrix: 2 formulations × 3 Poisson ratios × 2 meshes × 2 boundary conditions = 24.
- Hertz/contact matrix: 4 + 2 + 1 + 2 + 1 + 6 = 16.
- Combined generated numerical records: 40.

However, B126 incorrectly interpreted the top-level JSON field `experiment=20` as a total-case-count field. Inspection of the source context shows it is an experiment/benchmark identifier (the script is benchmark_020.py), not a declared count. The actual count-bearing arrays are `compression_cases` and `hertz_cases`. There is no demonstrated downstream consumer that treats `experiment` as a count, and no evidence in the retrieved source that the field causes a 50% undercount.

Therefore:
- The 24 + 16 static case enumeration remains correct.
- The claim that V21 metadata undercounts the matrix by 50% is withdrawn.
- The value `experiment=20` should be retained as an identifier unless the schema explicitly documents another meaning.
- A future schema may add explicit `compression_case_count`, `hertz_case_count`, and `total_case_count` fields, but that is a clarity enhancement, not a proven defect.
- B126's report is historical and is not silently rewritten; this correction supersedes its interpretation.

## New verification performed
A direct source-context audit confirms the identifier appears in the final result dictionary beside the arrays `compression_cases=compression` and `hertz_cases=cases`. The script prints the compression count separately and builds the Hertz cases through the enumerated append calls. This is static source inspection, not execution of the FE benchmark.

No solver was run. The source ZIP was not downloaded, locally hashed or extracted. No contact-accuracy or biological-validation result is added.

## Remaining technical issue
The source independently samples the top surface at 4,001 radii to report between-node penetration, while its active-set constraints remain nodal. The continuous-gap acceptance failure therefore remains a real solver limitation documented by the benchmark; the B126 metadata claim is not needed to establish it.

## Scope
No APK build, production release, exercise animation, or external contact. No money spent.

## Sources
- V21 candidate benchmark source: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020.py
- B126 audit (historical claim superseded by this correction): https://github.com/manjunadhgude/BodyFoundry/blob/research/biomechanics-validation/research/experiments/126_benchmark_020_case_count_audit.md
- Research ledger: https://github.com/manjunadhgude/BodyFoundry/blob/research/biomechanics-validation/research/README.md
