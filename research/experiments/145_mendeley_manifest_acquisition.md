# B145 — Mendeley V2 manifest acquisition gate

Date: 2026-12-14. Research-only; no production changes.

## Prior work inspected
Read the research ledger through B144, B144 executable duration audit, and B143 cartilage model report. The prior work establishes Mendeley Data V2 DOI 10.17632/xymm6fyfb4.2, CC BY 4.0, 20 paired bovine samples from three knees, 40 condition traces, and separate unconfined Zener / confined biphasic model paths. The published-summary duration calculation is not repeated.

## New access-path finding
The current official Mendeley Data API documentation specifies:
- Dataset metadata: GET https://api.data.mendeley.com/datasets/{id}?version={version}
- Public file manifest: GET https://api.data.mendeley.com/datasets/{id}/files?version={version}
- Per-file metadata: GET https://api.data.mendeley.com/datasets/publics/{id}/files/{file_id}?version={version}
- Download redirect: GET https://api.data.mendeley.com/datasets/{id}/files/{file_uuid}/file_downloaded?version={version}

The API documentation states the old api.mendeley.com host is retired in favour of api.data.mendeley.com. A public dataset does not require an OAuth token for the public dataset routes in the API reference. File UUIDs must be resolved from the manifest; they must not be guessed. The redirect/download route may be temporary, so local SHA-256 must be computed over downloaded bytes.

Sources:
- https://data.mendeley.com/api/docs/
- https://dev.mendeley.com/methods
- https://data.mendeley.com/datasets/xymm6fyfb4/2
- https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/

## Executed access test and failure
Attempted the documented dataset metadata and file-manifest GET routes from the research container. Both failed before HTTP response with DNS resolution error: `Temporary failure in name resolution`. GitHub API access from the same container failed with the same DNS error. This is an environment/network access blocker, not a Mendeley 404 or permission denial. No file UUID, raw CSV/MAT bytes, publisher checksum or local checksum was obtained.

## New reproducible tool
`145_mendeley_manifest_acquisition.py` is standard-library only. It constructs the documented version-pinned metadata and file-manifest requests, validates returned file UUID/name/size/SHA-256 fields, and emits an explicit acquisition_blocked result on transport failure. It intentionally does not download or redistribute data. Run:
```bash
python research/experiments/145_mendeley_manifest_acquisition.py
```

The script's network path could not be executed successfully in this runtime because DNS resolution is unavailable. No successful API response or raw-data validation is claimed.

## Release status
The latest release endpoint could not be refreshed from this runtime (GitHub API DNS failure). V21.0.0-research remains the last previously verified published prerelease; V20.0.0-development remains the requested baseline. Do not infer a newer release.

## Six priorities
- Muscle: Rosa et al. CC0 soleus ultrasound remains the measured 2D fascicle benchmark; no new acquisition.
- Tendon/ligament: prior human anatomy-specific tensile datasets remain candidates; no new acquisition.
- Cartilage: V2 CC BY 4.0 remains the best identified creep dataset; actual file acquisition blocked by DNS.
- Incorrect-form animations: BodyMTS remains uncleared for raw data/licensing.
- Integrated biomechanics/contact: V21 continuous-gap gate and B003 equilibrium/assembly questions remain open.

No model fit, numerical biological result, animation review, APK build, or production change occurred. No external people contacted and no money spent.
