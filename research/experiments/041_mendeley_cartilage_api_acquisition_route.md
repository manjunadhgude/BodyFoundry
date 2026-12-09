# B041 — Mendeley public-dataset API acquisition route and version-diff audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Scope: cartilage mechanics only; acquisition engineering checkpoint, not a biological experiment.

## Prior state inspected
Fetched directly from `research/biomechanics-validation`:
- `research/README.md`
- `research/experiments/038_ui_prmd_and_expert_deadlift_evidence_audit.md`
- `research/experiments/039_cartilage_creep_and_tendon_data_audit.md`
- `research/experiments/040_cartilage_creep_protocol_and_interpretation_audit.md`

The branch search confirms `research/biomechanics-validation` exists. The repository commit-search endpoint returned only the initial commit despite branch file reads succeeding; do not infer branch history from that incomplete search result. B031's previously referenced path `research/experiments/031_numerical_refinement_experiment.md` returned 404 in this run, so its original executable code could not be re-inspected from that path.

## Dataset version comparison — newly checked
Mendeley comparison page:
https://data.mendeley.com/datasets/compare/xymm6fyfb4

It exposes V1 (DOI 10.17632/xymm6fyfb4.1) and V2 (DOI 10.17632/xymm6fyfb4.2). The visible descriptions, creators, experimental protocol and license text are identical in the rendered comparison. Both identify CC BY 4.0 and describe the same 20-sample, 5-hour, 10 Hz confined/unconfined bovine cartilage creep protocol. The V2 record is the current cited snapshot.

Important limit: identical visible descriptive metadata does NOT prove the underlying files are byte-identical. No file manifest or archive bytes were obtained, so no file-level change assessment or hash comparison is possible.

## Documented public API acquisition route
Official Mendeley Data API docs:
https://data.mendeley.com/api/docs/
API host migration notice: use `https://api.data.mendeley.com`, not the retired `api.mendeley.com`.

The API documentation specifies these public dataset operations (dataset id `xymm6fyfb4`, version `2`):
1. Dataset metadata: `GET /datasets/xymm6fyfb4?version=2`
2. File manifest: `GET /datasets/publics/xymm6fyfb4/files?version=2`
3. Archive metadata: `GET /datasets/xymm6fyfb4/zip?version=2`
4. Archive redirect/download route: `GET /datasets/xymm6fyfb4/zip/file_downloaded?version=2`
5. Individual file metadata: `GET /datasets/publics/xymm6fyfb4/files/{file_uuid}?version=2`
6. Individual file download redirect: `GET /datasets/xymm6fyfb4/files/{file_uuid}/file_downloaded?version=2`

API docs describe a SHA-256 field in ZIP archive metadata and per-file content details including SHA-256, size, media type, and download URL. Do not claim the endpoints are unauthenticated; the API documentation's authorization model must be followed. No credentials were requested or supplied.

## Acquisition attempts and exact failure
- Opened the API documentation successfully and extracted the public dataset routes.
- Tried the metadata and ZIP metadata endpoints through the web retrieval tool: both returned inaccessible/internal-error results.
- Tried the same endpoints using Python urllib from the research container; DNS resolution failed with `Temporary failure in name resolution`.
- Tried GitHub releases API from that container; same DNS failure.
- No data bytes downloaded; no SHA-256 computed; no numerical test executed.

## Reproducible next command sequence
When network access is available, use the official API host and request JSON:
```bash
curl -fL -H 'Accept: application/vnd.mendeley-public-dataset.1+json' \
  'https://api.data.mendeley.com/datasets/xymm6fyfb4?version=2' -o dataset-v2.json
curl -fL 'https://api.data.mendeley.com/datasets/publics/xymm6fyfb4/files?version=2' -o files-v2.json
curl -fL 'https://api.data.mendeley.com/datasets/xymm6fyfb4/zip?version=2' -o archive-v2.json
```
Inspect the response status and any required authorization before following the archive redirect. Preserve the API-reported SHA-256 and size, then independently hash the downloaded archive. Pin the V2 DOI, filename, size, SHA-256, extraction tool/version, and all CSV/MAT units before parsing.

## Scientific boundary retained
The data supports ex-vivo bovine cartilage creep under the described confined/unconfined platen boundary conditions. It does not by itself validate human in-vivo cartilage, whole-knee contact pressure, shear/friction, or clinical safety. Keep specimen pairing and order/history effects from B040.

## Release and integrity
The official GitHub releases listing could not be refreshed in this run. V21.0.0-research remains the last previously verified release in the project notes, not newly certified latest. V20.0.0-development remains the requested baseline. The V21 source archive remains uninspected.

No APK, production release, or user-facing animation modified. No external people contacted; no money spent. No experimental validation claim.
