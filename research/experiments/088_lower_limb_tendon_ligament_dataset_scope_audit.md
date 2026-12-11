# B088 — Lower-limb human tendon/ligament benchmark provenance and scope audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: B087 report and current research ledger.

## New source-level clarification

The 2024 Ashton et al. lower-limb study is a directly relevant primary benchmark for both tendon and ligament tissue properties, and is more anatomically relevant to BodyFoundry's calf/knee scope than the 2026 upper-limb tendon paper.

Primary article: Ashton et al., “The Biomechanical, Biochemical, and Morphological Properties of 19 Human Cadaveric Lower Limb Tendons and Ligaments: An Open-Access Data Set,” American Journal of Sports Medicine 52(9), 2391–2401 (2024), DOI 10.1177/03635465241260054.
- PubMed: https://pubmed.ncbi.nlm.nih.gov/38910352/
- Full text/PDF: https://archiv.ub.uni-heidelberg.de/volltextserver/35302/1/10.1177_03635465241260054.pdf
- Dataset 1 DOI identified in the article's references: 10.7910/DVN/XUTODT
- Harvard collection: https://dataverse.harvard.edu/dataverse/human_musculoskeletal_tissue_datasets

The study includes 19 lower-limb tissue types from eight fresh-frozen human cadaver donors: Achilles, tibialis posterior/anterior, fibularis longus/brevis, flexor hallucis longus, extensor hallucis longus, plantaris, flexor digitorum longus; quadriceps, patellar, semitendinosus and gracilis tendons; and ACL, PCL, MCL and LCL, plus 10-mm graft sections of quadriceps/patellar tendon.

Reported outcomes include morphology (length, ultrasound CSA and axes), tensile failure load, UTS, failure strain, elastic modulus, sGAG and hydroxyproline. This is ex-vivo tensile-to-failure tissue characterization, not dynamic in-vivo tendon force, ligament recruitment during movement, or viscoelastic relaxation. The article is useful as a matched anatomical property reference; it cannot by itself validate joint-level ligament strain or exercise biomechanics.

The 2026 Blaker upper-limb study (DOI 10.1177/23259671261425673) explicitly states that its dataset complements the 2024 lower-limb study. Therefore the two papers should be treated as a related, consistently developed tissue-property program, not independent replications from unrelated laboratories. The 2026 article says 31 anatomical upper-limb tendon types; its methods report 246 tendons in the current study. These refer to distinct tissue categories versus total specimens and should not be conflated.

## Exact experimental method available from primary source

The 2026 upper-limb article methods specify Instron 8874, 25-kN load cell, 5% strain/s loading to failure, force/displacement at 100 Hz; cross-sectional area measured at the narrowest gauge region; strain gauge length defined at a 4-N threshold; UTS = force/CSA; modulus as maximum slope over a 2% strain window in the linear region. It explicitly excludes rotator cuff strain-based analysis due to short gauge length. These details are source-reported, not a BodyFoundry rerun.

Primary upper-limb article:
https://journals.sagepub.com/doi/10.1177/23259671261425673
Supplementary XLSX (426.28 kB) and DOCX (204.58 kB) are listed; supplementary materials inherit CC BY 4.0 from the open-access article. The separate Harvard dataset DOI is 10.7910/DVN/LXN3EH. The article reports 246 tendons in the current study and eight donors; the headline refers to 31 anatomical tendon types.

## Acquisition and execution status

- Reopened B087 and current ledger from the research branch.
- Retrieved primary 2024 lower-limb paper metadata and article details through public scholarly records.
- Identified the dataset DOI XUTODT and tissue coverage.
- Did not retrieve Harvard Dataverse file manifest or bytes; did not locally verify its licence, file checksums, or file-level structure.
- Did not download the 426.28-kB upper-limb supplementary XLSX.
- No stress-strain curves, specimen-level fits, failure-load recalculation, tendon model calibration, or ligament simulation was executed.
- No numerical validation result is claimed.
- No fresh GitHub release collection could be obtained through the available repository connector in this run; do not assert a newly verified latest-release status. V20 remains the requested baseline, and the APK/source archive was not built.

## What this changes

For ligament mechanics, prioritize the 2024 human lower-limb dataset's ACL/PCL/MCL/LCL specimen measurements and explicitly separate material tensile properties from in-joint ligament strain/recruitment. For tendon mechanics, the same dataset's Achilles and other lower-limb tendon data are more directly relevant to calf biomechanics than upper-limb tendon properties. Use the 2026 upper-limb supplementary data only as an additional property comparison, not as a surrogate for Achilles.

Before redistribution or numerical use, acquire the actual Harvard Dataverse record metadata, file manifest, terms/licence and file bytes; pin version, file ID and SHA-256. A specimen-level train/test split is required if fitting constitutive parameters. Do not split time samples from one specimen across train and test.

No APK build, production change, animation publication, independent animation review, external contact or expenditure. All six acceptance gates remain open.
