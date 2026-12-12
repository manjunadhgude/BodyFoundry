# B109 — 2026 squat and squat-jump multimodal benchmark rights/provenance audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Fetched the full research ledger through B108 and the B108 report from `research/biomechanics-validation`. B108 already records Scherpereel et al. (2023), Georgia Tech SMARTech DOI 10.35090/gatech/70296; this checkpoint does not repeat it as a new discovery. Earlier synthetic contact/tangent tests remain numerical-only and do not establish measured human contact or tissue mechanics. The live GitHub Releases collection was not successfully revalidated in this run; V21.0.0-research remains only the last recorded newest prerelease, and V20 remains the requested baseline.

## New primary dataset: Lee & Lee (2026)
Paper: “A Multimodal Dataset of Full-Body Kinematics and Kinetics from Laboratory- and Wearable-Based Systems,” Scientific Data 13, 1309 (published 2026-06-06), DOI 10.1038/s41597-026-07595-4; PMID 42251026.
Dataset DOI: 10.5281/zenodo.17188465.

The peer-reviewed data descriptor reports 12 healthy young adults and 24 trials, including functional tasks such as squats, weight shifts and squat jumps alongside treadmill walking/running. The dataset includes:
- 45 anatomical optical markers and 17 IMUs;
- instrumented treadmill with measured GRFs, ground-reaction moments and CoP;
- pressure-sensing insoles (99 sensing elements per insole);
- C3D files with optical marker trajectories and treadmill force-plate data;
- MAT files with synchronized multimodal measurements and derived 15-segment biomechanical variables;
- author-provided MATLAB plotting, MAT-loading and cross-modality comparison scripts.

The paper describes a particularly useful independent measurement comparison: laboratory force-plate GRF/CoP versus pressure-insole GRF/CoP, and optical marker/cluster orientation versus IMU orientation. The C3D format is supported by OpenSim and open-source Biomechanical ToolKit (BTK)/Mokka, but no exact BTK/OpenSim version or pinned MATLAB script revision was established in this audit.

## Licence boundary — important
The paper itself is CC BY-NC-ND 4.0 (article licence). This is not evidence that the underlying Zenodo dataset has the same licence, nor that it is CC BY 4.0. Dataset file-level licence and third-party notices remain unverified because the Zenodo record could not be opened through the available retrieval interface. Do not ingest, redistribute, adapt, or use this dataset in production until the Zenodo record's own licence and file metadata are inspected. The dataset DOI is an access route, not proof of unrestricted reuse.

## Why this adds value beyond B108
B108's Scherpereel dataset remains the more direct squat/lunge source for force plates plus bilateral lower-limb EMG. Lee & Lee adds squat/squat-jump trials with full-body optical markers, 17 IMUs, instrumented treadmill GRMs/CoP and pressure insoles, making it a useful complementary benchmark for wearable-vs-laboratory contact-force consistency and whole-body kinematics. It does not measure muscle fascicle deformation, tendon/ligament strain, cartilage pressure, or loaded barbell squat mechanics. The cohort is small (12) and young; treadmill protocol limits generalization.

## Reproducible test candidate (not executed)
After file-level rights clearance and archive acquisition:
1. Pin Zenodo record version, exact file inventory, file sizes/checksums and trial metadata.
2. Select squat and squat-jump trials with both C3D/force plate and insole records.
3. Preserve native sample rates, coordinate axes, calibration and trial synchronization; do not use resampled data as raw measurements.
4. Compare measured insole vertical GRF and CoP against force-plate references over stance/task windows; report per-subject waveform RMSE, peak error, impulse error, CoP distance and missing samples.
5. Hold out entire participants; keep all trials from a participant in one fold.
6. Separately compare IMU orientation against marker-cluster reference orientation, reporting angular error with a documented rotation convention.
7. Treat supplied segment/joint variables as processed model outputs, not independent ground truth for the same model.

## Execution outcome
- Primary peer-reviewed paper and dataset DOI verified.
- Squat/squat-jump task and synchronized OMC/IMU/force-plate/insole data structure verified from the paper.
- Article licence verified as CC BY-NC-ND 4.0; dataset-specific Zenodo licence remains unverified.
- Zenodo landing record inaccessible to the retrieval interface; no archive bytes, exact dataset version, file list or checksums acquired.
- No numerical experiment executed; no validation score claimed.
- No source APK/archive build, production change, animation change, external contact or expenditure.

## Sources
- Primary paper: https://doi.org/10.1038/s41597-026-07595-4
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13572550/
- Dataset DOI: https://doi.org/10.5281/zenodo.17188465
- PubMed bibliographic record: https://pubmed.ncbi.nlm.nih.gov/42251026/
- Article licence evidence: https://www.nature.com/articles/s41597-026-07595-4_reference.pdf

No acceptance gate is closed by this provenance audit.
