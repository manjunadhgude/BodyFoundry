# Benchmark 015 — co-specimen MRI geometry and measured knee motion

## Provenance and access
Andreassen T, Hume D, Hamilton L, Hegg S, Higinbotham S, Shelburne K, University of Denver, Subject-specific knee models, data and results for specimen S192803 (2024), https://doi.org/10.5061/dryad.zkh1893gw, accessible mirror https://zenodo.org/records/10521352. Zenodo metadata specifies CC0. Cite the data creators and related papers https://doi.org/10.1115/1.4051834 and https://doi.org/10.1115/1.4063627 per supplied README. Raw data not redistributed here. README acquired and matched published MD5 47b71f63379aad0e4b5505a6fcba39d8; Results.zip also acquired and matched published MD5 7dcbdce277657e0e8190778ae46aba32, but those are simulation outputs and not treated as measurements or analyzed in this benchmark.

The Dryad API file download required a bearer token, so used the public Zenodo mirror. Open Knee(s) DOI https://doi.org/10.18735/b0zv-n395 and PyFEBio example were identified, but not combined with this specimen. KRLM dataset used in Benchmarks 013–014 is a different cohort and MUST NOT be directly assigned to S192803.

Downloaded only necessary ZIP ranges for the 12 native MRI STL structures and the two filtered RKS passive-motion spreadsheets. Verified central-directory CRC32, decompressed size and source filename for each selected entry. SHA256 values in result manifest, not a claim of verifying MD5 of entire large ZIP archives. Original MRI scanner frame is common to these 12 tissues; kinematic data use the authors' joint-coordinate convention. Same subject does not mean coordinate systems are interchangeable. README describes separately aligned CT scans and an aligned HyperMesh model; the actual rigid registration from scanner coordinates to measured joint frames has not yet been recovered.

## Methods and results

VTK 9.3.1 STL reader with exact coincident vertex merging, NumPy 2.3.5. All 12 STL surfaces in the common MRI frame:
- 3 bone meshes (femur, tibia, patella)
- 3 cartilage surfaces (femoral cartilage and medial/lateral tibial cartilage)
- 2 menisci (medial/lateral)
- 4 ligaments (ACL/PCL/MCL/LCL)
- 631,032 triangles, 315,536 merged vertices, no zero-area triangles at tested threshold, no boundary edges or edges incident to >2 faces. Edge incidence does not validate consistent winding, self-intersection or anatomical segmentation accuracy. Volume is oriented algebraic volume only.
- Local units treated as mm, consistent with dataset scale and motion translation units. No scale change, automatic repair or smoothing performed.

18 reference surface-pair audits: VTK collision triangle-pair count and deterministic up to 3000 source vertices nearest target triangle distances in both directions. The minimum sampled distance is not the exact surface minimum; triangle crossings are not contact pressure, physical overlap volume, containment or injury. Near-bone ligament vertices and crossings do not establish clinical attachment footprint or insertion accuracy.

| Mesh pair | Surface-crossing triangle pairs, native MRI |
|---|---:|
| Femur–Tibia | 0 |
| Femur–Femoral cartilage | 3494 |
| Tibia–Medial tibial cartilage | 1227 |
| Tibia–Lateral tibial cartilage | 359 |
| Femoral cartilage–Medial tibial cartilage | 174 |
| Femoral cartilage–Lateral tibial cartilage | 0 |
| Medial tibial cartilage–Medial meniscus | 292 |
| Lateral tibial cartilage–Lateral meniscus | 0 |

Bone-cartilage and ligament-bone overlaps may reflect reconstructed/attached surfaces; actual acceptable interface and segmentation tolerances require model-specific assessment. Original femur/tibia sampled nearest surface distances 4.144 mm (femur-to-tibia) and 4.078 mm (tibia-to-femur); not a clinical joint-space width.

### Rigid geometric perturbation (not a physical simulation)
Translate femur and femoral cartilage together using the normalized vector between bone bounding-box centers in the MRI scanner frame, not a validated mechanical axis. No change to tibia/menisci/ligaments. Synthetic perturbation for sensitivity, not a gym exercise or a prescription.
| Shift (mm; + away) | Femur–Tibia | Femoral cartilage–Medial tibial cartilage | Femoral cartilage–Lateral tibial cartilage |
|---:|---:|---:|---:|
| -3 | 0 | 1001 | 560 |
| -1 | 0 | 513 | 320 |
| 0 | 0 | 174 | 0 |
| +1 | 0 | 0 | 0 |
| +3 | 0 | 0 | 0 |

Even with zero bone surface crossings, cartilage surfaces can cross. Pure rigid separation removes those crossings without guaranteeing realistic contact, tissue attachment preservation or mechanics.

### Measured motion (same specimen, different coordinate frame)
| Filtered RKS passive trial | Rows | Observed TF flexion range |
|---|---:|---:|
| PFLEX Ext 0 | 9000 | 5.27–76.89 deg |
| PFLEX Ext 50 | 10000 | 46.09–117.46 deg |

19,000 time rows, each with finite 18 joint kinematics fields (TF, PF, PT × 6 DOF), strictly increasing times. 9000-row trial has **all six force/moment columns missing**; they are not zero and not imputed. 10000-row trial has all six force/moment fields present. Passive experimental data, not living loaded squat. No conversion to MRI coordinates or animated deformation has yet been attempted; registration requires the authors' aligned/model assets and verified conventions.

## Reproduce

`python download_knee015.py INPUT_DIRECTORY` (public Zenodo ranges; CRC verified, requires network)
`python benchmark_015.py INPUT_DIRECTORY benchmark_015_results.json`

Python NumPy 2.3.5, VTK 9.3.1, openpyxl 3.1.5; synthetic cube contact and closest-point sanity checks passed, SHA256 checks for 14 entries, shape/finiteness and increasing time verified. Result JSON contains all topology, 18 pair audit results, five perturbations, and per-channel measurement ranges/missingness. No raw measurements or geometries published to BodyFoundry.

## Decision and next gate
A meaningful improvement is acquiring co-specimen experimental motion and 12 high-resolution anatomical meshes. Do not mistake static geometry or co-specimen provenance for registered and validated movement. Next recover the authors' alignment transforms and clinical coordinate definitions (particularly tibial/femoral frames), verify rigid registration on paired landmarks or equivalent source geometry, recreate measured passive motion on compatible bones, then solve and compare soft tissue contact and attachments. Patellar cartilage, quadriceps/patellar tendon, muscle deformation, full body and independently reviewed exercise animations are not present in this 12-mesh subset. No APK change; no claim of physiological correctness.
