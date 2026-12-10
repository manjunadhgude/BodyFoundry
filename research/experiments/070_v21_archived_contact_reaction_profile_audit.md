# B070 — V21 archived contact reaction-profile audit

Date: 2026-12-11. Research-only; no production changes.

## Prior-state and release inspection
Fetched the live research ledger and B069 report. Re-read B048, which pins the V21 candidate source files `benchmark_020.py` and `benchmark_020_profiles.json`, and documents the exact 16-case Hertz matrix and its synthetic scope. Queried the official GitHub Releases API again: V21.0.0-research (published 2026-12-05, prerelease=true) remains the newest returned published prerelease; V20.0.0-development (published 2026-12-04, prerelease=true) remains the requested baseline. No stable non-prerelease release appears in the returned collection. V21 assets are still listed: APK 233,802,584 bytes (GitHub digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147) and source ZIP 220,406,092 bytes (digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1). These are GitHub metadata digests, not locally recomputed hashes.

The V21 research candidate's text files are accessible individually through the connected GitHub file reader even though the large source ZIP cannot be downloaded here. The APK/source archive itself was not acquired or built. The original Android project therefore remains unavailable as a local build; this run stays a standalone archived-profile audit.

## New executed analysis
Fetched `research/experiments/benchmark_020_profiles.json` from `research/v21-candidate`. Recomputed the sum of archived top-surface nodal reactions for all 16 synthetic Hertz profiles and compared each with the analytic Hertz half-space load
`F = (4/3) * E/(1-nu^2) * sqrt(R) * delta^(3/2)`,
using the exact case-to-Poisson-ratio mapping from `benchmark_020.py` (E=1 N/mm², R=100 mm, delta=0.01 mm).

Results (absolute relative force error):
- Mesh refinement, nu=0.30, n/contact-radius = 4, 8, 16, 32: 4.0795%, 3.5639%, 3.3951%, 3.3354%.
- Large-domain n=32, extent=120 radii (case 9): 0.9061%.
- Near-incompressible nu=0.499, standard formulation (case 14): 13.0043%.
- Near-incompressible nu=0.499, B-bar formulation (case 15): 2.6724%.

The B-bar case reduces absolute force error by about 79.45% relative to the standard formulation for nu=0.499 in this synthetic setup. The source benchmark's three relevant assertions are reproduced from the archived reaction data: case 9 <1%, B-bar nu=.499 <3%, and B-bar improves on standard. All three pass.

This is an independent post-processing calculation on stored synthetic output, not a solver rerun. It does not establish biological cartilage behaviour, fluid transport, realistic contact geometry, or clinical validity. Other source cases show materially larger errors (for example standard nu=.499 at 13.00% and the n=16, extent=10 case at 10.51%); those are not hidden by the three configured assertions.

## Reproducibility artifact
Added `research/experiments/070_profile_reaction_audit.mjs`. It reads the existing V21 profile JSON, checks the schema and 16-profile count, sums nodal reactions, computes analytic Hertz loads using the frozen mapping, emits per-case JSON, and asserts the three source benchmark gates. It uses Node's built-in `fs` only; no third-party dependency. Input provenance: V21 candidate file `research/experiments/benchmark_020_profiles.json`; source methodology: `benchmark_020.py` (NumPy/SciPy solver, exact versions not pinned in its header).

## Remaining gaps
- No V21 APK/source ZIP binary, no local app build, no mapping from app UI case IDs to profile indexes.
- No human cartilage/tendon/muscle/ligament files downloaded or checksum-verified.
- No specimen-held-out tissue model fit.
- No independent review of actual incorrect-form rendered animations.
- No in-vivo joint contact-force validation.
- No production change, APK, animation or user guidance published.
- No external contact or expenditure.

All six validation priorities remain open. This checkpoint adds a reproducible audit of existing synthetic contact output only.
