# B130 — paired upper/lower-limb human tendon–ligament cohort audit

Date: 2026-12-14. Research-only; no production or exercise guidance.

## Prior state inspected
Re-read the live research ledger through B129, B129 human tissue/geometry audit, B128 exact quadratic segment-gap primitive and report. The branch `research/biomechanics-validation` exists. B128 remains a geometry-specific analytical primitive only; no finite-element equilibrium or tissue validation is implied.

## New primary-source finding
Blaker et al., *Orthopaedic Journal of Sports Medicine* (first published 2026-04-02), DOI 10.1177/23259671261425673, reports 31 anatomically distinct upper-limb tendons from 8 fresh-frozen human cadaver donors (3 female, 5 male; age 49–65). Outcomes: tissue length, ultrasound cross-sectional area and axes, failure load, ultimate tensile strength, failure strain, elastic modulus, sGAG and hydroxyproline. Force and displacement were recorded at 100 Hz during tensile-to-failure testing at 5% strain/s. ImageJ 1.53t and Stata SE 15.1 are named; G*Power 3.1 was used for a priori power analysis. The paper reports 246 tendons in its statistical analyses, reflecting repeated tissue/donor-level measurements, not 246 independent donors.

The paper explicitly states that its upper-limb dataset complements the earlier Ashton et al. 2024 lower-limb study (DOI 10.1177/03635465241260054), using the same donor cohort and consistent methods. Its clinical-relevance section says the combined datasets contain 48 unique appendicular tendons and ligaments sourced from the same donors. This is a linked anatomical extension, not an independent donor replication cohort. Donor-level dependence must be retained across both papers; do not treat upper- and lower-limb rows as independent populations or perform random tissue-row train/test splits.

### Exact data and rights
- Upper-limb dataset: Harvard Dataverse Dataset 2, DOI 10.7910/DVN/LXN3EH (linked from the paper's “all data generated and analyzed” statement).
- Paper supplementary workbook: `sj-xlsx-2-ojs-10.1177_23259671261425673.xlsx`, 426.28 KB, plus DOCX 204.58 KB.
- The article is explicitly Open Access under CC BY 4.0; its publisher page states that supplementary material for Open Access articles carries the same Creative Commons licence. Attribution and source citation are required.
- Harvard Dataverse collection named in the paper: https://dataverse.harvard.edu/dataverse/human_musculoskeletal_tissue_datasets-tendon-ligament
- Dataverse page/API retrieval in this run returned a JavaScript/robot verification page, so no actual workbook bytes, file checksum, version metadata or specimen-level rows were obtained. The publisher lists the supplement and its size but this run did not retrieve the XLSX binary.
- Lower-limb dataset 1: DOI 10.7910/DVN/XUTODT (identified in the 2024 paper's dataset citation). Its exact file licence and binary were not re-audited in this run.

### Relevance and boundary
This is a strong common-method reference for tissue-specific failure properties and morphology across lower-limb tendons/ligaments and upper-limb tendons. The lower-limb paper includes ACL, PCL, MCL and LCL. The upper-limb paper extends shoulder, elbow, wrist, hand and digit tendons. However, the studies report summary mechanical outcomes and tensile-to-failure testing; they do not, from the inspected primary methods, establish cyclic loading, viscoelastic relaxation histories or a complete force–elongation time series suitable for calibrating rate-dependent tendon/ligament models. The separate 2026 Unipd foot-tendon workbook remains the better candidate for raw force/displacement/time and stress-relaxation curves, but its 21 MB download remains blocked.

## Reproducibility / quantitative checks
No new specimen-level numerical analysis was possible because the workbook binaries were not acquired. No new model fit, accuracy result, or FE simulation is claimed.

A donor-aware data plan is now explicit:
1. Preserve donor ID and limb side across both datasets.
2. Keep tissue type and source paper as separate factors.
3. Do not split tissues randomly across train/test.
4. For descriptive comparison, report donor-clustered estimates and leave-one-donor-out sensitivity (8 donor clusters; uncertainty remains large).
5. Treat failure endpoints as quasi-static/monotonic tensile evidence only; do not infer stress relaxation or cyclic hysteresis from modulus/failure summaries.

## Release state
The GitHub Releases page/API could not be freshly retrieved in this run. The last verified state in the research ledger remains V21.0.0-research (published 2026-12-05, prerelease) and V20.0.0-development as the requested baseline. No newer release is asserted.

## Six priorities
- Muscle deformation: no new empirical result.
- Tendon mechanics: linked upper/lower limb donor cohort and upper-limb outcomes now explicitly audited; raw workbook acquisition and time-dependent validation remain open.
- Ligament mechanics: lower-limb ACL/PCL/MCL/LCL remain in the 2024 common-method dataset; no new ligament model validation.
- Cartilage: no new measured-data result.
- Incorrect-form animations: no actual rendered animation was independently reviewed.
- Integrated biomechanics/contact: no new FE contact equilibrium experiment.

No APK/source archive was downloaded or built. No production release or animation changed. No external person was contacted and no money was spent.

## Primary sources
- Blaker et al. 2026: https://doi.org/10.1177/23259671261425673
- Upper-limb Dataset 2: https://doi.org/10.7910/DVN/LXN3EH
- Ashton et al. 2024: https://doi.org/10.1177/03635465241260054
- Lower-limb Dataset 1: https://doi.org/10.7910/DVN/XUTODT
