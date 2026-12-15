# B170 — bounded reproduction of B164 contact cases

Date: 2026-12-15

## Continuity audit
Verified branch `research/biomechanics-validation`, retrieved the full research ledger, B169 report, B168 access audit, and the exact committed B164 implementation (`164_primal_qp_fallback.py`, blob `7dfaff23043da7dad83b30fde6f8b4d7d8ffc714`).

The ledger identifies V21.0.0-research (2026-12-05, prerelease) as the newest previously enumerated release and V20.0.0-development as the baseline. The release collection was not independently enumerated in this run; no newer-release claim is made. The V20 source archive remains a large binary release asset and was not extracted locally, so no Android source inspection/build occurred.

## Experiment
Executed the exact B164 Python implementation in an isolated Python environment with Python 3.13.5, NumPy 2.3.5 and SciPy 1.17.0. The full 36-case matrix exceeded the execution window (interrupted after 60 seconds). This is recorded as an incomplete full-matrix attempt, not a pass.

A deterministic bounded subset of 16 cases (8 and 16 segments; indentation 0.005, 0.01, 0.02 mm; loads 0.005, 0.01, 0.02, omitting two slow 16-segment/high-indentation cases) completed.

### Results
- Completed: 16/16
- Solver exceptions: 0
- Maximum NNLS stationarity diagnostic: 1.9375844598811323e-6
- Maximum SLSQP iterations summed over separation solves in a case: 232
- Maximum separation cuts: 8
- Minimum reported continuous gap: -8.940853613026434e-11 mm
- Maximum reported continuous gap: 0.005000000000004563 mm

One independently timed representative case (8 segments, 0.005 mm indentation, load 0.005) completed in approximately 0.043 s, with 5 cuts, 89 summed SLSQP iterations, continuous gap -1.2061043136446514e-11 mm, and NNLS stationarity diagnostic 2.1967501983698873e-7.

The positive maximum gap is expected for cases where the boundary does not contact the obstacle; it is not a penetration. The minimum negative gaps are within the code's 1e-10 mm stopping tolerance.

## Interpretation and failure
This run verifies that the checked-in B164 implementation can be executed for a bounded subset from the current environment. It does not reproduce all 36 cases: the full attempt timed out at 60 seconds. NNLS multiplier stationarity remains a diagnostic, not a certified KKT result; no claim of complete dual feasibility/complementarity certification is made. This is a synthetic reduced-order elastic-foundation model, not continuum finite elements, Hertz validation or biological tissue validation.

## Dataset and scope status
No raw ultrasound, force-plate, tendon, ligament or cartilage specimen data were acquired. B168's Zenodo route remains an acquisition lead, not measured-data validation. V20 source ZIP extraction remains blocked by binary transfer/access in this environment. No animation was independently reviewed.

No production APK/release or exercise guidance was changed; no external people contacted and no money spent.
