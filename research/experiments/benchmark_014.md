# Benchmark 014 — nonlinear and coupled knee load response

## Scientific question
Does explicit interaction between simultaneous loads improve predictions on a leg whose combined-loading observations were withheld? Does a nonlinear or transferred load response outperform the simpler individual calibration in Benchmark 013?

Data: Capetta, Sancisi, Conconi, 2026, University of Bologna, DOI https://doi.org/10.6092/unibo/amsacta/9129, CC BY 4.0. Same downloaded archive with SHA256 b67c813a92d38088739c7bc523579b85dbb99d26657adde62fa2c83b920521e1. The authors present continuous nonlinear compliance maps in the related paper, https://doi.org/10.1109/LRA.2026.3695980. This benchmark is an independent exploratory model comparison, not a reproduction of their method or an accuracy comparison with their paper. Six cadaveric lower limbs from five donors; 189 files (18 passive, 159 mono, 12 combined), 145,917 recorded rows; 157 distinct mono conditions, 3 limbs have combined measurements. Refer to Benchmark 013 for dataset limitations and branch extraction. Angles are sampled at 10–110 degrees, 5-degree increments, at ascending crossings, without angle extrapolation. Flexion is an input; remaining 5 components predicted. Measurements are processed and scaled, not raw rigid pose matrices.

## Models and design

- Same passive median, exact/linear additive baseline as 013. Nonlinear additive uses separate regression for each applied load axis and flexion angle/output. Normalize force by 100 N and torque by 10 Nm; basis [x, x^2, x*abs(x), x^3]; penalize nonlinear coefficients with fixed ridge 0.10 (linear coefficient ridge 1e-8). This is a flexible empirical predictor, not a law of tissue mechanics.
- Interaction residual: using the additive model, predict residuals at each angle with basis [f*m] or [f*m, f*abs(m)] where f = Fy/100, m = My/10. Ridge coefficient 0.5, fixed without test outcomes. Interaction vanishes at either zero load. For each held-out combined-test leg, fit residuals only from the other two legs' 8 combined conditions. Hold out all 4 combined conditions from the target. Target-leg passive and mono conditions remain available to its additive models. No donor-independent claim, since leg-to-donor mapping is unknown.
- Passive-calibrated transfer: withhold *all* loaded data of target leg; use target passive baseline and average mono response from other five legs. Also support-filter training legs whose recorded mono load interval covers both target loads. All tested conditions have one or two supported source legs; report unsupported cases separately via audit. This does not remove domain shift in anatomy or loading history.
- Mono holdout: each distinct single load withheld in turn, compare fitted linear and nonlinear responses (157 conditions).
- Every single-axis observation has zero joint interaction features: interaction design rank 0. The two-feature interaction block has rank 2 in combined training folds. This is identifiability for those algebraic coefficients under the chosen model only; combined trials consist exclusively of negative Fy and two opposite My torque directions, not arbitrary 5D loads.
- Equal angle weighting, channel-specific errors; do not pool mm/degrees. Three grouped folds are a small, exploratory sample, not independent donors or independent clinical validation. Model comparisons are exploratory and no winner is selected for deployment.

## Results

Held-out combined RMSE, 12 trials × 21 angle observations:

| Model | AA deg | IE deg | AP mm | PD mm | ML mm |
|---|---:|---:|---:|---:|---:|
| Passive | 1.819 | 11.965 | 4.247 | 0.917 | 1.587 |
| Linear additive (013 baseline) | 1.268 | 3.845 | 1.385 | 0.462 | 0.919 |
| Nonlinear additive | 1.963 | 8.876 | 2.536 | 0.817 | 1.079 |
| Linear + signed interaction | 1.306 | 3.026 | 1.464 | 0.475 | 1.040 |
| Linear + asymmetric interaction | 1.547 | 3.099 | 1.549 | 0.590 | 1.185 |
| Transfer linear, all source legs | 2.004 | 12.557 | 5.188 | 1.001 | 2.150 |
| Transfer linear, within load support | 1.931 | 10.283 | 2.208 | 1.001 | 1.448 |
| Transfer nonlinear, all source legs | 5.248 | 17.726 | 14.581 | 3.024 | 5.031 |
| Transfer nonlinear, within load support | 2.718 | 16.015 | 3.392 | 1.169 | 1.668 |

Full results include 14 model variants and every grouped fold/trial; the table omits variants only for brevity. Signed interaction on linear baseline reduces IE RMSE by 21.28% relative to Benchmark 013 linear model, with all 3 legs showing improvement (3.679 to 2.935, 5.063 to 4.138, 2.276 to 1.320 degrees). Maximum IE error remains 6.246 degrees. Four other pooled channels worsen (2.97%, 5.75%, 2.81%, 13.11% for AA/AP/PD/ML). No overall improvement across all channels. Nonlinear mono leave-one-condition RMSE is 2.321 deg AA, 5.989 deg IE, 7.760 mm AP, 1.386 mm PD, 3.015 mm ML; compared to linear 2.236, 6.597, 4.873, 1.090, 2.589. Nonlinearity does not automatically improve predictions. Support filtering excludes extrapolating source models, greatly reducing transferred AP error but not solving inter-specimen generalization.

## Reproduce
`python benchmark_014.py KRLM_dataset_IT-BO_20260923_archive.zip benchmark_014_results.json`
NumPy 2.3.5. CRC verification, shape/finiteness, exact file-count, branch selection test, zero-coupling test, grouped fold separation, interaction ranks, support checks; two separate executions gave byte-identical results. No raw records redistributed.

## Decision
Keep simple individual calibration as an exploratory reference; do not replace it with the tested nonlinear or coupled model as a general solution. Do not deploy any to the exercise app. A broad combined-loading dataset with compatible registered anatomical meshes, load-specific contact measurements, measured ligament attachment sites, tissue properties and active living exercise validation are needed for physical-tissue mechanics. Next prioritize compatible specimen geometry and measurement-coordinate registration rather than fitting more complexity to the same small combined-load sample. Independent expert review remains pending.
