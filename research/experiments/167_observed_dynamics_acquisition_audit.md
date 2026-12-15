# B167 — observed-dynamics benchmark acquisition and version correction (2026-12-15)

## Purpose
Continue from the retrieved B165 source/results and B166 dataset audit. Re-check the current source pages, dataset card, processing documentation, licences and the actual acquisition route. Do not claim empirical validation without a downloaded trial.

## New correction: ForceBody version
The current official Hugging Face dataset card now identifies **ForceBody release 1.4.0 (2026-11-10)**, not 1.3.0 as recorded in B166. It lists 10,386 trials, 140 subjects, 26.9 hours, 9.7M frames, ten source studies and 45.7 GB total. The card states that data are CC BY-NC 4.0, code is MIT, and SKEL-derived fields/model are subject to separate SKEL licence terms. Its official GitHub repository confirms the MIT code licence and states that the dataset is based on existing AddBiomechanics data, not newly captured motion. ForceBody is therefore unsuitable for commercial BodyFoundry distribution without separate permission. A single trial is documented at about 9 MB; the full dataset is about 46 GB.
- Dataset card: https://huggingface.co/datasets/kwonjoon/ForceBody
- Code: https://github.com/DominoAI-Lab/ForceBody-NeurIPS-ED-2026
- Exact small-trial command:
  `hf download kwonjoon/ForceBody trials/Moore2015/S10/Moore2015_S10_walk_014.npz --repo-type dataset --local-dir ForceBody`
- Schema: SCHEMA_v1.4.csv in the dataset repository.
- Critical leakage control: use the kinematics-only pass0 motion for prediction inputs; force-adjusted pass2 is not an independent input. Apply frame masks. Do not mistake inverse-dynamics torque labels for directly measured joint torques.

## Preferred reusable benchmark: AddBiomechanics Dataset 1.0
The official dataset page currently describes the high-quality core data as manually reviewed and CC BY 4.0. It contains 273 participants, 15 source datasets, 12 labs, 71.47 hours and 24M+ frames, including optical markers and measured force-plate forces/moments; kinematics and joint torques are processed estimates.
- Official page: https://www.addbiomechanics.org/download_data.html
- Full archive: http://archive.simtk.org/addbiomechanics/addbiomechanics.zip
- Primary paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC11948690/
- Nimble Physics data documentation, displayed docs version 0.4.0: https://nimblephysics.org/docs/working-with-addbiomechanics-data.html
- Sample B3D subject linked by official docs: https://drive.google.com/file/d/17-_zrL_3GufFpN-1x8xksgpYRUW9Ju0n/view?usp=drive_link
- InferBiomechanics code: https://github.com/keenon/InferBiomechanics (MIT; fetched LICENSE blob 2f4a7b03228f116438215cd393780845852b5e05).
- Its requirements file currently declares nimblephysics~=0.10.20, torch~=2.1.0, numpy~=1.26.0, wandb~=0.15.12, matplotlib~=3.8.0, seaborn~=0.13.0 and scipy~=1.11.3. This is a requirements specification, not proof those exact builds were installed or used for the core dataset.

The Nimble docs explain an important evaluation boundary: the kinematics pass uses markers only, while the dynamics pass is further optimized against measured force data. For a motion-to-force prediction experiment, using dynamics-pass motion as input would leak target information. The docs also warn not to repeatedly download the same B3D files because storage/download charges accrue to the service; acquire once and cache locally.

## Acquisition attempt and failure
- Tried to acquire a single ForceBody NPZ through the execution container. DNS resolution failed (`Temporary failure in name resolution`); no bytes were downloaded.
- Opened the official AddBiomechanics dataset page and Nimble docs, and resolved the documented Google Drive sample B3D link. The execution environment did not provide a usable binary-download route in this run.
- No file hash, NPZ/B3D parsing, measured-channel calculation or new empirical result is claimed. No dataset was uploaded or redistributed.

## Reproducible next gate
Once a single permitted AddBiomechanics sample B3D is available locally:
1. Record exact file size and SHA-256, subject/trial IDs, source study, licence/attribution and sampling interval.
2. Use Nimble's SubjectOnDisk reader and preserve pass 0 and dynamics-pass metadata separately.
3. Exclude frames marked MissingGRF; inspect force-plate corners, force, centre of pressure, moments, coordinate frames and units.
4. Independently reconstruct Newton-Euler whole-body force/moment residuals from measured GRF and model kinematics, with explicit filtering, derivative and coordinate-transform sensitivity.
5. Compare against per-trial residual norms and the published dataset-level thresholds; do not call processed joint torques direct measurements.
6. Use subject-level holdouts for any prediction task.

## Scope
This is a source/version/licence/access audit, not a measured-data experiment. It does not validate muscle fascicle deformation, tendon/ligament constitutive response, cartilage biphasic response, or incorrect-form animation safety. No APK, production release or animation changed; no external contact or expenditure.
