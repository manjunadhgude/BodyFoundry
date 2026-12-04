# Benchmark 016 — source-defined MRI knee frames and measured motion inversion

## Result
Recovered the authors' femoral and tibial reference coordinate systems from the companion finite-element model and checked them against the same specimen's MRI and aligned CT surfaces without fitting. This closes the missing **source-model frame definition** in Benchmark 015, not independent physical validation.

Source: S192803 dataset https://zenodo.org/records/10521352 (DOI 10.5061/dryad.zkh1893gw); companion Andreassen et al. model and processing code https://zenodo.org/records/10416664, related publication https://doi.org/10.1115/1.4063627. Record archive directory is named MRI-LKA, while its processing-code directory is MRI-KLA. Extracted three aligned CT meshes, original model reference-node file, landmark-node file and three bone inputs using verified ZIP ranges and entry CRC32; processing code archive MD5 verified. No third-party raw data is redistributed. Patellar model node definitions are commented out in this source input and no patellar frame is certified.

## Surface consistency test
Using source reference nodes 1980001–4 (femur) and 1280001–4 (tibia), create orthonormal local-to-model transforms as defined in the authors' processing script. Candidate MRI-to-local transforms are inverse matrices. The published z-axis nodes agree with reconstructed orthonormal z directions within 0.000023 degrees. No geometry fitting, rescaling, interpolation or corrective rotation performed.

The model bone triangle meshes are cropped near the knee, while native MRI meshes extend beyond these boundaries. Sample up to 6000 deterministic query vertices (uniform over vertices, not surface area), use exact closest target triangle via VTK static cell locator. Evaluate the MRI→model overlap on vertices whose scanner z lies at least 5 mm inside model z bounds. Full-surface metrics are retained, but cannot be interpreted as registration error because of cropping.

| Comparison | Femur median / 95th percentile (mm) | Tibia median / 95th percentile (mm) |
|---|---:|---:|
| Raw MRI → source FE model, overlap only | 0.0116 / 0.0470 | 0.0119 / 0.0507 |
| Source FE model → raw MRI | 0.0087 / 0.0578 | 0.0090 / 0.0553 |
| Raw MRI transformed by authors' frames → aligned CT | 1.0463 / 3.5742 | 0.1359 / 1.4555 |
| Source FE bone transformed by authors' frames → aligned CT | 0.9916 / 3.2370 | 0.3445 / 2.1967 |

Overlap MRI-to-FE maximum sampled distances: femur 0.130 mm; tibia 0.639 mm. MRI-to-CT maximum sampled distances: femur 14.325 mm, tibia 3.223 mm. CT discrepancies must not be hidden; authors' model geometry and the two imaging modalities aren't identical. MRI and FE surfaces share source data: overlap consistency is not independent segmentation validation or scanner accuracy.

## Measured motion inversion
Implement the original processing code's Grood-Suntay left-knee convention for the relative transform tibia-local to femur-local, using atan2 to avoid quadrant ambiguity in the observed angle domain. For raw angles alpha/beta/gamma (negate left-side VV and IE from the clinical columns), R = Rx(-alpha) Ry(-beta) Rz(-gamma). Solve the linear translation system with raw ML = -clinical ML, AP projected perpendicular to femoral ML and tibial SI, and SI projected onto tibial SI. Re-evaluate the six measured quantities after inversion.

| Trial | Rows | Measured flexion range | Max angle/translation algebraic residual |
|---|---:|---:|---:|
| PFLEX Ext 0 | 9000 | 5.27–76.89 deg | 2.14e-14 deg or mm |
| PFLEX Ext 50 | 10000 | 46.09–117.46 deg | 4.27e-14 deg or mm |

All 19,000 rows reconstructed with proper rotations (maximum determinant deviation 1.56e-15). Reference model flexion is -6.125 degrees; it is not the recorded passive-trial starting position. The published filtered measurements are not full motion-capture transforms, so inversion verifies the algebra, not measured pose accuracy.

## Gate
Research-only. Next: apply reconstructed tibial motion relative to fixed femur in the native MRI frame, audit bone/cartilage contacts at selected measured frames, assess geometric residuals and use source FE data for tissue response instead of treating rigid geometric intersection as pressure. Patellar motion, ligament attachment/load and deformable tissue validation remain outstanding. No muscle deformation or incorrect-form animation clinically approved. No production APK change.

## Reproduce
Use 015 acquisition first. Then:
```bash
python download_knee016.py KNEE015 KNEE016
python benchmark_016.py KNEE015 KNEE016 benchmark_016_results.json
```
Dependencies: numpy, scipy, vtk, openpyxl. Cached ranges can be replayed with --cached.
