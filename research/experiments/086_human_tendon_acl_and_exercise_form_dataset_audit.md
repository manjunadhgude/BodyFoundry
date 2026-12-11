# B086 — Fresh human tendon, ACL and exercise-form benchmark audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: B085 report and live research ledger.

## New source findings

### 1. Human fresh-frozen foot tendon mechanics — University of Padua

Repository record: https://researchdata.cab.unipd.it/1897/
DOI: 10.25430/researchdata.cab.unipd.it.00001897
Dataset deposited 2026-08-02; page date 2026-07-30; metadata revision 2.
One 21 MB XLSX, visible to anyone, file-level CC BY 4.0.

The repository description says the workbook contains raw force, displacement and time measurements from tensile-to-failure and stress-relaxation tests on fresh-frozen human foot flexor and extensor tendons; collection period 2020–2024. This is a stronger human-tissue source than the previously screened porcine Leeds benchmark for tendon response, although fresh-frozen ex-vivo tissue is not in-vivo tendon function.

Direct file URL resolved from the repository page:
https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx

Attempted download through the available container downloader failed. No XLSX bytes, local checksum, sheet inventory, specimen count, units, or numerical observations were acquired. Do not infer these from the record description.

### 2. Human ACL viscoelastic dataset

Readioff (2021), “The role of proteoglycans in the viscoelastic behaviour of the anterior cruciate ligament,” Mendeley Data v1, DOI 10.17632/2bp2y5bk86.1:
https://data.mendeley.com/datasets/2bp2y5bk86/1

Record states CC BY 4.0 and describes biochemical and mechanical/statistical data, including raw tensile-machine data, creep, hysteresis, recovery, stress relaxation, stress-strain and tangent-modulus folders; control and proteoglycan-reduced specimen groups. This is a potentially useful ligament viscoelastic benchmark. Mendeley binary acquisition is not completed; B085's current OIDC/API access limitation applies. No file manifest, raw file, checksum or measured result obtained.

### 3. Good/bad form video dataset — seven exercises, three views

Sai Prashanth et al. (2026), Mendeley Data v3, DOI 10.17632/kgbb3yn47p.3:
https://data.mendeley.com/datasets/kgbb3yn47p/3

Record page states publication 2026-08-10, CC BY 4.0, 26 participants, seven exercises, smartphone recordings from front/side/diagonal views, and manually reviewed good/bad form labels. Exercises include bodyweight squat, push-up, bent-over row, curls, shoulder press, side bend and overhead triceps extension. Three alternative folder layouts contain identical videos.

Critical limitation: “manually reviewed” is stated, but reviewer qualifications, inter-rater agreement, fault-specific operational definitions and motion-capture/force-plate ground truth are not established by the inspected record. This is an observed-video classification/reconstruction candidate, not evidence that any BodyFoundry rendered animation has been independently reviewed or is safe instruction. Mendeley file download was not attempted because the current API requires the OIDC-compatible authorized path; no video bytes acquired.

### 4. Other exercise-form leads screened

- BigThree100: 101 people performing bench press, squat and deadlift with two cameras and wrist IMU; terms explicitly restrict use to non-commercial research/private purposes. Do not assume it is suitable for commercial redistribution: https://digital-media-lab.uni-bremen.de/BigThree100/ .
- MyDeadlift v1: 191 videos, seven participants, correct/rounded-back/knees-beyond-toes classes, side view, published subject-wise train/test split (five train participants, two test participants). Licence and raw download access were not verified: https://data.mendeley.com/datasets/w5prmmxyt9/1 .
- CFRep GitHub: deadlift/squat/double-under video clips and valid/invalid rep labels; repository licence and reviewer qualifications not verified in this audit: https://github.com/lc-leonardo/CFRep .
- UI-PRMD: synchronized Vicon/Kinect rehabilitation movements with correctly and incorrectly/suboptimally performed trials; not gym lifting and requires checking task relevance and file-level terms: https://zenodo.org/records/23104965 .

## Fresh release verification

Official GitHub Releases API queried on 2026-12-11. V21.0.0-research (published 2026-12-05T11:18:33Z, prerelease) is newest returned; V20.0.0-development (published 2026-12-04T19:04:54Z, prerelease) remains requested baseline. V21 release notes explicitly state all 16 synthetic continuous-gap configurations fail. V20 release notes describe 2,989/3,000 supported static Arm26 equilibrium states, 11 withheld, and 30 affine mesh volume-invariance checks; these are not in-vivo deformation validation. V21/V20 APK and source ZIP assets are metadata-listed, not downloaded or locally hashed in this run.

## Execution results

- Inspected B085 and live research ledger: completed.
- Inspected recursive research branch inventory: confirmed no raw biological source datasets in the branch.
- Opened Padua tendon record and confirmed file-level CC BY 4.0, 21 MB, anyone-visible XLSX: completed.
- Resolved Padua direct XLSX URL: completed.
- Attempted Padua XLSX download: failed in available container downloader.
- Inspected ACL dataset record and CC BY 4.0: completed.
- Inspected exercise dataset v3 and CC BY 4.0: completed.
- Parsed raw XLSX/video data, computed local hashes, ran tissue models, or reviewed BodyFoundry renders: not performed.
- No new numerical biomechanics validation is claimed.

## Interpretation and next gate

The most promising newly surfaced tendon source is the Padua 21 MB human foot-tendon workbook because it is explicitly visible to anyone and has a direct file URL plus CC BY 4.0. First obtain the actual XLSX via a working authorized/public repository route; then inspect workbook sheets, specimen IDs, dimensions, units, loading rates, relaxation protocol and raw-vs-processed status, hash the file, and only then implement specimen-held-out force–elongation/relaxation tests.

The ACL and seven-exercise datasets are new useful candidates, but their Mendeley file bytes remain blocked by the current API authentication environment. Do not treat manual good/bad labels as qualified expert review without annotator credentials/reliability evidence.

No APK/source archive downloaded or built; no production or animation changes; no external people contacted; no expenditure. All six acceptance gates remain open.
