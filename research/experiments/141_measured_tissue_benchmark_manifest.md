# B141 — measured tissue benchmark acquisition audit

Date: 2026-12-14. Research-only. No production changes and no participant data redistributed.

## Freshly inspected prior work
Read the research ledger, B140 provenance report, B139 initialization probe and B138 equilibrium implementation from `research/biomechanics-validation`. B140's BodyMTS gate remains 3/8 metadata checks passed; its missing licence/raw videos/subject split still block ingestion. The B139 and B138 adjacent scripts are both present in the branch.

## New primary-data findings

### 1. Soleus dynamic ultrasound — Rosa et al., Zenodo v1
- Record: https://zenodo.org/records/4895233
- DOI: 10.5061/dryad.vq83bk3rp
- Version: v1, published 2021-06-02.
- Six participants × five tasks; 24 s/task at 60 fps; 30 MAT files.
- Derived acquisition coverage: 1,440 frames/file and 43,200 frames across all 30 files.
- Task list includes weight-bearing calf raises and walking.
- Exact s1-raises.mat publisher MD5: c9fb301bb5a14bd1d57f916f8a2379a0; displayed size 289.1 MB.
- This is 2D B-mode soleus fascicle evidence, not 3D whole-muscle deformation ground truth.
- Attempted download of README.txt and s1-raises.mat failed in this run. No local hash or schema inspection is claimed.
- Access: Zenodo record's individual file download links. Dataset record/metadata is accessible; bulk file acquisition is not yet verified here.
- Dryad reuse terms previously inspected in B140 indicate CC0; retain attribution and verify record terms before redistribution.

### 2. Cartilage creep — Seiferheld et al., Mendeley Data
- DOI: https://doi.org/10.17632/xymm6fyfb4
- Primary repository metadata describes 20 full-thickness bovine lateral femoral-condyle cartilage samples, confined and unconfined creep compression.
- Force-controlled 1 MPa creep held for five hours; force/displacement sampled at 10 Hz; PBS bath; post-test 24-hour relaxation before retesting.
- Files described: CreepDurationData.mat plus raw CSV and MATLAB DataHandling.m extraction scripts.
- Per five-hour hold, nominal sample count at 10 Hz is 180,000 time points. This is a derived sampling count, not a verified row count.
- Dataset page does not establish a reuse licence in the inspected metadata. No download or licence clearance; do not ingest/redistribute until checked.
- This is a much more direct empirical target for cartilage creep/time-dependence than the existing synthetic solid-only law, but species and confined/unconfined boundary conditions must be preserved.

### 3. Tendon and ligament — Ashton et al., 2024
- DOI: https://doi.org/10.1177/03635465241260054
- 19 distinct lower-limb tendons/ligaments from eight fresh-frozen human cadaver donors.
- Reported measures include morphology, failure load, ultimate tensile strength, failure strain, elastic modulus and biochemical composition.
- SAGE page exposes a 149.46 KB XLSX supplementary file. Its reuse rights depend on the article's OA/licence status; the inspected page explicitly warns that supplementary material to non-OA articles may have separate non-exclusive terms. Reuse licence not verified.
- The dataset is valuable for anatomy-specific tendon-vs-ligament separation. Failure properties alone do not supply full cyclic viscoelastic force-elongation curves.

## Executed reproducibility check
`141_measured_tissue_benchmark_manifest.py` is standard-library-only. It checks arithmetic and metadata consistency: 30 MAT files, 1,440 frames/file, 43,200 total nominal frames, 32-character MD5 syntax, 20 cartilage samples, 10 Hz sampling and 19 tendon/ligament tissue types. Seven deterministic assertions pass. It does not validate raw data or any constitutive model.

## Decision
Prioritize acquisition of one permitted soleus calf-raise MAT file for a subject-level fascicle trajectory baseline, and separately retrieve the cartilage raw CSVs once reuse terms are confirmed. The Ashton XLSX should not be redistributed until its supplementary-material licence is resolved. No BodyMTS ingestion; its B140 provenance gate remains failed.

## Exact run
```bash
python research/experiments/141_measured_tissue_benchmark_manifest.py
```
Expected: JSON report with seven checks passed and explicit data-access/licensing blockers.
