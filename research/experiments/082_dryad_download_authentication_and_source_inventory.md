# B082 — Dryad download authentication gate and release/source-access verification

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: live ledger through B081, B081 report, B050 audit, full research/experiments Git tree, V20/V21 release metadata.

## Direction-changing access finding

B081 identified a small (605.36 KB) multi-muscle regional thickness dataset at Dryad DOI 10.5061/dryad.crjdfn30n, but its file-stream download failed. This run inspected Dryad's current official API documentation and the maintained `dryaddata` client documentation.

- Dryad REST API current documented version: 2.1.0.
- Public GET routes expose dataset metadata, version lists and file manifests.
- The `dryaddata` client documentation explicitly says file downloading requires OAuth2 credentials (DRYAD_CLIENT_ID and DRYAD_CLIENT_SECRET); metadata inspection can be done without them.
- Official API documentation: https://github.com/datadryad/dryad-app/blob/main/documentation/apis/README.md
- Maintained R client and download-authentication notes: https://for-cast.github.io/dryaddata/articles/dryaddata.html
- Client source: https://github.com/FOR-CAST/dryaddata

This explains why resolving a file_stream URL or public metadata endpoint is not sufficient evidence that the workbook bytes can be downloaded in this execution environment. No account was created, no credentials were requested, and no access control was bypassed. We will not attempt to circumvent Dryad's supported download mechanism.

## Repository inventory correction

Queried the full recursive Git tree for `research/biomechanics-validation` and filtered data-like extensions. The branch contains research reports, scripts, JSON registries and synthetic profile/result artifacts, but no raw `.xlsx`, `.mat`, `.csv`, `.npz`, `.h5`, `.parquet` or ZIP source dataset files. The B001 source hashes in B050 are provenance fingerprints only; the original Padua tendon, Kelp muscle and Ashton ligament input files are not stored in the branch. Therefore none of those empirical source fits can be faithfully rerun from the current repository checkout alone.

This also confirms the prior B081 workbook acquisition gap is real, rather than a missed raw workbook hidden in the research tree.

## Fresh release verification

Fetched the official GitHub Releases API collection directly. V21.0.0-research (published 2026-12-05T11:18:33Z) is the newest returned release; V20.0.0-development (published 2026-12-04T19:04:54Z) remains the requested baseline. Both are prereleases.

V21 assets reported:
- APK: 233,802,584 bytes; SHA-256 a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147
- Source ZIP: 220,406,092 bytes; SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1
- SHA256SUMS asset: 188 bytes.

These are GitHub release metadata digests only; the GitHub connector explicitly does not support binary downloads. Neither APK nor source ZIP was downloaded, extracted or locally hashed. V21 release notes state the 16 synthetic continuous-gap configurations all fail their gap gate. The source archive remains inaccessible as a local build input through the available GitHub file interface.

## Execution summary

- Inspected B081 and live ledger: PASS.
- Inspected B050 to avoid repeating its source-file audit: PASS.
- Recursive research tree inventory: PASS; no raw biological source datasets found.
- Verified official Dryad API version and OAuth2 download requirement: PASS.
- Fresh official GitHub releases collection: PASS.
- Download Dryad workbook bytes: NOT EXECUTED; supported OAuth credentials unavailable.
- Rerun B001 empirical tendon/muscle/ligament fits: BLOCKED; source files absent.
- Build original Android source: BLOCKED; 220 MB source ZIP is metadata-listed but binary download unsupported.
- No new tissue numerical validation, no animation review, no solver experiment, and no production change.

## Consequence and next gate

Do not keep retrying the same unauthenticated Dryad file-stream URL. The next legitimate route is either (a) an authorized Dryad OAuth2 download environment, or (b) another primary dataset whose full raw files are directly downloadable without account credentials. For any new dataset, first verify exact file manifest, checksum, licence and subject/task structure, then acquire and execute a small test.

All six scientific gates remain open. This checkpoint is an access/provenance correction, not biological validation.
