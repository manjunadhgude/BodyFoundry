# Benchmark 007 — direct V20 fixed-rig retargeting and trajectory correction

## Scope and provenance
REHAB24-6: Černek, Sedmidubsky, Budikova, https://doi.org/10.5281/zenodo.13305826. See benchmark 006 for dataset license (CC BY-NC 4.0 plus stated academic/nonprofit noncommercial research restrictions), retrieval and quality exclusions. No source motion, video, participant-level output or trained parameters are published. Research only.

Executed the actual V20 `poseCapture` from `anatomy-source/motion-rig.mjs` (SHA256 b7d2c89fbb6f8e6d9b08da69c34bad7eb7dc2dfa1cfad84beb8405ed60dee4ce), Three.js 0.160.1. Nine participants, 191 physiotherapist-supervised unloaded squat repetitions, 18,940 source frames. Adapted source skeleton directions and approximate pelvis/torso bases to the V20 frame format. No actual pelvic tilt/twist measurements were reconstructed from the lateral hip span. The motion root and ankle trajectories were normalized to the rig's fixed mean leg length (0.78329 m) by uniform recording-specific scaling. Errors compare displacement from each initial pose, not absolute world placement.

The baseline receives 6,507 approx. 10 Hz keyframes (every third 30 Hz sample plus endpoint). Evaluation uses all 18,940 source frames, including 12,433 intermediate frames withheld from the animation inputs. Three research-only corrections add one common translation per frame: match measured pelvis displacement; match mean ankle displacement; or fit all three points by equal-weight least squares. Candidate position cues use only keyframes, interpolated linearly at other times. No angle changes, IK, tuning, learned parameters, or assumptions of stationary feet.

## Results
Mean Euclidean displacement error (target-rig mm; not measured error in a user's body):

| Method | Pelvis | Pooled ankles | Ankle p95 |
|---|---:|---:|---:|
| Actual V20 | 71.21 | 86.91 | 188.54 |
| Pelvis position cue | 0.55 | 18.18 | 46.72 |
| Bilateral ankle position cues | 16.66 | 6.20 | 20.86 |
| Equal-weight three-point correction | 11.12 | 8.65 | 24.79 |

On the 12,433 intermediate frames only, the equal-weight correction reduced ankle mean error from 87.97 to 8.79 mm. The position cues make this an input-reconstruction benchmark, not prediction of unobserved gym technique. Zero pelvis error at keyframes with pelvis-only correction is by construction. The fixed-rig ankle separation vector residual cannot be eliminated by common translation. Its mean at keyframes was 17.26 mm (p95 44.47 mm).

Knee inter-segment angle is preserved to numerical precision at exact animation keyframes by construction. At intermediate times, mean absolute error was 0.186°, p95 0.510°, maximum 10.694°. The scalar angle is not a bone-axis or 3D rotation measurement. Investigate the worst interpolation cases and alternate timing before release.

## Reproduction
1. Use benchmark 006's download helper to retrieve Ex6 and the official Segmentation.csv.
2. Extract `motion-rig.mjs`, `contact-solver.mjs`, `contact-spec.mjs` from V20 source into a local runtime directory and install Three.js 0.160.1.
3. Run `python benchmark_007.py Segmentation.csv EX6_NPY_DIRECTORY RIG_RUNTIME benchmark_007_results.json`. The Python script copies the JS runner into RIG_RUNTIME and uses temporary local data. Requires NumPy, pandas, Node.

## Decision
Carry forward measured translation cues as an experimental retarget design. Do not deploy this result to the gym coach: no physical contact constraints, mesh interpenetration validation, joint-axis rotations, load data, tissue deformation or independent review of BodyFoundry animations. No new APK. The next test should use independent, permissively licensed source motions, constrained inverse kinematics for anatomical joint limits and foot contact, then skinning and validated reviewer assessment.
