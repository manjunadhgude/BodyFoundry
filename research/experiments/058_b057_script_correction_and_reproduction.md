# B058 — B057 executable correction and reproduction

Date: 2026-12-10. Continues B057.

## Finding
The committed B057 Python script contained a missing closing parenthesis in the `out.append(dict(...))` expression. This was a real syntax error, so the previous checkpoint's statement that an equivalent implementation ran must not be mistaken for successful execution of the committed file.

Corrected the script and executed the exact corrected source text in Python 3.11 with NumPy 2.3.5. Compilation passed and the script completed all assertions.

## Reproduced results
| n | Tetrahedra | Nodes | Free DOFs | Minimum eigenvalue | Negative modes |
|---:|---:|---:|---:|---:|---:|
| 2 | 48 | 27 | 54 | -0.011086736188348122 | 1 |
| 3 | 162 | 64 | 144 | -0.011020620334538211 | 1 |
| 4 | 384 | 125 | 300 | -0.008187016229818532 | 2 |
| 5 | 750 | 216 | 540 | -0.008491048506330787 | 3 |

All four assertions requiring a negative minimum eigenvalue passed. This verifies the corrected standalone mesh-refinement script, not the original B003 solver or a biological model.

## Scope correction
This benchmark uses a homogeneous synthetic deformation gradient, a fixed x=0 face, and natural incremental boundary conditions elsewhere. It is not a displacement-controlled versus traction-controlled equilibrium-path comparison; it only assembles and analyzes a tangent at a prescribed state. The previous next-step description should not imply that the requested load-control comparison has already been performed.

## Release check
The repository's GitHub connector confirms the research branch and its B057 files. A fresh release listing was not available through the connected GitHub actions in this run; the public releases page could not be independently verified by the web search. Therefore no new claim about the latest release is made. V20 remains the requested baseline.

## Remaining gates
No source APK/ZIP was downloaded or built. No measured tissue dataset was acquired or rerun; no independent gym-animation review; no production change. Next meaningful numerical task is an actual equilibrium continuation comparison with explicitly defined compatible boundary/load paths, not another tangent-only refinement.
