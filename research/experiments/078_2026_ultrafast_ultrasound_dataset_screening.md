# B078 — 2026 multi-anatomical ultrafast ultrasound dataset screening

Date: 2026-12-11 (Asia/Kolkata)
Branch: research/biomechanics-validation
Parent context inspected: B075–B077 and live research ledger.

## New primary-source candidate

Viñals & Thiran (2026), *A multi-anatomical in vivo and in vitro ultrafast ultrasound dataset: 20,431 acquisitions with 105 plane waves using the GE 11L-D probe and a Vantage system*, Data in Brief 69, 113259. Related Zenodo record: https://doi.org/10.5281/zenodo.20054330 (record page also indexed as https://zenodo.org/records/20054330); associated data paper DOI 10.1016/j.dib.2026.113259.

The primary paper reports 20,431 acquisitions: 20,121 in vivo acquisitions from 16 volunteers and 310 in-vitro CIRS phantom acquisitions. System: Verasonics Vantage 256 with GE 11L-D probe; raw RF acquisitions use 105 plane waves. Total raw data volume is approximately 4.0 TB. Metadata, acquisition CSV, settings, and beamforming script are available from the Zenodo landing record; raw RF files are hosted on EPFL infrastructure. The current indexed Zenodo record identifies CC BY 4.0. The indexed record v3 lists a 2.0 MB metadata package including beamform.py (6.9 kB), dataset.csv (541.2 kB), README (12.3 kB) and settings.zip (1.4 MB). Exact software environment/dependency versions and raw EPFL file-level checksums were not verified in this audit.

Sources:
- Primary data paper: https://doi.org/10.1016/j.dib.2026.113259
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13629339/
- Zenodo record: https://zenodo.org/records/20054330
- Dataset access/instructions: https://www.epfl.ch/labs/lts5/research/us/epfl-ultrafast-ultrasound-datasets/

## Suitability decision

This is a useful *upstream ultrasound acquisition / beamforming resource*, including in-vivo anatomical acquisitions and back-region data. It may help test image reconstruction and signal-processing components before any motion analysis.

It is NOT a direct benchmark for physiological muscle deformation: the described release does not provide calibrated muscle fascicle displacement ground truth, synchronized contraction/load labels, or a validated muscle deformation field. It is also not a tendon/ligament/cartilage mechanical dataset. The 310 CIRS phantom acquisitions are imaging-system data, not tissue-mechanics validation. Do not treat the dataset's volume or volunteer count as independent motion trials.

Decision: retain as a secondary imaging-pipeline resource only. Do not displace the more directly calibrated Brandl et al. two-layer phantom displacement dataset (Zenodo 15606741 v3) for image-motion accuracy testing, and do not claim it closes any of the six validation gates.

## Access and execution

The metadata package is small enough to be a plausible first acquisition, while raw RF data are multi-terabyte and hosted separately by EPFL. This run did not download the Zenodo package or raw RF acquisitions, compute checksums, install/execute beamform.py, or run a beamforming test. No local byte-level validation is claimed. The indexed Zenodo page reports CC BY 4.0; retain attribution and verify any EPFL-hosted raw-data terms and third-party components before redistribution. Exact commit/tag for beamform.py and pinned dependencies remain unverified.

## Fresh BodyFoundry release check

Fetched the official GitHub Releases API. The returned collection contains V21.0.0-research, published 2026-12-05T11:18:33Z, prerelease=true, target research/v21-candidate, followed by V20.0.0-development, published 2026-12-04T19:04:54Z, prerelease=true, target main. V21 remains the newest returned published prerelease, not a stable production release. Its APK and source ZIP are metadata-listed at 233,802,584 and 220,406,092 bytes, with GitHub asset SHA-256 digests; neither binary was downloaded or locally hashed. V21 release notes still state all 16 synthetic continuous-gap configurations fail.

## Validation status and boundary

- New dataset primary-paper/record/access route screened: PASS.
- Dataset-level CC BY 4.0 visible in indexed Zenodo record: PASS (record-level only).
- Metadata package downloaded/hash-verified: NOT RUN.
- Beamforming code executed: NOT RUN.
- Muscle deformation or tissue mechanics measured: NOT PERFORMED.
- Independent BodyFoundry animation review: NOT PERFORMED.
- APK/source archive locally available for build: NO.

No production code, APK, release, animation or exercise guidance changed. No external person contacted and no money spent.
