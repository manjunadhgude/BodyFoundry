# BodyFoundry empirical biomechanics research lab
Checkpoint: 2026-12-05 (India). Baseline: [V20 development](https://github.com/manjunadhgude/BodyFoundry/releases/tag/v20.0.0-development). Do not replace this baseline with V15. V20 has source ZIP in release assets, not on main. Local copy unavailable in initial lab session. No new Android release is claimed.

## Six open validation areas
1. Muscle contraction/deformation: need dynamic, spatially resolved in-vivo evidence, not just static equilibrium and affine mesh-volume checks.
2. Tendon: experimental force–elongation and time-dependent behavior.
3. Ligament: individual anatomical paths, state-dependent strains and joint-level mechanical response.
4. Cartilage: local contact, compression, fluid transport and time-dependent recovery.
5. Incorrect-form gym animations: independent reviews of actual rendered motions, not merely labels inherited from source recordings.
6. Coupled biomechanics: contact and force transmission validated under observed task-specific conditions.

## Candidate empirical benchmarks (source discovery only)
| Source | Measurement/data | Proposed use | Limit / access task |
|---|---|---|---|
| [Rosa et al. ultrasound data](https://doi.org/10.5061/dryad.vq83bk3rp) | Dynamic soleus ultrasound, 6 subjects and 5 tasks | Fascicle length tracking during calf raises and ankle motion | Raw imaging is 8.77 GB; verify licensing and extract measured trajectories; not whole-body |
| [Open Knee(s), 2021 data paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7890148/) / [project](https://simtk.org/projects/openknee) | Specimen-specific MRI and mechanical testing | Tissue geometry and joint mechanics | Cadaver measurements; identify independent trials and license per file |
| [University of Denver Natural Knee Data](https://digitalcommons.du.edu/natural_knee_data/) | Experimental, imaging and computational modeling data for 7 knees, 5 cadaver donors | External knee validation distinct from Open Knee(s) | Confirm access/license and compatible load boundary conditions |
| [Grand Challenge Knee Loads](https://pmc.ncbi.nlm.nih.gov/articles/PMC4067494/) / [project](https://simtk.org/home/kneeloads) | Instrumented implant in-vivo forces, motion, EMG and strength | Joint force prediction benchmark | Knee arthroplasty subjects, not healthy knees/cartilage; verify trial conditions |
| [BodyMTS repository](https://github.com/Privcy/mts-squats-deadlifts) | Authors report 1,905 repetitions, five squat/deadlift variants, two physical therapist label reviewers | Candidate independently labeled gym motions | Actual raw video access and license unverified; no independent review of our rendered animation |
| [Multi-view gym video dataset v3](https://doi.org/10.17632/kgbb3yn47p.3) | 26 subjects, seven exercises, three views, good/bad labels | Candidate observed gym motion reconstruction | Verify labeler qualifications, license, camera calibration and files |
| [Stanford FAIR movement datasets](https://faircenter.stanford.edu/resources/datasets/) | Collection of movement datasets including motion capture and force plate data | Identify task-specific coupled dynamics benchmark | Check individual datasets and exact measured signals |

## Research release gates
- Separate numerical verification (code solves equations) from empirical validation (real measured outcomes match), and independent review (qualified reviewers actually examine our output). Never merge these evidence levels.
- Pin exact data files, versions, licenses, hashes, units, coordinate conventions, split IDs and source citations.
- Use subject-level holdouts, report uncertainties and residuals, record failed cases, sensitivity and range of applicability. Do not fit and validate against the same measurements.
- For animation, compare motion reconstruction to source with joint/path errors; independently review the actual rendered animation before teaching it as a validated example. Inherited labels alone are insufficient.
- Do not estimate personal injury probability from tissue stress or form labels. Do not claim universal 100% accuracy.
- Keep experiments in this branch; do not automatically merge into production or publish an APK. No data redistributed until rights confirmed.

## Current activity
2026-12-05: verified V20 release metadata, established benchmark candidates and research branch. No new experiments executed or scientific acceptance gates closed in this checkpoint. Next: retrieve a small, licensed measured dataset and implement a reproducible test that compares predictions against it. Maintain a dated ledger of numerical results and failures here.

2026-12-10 (B045): freshly queried the official Releases listing; V21.0.0-research (published 2026-12-05) remains newest in the returned listing, followed by V20.0.0-development. Confirmed research/biomechanics-validation head at B044 before adding B045. V21 release metadata confirms 16/16 synthetic contact configurations fail its continuous-gap gate. The V21 source ZIP is listed with SHA-256 asset digest ac14ce57... but binary download/extraction still failed in this environment; no local source build. AMSActa 9129 archive download also failed. No new empirical experiment or biological validation. See [B045](experiments/045_fresh_release_and_research_state_verification.md).

2026-12-10 (B046): inspected B045 and corrected two data-acquisition leads. Dryad Rosa et al. v1 (2021-06-02) exposes 30 MAT files across 6 subjects and 5 soleus ultrasound tasks (8.77 GB total); Dryad terms specify CC0 dataset reuse. Published fascicle-tracking results are image-tracking benchmarks, not 3D muscle-deformation validation. No file downloaded. AMSActa 8903 (2026-04-15) is an earlier, direct 4 MB CC BY 4.0 archive route for the Bologna knee dataset; later 9129 says underlying data unchanged, so it is not a separate dataset. Download still failed. No experiment run. See [B046](experiments/046_muscle_ultrasound_and_knee_archive_audit.md).

2026-12-10 (B048): release collection and exact V21 tag rechecked. All returned tags are prereleases; /releases/latest returns 404 because GitHub's endpoint excludes prereleases. V21 is the newest published prerelease, not a stable production release. Inspected the candidate's executable benchmark_020.py, profiles JSON, BATCH_METHODOLOGY and download_knee016.py. Recovered the exact 16-case Hertz parameter matrix and NumPy/SciPy dependency, but did not execute the solver or establish V21 UI case-ID mapping. The existing knee016 ingestion script uses range requests, ZIP CRC-32 and SHA-256, but requires prior KNEE015 metadata. No biological validation. See [B048](experiments/048_release_channel_and_contact_benchmark_audit.md).


2026-12-10 (B049): freshly queried releases; V21.0.0-research remains newest published prerelease (not stable). Re-read B048, ledger, V21 benchmark_020.py and exact 16 archived surface profiles. Independently post-processed all 16 profiles at 4,001 radial samples each against the source paraboloid (indentation 0.01 mm, radius 100 mm). The four mesh-refinement maxima were 7.8125e-5, 1.953125e-5, 4.8825e-6 and 1.220625e-6 mm (64x reduction coarse-to-finest); all 16 processed. This reproduces the nonzero continuous-gap issue from stored profiles, not a finite-element solver rerun and not biological validation. Added standard-library audit script and result JSON; calculation executed in isolated JS runtime, Python script committed but not executed because container DNS blocks raw-source acquisition. No UI case-ID mapping, raw biological data or independent animation review. See [B049](experiments/049_continuous_gap_profile_audit.md).


2026-12-10 (B050): audited the V21 candidate's previously overlooked B001–B003 120-case batch artifacts. Across 360 heterogeneous records: 232 numerical passes, 3 numerical failures, 125 empirical evaluations (not passes). B001 contains retrospective Fontanella tendon force-relaxation series, Kelp muscle subject folds and Ashton ligament donor folds; B002 includes Achilles bilateral and squat nested-holdout evaluations; B003 includes 27 coupled Biot numerical cases (mass/energy gates pass but field L2 errors reach 0.1096 pressure and 0.2131 displacement) and 3 tendon/ligament numerical failures. These are prior reported experiments, not rerun in B050. Corrects the ledger: relevant tissue research is not wholly blocked on finding data, but source files/licenses must be reacquired and verified before reruns. See [B050](experiments/050_existing_360_case_batch_audit.md).


2026-12-10 (B051): inspected B003 diagnostic JSON and registry; identified failed registered cases B003-033 (mesh 2), B003-035 (mesh 4), B003-036 (mesh 5), all tendon_ligament combined stretch/shear. Supplementary 100-iteration starts show initialization sensitivity; mesh 5 reaches residual 3.46e-11 yet coordinate error 0.400845 and energy error 0.073622, demonstrating residual-only false acceptance. Negative reference tangent eigenvalues occur on all four combined-load meshes (-0.01109 to -0.00819 synthetic units). Diagnosis points to branch/stability and load-path sensitivity, but cause is not isolated between constitutive law and dead-traction boundary conditions. This checkpoint inspected stored diagnostic results; did not rerun solver or claim new simulation. See [B051](experiments/051_b003_tendon_ligament_failure_diagnosis.md).
