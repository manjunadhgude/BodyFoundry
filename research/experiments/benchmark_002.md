# Benchmark 002 — time-dependent human tendon force
Date: 2026-12-05 IST.
Source: Fontanella CG, Pettenuzzo S, Nuzzolese R, Carniel EL (2026), *Mechanical tests on human fresh-frozen foot tendons*, University of Padua, DOI 10.25430/researchdata.cab.unipd.it.00001897. https://researchdata.cab.unipd.it/1897/ . CC BY 4.0. Download https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx . SHA-256 55e367b6fc3f204b03a6f749ffcfe3495a1c0a765e71005fc0ddfa42f1e680c3. No raw data copied to BodyFoundry.

Reproduce: python benchmark_002.py experimental-data.xlsx (NumPy 2.3.5, SciPy 1.17.0, openpyxl).
The xlsx contains tensile failure and stress relaxation recordings. Here we used the 1-2-3 ramp series in the two stress-relaxation sheets. The final nominal relaxation window was operationally defined as 630–900 s; the first 101 uniform 1s samples (630–730 s) used for fitting and remaining 170 (731–900 s) for evaluation. Grade force amplitude and sign per series, convert gf to N; positive normalized force, no >2s sampling gaps or large jumps. All 13 flexor/5 extensor series fit successfully; no exclusions. Baseline predicts last 10 training samples' mean. Compare one exponential plus equilibrium and two positive exponentials plus equilibrium.

| Group | Constant mean held-out RMSE % initial force | Single exponential | Double exponential |
|---|---:|---:|---:|
| 13 flexor series | 5.668 | 2.763 | 1.085 |
| 5 extensor series | 4.954 | 2.494 | 1.077 |

Worst series double-exponential held-out RMSE: 2.261% and 2.121% respectively. All 36 optimizations converged. Measured force retention after the 270-second window ranged 59.2–78.7% (flexor) and 74.8–81.1% (extensor); not a personal training recommendation. The double-exponential curve fits past observations and forecasts later observations on the SAME specimen; no held-out specimen prediction. This is exploratory and the window is assumed from the force traces/ramp grouping, not verified against synchronized displacement. This is measured force-time evidence, NOT validated material stress, strain, injury threshold, or in-vivo tissue behavior. No gauge length or cross-section in used sheets. Do not use these results to set workout loads. No app release.

Next: verify full loading protocol and separate specimens/donors, test a truly held-out specimen model using geometry and displacement, and identify tendon-specific physiological calibration data. Compare nonlinear viscoelastic model families against independent datasets (no reusing the test trajectories as training). All six acceptance gates remain open. Dryad Nuri et al. tendon volume/length workbooks (DOI 10.5061/dryad.3n15h) were located but direct download returned HTTP 403; try another legitimate access route if appropriate.
