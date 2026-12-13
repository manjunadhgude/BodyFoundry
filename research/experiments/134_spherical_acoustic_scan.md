# B134 — deterministic spherical acoustic-tensor scan

Date: 2026-12-14. Research-only.

## Prior-state and release inspection
Re-read B133 script/report/results and research ledger through B133. The V21.0.0-research release (2026-12-05) remains the newest release previously verified in the ledger; V20.0.0-development remains the requested baseline. A fresh release-page/API check in this run was inconclusive, so no newer-release claim is made. V21 source archive is a 220,406,092-byte asset with GitHub-reported digest sha256:ac14ce57...0c3208e1; no local binary/hash verification.

## Method
Reimplemented B003 synthetic energy function independently. For each of 3 material families × 4 B133 deformation states, formed central finite-difference first Piola stress and tangent, then evaluated the symmetrized acoustic tensor for 512 deterministic Fibonacci-sphere directions. Minimum eigenvalue also minimizes over polarization. Repeated with three finite-difference step pairs: (1e-6,2e-5), (5e-7,1e-5), (2e-6,4e-5). Python 3.13.5, NumPy 2.3.5.

## Results
- 12 material-point cases; 512 directions each per step pair (18,432 directional tensor evaluations).
- All sampled minimum eigenvalues positive.
- Global minimum at the baseline step pair: 0.1176723654 synthetic units (active muscle, 6% axial compression).
- Maximum change in minimum eigenvalue across the two alternative step pairs: 8.2663e-6.
- At identity, active muscle stress norm with T=0.05: 0.050000075; with T set to zero as a diagnostic counterfactual: approximately 0.000000075. This isolates the linear fibre-tension term as the source of the reference stress. It does not establish whether activation is physiologically intended.

## Interpretation and limitations
The wider deterministic direction sample did not reveal a negative acoustic mode in these four states. This is stronger coverage than B133's three coordinate directions, but 512 sampled directions are not a mathematical proof of global strong ellipticity. No assembled FE tangent, negative B003 FE modes, contact, empirical tissue measurements, or animation were tested. Coefficients remain synthetic and unitless/uncalibrated. The T=0 comparison is not a proposed production parameter change.

## Reproduction
`python -m pip install numpy==2.3.5`
`python 134_spherical_acoustic_scan.py`

No production/APK/animation changes, external contact, or expenditure.
