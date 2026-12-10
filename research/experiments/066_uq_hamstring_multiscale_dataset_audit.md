# B066 — New multiscale human hamstring benchmark identified

Date: 2026-12-10. Research-only; no production changes.

## Prior-state inspection

Read the live `research/README.md`, B065 Mendeley API audit, B064 provenance/release audit, and B050 existing 360-case batch audit from `research/biomechanics-validation`.

The ledger shows the prior muscle cohort is Kelp et al. (gastrocnemii; 33 subject folds / 255 records), whose targets include thickness change, fascicle length and pennation. It does not establish whole-muscle 3D deformation or microstructural sarcomere behaviour. Do not count a second repository record of the same Kelp dataset as independent evidence.

The branch exists. Latest release freshness could not be independently verified in this run: direct GitHub Releases API retrieval failed in the available web route. Prior V21 prerelease status remains historical context only; no new release claim is made.

## New primary dataset lead — University of Queensland hamstring multiscale adaptations

A separate 2024 dataset record was located and opened:

- Title: *Multiscale adaptations in hamstring muscles publication dataset*
- DOI: 10.48610/A38A05D
- Repository landing page: https://espace.library.uq.edu.au/view/UQ%3Aa38a05d
- Public discovery record: https://researchdata.edu.au/multiscale-adaptations-hamstring-publication-dataset/3368223
- Issuer: The University of Queensland
- Creators listed: Max Andrews, Patricio Pincheira Miranda, Glen Lichtwark, Paul Hodges
- Access status in Australian Research Data Commons record: Open
- Record describes CSV files for statistical analyses.

### Measurement content stated by the repository

The record says the study followed nine weeks of eccentric training and three weeks of detraining and includes:
1. Fascicle lengths measured using 3D ultrasound.
2. Sarcomere lengths obtained by microendoscopy.
3. Knee-flexor force assessed using load cells.
4. CSV data used for the published statistical analyses.

This is a materially different measurement package from the existing Kelp gastrocnemius dataset. It links whole-fascicle architecture, sarcomere-scale measurements and force during a longitudinal training/detraining intervention. It is a useful candidate for testing whether a muscle model can relate architectural and contractile changes across scales.

Primary associated paper: Kelp et al., *Journal of Applied Physiology* (2023), “Influence of internal muscle properties on muscle shape change and gearing in the human gastrocnemii,” DOI 10.1152/japplphysiol.00080.2023. Its data availability statement points to the separate Kelp Figshare record DOI 10.6084/m9.figshare.23164502; that is the existing gastrocnemius dataset and must not be confused with this new hamstring dataset.

### Licence and access caution

The ARDC record marks access as Open but its rights field is “Other” and links to the University of Queensland deposit/reuse agreement:
https://guides.library.uq.edu.au/deposit-your-data/license-reuse-data-agreement

Therefore, no CC BY, CC0 or unrestricted redistribution licence is asserted. Inspect the Espace item and file-level terms before downloading for redistribution or committing any data. Access being open is not the same as a permissive reuse licence.

The Espace landing page was linked from the ARDC record but could not be opened through the available retrieval route in this run. No file manifest, file bytes, version number, checksum, sample size or per-file licence was verified. The repository record describes the dataset as issued in 2024; do not invent a more precise version.

## Research value and limits

This benchmark may extend the muscle work beyond the already-audited Kelp cohort because it combines 3D ultrasound fascicle lengths, microendoscopic sarcomere lengths and measured force in a longitudinal intervention. It is not yet a validated 3D whole-muscle deformation benchmark: the record does not establish volumetric deformation fields, full boundary conditions, or spatially resolved 3D strain maps.

Potential reproducible analyses after authorized acquisition:
- Track participant/timepoint-level changes across baseline, eccentric-training and detraining periods.
- Test fascicle-length / sarcomere-length / force relationships with participant-held-out evaluation.
- Preserve repeated measures within participant in the split design; do not randomly split rows.
- Report units, missingness, sample counts and measurement uncertainty before fitting.
- Compare predictions only to independently measured target variables, and avoid treating model fit to these data as clinical validation.

## Acquisition and execution status

- ARDC metadata record opened and its full descriptive lines inspected: passed.
- Distinction from existing Kelp Figshare gastrocnemius cohort: established from separate DOI and record descriptions.
- Espace landing page / exact file manifest: inaccessible through this retrieval route.
- File version, byte sizes, checksums and file-level reuse terms: not verified.
- No dataset bytes downloaded; no checksum or parser run.
- No new numerical experiment or biological validation performed.
- No animation review or contact-mechanics experiment performed.

## Sources

- ARDC dataset record: https://researchdata.edu.au/multiscale-adaptations-hamstring-publication-dataset/3368223
- University of Queensland Espace item: https://espace.library.uq.edu.au/view/UQ%3Aa38a05d
- DOI: https://doi.org/10.48610/A38A05D
- Kelp et al. paper: https://doi.org/10.1152/japplphysiol.00080.2023
- Kelp et al. gastrocnemius data (existing, distinct cohort): https://doi.org/10.6084/m9.figshare.23164502
- UQ reuse terms: https://guides.library.uq.edu.au/deposit-your-data/license-reuse-data-agreement

## Scope

No original APK/source archive was downloaded or built. No production APK, production branch, release, animation or exercise guidance was modified. No external person was contacted and no money was spent.
