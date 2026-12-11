# B085 — Mendeley API authentication clarification and cartilage benchmark acquisition gate

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: B084 report and live research ledger through B084.

## New verified documentation correction

Re-opened the official Mendeley Data API documentation on 2026-12-11. The API introduction explicitly states that, from 1 October 2024, requests to the retired `api.mendeley.com` host are no longer accepted and that the former Mendeley OAuth authorization is no longer supported; existing clients must migrate to the authentication documented by the current API. The current API identifies OpenID Connect (OIDC), extending OAuth 2.0, as its authentication protocol.

The current API docs list public dataset metadata, public file manifest, file metadata, and ZIP/file download-redirect routes under `https://api.data.mendeley.com`. The documentation marks these endpoints with OAuth2 authorization. Thus B084's shorthand “OAuth2 token” is incomplete: do not assume a legacy Mendeley OAuth token/client is compatible. Any future authorized API attempt must use the current OIDC-compatible flow described by Mendeley, not the retired legacy authorization. No credentials were present or requested; no authentication was bypassed.

Official documentation: https://data.mendeley.com/api/docs/
Dataset v2: https://data.mendeley.com/datasets/xymm6fyfb4/2
Version comparison: https://data.mendeley.com/datasets/compare/xymm6fyfb4

## Dataset method details re-confirmed

The current indexed dataset page and version comparison describe 20 full-thickness bovine cartilage specimens, confined and unconfined creep under 1 MPa held for five hours, force/displacement recorded at 10 Hz, followed by 24-hour PBS recovery. The described MATLAB struct contains test-configuration and sample layers and per-sample time, displacement, force, and strain vectors; CSV files and a MATLAB extraction script are also described. Dataset v2 is CC BY 4.0, DOI 10.17632/xymm6fyfb4.2.

The version comparison additionally documents the test setup: Instron 5944 with 2-kN load cell; 0.05 MPa preload held 15 minutes; load ramp 0.25 MPa/s; confined 6-mm piston in 6.2-mm chamber with 40-µm porous plate; unconfined 12-mm piston. These are source protocol details, not locally inspected raw measurements.

Primary article DOI: 10.1016/j.jmbbm.2025.106982.

## Execution status

- Re-read B084 and live research ledger: completed.
- Rechecked dataset v2 page, licence, and version comparison: completed.
- Rechecked current API authentication and endpoints: completed.
- Actual file manifest, file UUIDs, per-file checksums and download bytes: not obtained.
- Creep curve reconstruction, specimen-level holdout, biphasic fit: not performed.
- No new numerical tissue validation.

The current API's authentication requirements remain an access blocker in this execution environment. No data access restriction was circumvented.

## Release/source and scope

No new release metadata was independently obtained in this run; do not infer a changed release state from the previous checkpoint. No APK/source archive was downloaded or built. No production, animation, or exercise guidance changed. No external people were contacted and no expenditure occurred.

## Next evidence gate

Use the current OIDC-compatible API authorization only if an already-authorized client is available. Otherwise choose an openly downloadable benchmark whose file bytes can be fetched without credentials. Before fitting any cartilage model, verify the raw CSV/MAT files, hashes, specimen IDs, units and paired configurations. Split by specimen, not time samples, and report measured residuals and held-out error.