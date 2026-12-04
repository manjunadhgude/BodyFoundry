# Benchmark 010 — actual anatomical mesh deformation and intersection audit

## Scope
V20 animated atlas asset `assets/anatomy-data.js` (Z-Anatomy, CC BY-SA 4.0; SHA256 in summary), not V19 static HD model. Audited topology of all 612 low-resolution structures, then animated 24 selected left-side bone, muscle, tendon, cartilage and ligament meshes in the actual V20 rig (rest and six sampled phases each of preset curl and squat). V20's preset label is not a clinical form judgment. The sampled poses are authored animations, not recorded human motion. No raw anatomical meshes or rendered frames distributed.

Topology check welds exact duplicate rest coordinates for edge incidence/winding. Only 44/153 muscle and 2/109 tendon submeshes are closed and consistently wound; their source material split commonly leaves open seams. Recombined seven muscle+associated tendon portions (long/short biceps heads, brachialis, long triceps head, rectus femoris, vastus medialis/lateralis) are all closed by this test. Winding and edge incidence do not establish absence of self-intersection or true anatomical topology.

## Models
- Actual V20 linear blend skinning (LBS): reproduce actual rig skin weights/matrices; confirm against Three.js CPU skinned positions (max discrepancy 7.15e-8 m).
- Dual quaternion skinning (DQS): normalized, antipodal-aware rigid-transform blend; see Kavan et al. 2008, https://users.cs.utah.edu/~ladislav/kavan08geometric/kavan08geometric.html. This is a graphics method, not a material model.
- LBS plus fixed-tendon geometric volume constraint: weld each selected rest composite, keep every transformed tendon and shared seam vertex fixed, iteratively minimize residual signed volume by gradient steps with backtracking on movable muscle vertices. No tissue constitutive law, measured activation, pressure, or strain constraint.

Use magnitude of oriented signed surface volume for closed, consistently wound meshes with coincident original seam points. This is only an algebraic volume proxy; self-intersections can invalidate physical interpretation. VTK 9.3.1 collision filter tests triangle-pair surface crossing for 12 selected pairs. Verified on crossing/separated noncoplanar synthetic triangles. Intersection count is not physical overlap volume, complete containment, a clinical contact metric, or necessarily an error at intended attachments.

## Results

All 84 animated composite-pose observations (seven compounds x twelve phases):
| Model | Mean absolute signed-volume change | Maximum absolute change |
|---|---:|---:|
| LBS | 3.11% | 12.27% |
| DQS | 5.42% | 25.09% |
| LBS + volume constraint | 0.000000074% | 0.000000913% |

The volume constraint is satisfied by construction, with numerical convergence, fixed tendon/shared seam points and maximum muscle vertex displacement 5.59 mm. No observed composite seam gap. It does not prove physiological accuracy.

Selected phase 0.5 of squat:
| Structure | LBS algebraic volume change | DQS |
|---|---:|---:|
| Posterior cruciate ligament | -71.29% | -41.61% |
| Medial meniscus | -63.09% | -26.20% |
| Lateral meniscus | -48.74% | -2.80% |

These are alarming graphical artifacts, not measured human strains. The muscle constraint does not change those structures. DQS improves some of these but worsens aggregate muscle composite volume. All three approaches retain 230 femur/tibia crossing triangle pairs in the squat phase, from zero at rest. Rigid bone crossings are unchanged by changing soft-tissue skinning. Muscle volume constraint is not sufficient for collision: during curl phase 0.5 the humerus/brachialis triangle-pair count is 270 LBS, 214 DQS, 349 LBS+volume.

## Reproduce
Run `python benchmark_010.py V20_SOURCE_ZIP RIG_RUNTIME full_result.json`.
Runtime: original V20 motion-rig.mjs, contact-solver.mjs, contact-spec.mjs and Three.js 0.160.1. Python: numpy/scipy/VTK 9.3.1. Then `python summarize_010.py full_result.json benchmark_010_summary.json`. Full detailed results are reproducible; compact summary is committed.

## Decision
Do not replace app skinning or release the constrained model. Neither alternative solves anatomically valid joint transforms and tissue contact simultaneously. Next prioritize specimen-specific bone coordinate systems and articular joint kinematics, detect and reconcile disallowed rigid-body crossings, then constrained soft-tissue deformation including contact and verified attachment sites, and validate against measured deformation and independent expert review. No claim of complete or physiologically accurate deformation.
