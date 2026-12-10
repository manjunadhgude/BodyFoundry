# B067 — UQ hamstring data access and cohort provenance audit

Date: 2026-12-11. Research-only; no production changes.

## Prior-state inspection

Fetched the live research ledger, B066 and B065 from `research/biomechanics-validation`. The ledger confirms:
- B066 identified the 2024 UQ multiscale hamstring dataset (DOI 10.48610/A38A05D), but exact files, per-file terms and checksums were not verified.
- B065 is the Mendeley cartilage API route audit; no data bytes or file UUID were obtained.
- Prior B050/B001/B003 tendon and muscle batch results are historical records, not a fresh acquisition or rerun.
- Branch `research/biomechanics-validation` exists.

## New finding: related 2026 hamstring datasets are not openly downloadable

The UQ research-data discovery record for **Muscle-tendon adaptations in hamstring muscles publication dataset** (DOI 10.48610/5310F81; issued 2026; RDM ID 8f7df309-aa27-4514-98a0-58adbf7ffdeb) describes a particularly valuable synchronized dataset:
- Active biceps femoris long-head fascicle lengths from ultrasound.
- Knee-flexor force from ankle-mounted load cells.
- Markerless OpenCap kinematics.
- MATLAB ultrasound video and UltraTrack-tracked files.
- Processed joint angles, knee-flexor torque, estimated muscle-tendon-unit lengths, fascicle lengths and estimated sarcomere lengths.
- Longitudinal Nordic hamstring exercise observations across 9 weeks of training and 3 weeks of detraining.

Crucially, the authoritative Australian Research Data Commons record explicitly marks **Access: Restrictions apply** and rights as **Other**, linking to UQ deposit terms. It is not a public open-download benchmark. This dataset is therefore a better synchronized muscle–tendon mechanics target in measurement content, but cannot be acquired or reused without the repository's authorized access route and applicable terms. No access request or contact was made.

Record: https://researchdata.edu.au/muscle-tendon-adaptations-publication-dataset/4012487
DOI: https://doi.org/10.48610/5310f81
UQ terms: https://guides.library.uq.edu.au/deposit_your_data/terms_and_conditions

The related **Adaptations in hamstring muscle-tendon mechanics publication dataset** (DOI 10.48610/D5D2607; 2026) is also described by the UQ discovery record as mediated access. It contains processed fascicle lengths, joint angles, muscle-tendon-unit lengths and knee-flexor torque. This is not the same record as the 2024 multiscale dataset and should not be conflated with it.

Record: https://researchdata.edu.au/adaptations-hamstring-muscle-tendon-mechanics-publication-dataset/ (DOI 10.48610/d5d2607; exact landing page/file terms not independently opened in this run).

## 2024 multiscale dataset status clarified

The 2024 dataset DOI 10.48610/A38A05D remains a separate candidate. The ARDC discovery record says Access: Open, but rights: Other, referring to UQ's deposit/reuse agreement. Its described CSVs contain 3D-ultrasound fascicle lengths, microendoscopy sarcomere lengths and load-cell knee-flexor force across training/detraining. "Open" discovery access is not equivalent to CC BY/CC0 permission or proof of direct anonymous file download. Espace landing page/file manifest did not open in the available retrieval route. Do not redistribute or embed the data until item-level terms are checked.

Record: https://researchdata.edu.au/multiscale-adaptations-hamstring-publication-dataset/3368223
DOI: https://doi.org/10.48610/A38A05D
Reuse terms: https://guides.library.uq.edu.au/deposit-your-data/license-reuse-data-agreement

## Why this changes the acquisition priority

For an immediately reusable open benchmark, the 2024 record still requires a file-level rights and download check. The richer 2026 muscle-tendon datasets are explicitly restricted/mediated and are not an acceptable workaround. Do not attempt to bypass authentication or infer permission from metadata visibility.

Potential non-restricted alternatives remain the previously identified CC0 Rosa soleus ultrasound data (Dryad DOI 10.5061/dryad.vq83bk3rp) and CC BY 4.0 Padova human tendon workbook (DOI 10.25430/researchdata.cab.unipd.it.00001897), subject to actual download and checksum verification. No new file bytes were acquired in this run.

## Release and execution status

- Fresh web retrieval of GitHub Releases and UQ Espace landing page failed in this run; no latest release status is asserted.
- The research branch was confirmed to exist through the GitHub connector.
- No dataset downloaded, no checksum calculated, no parser or model executed, no new numerical validation metric.
- No APK/source archive build, animation review, or production modification.
- No external person contacted and no money spent.

## Sources

- ARDC 2026 muscle-tendon dataset record: https://researchdata.edu.au/muscle-tendon-adaptations-publication-dataset/4012487
- UQ creator/profile dataset collection: https://hmns.uq.edu.au/profile/1010/patricio-pincheira-miranda
- ARDC 2024 multiscale dataset: https://researchdata.edu.au/multiscale-adaptations-hamstring-publication-dataset/3368223
- UQ reuse terms: https://guides.library.uq.edu.au/deposit-your-data/license-reuse-data-agreement
- UQ data sharing/access policy: https://web.library.uq.edu.au/research-and-publish/manage-research-data/share-and-reuse-research-data

## Scope

This report records an access/provenance finding, not a scientific validation result. Keep all six validation priorities open. Do not claim physiological accuracy, independent animation review or clinical safety.
