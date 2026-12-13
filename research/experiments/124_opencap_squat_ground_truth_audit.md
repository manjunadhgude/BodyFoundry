# B124 — OpenCap squat ground-truth benchmark and reproducibility audit

Date: 2026-12-13. Research-only; no production, APK or animation changes.

## Prior state inspected
Read the live research ledger through B123, the complete B123 BodyMTS provenance gate, B120's independent synthetic Biot audit and the OpenCap candidate references. Confirmed the research branch `research/biomechanics-validation` exists and fetched the live ledger from that branch. A fresh official BodyFoundry Releases listing was not available through the connected GitHub interface in this run; therefore this checkpoint does not claim a newly verified latest release. The ledger's last verified release record remains V21.0.0-research prerelease, with V20.0.0-development as the requested baseline.

## New primary benchmark audit: OpenCap laboratory validation
Primary paper: Uhlrich et al., PLOS Computational Biology 19(10), e1011462 (2023), DOI 10.1371/journal.pcbi.1011462.
- Article: https://doi.org/10.1371/journal.pcbi.1011462
- SimTK project and files: https://simtk.org/projects/opencap
- Explicit lab-validation video package named by the authors' reproduction script: `LabValidation_withVideos`, download page https://simtk.org/frs/?group_id=2385
- Core source: https://github.com/stanfordnmbl/opencap-core
- Processing source: https://github.com/stanfordnmbl/opencap-processing
- Reproduction script: https://github.com/stanfordnmbl/opencap-core/blob/main/ReproducePaperResults/labValidationVideosToKinematics.py

The paper describes 10 healthy adults, squat and other task trials, optical marker ground truth (100 Hz), force plates (2,000 Hz), EMG (2,000 Hz), and synchronized multi-camera videos. Its reported overall validation MAEs are 4.5 degrees for joint angles, 6.2% bodyweight for ground reaction forces, and 1.2% bodyweight*height for joint moments. These are publication-level aggregate results across the study's validation tasks; they are not squat-only acceptance thresholds and not BodyFoundry results.

The authors' own reproduction script says the lab-validation dataset includes 10 subjects with two sessions each; Session0 includes static, sit-to-stand, squat and drop-jump trials, while Session1 contains walking. It explicitly selects `LabValidation_withVideos`. It also states that the paper's results used augmenter model v0.1, whereas the current script defaults to v0.2 and notes the model and synchronization updates may slightly change results. Exact reproduction therefore requires pinning the paper-era pipeline/model (v0.1), while a separate v0.2 run should be reported as a newer-pipeline comparison, not as exact replication.

## Licensing and access
The OpenCap core and processing repositories identify Apache-2.0 licensing in the paper and source headers. This applies to code, not automatically to the dataset. The paper states that identifiable validation videos are shared with written participant consent and points to SimTK. Dataset-specific terms must still be checked on the actual SimTK file record before copying or redistributing data. The SimTK FRS page could not be opened by the available browser in this run, so file sizes, exact archive version/checksum and dataset-specific terms were not independently verified. No dataset binary was downloaded and no hashes were calculated.

## New methodological gate
For a defensible BodyFoundry squat benchmark:
1. Use the lab-validation subjects as the independent unit; never randomly split frames from the same subject across train/test.
2. Compare marker-based joint kinematics to OpenCap estimates on synchronized squat trials, preserving the paper's coordinate definitions and filtering.
3. Compare vertical and anterior-posterior GRF only after matching force-plate coordinate conventions, bodyweight normalization and time alignment.
4. Report per-subject and per-trial errors plus pooled MAE; do not turn the paper's all-task aggregate MAEs into squat-specific thresholds.
5. Pin the OpenCap source commit, OpenSim version, augmenter model version and processing parameters. Reproduce v0.1 first; treat v0.2 as a separate sensitivity analysis.
6. Review actual BodyFoundry rendered animations separately; OpenCap validation of markerless capture is not independent review of BodyFoundry's exercise instruction.

## Execution result
No raw SimTK data was downloaded, so no new marker/force trial was parsed and no numerical BodyFoundry-vs-lab comparison was run. The FRS page access failure is the current binary-data blocker. This is a source/protocol audit only, not an experiment or a validation pass. No external people contacted, no money spent.

## Sources
- Uhlrich et al. (2023), PLOS Comp Biol: https://doi.org/10.1371/journal.pcbi.1011462
- OpenCap paper-reproduction script: https://github.com/stanfordnmbl/opencap-core/blob/main/ReproducePaperResults/labValidationVideosToKinematics.py
- OpenCap core: https://github.com/stanfordnmbl/opencap-core
- OpenCap processing: https://github.com/stanfordnmbl/opencap-processing
- SimTK dataset project: https://simtk.org/frs/?group_id=2385

No biological tissue validation, FE contact solver rerun, classifier reproduction, animation review, APK build or production change is claimed.
