# B112 — gastrocnemius benchmark method-provenance and reproducibility gate

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state and release inspection
Inspected the full research ledger through B111 and the complete B111 report. Confirmed the existing `research/biomechanics-validation` branch head was `889f1eacb870ceb7462d6070eb1f27db25968450` before this checkpoint. Fresh official GitHub Releases API listing returns `v21.0.0-research` first and `v20.0.0-development` second; both are prereleases. V20 remains the requested baseline. V21's release description says its 16 synthetic contact configurations all fail the continuous-gap gate; its APK/source assets are release metadata only and were not downloaded or locally hash-verified.

## Material method-provenance correction
The Drazan, Hullfish & Baxter 2019 Zenodo archive (version ver1, DOI 10.5281/zenodo.2598553, CC BY 4.0) explicitly contains the authors' MATLAB fascicle-tracking code, ultrasound recordings (TVD/MP4/AVI), ultrasound-trigger motion-capture data, Biodex isokinetic dynamometer data, tracked trials/videos, and a turn-key example folder. The paper's own method is the appropriate reproduction target for a faithful reproduction of its published result.

DUSTrack 1.3.2 is a separate modern point-tracking toolkit (MIT), not the implementation used in the 2019 paper. It may be evaluated as an alternative tracker against the archive's reference annotations, but that would be a new cross-method benchmark, not reproduction of Drazan et al.'s published algorithm. This distinction is important: do not describe running DUSTrack on the archive as reproducing the original study unless the original MATLAB algorithm is also reproduced and compared.

The DUSTrack paper's three-rater/three-day annotation protocol is a separate reference-evaluation design. Before assuming its five-participant gastrocnemius annotations are exactly the same annotation files in Zenodo ver1, reconcile participant IDs, video identifiers, frame indices and landmark definitions against the actual archive and DUSTrack paper supplement. No equivalence is assumed from the participant count alone.

Sources:
- Drazan et al. 2019 paper/data availability: https://doi.org/10.7717/peerj.7120 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC6611451/
- Exact Zenodo record ver1 and CC BY 4.0: https://zenodo.org/records/2598553
- DUSTrack 1.3.2 PyPI metadata, MIT licence and published artifact hashes: https://pypi.org/project/dustrack/1.3.2/
- DUSTrack source: https://github.com/praneethnamburi/DUSTrack
- DUSTrack multi-rater paper: https://doi.org/10.1038/s41598-026-42795-3

## Dependency and test-environment finding
Re-fetched upstream DUSTrack `pyproject.toml`, `requirements.yml`, and `.github/workflows/ci.yml` from GitHub.

- Current `pyproject.toml`: `numpy<2`, `datanavigator[qt]>=1.5.1`; Python >=3.7, <=3.13; test extra declares `pytest>=7` and `pytest-xdist>=3`.
- Current `requirements.yml` remains stale: `datanavigator>=1.3.0,<1.4.0`, without the Qt extra.
- Current CI matrix tests Python 3.10, 3.11, 3.12 on Ubuntu, Windows and macOS; sets Agg/offscreen; installs `.[test]`; does not install DeepLabCut, so DLC-dependent tests skip. Linux CI separately installs a static FFmpeg build with libx265.
- The DUSTrack PyPI 1.3.2 wheel and source hashes recorded in B111 are published artifact checksums, not locally recalculated values.
- Datanavigator 1.5.1 is the minimum declared by current DUSTrack metadata; a fully resolved lock (including Qt, OpenCV, FFmpeg and platform-specific packages) is not present in the inspected upstream files. Do not claim a locked environment or successful install from metadata inspection alone.

The reproducible path should use a clean Python 3.11 environment, install the pinned DUSTrack release with its test extra, resolve and freeze the complete environment, then run upstream tests before touching any ultrasound data. The exact resolved versions and platform must be captured in the experiment artifact. This is a proposed execution gate, not a test run.

## Acquisition and execution status
Fresh web retrieval reconfirmed Zenodo's ver1 file inventory, record-level CC BY 4.0 and total archive size 30.3 GB. The small `matlab.zip` (487.4 kB) and `readme.txt` (618 B) are the first acquisition targets; `Sample Videos.zip` is 591.3 MB and `validation_data.zip` is 1.9 GB. The archive includes a turn-key example folder, so do not start with the five multi-gigabyte subject archives.

The Zenodo record can be read, but direct record opening/download was rejected by the available retrieval interface. No files were downloaded; no local checksum, ZIP CRC, extracted source, DUSTrack installation, test execution, or experimental tracking run occurred. No numerical tracking metrics are claimed. No independent reviewer inspected BodyFoundry animations.

## Next empirical gate
1. Acquire only readme.txt and matlab.zip from the exact Zenodo ver1 record; verify MD5 and independently calculate SHA-256 locally.
2. Extract to an isolated workspace; inspect the original MATLAB example, required toolbox/runtime versions, video identifiers and tracked outputs.
3. Reproduce the authors' original MATLAB pipeline on its included turn-key sample and report exact agreement/error against the included tracked result.
4. Separately evaluate DUSTrack 1.3.2 on the same frames only if the landmark semantics match; treat it as an alternative-method comparison, not original-method reproduction.
5. Reconcile the multi-rater annotation IDs before calculating inter-rater fascicle-length and pennation-angle variation.
6. Only after a successful small-sample run proceed to Biodex torque/angle synchronization and participant-held-out evaluation.

No acceptance gate is closed by this audit. No APK/source build, production change, exercise-animation publication, external contact or expenditure.
