# B139 — B138 initialization sensitivity probe

Date: 2026-12-14. Research-only. Python 3.13 / NumPy 2.3.5.
  
## Question
Does the B138 zero-traction tendon/ligament state-2 control converge to materially different equilibria from different initial free-node perturbations?

## Setup
Uses the adjacent B138 executable module unchanged for the constitutive law, mesh, energy and tangent assembly. Tendon/ligament synthetic coefficients; B138 state index 2 (simple shear 0.12); x=0 face fixed; other DOFs free; zero applied traction. Twenty deterministic Gaussian initial perturbations (seeds 0–19, standard deviation 0.15 in free displacement DOFs). Damped Newton, same residual-decrease line search; no coefficient tuning.

## Results
20/20 initializations converged. All final free residuals < 1e-9. All converged to the same numerical branch:
- strain energy: 8.2429182231e-6 (range across seeds below 1e-16 at displayed precision)
- minimum constrained tangent eigenvalue: 0.03320635979 (spread below 1e-9)
- displacement norm: approximately 0.23215234847
- Newton iterations: 9–16

The exact script asserts 20/20 convergence, energy spread <1e-12 and minimum-eigenvalue spread <1e-8. Invalid trial states are rejected by the line search if their residual becomes nonfinite.

## Interpretation and limits
For this one simplified traction-free cube, one material family and one shear state, the observed converged solution is insensitive to these 20 initial perturbations. This does not establish uniqueness, and it does not test the original B003 dead-traction load path, multi-element geometry, other material families, contact, or biological tissue. It must not be generalized to the original solver's branch sensitivity.

## Artifacts
Executable: [139_b138_initialization_sensitivity.py](139_b138_initialization_sensitivity.py). It imports the adjacent B138 script, so both files must be kept together.
No production, APK or animation changes.
