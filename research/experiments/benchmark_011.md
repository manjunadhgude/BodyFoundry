# Benchmark 011 — rigid knee collision and ankle-anchor constraint

## Question
Can a purely geometric adjustment remove the femur–tibia surface intersections reported in Benchmark 010 without changing the original ankle anchor? This is a failure-diagnosis experiment, not a knee joint simulator or a coach-approved animation.

## Inputs and method
Six actual V20 meshes (bilateral femur, tibia, patella; Z-Anatomy CC BY-SA 4.0). The Node extractor asserts every vertex of each selected mesh is rigidly weighted to one bone, and reads the original V20 rig matrices and knee/ankle anchors. All six meshes passed closed edge-incidence testing after exact-coordinate welding. Sample eleven equally spaced phases 0–0.5 of the authored squat preset, both legs (22 leg-pose observations, not 22 independent human trials). The preset name is a software label, not a validated form rating. Original source ZIP SHA256: b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698; anatomy-data.js SHA256 is embedded in the results.

- Baseline: original V20 transforms.
- Distal-only: rigidly translate tibia and patella along the rig knee-to-ankle direction.
- Direction search: choose shortest sampled crossing-free translation among distal and 26 tibia-frame directions. Search steps 2 mm to 60 mm, then 12 bisection iterations over the first crossing-free bracket.
- Fixed-ankle arc search: rotate the original tibia/patella pair around the original ankle anchor, preserving distance between transformed knee and ankle by rigid motion. Explore 16 tangent-plane azimuths, up to 60 mm arc length, with the same grid and refinement. This changes the tibial orientation and separates its proximal anchor from the original knee point. Patella moves rigidly with tibia as in this geometric proxy, not a physiological patellar tracking model.

VTK 9.3.1 counts surface contact triangle pairs with zero configured box/cell tolerances; verify final candidates against rebuilt meshes; independently count vertices classified inside the opposing closed bone. Sampled minimum vertex–surface distance is not an exact continuous surface minimum, clearance requirement, or cartilage thickness. Pose and direction samplings are finite and results are not global minima. No new animation is exported.

## Results
| Metric, across 22 observations | Baseline | Distal-only | Direction search | Fixed-ankle arc |
|---|---:|---:|---:|---:|
| Observations with zero femur/tibia crossing pairs | 0 | 22 | 22 | 22 |
| Maximum femur/tibia crossing pairs | 237 | 0 | 0 | 0 |
| Max tibial vertices inside femur | 149 | 0 | 0 | 0 |
| Max femoral vertices inside tibia | 82 | 0 | 0 | 0 |
| Max original knee anchor separation (mm) | 0 | 21.411 | 20.678 | 41.742 |
| Max original ankle anchor movement (mm) | 0 | 21.411 | 20.678 | <0.000001 |
| Max relative tibia rotation change (degrees) | 0 | 0 | 0 | 6.533 |

All sampled femur/patella triangle crossing counts were zero at baseline and in all three adjusted candidates. Actual cartilage, tibia/patella collision, patellar tracking, feet-ground contact, other chain structures, forces, muscle lengths, tendon tensions, dynamic consistency and load are not validated in this experiment. The bilateral results are symmetric because the authored model/motion is symmetric. No tolerance band or physiological acceptance threshold is inferred from these results.

At phase 0.5, the two methods using translation reduced 230 femur–tibia crossing pairs to zero but displaced the ankle by 21.411 and 20.678 mm respectively. Fixed-ankle rotation preserved the ankle anchor numerically but required 41.742 mm of separation from the original knee anchor (6.533 degree change). Even if the surfaces appear separated, a displaced knee anchor can invalidate the skeleton and surrounding tissue attachments. No method is ready for production.

## Reproduction
Use original V20 motion-rig.mjs, contact-solver.mjs, contact-spec.mjs and Three.js 0.160.1 in RIG_RUNTIME. Python tested with NumPy 2.3.5, SciPy 1.17.0, VTK 9.3.1. 
```sh
python benchmark_011.py V20_SOURCE_ZIP RIG_RUNTIME benchmark_011_results.json
```
The script copies the sibling benchmark_011.mjs extractor to the runtime and asserts zero femur/tibia crossings in every returned correction and numerical ankle preservation in fixed-ankle candidates. Raw result JSON includes every sampled observation.

## Scientific next gate
Reject both geometric corrections for app release. Establish measured joint coordinate systems and coupled rotational/translational kinematics; introduce compatible specimen-specific cartilage, menisci and ligament attachment geometry, material properties and load constraints; compare motion/contact against independent experimental measurements. Open Knee(s) is a relevant open research resource: eight specimen-specific knee models and associated digital assets, including bones, cartilages, menisci and ligaments. It does not by itself validate transfer to the V20 atlas or active loaded squat. Reference: https://doi.org/10.1007/s10439-022-03074-0 . Independent human expert review of form demonstrations remains a separate gate.
