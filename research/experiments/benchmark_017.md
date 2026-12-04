# Benchmark 017 — measured knee-pose replay and rigid geometric contact audit

## Provenance, scope and result
Same cadaver specimen S192803, experimental filtered passive flexion from Andreassen et al. data (https://zenodo.org/records/10521352; DOI 10.5061/dryad.zkh1893gw) and source model frames and cropped FE bone geometry from https://zenodo.org/records/10416664; see benchmarks 015 and 016 for acquisition, CRC and SHA checks. The measured kinematics are not gym exercise data. Research-only.

**Pose replay implemented; anatomical-contact gate not passed.** All 46 selected measured poses replayed using the source-defined femur/tibia frames, with rigid bone and cartilage meshes. Four poses exhibited bone surface crossings, and every pose had medial cartilage crossings. The same four bone-crossing poses were identified in the authors' cropped FE geometry. This is a model failure signal, not a diagnosis or evidence that the specimen's real bones intersected.

## Method
Given F (femur-local to MRI/model), T (tibia-local to MRI/model) from benchmark 016, and P (recorded six-component tibia-to-femur joint transform), move the native tibia by D = F P inverse(T), keeping femur fixed. Both tibial cartilage surfaces move with the tibia; femoral cartilage stays with femur. The native reference P = inverse(F) T produces identity D. No scale, pose correction, interpolation, collision repair or tissue deformation.
- Sample 21 evenly spaced row indices plus flexion extrema per trial, 23 unique poses per trial from 19,000 source rows.
- Check reconstructed six-component pose round-trip tolerance 1e-9 and rigid pairwise distance preservation.
- VTK collision detection (zero box and cell tolerances, all contact triangle pairs) for six cross-bone pairs. Known separated/intersecting cubes and matrix reset controls passed; native reference crossing counts match benchmark 015.
- Deterministic 1500 vertices per structure; bone vertices within +/-65 mm local SI of clinical origin; cartilage all vertices eligible. Exact closest target triangle for each sampled vertex, unsigned distances in both directions. Sampled distance is not exact minimum, joint space width, pressure, penetration or contact area.
- Apply +/-1 mm synthetic translation along fixed femoral SI at each trial's min/max flexion. These are sensitivity perturbations, not statistical uncertainty bounds.
- Cross-check all poses on original cropped Abaqus R3D3 femoral and tibial meshes; no solver run, no remeshing. Source MRI/FE geometries share provenance, not independent validation.

## Observed rigid candidate crossings
| Mesh pair | Poses with crossings / 46 | Crossing triangle pairs, min–max |
|---|---:|---:|
| Femur – tibia | 4 | 0–46 |
| Femoral cartilage – medial tibial cartilage | 46 | 954–1302 |
| Femoral cartilage – lateral tibial cartilage | 0 | 0–0 |
| Femur – medial tibial cartilage | 46 | 153–369 |
| Femur – lateral tibial cartilage | 0 | 0–0 |
| Femoral cartilage – tibia | 46 | 380–520 |

The 23 selected PFLEX Ext 0 poses had no bone crossings. PFLEX Ext 50 had four positive cases at approximately 110.14–111.12 degrees flexion. The same four cases had 30–35 crossing triangle pairs on the cropped FE meshes versus 40–46 on native MRI meshes. Counts depend on tessellation; presence/absence concordance is the useful comparison here. No raw-only or source-FE-only positive cases among the sampled 46 poses. On the cropped FE femur the crossing face-center bounds localize to the region x=-37.23 to -33.74, y=75.63 to 77.00, z=-26.31 to -22.35 mm (native model coordinates).

At maximum flexion 117.46 deg of the second trial, native bone crossing count was zero, but a -1 mm synthetic SI shift produced 48 crossing pairs. At the first trial's minimum flexion 5.27 deg, medial cartilage crossing count changed from 1170 to 482 (-1 mm) and 1482 (+1 mm). These examples demonstrate alignment sensitivity, not measured strain or pressure. Same-rigid-transform control on tibia and bound medial cartilage preserved 1227 interface crossings and sampled interpoint distances to 1.43e-14 mm.

## Limitations and gate
Rigid cartilage is not realistic deformable contact. Even zero surface crossings do not establish no containment, healthy contact, or absence of injury. Frame convention inversion is not independent movement validation; source CT/MRI alignment differences and registration/segmentation uncertainty persist. The cartilage reference includes native model surface intersections. No meniscus motion, ligament strain/force, patella, muscle deformation, joint loads, contact area or pressure solved. The examined experimental positions are passive cadaver motion, not exercise form. No smooth animation, user-facing technique instruction, injury labels, or APK changes authorized by this result.

Next benchmark: inspect the authors' MRI-KLA passive-flexion finite-element contact pressure, contact area, reaction load, ligament-force and kinematic outputs (available in Results.zip). Establish units, definitions, model-vs-measured alignment and whether contact predictions are comparable. Do not treat simulation outputs as independent measurements or infer pressure from triangle counts.

## Reproduce
```bash
python benchmark_017.py KNEE015 benchmark_016_results.json benchmark_017_results_full.json
python benchmark_017_bone_crosscheck.py KNEE016 benchmark_016_results.json benchmark_017_results_full.json benchmark_017_bone_crosscheck_results.json
python benchmark_017_export.py benchmark_017_results_full.json .
```
Dependencies: numpy, scipy, vtk, openpyxl. Raw source data not redistributed. Committed summary and two compact trial JSONs retain detailed sampled poses, transforms, distances and sensitivity results; column definitions are in the JSONs. Separate cross-check JSON contains all 46 source-FE comparisons.
