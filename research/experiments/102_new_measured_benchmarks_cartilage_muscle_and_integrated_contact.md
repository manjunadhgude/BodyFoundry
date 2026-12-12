# B102 — New measured benchmarks for cartilage, dynamic muscle and integrated contact

Date: 2026-12-12 (Asia/Kolkata). Research-only. No production changes.

## Prior state inspected
Read the current research ledger and B101 report. B101's Leg-3D-US acquisition remains blocked by DNS; its static 3D labels are not dynamic deformation evidence. Rechecked the official release collection: V21.0.0-research remains the newest returned prerelease, followed by V20.0.0-development. V20 remains the requested baseline. V21's published asset digests are metadata only; no release binary was downloaded.

## New primary benchmark discoveries

### 1. Cartilage creep duration dataset — direct experimental time series
- Seiferheld, Isaksson, Jönsson, Tanska & Andersen, Mendeley Data DOI 10.17632/xymm6fyfb4 (available 2025-03-24).
- 20 full-thickness bovine cartilage samples, 6 mm diameter, lateral femoral condyle, weight-bearing regions.
- Both confined and unconfined ex-vivo force-controlled creep compression.
- Instron 5944, 2 kN load cell; preload 0.05 MPa for 15 min; ramp to 1 MPa at 0.25 MPa/s; 5-hour creep at 10 Hz; 24-hour PBS recovery before retest.
- MAT struct contains configuration, sample, time, displacement, force and strain vectors; database also includes CSV raw recordings and MATLAB DataHandling.m extraction script.
- Access route: https://data.mendeley.com/datasets/xymm6fyfb4 (DOI resolves via https://doi.org/10.17632/xymm6fyfb4).
- Primary portal description: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/
- The portal describes the raw data and protocol; a specific reuse license was not exposed in the retrieved metadata. Do not redistribute or assume an open license until the Mendeley record/file terms are inspected.
- This is a strong measured viscoelastic creep benchmark, but bovine ex-vivo unconfined/confined samples do not alone validate human in-vivo joint contact or a full biphasic FE model.

### 2. Open-H-RF / PoliTO high-frame-rate muscle ultrasound
- In-vivo medial gastrocnemius imaging in 5 healthy volunteers, cyclical heel raises at 60/90/120 bpm and treadmill walking at 2/4/5 km/h.
- Verasonics Vantage 256, 128-element L11-5v probe, 500 fps, 9.6 s per acquisition.
- Provides raw RF, beamformed DAS/FDMAS images and UltraTimTrack fascicle tracks at 25/50/125 fps.
- Data card states CC BY 4.0; retain attribution and identify modifications.
- Data repository: https://huggingface.co/datasets/nvidia/Open-H-RF (PoliTO subset); upstream tracker: https://github.com/timvanderzee/UltraTimTrack.
- Data-card snapshot inspected at commit 1be6f7eb5f5f12d0feebda972121dec87c7377f9; an older indexed snapshot 0b13d9ed855418e9cbadb7887ace4b88be7aa507 states CC BY 4.0. Pin the actual dataset revision and verify its card before download.
- This improves the dynamic muscle evidence beyond static Leg-3D-US and the six-subject 60-fps Rosa dataset. It measures fascicle motion, not whole-muscle 3D deformation or force directly.

### 3. AddBiomechanics 1.0 — measured whole-body motion/contact benchmark
- Official dataset page: https://addbiomechanics.org/download_data.html
- Dataset 1.0 claims 273 participants, 15 source datasets, 12 laboratories, 9 activity types, 24M+ frames and 71.47 hours; 57.55 hours include ground-reaction-force data.
- Provides optical marker positions, GRF forces/moments, scaled skeleton inertial properties, joint kinematics, inverse-dynamics joint torques and COM kinematics.
- Core dataset is described as manually reviewed for quality/correctness; broader user-upload dataset is explicitly not manually reviewed.
- License stated by official page: CC BY 4.0.
- Direct archive route: http://archive.simtk.org/addbiomechanics/addbiomechanics.zip; official docs and example project linked from download page.
- Reported quality summary: marker error 2.17 ± 2.44 cm; linear residual 0.046 ± 0.027 BW against 0.05 BW threshold; angular residual 0.11 ± 0.02 BW·h against 0.1 BW·h threshold. These are source-reported dataset QC statistics, not BodyFoundry results.
- Strong benchmark for integrated motion/ground-contact force and inverse-dynamics consistency. It does not supply local cartilage contact pressure or ligament strain, and tasks/populations must be matched carefully.

### 4. Human foot tendon mechanical testing — newly surfaced access route, possible overlap
- Research Data Unipd record 10.25430/researchdata.cab.unipd.it.00001897; deposited 2026-08-02, modified 2026-08-03.
- Raw force, displacement and time from tensile-to-failure and stress-relaxation tests on fresh-frozen human flexor/extensor foot tendon specimens, collection period 2020–2024.
- Publicly visible XLSX file, 21 MB; record explicitly lists CC BY 4.0.
- Access: https://researchdata.cab.unipd.it/1897/ and file path https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx.
- Important deduplication: B050 already reports retrospective Fontanella tendon force-relaxation series. Because this new record has overlapping author/team and test type, treat it as a candidate source recovery/expanded release of prior B050 evidence, not an independent cohort, until specimen IDs and source data are compared. Do not count it as a new validation cohort.

## Reproducibility and acquisition result
- GitHub Releases API freshly returned V21.0.0-research (2026-12-05) then V20.0.0-development; both prereleases.
- Branch prior head: 45db8a0bcf38758abbc96367f4db4681084593e3 (B101).
- Network access from the execution container still fails DNS resolution (-3); TUM ZIP and these external archives were not downloaded in this run. Web metadata establishes file/access routes but not local binary integrity.
- Therefore no new numerical fit, force-curve reproduction, creep parameter estimation, contact validation, checksum or execution result is claimed.
- Cartilage reuse license is not yet confirmed; Open-H-RF revision must be pinned; AddBiomechanics source files need per-source attribution retained; tendon record may overlap B050.

## Highest-value next empirical work
1. Acquire the 21 MB Unipd tendon XLSX and compare specimen IDs/curves against the B050 Fontanella source before treating it as new.
2. Acquire the cartilage creep CSVs and fit confined/unconfined biphasic or poro-viscoelastic models on a subset, holding out complete specimens; report force/displacement time-series RMSE, normalized error, equilibrium strain and recovery.
3. Use a pinned Open-H-RF subset to compare fascicle-tracking implementation output against supplied UltraTimTrack trajectories, subject-held-out; do not infer 3D whole-muscle deformation.
4. Use AddBiomechanics 1.0 core data for subject-held-out GRF/joint-torque reconstruction and contact-force boundary checks; preserve original study IDs and CC BY attribution.

No external people were contacted, no money spent, no data redistributed, no APK built, no production code or animation modified. All six acceptance gates remain open.
