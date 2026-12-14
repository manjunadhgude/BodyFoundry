# B149 — archived Hertz mesh-refinement error-floor audit

Date: 2026-12-14. Research-only; no production changes.

## Prior-state and release inspection
Inspected the live research ledger through the B148 archive audit, B070/B072 contact-profile analyses, B048 source-level benchmark audit, and branch head. Queried the official GitHub Releases API and branch list. The newest returned published release is `v21.0.0-research` (published 2026-12-05T11:18:33Z; prerelease=true; target `research/v21-candidate`). `v20.0.0-development` (2026-12-04T19:04:54Z; prerelease=true) remains the requested baseline. No stable release is present in the returned collection. V21 source ZIP is 220,406,092 bytes with GitHub asset metadata digest `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`; V21 APK is 233,802,584 bytes with metadata digest `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`. These are publisher-reported asset digests, not locally recomputed hashes. No binary archive was downloaded.

## New experiment
Fetched the exact archived input `research/experiments/benchmark_020_profiles.json` from `research/v21-candidate`; Git blob SHA `6a170623ef124ddc1a04a368ed904f72bafe8753`. Recomputed the first four same-parameter synthetic Hertz mesh profiles (E=1 N/mm², ν=0.30, R=100 mm, indentation=0.01 mm). Summed the archived nodal reaction values and compared each sum with the analytic Hertz half-space load.

| n/contact radius | radial points | reaction (N) | reference (N) | absolute relative error |
|---:|---:|---:|---:|---:|
| 4 | 9 | 0.015249748770734796 | 0.01465201465201465 | 4.07953536% |
| 8 | 17 | 0.015174201319647411 | 0.01465201465201465 | 3.56392401% |
| 16 | 33 | 0.015149461695774878 | 0.01465201465201465 | 3.39507607% |
| 32 | 65 | 0.015140724984799077 | 0.01465201465201465 | 3.33544802% |

Error fell only 18.2395% across an 8× increase in radial resolution. Successive descriptive log-error slopes were 0.19494, 0.07002 and 0.02556; least-squares log(error) versus log(1/n) slope was 0.09416. These are **not** claimed as asymptotic convergence order: four archived meshes do not establish an asymptotic regime, and domain/discretization effects may be mixed. The pattern is consistent with a substantial error floor under this fixed configuration; it does not isolate its cause.

The three assertions (four profiles present, positive errors, finest error below coarsest) passed in the isolated JavaScript execution. The committed Python standard-library script provides a CLI reproduction path; it was not run from a fresh checkout in this run.

## Interpretation
B070/B072 already showed that selected large-domain and B-bar cases can have smaller force errors, while other configurations remain much worse. B149 adds a focused view of the fixed-ν mesh sequence: refinement alone gives diminishing improvement and does not close the roughly 3.34% force discrepancy. The next solver-level investigation should separate domain truncation, contact discretization and quadrature/active-set effects rather than merely increasing mesh density.

This is archived synthetic Hertz post-processing, not a new FE solve, not cartilage fluid/solid validation, and not measured biological contact. It closes no biological acceptance gate.

## Reproduction
`python 149_hertz_mesh_refinement_audit.py benchmark_020_profiles.json`
Python standard library only. Input provenance is the V21 candidate profile JSON blob above.

## Limits
- No FE solver rerun; no local V21 source ZIP or APK.
- No cartilage/tendon/muscle/ligament specimen data acquired.
- No independent review of rendered incorrect-form gym animations.
- No in-vivo contact-force or contact-pressure validation.
- No production changes, release, animation or user guidance.
- No external contact or expenditure.
