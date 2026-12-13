# B133 — synthetic material-point acoustic-tensor audit

Date: 2026-12-14. Research-only; no production or exercise guidance.

## Scope and source inspection
Re-read B132, its B003 source citation, B128's segment-gap primitive and the research ledger. Fresh Releases API check returned V21.0.0-research (2026-12-05) as newest published prerelease and V20.0.0-development as requested baseline. V21 source ZIP remains a 220,406,092-byte release asset with GitHub digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1; server metadata only, not locally recomputed. Binary source acquisition remains unavailable through the text-only GitHub fetch path.

Inspected the complete B003 material function. Its energy is a compressible isotropic-plus-fibre synthetic law with parameters (mu, nu, K, k, b, T), fibre direction F[:,0], and linear active-tension term T*(lambda-1). B132's tuples were reproduced exactly. No physical units or empirical calibration are declared.

## Experiment
Implemented an independent NumPy material-point calculation:
1. Evaluate the exact B003 strain-energy expression.
2. Obtain first Piola stress by central energy differences (h=1e-6).
3. Obtain dP/dF by central stress differences (h=2e-5).
4. Build acoustic tensor Q_ik = C_ijkl n_j n_l for only the three coordinate directions n=e1,e2,e3.
5. Record minimum eigenvalue and major-symmetry defect.

Test matrix: 3 synthetic material families × 4 states (identity, isochoric axial stretch +12%, isochoric axial compression -6%, simple shear 12%) = 12 material points.

Environment: Python 3.13.5, NumPy 2.3.5. Exact script content was executed in the Python runtime; no SciPy or external dataset required.

## Numerical results
- 12/12 material-point cases had positive minimum acoustic eigenvalues in the three sampled coordinate directions.
- Minimum across all 36 directional tensors: 0.1176722023 synthetic coefficient units (active_muscle, compression_6pct).
- Maximum finite-difference major-symmetry defect (infinity norm): 5.8222e-6.
- All 12 deformation gradients had det(F)>0.
- At identity, stress Frobenius norms: active_muscle 0.050000075; tendon_ligament 7.50e-7; cartilage_solid 1.01e-11. The active-muscle tuple's T=0.05 term therefore produces nonzero reference-state fibre stress in this mathematical law. It may be intentional active prestress, but source does not define its physiological activation/state interpretation; it must not silently be treated as a stress-free passive reference configuration.

## Interpretation and failure boundaries
This narrows one question only: tested material points show no negative acoustic eigenvalue along the three coordinate propagation directions in these four states. It does NOT prove strong ellipticity: directions were not exhaustively searched; it does not establish rank-one positivity for every direction/polarization; it does not explain B003 assembled negative FE tangent modes; and it says nothing about measured tissue behaviour. No dimensional comparison to MPa is valid. No FE/contact solver was run.

No test failed in this restricted matrix. The unresolved failure is coverage: 3 directions × 4 states is insufficient for a global stability claim. Next diagnostic should perform a deterministic spherical direction scan and polarization minimization, then compare local material tensor with assembled element/global tangent spectra while retaining the synthetic-only label.

## Six priorities
- Muscle: synthetic active-muscle material point shows nonzero reference fibre stress from T; activation semantics unverified; no measured deformation validation.
- Tendon: synthetic law sampled positive in restricted directions; no human calibration.
- Ligament: same combined synthetic family; no individual ligament calibration.
- Cartilage: synthetic solid law only; no biphasic/poroelastic measured validation.
- Incorrect-form animation: no rendered animation independently reviewed.
- Integrated contact: no FE equilibrium/contact execution in this run.

No raw biological data downloaded, no APK/source archive extracted, no production change, no animation published, no external contact or expenditure.

## Reproduction
Run: python -m pip install numpy==2.3.5
Then: python 133_material_point_acoustic_audit.py

## Primary implementation source
- B003: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/batch_003_120.py
- B132: https://github.com/manjunadhgude/BodyFoundry/blob/research/biomechanics-validation/research/experiments/132_constitutive_parameter_provenance_audit.md
- V21 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
