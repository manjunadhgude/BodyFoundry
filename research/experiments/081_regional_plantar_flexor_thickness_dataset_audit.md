# B081 — Regional plantar-flexor thickness benchmark and acquisition check

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent context inspected: live research ledger through B080 and B080 report.

## New empirical benchmark screened

Identified Hodson-Tole & Lai's Dryad dataset, DOI 10.5061/dryad.crjdfn30n, associated with Scientific Reports paper DOI 10.1038/s41598-019-51510-4 (published 2019; dataset deposited 2020-08-08).

The record lists three small spreadsheet files plus README, total 605.36 KB:
- LG_thickness.xlsx — 200.68 KB
- MG_thickness.xlsx — 204.84 KB
- SO_thickness.xlsx — 199.27 KB
- ReadMe.txt — 568 B

The measurements derive from B-mode ultrasound sequences from 10 humans walking and running at 0.7–5.0 m/s. They quantify thickness at multiple sites within soleus, medial gastrocnemius and lateral gastrocnemius. Source methods describe active-shape-model segmentation and instrumented-treadmill locomotion. The paper reports that thickness changes are spatially nonuniform within each muscle and differ between the three muscles during the stride cycle; a static single-site thickness is not representative throughout dynamic locomotion.

This is a useful small, multi-muscle, spatially resolved in-vivo deformation proxy and a complement to B059's six-subject soleus fascicle-length dataset. It is not raw image data, full 3D muscle deformation, force/stress, or a direct volumetric ground-truth field. It should validate regional thickness time-series handling and spatial heterogeneity only.

## Access, licence and failed acquisition

- Public Dryad record and exact four-file manifest: PASS.
- Total size: 605.36 KB, suitable for a small first data acquisition.
- Dryad's published file policy states Dryad accepts data under CC0; record page itself presents site-wide reuse notice. Treat CC0 as Dryad repository policy and retain dataset citation/README; re-check current record/file terms before redistribution.
- Record page file link for LG_thickness.xlsx resolves to https://datadryad.org/downloads/file_stream/386316.
- Attempted direct download of the LG_thickness.xlsx file stream (file_stream/386316) from the execution container: FAILED (container downloader returned failure; no HTTP body or file bytes).
- No local file, checksum, workbook parse, or numerical analysis was obtained. Do not claim the experiment ran.

The dataset page provides the other exact filenames and sizes, but their direct stream URLs were not resolved in this run. Dryad API documentation describes public GET endpoints for dataset metadata, versions and files; API v2 current documented version is 2.1.0.

## Source findings and access links

- Dryad dataset: https://datadryad.org/dataset/doi:10.5061/dryad.crjdfn30n
- Primary article: https://doi.org/10.1038/s41598-019-51510-4
- Dryad API documentation: https://github.com/datadryad/dryad-app/blob/main/documentation/apis/README.md
- Dryad file policy: https://v3.datadryad.org/help/requirements/files
- Separate Rosa et al. dynamic soleus fascicle dataset (already logged B059): https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
- Rosa et al. primary paper: https://doi.org/10.1371/journal.pone.0246611

Rosa et al.'s Dryad record lists 30 MAT files (six subjects × five tasks), total 8.77 GB; the Zenodo mirror record 4895233 v1 provides a published per-file MD5 manifest. The PLOS paper reports cross-participant average RMSE 3.28 ± 2.64 mm and correlation 0.65 ± 0.35 for its ML fascicle-length prediction conditions; these are source-study results, not BodyFoundry rerun results. This corroborates B059's candidate but does not remove the existing acquisition blocker.

## Release and project status

Inspected the current research ledger and B080 report. The last release state recorded in B080 is V21.0.0-research (2026-12-05, prerelease) newest returned release; V20.0.0-development remains the requested baseline. A fresh release API response was not obtained in this run, so no newer-release claim is made.

No release APK/source archive downloaded or built. No biological data bytes acquired, no workbook executed, no new numerical validation result, no independent animation review, and no production change. No external contact or expenditure.

## Next evidence gate

Acquire the 605.36 KB Hodson-Tole/Lai workbook set and README via Dryad API v2.1.0; verify each file against the API's published checksum; parse the workbooks with pinned openpyxl/pandas versions; reconstruct subject × muscle × region × stride-cycle observations; then test regional heterogeneity and cross-muscle differences with subject-level resampling. Do not treat those summary thickness trajectories as 3D muscle strain or force.

Six validation gates remain open.
