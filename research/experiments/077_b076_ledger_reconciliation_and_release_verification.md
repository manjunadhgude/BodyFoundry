# B077 — B076 ledger reconciliation and fresh release verification

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Prior branch head: 21554b796a7d9686ab23b895b728c2f414683b56

## Prior work inspected
- Read the live `research/README.md` ledger and B075 report.
- Retrieved the B076 report from the research branch.
- Confirmed B076 exists as commit 21554b796a7d9686ab23b895b728c2f414683b56, but the ledger still ended at B075. This checkpoint reconciles that missing ledger entry rather than treating B076 as new experimental work.

## Fresh release verification
Fetched the repository's official Releases page through the connected GitHub read interface. The returned release collection identifies:
- V21.0.0-research, published 2026-12-05T11:18:33Z, prerelease=true, target `research/v21-candidate`.
- V20.0.0-development, published 2026-12-04T19:04:54Z, prerelease=true, target `main`.
Thus V21 is the newest returned published prerelease; it is not a stable release. V20 remains the user's requested baseline.
V21 listed assets:
- APK: 233,802,584 bytes; GitHub asset digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147.
- Source ZIP: 220,406,092 bytes; GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
- SHA256SUMS text file: 188 bytes.
These are release API metadata digests, not locally computed checksums. Neither binary asset was downloaded or extracted; original APK source remains unavailable as a local build input. V21 release body itself states all 16 synthetic continuous-gap configurations fail and no corrected physiological contact is claimed.

## B076 reconciliation
B076's verified finding is retained without inflating it into a new experiment:
- Zenodo record 15606741, version v3, DOI 10.5281/zenodo.15606741.
- Record-level CC BY 4.0.
- dataset.zip 1.3 GB, published MD5 2f8761f67be70750a2b0930ed5505d7f; README.md 4.8 kB, published MD5 6e89d5fd7bb4046261a9bf542fd855da.
- 36 known-distance phantom videos (3–20 mm), 10 known-speed phantom videos (2.41–5.36 mm/s), and an anonymized 199-person table; 800x800 pixels, 3 fps.
- Kinovea 2023.1.1 is named in the record/README; MATLAB demo runtime and script licence are not stated in the inspected metadata.
- Phantom is layered polyurethane, not living muscle; this is displacement-measurement method validation only.
- No dataset bytes or local checksums acquired. No tracking code executed. Therefore no BodyFoundry displacement error or muscle-physiology result exists yet.

## Acquisition attempt / blocker
The available web reader returned an internal access error for both Zenodo API record JSON and the direct README file URL. The container download route refused the URL because it had not been successfully opened by the web reader. No authenticated access, access-control bypass, or large 1.3 GB transfer was attempted. The exact direct file path is `https://zenodo.org/records/15606741/files/dataset.zip?download=1`; published MD5 above can be used after a legitimate download. This run did not establish whether a different client/network can retrieve the public record.

Zenodo's public API documentation describes record/file access endpoints, but no successful response for this record was obtained here: https://developers.zenodo.org/ .

## Validation status
- Fresh V21/V20 release metadata read: PASS.
- B076 report existence and prior commit verified: PASS.
- Ledger B076 omission detected and reconciled: PASS after this commit.
- Dataset archive/README download: NOT COMPLETED.
- Archive checksum: NOT RUN.
- Video decode/tracking: NOT RUN.
- Biological muscle validation: NOT PERFORMED.
- Animation expert review: NOT PERFORMED.
- APK build: NOT POSSIBLE because source archive is not local.

No solver, tissue model, animation, production APK or production release changed. No external person contacted and no money spent.
