# B084 — Cartilage dataset API route and provenance correction

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: B083 report and live research ledger through B083; latest published GitHub release collection.

## New verified source detail

Re-opened the Mendeley Data v2 landing page for Cartilage Creep Duration Dataset (DOI 10.17632/xymm6fyfb4.2). It confirms Version 2, published 24 March 2025, CC BY 4.0, and describes 20 full-thickness bovine cartilage specimens with confined/unconfined creep, 1 MPa five-hour hold, 10 Hz force/displacement, 24-hour PBS recovery, and CSV plus MATLAB struct files. The linked primary article is DOI 10.1016/j.jmbbm.2025.106982. This corrects the placeholder DOI left in B083; it is a citation correction, not a new experiment.

Mendeley Data's current public API documentation identifies the current host as `https://api.data.mendeley.com` (not the retired `api.mendeley.com`) and documents:
- GET `/datasets/{id}` for public dataset metadata;
- GET `/datasets/publics/{id}/files?version={version}` for public file manifests;
- GET `/datasets/{id}/zip/file_downloaded?version={version}` for a ZIP download redirect;
- GET `/datasets/{id}/files/{file_uuid}/file_downloaded?version={version}` for individual file download redirects.

The API documentation labels these routes OAuth2-authorized. The web reader could not retrieve the live API manifest URL, and this run did not have a Mendeley bearer token. Therefore the documented route is identified, but file UUIDs, per-file SHA-256, download URLs, and actual archive bytes are not verified. No credentials were requested or created and no authentication was bypassed.

API docs: https://data.mendeley.com/api/docs/
Dataset: https://data.mendeley.com/datasets/xymm6fyfb4/2
Aalborg experimental protocol: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/
Primary article: https://doi.org/10.1016/j.jmbbm.2025.106982

## Fresh release check

Fetched the official GitHub Releases API collection. V21.0.0-research (published 2026-12-05T11:18:33Z, prerelease) remains the newest returned release; V20.0.0-development (published 2026-12-04T19:04:54Z, prerelease) remains the requested baseline. V21 notes describe a research-only synthetic contact candidate and explicitly say all 16 continuous-gap configurations fail; no corrected contact or physiological accuracy is claimed. V21 APK (233,802,584 bytes) and source ZIP (220,406,092 bytes) are listed with published SHA-256 digests, but binary assets were not downloaded or locally hashed. The V20 source ZIP is likewise listed but not locally acquired. No local Android source build.

## Execution status

- Dataset landing page, version, record licence and protocol: verified.
- Primary article DOI corrected: verified.
- Current API hostname and documented endpoints: verified from API docs.
- Live API file manifest: not retrieved (web reader returned inaccessible; no OAuth2 token in this run).
- Dataset archive / CSV / MAT bytes and checksums: not acquired.
- Creep curve reconstruction, specimen holdout, biphasic fit: not performed.
- No new numerical tissue validation.

The six acceptance gates remain open. No APK, production code, exercise animation or user guidance changed. No external people contacted and no expenditure.

## Next evidence gate

Use the documented Mendeley public-files endpoint in an authorized OAuth2-capable client to fetch the v2 file manifest and its file-level SHA-256 values, then retrieve the small CSV subset (if individual files are exposed) before attempting any model fit. Preserve specimen IDs and paired confined/unconfined structure; split by specimen, not by time samples, to avoid leakage. Pin parser/runtime versions before analysis.
