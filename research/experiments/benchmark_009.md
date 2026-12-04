# Benchmark 009 — force-referenced contact and collision primitives

## A. Actual synchronized force plate benchmark
Source: Han, Senderling, To, Kumar, Whiting, Saito (2023), GroundLink: A Dataset Unifying Human Body Movement and Ground Reaction Dynamics, SIGGRAPH Asia 2023, https://csr.bu.edu/groundlink/ and https://arxiv.org/abs/2310.03930. Original C3D files contain full-body optical markers and raw force plate data. Foot/plate assignments from authors' `GRF/scripts/process_force.py`, https://github.com/hanxingjian/GroundLink/blob/main/GRF/scripts/process_force.py. No source motion files or participant-level time series redistributed; consult rights before product use.

Retrieved 9 trials from one participant (3 squat, 3 walking, 3 ballet small jumps), verifying individual ZIP CRCs. Read C3D with ezc3d 1.7.2, including type-4 force plate calibration. Marker units mm, 250 Hz; calibrated force in N, 2000 Hz. Average 8 analog samples within each marker frame, use magnitude of vertical reaction (>=20 N reference threshold); left/right assigned plates by the authors: squat L1/R2, walk L1+3/R2, ballet small jump L2/R3. These are force-supported contact labels, not direct skin contact or injury labels.

Restrict evaluation to frames where both toe and heel markers are within the same assigned plate footprint and their complete 13-frame smoothing/derivative support is present. No outside-plate frames evaluated; the walking subset is therefore strongly contact-biased. Offline marker baseline = 5th percentile per marker per trial. Prespecified illustrative thresholds: height <=20 mm above marker baseline and speed <=100 mm/s, not clinical or anatomical thresholds. Test height-only, speed-only, and simultaneous height+speed on at least one marker. No ground-force values used to fit the thresholds. An additional abstention rule compares the two foot-level binary decisions (height-only versus speed-only), which may refer to different markers.

| Activity | Eligible foot frames | Force positive | Force negative |
|---|---:|---:|---:|
| Squat | 22,072 | 22,072 | 0 |
| Walk | 1,892 | 1,777 | 115 |
| Small jump | 16,060 | 13,429 | 2,631 |
| Total | 40,024 | 37,278 | 2,746 |

| Heuristic | Sensitivity | Specificity | False positives | False negatives |
|---|---:|---:|---:|---:|
| Height only | 99.98% | 79.97% | 550 | 7 |
| Speed only | 94.79% | 99.78% | 6 | 1,942 |
| Height AND speed (same marker) | 94.79% | 100.00% | 0 | 1,944 |

Speed-based contact detection sensitivity on walking was only 63.65%. Height-only walking specificity was 1.74%. Squat has no negative reference labels; cannot assess specificity on this subset. Agreement with abstention decided 37,537/40,024 (93.79% coverage), abstained on 2,487, produced 2 incorrect positive decisions and 7 incorrect negative decisions. All values are correlated repeated frames, not independent subjects. No perfect-contact claim; no clinical extrapolation.

## B. Synthetic collision primitive verification
Implemented capsule-to-capsule signed clearance via exact segment-distance candidates and capsule-to-floor projection, with independent convex bounded optimization as a numerical reference. 1,000 seeded synthetic cases (including degenerate segments and parallel configurations), plus 3 explicit exact cases. 47 synthetic overlap cases. Max axis-distance discrepancy: 6.66e-16 model units. Max floor penetration after projection: 2.22e-16 model units; max segment-length change: 8.88e-16 model units. These are numerical checks of ideal geometric primitives, not collision validation of anatomy or tissue. Floor projection moves a capsule rigidly and does not solve interconnected skeletal constraints or physical load.

## Reproduce
Run `python download_groundlink_subset.py DATA_DIR`; full archive hash is not claimed. Then `python benchmark_009.py DATA_DIR benchmark_009_results.json` (numpy, scipy, ezc3d 1.7.2). For synthetic geometry: `python benchmark_009_geometry.py benchmark_009_geometry_results.json` (numpy, scipy). No raw data is distributed.

## Decision
Do not use the tested heuristics as authoritative contact labels or lock an entire foot merely because a force plate indicates load. A moving toe or heel can coexist with measured foot support. Next: multi-participant force-referenced validation, then constrained multi-point foot shape/ground contact using measured floor and subject-specific geometry, joint closure, mesh collision and temporal consistency. No app release; no independent expert review of derived animations.
