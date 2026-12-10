# B051 — B003 tendon/ligament failure diagnosis

Date: 2026-12-10. Research-only; no production changes.

## Scope and provenance

Inspected the B050 report and ledger, then fetched the V21-candidate artifacts:
- `research/experiments/batch_003_120.md`
- `batch_003_120.py`
- `batch_003_120_registry.json`
- `batch_003_120_results.json`
- `batch_003_120_diagnostic.json`

The registered failures are **B003-033, B003-035 and B003-036**. All belong to the synthetic `tendon_ligament` family, combined stretch/shear state 3, with mesh_n 2, 4 and 5 respectively. B003-034 (mesh_n 3) passed the primary criteria. The fourth mesh (n=2) fails in the original undeformed-start solve but converges from near-affine initialization in the supplementary diagnostic.

These are unit-cube manufactured numerical tests with synthetic coefficients `(0.12, 0.05, 10, 3, 5, 0)`; they are not measured tendon or ligament specimens.

## Evidence from the archived supplementary diagnostic

The diagnostic reruns each of four meshes from undeformed and near-affine initial states, with a 100-iteration limit. The values below are already stored in the V21 diagnostic artifact; **they were inspected, not newly recomputed in this checkpoint**.

| mesh_n | start | outcome | iterations | max coordinate error | normalized free residual | min reference tangent eigenvalue |
|---:|---|---|---:|---:|---:|---:|
| 2 | undeformed | fail | 99 | 3.2449e-6 | 2.2028e-7 | -0.0110867 |
| 2 | near-affine | pass | 3 | 5.8107e-11 | 2.1327e-13 | -0.0110867 |
| 3 | undeformed | pass | 11 | 6.0409e-11 | 9.7850e-14 | -0.0110206 |
| 3 | near-affine | pass | 4 | 1.1395e-10 | 2.1201e-11 | -0.0110206 |
| 4 | undeformed | fail | 99 | 0.399067 | 0.009006 | -0.0081870 |
| 4 | near-affine | pass | 4 | 1.0895e-10 | 2.3064e-15 | -0.0081870 |
| 5 | undeformed | fail* | 13 | 0.400845 | 3.4554e-11 | -0.0084910 |
| 5 | near-affine | fail | 99 | 4.7761e-4 | 6.2987e-6 | -0.0084910 |

`*` Mesh 5 undeformed-start solve reports convergence by residual, but fails the manufactured-coordinate/gradient/energy acceptance criteria. Its signed discrete potential is 0.009379 synthetic energy units below the affine target.

## Diagnosis

1. **Not simply a Newton iteration-limit problem.** Mesh 5 reaches a very small free residual (3.46e-11) while the coordinate discrepancy is 0.400845, deformation-gradient discrepancy 0.726218 and energy error 0.073622. A residual-only gate would falsely accept this wrong equilibrium branch.
2. **Initialization/path dependence is demonstrated.** Near-affine initialization recovers the manufactured affine solution on meshes 2–4, while undeformed initialization fails on meshes 2 and 4 and converges to a different state on mesh 5. Mesh 5 near-affine initialization still does not meet convergence tolerance within 100 steps.
3. **A negative reference tangent mode is present on all four meshes.** Minimum free-DOF eigenvalues are approximately -0.0111 to -0.00819 (synthetic stiffness units). Thus even near-affine convergence does not establish local stability of the target under this dead-load/free-DOF setup.
4. **Likely classification:** structural branch/stability and load-path sensitivity are the dominant observed issues; mesh-dependent Newton globalization/conditioning also contributes. These artifacts do not isolate whether the negative mode is caused by the constitutive law, prescribed dead-traction boundary conditions, or their interaction. Do not call it a biological instability.

## Corrective experiment design (not executed here)

- Add displacement-control continuation and traction-control continuation as separate protocols.
- Track the smallest eigenpair of the symmetrized consistent tangent at each load increment.
- Compare consistent tangent against independent energy-Hessian finite differences and directional second variations.
- Require manufactured-coordinate/gradient/energy checks in addition to residual, force and moment balance.
- Record branch identity and initial-condition sensitivity; reject cases where the target branch loses positive definiteness under the declared constraints.
- Test a convex/stable parameter regime and a boundary-condition patch test before altering the tissue constitutive model.

## Reproducibility and limitations

The existing script imports Python, NumPy, pandas and SciPy (including sparse matrices/solvers and dense linear algebra). The retrieved script does not itself pin package versions; exact installed versions were not established. The registry records code SHA-256 `4d4a36da862b43614da48e2babfa98279caa28bb33a53e4d4653b262704b4143` and the Kelp CSV hash `4fdf5f69fc8bdafe829e71d722dc43a52d045b299a415eeed5b6536475a8ee8d`. No raw Kelp data were retrieved or redistributed.

No solver rerun was performed: the full source/data environment and pinned dependencies are not available in this run. No biological inference, animation review, or production change is claimed.
