# B087 — New human tendon and synchronized fitness-motion reference datasets

Date: 2026-12-11 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent inspected: B086 report and current research ledger at 00f2da8d3d51cba2ca0835cc6a0d1e61d66ab815.

## 1. New 2026 human upper-limb tendon reference

Blaker et al., “The Biomechanical, Biochemical, and Morphological Properties of 31 Human Cadaveric Upper Limb Tendons: An Open Access Data Set,” Orthopaedic Journal of Sports Medicine, first published 2026-04-02, DOI 10.1177/23259671261425673:
https://doi.org/10.1177/23259671261425673

Primary article was opened and methods/results inspected. Eight fresh-frozen human cadaver donors (3 female, 5 male, ages 49–65) supplied 31 anatomically distinct upper-limb tendon types (shoulder, elbow, wrist, fingers and thumb). Mechanical testing: Instron 8874, 25-kN load cell, 5% strain/s, force and crosshead displacement at 100 Hz; tensile loading to failure. Reported outcomes include tendon length, ultrasound cross-sectional area and axes, failure load, ultimate tensile strength, failure strain, elastic modulus, sGAG and hydroxyproline. The paper states additional generated/analysed data are openly available as datasets 1 and 2 in Harvard Dataverse; dataset 2 DOI 10.7910/DVN/LXN3EH.

The paper reports region-level reference summaries including mean failure loads: shoulder 2045.14 N, elbow 1166.17 N, wrist 1115.12 N, finger 663.67 N, thumb 718.36 N; mean UTS for elbow/wrist/finger/thumb 85.16/88.37/93.83/97.22 MPa; regional mean elastic modulus LHBT 623.45 MPa, elbow 629.59 MPa, wrist 698.32 MPa, fingers 723.52 MPa, thumb 798.88 MPa. These are published summaries, not independent BodyFoundry calculations. The article notes the work is quasistatic and does not provide dynamic viscoelastic testing; it is not a substitute for the Padua stress-relaxation workbook or Achilles in-vivo data.

The article's supplementary XLSX (426.28 kB) and DOCX (204.58 kB) are explicitly listed. The journal states supplementary materials inherit the CC BY licence for open-access articles; the article is CC BY 4.0. The data are small enough to be a practical acquisition candidate. Exact access:
- Article and supplementary files: https://journals.sagepub.com/doi/10.1177/23259671261425673
- Harvard Dataverse dataset 2: https://doi.org/10.7910/DVN/LXN3EH
- Article's dataset 1/2 Dataverse collection: https://dataverse.harvard.edu/dataverse/human_musculoskeletal_tissue_datasets-tendon-ligament

Critical limitations: cadaveric upper-limb tendons, not living exercise response; donor count is eight; quasi-static failure test only; rotator cuff strain outcomes excluded due to short gauge lengths; not a direct Achilles/calf model. The article itself flags lack of dynamic viscoelastic testing. Do not transfer its parameters to lower-limb tendon without validation.

## 2. New synchronized marker-based/markerless fitness-motion benchmark

Zenodo record 18399031, v2, DOI 10.5281/zenodo.18399031:
https://zenodo.org/records/18399031

Record published 2026-01-26, modified 2026-07-12. 21 male university physical-education students; synchronous OptiTrack marker-based reference (7 cameras, 120 Hz) and two-smartphone markerless capture (30 Hz). Seven activities include squats and lunges plus walking, running, high knees and jumping jacks. Raw optical marker coordinates are supplied in C3D as ground truth with synchronized video data. Record licence CC BY 4.0.

Exact record manifest and published MD5:
- 01_participant_metadata.zip — 10.3 kB — 394dda1748369c139bd9d2d5b86b8268
- 02_marker_based_data.zip — 654.2 MB — b86d930761d3cd85105376559f6e1880
- 03_markerless_data.zip — 485.8 MB — cb3a5d235bf847196466adac8281e754
- 04_code_and_model_data.zip — 45.4 kB — 99d4e165a3805fcc71e3e745fc95b741

This is a high-value independent kinematic benchmark for observed squat/lunge motion reconstruction and markerless-vs-optical joint/marker error. It contains no force plates or EMG in the inspected record; it therefore cannot validate joint loads, tissue stress, contact forces, or safe form. Cohort is all male and university physical-education students, limiting generalization.

## 3. Incorrect/suboptimal movement reference: UI-PRMD clarified

Zenodo UI-PRMD record 23104965, v1.0, DOI 10.5281/zenodo.23104965:
https://zenodo.org/records/23104965

Record describes 10 healthy subjects, 10 repetitions of 10 rehabilitation movements, simultaneous Vicon and Kinect, correct and intentionally incorrect/suboptimal recordings. Files include Incorrect Movements.zip (277.9 MB), Incorrect Segmented Movements.zip (213.5 MB), Movements.zip (271.2 MB), Segmented Movements.zip (207.0 MB), Reduced Data.zip (287.6 MB), README (8.0 kB) and UI-PRMD Visualize.zip (255.3 kB). Zenodo landing page lists file MD5 values, but its rights/licence field was blank in the inspected view. The original UI-PRMD project website states PDDL v1.0; confirm that exact licence applies to the current Zenodo deposit and files before redistribution.

UI-PRMD is rehabilitation movement, not loaded gym lifting. It is useful for testing movement-error representation and synchronized Vicon/Kinect kinematics, but does not independently validate BodyFoundry incorrect-form renders or certify safety.

## 4. Acquisition attempts and failures

- Attempted direct download of the 21 MB Padua human foot tendon XLSX again: failed in available container downloader; no bytes or local hash.
- Attempted the small UI-PRMD Visualize ZIP (255.3 kB) from the Zenodo file URL: failed in available container downloader.
- The 2026 OptiTrack/smartphone record's manifest is accessible in the web record, but no archive bytes were acquired.
- The 426.28 kB Sage supplementary XLSX/Dataverse files were identified, but no local file download, hash or sheet parsing was performed in this run.
- No new executable biomechanics experiment, model fit, pose-error calculation or numerical validation was run. Published summary statistics above are reported as source findings only.

## 5. Fresh official release verification

Queried official GitHub Releases API on 2026-12-11. V21.0.0-research, published 2026-12-05T11:18:33Z, remains the newest returned release; V20.0.0-development, published 2026-12-04T19:04:54Z, remains the requested baseline. Both are prereleases. V21 APK: 233,802,584 bytes, published SHA-256 a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147. V21 source ZIP: 220,406,092 bytes, published SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. These are GitHub release metadata digests, not locally recomputed hashes; binaries were not downloaded. No production release change.

## 6. Next experiment gate

Highest-value small-file path: acquire Sage's 426.28 kB supplementary XLSX and inspect its sheets, donor IDs, tendon names, units, inclusion/exclusion and summary-vs-raw status. If the workbook is summary-only, use it only for reproducing published tables, not training or specimen-level validation. For actual markerless motion testing, obtain Zenodo 18399031 metadata and one participant's synchronized C3D/phone data, verify the published MD5, establish coordinate conventions/time synchronization, and compute markerless-vs-OptiTrack joint/marker error on held-out participants. No force/contact inference from kinematics alone.

No APK/source build, production change, rendered-animation publication, independent animation review, external contact or expenditure. All six acceptance gates remain open.
