# Benchmark 019 — cartilage mesh recovery, pressure-node mapping and model-mechanics audit

## Result
Recovered the exact included tibial/femoral cartilage input variants, used the source element IDs to reconstruct exterior faces, and mapped all 30,148 exported pressure-node IDs to the source reference coordinates. **Static node identity gate passed; time-resolved pressure mapping and physically accurate cartilage deformation remain unvalidated.**

Source: Andreassen et al., S192803, companion working models https://zenodo.org/records/10416664 and results https://zenodo.org/records/10521352 (DOI 10.5061/dryad.zkh1893gw). CRC32 checked 12 selected input entries against original ZIP central directory and recorded SHA256. Selected ZIP ranges downloaded, not a whole-archive MD5 assertion. The source result archive MD5 was previously verified. No third-party raw data redistributed.

## Critical correction to Benchmark 018
Active passive-flexion input deck S192803_MAIN_LAXITY_Passive_Flex.inp includes CART1-FEMUR-S192803L_2.inp, CART2-TIBIA-S192803L_2.inp and PROPS-CART.inp. The latter explicitly assigns three cartilage sets to rigid bodies with reference nodes 2050000 (femur), 5130000 (lateral tibia), 5130001 (medial tibia), coupled to bone reference nodes. Although an isotropic elastic card specifies E=12 N/mm², Poisson ratio 0.45, damping and density, **the active rigid-body constraint precludes cartilage deformation in this supplied configuration.** The pressure-overclosure law is a compliance surrogate. The supplied deck is intended for passive flexion; exact ODB-to-deck file identity is not supplied, so this is a source-deck classification rather than proof of the precise runtime deck. See Abaqus rigid body option: https://docs.software.vt.edu/abaqusv2026/English/SIMACAEKEYRefMap/simakey-r-rigidbody.htm.

Both active tibiofemoral contact pairs use penalty contact, weight 0.5, friction coefficient 0.03 and a tabular pressure-overclosure interaction with contact damping coefficient 0.001:
| Overclosure (mm) | Tabulated pressure (N/mm² convention) |
|---:|---:|
| -0.01 | 0 |
| 0 | 0.0000001 |
| 0.05 | 0.3233403 |
| 0.10 | 0.6466806 |
| 0.20 | 1.3390381 |

These are source parameters, not biological material calibration for a living user's knee. Do not invert raw dynamic CPRESS into tissue strain/overclosure, use the elastic card as a validated deformable tissue law, or assume the final pressure table value is a cap. Abaqus reference: https://docs.software.vt.edu/abaqusv2026/English/SIMACAEITNRefMap/simaitn-c-normalinteraction.htm.

## Geometry and topology
Parsed continued C3D8R connectivity and exact source node IDs from the included _2 meshes. Both tibial variants have identical element IDs and ordered connectivity; maximum corresponding node-position difference is 0.18058 mm. The selected active _2 variant is used throughout.

Reconstructed all free quad faces by unordered four-node face incidence (one occurrence), consistent with active *SURFACE, TYPE=ELEMENT listing complete element sets without face identifiers. This is a static mesh reconstruction, not an Abaqus contact-trimming reproduction. Official documentation: https://docs.software.vt.edu/abaqusv2026/English/SIMACAEELMRefMap/simaelm-r-3delem.htm and https://docs.software.vt.edu/abaqusv2025/English/SIMACAEVERRefMap/simaver-c-trim.htm.

| Structure | Volume elements | Volume nodes | Exterior quads | Exterior nodes |
|---|---:|---:|---:|---:|
| Femoral cartilage | 14,775 | 20,584 | 11,170 | 11,172 |
| Medial tibial cartilage | 27,864 | 35,600 | 15,156 | 15,158 |
| Lateral tibial cartilage | 44,716 | 52,376 | 14,988 | 14,990 |
| Total | 87,355 | 108,560 | 41,314 | 41,320 |

No face incidence >2, no boundary edge incidence other than 2, no zero-area triangles after stated quad triangulation, and no nonpositive element Jacobian at center or eight Gauss locations. These sampled checks do not exclude warped faces, self-intersections, weak mesh quality or defects between test points. Source MRI-to-FE geometric agreement audited without alignment fitting (5000 sampled vertices or all if fewer, unsigned closest triangle):
| FE boundary -> native MRI | Median discrepancy (mm) | 95th percentile (mm) | Max sampled (mm) |
|---|---:|---:|---:|
| Femoral cartilage | 0.01206 | 0.85734 | 1.70146 |
| Medial tibial cartilage | 0.00600 | 0.20505 | 0.80818 |
| Lateral tibial cartilage | 0.01380 | 0.42831 | 1.77682 |

Reverse MRI-to-FE samples show larger discrepancies, max 4.91790 mm on femoral cartilage, 1.45420 mm medial, 2.60766 mm lateral. Not an independent segmentation validation.

## Pressure IDs and outlier investigation
| Compartment | Exported IDs | Matched to exact free-boundary IDs | Missing or extra |
|---|---:|---:|---:|
| Medial | 15,158 | 15,158 | 0 |
| Lateral | 14,990 | 14,990 | 0 |

This exact set correspondence is stronger than approximate registration. It confirms final exported node IDs match the source reference mesh boundaries, not time-resolved positions or clinical pressures. At final frame, 691 medial and 838 lateral positive raw values. Optional reproducible local CSV contains all node IDs, 3D reference coordinates and final-frame signed raw CPRESS values. The source export loop writes pressure by positional index and overwrites labels at every frame, so **earlier frame-to-node assignment is not proven**. Do not generate a time-resolved heatmap from it unless per-frame label correspondence is independently confirmed.

| Peak-column diagnostic | Medial | Lateral |
|---|---:|---:|
| Earlier frame | 18 | 32 |
| Final saved ID at that column | 5001006 | 5077031 |
| Raw maximum | 573.9211 | 42.9732 |
| Ratio to last tabulated pressure | 428.61 | 32.09 |
| Reference-coordinate distance from native MRI surface, mm | 0.00591 | 0.10928 |
| Quad-edge neighbor count | 4 | 4 |
| Adjacent exported column values at same frame | 1.47–518.03 | -4.93–40.85 |
| Raw value at same column in final frame | 0 | 42.9575 |

Neighbor comparisons are conditional on stable label ordering. Raw extreme values exceed the last table entry markedly, not evidence of tissue failure or clinical allowable load. Solver extrapolation, dynamics, penalty, local contact geometry, nodal averaging and export provenance need investigation. No artificial pressure clipping, no inference of deformation, no unverified heatmap. Approximate lumped triangulated nodal area is a geometry diagnostic only, not solver contact integration weights.

## Reproduce
```bash
python download_knee019.py KNEE016 KNEE019
python benchmark_019.py KNEE015 KNEE016 KNEE019 benchmark_016_results.json benchmark_019_results.json --export-static-nodes
```
Dependencies NumPy, SciPy, VTK. Optional local node map is generated from original source files; raw data not committed. All numeric summary and model provenance committed. No production APK change.

## Next
Construct and verify a genuinely deformable cartilage *material/contact* benchmark, starting from independently known analytical and computational compression/contact solutions; use open solvers if suitable. Obtain independently measured cartilage strain/thickness/contact evidence for realistic geometry and material calibration before any user-facing depiction or injury claim. Source MRI-KLA compliance results must not be treated as deformable tissue ground truth.
