# B057 — Global tangent mesh-refinement audit

Date: 2026-12-10. Continues B056. Synthetic tendon/ligament constitutive state only.

## Question
Does the negative smallest eigenvalue in B056 disappear under mesh refinement, or persist for the same homogeneous deformation gradient and boundary constraint?

## Method
Reimplemented the B056 constitutive stress and tetrahedral mesh/assembly independently in Python/NumPy. Used the same material parameters `(.12,.05,10,3,5,0)`, deformation gradient, central-difference material tangent step (10^{-5}), six-tetrahedra-per-cube subdivision, and fixed all displacement components on the (x=0) face. Remaining incremental boundary degrees of freedom are free (natural incremental traction). Dense symmetric eigensolve on the assembled free-DOF tangent.

## Results

| n per cube edge | Tetrahedra | Nodes | Free DOFs | Minimum eigenvalue | Negative modes (< -1e-8) |
|---:|---:|---:|---:|---:|---:|
| 2 | 48 | 27 | 54 | -0.011086736188 | 1 |
| 3 | 162 | 64 | 144 | -0.011020620335 | 1 |
| 4 | 384 | 125 | 300 | -0.008187016229 | 2 |
| 5 | 750 | 216 | 540 | -0.008491048506 | 3 |

All four meshes retain a negative global tangent mode. The minimum eigenvalue does not approach zero monotonically over these four meshes; the count of negative modes increases at n=4 and n=5.

## Interpretation and limitations
This rules out the narrow explanation that the B056 negative mode is only a coarse n=2 mesh artifact. It does **not** prove continuum instability: the eigenvalue spectrum depends on the chosen boundary constraint, load state, finite-difference tangent, and discretization. This audit holds the same homogeneous (F) and incremental boundary condition fixed; it does not perform equilibrium continuation or compare displacement-control and traction-control solutions. It does not include the original B003 source CSV or prove equivalence to all original case boundary loads. No human tissue data, cartilage/contact experiment, or animation review.

## Reproduction
Run `python research/experiments/057_global_tangent_mesh_refinement.py` with NumPy installed. The script prints JSON and asserts that each mesh retains a negative minimum eigenvalue. Tested here with NumPy 2.3.5; exact historical B003 environment remains unpinned.
