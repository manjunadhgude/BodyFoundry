# B107 — AddBiomechanics 1.0 provenance and tissue-data rights audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the complete research ledger through B106 and the B106 report from research/biomechanics-validation. The ledger records earlier synthetic contact tests, tendon/ligament material-point audits, dynamic soleus ultrasound candidates, and the AddBiomechanics dataset as a source candidate; this checkpoint does not claim those are new discoveries. The research branch exists. A fresh browser retrieval of the Releases page failed, so no new latest-release assertion is made; V21.0.0-research is only the last recorded newest prerelease, V20 remains baseline.

## New provenance and rights clarification: AddBiomechanics 1.0
The official AddBiomechanics download page now exposes a direct archive route:
http://archive.simtk.org/addbiomechanics/addbiomechanics.zip
and identifies AddBiomechanics 1.0 as the high-quality core dataset. The page describes source datasets, per-subject scaled skeletons, physical properties (link masses/inertias), joint positions/velocities/accelerations, measured ground-contact forces, and inverse-dynamics joint torques. It explicitly distinguishes a manually reviewed high-quality core from a larger user-upload snapshot that is not manually reviewed. The core should be the first choice for reproducible integrated motion/contact validation; do not silently mix it with the unreviewed upload snapshot.

The primary dataset paper (AddBiomechanics Dataset: Capturing the Physics of Human Motion at Scale, 2025; PMC11948690) reports 273 subjects, >70 hours and >24 million frames. Official download page lists source cohorts and subject/hour contributions. The page states CC BY 4.0 for the downloadable dataset. The separate AddBiomechanics software is GPL v3.0; do not confuse software licence with data licence. Preserve original cohort attribution and the archive's own LICENSE.txt.

Access path: official download page https://addbiomechanics.org/download_data.html ; archive URL above; documentation https://nimblephysics.org/docs/working-with-addbiomechanics-data.html ; example implementation https://github.com/keenon/InferBiomechanics ; primary paper https://pmc.ncbi.nlm.nih.gov/articles/PMC11948690/ . Exact release snapshot/archive revision and checksum must be recorded after acquisition; the landing page currently identifies version 1.0 but does not provide a stable semantic version for every file in the aggregate archive.

## Ashton human tendon/ligament dataset rights correction
The 2024 Ashton et al. paper DOI 10.1177/03635465241260054 reports 19 human lower-limb tendons/ligaments from 8 fresh-frozen donors and measured morphology, failure load, UTS, failure strain and elastic modulus. The article landing page is marked Restricted access. Its own supplementary-material notice says supplemental files attached to non-open-access articles carry a non-exclusive licence and reuse permission must be requested from the copyright owner. Therefore the 149.46 KB supplementary XLSX must NOT be described as CC BY or unrestricted. The paper's “Open-Access Data Set” title/abstract does not override the explicit supplementary rights notice. The XLSX URL is exposed on the journal page, but the binary retrieval attempt failed; no file was acquired or redistributed. Harvard Dataverse DOI 10.7910/DVN/XUTODT still requires file-level rights verification before use.

## Acquisition / execution outcome
- AddBiomechanics archive URL and official data/software licence distinction verified from official pages.
- No archive download attempted: the archive is large and prior environment DNS failures make a speculative multi-hour transfer inappropriate.
- No checksums, extracted trials, numerical comparisons or model fits generated.
- Ashton XLSX direct retrieval failed; no raw tissue data acquired.
- No new biological validation or independent animation review.
- No APK/source archive build, production change, external contact or expenditure.

## Next executable benchmark
Acquire a small documented AddBiomechanics core subset (not the entire aggregate blindly), record exact archive snapshot and LICENSE.txt, then choose trials with measured GRFs and subject IDs. Hold out entire subjects; compare external wrench reconstruction and inverse-dynamics outputs against the dataset's supplied measured/processed references with coordinate conventions, force-plate calibration and residual metrics recorded. This validates integrated external-load consistency only; it does not validate local cartilage contact pressure or individual ligament strain.

## Sources
- Official dataset/download page: https://addbiomechanics.org/download_data.html
- Official software/data sharing licence statement: https://addbiomechanics.org/data_sharing_mission.html
- Primary dataset paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC11948690/
- AddBiomechanics documentation: https://nimblephysics.org/docs/working-with-addbiomechanics-data.html
- Example implementation: https://github.com/keenon/InferBiomechanics
- Ashton et al. primary paper/supplementary rights notice: https://journals.sagepub.com/doi/10.1177/03635465241260054
- Harvard Dataverse record: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/XUTODT

No acceptance gate is closed by this provenance audit.