# Benchmark 020B — deformable continuum compression and frictionless contact verification

## Outcome
Developed a genuine deformable solid finite-element benchmark, in contrast to the rigid cartilage + compliant contact configuration identified in 019. Verified axisymmetric small-strain linear elastic compression and unilateral nodal contact against analytical solutions. This is mathematical/numerical **verification**, not physical/biological validation. No patient loading, measured cartilage strain, joint contact injury prediction or production app changes.

## Method
Implemented axisymmetric four-node bilinear finite elements with two displacement components, radial/axial/hoop normal strains and engineering shear, 2x2 Gauss quadrature with 2*pi*r measure, isotropic Hooke elasticity, sparse global stiffness and direct solve. Two formulations: standard displacement and a volume-weighted mean dilatation B-bar correction (project the trace of strain to the element average, retain deviatoric strain). This reduces numerical stiffness near nu=0.5. Formulation strain, not independent physical strain, is used for energy and stress output in B-bar; deformation Jacobians separately estimated from unprojected displacement derivatives. No external solver run.

Sources: axisymmetric weak formulation https://sfepy.org/doc/examples/linear_elasticity-elastic2D_axisymmetric.html ; Hertz elastic contact equation https://pmc.ncbi.nlm.nih.gov/articles/PMC3615644/ ; B-bar volumetric locking correction https://mooseframework.inl.gov/docs/site/modules/solid_mechanics/VolumetricLocking.html and https://solidmechanics.org/Text/Chapter8_6/Chapter8_6.php ; cartilage biphasic mechanics https://pubmed.ncbi.nlm.nih.gov/7382457/ . Parameters here synthetic. No use of 019's rigid model pressure table as deformable material calibration.

## 1. Closed-form compression checks
Cylinder R=2 mm, H=3 mm, 0.03 mm top displacement (1% axial compression), base axial fixed, radial motion permitted for unconfined; radial outer wall constrained for confined. E=1 N/mm²; nu=0.30/0.45/0.49; meshes 3x3 and 9x7; both formulations. Homogeneous displacement and stress exact for these cases:
- Unconfined axial stress magnitude E*d/H and radial strain nu*d/H.
- Confined axial stress magnitude M*d/H where M=E(1-nu)/[(1+nu)(1-2nu)], radial strain zero.
- Force = axial stress * pi*R².
24 tests passed; maximum relative force residual 2.30e-14. Checked displacement, strain, stress, reaction balance and energy; exact homogeneous solutions relative to floating-point accuracy do not demonstrate heterogeneous or biological accuracy.

## 2. Frictionless unilateral Hertz contact
Synthetic elastic solid under displacement-controlled rigid paraboloidal indenter; R_i=100 mm, depth delta=0.01 mm, analytic a=sqrt(R_i*delta)=1 mm. E=1 N/mm², E*=E/(1-nu²), F_H = (4/3) E* sqrt(R_i) delta^(3/2); p0=3 F_H/(2 pi a²), p(r)=p0 sqrt(1-(r/a)²) inside contact.

Axisymmetric truncated domain with clamped base and radial far-wall roller, local uniform mesh to 2a, geometric grading outside. Node-wise inequality against the linearized obstacle: axial displacement >= delta-r²/(2R_i) at top nodes. No tangential constraint or friction. Iterative active set removes tensile reactions and adds violated gaps; no assumed contact radius in final solve. Independent initial active sets (obstacle positive nodes vs center only) converge to same resultant. Analytic nodal force reference independently integrated against linear surface shape functions by adaptive quadrature; summed load agrees with closed-form Hertz. Reaction/lumped reference area is an approximate nodal traction, not a physiological pressure field. Small strain, frictionless vertical contact approximates shallow sphere; a/R=0.01. Finite extent and linear edges differ from analytical half-space.

### Mesh and domain sensitivity, standard formulation, nu=0.30
| Elements per contact radius | Domain radial/depth extent (a) | Absolute relative force error |
|---:|---:|---:|
| 4 | 30 | 4.0795% |
| 8 | 30 | 3.5639% |
| 16 | 30 | 3.3951% |
| 32 | 30 | 3.3354% |
| 16 | 10 | 10.5063% |
| 16 | 60 | 1.7511% |
| 32 | 120 | 0.9061% |

Finest large domain 10,816 elements, computed force 0.0147847762 N vs analytical 0.0146520147 N; integrated nodal reaction L1 discrepancy 0.9066%, center lumped pressure error 0.5337%, active-radius bracket 1.0–1.03125 mm. Finite boundaries explain much of the remaining error, not an exact decomposition of all error sources.

### Near-incompressibility comparison, n=16 and extent 60a
| Poisson ratio | Standard force error | B-bar force error |
|---:|---:|---:|
| 0.45 | 2.5068% | 2.2846% |
| 0.49 | 3.7777% | 2.5893% |
| 0.499 | 13.0043% | 2.6724% |

The B-bar formulation substantially improves this test but not exact incompressibility or general nonlinear mixed-method correctness. At nu=.499, integrated nodal reaction L1 discrepancy decreases from 18.2492% to 2.6731%. No proof of universal locking-free operation.

### Contact / geometry controls
16 Hertz cases; all satisfied nodal nonpenetration, nonnegative reactions within tolerance, reaction balance and free residual thresholds, sampled positive deformation Jacobian. Largest free residual 5.41e-12 N and force-balance difference 5.21e-12 N in this synthetic problem. Zero nodal penetration at stored precision. Crucially, between-node interpolation can still penetrate the curved obstacle: dense radial sampling finds maximum 7.8125e-5 mm at n=4 and 1.220625e-6 mm at n=32; approximately 64x reduction. **Nodal nonpenetration is not continuous contact enforcement.** Sampled Jacobian and gap checks do not guarantee global injectivity of deformed mesh. Case profiles retain analytical and computed radial values.

Six numerical gates passed (compression accuracy, sub-1% finest large-domain Hertz force discrepancy, nodal nonpenetration, B-bar near-incompressibility below 3%, improvement over standard, refinement reduces inter-node gap). Thresholds apply only to these benchmark cases.

## Biological limitations and next
Real cartilage is hydrated, time-dependent and anisotropic; this is a single-phase, small-strain isotropic elastic solid, no interstitial-fluid transport, collagen reinforcement, large-strain material, subject-specific geometry, frictional sliding or clinical measured comparison. Previous 005 had a one-dimensional diffusion/recovery comparison; next 021 should implement a coupled solid–fluid confined compression benchmark, independently check time-dependent pressure/force evolution and fluid mass balance, then seek measured data for calibration and holdout. No claim of 100% physical accuracy or production animation.

## Reproduce
```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python benchmark_020.py benchmark_020_results_full.json
python benchmark_020_export.py benchmark_020_results_full.json .
```
Dependencies Python, NumPy, SciPy. Compact profile JSON retains all numbers, summary JSON contains all cases and gate outcomes.
