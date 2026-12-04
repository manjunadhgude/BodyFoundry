# Benchmark 003 — muscle deformation thickness projection
Date: 2026-12-05 IST. Research only. Compare an assumption used by V20, not full mechanical model.
Source: Kelp NY, Clemente CJ, Tucker K, Hug F, Pinel S, Dick TJM (2023), Influence of internal muscle properties on muscle shape change and gearing in the human gastrocnemii, Journal of Applied Physiology 134:1520–1529; DOI 10.1152/japplphysiol.00080.2023. Data DOI 10.6084/m9.figshare.23164502, version 1, file ID 40866884 (InternalMuscleProperties_Kelp_2023_IsometricData.csv). Download https://ndownloader.figshare.com/files/40866884 ; supplier MD5 34502b9a47f12b356e9f273df1bd52ee verified; SHA256 4fdf5f69fc8bdafe829e71d722dc43a52d045b299a415eeed5b6536475a8ee8d. API reports unspecified license; original CSV not redistributed. Reproduce with NumPy 2.3.5: python benchmark_003.py original.csv.

V20 uses equal radial scaling s^(-1/2) given a fiber-length stretch s and volume preserving mesh affine deformation. It also solves with constant pennation height. The dataset has relative measured fascicle length and thickness changes for MG and LG, 33 participants, 4 relative torque conditions (10,30,50,100), 264 rows, 9 missing pairs, 255 complete. Compare predicted thickness ratio conditional on *observed* fiber stretch; thickness is not necessarily the same as the mesh radial direction, so test is an empirical proxy, not a rigorous verification of the six V20 anatomical meshes. No access to full 3D width changes here.

Fit coefficients on all subjects except one, predict that subject; repeat for every subject. Four initial candidates: constant thickness, V20 equal radial, global fitted power, specific MG/LG fitted power. A second-stage exploratory condition-dependent ridge model was added after seeing early baseline results, using measured stretch, relative contraction condition and interaction in log-space for each muscle. It requires independent external confirmation to prevent model-selection optimism.

| Model | MAE thickness change (percentage points) | RMSE (pp) | Opposite direction |
|---|---:|---:|---:|
| Unchanged thickness | 7.561 | 10.081 | not applicable (always zero) |
| V20 equal radial | 9.967 | 13.388 | 102/255 |
| Global fitted exponent | 7.000 | 9.034 | 102/255 |
| Muscle-specific exponent | 6.559 | 8.389 | 102/255 |
| Exploratory condition model | 5.645 | 7.290 | 68/255 |

102 observations had fascicle shortening together with thickness decrease, contrary to symmetric radial expansion. The exploratory model reduces MAE 43.36% relative to V20 proxy and direction errors by 34 observations, but still has 68 direction errors and max absolute thickness error 21.42 pp. All proposed width scales derived mathematically as 1/(s*thickness scale), preserve hypothetical volume to numerical precision; **width is unobserved**, so this does not validate actual volume or mesh deformation. The results apply to this study's isometric conditions, not arbitrary loaded movements or other muscles. All six scientific acceptance gates remain open, no production APK change.

Next: test external human contraction dataset with matched thickness and fascicle trajectories, validate width/3D using MRI or 3D ultrasound, then independently test dynamic contraction and physically coupled deformation before enabling user-facing model. 
