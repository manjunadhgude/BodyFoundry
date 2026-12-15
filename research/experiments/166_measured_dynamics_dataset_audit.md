# B166 — measured whole-body dynamics benchmark audit (2026-12-15)

## Purpose
Identify a new, downloadable measured benchmark for the integrated biomechanics/contact and observed-motion work, without repeating the synthetic contact solver experiments. This is a source/licence/access audit only: no ForceBody or AddBiomechanics trial was downloaded or numerically analysed in this checkpoint.

## Primary benchmark A: AddBiomechanics Dataset 1.0
Official download page: https://www.addbiomechanics.org/download_data.html
Paper and code: https://pmc.ncbi.nlm.nih.gov/articles/PMC10688959/ and https://github.com/keenon/AddBiomechanics
Licence: Creative Commons Attribution 4.0 (CC BY 4.0), explicitly stated on the official dataset page.
Scope: 273 participants, 15 public raw data sources, 12 labs, 71.47 hours and 24M+ frames; optical markers, measured force-plate forces/moments, estimated joint kinematics/torques and COM kinematics. The high-quality core data are manually reviewed for quality/correctness.
Official whole-archive access: http://archive.simtk.org/addbiomechanics/addbiomechanics.zip (curl/wget command documented by the official page).
Published aggregate quality: marker RMS 2.17 ± 2.44 cm; linear residual 0.046 ± 0.027 body weights (Hicks threshold 0.05 BW); angular residual 0.11 ± 0.02 BW·height (threshold 0.1 BW·height).
Important: measured force-plate channels are experimental observations; joint torques and kinematics are processed/estimated labels, not direct in-vivo joint measurements. Dataset is whole-body motion/dynamics, not muscle fascicle, tendon, ligament or cartilage material data.

## Primary benchmark B: ForceBody release 1.3.0
Official code/data card: https://github.com/DominoAI-Lab/ForceBody-NeurIPS-ED-2026
Dataset: https://huggingface.co/datasets/kwonjoon/ForceBody
Licence: dataset CC BY-NC 4.0 (non-commercial only); code repository MIT. SKEL model must be obtained separately under its own non-commercial licence. Derived AddBiomechanics fields retain AddBiomechanics attribution requirements.
Data: 10,386 trials, 140 subjects, 26.9 h, 9.7M frames, ten source studies; measured ground reaction forces, per-frame inverse-dynamics torque labels and Monte-Carlo torque uncertainty. About 98% of trials are near 100 Hz. Dataset card documents 1.3.0; benchmark results were run on 1.2.1 and card says benchmark data are identical in 1.3.0 apart from a study-name rename affecting 40 trial keys and strings.
Small acquisition path (about 9 MB):
`hf download kwonjoon/ForceBody trials/Moore2015/S10/Moore2015_S10_walk_014.npz --repo-type dataset --local-dir ForceBody`
Loader: clone https://github.com/DominoAI-Lab/ForceBody-NeurIPS-ED-2026 and use `code/forcebody_io.py`; the README states NumPy is sufficient to read trial arrays. The card says use Python 3.9–3.12 for visualization; SKEL model is not needed to inspect joints/forces/torques/uncertainty arrays.
Leakage control: force/torque prediction must use `pose_source="pass0"`; `pass2` poses were adjusted using force data and leak target information. Apply frame masks; masked values are not NaN. Normalize GRF, torque and uncertainty by dynamics mass only.
Reported paper baselines: ForceBody GRF RMSE 1.165 ± 0.011 N/kg (MLP) and 1.136 ± 0.040 N/kg (GLN); joint-torque all-DOF RMSE 0.127 ± 0.001 N·m/kg for GRU and 0.125 ± 0.001 for Mamba2. These are paper-reported baselines, not reproduced by this project.

## Suitability and limits
- Best immediate freely reusable benchmark for BodyFoundry's integrated motion/force validation: AddBiomechanics 1.0 core dataset (CC BY 4.0, manually reviewed).
- ForceBody is unusually convenient for per-frame torque uncertainty and SKEL motion/GRF pairing, but CC BY-NC 4.0 makes it unsuitable for any commercial BodyFoundry distribution unless permissions are separately obtained. Do not redistribute its files.
- Neither resource directly validates muscle fascicle deformation, tendon force–elongation, ligament strain, cartilage biphasic response, or the safety of incorrect-form gym animations.
- Dataset-level quality summaries are not a substitute for trial-level filtering, subject-held-out validation, coordinate/unit checks and source-study-specific limitations.

## Acquisition result
No data file was downloaded in this run. The direct Hugging Face binary URL was not accepted by the available download route after the page opened; the official `hf download` command above is the verified access path for a local research environment. No checksum, NPZ schema inspection or independent trial calculation is claimed.

## Next reproducible experiment
Acquire one permitted AddBiomechanics core trial and record the exact dataset snapshot, source study, file hash, units, masks and subject split. First build a force/moment and inverse-dynamics consistency audit against the raw force-plate channels; only then extend to motion-conditioned GRF/torque validation. Keep ForceBody as a non-commercial comparative benchmark with explicit leakage controls.
