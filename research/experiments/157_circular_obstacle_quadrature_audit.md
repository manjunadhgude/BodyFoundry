# B157 — exact circular-obstacle weak-gap quadrature audit

## Purpose
B156 established two-point exactness for a parabolic obstacle. This experiment tests an exact circular obstacle, whose sagitta is non-polynomial.

## Reproduction
```bash
python -m pip install numpy==2.3.5
python 157_circular_obstacle_quadrature_audit.py
```

## Method
Sphere radius 100 mm; indentation 0.01 mm; exact contact half-width sqrt(2 R delta - delta^2). Three straight boundary segments with linear displacement traces. Integrate the gap against the two linear multiplier basis functions. Compare Gauss orders 1,2,3,4,6,8,12,16 against order 128.

## Results
- Maximum two-point error: 9.821829e-9 mm².
- Maximum three-point error: 8.689794e-14 mm².
- Orders 4–16 agree with the order-128 numerical reference below 1e-12 mm².
- All four deterministic assertions passed.

## Interpretation
B156's two-point exactness does not transfer to the exact circular obstacle. Three points meet the chosen tolerance in these three segments; two points do not. Order 128 is a numerical reference, not an analytic proof.

## Evidence boundary
This is a manufactured integration audit, not a mortar KKT implementation, tissue experiment, or clinical validation.
