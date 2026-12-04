# BodyFoundry — scalable 120-case research batches

## Practical methodology
120 major research milestones are a planning estimate, not independent tasks that can all be scientifically completed in a single pass. Later milestones depend on earlier evidence. A batch is **up to 120 executable, distinct research cases** with data, equations, hypotheses and acceptance criteria fixed before execution. A case may be a numerical solver test, an empirical held-out fold, or a source-integrity check. Related cases are grouped into one experiment family; mesh refinements and correlated observations are not independent studies. A clinical validation gate cannot be closed by synthetic runs.

### Pipeline
1. **Evidence intake:** Find primary papers, open datasets, licenses and definitions. Verify archive/member checksums and source provenance. Maintain source manifest and consent/licensing boundaries. Record exact geometry, physical units, specimen, protocol and uncertainty; do not combine incompatible cohorts.
2. **Dependency graph:** Each research milestone has prerequisites. Build independent cases within ready families. Conditional gating: if material model, geometry, source provenance or calibration is not validated, dependent production/clinical outputs remain blocked.
3. **Freeze registry:** Give every case a stable ID, hypothesis, input hash, solver/fit configuration, metric, target/tolerance and expected evidence classification. Empirical holdouts use subject/donor/specimen splitting, never random observations from the same person as an independent holdout. For exploratory datasets already seen, label them honestly; no test-set tuning.
4. **Bounded execution:** Use a local bounded worker pool with one BLAS thread per worker; shared readonly source inputs parsed once; individual case errors captured. Run independent cases together; avoid duplicating data download or expensive assembly. Large FE solves use a memory/time budget, checkpointing and separate workers. Do not count failed/suppressed cases as passed.
5. **Validation gates:** Numerical cases compare independent analytic or solver references, convergence, stability, mass/force/energy balance. Empirical cases report held-out residuals and baselines; 'evaluated' is not 'pass'. Record negative results, parameter uncertainty and limitations.
6. **Audit and publish:** Serialize all outcomes, reproduce with fixed seed/configuration, verify 120 distinct case IDs and counts. Commit code, compact results and report to the research branch; no raw source redistribution. Reserve batch IDs separately from scheduled experiment IDs (avoids collision). Reruns keep old evidence and only change versioned artifacts with reasons.
7. **Advance or investigate:** Promote only evidence-backed results to an experiment-level milestone. Failures create follow-up jobs. Independent external validation of living tissue, full-body geometry and incorrect-form animations remains a separate gate; no 100% accuracy guarantee or unvalidated gym advice.

## Workstream dependency map
- **Cartilage:** verified deformable solid (020B), coupled fluid/solid simple geometry, observed creep/relaxation data calibration and holdout, nonlinear anisotropy, specimen-specific contact, independent verification and validation.
- **Tendon:** measured geometry and force histories, alternative constitutive fits and holdouts, stiffness/strain identifiability, wrapping and insertion, dynamic validation.
- **Ligament:** atlas/specimen geometry, attachment, prestrain and nonlinear material, multidirectional load response, uncertainty, anatomical joint constraint validation.
- **Muscle:** measured ultrasound/MRI shape, local deformation and force model, fiber architecture and pennation, volume/texture preservation, joint-specific validation.
- **Joint contact/full-body rig:** coordinate registration, motion-capture replay, exact contact geometry, independently measured loads, cross-joint integration and numerical/physical tolerances.
- **Exercise animations:** reviewed observations, safe uncertainty handling, expert-labelled form classification against held-out living humans; no deterministic tissue injury label. Do not promote synthetic checks to specialist review.

A batch can contain cases across any ready workstreams (e.g. 60 numerical + 60 empirical). A dependency that awaits unavailable source data is marked blocked, never papered over with synthetic data. The scheduler can run every batch on demand; the existing hourly automation remains separate and uses separate names. 
