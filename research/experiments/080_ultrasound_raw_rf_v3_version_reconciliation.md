# B080 — Ultrasound raw-RF dataset version reconciliation

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent context inspected: live research ledger through B079 and B079 report.

## New version finding

A fresh indexed Zenodo record identifies **10.5281/zenodo.22936172, version v3, published 2026-09-24**, for the Viñals & Thiran Multi-Anatomical Ultrafast Ultrasound Dataset. This is the newer raw-RF documentation record and supersedes the v2 record 10.5281/zenodo.22125184 (2026-08-27) previously used in B079. It is a separate Zenodo record/version lineage from the related metadata record 10.5281/zenodo.20054330 cited in B078; do not infer that their version numbers or file manifests are interchangeable.

Current v3 record is indexed at:
- https://zenodo.org/records/22936172
- https://doi.org/10.5281/zenodo.22936172

The v3 indexed record describes the same dataset family: 20,431 acquisitions (20,121 in vivo from 16 volunteers and 310 CIRS phantom acquisitions), Verasonics Vantage 256 / GE 11L-D, NumPy .npz raw RF, approximately 4 TB. Raw RF files are hosted on EPFL infrastructure; the Zenodo deposit is documentation/metadata. The v3 indexed record reports CC BY 4.0. Primary data paper: Viñals & Thiran, Data in Brief 69 (2026), 113259, DOI 10.1016/j.dib.2026.113259.

EPFL's current dataset page independently describes the same 20,431-acquisition collection and access routes:
https://www.epfl.ch/labs/lts5/research/us/epfl-ultrafast-ultrasound-datasets/
The v2 landing page previously exposed a Volunteer 011 Back/Carotid ZIP URL, but this run did not verify whether that path/asset is unchanged under v3. Do not call the v2 archive link a v3-verified download.

## Why this is a correction, not a new biological benchmark

The v3 resource remains an upstream RF acquisition / beamforming dataset. It is not a calibrated muscle-deformation benchmark: no calibrated fascicle displacement ground truth, synchronized contraction/load labels, or validated internal deformation field is established by the record description. It therefore does not close physiological muscle deformation, tendon, ligament, cartilage, incorrect-form animation, or integrated contact validation. Brandl et al. Zenodo 15606741 v3 remains the separately identified calibrated two-layer phantom displacement benchmark for ultrasound motion-tracking method tests.

## Access and execution

- Search/indexed v3 record and date/version: PASS.
- Record-level CC BY 4.0 shown by indexed record: PASS (record-level statement only; confirm file-specific terms before redistribution).
- Primary data paper and EPFL access page located: PASS.
- Direct Zenodo API request from the execution container: BLOCKED by DNS resolution failure (`Temporary failure in name resolution`).
- Download v3 README/CSV/settings: NOT PERFORMED.
- Verify local file checksums: NOT PERFORMED.
- Download Volunteer 011 raw archive: NOT PERFORMED.
- Run beamforming or tissue-motion experiment: NOT PERFORMED.
- Exact beamforming script commit and Python/PyTorch/CUDA dependency versions: UNVERIFIED.

The attempt to access https://zenodo.org/api/records/22936172 from the container failed before an HTTP response; no file bytes were obtained. This is an environment/network access blocker, not evidence that the Zenodo record or dataset is unavailable.

## Fresh BodyFoundry release check

Fetched the official GitHub Releases API. The newest returned published release is V21.0.0-research (published 2026-12-05T11:18:33Z, prerelease=true, target research/v21-candidate). V20.0.0-development (published 2026-12-04T19:04:54Z, prerelease=true, target main) remains the requested baseline. V21 is a research prerelease, not a stable production release. Release metadata lists V21 APK (233,802,584 bytes; GitHub SHA-256 a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147) and source ZIP (220,406,092 bytes; GitHub SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1). These are GitHub asset metadata digests; neither binary was downloaded or locally hashed. V21 release notes explicitly state all 16 synthetic continuous-gap configurations fail their gate.

## Research boundary

No APK/source archive downloaded or built. No independent review of BodyFoundry rendered incorrect-form animations. No production code, release, animation or exercise guidance changed. No external people contacted and no money spent. No one of the six validation gates is closed by this audit.

Sources:
- https://zenodo.org/records/22936172
- https://doi.org/10.5281/zenodo.22936172
- https://doi.org/10.1016/j.dib.2026.113259
- https://www.epfl.ch/labs/lts5/research/us/epfl-ultrafast-ultrasound-datasets/
- https://github.com/manjunadhgude/BodyFoundry/releases
