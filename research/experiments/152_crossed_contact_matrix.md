# B152 — crossed synthetic Hertz mesh/domain matrix

Date: 2026-12-15. Research-only; no production changes.

## Question
B150 identified strong domain sensitivity at fixed mesh, while B151 showed that the 16 archived profiles mix mesh, domain, Poisson ratio and formulation. B152 independently reruns a fully crossed 3 × 4 matrix to separate mesh and domain effects under one fixed parameter set.

## Method
A compact independent reproduction of the axisymmetric Q4 small-strain linear-elastic solver and frictionless nodal active-set contact algorithm documented in `benchmark_020.py`. Fixed E=1 N/mm², ν=0.30, indenter radius=100 mm and indentation=0.01 mm. Mesh parameter n={8,16,32} elements per analytical contact radius; domain extent={10,30,60,120} contact radii. Analytical reference force: 0.014652014652014652 N. The same geometric radial/axial grid growth, boundary conditions, active-set tolerances and nodal reaction summation were used.

Executed from the standalone Python script using Python, NumPy 2.3.5 and SciPy 1.17.0. All 12 cases completed.

## Results

| n | Extent 10 | Extent 30 | Extent 60 | Extent 120 |
|---:|---:|---:|---:|---:|
| 8 | 10.8038% | 3.5639% | 1.8911% | 1.0742% |
| 16 | 10.5063% | 3.3951% | 1.7511% | 0.9465% |
| 32 | 10.4944% | 3.3354% | 1.7040% | 0.9061% |

At each fixed mesh, expanding the domain from 10 to 120 radii reduced error by 90.06%, 90.99% and 91.37% for n=8,16,32 respectively.

At each fixed domain, increasing n from 8 to 32 changed force error by −0.309, −0.229, −0.187 and −0.168 percentage points at extents 10, 30, 60 and 120. Domain extent has the much larger effect in this tested range; mesh refinement has a smaller but consistent improvement.

## Numerical checks
All six gates passed across all 12 cells: unique matrix cells and finite outputs; nodal penetration below 1e−9 mm (maximum 0); free-DOF residual below 1e−8 N (maximum 9.21e−15 N); global force balance below 1e−8 N (maximum 3.87e−13 N); active-set convergence in 3–5 iterations; and complementarity residual maximum 0 for the discrete constraints. Largest mesh: 11,025 nodes and 10,816 elements.

## Interpretation
Finite-domain extent is the dominant influence on total force error for this synthetic benchmark. At extent=120, force error is below 1.1% for all three meshes. This is not proof of asymptotic convergence: the domain remains finite, the radial grid is graded, and only three mesh levels were tested.

The matrix does not address V21's separate continuous-gap acceptance failures. Zero nodal penetration does not imply zero penetration between nodes or in the full continuum field. It does not validate pressure distribution, cartilage fluid transport, tissue anisotropy, viscoelasticity or real joint contact.

## Failed tests / execution issues
The first result-file write left a literal `\\n` suffix and JSON parsing failed. The writer was corrected and the entire 12-cell script rerun. All six scientific assertions passed on the corrected rerun; no solver convergence failure occurred.

## Scope and limits
Synthetic isotropic single-phase small-strain linear elasticity with frictionless nodal contact; not biological cartilage, patient-specific, clinical or exercise-safety evidence. Independent compact reproduction of the archived method, not a bitwise rerun of the V20/V21 source archive. No raw biological data were acquired, no animations reviewed, and no production APK/release modified.

## Reproduction
`python 152_crossed_contact_matrix.py 152_crossed_contact_matrix_results.json`

Dependencies: NumPy 2.3.5; SciPy 1.17.0.
