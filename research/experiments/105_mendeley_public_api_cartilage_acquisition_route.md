# B105 — Mendeley public API acquisition route and release audit

Date: 2026-12-12 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the current research ledger through B104 and the complete B104/B103 reports. B104's key open dependency is raw V2 cartilage file acquisition; it correctly prohibits random time-point splits and requires specimen-grouped evaluation. Queried the official GitHub Releases API afresh: v21.0.0-research (published 2026-12-05) remains the newest returned release, followed by v20.0.0-development (2026-12-04); both are prereleases. V20 remains the requested baseline.

V21 asset metadata returned:
- APK: 233,802,584 bytes; GitHub digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147
- Source ZIP: 220,406,092 bytes; GitHub digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1
These are release metadata digests, not locally recalculated checksums; no binary was downloaded.

## New actionable acquisition finding
The official Mendeley Data API documentation exposes a public-dataset workflow that is more precise than relying on the human-facing dataset page:
1. GET https://api.data.mendeley.com/datasets/xymm6fyfb4?version=2 — retrieve the exact public dataset version and its file metadata.
2. GET https://api.data.mendeley.com/datasets/xymm6fyfb4/files?version=2 — enumerate files for the pinned version.
3. GET https://api.data.mendeley.com/datasets/xymm6fyfb4/zip?version=2 — retrieve ZIP archive metadata, including status, size and SHA-256 when ready.
4. GET https://api.data.mendeley.com/datasets/xymm6fyfb4/zip/file_downloaded?version=2 — documented redirect route for the archive download.
5. For individual files, use the file metadata's content_details.download_url or the documented public-file redirect endpoint; treat expiring URLs as ephemeral and never cache them.

The API documentation states that public dataset metadata and file routes are available without the OAuth2 requirement used for confidential/draft data. It also says the dataset ZIP endpoint returns archive metadata and a separate redirect endpoint supplies the download URI. Official docs: https://data.mendeley.com/api/docs/ . This is a documented route, not a claim that the endpoints were successfully called in this run.

The exact dataset remains V2, DOI 10.17632/xymm6fyfb4.2, CC BY 4.0. The V2 description says the MAT structure is nested by test configuration then sample, and each sample has initial thickness plus time, displacement, force and strain vectors. The description also says specimens were relaxed for 24 h and retested. The raw metadata must resolve whether identifiers are paired across configurations before grouping. Do not infer the number of independent specimens per configuration from the phrase "20 samples" alone.

## New acquisition protocol
- First retrieve pinned V2 metadata and file inventory; record returned IDs, byte sizes, content types, checksums and download URLs.
- Prefer the smallest raw CSV plus DataHandling.m and README needed to establish schema before fetching the MAT archive.
- Query ZIP metadata until status is complete; then fetch the redirect immediately because the URL may expire.
- Verify the downloaded archive against the API-provided SHA-256, inspect ZIP CRCs, and preserve an immutable raw copy.
- Do not proceed to model fitting until sample IDs, paired configuration identity, protocol phases, units and time-vector integrity have been checked.
- Keep confined/unconfined fits separate; group all traces from a physical specimen into one fold.

## Execution and blockers
- GitHub release API and prior research artifacts were successfully inspected.
- Mendeley API documentation was retrieved and inspected.
- The live Mendeley dataset API endpoint itself was not successfully queried by the available web retrieval interface (direct URL open returned an access error); no file bytes or archive checksum were acquired.
- No CSV/MAT parsing, constitutive fit, numerical score or biological validation was produced.
- No APK/source archive download or build, production change, animation publication, external contact or expenditure.

Sources:
- https://data.mendeley.com/api/docs/
- https://data.mendeley.com/datasets/xymm6fyfb4/2
- https://data.mendeley.com/datasets/compare/xymm6fyfb4
- https://github.com/manjunadhgude/BodyFoundry/releases

All six acceptance gates remain open.
