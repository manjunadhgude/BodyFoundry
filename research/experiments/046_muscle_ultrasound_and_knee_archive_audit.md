# B046 — Muscle ultrasound dataset rights and knee archive route audit

Date: 2026-12-10
Branch: research/biomechanics-validation
Scope: new primary-data acquisition lead for physiological muscle deformation and a corrected versioned knee dataset route. No raw biological data acquired; no empirical model result claimed.

## New muscle benchmark: Dryad v1 (2021)
Dataset: Rosa et al., "Machine learning to extract muscle fascicle length changes from dynamic ultrasound images in real-time".
DOI: https://doi.org/10.5061/dryad.vq83bk3rp
Version: Dryad dataset version published 2021-06-02.
Landing page: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
Published files: 8.77 GB total; README plus 30 MAT files (six subjects x five tasks). Each MAT file is approximately 284.59–301.18 MB. Tasks: constrained plantarflexion, free ankle motion, calf raises, walking, mixed.
Measurement: B-mode soleus ultrasound, 60 frames/s, approximately 24 seconds/task. The files are processed from EchoWaveII TVD recordings and are documented as readable by UltraTrack for semi-automated fascicle tracking.
License: Dryad End User Terms (updated 2025-05-20) state datasets are made available under CC0; dataset reuse is permitted subject to the stated prohibited-use terms. Cite the dataset and paper.
Primary paper: https://doi.org/10.1371/journal.pone.0246611 (PLOS ONE open access, CC0 article).
Reported model benchmark (paper, not BodyFoundry): SVM mean RMSE 2.86 ± 2.55 mm for direct training and 3.28 ± 2.64 mm cross-participant; mean correlation 0.70 ± 0.34 and 0.65 ± 0.35 respectively. Calf-raise direct-training mean correlation 0.90. These are fascicle-tracking model results, not muscle-deformation simulation accuracy.
Access: individual file links and full-dataset download are listed on Dryad. This run did not download files; 8.77 GB full archive is not an appropriate blind acquisition. Next practical acquisition should be README + one task file from a predeclared subject, then inspect MAT schema and establish subject-held-out splits. File-level checksum and direct download remain pending.
Critical limitations: soleus only, six participants, five ankle tasks; ultrasound plane and probe placement constrain interpretation. Fascicle length alone does not establish full 3D muscle belly shape, volume preservation, pennation, force, or tendon interaction.

## Corrected knee benchmark version route
The AMSActa item 8903 (deposited 2026-04-15) provides a directly listed 4 MB ZIP and 28 kB README DOCX, each CC BY 4.0. Archive URL:
https://amsacta.unibo.it/id/eprint/8903/4/KCM_dataset_IT-BO_20260412_archive.zip
Landing page: https://amsacta.unibo.it/id/eprint/8903/
A later item 9129 (deposited 2026-09-24) is explicitly a new version of the contribution and states the underlying data were not modified; changes are notation and references. Therefore 8903 is a legitimate earlier access route to the same underlying measurements, not a distinct dataset or a new biological sample. Its page confirms six fresh-frozen limbs, monoaxial loading and additional combined-loading validation experiments, CC BY 4.0.
Download attempts during this run (container direct download and web link retrieval) failed. No archive bytes or checksums obtained.

## Reproducibility and next tests
1. Acquire Dryad README and one MAT file; record exact filenames, SHA-256, MAT version, array dimensions, units, frame rate and subject/task IDs.
2. Recover reference fascicle length trajectories using the documented UltraTrack workflow; separate subject-level training and held-out evaluation. Do not split adjacent frames randomly across train/test.
3. For muscle tracking, reproduce the published RMSE/correlation protocol only after matching its labels and split definitions. Keep image-tracking error separate from physical deformation-model error.
4. Acquire AMSActa 8903 ZIP, verify CC BY 4.0, extract per-specimen and load-condition metadata; reserve combined-load cases as untouched validation.
5. Do not claim 3D muscle deformation, ligament stress, cartilage pressure, clinical fidelity, or safe exercise instruction from these datasets alone.

## Sources
- Dryad dataset and full file manifest: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
- Dryad terms, CC0 dataset reuse: https://datadryad.org/terms (updated 2025-05-20)
- Rosa et al. 2021 primary paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC8153491/
- AMSActa 8903 dataset and license: https://amsacta.unibo.it/id/eprint/8903/
- AMSActa 9129 updated record: https://amsacta.unibo.it/id/eprint/9129/

## Execution record
- Dryad file manifest inspected; no files downloaded.
- AMSActa 8903 file manifest/links inspected; direct ZIP retrieval failed.
- No biological experiment executed; no numerical BodyFoundry validation claimed.
- No production APK, release or animation modified.
