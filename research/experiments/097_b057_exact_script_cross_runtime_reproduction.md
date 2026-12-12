# B097 — exact committed B057 script cross-runtime reproduction

Date: 2026-12-12. Continues B096 and the B056–B058 assembled-tangent audit.

## Question
Does the corrected, committed B057 script itself reproduce in a second Python runtime, rather than only an equivalent reimplementation?

## Method
Fetched `research/experiments/057_global_tangent_mesh_refinement.py` directly from `research/biomechanics-validation` (blob SHA `800e05ee21599b66bed408b49ace1b3db4220278`). Executed the fetched source text unchanged as a standalone Python file in Python 3.13.5 with NumPy 2.3.5. No SciPy dependency.

## Results
Process exit code: 0. All four script assertions passed.

| n | Tetrahedra | Nodes | Free DOFs | Minimum eigenvalue | Negative modes |
|---:|---:|---:|---:|---:|---:|
| 2 | 48 | 27 | 54 | -0.011086736188348122 | 1 |
| 3 | 162 | 64 | 144 | -0.011020620334538211 | 1 |
| 4 | 384 | 125 | 300 | -0.008187016229818532 | 2 |
| 5 | 750 | 216 | 540 | -0.008491048506330787 | 3 |

These values reproduce B058 to the displayed precision. This adds a second interpreter-version execution of the exact committed script (B058 recorded Python 3.11; this run Python 3.13.5), not a new physical or mathematical experiment.

## Interpretation
The negative discrete global tangent modes are reproducible across these two Python runtime versions for the same synthetic homogeneous deformation and boundary setup. This is evidence against an interpreter-specific numerical artifact. It does not identify the physical meaning of the modes, establish continuum instability, validate a tendon/ligament constitutive law, or reproduce the original nonlinear B003 equilibrium continuation. It does not compare displacement-controlled and traction-controlled paths.

## Release/repository audit
The research branch exists. The branch search returned its name but not its head SHA. Repository commit search unexpectedly returned only the initial commit despite the retrievable B094–B096 files; this search response is not a complete history proof and should not be used to infer that later commits are absent. The web search did not return an authoritative BodyFoundry release listing this run, so no fresh latest-release claim is made. V21.0.0-research is only the last prior release finding; V20 remains the requested baseline.

## Remaining work
The next distinct FE test must implement actual nonlinear equilibrium continuation and compare compatible displacement-control and traction-control formulations, with load-step history, residual, energy, lowest tangent eigenvalue and manufactured-coordinate error recorded. The existing B057 test is tangent-only and cannot answer that question.

No human tissue data, cartilage/contact benchmark, rendered-animation review, APK build or production modification. No external contact or expenditure.
