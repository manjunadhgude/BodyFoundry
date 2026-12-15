# B168 — soleus ultrasound mirror and access audit (2026-12-15)

## Continuity
Inspected the actual research branch `research/biomechanics-validation`, the complete research ledger and B167 report. Branch search confirms the branch exists. The B167 report records ForceBody 1.4.0 and AddBiomechanics 1.0; neither provides direct fascicle deformation measurements. This run focused on the already-identified Rosa et al. soleus ultrasound dataset, not another broad dataset search.

The release collection could not be freshly enumerated through the available GitHub access path. The latest release identified in the inspected ledger remains V21.0.0-research (prerelease), with V20.0.0-development as the requested baseline. No new release claim is made.

## New access-path finding: Zenodo mirror
The Dryad landing page for DOI 10.5061/dryad.vq83bk3rp lists all 30 MAT files (six subjects × five tasks), total 8.77 GB, and explicitly states that file downloads require login. This is a real access constraint that was not clearly captured in earlier checkpoints.

A public Zenodo mirror for the same DOI is available:
- Record: https://zenodo.org/records/4895233
- Version: v1, published 2021-06-02; modified 2022-06-04
- Rights: CC0 1.0 Universal
- Same 30 MAT files and approximately 8.8 GB.
- Zenodo record provides individual public file-download links without the Dryad login wall.

For the smallest task-relevant starting file:
- File: `s1-raises.mat`
- Size: 289.1 MB on Dryad listing (Zenodo reports approximately 289 MB)
- Zenodo direct route: https://zenodo.org/records/4895233/files/s1-raises.mat?download=1
- MD5 listed independently on both record listings: `c9fb301bb5a14bd1d57f916f8a2379a0`
- README: https://zenodo.org/records/4895233/files/README.txt?download=1
- Dataset DOI: https://doi.org/10.5061/dryad.vq83bk3rp

The dataset contains B-mode soleus ultrasound acquired at 60 frames/s, around 24 seconds per task, for six participants and five tasks including weight-bearing calf raises. It is a 2D fascicle/aponeurosis image benchmark, not full 3D muscle volume deformation and not a tendon constitutive dataset.

The Dryad record says the MAT files were produced from EchoWaveII TVD recordings using UltraTrack MATLAB processing and can be inspected/tracked with UltraTrack. The exact UltraTrack README for v5_4 specifies MATLAB R2022a 64-bit and directs users to brentrat/UltraTrack_v5_3; the v5_3 repository's exact licence must be checked before reuse. Do not transfer a different fork's MIT licence to this code.

## Download attempt and limitation
Attempted the Zenodo direct file URL from the execution environment. The container download failed before bytes were received. Therefore:
- No MAT file is locally present.
- No downloaded-file checksum was calculated; the MD5 above is publisher-provided metadata only.
- No MATLAB/HDF5 parser was run.
- No fascicle trajectories, tracking errors or numerical validation are claimed.

The new mirror nevertheless removes the Dryad login requirement for a future acquisition attempt and supplies a public direct-file route plus a publisher-listed checksum.

## Proposed measured-data acceptance gate
After obtaining the file:
1. Verify MD5 against `c9fb301bb5a14bd1d57f916f8a2379a0`, then compute SHA-256 locally.
2. Inspect MAT variables, image dimensions, frame count, pixel spacing/calibration, frame rate and any ground-truth/tracked fascicle annotations.
3. Preserve original ultrasound frames and annotations; do not synthesize missing calibration.
4. Use subject-level separation (never random adjacent-frame splits) for tracking evaluation.
5. Compare predicted fascicle length/angle trajectories with the paper's reference tracking and report pixel/physical-unit errors, temporal jitter and failure frames.
6. Keep this as 2D soleus fascicle validation; do not infer 3D whole-muscle deformation or tendon/ligament/cartilage accuracy.

## Scope and safety
This is an access/licensing audit only. No raw data were acquired and no empirical test ran. No animation was rendered or independently reviewed. No APK, production release or exercise guidance changed. No external people were contacted and no money was spent.
