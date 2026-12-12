# B107 — standardized human lower-limb tendon/ligament dataset access and scope audit

Date: 2026-12-12 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the research ledger through B106 and the complete B106 report from research/biomechanics-validation. Confirmed that B106 is a real repository commit (112054f699345500d00d216187fce657757f5f6c) and that the research branch exists. The prior ledger already mentioned Ashton et al. as an earlier candidate; this checkpoint advances that lead by resolving the primary paper's exact specimen/tissue scope, measured endpoints, supplemental-file path and rights caveat. It is not counted as an independent cohort from any Ashton-derived data already present in B050 or the University of Padua tendon spreadsheet until source-level deduplication is completed.

## New verified primary-source detail
Ashton DM et al., “The Biomechanical, Biochemical, and Morphological Properties of 19 Human Cadaveric Lower Limb Tendons and Ligaments: An Open-Access Data Set,” American Journal of Sports Medicine 52(9), 2391–2401 (2024), DOI 10.1177/03635465241260054; first published online 2024-06-23.

The primary paper reports 19 distinct lower-limb tendons/ligaments from 8 fresh-frozen human cadavers (5 male, 3 female; ages 49–65). Tissue list includes Achilles, tibialis posterior/anterior, fibularis longus/brevis, FHL, EHL, plantaris, FDL, quadriceps, patellar, semitendinosus, gracilis, ACL, PCL, MCL and LCL, plus contralateral quadriceps/patellar grafts. Outcomes include tissue length, ultrasound cross-sectional area and axes; failure load, ultimate tensile strength, failure strain and elastic modulus; sGAG and hydroxyproline. All tissues were sourced from the same donors and tested using consistent methodologies across outcomes. This is unusually useful for a harmonized human tissue comparison, but n=8 donors and ex-vivo baseline properties limit population generalization and do not provide in-vivo ligament strain during exercise.

Primary article page exposes a 149.46 KB XLSX supplementary file:
https://journals.sagepub.com/doi/suppl/10.1177/03635465241260054/suppl_file/sj-xlsx-1-ajs-10.1177_03635465241260054.xlsx
The paper also identifies the complete dataset as Harvard Dataverse DOI 10.7910/DVN/XUTODT (Appendix 3). Dataverse landing page:
https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/XUTODT

Important rights correction: the journal page labels the article “Restricted access”. Its supplementary-material policy states that for non-open-access articles, supplementary material carries a non-exclusive license and permission requests for reuse are to be directed to the copyright owner. Therefore do NOT infer CC BY or unrestricted redistribution rights for the XLSX from the paper's phrase “open-access data set”. The Dataverse record's own file-level terms/license must be inspected independently before reuse. This checkpoint does not redistribute the XLSX or any data.

## Reproducible use gate
Before any fitting:
1. Retrieve Dataverse metadata and file list; record persistent dataset version, file IDs, sizes, file-level terms and checksums.
2. Compare the Dataverse files against the SAGE XLSX and the earlier Padua spreadsheet/B050 Ashton records to avoid duplicate cohorts or copied summaries.
3. Extract donor and tissue IDs, test mode, dimensions, units, loading rate/preconditioning and failure criteria.
4. Keep donor-level grouped holdouts; never split tissue measurements from one donor across training and test if the goal is donor generalization.
5. Evaluate tendon and ligament endpoints separately; do not treat ultimate tensile failure data as a cyclic force–elongation or viscoelastic time-series benchmark.
6. Report n=8 donor limitations and ex-vivo/cadaveric scope.

## Access and execution
The SAGE article page was retrieved and its primary methods/results and supplemental-material links inspected. The supplementary XLSX link is exposed with size 149.46 KB, but the web retrieval tool rejected the binary URL. The Harvard Dataverse landing URL could not be opened in this environment. No XLSX/Dataverse bytes, checksums, file IDs, exact data-file version, or numerical tissue metrics were obtained. No model fitting or experiment was run. The article itself is restricted access. No code or weights copied.

## Sources
- Primary paper: https://journals.sagepub.com/doi/10.1177/03635465241260054
- PubMed record: https://pubmed.ncbi.nlm.nih.gov/38910352/
- Harvard Dataverse DOI: https://doi.org/10.7910/DVN/XUTODT
- SAGE supplementary XLSX: https://journals.sagepub.com/doi/suppl/10.1177/03635465241260054/suppl_file/sj-xlsx-1-ajs-10.1177_03635465241260054.xlsx
- SAGE supplemental reuse policy is linked from the primary paper page.

## Result and limits
New verified benchmark scope and direct access routes for both tendon and ligament mechanics. No empirical validation score, parameter estimate or animation review. No fresh GitHub release listing was obtained in this checkpoint, so no latest-release claim is made. V20 remains the requested baseline; no APK/source archive was downloaded or built. No production or animation changes, external contact or expenditure. All six acceptance gates remain open.
