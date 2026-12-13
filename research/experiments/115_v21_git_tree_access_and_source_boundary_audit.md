# B115 — V21 Git object-tree access and source-boundary audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the current research ledger through B114 and retrieved B114 report. Queried the official GitHub Releases API again: newest returned release is v21.0.0-research (2026-12-05, prerelease), followed by v20.0.0-development (2026-12-04, prerelease). V20 remains the requested development baseline. V21 release metadata still reports 16/16 synthetic contact configurations failing the continuous-gap gate. Source ZIP asset remains 220,406,092 bytes with GitHub-reported SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1; APK asset is 233,802,584 bytes with GitHub-reported SHA-256 a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147. Neither digest was recomputed locally.

## New access finding: Git object API bypasses archive retrieval for tracked research files
The release source ZIP binary retrieval had repeatedly failed. This run resolved the V21 tag target: refs/heads/research/v21-candidate points to commit 9e6acaf2b15e9212b7a76b76abbed70a35d7f908. GitHub's recursive Git Trees API successfully returned the complete tree (117 entries, truncated=false). This enables retrieval of text/JSON research artifacts through Git blobs/raw URLs without downloading the 220 MB release ZIP.

Important boundary: the complete tree at that V21 candidate commit contains only README.md and the research/ directory (research README plus experiment scripts, JSON and reports). It does NOT contain the Android application source tree. Therefore this is a useful workaround for inspecting and validating committed research artifacts, but it does not recover the APK's original source or enable an app rebuild. Do not imply that V21 source ZIP or APK source has been acquired.

## Contact benchmark source inspection
Fetched the committed V21 candidate's research/experiments/benchmark_020.py, benchmark_020.md, benchmark_020_profiles.json and benchmark_020_results.json via the GitHub raw-content route. The Python script declares NumPy and SciPy sparse/integration dependencies and contains:
- homogeneous axisymmetric linear-elastic compression patch tests (standard and B-bar formulations);
- frictionless unilateral nodal contact against a Hertz paraboloid;
- an explicit 4,001-point between-node penetration audit;
- assertions for force balance, nonpenetration at constrained nodes, positive sampled deformation Jacobian and selected analytical force/refinement gates.

The companion report classifies the work as synthetic axisymmetric linear-elastic continuum/contact code verification, not measured cartilage validation. The separate benchmark_020.md is a one-dimensional biphasic confined-creep analytical verification and explicitly says no empirical fit; its proposed measured target is Seiferheld et al. dataset DOI 10.17632/xymm6fyfb4.2, but the recorded Mendeley API acquisition failed and dataset licence/bytes remain unverified.

This run did not execute benchmark_020.py, rerun the FE solver, or recompute its results JSON. Reading committed code/results is not a new experiment. The release's 16/16 continuous-gap failures remain open; the archived script's own assertion gates and release continuous-gap gate are not interchangeable. In particular, a passing nodal nonpenetration assertion does not imply zero penetration between nodes. No new numerical score is claimed.

## New actionable route
Use GitHub Git Trees/Blobs API for research scripts, JSON, metadata and reports whenever archive download fails. For a real source build, the APK/source ZIP or a commit tree that actually includes the app code is still required. Next empirical step remains acquisition of the Seiferheld measured creep files (after checking dataset-level licence) or a small licensed experimental file; do not substitute the synthetic benchmark's analytical curve for measured cartilage data.

## Verification and limits
- Releases API: V21.0.0-research freshly confirmed newest prerelease; V20.0.0-development next.
- V21 candidate branch ref resolved to 9e6acaf2b15e9212b7a76b76abbed70a35d7f908.
- Recursive tree: 117 entries, not truncated; tree content is research-only.
- benchmark_020 source and stored outputs retrieved, not executed.
- No new measured data acquired; no biological validation, animation review, APK installation/build or production modification.
- No external people contacted and no money spent.

Sources:
- https://api.github.com/repos/manjunadhgude/BodyFoundry/releases
- https://api.github.com/repos/manjunadhgude/BodyFoundry/git/ref/heads/research/v21-candidate
- https://api.github.com/repos/manjunadhgude/BodyFoundry/git/trees/9e6acaf2b15e9212b7a76b76abbed70a35d7f908?recursive=1
- https://raw.githubusercontent.com/manjunadhgude/BodyFoundry/research/v21-candidate/research/experiments/benchmark_020.py
- https://raw.githubusercontent.com/manjunadhgude/BodyFoundry/research/v21-candidate/research/experiments/benchmark_020.md
- https://doi.org/10.17632/xymm6fyfb4.2

No production files, APKs or exercise animations changed.
