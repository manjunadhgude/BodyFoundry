# B083 — Direct-access tendon and cartilage benchmark screening

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: live research ledger through B082; B081 and B082 reports; official GitHub Releases API collection.

## Direction-changing finding

Two primary experimental datasets have openly listed, directly addressable raw data files and explicit file-level licences. This gives BodyFoundry better alternatives to the blocked Dryad OAuth route for tendon and cartilage work. The files were identified and their documentation inspected, but binary acquisition from this execution environment failed; no numerical experiment is claimed.

## Cartilage: Cartilage Creep Duration Dataset, latest v2

- Dataset DOI: https://doi.org/10.17632/xymm6fyfb4.2
- Version: 2, published 2025-03-24.
- Licence: CC BY 4.0 (Mendeley Data record).
- Primary article: https://doi.org/10.1016/j.jmbbm.2025.?? (repository links the paper; use DOI linked from record before citation in downstream work).
- Record: https://data.mendeley.com/datasets/xymm6fyfb4/2
- Dataset description and protocol: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/

Experimental design documented by Aalborg University:
- 20 full-thickness bovine cartilage specimens, 6 mm diameter, lateral femoral condyle weight-bearing region.
- Confined and unconfined creep compression.
- Instron 5944, 2 kN load cell.
- 0.05 MPa preload; creep ramp to 1 MPa; 5-hour hold.
- Force and displacement sampled at 10 Hz.
- Confined chamber: 6 mm piston, 6.2 mm chamber, porous plate; unconfined piston 12 mm.
- 24-hour PBS recovery between tests.
- Raw CSV recordings plus MATLAB struct `CreepDurationData.mat`; supplied MATLAB extraction script `DataHandling.m`.

This is a particularly useful measured benchmark for time-dependent cartilage compression, confined/unconfined comparison, relaxation/recovery and biphasic-model calibration. It is ex-vivo bovine tissue, not human in-vivo cartilage and not a direct joint-contact validation.

Primary evidence: Aalborg dataset description and Mendeley v2 record; the latter explicitly lists CC BY 4.0 and identifies v2 as latest. See https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/ and https://data.mendeley.com/datasets/xymm6fyfb4/2.

## Tendon: University of Leeds porcine tendon dataset

- DOI: https://doi.org/10.5518/1289
- Repository record: https://archive.researchdata.leeds.ac.uk/1062/
- Publication: https://doi.org/10.1016/j.jmbbm.2023.105671
- Licence: CC BY 4.0, explicitly listed at record and in README.
- Creator: Jacqueline Solis-Cordova; University of Leeds.
- README states experimental groups are native, decellularised and GAG-depleted porcine superflexor tendon.

Public file manifest:
- `README_Solis-Cordova_2023.txt`, 2 kB.
- `Compression.zip`, 6 MB, raw compressive loading data.
- `Ha_and_k.zip`, 464 kB, data used for aggregate modulus and permeability.
- `Tensile_data_for_all_groups.xlsx`, 22 kB, tensile parameters including strength and stress-relaxation testing.
- `GAG_quantification.xlsx`, 23 kB.

Direct repository file routes observed:
- https://archive.researchdata.leeds.ac.uk/1062/5/README_Solis-Cordova_2023.txt
- https://archive.researchdata.leeds.ac.uk/1062/1/Compression.zip
- https://archive.researchdata.leeds.ac.uk/1062/2/Ha_and_k.zip
- https://archive.researchdata.leeds.ac.uk/1062/3/Tensile_data_for_all_groups.xlsx
- https://archive.researchdata.leeds.ac.uk/1062/4/GAG_quantification.xlsx

The README was retrieved and read successfully. It confirms the groups, CC BY 4.0 terms, raw compression folder, aggregate modulus/permeability inputs, and tensile workbook containing strength and stress-relaxation parameters. The xlsx and ZIP binary routes were not retrievable by the available web/container downloaders in this run. Do not report their bytes as acquired.

This dataset is a strong tissue-level tendon mechanics candidate because it has tensile, compressive and relaxation data plus biochemical grouping. It is porcine superflexor tendon and treatment groups, not human Achilles in-vivo force–elongation.

## Additional Achilles 3D ultrasound candidate

Nuri et al. 2017 Dryad record:
https://datadryad.org/dataset/doi:10.5061/dryad.3n15h
Primary paper: https://doi.org/10.1242/jeb.159764
Five spreadsheets, total 78.12 kB, with longitudinal elongation, cross-sectional area and volume deformation/strain for whole, free and proximal Achilles tendon; ten adults with unilateral mid-portion Achilles tendinopathy performed repeated submaximal isometric plantarflexion contractions. Dryad page lists the five files and study design. A NLM catalogue mirror labels the dataset CC0, but the Dryad record's own visible page does not expose a clear per-file licence in the retrieved content; verify the current record/API licence before redistribution. This dataset supplies repeated-load 3D strain observations, not force–elongation curves.

## Actual acquisition attempts and failures

- Leeds README direct text route: retrieved successfully; content confirms provenance and licence.
- Leeds tensile XLSX direct URL: attempted via web click and container downloader; both failed.
- Leeds compression ZIP direct URL: attempted via web click; not accessible to web reader.
- No xlsx/ZIP local bytes, checksums or parsed observations obtained.
- Mendeley v2 raw file archive: record and full experimental protocol inspected; no file bytes acquired.
- No fitted tendon/cartilage model, measured error, or solver validation executed.

Do not infer that an openly listed URL means local acquisition succeeded.

## Fresh release check

Fetched https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=10 through the connected GitHub read API. Returned collection contains V21.0.0-research (published 2026-12-05T11:18:33Z) followed by V20.0.0-development (2026-12-04T19:04:54Z); V21 remains newest in the returned collection. Both are prereleases. V21 release notes say all 16 synthetic continuous-gap configurations fail. APK/source assets and published digests are metadata only; GitHub connector cannot download binaries. No local source build.

## Execution and next gate

This checkpoint adds two high-value primary datasets with exact versions/manifest/licences/access paths. It does not close either tissue validation gate. Next acquire the small Leeds tensile workbook and/or cartilage CSV archive using an environment capable of retrieving public repository binaries, verify hashes, inspect units/specimen IDs, and execute subject/specimen-level holdout tests. For cartilage, compare confined and unconfined creep curves and recovery; for tendon, separate native/decellularised/GAG-depleted groups and quantify stress-relaxation and compression/permeability responses. Pin software versions and retain raw-file hashes before fitting.

No external people contacted, no expenditure, no production APK/code changes, no animation publication or review. All six scientific acceptance gates remain open.
