# B042 — Mendeley API authentication correction and acquisition blocker

Date: 2026-12-09
Branch: research/biomechanics-validation
Scope: cartilage dataset acquisition engineering; no biological experiment.

## Prior state inspected
Fetched the research README, B041, and B040 directly from branch `research/biomechanics-validation`. Confirmed the branch exists. B041's proposed curl examples omitted an Authorization header even though its own report noted that API authorization had not been established. This checkpoint corrects that actionable omission.

## Fresh primary-source verification
- Dataset: Cartilage Creep Duration Dataset, Mendeley Data V2, DOI 10.17632/xymm6fyfb4.2.
- Landing record confirms latest version 2, published 2025-03-24, CC BY 4.0: https://data.mendeley.com/datasets/xymm6fyfb4/2
- Official API documentation: https://data.mendeley.com/api/docs/
- Official Mendeley developer API reference: https://dev.mendeley.com/methods
- API host migration: use api.data.mendeley.com, not api.mendeley.com.
- The current API documentation explicitly specifies OAuth2/OIDC authorization for dataset retrieval. Public dataset visibility and CC BY 4.0 licensing do not imply anonymous API access.
- Official API reference documents dataset snapshot, public file listing, per-file metadata, ZIP metadata and ZIP redirect operations. File metadata can expose SHA-256 and size.

## Correction to B041
B041's sample curl sequence did not include the required Authorization bearer token. Those commands are not presently a complete executable acquisition recipe. Do not retry them as anonymous requests or claim that public status removes API authentication. A valid authorized access token is required for the documented API route. No credentials were requested, stored, or supplied in this project run.

## Actual run results
- Successfully rechecked V2 dataset landing record and CC BY 4.0.
- Successfully opened current API documentation and developer reference.
- Confirmed OAuth2 authorization requirement and current host.
- Tried the documented API retrieval path without credentials: no authorized metadata/file manifest was obtained.
- No dataset bytes, manifest, file UUIDs, or hashes acquired.
- No numerical experiment executed. No biological validation result.

## Safe next acquisition route
1. Use the dataset landing page's direct file-download UI if it provides a browser-accessible download without API credentials.
2. Otherwise, use an already authorized Mendeley OAuth2 session/token; do not create credentials or contact dataset authors as part of this task.
3. Request V2 metadata and file manifest with the documented Authorization bearer token and correct Accept header.
4. Preserve exact file UUID, filename, byte size, API SHA-256 and independently calculated SHA-256.
5. Only then parse raw files, confirm units and specimen IDs, and run paired/order-aware confined and unconfined analyses.

## Release status and integrity
The GitHub Releases URL could not be refreshed through available retrieval tools in this run. V21.0.0-research remains the last previously verified release in prior notes, not newly certified latest. V20.0.0-development remains the user-requested baseline. The V21 source archive remains uninspected.

No APK, production release, or user-facing animation modified. No external people contacted; no money spent. No independent review or safety claim made.
