# B094 — 3D muscle dataset manifest-count and reproducibility-path correction

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Baseline: V20.0.0-development. No production files changed.

## Prior-state inspection
Inspected the current research ledger and complete B093 report from research/biomechanics-validation. B093's planned next experiment is a subject-1 medial-gastrocnemius segmentation and its 61-byte tabular volume record from dataset DOI 10.57745/6V57IC v2.0.

## New manifest finding: file counts are view-dependent
Fresh indexed views of the same official Recherche Data Gouv dataset record show two different counts:
- General/all-files view: 391 public files.
- Tabular-data filtered view: 195 files.
- Unknown/original-format filtered view: 195 files.
The 195 count is therefore a filtered file-view count, not the total number of files in the dataset. B093's phrase "195 files" was incomplete and could be misread as the complete manifest size. Correct interpretation: 391 public file entries in the general view; 195 entries in each of the two format-filtered views returned by the index. The 481.7 MB original and archival dataset bundles remain separate packaging totals, not file counts.

Official indexed record:
https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi:10.57745/6V57IC
The same public listing identifies:
- README.md, 5.5 KB, published MD5 05183f632f0b5b7f71571a5207f1706d.
- Subject 1 medial gastrocnemius Segmentation.seg.nrrd, 2.5 MB, published MD5 00b676f5687c318fb9d14a413f30928b.
- Subject 1 Table.tab, 61 B, 9 variables, 1 observation.
These are source-published MD5 values only; no bytes or local hashes were acquired.

## API route clarification
The dataset host follows the standard Dataverse Native API pattern for listing version files:
GET /api/datasets/:persistentId/versions/:latest-published/files?persistentId=doi:10.57745/6V57IC
The standard Dataverse Data Access API file route is /api/access/datafile/{numeric-file-id}. The dataset record's human-facing file listing does not expose the numeric file ID in the indexed snippets. A live API response is still required to resolve IDs and download links reliably. Dataverse API documentation:
https://guides.dataverse.org/en/6.9/api/native-api.html
https://guides.dataverse.org/en/stable/api/native-api.html

## Execution and limitations
- Re-read B093 report and research ledger.
- Cross-checked the same official dataset in general, tabular-filtered and original-format-filtered indexed views.
- Confirmed count discrepancy: 391 vs 195 vs 195.
- Confirmed subject-1 segmentation published MD5 and associated 61-byte tabular record in indexed metadata.
- Attempted to open the live Dataverse API through the available web retrieval route; it returned an inaccessible-endpoint error. No API JSON, file ID, file bytes or local checksum obtained.
- No NRRD parse, Slicer volume reproduction, biological model fit or new numerical validation performed.
- No fresh GitHub release collection was successfully retrieved this run; do not assert a newly verified latest release.
- No APK/source archive downloaded or built, no production modification, no animation review, no external contact or expenditure.

## Six gates
All six remain open: physiological muscle deformation; tendon mechanics; ligament mechanics; cartilage mechanics; independent review of actual incorrect-form rendered gym animations; integrated biomechanics/contact.

## Next executable gate
Resolve the Dataverse version-file manifest and numeric file IDs, then download only the subject-1 medial-gastrocnemius segmentation and its table. Verify the published MD5 locally before parsing. Reproduce the 3D Slicer 5.2.2 volume from voxel geometry and compare against the dataset's own table. Keep this as static geometry/compression sensitivity, not dynamic muscle deformation.
