# B125 — release asset and source-availability reconciliation

Date: 2026-12-13. Research-only; no production, APK or animation changes.

## Prior state inspected
Fetched the live research ledger (through B124), B124 OpenCap audit, V21 candidate benchmark_020 source, profile JSON and result JSON. Re-read the official GitHub Releases API and recursive Git trees for `research/biomechanics-validation` and `research/v21-candidate`.

## Fresh release verification
The official Releases API returned:
- Newest release: `v21.0.0-research`, published 2026-12-05T11:18:33Z, prerelease=true, target `research/v21-candidate`.
- Requested baseline: `v20.0.0-development`, published 2026-12-04T19:04:54Z, prerelease=true.
- No newer release was returned.

V21 release assets are present:
- `BodyFoundry-V21-source.zip`: 220,406,092 bytes; GitHub asset digest `sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`; URL https://github.com/manjunadhgude/BodyFoundry/releases/download/v21.0.0-research/BodyFoundry-V21-source.zip
- `V21-SHA256SUMS.txt`: 188 bytes; asset digest `sha256:a6160a67d341e0c37bf64690169ac84c966c234d66595aff2f4ac4718d713f2a`.
- APK asset is also attached, but was not downloaded or inspected.

V20 also has `BodyFoundry-V20-source.zip` (220,303,572 bytes), with GitHub asset digest `sha256:b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698`, plus `V20-SHA256SUMS.txt`.

## Corrected source-access statement
The prior shorthand that the original Android source was "absent" is too strong. The official V20 and V21 releases explicitly attach complete source ZIP archives and checksum manifests. Thus a source archive is published and a concrete access path exists.

However, the GitHub connector's repository-file fetch supports UTF-8 text only and rejects binary downloads; the browser open of the release page/asset also returned an internal access error. The 220 MB ZIP was therefore not materialized, checksum-verified locally, extracted or built in this run. The V21 Git candidate tree itself contains only the research tree (117 entries), including benchmark_020.py, and not the full app source. Correct status: source archive published, binary acquisition/build not yet achieved — not "source does not exist".

## Benchmark source inspection
Fetched V21 `benchmark_020.py` (blob SHA `286194ac2ed6ca8e9ff81be3746b799447ca8309`), its report, profile JSON (blob `6a170623ef124ddc1a04a368ed904f72bafe8753`) and result JSON (blob `133dce24793b8b7b2d1cafb75ec6e35b51b82473`).

The code implements axisymmetric Q1 linear elasticity and a frictionless unilateral contact active set. It removes active constraints for sufficiently negative reactions and adds inactive constraints when nodal gaps violate the threshold; detects active-set cycles/nonconvergence; checks nodal gap, reaction sign, force balance, free residual and positive sampled deformation Jacobian. It separately samples the top displacement by linear interpolation at 4,001 radii to report between-node penetration. This confirms that the current solver constrains nodes, not the continuous interpolated boundary; the archived failure is not merely an unexplained diagnostic.

The script's own classification explicitly excludes biphasic cartilage, biological validation and clinical use. No source modification or FE re-execution was made in B125; prior B117–B119 geometric post-processing does not replace an equilibrium solve.

## Numerical status
No new numerical result is claimed. The existing B120 synthetic Biot results and B117–B119 contact post-processing remain as previously recorded. The fresh source inspection clarifies the actual contact algorithm and the correct source-acquisition status.

## Next gate
Use the published V21 source ZIP and checksum manifest as the intended acquisition route. Once the binary is available in a runtime, verify the local SHA-256 against the published manifest, inspect the Android project and pinned dependencies, then run the exact benchmark_020 script before changing its active-set formulation. Do not infer source contents from the asset filename or build status.

## Sources
- V21 release/API: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- V21 source ZIP: https://github.com/manjunadhgude/BodyFoundry/releases/download/v21.0.0-research/BodyFoundry-V21-source.zip
- V20 source ZIP: https://github.com/manjunadhgude/BodyFoundry/releases/download/v20.0.0-development/BodyFoundry-V20-source.zip
- V21 benchmark source: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020.py
- V21 benchmark report: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020.md

No external contact, expenditure, production change, APK build or animation publication.
