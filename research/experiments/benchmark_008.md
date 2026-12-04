# Benchmark 008 — constrained two-link inverse kinematics and source bend-plane preservation

## Provenance and scope
Extends benchmark 007 on the REHAB24-6 dataset (Černek, Sedmidubsky, Budikova, https://doi.org/10.5281/zenodo.13305826, CC BY-NC 4.0, stated academic/nonprofit noncommercial research restriction). Nine participants, 191 unloaded rehabilitation squats, 18,940 frames. The rig is actual V20 `poseCapture` and `solveTwoLink` (hashes in JSON). Uses Three.js 0.160.1. No raw motion, clips, participant-level predictions, or trained weights distributed. No Android release. This is not OpenSim, a measured anatomical model, or a physical joint/contact solver.

## Methods
Replicate benchmark 007's common three-point translation correction. Freeze translated hip centers and solve each leg separately using V20's exact-length, two-link geometric solver. Ankle target = initial rig ankle + source displacement; source positions and angles supplied only at ~10 Hz keyframes and linearly interpolated at intervening 30 Hz times. Use the original knee pose as a bend hint or derive a normal from source thigh-shin directions at the keyframes, project that cue into the reachable bend plane, and fall back to the original hint when poorly conditioned. All seven candidates evaluated on the same motion data. No adjustments fitted to held-out intermediate frames.

For thigh length a, shin length b, and inter-segment flexion proxy theta, endpoint reach is sqrt(a²+b²+2ab cos(theta)). A bound of 0°, 2°, or 5° around interpolated source flexion constrains achievable target reach. These are engineering tolerances, **not biological limits, safety thresholds, or prescribed exercise technique**. At near-straight singularity the existing solver has a small numerical reach clamp. Report residuals rather than stretching bones. Signed bend-plane angle uses the direction of the cross product; exclude nearly collinear pairs (cross product length <= 0.1) and report qualifying counts because these differ between methods.

## Held-out intermediate frames (12,433; 24,866 leg-frame comparisons)

| Candidate | Mean ankle displacement error (mm) | Mean knee displacement error (mm) | Mean knee flexion proxy error (°) | Max knee flexion proxy error (°) | Mean directed bend normal error (°) |
|---|---:|---:|---:|---:|---:|
| 007 translation | 8.786 | 6.063 | 0.186 | 10.694 | 0.213 |
| Unbounded IK | 0.393 | 5.855 | 0.947 | 27.805 | 0.718 |
| 0° source-bound IK | 2.785 | 5.566 | 0.187 | 10.699 | 0.723 |
| 2° source-bound IK | 0.691 | 5.565 | 0.786 | 11.869 | 0.720 |
| 5° source-bound IK | 0.462 | 5.718 | 0.893 | 11.869 | 0.719 |
| 0° + source bend-plane cue | 2.785 | 4.680 | 0.187 | 10.699 | 0.495 |
| 2° + source bend-plane cue | 0.691 | 4.560 | 0.786 | 11.869 | 0.492 |

The 0°+plane candidate reduces ankle mean error by 68.3% and knee positional mean error by 22.8% relative to translation alone, while almost preserving its mean flexion-proxy error. It nevertheless increases mean bend-normal error. The 2°+plane candidate reduces ankle mean error by 92.1% and knee mean displacement error by 24.8%, at a higher angular error. Unbounded IK produces a dangerous-to-overinterpret metric tradeoff: near-perfect ankle alignment can coexist with ~28° maximum flexion distortion on source keyframes/intermediate frames. No single candidate dominates the metrics. Segment length error is less than 1e-5 mm across all tested frames; source-angle bound residuals are near floating-point precision. Those checks are numerical invariants, not anatomical validation.

## Reproduce
Use benchmark 006's download helper and segmentation checksum, then benchmark 007's V20 runtime setup. Execute:
`python benchmark_008.py Segmentation.csv EX6_NPY_DIR RIG_RUNTIME benchmark_008_results.json`
Python requires NumPy/pandas, Node and Three.js. The script copies the JS runner into runtime and uses temporary local source frames. JSON includes all frames, source keyframes, withheld intermediate frames and source binary label groups.

## Release decision
Do not integrate into coaching. Source-relative position errors are scaled target-rig errors, not patient-space error. Flexion and plane normals are geometric proxies, not anatomical joint-coordinate measurements. The source dataset lacks measured foot-floor contact forces, cross-sectional tissue deformations and independently reviewed rendered outputs; the solver does not account for ankle articulation, tibiofemoral translation, axial rotations, cartilage geometry or mesh collision. Next: explicitly validate geometric floor/contact proxies with recorded feet and a measured floor when available; investigate maximum interpolation errors and source timing; then validate meshes and have rendered sequences independently assessed.
