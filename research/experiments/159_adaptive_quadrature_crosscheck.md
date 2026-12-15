# B159 — independent adaptive-quadrature cross-check of B158

## Purpose
Independently test B158's three-point Gauss–Legendre result against adaptive integration rather than another fixed Gauss order.

## Method
Twelve manufactured straight-edge spherical-sagitta cases: R = 25, 100, 500 mm; indentation = 0.001, 0.01 mm; segment start = 0 or 0.4 of contact half-width. Linear displacement trace from 2e-4 to -1e-4 mm. Both linear multiplier basis moments were integrated.

Reference: SciPy 1.17.0 `scipy.integrate.quad`, epsabs=1e-25, epsrel=1e-12, limit=500. Compared Gauss orders 2, 3, 4, 8, 16 and 512.

## Results
Maximum absolute moment errors across 12 cases (mm²):
- q=2: 1.9649058003e-8
- q=3: 7.0743215973e-13
- q=4: 7.0311811928e-14
- q=8: 1.0914880111e-14
- q=16: 6.9987961929e-15
- q=512: 1.2365108937e-14

All five assertions passed. In particular, q=3 remained below the preselected 1e-12 mm² threshold; q=2 did not. q=512 agreed with adaptive integration below 1e-12 mm².

## Interpretation and limits
This independently supports B158's q=3 conclusion for this tested family of manufactured straight-edge, spherical-sagitta weak-gap moments. The worst q=3 case is relatively close to the 1e-12 threshold (7.07e-13), so this is not a generous safety margin. Higher quadrature orders reduce error further.

This is not a mortar KKT solver, not a finite-element contact solution, and not validation of muscle, tendon, ligament, cartilage, or exercise animation. Adaptive quadrature is a numerical reference, not a closed-form integral. The committed script should be rerun in a clean environment with the pinned NumPy/SciPy versions before treating the artifact as independently reproducible.

## Reproduction
`python 159_adaptive_quadrature_crosscheck.py`
Dependencies: NumPy 2.3.5; SciPy 1.17.0.
