# B158 — independent quadrature rerun and geometry sensitivity

## Purpose
Re-execute B157 from its committed mathematical specification, then test whether the three-point result persists across a small manufactured spherical-geometry grid.

## Results
- Original three cases reproduced: maximum two-point error **9.821829487742517e-9 mm²**; maximum three-point error **8.68975030821062e-14 mm²** against 128-point Gauss integration.
- Twelve additional combinations (sphere radii 25, 100, 500 mm; indentations 0.001, 0.01 mm; two segment starts) compared 3-point against 512-point integration.
- Maximum difference in that grid: **7.075193295819071e-13 mm²**, below the selected 1e-12 mm² numerical threshold.
- Five deterministic acceptance checks passed.

## Interpretation
This supports three-point Gauss integration for these tested straight-edge, linear-multiplier, exact-spherical-sagitta manufactured cases. It is not a universal quadrature-order guarantee. The 512-point rule is a numerical reference, not an analytic integral.

## Scope boundary
No mortar KKT system was implemented; no finite-element contact solve was rerun; no muscle, tendon, ligament or cartilage measurements were fitted. This is numerical integration verification only.
