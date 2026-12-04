# Benchmark 018 — finite-element tissue-output integrity and same-pose geometric replay

## Scope and sources
S192803 MRI-KLA passive-flexion model, published results archive https://zenodo.org/records/10521352 (DOI 10.5061/dryad.zkh1893gw) and companion processing scripts/model https://zenodo.org/records/10416664 (related publication DOI 10.1115/1.4063627). Verified both whole archive MD5 values previously published in metadata, ZIP read CRC, record individual SHA256. No raw files redistributed. Outputs are finite-element predictions, **not direct measurements**. This MRI-KLA model is not the RKS experimental loading scenario used in 017; no time/angle matching or assumption of identical protocols.

**Follow-up correction (019):** The supplied MRI-KLA input deck explicitly assigns all three cartilage element sets to rigid bodies. Its pressure–overclosure contact compliance is not deformable cartilage mechanics. See [Benchmark 019](benchmark_019.md). The numerical checks below remain unchanged.

## Integrity
Read 5 MAT and 5 CSV outputs for 51 time frames, 0–1 s simulated time, flexion -6.1251–90.6991 deg. All timestamps match to <1e-6 s. All 5 CSV numerical matrices agree with matching MAT values within 5.01e-7 (CSV rounding, mixed units). Recomputed relative transforms from global frames and Grood–Suntay coordinates agree to 1.43e-14 numerical units. Tibial-coordinate contact vectors and centers of pressure reconstruct with zero numeric residual at stored precision. This independently checks internal consistency, not experimental validity.

### Critical ligament-label defect and correction
The original GET_ELEMS_CTF1_Full.py sums individual CTF1 forces into columns indexed by **numeric Bundle_Group_Number**, but generates the CSV header from alphabetically sorted unique bundle names. Nine of 14 columns are mislabeled; don't use original combined CSV labels. Correct from MAT Ligament_Labels, unique element IDs and group IDs. Re-summed all 31 individual element histories to 14 bundles over all 51 frames: **zero numerical residual**. This correction is stored in benchmark_018_results.json; all frame-level combined values are written with the verified bundle order.

| Original CSV header | Correct numeric group |
|---|---|
| MCL_D | MCL_M |
| MCL_M | MCL_P |
| MCL_P | MCL_D |
| PCAP_L | POL |
| PCAP_M | PCAP_L |
| PCL_AL | PCAP_M |
| PCL_PM | PCL_AL |
| PFL | PCL_PM |
| POL | PFL |

Individual label PCL_PM1 is duplicated for elements 70002 and 70003; use element IDs instead of renaming unproven anatomy. Another source header defect: ContactLoad CSV labels CFN components as mm, but original export reads CFN (normal-contact force) not displacement. Use N under source model N-mm unit convention; centroid XN components are mm. GSDynamics loads are CTM1/CTF1 connector total moment/force components in N*mm and N, **not** total joint reaction vectors or contact forces.

Selected corrected model signed connector-force extrema (N), not measured ligament tension:
- ACL_AM: 81.15 to 333.11
- MCL_P: -3.11 to 568.56
- PCL_AL: -16.80 to 382.65
- PFL: 89.75 to 156.37

Preserve signed values; no clamp to tension, no force-to-strain conversion without connector model and reference length.

## Cartilage pressure and area audit
| Metric | Medial | Lateral |
|---|---:|---:|
| Exported CPRESS node IDs | 15158 | 14990 |
| Values (51 frames) | 773058 | 764490 |
| Negative values | 8224 | 1771 |
| Frames with negative values | 51 | 49 |
| Raw CPRESS maximum | 573.9211 | 42.9732 |
| Raw CPRESS minimum | -46.1418 | -26.7078 |
| 99th percentile of positive raw values | 24.3979 | 21.4991 |
| Predicted contact area (mm²) | 103.09–483.21 | 0–218.71 |
| Predicted normal-contact resultant magnitude (N) | 269.65–718.38 | 0–474.97 |
| Resultant magnitude / nonzero contact area (N/mm²) | 0.980–3.183 | 0.740–2.640 |

30,148 reported node IDs across both compartments, unique within each, 1,537,548 finite raw pressure entries total; 9,995 negative. All 51 exported validity flags set. Both compartments have no frame with zero contact area and positive raw pressure. CPRESS is the solver contact-pressure field, expected N/mm² in N-mm units, but raw negative values, extremes and contact output sign/definition need investigation; do not reinterpret negative values as tensile tissue stress, silently clamp or declare them solver errors. Source peak medial value occurs at frame 18, flexion 13.08 deg, final listed node ID 5001006. Source extraction loops over positional index and overwrites final node-label arrays each frame. The unique final IDs do not establish identical ordering across frames; a spatial heatmap requires checking this with source ODB or equivalent provenance. No mean pressure computed by averaging nodes; nodal weights not available. Force magnitude/contact area is a resultant-over-area proxy, not mean pressure or a measured pressure.

## Same simulated kinematics, rigid geometry vs FE contact
Replay the exact 51 relative transforms from the source MAT using F @ P @ inverse(T), where F/T are reference frames recovered in 016. Native MRI geometry, undeformed cartilage, femur fixed; note that FE cartilage and raw MRI meshes differ. No solver was run and no collision correction fitted.
| Pair | Frames with rigid crossings | Frames with positive predicted FE area | Descriptive Pearson correlation, crossings vs area |
|---|---:|---:|---:|
| Medial cartilage | 51/51 | 51/51 | 0.9290 |
| Lateral cartilage | 50/51 | 50/51 | 0.9230 |
| Femur–tibia bones | 0/51 | n/a | n/a |

Counts: medial 227–595; lateral 0–297. Presence/absence agrees for all 102 compartment-frame pairs within this one simulation. Correlation is descriptive and affected by shared pose, repeated plateau frames, geometry and temporal dependence; no independent evidence or predictive model, not a universal collision-to-area relationship. Does not overturn 017's measured-pose bone intersections in a different experimental protocol.

## Gate and next
Source data integrity flaws identified and the bundle label mapping corrected. **Physical tissue validation remains incomplete.** No physical cartilage deformation or contact solution, solver rerun, measured pressures/strains, injury label or exercise form approval. Next: recover exact cartilage FE nodes and contact definitions, test pressure ID mapping to surface geometry, audit local pressure outliers and mesh/solver parameters, and determine whether source output provenance supports a scientifically defensible spatial representation.

Reproduce:
```bash
python benchmark_018.py KNEE015 KNEE016 benchmark_016_results.json benchmark_018_results_full.json
python benchmark_018_export.py benchmark_018_results_full.json .
```
Dependencies: NumPy, SciPy, VTK. Source download procedures in benchmark 015/016. Official variable definitions: https://docs.software.vt.edu/abaqusv2025/English/SIMACAEITNRefMap/simaitn-c-contactpair.htm ; https://docs.software.vt.edu/abaqusv2026/English/SIMACAEITNRefMap/simaitn-c-contactgeneral.htm (general-contact CPRESS semantics are not automatically transferable to contact-pair outputs). No production APK changes.
