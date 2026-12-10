# B068 — Padova tendon file-rights verification and cartilage V2 protocol audit

Date: 2026-12-11. Research-only; no production changes.

## Prior-state inspection

Fetched the live research ledger, B067, and B064 from `research/biomechanics-validation`. B067 identifies the UQ 2026 hamstring collection as restricted and the 2024 collection as requiring item-level reuse checks. B064 documents the existing B001/B003 tissue results; those are historical results, not reruns here. The branch exists. The prior ledger already lists the Padova human foot tendon collection as a candidate, but its exact file-level licence had not been recorded there.

## New verified evidence: Padova tendon workbook

The authoritative University of Padua Research Data record lists exactly one public data file:

- Record: https://researchdata.cab.unipd.it/1897/
- DOI: 10.25430/researchdata.cab.unipd.it.00001897
- File: `experimental data.xlsx`
- Metadata revision: 2
- MIME type: `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet`
- Published size: 21 MB
- Visibility: Anyone
- File-level licence: Creative Commons Attribution 4.0 (CC BY 4.0)
- File description: experimental data from mechanical tests

The collection description states that raw force, displacement and time measurements are supplied for tensile-to-failure and stress-relaxation tests on human fresh-frozen flexor and extensor foot tendons; collection period 2020–2024. This makes it a concrete, rights-labelled human tendon acquisition target, not merely a dataset discovery lead.

Direct file URL exposed by the repository:
https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx

The repository's download link was resolved, but the available container download attempt failed. Therefore no bytes, SHA-256, worksheet names, specimen counts, units, curves, or model-validation results are claimed. CC BY 4.0 permits reuse with attribution subject to its terms; do not treat the file as locally acquired or redistribute a copy that has not been obtained.

## Cartilage Version 2 rights and protocol cross-check

Freshly opened the authoritative Mendeley Version 2 page:
https://data.mendeley.com/datasets/xymm6fyfb4/2
DOI: 10.17632/xymm6fyfb4.2

Version 2 explicitly lists CC BY 4.0. The record describes 20 full-thickness bovine cartilage specimens, confined and unconfined creep; 0.05 MPa preload held 15 min; 0.25 MPa/s ramp to 1 MPa; five-hour creep at 10 Hz; and 24-hour PBS relaxation before retest. It states that CreepDurationData.mat contains time, displacement, force and strain vectors by configuration and specimen, with raw CSVs and DataHandling.m in the Database folder.

This confirms the Version 2 record-level licence and makes the MATLAB/CSV contents a concrete acquisition target. It does not prove that a file has been downloaded or parsed. No file UUID, file byte size, or SHA-256 was acquired.

## Execution record

- Prior ledger and B067/B064 inspected: passed.
- Padova public-file visibility and exact 21 MB file metadata: verified.
- Padova workbook file-level CC BY 4.0: verified.
- Padova direct download: failed in available container environment.
- Cartilage V2 licence and protocol metadata: verified.
- Cartilage MAT/CSV download and parse: not performed.
- No new numerical tissue experiment, checksum, fitted parameter, or prediction error.
- No fresh successful release-list response in this run; do not assert a newly verified latest release. Previously verified V21 remains historical context only.
- No APK/source archive build, animation inspection, or independent exercise-form review.
- No external people contacted and no money spent.

## Next experiment gate

First obtain `experimental data.xlsx` through the public repository link; record exact bytes and SHA-256; inspect workbook sheets, units, specimen identifiers, test modes and force/displacement/time columns; separate specimens (not time samples) into holdouts; then run a reproducible stress-relaxation and tensile-curve comparison. Keep the earlier 18 within-series Fontanella holdouts in B050 distinct from this new raw-workbook acquisition and any new-subject evaluation.

In parallel, obtain the Mendeley V2 raw CSV/MAT bundle and verify each file's size and SHA-256 before fitting cartilage creep/recovery. Do not treat the 20 specimens as 20 independent donors unless metadata establishes that.

## Scope and claims

All six validation priorities remain open. This checkpoint is a provenance/access improvement only. No clinical accuracy, 3D physiological deformation, independent animation review, safe exercise instruction, or production readiness is claimed. No production APK, release, animation, or guidance changed.
