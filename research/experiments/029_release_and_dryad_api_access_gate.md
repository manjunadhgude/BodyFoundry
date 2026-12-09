# B029 — latest release and Dryad API access-gate verification

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent observed: 95209009643c22a268274f0956309741920845fa
Scope: verify current release ordering and correct the acquisition plan for the Nuri et al. Achilles dataset. No production changes.

## 1. Latest release verified

Queried the repository's official GitHub releases API:
https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=5

Newest release returned: `v21.0.0-research`, published 2026-12-05T11:18:33Z.
Previous release returned: `v20.0.0-development`, published 2026-12-04T19:04:54Z.

V21 assets reported by GitHub:
- `BodyFoundry-V21-Research.apk`: 233,802,584 bytes; SHA-256 `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`
- `BodyFoundry-V21-source.zip`: 220,406,092 bytes; SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`
- `V21-SHA256SUMS.txt`: 188 bytes.

Release notes explicitly state all 16 synthetic contact configurations fail the continuous-gap gate. JavaScript regression and mobile-size Chromium WebGL smoke tests passed; physical Android installation and migration remain pending. V21 is a research-only prerelease, not a validated production release.

The release asset metadata is verified; the 220 MB source archive contents have not been downloaded or inspected. The APK is not modified.

## 2. Research branch and prior work inspected

GitHub branches API confirms:
- `research/biomechanics-validation` head: `95209009643c22a268274f0956309741920845fa`
- `research/v21-candidate` head: `9e6acaf2b15e9212b7a76b76abbed70a35d7f908`
- `main` head: `fb5e9f97961eea89cc44e24690d45abb1aef36bc`

Fetched and inspected B028 Achilles manifest and B027 OpenSim 4.6 audit. B028's five file-stream IDs and 78.12 KB total remain the exact previously identified dataset manifest; no workbook bytes or checksums were present in the report.

## 3. Dryad API access-gate correction

Dryad's official API documentation identifies REST API version 2.1.0 and documents:
- Dataset metadata: `GET /datasets/{doi}`
- Version enumeration: `GET /datasets/{doi}/versions`
- Version file manifest: `GET /versions/{id}/files`
- Dataset archive: `GET /datasets/{doi}/download`
- Version archive: `GET /versions/{id}/download`
- Individual file: `GET /files/{id}/download`

Official API documentation:
https://github.com/datadryad/dryad-app/blob/main/documentation/apis/README.md

Important access requirement: Dryad's official API account documentation states that downloads require an API token; anonymous access is available for public metadata/search but download operations require authentication. Source:
https://github.com/datadryad/dryad-app/blob/main/documentation/apis/api_accounts.md

Therefore, the API is a better metadata/manifest route, but it is not a demonstrated anonymous workaround for the failed file-stream downloads. No Dryad API credentials are available in this research run, and no account was created. No dataset bytes were acquired.

## 4. Revised acquisition sequence

1. Attempt public metadata and version/file-manifest GETs without credentials, using API version 2.1.0.
2. Record the exact version ID, file IDs, names, byte sizes, MIME types and checksums if exposed.
3. Stop before download if the API returns an authentication requirement. Do not try alternate endpoints to bypass access controls.
4. Obtain an authorized user-provided download or authorized API credentials before retrieving files.
5. Once acquired, verify all five XLSX checksums, inspect workbook structure/units/missing values, then perform paired participant-level analysis.

## 5. Experimental status and limitations

- No new numerical experiment was run.
- No measured tendon data was acquired.
- B022 remains the last numerical reproduction; it validates a mathematical reference, not biological tissue.
- V21 is confirmed as latest release in the repository API response.
- V21 source ZIP asset is confirmed to exist, but its contents remain uninspected due binary archive retrieval limits of the available GitHub file-reading action.
- No APK, production release, or user-facing animation changed.
- No external people contacted; no money spent.

This report corrects the previous implication that Dryad's versioned API itself guarantees downloadable public files without authentication.
