# B089 — executable biphasic-cartilage benchmark and specimen-specific knee contact audit

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Baseline: V20.0.0-development; no production files changed.

## New primary resource: DaRUS DARUS-4729 v1.0

Dataset: Egli et al., “Sensitivity analyses and parameter fitting of biphasic articular cartilage model” (2025), DOI 10.18419/DARUS-4729, version 1.0, published 2025-07-24.
Record: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4729
Primary article: https://doi.org/10.1016/j.actbio.2025.07.043

The record describes experiments plus parameter identification, sensitivity analyses and biphasic FEBio simulations for uniaxial tension, confined compression and biaxial tension. It provides the used FEBio program, input files, generated results, Python scripts and run instructions. This is materially more reproducible than a dataset that only supplies outcome tables.

Exact implementation version: FEBio 4.2 (the record links the v4.2 source tag). The bundled FEBio program includes additional user files and is LGPL-3.0; upstream FEBio is MIT. Included Intel OpenMP runtime is BSD-3-Clause. SALib is MIT; supplied morrisPlots.py scripts are CC-BY 4.0; the remaining dataset files are CC-BY 4.0. Dataset-level terms are custom terms, not a blanket CC-BY licence. Check each component's stated terms before copying or redistributing.

The public file listing exposes 409 files. Selected small, actionable entries:
- BVPs.pdf, 413.4 KB, public, MD5 b63353ba2129bc0350ac4ee7db75fa81.
- height_var_paras.py, 2.0 KB, public, MD5 96a037437d015f84fe8035866b24a866.
- LICENSE.txt, 2.4 KB, public, MD5 8f62c73bb1b26cae84a5b5f93cf03f48.
- readme_general.txt, 1.6 KB, public, MD5 db50462590ad6f35fcdad4baca0c30ea.
- readme_SA_CC.txt, 2.0 KB, public, MD5 dee433226ddb83a3905656f9b3b64b62.
- requirements.txt, 177 B, public, MD5 8b49b6b1080dc92bf54639b035ad07c4.
- FEBio.7z, 37.1 MB, public, MD5 2d3eae1108eec8daa23cd363525d026f.
- SA_CC.zip, 755.8 MB, public, MD5 4a13d40370bac94126daf19613fb65d1.
- SA_UT.zip, 907.17 MB, public, MD5 71c87d894f08f00b28c13fc7f676b478.

Small files can be fetched individually through the DaRUS Dataverse file endpoint; the page explicitly warns the full 409-file package is too large and recommends individual file selection/API. The inspected HTML exposed the endpoint prefix https://darus.uni-stuttgart.de/api/access/datafile/ and the individual file IDs in the record. This run did not retrieve the file bytes, so published MD5 values are not local verification.

## New specimen-specific integrated knee benchmark

Chokhandre et al. (2021), “Specimen specific imaging and joint mechanical testing data for next generation virtual knees”, Data in Brief 35, 106824, DOI 10.1016/j.dib.2021.106824; dataset DOI 10.18735/4e78-1311.
Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC7890148/
Project: https://simtk.org/projects/openknee

Eight cadaver knee specimens are described. Available modalities include MRI (.nii), raw mechanical tests (.tdms), patellofemoral pressure (.csv), figures/tables and Python scripts. The tibiofemoral and patellofemoral experiments used a six-degree-of-freedom parallel robot; patellofemoral pressure used a Tekscan 5051 sensor (8.27 MPa range). The paper is CC BY. This offers a rare path to specimen-matched anatomy, joint mechanics and pressure/contact observations; it is not a healthy in-vivo exercise cohort. The Open Knee(s) project/data should be checked for file-level access terms and matching specimen identifiers before model validation.

## Experimental and software implications

1. Cartilage: use the DaRUS experimental confined-compression and tension records to reproduce the authors' parameter-identification workflow. Split by independent specimen/experiment, not by time samples. Report force/displacement/pressure residuals, parameter uncertainty and mesh/time-step sensitivity.
2. Integrated contact: use Open Knee(s) specimen-matched geometry, robot boundary conditions and pressure observations. Do not treat the pressure sensor's 8.27 MPa range as a target or expected contact pressure.
3. Tendon/ligament: DaRUS is cartilage-focused; Ashton lower-limb cadaveric tensile data (B088) remains the relevant separate material-property source. Do not infer ligament recruitment from cartilage or isolated tendon tests.
4. No direct muscle-deformation or independently reviewed gym-animation acceptance evidence was added in this checkpoint.

## Execution status

- Prior B088 report and research ledger inspected.
- Research branch head before this report: 5cda2fece4cd771bebca20e76743a1992b97378e.
- DaRUS record, exact FEBio version, terms, public file manifest, file sizes and published MD5s inspected.
- Open Knee(s) primary paper inspected for cohort, formats, instruments and CC BY paper licence.
- No dataset bytes downloaded; no local checksum computed.
- No FEBio executable or experimental curve fit run.
- No numerical biological validation score claimed.
- No APK/source archive built; no production or animation change.
- All six acceptance gates remain open.

## Sources

- DaRUS record and file manifest: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4729
- DaRUS dataset descriptor: https://doi.org/10.46298/jodakiss.17729
- Primary cartilage article: https://doi.org/10.1016/j.actbio.2025.07.043
- Open Knee(s) data paper: https://doi.org/10.1016/j.dib.2021.106824
- Open Knee(s) dataset DOI: https://doi.org/10.18735/4e78-1311
