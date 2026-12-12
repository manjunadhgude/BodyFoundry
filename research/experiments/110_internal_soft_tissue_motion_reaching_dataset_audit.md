# B110 — synchronized internal soft-tissue motion dataset and code provenance audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Fetched the current research ledger through B109 and the complete B109 report from `research/biomechanics-validation`. B109 already covers the Lee & Lee squat/squat-jump wearable-vs-laboratory dataset; B110 does not repeat it. The ledger's prior muscle evidence includes Rosa soleus ultrasound (2D fascicle tracking) and Open-H-RF gastrocnemius ultrasound. B110 adds a distinct upper-arm dataset with synchronized internal tissue point motion, optical motion capture, EMG and accelerometry.

## New primary benchmark
Pallarès-López et al., “A multimodal biomechanics dataset with synchronized kinematics and internal tissue motions during reaching,” Scientific Data 13, 709 (published 2026-03-18), DOI 10.1038/s41597-026-07019-3; PMID 41851191; PMCID PMC13149674.

Dataset: Figshare DOI 10.6084/m9.figshare.31030252, version v1, approximately 2 GB. NLM Dataset Catalog identifies the dataset version as 10.6084/m9.figshare.31030252.v1 and Rights as CC BY 4.0. Primary paper independently states CC BY 4.0. The dataset includes 36 participants across world-class, regional-athlete and untrained groups; participant-level metadata; synchronized HDF5 timeseries; 36 ultrasound MP4s at 60 fps; a data.zip archive; participant exceptions; HDF5 structure documentation; and SHA256SUMS.txt manifest.

Signals include transverse B-mode ultrasound of triceps/brachialis and surrounding tissue; 11 frame-level tracked image points across approximately 300,000 ultrasound frames; five upper-limb optical markers at 240 Hz; EMG and tri-axial accelerometry at palm, biceps and triceps; trial/reach/tremor event annotations. Point trajectories include humerus, intramuscular and muscle-boundary points, enabling 2D in-plane tissue displacement, boundary motion and area-change analyses. The study describes synchronized modalities but no spatial registration between ultrasound pixel coordinates, laboratory marker coordinates and local sensor axes.

## Code and exact environment
Author repository: https://github.com/RogerPallares/reaching-dataset (public; repository exposes MIT LICENSE). It provides Python and MATLAB loaders/tutorials and derived-metric scripts. Paper specifies Python 3.10 for the Python examples and MATLAB R2024b for MATLAB tutorial. Repository does not establish a pinned commit/release or dependency lock in the inspected evidence; exact revision and package versions must be pinned before rerun. The dataset includes a SHA-256 manifest; verify every downloaded file against it before parsing. DUSTrack is the point-tracking workflow; dataset paper says the frame predictions were generated with DeepLabCut ResNet-50, trained 500,000 iterations, with LK-RSTC post-processing and iterative visual refinement.

## Validation and interpretation limits
This is the strongest newly identified resource in this run for measured internal soft-tissue motion, but it is upper-arm reaching, not calf/quadriceps training or loaded gym exercise. Ultrasound is transverse 2D; it does not provide whole-muscle 3D deformation, full fascicle strain field, direct muscle force, tendon material law or ligament strain. Ultrasound and motion-capture coordinate frames are not spatially registered. The paper reports that each participant's video was processed by a single annotator; do not treat these trajectories as independent multi-reviewer ground truth. Paper's “within a couple of pixels (~100 µm)” tracking quality statement is based on model test error/perceptual experiments and should not be recast as independent clinical validation.

## Reproducible experiment candidate (not executed)
After downloading Figshare v1 and verifying SHA256SUMS:
1. Select participants with complete ultrasound, EMG and marker streams using exceptions.txt; preserve participant IDs.
2. Load HDF5 with the author's Python 3.10 tutorial environment; record exact Git commit and pip freeze.
3. Recompute 2D point displacement relative to each participant's baseline and calculate local affine deformation gradients only within the ultrasound image plane; explicitly avoid calling these 3D strains.
4. Compare repeated reach-cycle trajectories within held-out participants; report tracking-point residuals, cycle-normalized displacement variability, boundary separation/area proxy, and missing/exception rates.
5. Use subject-level splits only. Treat provided tracked points as reference labels with single-annotator provenance; where source videos are available, conduct a separately documented second-reader audit before calling any subset independently reviewed.
6. Compare temporal association with EMG envelopes and marker kinematics without interpreting EMG amplitude as muscle force.

No data downloaded and no numerical experiment executed in this run. No measured validation score is claimed.

## Execution / access outcome
- Primary paper, Figshare v1 DOI, CC BY 4.0, cohort size, modalities, sample rates, code repository and language versions identified.
- The Figshare record and binary archive were not downloaded in this run; no local SHA-256 verification or file-level inventory was performed.
- The author code repository is publicly identified and declares MIT in its repository navigation, but exact commit and dependency lock remain unpinned.
- The BodyFoundry GitHub Releases page could not be freshly retrieved through the available web interface in this run; do not claim a new latest-release verification. V20 remains requested baseline; V21.0.0-research is only the last previously recorded newest prerelease.
- No APK/source archive build, biological fitting, animation review, production modification, external contact or expenditure.

## Sources
- Primary paper: https://doi.org/10.1038/s41597-026-07019-3
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13149674/
- Dataset v1: https://doi.org/10.6084/m9.figshare.31030252
- Dataset catalog/version/licence: https://datasetcatalog.nlm.nih.gov/dataset?q=0002417484
- Author code: https://github.com/RogerPallares/reaching-dataset
- DUSTrack workflow: https://pmc.ncbi.nlm.nih.gov/articles/PMC11784871/

No acceptance gate is closed by this provenance audit.
