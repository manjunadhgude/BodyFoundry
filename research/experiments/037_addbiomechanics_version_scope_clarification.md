# B037 — AddBiomechanics dataset-version and implementation-scope clarification

Date: 2026-12-09
Branch: research/biomechanics-validation
Prior checkpoints inspected directly from this branch: research/README.md, B035, B036. B036 commit verified as f70eeab7a42ef0a46626ea33f151b74c7b0d0f63.

## Important correction: two different AddBiomechanics counts

B035 correctly described the frozen AddBiomechanics Dataset 1.0 High Quality Core as 273 participants, 71.47 hours, 57.55 hours with GRFs and >24 million frames. The official dataset download page still labels this downloadable core as version 1.0 and states CC BY 4.0. Its documented archive route is http://archive.simtk.org/addbiomechanics/addbiomechanics.zip (also linked from the official download page). The page estimates about four hours at 50 Mbps. This is the reproducible, citation-stable core dataset.

A separate Stanford FAIR Center live/expanding movement-data catalogue currently reports 461 participants and 8,139 trials for its AddBiomechanics dataset entry, while describing a larger collection of 300 hours and >1,300 individuals across several datasets. This is not evidence that the frozen AddBiomechanics 1.0 archive has silently changed to 461 participants. The catalogue is dynamic and aggregates new uploads; its 461/8,139 entry must be treated as a separate current catalogue snapshot, not substituted into the Dataset 1.0 paper's counts.

Sources:
- Dataset 1.0 official download and license: https://www.addbiomechanics.org/download_data.html
- Dataset 1.0 paper: https://doi.org/10.1007/978-3-031-73223-2_27
- Stanford FAIR Center dynamic catalogue: https://faircenter.stanford.edu/resources/datasets/
- AddBiomechanics app releases (software releases, not dataset versions): https://github.com/keenon/AddBiomechanics/releases

## Software version distinction

The AddBiomechanics web application has its own software release tags (the GitHub releases page currently lists v2.2 above v2.1). These are application releases, not revisions of the AddBiomechanics Dataset 1.0 archive. Do not cite app v2.2 as a dataset version.

InferBiomechanics is the related example ML repository: https://github.com/keenon/InferBiomechanics. Its README documents .b3d input files, a Python requirements file, CLI training/visualization/evaluation, and an analytical baseline. The data page links this repository as the example ML project. Exact InferBiomechanics commit and dependency lock were not pinned in this run; requirements.txt is not a fully resolved environment lock. The source repository exposes an MIT license, but that code license does not override the separate CC BY 4.0 dataset license. Training instructions require Weights & Biases login; evaluation/analytical-baseline commands exist, but local execution still requires compatible nimblephysics/PyTorch dependencies and dataset files.

## Benchmark interpretation

Dataset 1.0 reports aggregate marker error 2.17 ± 2.44 cm RMS, linear residual 0.046 ± 0.027 BW (Hicks threshold 0.05 BW), and angular residual 0.11 ± 0.02 BW·h (threshold 0.1 BW·h). These are dataset-level quality summaries from the source, not BodyFoundry results or per-trial guarantees. Optical marker positions and ground-reaction forces/moments are experimentally measured; joint kinematics/torques are processed/model-derived outputs. Do not treat every channel as direct measurement.

For BodyFoundry's integrated biomechanics priority, use Dataset 1.0 as a subject-separated external-loading/inverse-dynamics benchmark only after acquisition. It cannot validate local cartilage contact pressure, ligament fiber strain, tendon force–elongation or muscle fascicle deformation. It is not an incorrect-form gym animation review corpus.

## Acquisition and execution status

No archive bytes were downloaded in this run, no checksum was computed, and no new numerical experiment was run. The full core archive is large and the execution environment has not provided a successful download route. The smaller AnkleImage accession remains unacquired and its data-file license unresolved (B036). No claim of experimental validation is added.

## Six-priority status changes

1. Muscle deformation: AnkleImage remains a promising multimodal ultrasound dataset, but files and data license remain unverified.
2. Tendon mechanics: Padua human tendon workbook remains unacquired.
3. Ligament mechanics: previously identified cadaveric data remain without new acquisition.
4. Cartilage mechanics: B031 analytical convergence is still not biological validation.
5. Incorrect-form gym animations: no independent expert review of BodyFoundry-rendered gym motions.
6. Integrated biomechanics/contact: AddBiomechanics 1.0 is a strong measured GRF benchmark, but not tissue-level contact ground truth; V21's 16 synthetic contact failures remain a hard stop.

## Release/source access

B036 recorded V21.0.0-research (published 2026-12-05) as the newest observed BodyFoundry release and V20.0.0-development as its predecessor. This run inspected the research branch and prior notes but could not refresh the BodyFoundry release listing through the available GitHub release interface. Therefore V21 is the last previously verified release, not a newly re-certified latest release in this checkpoint. The 220 MB V21 source archive has not been inspected. No production APK/release or animation changed.

No external people contacted; no money spent.
