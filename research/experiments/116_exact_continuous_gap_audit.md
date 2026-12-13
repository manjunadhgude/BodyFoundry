# B116 — exact between-node contact-gap diagnosis from archived V21 profiles

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state and source inspected
Read the current `research/README.md` through B115 and the B115 report. Re-fetched V21 candidate commit `9e6acaf2b15e9212b7a76b76abbed70a35d7f908` files:
- `research/experiments/benchmark_020.py` (blob `286194ac2ed6ca8e9ff81be3746b799447ca8309`)
- `benchmark_020_profiles.json` (blob `6a170623ef124ddc1a04a368ed904f72bafe8753`)
- `benchmark_020_results.json`
- `benchmark_020.md`

The current ledger confirms B115 is the last verified research checkpoint. The branch search confirms `research/biomechanics-validation` exists. No new release listing was obtained in this run; do not claim a fresher release than the B115 record (V21.0.0-research newest at that time, V20 baseline).

## New executable diagnostic
Added `audit_116_contact_gap.py`. It consumes the archived nodal profiles and result metadata. For each piecewise-linear radial surface segment it analytically maximizes
`penetration(r) = delta - r^2/(2R) - u_linear(r)`
by checking both endpoints and the stationary point `r = -R * slope`. This is exact for the piecewise-linear displacement reconstruction and parabolic obstacle, unlike finite 4,001-point sampling.

## Numerical findings
All 16 stored cases have positive between-node penetration despite nonpenetrating contact nodes. The maxima occur in the first radial interval around the axis and equal the parabolic chord sagitta `h^2/(8R)` to numerical precision.

| Case | n | h (mm) | Exact max penetration (mm) | Stored 4,001-sample max (mm) | Force relative error |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0.25000 | 7.8125000e-5 | 7.8125000e-5 | 4.0795% |
| 1 | 8 | 0.12500 | 1.9531250e-5 | 1.9531250e-5 | 3.5639% |
| 2 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 3.3951% |
| 3 | 32 | 0.03125 | 1.2207031e-6 | 1.2206250e-6 | 3.3354% |
| 4 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 10.5063% |
| 5 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 1.7511% |
| 6 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 3.3951% |
| 7 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 4.7775% |
| 8 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 6.4088% |
| 9 | 32 | 0.03125 | 1.2207031e-6 | 1.2206250e-6 | 0.9061% |
| 10 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 2.5068% |
| 11 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 2.2846% |
| 12 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 3.7777% |
| 13 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 2.5893% |
| 14 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 13.0043% |
| 15 | 16 | 0.06250 | 4.8828125e-6 | 4.8825000e-6 | 2.6724% |

Coarse-to-fine penetration reduction, case 0 to case 3: **64×**, exactly consistent with halving interval width four times and a quadratic sagitta law. Case 2 exact value exceeds the 4,001-sample estimate by 3.125e-10 mm, showing the dense grid slightly under-resolves the true maximum.

The script asserts the analytic sagitta relation for every case, 16/16 positive gaps, and the case count. This is a reproducible post-processing experiment on archived synthetic profiles, not a rerun of `benchmark_020.py`, not a fix, and not evidence of cartilage mechanics.

## Diagnosis and implications
The profile's central nodal displacements are on the parabolic obstacle at both ends of the first interval. Piecewise-linear interpolation connects those points with a chord, which lies below a concave-down parabola by `h^2/(8R)`; the obstacle therefore intrudes between nodes. The gap decreases quadratically with mesh spacing. This is a geometric interpolation/discretization effect visible in the archived profile, not evidence of tissue constitutive failure.

Potential numerical remedies to test separately: (1) curved/isoparametric contact-surface interpolation, (2) segment-level analytic gap constraints or adaptive contact-point insertion, and (3) mesh refinement with a declared nonzero tolerance. Any correction must rerun all 16 solver cases and preserve force/energy/contact complementarity checks. Do not relax the gate without a justified physical tolerance. This diagnosis does not establish the same mechanism in the unseen full application source or every contact configuration.

## Execution and limits
The diagnostic algorithm was executed in the tool runtime against the actual retrieved profile/result JSON and returned all 16 rows. The committed Python script is a standalone reproducible equivalent; its local file execution and a full solver rerun were not available in this connector-only environment. No external scientific dataset was acquired. No muscle/tendon/ligament/cartilage empirical gate closed. No independent rendered-animation review. The original Android source tree remains absent from the inspected V21 candidate Git tree; APK source/build remains blocked. No production, APK or animation changes; no external contact or expenditure.

Sources:
- V21 candidate benchmark script: https://github.com/manjunadhgude/BodyFoundry/blob/9e6acaf2b15e9212b7a76b76abbed70a35d7f908/research/experiments/benchmark_020.py
- Stored profiles: https://github.com/manjunadhgude/BodyFoundry/blob/9e6acaf2b15e9212b7a76b76abbed70a35d7f908/research/experiments/benchmark_020_profiles.json
- Stored results: https://github.com/manjunadhgude/BodyFoundry/blob/9e6acaf2b15e9212b7a76b76abbed70a35d7f908/research/experiments/benchmark_020_results.json
