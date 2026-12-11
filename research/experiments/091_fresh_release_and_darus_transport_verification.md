# B091 — Fresh release and raw-data transport verification

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Prior head inspected: 0ce8170e9a5c4ce04b152608b8e88b2985e8b417
Baseline: V20.0.0-development. No production files changed.

## Prior work inspected
Re-read B090 and the research ledger. B090 had identified exact public DaRUS file IDs 361153 (README, 1.6 KB) and 361172 (requirements, 177 B), but the direct downloads had failed before bytes were acquired. No cartilage experiment had run.

## Fresh release verification
Queried the official GitHub Releases API and the exact V21 tag endpoint.
- V21.0.0-research, published 2026-12-05T11:18:33Z, remains the newest release returned by the collection.
- It is explicitly a prerelease, not a stable production release.
- V20.0.0-development remains the requested baseline and is also a prerelease.
- V21 source archive: 220,406,092 bytes; GitHub asset metadata digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
- V21 APK: 233,802,584 bytes; GitHub asset metadata digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147.
These are GitHub-reported asset digests, not locally recomputed hashes. Neither binary was downloaded or extracted. V21 release notes state that all 16 synthetic continuous-gap configurations fail the gate; no physiological contact correction is claimed.

## New transport diagnostic
Retried the two previously identified small, public DaRUS file endpoints from the execution container:
- https://darus.uni-stuttgart.de/api/access/datafile/361153
- https://darus.uni-stuttgart.de/api/access/datafile/361172

Both failed before HTTP response with Python urllib.error.URLError: [Errno -3] Temporary failure in name resolution. This is an environment DNS/network-egress failure, not evidence that the public dataset files are absent, private, or invalid. No bytes were received, so no local SHA-256/MD5 was computed and no parser or FEBio test could run.

## Reproducibility status
No new biological numerical result. No FEBio execution, cartilage curve reconstruction, parameter fitting, pose inference, contact-pressure comparison, or rendered-animation review. The failure is reproducible as a transport-layer DNS failure in this run; it does not test the dataset or solver.

## Remaining gates
All six remain open: physiological muscle deformation; tendon mechanics; ligament mechanics; cartilage mechanics; independent review of incorrect-form rendered gym animations; integrated biomechanics/contact.

## Sources
- Official releases collection: https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=10
- Exact V21 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- V20 baseline: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v20.0.0-development
- DaRUS dataset: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4729
- DaRUS README file: https://darus.uni-stuttgart.de/api/access/datafile/361153
- DaRUS requirements file: https://darus.uni-stuttgart.de/api/access/datafile/361172

No APK/source build, production modification, external contact, or expenditure.
