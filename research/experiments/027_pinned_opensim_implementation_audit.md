# B027 — pinned OpenSim implementation audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent observed: 514f79a4598b9af75299c22a16209a11cb62a079
Scope: inspect a version-pinned, reusable musculoskeletal implementation relevant to muscle–tendon dynamics and contact mechanics. Audit only; no production changes and no empirical model validation.

## 1. OpenSim Core 4.6 — exact implementation snapshot

- Official repository: https://github.com/opensim-org/opensim-core
- Release: 4.6; release commit shown by GitHub: 52094cc (verified release).
- Tag-pinned implementation: https://github.com/opensim-org/opensim-core/blob/4.6/OpenSim/Actuators/Millard2012EquilibriumMuscle.h
- Tag-pinned implementation source: https://github.com/opensim-org/opensim-core/blob/4.6/OpenSim/Actuators/Millard2012EquilibriumMuscle.cpp
- Header blob SHA fetched from tag 4.6: 212169efdd90ce00b2109cfdc4da3a1d7b5ffe72
- CPP blob SHA fetched from tag 4.6: 35be5516966f5b4c40108bb334b92654e9c084c4
- License file: LICENSE.txt, blob SHA d645695673349e3947e8e5ae42332d0ac3164cd7; source header explicitly identifies Apache License 2.0. Preserve NOTICE and third-party notices when redistributing.
- The implementation is the Millard et al. (2013) equilibrium musculotendon model. Its equilibrium equation combines activation, active force–length, force–velocity, passive fiber force, pennation, fiber damping and nonlinear tendon force–length behaviour. It exposes separate compliant- and rigid-tendon configurations.
- Primary method paper: Millard et al. (2013), “Flexing computational muscle: modeling and simulation of musculotendon dynamics,” DOI 10.1115/1.4023390.
- Official model documentation says benchmarking data used to test this model are hosted at https://simtk.org/home/opensim_muscle. That benchmark package still needs acquisition, exact version/license inspection and mapping to measured experimental observations before it can serve as BodyFoundry's external validation set.

## 2. Contact implementation lead in the same pinned release

OpenSim 4.6 release notes include ExponentialContactForce and associated examples:
- Release notes: https://github.com/opensim-org/opensim-core/releases/tag/4.6
- Example implementation references: https://github.com/opensim-org/opensim-core/tree/4.6
- The release also includes a Moco 3-D tracking example with foot-ground contact in the preceding 4.5.2 release notes. The contact force model and example are executable implementation leads, not proof that BodyFoundry's existing contact geometry is correct.
- The release notes alone do not provide validation against internal joint contact pressure or cartilage contact area.

## 3. Applicability and limitations

This is a high-quality, version-pinned open-source implementation candidate for:
- physiological muscle–tendon force equilibrium at the musculotendon level;
- tendon compliance and force–length coupling;
- a reproducible baseline for comparison with BodyFoundry's muscle/tendon equations;
- whole-body external contact modelling through OpenSim's contact components.

It is not a continuum finite-element model of muscle fascicle shape, intramuscular connective tissue, tendon transverse deformation, ligament microstructure, or cartilage poroelasticity. Do not present its Hill-type actuator as a validated 3-D tissue-deformation solution.

## 4. Reproducible next gate

1. Acquire the official OpenSim muscle benchmark package from SimTK; snapshot its exact release/version, files, license, and checksums.
2. Reproduce the upstream published benchmark using OpenSim 4.6 and its own prescribed configuration before adapting any parameters.
3. Compare BodyFoundry's musculotendon outputs against the same benchmark with identical inputs and explicit unit conventions.
4. Keep parameter fitting and evaluation subjects/trials disjoint; report force/length trajectory RMSE, peak-force error, timing error and solver failures.
5. For external contact, run the pinned 4.6 example and separately compare predicted ground-reaction force against held-out measured force-plate data. Do not infer internal joint contact validity from this.

## 5. Status boundary

- No external benchmark package was downloaded or executed in this run.
- No numerical validation result is claimed.
- This audit adds an exact, license-checked, tag-pinned implementation candidate; it does not establish biological accuracy.
- B026 dataset acquisition blockers remain unchanged.
- No external reviewers contacted; no money spent; no APK, production release, or user-facing animation changed.
