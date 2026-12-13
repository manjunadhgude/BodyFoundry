# B121 — cartilage creep dataset acquisition and empirical-validation gate

Date: 2026-12-13. Research-only; no production changes.

## New verified source detail
The Mendeley record is now confirmed as **Cartilage Creep Duration Dataset, version 2**, DOI **10.17632/xymm6fyfb4.2**, published 2025-03-24. The landing page explicitly identifies **CC BY 4.0**. It describes 20 full-thickness bovine lateral-femoral-condyle cartilage specimens, tested in both confined and unconfined ex-vivo creep compression.

Primary access:
- Dataset/version landing page: https://data.mendeley.com/datasets/xymm6fyfb4/2
- Dataset DOI: https://doi.org/10.17632/xymm6fyfb4.2
- Institutional metadata mirror: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/
- Primary article: https://doi.org/10.1016/j.jmbbm.2025.106982
- PubMed record: https://pubmed.ncbi.nlm.nih.gov/40153950/

The landing page lists CC BY 4.0. Dataset description specifies:
- 20 full-thickness bovine samples, 6 mm diameter.
- Instron 5944, 2 kN load cell.
- Preload 0.05 MPa, held 15 min.
- Ramp 0.25 MPa/s to 1 MPa, then 5 h creep.
- Force/displacement sampled at 10 Hz.
- Confined setup: 6 mm piston, 6.2 mm chamber, nominal 40 micrometre porous plate.
- Unconfined setup: 12 mm piston in an open chamber.
- 24 h PBS recovery before retesting.
- Data package contains CreepDurationData.mat and original CSV data plus DataHandling.m.

## Article-derived experimental reference values
The associated 2025 paper reports 5 h creep experiments on healthy bovine cartilage (n=20). It reports equilibrium reached at 71 ± 23 min for confined and 94 ± 25 min for unconfined tests under its <0.6 micrometre/min criterion. For rate-independent stiffness parameters, additional creep duration benefits diminished after approximately 1–1.5 h (confined) and 2 h (unconfined). Nonlinear response parameters required longer: approximately 1.5 h confined and 4 h unconfined for relative error around 10%. The paper reports 5 h model-fit R² of 0.997 ± 0.003 (confined nonlinear biphasic) and 0.96 ± 0.02 (unconfined Zener).

These are published aggregate results, not BodyFoundry reproduction results. Do not treat R² as specimen-held-out predictive accuracy.

## Why this is a useful next empirical gate
This dataset supplies the missing synchronized time, displacement, force and strain vectors for an empirical cartilage creep test, with both drainage boundary conditions. It can test whether BodyFoundry predicts:
1. full creep displacement/strain trajectories under measured loading;
2. time-to-equilibrium using the paper's stated criterion;
3. confined versus unconfined differences;
4. specimen-to-specimen variability;
5. parameter recovery when calibration duration is truncated.

Recommended leakage-safe design: split by specimen, not by time sample. Fit parameters on training specimens and report untouched specimen trajectories and parameter errors separately. Preserve the paper's full five-hour traces as the reference; do not tune on a held-out specimen.

## Acquisition and execution status
The web landing page and institutional metadata were retrieved and inspected. The browser-rendered landing page exposes a Download All control but did not expose direct file URLs in the retrieved text. A direct API request from the execution container failed because DNS resolution for api.mendeley.com was unavailable. Therefore:
- no MAT/CSV bytes were acquired;
- no file checksum or archive size was independently verified;
- no data parser or model fit was executed;
- no empirical validation score is claimed.

The dataset is openly licensed CC BY 4.0, but the actual downloadable files must still be obtained and hashed before use. The dataset's MATLAB extraction script is an access path, not proof that its code has been run.

## Environment / provenance
Prior B120 synthetic Biot audit inspected and retained as a separate numerical-verification result. It is not evidence of specimen validation. B121 used the Mendeley dataset landing page, Aalborg University metadata record, PubMed article metadata and the article's reported abstract-level results. No external contact or spending.

## Next executable gate
Acquire version 2's Download All archive (or the individual CSV/MAT files), record SHA-256 and file inventory, inspect DataHandling.m, independently parse the raw CSVs, and verify per-sample 10 Hz time vectors, units, load plateau and displacement continuity before any constitutive fitting. Start with an unconfined/ confined curve reproduction without parameter fitting; then conduct specimen-level holdout fitting. Keep synthetic Biot conservation checks separate.
