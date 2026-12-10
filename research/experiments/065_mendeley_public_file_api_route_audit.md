# B065 — Mendeley public-file API route correction

Date: 2026-12-10. Research-only; no production changes.

## Prior-state inspection

Read the live research ledger, B064, and B062 from `research/biomechanics-validation`. Confirmed:
- B064 is present and records the B063 404/provenance correction.
- B062 is present and identifies Mendeley DOI `10.17632/xymm6fyfb4`.
- The ledger already contains historical numerical work; no prior result was rerun or relabelled as new.
- Branch `research/biomechanics-validation` exists.

## New API-path correction

The previous B060 note described a Dryad bearer-authenticated file-download route. That is not the same service as the Mendeley Data record used for the cartilage benchmark. Do not transfer Dryad's access requirement to Mendeley.

The current official Mendeley Data API documentation describes separate public-dataset routes:
- List public dataset files: `GET https://api.data.mendeley.com/datasets/publics/{id}/files?version={version}`
- Read one public file's metadata: `GET https://api.data.mendeley.com/datasets/publics/{id}/files/{file_id}?version={version}`
- Metadata schema includes filename, UUID, size, SHA-256, content type, and a time-limited download URL.
- Resolve a download/view redirect: `GET /datasets/{id}/files/{file_uuid}/{event_type}?version={version}`, where event_type is `file_downloaded` or `file_viewed`.

The API documentation has a global OAuth2 authorization section while specifically documenting public dataset endpoints. The docs surfaced here do not establish that every public-file request can be made anonymously. Therefore the accurate status is: a dedicated public-file API route exists; anonymous access and actual response remain untested in this run. No token was supplied, no credentials were requested, and no authentication bypass was attempted.

Official documentation: https://api.data.mendeley.com/datasets/docs (also indexed at https://data.mendeley.com/api/docs/). Dataset V2 landing page: https://data.mendeley.com/datasets/xymm6fyfb4/2 . Dataset DOI: 10.17632/xymm6fyfb4.2.

## Version/license facts freshly rechecked

The public V2 landing-page search result identifies:
- Version 2, published 2025-03-24.
- DOI 10.17632/xymm6fyfb4.2.
- CC BY 4.0.
- 20 full-thickness bovine cartilage specimens, confined and unconfined creep.
- 0.05 MPa preload held 15 minutes; stress ramp 0.25 MPa/s to 1 MPa; 5-hour creep at 10 Hz; 24-hour PBS relaxation before retest.
- MATLAB struct contains configuration × specimen × measurements (time, displacement, force, strain); CSV originals and DataHandling.m are described.

Source: https://data.mendeley.com/datasets/xymm6fyfb4/2 ; comparison record: https://data.mendeley.com/datasets/compare/xymm6fyfb4 ; API docs: https://data.mendeley.com/api/docs/ .

## Execution status

- Repository artifacts B062 and B064: fetched successfully.
- Mendeley V2 page and official API documentation: retrieved via public web index.
- Direct API file-list and file-metadata requests: attempted through the web retrieval route; tool returned inaccessible/internal-error responses. This is a tool-route failure, not an API HTTP status.
- No file UUID, byte size, SHA-256, or signed download URL was obtained.
- No MAT/CSV bytes downloaded; no parsing, fitting, or numerical validation run.
- No claims of successful dataset acquisition.

## Next executable gate

Use the public-file API route against dataset ID `xymm6fyfb4`, version `2`, obtain the exact file manifest, then request metadata for the smallest CSV file. Record the actual HTTP status, file UUID, filename, size and SHA-256. Only then follow the time-limited download URL, hash the bytes locally, parse loading phases and units, and proceed to specimen-held-out creep/recovery validation. If API authorization is required by the live service, stop and use only a user-authorized credential or a manually supplied file.

## Release / scope

The current GitHub Releases page could not be freshly retrieved through the available GitHub connector or web page fetch in this run; do not assert a new latest release. Prior verified V21 prerelease and V20 baseline remain historical context only. No APK/source archive downloaded or built. No animation reviewed, no production changes, no external contact, and no expenditure.
