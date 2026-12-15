# B156 — weak-gap quadrature exactness audit

## Scope
This is a manufactured-polynomial verification of the quadrature claim used to motivate segment-integrated contact. It is not a mortar implementation or a rerun of the finite-element solver.

## Mathematical basis
For a straight Q4 edge, the displacement trace is linear in edge coordinate s. A parabolic obstacle makes the gap quadratic. Multiplication by either linear dual basis function (1-s) or s produces a polynomial of degree at most three. Two-point Gauss–Legendre quadrature is exact for polynomials through degree three on the integration interval.

## Reproduction
```bash
python -m pip install numpy==2.3.5
python 156_weak_gap_quadrature_audit.py
```

## Results
Three deterministic manufactured quadratic gaps were tested at 1, 2, 3 and 4 Gauss points. Maximum two-point moment error was 9.49e-20; one-point errors were 2.50e-4, 3.33e-4 and 6.83e-4. All four assertions passed.

## Interpretation
Two points suffice for these exact weak moments under the stated straight-edge / parabolic-obstacle / linear-multiplier assumptions. One point is insufficient in all three manufactured cases. This does not show that two-point quadrature is sufficient for nonlinear constitutive contact, curved geometry, non-polynomial obstacle profiles, frictional terms, or a complete mortar KKT solve.

## Reproducibility and evidence boundary
NumPy version used for the run: 2.3.5. No external biological data were used. No tissue or clinical accuracy is claimed.
