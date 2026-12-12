# B106 — Mendeley API authentication and acquisition-route correction

Date: 2026-12-12 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the research ledger through B105, the complete B105 report, and the current research branch. Queried the official GitHub Releases API again: v21.0.0-research (published 2026-12-05) remains the newest returned release, followed by v20.0.0-development (2026-12-04); both are prereleases. V20 remains the requested baseline. V21 source ZIP remains listed at 220,406,092 bytes with GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1; this is a server-reported asset digest, not locally recalculated.

## Material correction to B105
The current official Mendeley Data API documentation was retrieved and inspected. It explicitly says that, from 1 October 2024, API traffic must use https://api.data.mendeley.com (not api.mendeley.com), and that API authentication uses OpenID Connect/OAuth2. The documented public-dataset GET routes are shown under the API's OAuth2 authorization scheme. The documentation separately says that harvesting public dataset records through OAI-PMH does not require client registration. These statements do NOT establish that the dataset JSON, file-inventory, ZIP metadata or ZIP redirect routes are anonymously callable. B105's statement that public dataset metadata/file routes are available without OAuth2 was therefore too strong and is withdrawn.

The correct pinned resource paths remain:
- GET https://api.data.mendeley.com/datasets/xymm6fyfb4?version=2
- GET https://api.data.mendeley.com/datasets/xymm6fyfb4/files?version=2
- GET https://api.data.mendeley.com/datasets/xymm6fyfb4/zip?version=2
- GET https://api.data.mendeley.com/datasets/xymm6fyfb4/zip/file_downloaded?version=2

They are documented routes, but access should be treated as requiring the documented API authentication unless an anonymous request is actually demonstrated. The official docs also specify an OAI-PMH route for harvesting public metadata without registering a client; OAI-PMH metadata harvesting is not itself a substitute for the binary ZIP/file download endpoint.

## Direct execution attempt
Attempted all three read-only requests (pinned dataset metadata, ZIP metadata, and file inventory) from the research container using Python urllib, with the documented dataset Accept media type and a user-agent. Each failed before HTTP with:
URLError: [Errno -3] Temporary failure in name resolution

The web retrieval interface also rejected direct opens of the three API URLs. Therefore there is no observed HTTP status, no evidence of whether anonymous access is accepted, no response JSON, no file IDs, no archive size/hash, no ephemeral download URL and no data bytes. Do not infer an authentication failure from DNS failure.

## Verified cartilage facts remain unchanged
Mendeley V2 record DOI 10.17632/xymm6fyfb4.2 states CC BY 4.0. It describes 20 bovine full-thickness cartilage specimens, confined and unconfined force-controlled creep, 1 MPa for five hours at 10 Hz, 24-hour PBS relaxation/retest, and CSV plus CreepDurationData.mat/DataHandling.m materials. Version comparison page confirms the same licence and V2 protocol. Specimen pairing across configurations must still be resolved from raw identifiers; validation must group every trace from a physical specimen together and avoid row-wise random splits.

## Acquisition plan corrected
1. Use the official OAI-PMH facility only for public metadata harvesting where appropriate; it does not yield the raw experimental files.
2. For the dataset API, use only the documented OIDC/OAuth2 flow if an authorized token is already available; do not request credentials or contact dataset owners.
3. If no token is available, use the public human-facing V2 record's normal file/download interface where accessible, and record the exact redirect, file names, sizes and checksums. Do not represent API routes as anonymous until a real request proves that.
4. Preserve V2 DOI, licence, exact archive hash, specimen IDs, units, test configuration and paired-sample mapping before model fitting.

## Sources
- Official API docs: https://data.mendeley.com/api/docs/
- API documentation search capture: https://data.mendeley.com/api/docs/
- V2 dataset: https://data.mendeley.com/datasets/xymm6fyfb4/2
- V1/V2 comparison: https://data.mendeley.com/datasets/compare/xymm6fyfb4
- Dataset institutional record: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/
- Official BodyFoundry releases: https://github.com/manjunadhgude/BodyFoundry/releases

## Result and limits
This is an access-route correction, not a biological experiment. No API request reached the server, no data was downloaded, no checksum or numerical model result was produced. No APK/source archive was downloaded or built. No production or animation changes, external contact or expenditure. All six acceptance gates remain open.
