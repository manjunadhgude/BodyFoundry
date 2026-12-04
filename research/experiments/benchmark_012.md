# Benchmark 012 — direction-dependent squat kinematics and anchored axial perturbations

## Scope
The prior benchmark removed femur/tibia intersections only by breaking original knee/ankle constraints. Here we diagnose two missing ingredients: loaded flexion and extension are not necessarily kinematically reversible, and axial rotation alone does not guarantee geometric contact.

## Independent published observations
Kono K, Yamazaki T, Taketomi S, Inui H, Tanaka S, Tomita T (2024), "In vivo three-dimensional kinematic comparison of normal knees between flexion and extension activities", doi:10.1016/j.asmart.2024.01.003 (https://pmc.ncbi.nlm.nih.gov/articles/PMC10850127/). Fluoroscopy of 20 knees from 10 volunteers during continuous squats reported a mean femoral external rotation change of 13.7 degrees (SD 5.5) between 0 and 50 degrees of flexion on descent. Significant direction-dependent rotation over 10–40 degrees and medial AP position over 10–60 degrees were reported. This is published aggregate evidence, not a universal target, patient-specific estimate or individual trial recording. Data correspond to the study's own image-registered coordinate conventions. We do not test a statistical difference or interpret SD as a safe range.

Open Knee(s) (https://doi.org/10.1007/s10439-022-03074-0) provides specimen-specific finite element assets and passive testing. Capetta, Sancisi and Conconi (2026), https://doi.org/10.6092/unibo/amsacta/9129, provides data for six cadaveric limbs under unloaded and multi-axis loading experiments (CC BY 4.0). Their repository archive was identified but its binary download was not retrievable in this session. No raw data from either resource was imported or analyzed. Neither passive nor cadaver loading is directly equivalent to a living squat. Do not transfer unregistered specimen coordinate curves into the V20 atlas.

## Actual V20 experiment
Original V20 motion rig and rigid Z-Anatomy bones. 201 phases over one complete squat cycle, both knees (402 leg-pose evaluations). Use segment direction between rig hip/knee/ankle points to compute sagittal-like 3D flexion proxy (angle between proximal leg directions); compute axial proxy as signed angle between femoral and tibial transformed atlas X axes projected onto the plane perpendicular to the knee-to-ankle axis. Neither is the study's image-registered joint coordinate system. The axial proxy includes coordinate/segment orientation coupling and is NOT a validated anatomical rotation. Examine paired descent/ascent matrices directly to test reversibility without relying on that proxy. Interpolate proxy vs proxy angle only inside the shared interval.

At the sampled pose nearest 50 degrees of flexion proxy, apply nine rigid rotation perturbations around each tibial knee–ankle line; both tibia and patella move as a rigid pair (not physiological patellar tracking). Magnitudes include ±13.7 degrees and ±(13.7 ± 5.5) degrees from the published aggregate change, only as a diagnostic set; also ±5 and 0. This is not a transfer of a clinical rotation sign, absolute pose, or an instructed movement. Both endpoint anchors preserved numerically. VTK counts crossing surface triangles for femur/tibia, femur/patella, tibia/patella.

## Results
- Both legs flexion proxy spans 7.85–89.18 degrees.
- Left axial proxy spans -0.065 to 7.300 degrees (right mirror sign). Left at 50 degree proxy: 4.248 degrees both descent and ascent. Direct comparison to 13.7 degrees is invalid (different coordinate frames and initial conditions).
- Paired descent/ascent poses have effectively identical matrices and the same axial proxy at all eight interpolated angle points. Model cannot encode measured direction dependence regardless of the proxy coordinate definition.
- At phase 0.27 (nearest 50-degree proxy), unperturbed femur/tibia crossing count: 147 per knee.
- 18 perturbed leg-poses: all preserve both original knee/ankle anchors, all retain femur/tibia triangle crossing pairs (127–151). No candidate at any tested axial angle removes intersection. No femur/patella or tibia/patella surface crossings detected in this limited sweep. These counts do not certify valid contact, full containment, cartilage health, pain or injury.
- Cannot infer that a human squat is harmful based on this artificial geometry artifact.

## Reproduction
```sh
python benchmark_012.py V20_SOURCE_ZIP RIG_RUNTIME benchmark_012_results.json
```
Use Three.js 0.160.1 and original V20 motion-rig.mjs, contact-solver.mjs and contact-spec.mjs. Python NumPy 2.3.5, SciPy 1.17.0, VTK 9.3.1. Mesh hash and every sample in result JSON. The raw atlas meshes are not redistributed. Python/Node syntax check passed; verified 201 samples/leg, paired matrix discrepancy below 1e-6, proxy differences below 1e-8 degrees, all 18 anchor errors below 1e-7 mm and all 18 crossing counts nonzero.

## Decision
Direction-symmetric animation is insufficient to represent the reported living-knee motions. Axial perturbations do not solve bone contact; a simultaneous solve with measured/registered joint axes, coupled translations, compatible cartilage and meniscus geometries, attachment and load constraints is required. Next: acquire and audit a specimen-specific experimental dataset with coordinates and loads, then evaluate a registered six-degree-of-freedom transform on compatible geometry. Do not substitute the published group mean for individual trajectories or publish these diagnostic perturbations as instructional animations. Independent review is still outstanding.
