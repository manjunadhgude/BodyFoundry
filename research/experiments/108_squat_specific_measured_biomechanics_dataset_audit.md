# B108 — squat-specific measured biomechanics benchmark provenance audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the full research ledger through B107 and the B107 report from research/biomechanics-validation. The ledger already lists AddBiomechanics 1.0 and its 15 source cohorts; this checkpoint does not count that dataset as a new discovery. The prior synthetic contact/tangent experiments remain numerical-only and do not close biological validation. Fresh access to the BodyFoundry Releases page failed in this run; V21.0.0-research is only the last recorded newest prerelease, not freshly verified. V20 remains the requested baseline.

## New primary measured benchmark: Scherpereel et al. (2023)
Paper: “A human lower-limb biomechanics and wearable sensors dataset during cyclic and non-cyclic activities,” Scientific Data 10, 924, DOI 10.1038/s41597-023-02840-6.
Dataset DOI: 10.35090/gatech/70296 (Georgia Tech SMARTech).
The primary paper reports 12 healthy young adults (18–30 years), 20 non-cyclic and 11 cyclic activities. Non-cyclic tasks include squatting, lunging, cutting, jumping and sit-to-stand. Data modalities include raw optical marker motion capture, processed inverse kinematics/dynamics, force-plate kinetics, IMUs and synchronized bilateral EMG from eight muscles per leg (including medial gastrocnemius, tibialis anterior, vastus lateralis, rectus femoris, biceps femoris, gracilis, gluteus medius and gluteus maximus).
Acquisition specifics reported by the paper: motion capture 200 Hz; force plates 1,000 Hz; force-plate signals low-pass filtered at 20 Hz with a fifth-order zero-lag Butterworth filter and values below 20 N clamped to zero. Marker trajectories are low-pass filtered at 6 Hz with a fifth-order zero-lag Butterworth filter. Data records are separated into Processed Data, Raw Data, C3Ds and Segmentation folders. These are author-reported acquisition/processing details, not BodyFoundry measurements.
The article and dataset are openly available. Dataset licence is CC BY 4.0, corroborated by the Georgia Tech dataset DOI citation and independent open-dataset catalogue; preserve attribution. The exact SMARTech file version, file inventory, archive size and checksums were not exposed by accessible retrieval and remain to be pinned after download.
Access: https://doi.org/10.35090/gatech/70296 ; paper https://doi.org/10.1038/s41597-023-02840-6 ; primary full text https://pmc.ncbi.nlm.nih.gov/articles/PMC10740031/ ; Georgia Tech lab dataset page https://www.epic.gatech.edu/a-human-lower-limb-biomechanics-and-wearable-sensors-dataset-during-cyclic-and-non-cyclic-activities/ .
The paper says code for virtual IMU simulation, plotting and task grouping is included in the dataset's code folder. No separately pinned code release or dependency lock was verified in this audit.

## Why this is a better task-specific complement
AddBiomechanics 1.0 remains the larger, manually reviewed, multi-cohort core benchmark for standardized whole-body dynamics and GRFs. Scherpereel provides a much smaller but task-rich and sensor-synchronized cohort with explicit squat/lunge tasks, raw C3D, force plates and bilateral EMG. It is therefore a more direct initial target for a squat/lunge external-load and muscle-activation consistency benchmark, while AddBiomechanics remains the scale/generalization benchmark. It does not directly measure muscle fascicle deformation, tendon strain, ligament strain or cartilage contact pressure. The cohort is small and young; report subject-level uncertainty and do not generalize clinically.

## Reproducible benchmark gates (not yet executed)
1. Download dataset from the DOI landing record; save landing-page metadata, exact file list, per-file hashes and CC BY 4.0 attribution.
2. Select only squat and lunge trials with valid force-plate, marker and EMG channels; preserve subject IDs.
3. Check synchronization and native sample rates before resampling; do not treat simulated IMUs/insoles as measured sensors.
4. Recompute body-weight-normalized vertical GRF, bilateral load share only where separate plates/assignments support it, and compare against supplied processed inverse-dynamics joint moments after matching coordinate systems and filtering.
5. Hold out whole participants, not trials or time windows. Report per-subject force/moment waveform RMSE, peak magnitude/time error, impulse error, EMG activation timing only as a descriptive cross-modal signal (not direct force), and missing/failed trials.
6. Keep this as external kinetics / joint-moment validation. It cannot validate local cartilage pressure or tissue strain.

## Execution outcome
- Primary paper and dataset DOI identified and checked.
- CC BY 4.0 attribution identified.
- Raw C3D/processed/force plate/EMG modality and sample-rate/filter details extracted from the primary paper.
- SMARTech dataset landing page could not be opened by the available retrieval interface; no archive bytes, exact file version, file hashes or numerical measurements acquired.
- No experiment executed and no biological validation claimed.
- No source APK/archive build, production change, animation change, external contact or expenditure.

## Sources
- Primary paper: https://doi.org/10.1038/s41597-023-02840-6
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10740031/
- Dataset DOI: https://doi.org/10.35090/gatech/70296
- Georgia Tech dataset page: https://www.epic.gatech.edu/a-human-lower-limb-biomechanics-and-wearable-sensors-dataset-during-cyclic-and-non-cyclic-activities/
- Georgia Tech open-source dataset index: https://www.epic.gatech.edu/open-source-data-models/
- Dataset licence corroboration: https://movetrics.com/analyzer/datasets/

No acceptance gate is closed by this provenance audit.
