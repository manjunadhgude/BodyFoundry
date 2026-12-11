# B079 — Raw ultrafast ultrasound access-path and version audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: research/biomechanics-validation
Parent context inspected: live research ledger through B078 and B078 report.

## New actionable access finding

The Zenodo raw-RF landing page at https://zenodo.org/records/22125184 identifies itself as version v2 (published 2026-08-27) and explicitly states that a newer version exists. It describes the full 20,431-acquisition dataset (20,121 in vivo from 16 volunteers; 310 CIRS phantom acquisitions), NumPy .npz format, approximately 4.0 TB, Verasonics Vantage 256 / GE 11L-D. Raw files are hosted at datasets.epfl.ch, not within the 2 MB Zenodo documentation package.

The record gives a direct, anatomically relevant access path for Volunteer 011 Back/Carotid:
https://datasets.epfl.ch/in_vivo/epfl_ge11ld_ultrafast_ultrasound/volunteer_011_back_carotid.zip
This link was resolved from the landing page's named download link. The archive itself was not downloaded or inspected. Its presence does not establish that it contains dynamic muscle contraction, fascicle tracking ground truth, or suitable motion sequences; anatomy and acquisition metadata must be checked first.

The record's documented bulk path is an S3-compatible endpoint:
https://datasets.epfl.ch with bucket/path epfl_ge11ld_ultrafast_ultrasound, via rclone. The record also exposes README, acquisition CSV, settings ZIP and beamform.py links. The linked beamform.py URL was visible but the reader could not retrieve its bytes. The landing page reports CC BY 4.0 for the dataset. Raw hosted file-level terms/checksums should be verified before any redistribution.

## Important version/provenance correction

B078 cited Zenodo record 20054330 as v3 metadata package. The newly inspected raw-RF landing page is a distinct record ID 22125184, v2, and displays a "newer version" notice. Do not silently equate these record IDs or assume that v3 metadata package and raw RF archive share identical versioning. The newest-version target URL exposed by the landing page was inaccessible to the web reader in this run. Therefore the current latest raw-data version and its exact file manifest remain unresolved.

Landing page reports file manifest for its v2 metadata deposit:
- beamform.py, 6.9 kB, MD5 c4aed85ed81c56c8e213b4832c4eed01
- dataset.csv, 541.2 kB, MD5 761cd00358c907fd015928d85654ce75
- README.md, 12.3 kB, MD5 5eebce196db7736160b01e52dfada805
- settings.zip, 1.4 MB, MD5 8029348c701cab58cdd79bfd37e48bee
These are published metadata checksums, not locally computed values.

The record describes beamform.py as standalone GPU-accelerated PyTorch delay-and-sum / coherent plane-wave compounding. Exact Python/PyTorch/CUDA versions and repository commit are not stated on the accessible landing page. Do not claim executable reproducibility until README/script bytes and dependency versions are acquired.

## Relevance boundary

The raw RF resource is useful for ultrasound reconstruction and potentially anatomy-specific imaging experiments. It is not a calibrated muscle deformation benchmark. The paper-linked inpainting study's test volunteers (005, 008, 017) are model-evaluation splits for that study, not independent ground-truth tissue deformation labels. The back/carotid archive should not be treated as an exercise contraction sequence without acquisition-level evidence.

The previously identified Brandl et al. Zenodo 15606741 v3 two-layer phantom remains the more direct calibrated displacement benchmark. It still was not acquired or executed in this run.

## Execution and access status

- Read B078 and live ledger: PASS.
- Inspect raw-RF Zenodo landing page and exact v2 file manifest: PASS.
- Resolve named Volunteer 011 Back/Carotid archive URL: PASS (URL resolved; no archive bytes).
- Confirm record-level CC BY 4.0: PASS for landing-page deposit only.
- Follow newer-version link: BLOCKED (reader returned inaccessible URL).
- Retrieve beamform.py bytes: BLOCKED.
- Download metadata or raw RF ZIP: NOT PERFORMED.
- Verify any file checksum locally: NOT PERFORMED.
- Run beamforming: NOT PERFORMED.
- Muscle deformation validation: NOT PERFORMED.

## BodyFoundry release check

The official GitHub Releases API URL could not be retrieved in this run. Do not make a fresh latest-release claim. Previous ledger state identifies V21.0.0-research as newest returned prerelease and V20.0.0-development as requested baseline; that is historical context only for this checkpoint.

No APK/source archive was downloaded or built. No animation was independently reviewed. No production code or release changed. No external people contacted and no money spent.
