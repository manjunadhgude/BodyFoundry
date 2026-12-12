# B101 — Leg-3D-US annotation, licensing and validation-split audit

Date: 2026-12-12 (Asia/Kolkata). Research-only. No production changes.

## Prior state inspected
Read research/README.md and B099/B100 reports from `research/biomechanics-validation`. B100 identified TUM CAMP Leg-3D-US as a promising static 3D muscle-geometry benchmark, but no archive bytes or numerical metrics were obtained. Revisited the primary TUM dataset page, the primary 2024 paper, and the authors' public GitHub repository page to resolve what the labels and reported 4% figure actually mean.

## Important methodological correction
The 4% figure must not be reported as BodyFoundry accuracy, inter-rater agreement, or a demonstrated volumetric ground-truth error. The TUM page describes two double-blinded expert annotators and says the intra-operative volumetric error was as low as 4%. The associated paper's dataset description instead specifies sparse 2D B-mode annotations by two annotators, reports an intra-operator error of 4%, and says 3D models were reconstructed using the ZOI (zero-order interpolation) method; for 15 participants, one expert performed additional refinement. These descriptions are not identical. Until the datasheet and underlying annotation protocol are inspected, the defensible statement is: the source reports a 4% annotation-related error, with the paper describing it as intra-operator; it is not a measured BodyFoundry segmentation score and should not be used as an independent inter-annotator benchmark.

This matters because the supplied 3D labels are not uniformly dense independent voxel-by-voxel expert delineations. They incorporate interpolation between sparse annotated frames, and 15/44 participant models received further expert refinement. Metrics must therefore be stratified by annotation provenance where that metadata can be recovered. A single pooled Dice score could hide differences between directly reviewed and interpolated regions.

## Dataset facts confirmed from primary sources
TUM CAMP page:
- 44 healthy volunteers, ages 18–45.
- 3D ultrasound volumes in MHA; average grid 564×632×1443 (reported variability ±49×38×207); average spacing approximately 0.276993 mm.
- Label values: 0 background, 100 soleus, 150 gastrocnemius medialis, 200 gastrocnemius lateralis.
- Tracked freehand ultrasound, multiple parallel sweeps at 5 mm spacing, custom water bath to minimize probe pressure.
- Separate train, validation and test ZIP links.
- Dataset page states GNU GPL but does not identify GPL version.

Primary paper: Duque et al., “Ultrasound Segmentation Analysis via Distinct and Completed Anatomical Borders,” published 2024 in International Journal of Computer Assisted Radiology and Surgery (DOI 10.1007/s11548-024-03170-7; also available at PMC11588783). The paper reports sparse 2D annotations, two annotators, intra-operator error 4%, ZOI reconstruction, and additional refinement for 15 participants.

Access:
- Dataset page: https://www.cs.cit.tum.de/camp/publications/leg-3d-us-dataset/
- Test ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_test_data.zip
- Validation ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_validation_data.zip
- Train ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_train_data.zip
- Paper: https://doi.org/10.1007/s11548-024-03170-7
- Authors' code: https://github.com/alexandra-marquardt/segmentation-border-analysis

## Code, version and license audit
The public repository page exposes README.md, border-analysis.ipynb, data/, weights/, .gitattributes and a dataset datasheet PDF. README states that pretrained UNet, Attention UNet and UNet Transformer weights and examples are included, with Git LFS used for data and weights. The inspected root listing did not expose a LICENSE file, release tag, requirements.txt or environment lock. A connector fetch attempt for LICENSE/README/dependency files failed with a GitHub API 404/connector error, so their absence is not asserted. Exact source commit, dependency versions and code license remain unverified. Do not copy/relicense its code or weights into BodyFoundry until those are checked. The dataset's GPL version is unspecified on the institutional page; do not assume GPL-3.0 or redistribute data until the exact terms are resolved.

## What this benchmark can and cannot validate
Can validate, once files are acquired:
- Static 3D muscle segmentation and geometry against the supplied labels.
- Per-muscle volume agreement, surface distances, boundary behavior, and sensitivity to sparse/interpolated regions.
- Subject-held-out generalization if the official split and subject IDs are preserved.

Cannot validate:
- Physiological deformation during contraction, strain under load, muscle force, fascicle dynamics, or time-resolved shape change. This is a static anatomical geometry dataset.
- Clinical accuracy or safe exercise instruction.
- Independent review of BodyFoundry's rendered animations.

A suitable first test should use the official test subjects only once, without tuning; report per-subject/per-muscle Dice, surface Dice at explicitly stated physical tolerances, HD95, absolute/relative volume error, and results stratified by annotation refinement status if metadata permits. Respect MHA direction/origin/spacing; do not compute physical surface metrics in voxel coordinates alone.

## Acquisition and execution status
The official ZIP paths were available on the TUM primary page in web retrieval. The prior B100 container HEAD request failed before HTTP response due DNS resolution. This run did not obtain archive bytes or inspect MHA files. No hashes, archive listings, segmentation scores or reproducible execution results are claimed. No biological deformation experiment was run.

## Release and repository state
The previous B100 checkpoint recorded V21.0.0-research as the newest returned prerelease and V20.0.0-development as baseline; this run's release API could not be freshly queried, so V21 remains the last recorded release finding, not a new latest-release confirmation. Research branch exists. No production APK, release, source, animation or user-facing guidance was modified.

## Next empirical gate
Acquire only the official test archive when network access is available; record URL, timestamp, byte count, SHA-256, ZIP CRC, MHA dimensions, spacing, origin, direction, label counts and subject IDs. Then run a no-training evaluation against the provided test labels with physical-space metrics and a subject-level report. Do not call this dynamic muscle-deformation validation. Dynamic deformation requires separate paired time-resolved imaging and measured force/length/fascicle data.

All six BodyFoundry empirical acceptance gates remain open. No external people were contacted and no money was spent.
