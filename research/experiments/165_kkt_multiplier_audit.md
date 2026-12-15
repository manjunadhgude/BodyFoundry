# B165 — independent KKT multiplier audit of B164

Date: 2026-12-15. Branch: `research/biomechanics-validation`.

## Question
Do the 36 B164 primal SLSQP solutions satisfy the full stationarity condition when contact multipliers are independently inspected?

Sign convention: \(Ku-f-C^T\lambda=0\), \(Cu-d\ge0\), \(\lambda\ge0\), and \(\lambda_i(Cu-d)_i=0\).

## Method
Recreated B164's reduced-order 1D elastic-foundation model and exact straight-segment circular-obstacle gap minimizer. Re-ran all 36 combinations: segments 8/16/32/64, indentation 0.005/0.01/0.02 mm, uniform load 0.005/0.01/0.02. Used SciPy SLSQP's inequality multipliers and independently recovered nonnegative multipliers with NNLS on near-active rows (gap <= 1e-7). Environment: Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0.

## Results
- 36/36 primal optimization cases completed.
- Maximum continuous penetration: 5.18e-15 mm (floating-point roundoff; exact segment minimizer).
- All SLSQP multipliers nonnegative; minimum 0.
- Maximum complementarity residual: 9.82e-17.
- Maximum SLSQP multiplier stationarity infinity norm: 7.30e-5.
- NNLS recovery improved the worst stationarity residual to 3.77e-5 when active rows were selected at 1e-10; at B164's looser 1e-7 active threshold, worst residual was 3.66e-6, while max complementarity was 1.02e-8.
- Worst SLSQP stationarity case: 8 segments, indentation 0.01 mm, load 0.005; SLSQP residual 7.30e-5, NNLS residual 3.77e-5.
- Maximum optimizer iterations summed over separation solves in a case: 153; at most one extra separation cut in this matrix.

## Acceptance
Primal completion, continuous gap, dual nonnegativity and complementarity passed the stated gates. Stationarity threshold 1e-8 failed. Therefore **full KKT validation fails**. This is not a solver certification.

## Interpretation and limitations
The weak gap and complementarity can look excellent while the equilibrium stationarity residual remains materially larger. Multiplier recovery is sensitive to the active-row threshold: a looser threshold improves stationarity but admits rows with small positive slack, increasing complementarity. This trade-off is retained rather than selecting a flattering threshold.

This remains a synthetic reduced-order elastic-foundation model. It is not a continuum finite-element/mortar solver, Hertz force benchmark, cartilage/tissue experiment or clinical validation. No production files or animations were modified.
