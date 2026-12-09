# B044 — New open human knee multiaxial loading benchmark

Date: 2026-12-10
Branch: research/biomechanics-validation
Scope: integrated biomechanics/contact and ligament/tendon benchmark discovery. No tissue model validation claimed.

## Prior work inspected
- Read research/README.md, B042 and B043 directly from research/biomechanics-validation.
- Confirmed branch exists using GitHub branch search.
- B043 remains the latest inspected release/source checkpoint. Its official Releases API snapshot identified V21.0.0-research (published 2026-12-05) above V20.0.0-development. This run could not refresh the Releases API, so V21 is last previously verified, not freshly certified latest.

## New primary dataset: University of Bologna AMSActa 9129
- Title: In-Vitro Tibiofemoral Kinematics Dataset Under External Loading: Experimental Dataset for a Continuous Non-Linear Map of the Knee Response to Load.
- DOI: 10.6092/unibo/amsacta/9129.
- Current record deposited 2026-09-24; last modified 2026-09-25.
- Six fresh-frozen cadaveric lower limbs from five donors.
- Continuous tibiofemoral kinematics across full flexion range.
- Unloaded, monoaxial forces (anterior-posterior, proximal-distal, medial-lateral), torques (abduction-adduction, internal-external), plus combined-loading validation experiments.
- Custom cable-driven loading rig and stereophotogrammetric acquisition.
- Dataset archive listed as 4 MB; README 32 kB.
- Both archive and README explicitly CC BY 4.0.
- Direct archive path: https://amsacta.unibo.it/id/eprint/9129/3/KRLM_dataset_IT-BO_20260923_archive.zip
- README download path: https://amsacta.unibo.it/id/eprint/9129/2/KRLM_dataset_IT-BO_20260923_README.docx
- The 2026 record states it updates DOI 10.6092/unibo/amsacta/8903; changes are notation/references only and underlying data are unchanged.
- Primary record: https://amsacta.unibo.it/id/eprint/9129/

Why it matters: unlike a single-axis laxity curve, combined-load trials offer an empirical held-out test for a load-dependent knee kinematic map. This directly advances coupled biomechanics and ligament-constrained joint response. It does not directly measure cartilage contact pressure or muscle deformation.

## Acquisition result
- Opened and inspected the repository's primary record and exact version/license/metadata.
- Followed the 4 MB archive download link; web retrieval reported the URL inaccessible.
- Attempted direct container download; failed.
- No archive, README, raw measurements, file manifest or checksums acquired. No numerical experiment executed.
- Do not claim this dataset is locally downloaded or validated.

## Complementary human tendon/ligament source
Ashton et al., Am J Sports Med 2024;52(9):2391-2401, DOI 10.1177/03635465241260054, reports a dataset of 19 lower-limb tendons/ligaments from eight fresh-frozen human cadavers, including Achilles, patellar/quadriceps and ACL/PCL/MCL/LCL. Measures include ultrasound CSA, failure load, UTS, failure strain and elastic modulus. PubMed abstract: https://pubmed.ncbi.nlm.nih.gov/38910352/
The publisher lists a 149.46 kB XLSX supplement. The article page is marked restricted access and its supplement reuse rights are not clearly established as CC BY; therefore do not redistribute or ingest it into a public branch until the specific supplementary license/permission is verified. This is a candidate source, not a confirmed openly licensed raw dataset.

## Validation plan enabled by this discovery
1. Acquire AMSActa archive and verify its README, units, coordinate conventions, specimen IDs and checksums.
2. Reproduce unloaded flexion trajectories from raw kinematics.
3. Fit load-dependent response maps on monoaxial cases only.
4. Hold out combined-loading cases and specimens; report translational/rotational residuals by flexion angle and load direction.
5. Treat this as joint kinematics/load-response validation, not cartilage contact-pressure validation. Contact requires direct contact/pressure or independently measured force evidence.

## Evidence boundary
This is dataset discovery and access-path verification only. No muscle/tendon/ligament constitutive model, contact solver, animation, or clinical output was tested. No independent gym-form review was performed.

No APK, production release, or exercise animation modified. No external people contacted; no money spent.
