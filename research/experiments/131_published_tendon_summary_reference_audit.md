# B131 — published human tendon summary reference audit

Date: 2026-12-14. Research-only. No production or exercise guidance.

## New source-level extraction
A fresh full-text search of Blaker et al. (2026), *Orthopaedic Journal of Sports Medicine*, DOI 10.1177/23259671261425673, exposed the regional summary values needed to construct a transparent, source-derived reference fixture. The paper reports five regional mean elastic moduli (MPa): shoulder 623.45, elbow 629.59, wrist 698.32, fingers 723.52, thumb 798.88. It reports regional mean UTS (MPa): 32.83, 85.16, 88.37, 93.83, 97.22. Mean failure strains (%) are 17.45, 19.41, 17.82, 17.82, 16.03 respectively. These are published regional means, not specimen-level rows.

## Reproducible arithmetic check
Added `131_published_tendon_summary_reference_audit.py`, standard-library only. Executed locally with Python 3. Results:
- Five region records and all positive finite summary values: PASS.
- Elastic-modulus max/min ratio: 1.281385836875451 (range 175.43 MPa): PASS.
- UTS max/min ratio: 2.961315869631435 (range 64.39 MPa): PASS.

The nearly 3-fold regional UTS spread alongside a 1.28-fold modulus spread is a useful warning against assigning one undifferentiated tensile failure-strength parameter across all appendicular tendon regions. It is not proof that one constitutive model cannot fit all tissues; specimen distributions, orientations, geometry, strain-rate, test setup and uncertainty must be considered. No model was fitted.

## Statistical and cohort limitations re-confirmed from primary full text
The paper says 246 tendon samples were included in statistical analyses, although the cohort comprises 8 donors and 31 anatomical tendon types. Mixed-effects models included a random donor intercept. The authors explicitly state that only 8 donors precluded adequate adjustment for age/sex. Therefore 246 is not an independent-person sample size; donor clustering must be preserved. The 2024 lower-limb dataset is explicitly the same eight-donor cohort, not independent replication.

## Data acquisition
The Harvard Dataverse DOI 10.7910/DVN/LXN3EH and publisher supplement are confirmed by the paper. Publisher lists XLSX 426.28 KB and DOCX 204.58 KB; OA article supplements inherit CC BY 4.0. Dataverse retrieval returned browser/robot verification, and the direct SAGE supplement URL was inaccessible to the available web reader. Container DNS also failed, so no XLSX bytes or hash were acquired. No raw specimen data were analyzed. The separate time-series Padua workbook remains the appropriate candidate for relaxation curves, not these tensile-to-failure summaries.

## Exact execution scope
Python 3, standard library only; script is self-contained and pins the transcription values and expected arithmetic outputs. This is a reproducible published-summary transcription/arithmetic audit, not a raw-data rerun, constitutive calibration, empirical model validation or clinical evidence.

## Six priorities
- Muscle deformation: no new empirical result.
- Tendon: source-derived regional reference fixture and heterogeneity audit added; raw specimen workbook and rate-dependent curves still unavailable.
- Ligament: no new ligament model validation.
- Cartilage: no new measured-data result.
- Incorrect-form animations: no rendered animation independently reviewed.
- Integrated biomechanics/contact: no new FE solver execution.

No APK/source archive was downloaded or built. No production release or animation changed. No external person was contacted and no money was spent.

## Sources
- Blaker et al. 2026 full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13051129/
- Publisher article and supplement listing: https://doi.org/10.1177/23259671261425673
- Upper-limb Dataset 2: https://doi.org/10.7910/DVN/LXN3EH
- Ashton et al. 2024 lower-limb study: https://doi.org/10.1177/03635465241260054
