# B113 — TimTrack independent-method bridge to the Drazan gastrocnemius benchmark

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior-state and release gate
Inspected the live research branch, full ledger through B112, B112 report, B050 batch audit and B051 failure diagnosis. The research branch exists and the B112 artifacts are present. The official Releases collection could not be freshly retrieved through the available GitHub connector in this run; therefore V21.0.0-research remains the last recorded newest prerelease, not a newly verified latest release. V20.0.0-development remains the requested baseline. No APK/source asset was downloaded.

## New implementation finding: TimTrack is a separate, CC0-licensed cross-method benchmark
Fetched the upstream `timvanderzee/ultrasound-automated-algorithm` README and LICENSE directly through GitHub.

- Upstream repository: https://github.com/timvanderzee/ultrasound-automated-algorithm
- Repository ref inspected: `master` (no immutable commit/tag pinned in this audit).
- README blob SHA: `15b302bb5a9a05069aea38f5042ae42a57a0118c`
- LICENSE blob SHA: `0e259d42c996742e9e3cba14c677129b2c1b6311`
- Licence: CC0-1.0 for TimTrack software.
- Runtime: MATLAB; README says tested on MATLAB 2016a and 2020a. No newer supported version or executable CI matrix was established.
- Main entry points: `do_TimTrack.m` and `auto_ultrasound.m`; outputs fascicle length, pennation angle and muscle thickness.
- Algorithm: line-structure filtering / Frangi-style filtering, aponeurosis selection, Hough-based fascicle orientation, weighted median.
- The README explicitly says the repository includes manually analysed images for datasets 1 and 2 and instructions to obtain manual images for datasets 3 and 4. Dataset 3 is Drazan et al. (2019), Zenodo DOI 10.5281/zenodo.2598553.
- The TimTrack repository says its own software is CC0-1.0, Drazan dataset images remain CC BY 4.0, and other included images are CC0-1.0. Do not collapse these distinct licences.

Primary method paper: van der Zee & Kuo (2022), PLOS ONE 17(3):e0265752, https://doi.org/10.1371/journal.pone.0265752. The paper describes manually analysed image datasets and a public MATLAB implementation. It is an independent algorithmic comparison route, not Drazan's 2019 method and not a substitute for the original MATLAB reproduction.

## Why this changes the experiment
B112 correctly established that DUSTrack 1.3.2 is an alternative tracker, not the original Drazan algorithm. TimTrack adds a second, distinct alternative implementation with explicitly documented manual-image resources and a permissive CC0 software licence. This creates a more defensible three-way comparison on exactly matched image frames:
1. Drazan original algorithm and its archived tracked outputs;
2. TimTrack, evaluated against its matched manual images;
3. DUSTrack, only after reconciling landmark definitions and frame IDs.

The benchmark must first establish that each manual reference corresponds to the same subject/video/frame and that fascicle/aponeurosis definitions are equivalent. Compare fascicle length, pennation and thickness separately; report manual inter-rater variation where available. Do not treat image-level agreement as validation of 3D muscle deformation or direct muscle force.

## Data acquisition / execution
Fresh Zenodo page inspection confirms record ver1, CC BY 4.0, and the exact small files: `matlab.zip` 487.4 kB (MD5 a5b4f7208f2b8e8ecc3322652234127d), `readme.txt` 618 B (MD5 5715c6110ed686541ba41e839071f30a), `Sample Videos.zip` 591.3 MB and `validation_data.zip` 1.9 GB. Zenodo page also confirms the dataset contains MATLAB code, TVD/MP4/AVI ultrasound, ultrasound-trigger motion-capture, Biodex data, tracked trials and a turn-key example. The paper's data availability statement independently confirms those contents.

Attempted read-only retrieval of `readme.txt` using the web open route and a direct container download. Both failed before bytes were obtained. No local MD5/SHA-256, archive extraction, MATLAB runtime, TimTrack execution, or tracking metric was produced. Server-published MD5 values remain metadata only.

## Result classification
- New source/software/licence/access-path finding: verified from upstream GitHub files.
- New measured biological result: none.
- Numerical test: not run.
- Independent BodyFoundry animation review: not performed.
- No six-priority acceptance gate is closed by this audit.

## Next gate
Acquire only the 618-byte readme and 487.4-kB MATLAB archive from the exact Zenodo ver1 record, verify MD5 and calculate SHA-256 locally, then inspect the turn-key sample. Separately retrieve TimTrack's manual images and reconcile exact frame/landmark identifiers before running either tracker. Keep all image data in its source licence boundary; commit only code, metadata and derived non-identifying metrics unless redistribution rights are explicit.

No production files, APK, or exercise animations changed. No external people were contacted and no money was spent.
