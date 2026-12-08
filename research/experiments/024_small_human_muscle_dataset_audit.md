# B024 — small human muscle-ultrasound dataset and license verification

Date: 2026-12-09
Branch: `research/biomechanics-validation`
Parent: current branch head after B023 (read immediately before this audit).
Scope: source/evidence audit. No production files, APKs, or animations changed.

## New finding: a much smaller measured human muscle dataset

Hodson-Tole & Lai dataset, Dryad DOI `10.5061/dryad.crjdfn30n`:
- Exact deposited version/date: 2020-08-08.
- Total size: 605.36 KB.
- Files: `LG_thickness.xlsx` 200.68 KB, `MG_thickness.xlsx` 204.84 KB, `SO_thickness.xlsx` 199.27 KB, and `ReadMe.txt` 568 B.
- 10 human participants; ultrasound-derived thickness changes in soleus, medial gastrocnemius and lateral gastrocnemius during walking/running from 0.7 to 5.0 m/s.
- Measurement source: segmentation of B-mode ultrasound image sequences collected on an instrumented treadmill. The paper reports non-homogeneous regional thickness changes; a static thickness assumption is not supported for the studied muscles/tasks.
- Dataset landing page: https://doi.org/10.5061/dryad.crjdfn30n
- Primary article: https://doi.org/10.1038/s41598-019-51510-4

License: Dryad End User Terms updated 2025-05-20 state datasets published on Dryad are made available under CC0 (Sections 1.1 and 4.1–4.2). This provides a clearer dataset reuse basis than the Zenodo rendering for the 8.8 GB Rosa dataset. Cite the dataset and article even under CC0.

Raw-file access paths surfaced by the Dryad landing page:
- LG: https://datadryad.org/downloads/file_stream/386313
- MG: https://datadryad.org/downloads/file_stream/386314
- README: https://datadryad.org/downloads/file_stream/386315
- SO: https://datadryad.org/downloads/file_stream/386316

The web reader exposed file metadata and README text, but the direct file download attempt from the execution container failed due to DNS/network resolution failure. Therefore no spreadsheet bytes, checksums, parsed measurements, or numerical experiment were obtained in this run. Do not claim data acquisition or validation.

## Why this changes the next experiment

This is a 605 KB dataset, compared with 8.8 GB for Rosa et al.'s dynamic soleus image corpus. It can support a first tractable muscle-shape validation: compare predicted regional muscle thickness trajectories against measured thickness time series across speeds, with subject-level holdout and muscle-specific errors. It does not provide full 3-D muscle deformation, fascicle architecture, force, or tendon strain. It is a better first acquisition target for a small reproducible test, not a complete physiological deformation benchmark.

## Existing muscle dataset cross-check

Rosa et al. (2021), Dryad DOI `10.5061/dryad.vq83bk3rp`, version 2021-06-02, has 30 `.mat` files (6 subjects × 5 tasks), total 8.8 GB. Zenodo record 4895233 exposes per-file MD5 values and the README, including `s1-raises.mat` MD5 `c9fb301bb5a14bd1d57f916f8a2379a0`. The PLOS ONE article is CC0. Dryad terms also state datasets are CC0. The data README says files are MATLAB ultrasound processed from EchoWaveII and readable with UltraTrack; UltraTrack's exact version/commit and license remain unverified. No large file was downloaded.

## Prior research / release boundary

B022 remains a numerical reproduction of a reduced 1-D cartilage drainage surrogate only; its results are not empirical tissue validation. B023 remains the prior source/dataset audit. The V21 prerelease source archive metadata and checksum were verified in B023, but its 220,406,092-byte payload was not inspected. The release's 16 synthetic continuous-gap contact cases remain reported failures; no empirical contact benchmark has passed.

## Remaining six priorities

- Muscle: now has a compact, CC0, human ultrasound thickness dataset with explicit file paths; raw download and independent test still blocked by runtime network/DNS.
- Tendon: no new measured tendon force–elongation dataset acquired.
- Ligament: no new measured ligament dataset acquired.
- Cartilage: B022 numerical-only; empirical D1WX12 raw data still not acquired.
- Incorrect-form animations: BodyMTS is only a discovery lead; its data/license and independent BodyFoundry animation review remain unresolved.
- Integrated biomechanics/contact: V21 synthetic continuous-gap failures remain unresolved; no measured joint/contact validation.

## Reproducibility and integrity

- No data files were copied into the repository.
- No numerical values were invented or extracted from inaccessible spreadsheets.
- No external people contacted and no money spent.
- No production release, APK, or user-facing exercise animation modified.
