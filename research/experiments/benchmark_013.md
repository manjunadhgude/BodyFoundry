# Benchmark 013 — real experimental knee load-response holdout

## Data
Capetta L, Sancisi N, Conconi M (2026), In-Vitro Tibiofemoral Kinematics Dataset Under External Loading: Experimental Dataset for a Continuous Non-Linear Map of the Knee Response to Load.
University of Bologna, DOI https://doi.org/10.6092/unibo/amsacta/9129, CC BY 4.0.
Archive successfully fetched from https://amsacta.unibo.it/id/eprint/9129/3/KRLM_dataset_IT-BO_20260923_archive.zip and checked against ZIP CRC for every entry. SHA-256 b67c813a92d38088739c7bc523579b85dbb99d26657adde62fa2c83b920521e1. README was read directly from the archive. Six fresh-frozen lower limbs from five donors measured using bone-fixed trackers, under controlled force and torque. Baseline passive testing includes 50 N compression. Deposited data are processed, scaled in translation based on femoral volume, and realigned to a reference; not raw unscaled bone tracker matrices. They report femoral kinematics relative to tibia, FE/AA/IE in degrees and AP/PD/ML in mm, whereas condition load signs are defined on tibia. The archive does not contain specimen meshes or registration transforms to V20. An attempt to fetch DU01 matched geometry/kinematics from University of Denver returned HTTP 403, so no cross-specimen geometry substitution was performed.

## Methods
189 files, 145,917 rows, 18 passive, 159 monoaxial and 12 combined loading acquisitions. All 189 have an ascending branch covering the 10–110 degree range. Use the first crossing of 110 degrees and last preceding sample at or below 10 degrees; interpolate the first ascending crossing at each 5-degree target, never sort together flexion and extension. No extrapolation in angle. This treats FE as the independent coordinate and predicts the remaining five reported DOF, not forward dynamic 6-DOF pose prediction. Median replicates after grouped by identical load condition: 157 unique mono conditions (two repeated measurements grouped). Each leg fits its own curves. Baseline is median passive replicates per leg at each angle. No baseline offset or outcomes from combined trials fitted.

1. Passive-only: ignore condition load.
2. Exact mono additive: add two individually measured load-induced changes at matching magnitudes and signs to the passive baseline.
3. Pooled linear additive: least squares through zero load-induced displacement for each axis, fit all mono magnitudes/signs, independently at each flexion angle. Add the resulting slopes times each load.
4. Sign-specific linear additive: fit positive and negative directions separately. In mono leave-one-condition-out, if no same-sign calibration exists, use remaining pooled calibration (9 fallbacks).
All 12 combined trials (Leg01–03, two compressive force magnitudes and opposing torque signs per leg) held completely out. Also leave each distinct mono condition out in turn and fit only remaining conditions of that specimen/axis. These are not subject-independent tests. Equal weighting of 21 angles per condition; no averaging of degrees and mm in a single error score. Repeated trials and adjacent angles are correlated. No inferential statistics or clinical acceptance thresholds.

## Results
Combined held-out RMSE (12 trials × 21 flexion samples, each channel):

| Model | AA (deg) | IE (deg) | AP (mm) | PD (mm) | ML (mm) |
|---|---:|---:|---:|---:|---:|
| Passive only | 1.819 | 11.965 | 4.247 | 0.917 | 1.587 |
| Exact mono additive | 1.617 | 7.231 | 2.121 | 0.671 | 0.949 |
| Pooled linear additive | 1.268 | 3.845 | 1.385 | 0.462 | 0.919 |
| Sign-specific additive | 2.106 | 8.949 | 2.941 | 0.843 | 1.099 |

The pooled linear model on this held-out set lowers RMSE on all five measured output channels, but remains inaccurate at some points: maximum IE residual 8.936 degrees, AP residual 3.263 mm, AA 3.395 degrees, PD 1.240 mm, ML 2.372 mm. Exact matching individual trials alone do not guarantee combined response. Sign-specific model is actually worse on combined data, despite being better on mono holdout (below); report both, not pick by appearance.

Mono leave-one-load-condition-out RMSE (157 conditions × 21 angles):
| Model | AA (deg) | IE (deg) | AP (mm) | PD (mm) | ML (mm) |
|---|---:|---:|---:|---:|---:|
| Passive only | 2.807 | 7.059 | 4.696 | 1.531 | 2.872 |
| Pooled linear | 2.236 | 6.597 | 4.873 | 1.090 | 2.589 |
| Sign-specific linear | 1.233 | 3.104 | 3.020 | 0.708 | 1.701 |

Leave-one-passive-repeat-out (16 repeat trials, legs with >=2 repeats) RMSE is AA 0.624 degrees, IE 1.276 degrees, AP 0.404 mm, PD 0.244 mm, ML 0.842 mm. This describes repeat variability, not absolute measurement accuracy. Six specimens are not six independent donors.

## Reproduce
`python benchmark_013.py KRLM_dataset_IT-BO_20260923_archive.zip benchmark_013_results.json`
NumPy 2.3.5. Source archive hash, all grouped per-trial RMSE and aggregate RMSE/MAE/max residuals recorded. Source raw trajectories not redistributed. Synthetic branch sanity check, all 189 trials recognized, complete combined holdout and finite results confirmed.
 
## Decision and remaining gate
This is a measured-data-calibrated response benchmark, not a biomechanical tissue simulator; no atlas retargeting, sex/age generalization, in-vivo active loading, tendon/ligament strain, cartilage stress or independent coaching validation. The linear and additive assumptions are not adequate to assert correctness. Next examine actual coupled response and identifiability, including grouped-by-specimen validation (only three specimens have combined conditions, so limited statistical power), and retrieve a registered compatible geometry before any joint-contact validation. App release remains unchanged.
