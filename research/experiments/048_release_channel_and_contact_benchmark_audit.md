# B048 — Release-channel semantics and executable contact benchmark audit

Date: 2026-12-10
Branch: research/biomechanics-validation
Parent: B047 (474f957d1121956653c7d153006872bfb8049c11)

## Fresh release verification

Queried the repository's complete releases collection (per_page=10) and the exact V21 tag endpoint.

Returned order:
- v21.0.0-research — published 2026-12-05T11:18:33Z, prerelease=true, draft=false
- v20.0.0-development — published 2026-12-04T19:04:54Z, prerelease=true, draft=false
- older development/studio tags — also prerelease=true.

Important correction: GitHub's /releases/latest endpoint returns the latest *non-prerelease, non-draft* release. It returns 404 for this repository because the returned release collection contains only prereleases. Therefore V21 is the newest published prerelease, not a stable/latest production release. The previous shorthand "latest release" must always be qualified as "newest published prerelease". V20 remains the requested baseline.

V21 exact tag metadata:
- source asset: BodyFoundry-V21-source.zip, 220,406,092 bytes
- GitHub asset digest: sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1
- APK: 233,802,584 bytes
- prerelease=true.
Asset metadata digest is not an independently computed digest of downloaded bytes; no archive was downloaded.

## Branch and prior-note inspection

- research/biomechanics-validation head before this checkpoint: 474f957d1121956653c7d153006872bfb8049c11 (B047).
- B047 and research/README.md fetched and reviewed.
- research/v21-candidate exists at 9e6acaf2b15e9212b7a76b76abbed70a35d7f908.

## New code-level inspection

Fetched candidate branch files:
- research/experiments/BATCH_METHODOLOGY.md (blob 65a5db1ccd163c7bfc9cf53a250ba6a095d3e44d)
- research/experiments/benchmark_020.py (blob 286194ac2ed6ca8e9ff81be3746b799447ca8309)
- research/experiments/benchmark_020_profiles.json (blob 6a170623ef124ddc1a04a368ed904f72bafe8753)
- research/experiments/download_knee016.py (blob e285adbde75063ac20c053ef32227438e1e0c5f8)

The benchmark_020.py source confirms a standalone Python experiment using NumPy and SciPy sparse solvers/integration. It contains 24 compression patch tests and 16 synthetic Hertz contact cases. Its Hertz matrix is explicitly:
- n/contact radius = 4, 8, 16, 32;
- domain extents = 10 and 60 contact radii;
- center-start active-set initialization;
- Poisson ratios 0.45 and 0.49;
- n=32, extent=120;
- near-incompressible nu=0.45, 0.49 and 0.499 with standard and B-bar formulations.

The code itself evaluates nodal nonpenetration, reaction sign, force balance, residual, complementarity, Jacobian positivity, force error and dense between-node penetration. It asserts all internal numerical gates. This makes the exact synthetic matrix recoverable from source, but it does not by itself prove that V21's UI-level 16 release case IDs map one-to-one to these 16 profiles. The case registry/UI mapping is still not located.

The script imports NumPy and SciPy but the inspected header does not pin exact package versions. A reproducible environment lock/requirements file must be captured before comparing reruns. No local Python execution occurred in this connector-only run; all benchmark numbers remain source-reported until re-executed.

## Additional data-ingestion route discovered

download_knee016.py is a range-request/ZIP-central-directory extraction script for the Zenodo record 10521352, including byte-range integrity checks, CRC-32 and SHA-256 output for aligned CT STL members. It requires a prior KNEE015 central-directory range file. This is a useful existing acquisition pipeline, but not yet proof of downloaded/validated geometry. Dataset licensing and exact source archive manifest still need checking before reuse.

## What changed / limitations

- Release status terminology corrected: newest published prerelease V21; no stable release returned.
- Exact 16-case synthetic benchmark matrix and its solver dependencies identified from executable source.
- No code was executed, no biological dataset acquired, no SHA-256 calculated locally, no empirical validation, and no independent animation review.
- No production APK, release, or user-facing animation changed.

## Next reproducible action

1. Obtain and independently hash the V21 ZIP, or fetch the text-based research scripts directly from the candidate branch.
2. Pin NumPy/SciPy versions and run benchmark_020.py in an isolated environment.
3. Extract the V21 UI case registry and map each UI case ID to the 16 profiles above.
4. Freeze the continuous-gap tolerance, record worst-case coordinates and rerun nodal plus dense-gap gates.
5. Only then compare against measured knee/cartilage data; synthetic Hertz contact remains code verification, not biological validation.
