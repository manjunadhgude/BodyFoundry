# B164 — robust primal-QP fallback

## Purpose
Address all six B163 active-set failures while retaining the identical 36-case mesh/indentation/load matrix and exact circular-obstacle separation cuts.

## Method
Replaced the hand-written equality-active-set KKT solve with SciPy SLSQP on the convex primal quadratic program with linear inequality constraints. Kept the exact segment minimum and iteratively added a pointwise separation constraint at each worst penetrating location. NNLS estimates of multipliers are reported only as diagnostics, not certified dual variables.

## Environment
Python 3.13.5; NumPy 2.3.5; SciPy 1.17.0; four-point Gauss integration for weak moments.

## Results
- 36/36 configurations completed; zero solver failures.
- Maximum continuous penetration: 9.27474035e-11 mm (acceptance tolerance 1.01e-10 mm).
- Maximum total SLSQP iterations in one case: 4,159.
- Maximum separation outer iterations: 56.
- Total separation cuts: 362.
- Worst NNLS stationarity diagnostic: 3.6586e-6.
- Worst NNLS complementarity diagnostic: 1.0238e-8.

All optimizer-success, discrete primal-feasibility, continuous-gap and positive-total-reaction checks passed. The NNLS stationarity/complementarity values are not certified KKT checks; therefore this experiment closes the B163 convergence coverage failure, not complete contact KKT validation.

## Limitations
Synthetic reduced-order 1-D elastic-foundation model only. Not continuum FE, not Hertz force validation, and not physiological tissue evidence. No APK, production release or animation changed.