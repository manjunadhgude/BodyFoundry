# B025 — empirical tissue and contact benchmark acquisition map

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent: 5dad97e7dd13367cee32345cd99bad0699cde81e
Scope: new evidence discovery for tendon, ligament, integrated contact and cartilage. No production changes.

## New primary-data candidates (not previously recorded in B024)

### Tendon: repeated-load human Achilles 3-D ultrasound
Nuri et al. (2017), Dryad DOI 10.5061/dryad.3n15h; dataset version published 2017-07-31; 78.12 KB total.
- Five XLSX tables: whole/proximal/free Achilles longitudinal elongation and strain, free tendon cross-sectional-area deformation/strain, and volume deformation/strain.
- 10 adults with unilateral mid-portion Achilles tendinopathy; both contralateral and tendinopathic limbs; 10 repeated 25-second submaximal (50%) isometric plantarflexion contractions.
- Important benchmark: free tendon CSA and volume strain differed from the contralateral side from the first contraction; longitudinal strain difference emerged later (fourth contraction). The response reached steady state after five contractions in the tendinopathic tendon versus three in contralateral tendon.
- Dataset access: https://doi.org/10.5061/dryad.3n15h
- Primary paper: https://doi.org/10.1242/jeb.159764
- License: NLM Dataset Catalog record identifies CC0 1.0 Universal. Verify the Dryad record's current terms and cite dataset before reuse.
- This is measured 3-D tendon deformation under repeated loading, not a complete force–elongation constitutive curve and not healthy-population normative data.

### Ligament: ACL viscoelastic raw tensile data
Readioff (2021), Mendeley Data DOI 10.17632/2bp2y5bk86.1, Version 1, published 2021-01-04.
- Data folders include raw tensile-machine data, stress–strain, tangent modulus, creep, stress relaxation, hysteresis, recovery and biochemical assays.
- Includes control and proteoglycan-reduced ACL groups; potentially supports reproducible viscoelastic model fitting and held-out curve validation.
- Access: https://data.mendeley.com/datasets/2bp2y5bk86/1
- License: CC BY 4.0.
- Dataset description and license were visible in the Mendeley record; no files downloaded or parsed.
- Primary paper/protocol must be matched to exact dataset version before fitting; no biological claims should be inferred from processed figures alone.

Additional broader anatomical dataset: Ashton et al. (2024), “The Biomechanical, Biochemical, and Morphological Properties of 19 Human Cadaveric Lower Limb Tendons and Ligaments: An Open-Access Data Set,” https://doi.org/10.1177/03635465241260054. Article is accessible; exact downloadable repository files and dataset license were not established in this run. Do not treat the article's “open-access data set” title as sufficient licensing evidence.

### Integrated biomechanics/contact: AddBiomechanics 1.0 high-quality core data
Official dataset landing/download documentation: https://www.addbiomechanics.org/download_data.html
- Describes a high-quality core collection from previously published datasets, manually reviewed for quality/correctness.
- Includes scaled skeletons, segment masses/inertias, joint positions/velocities/accelerations, measured ground contact forces, and inverse-dynamics joint torques.
- License stated on official page: Creative Commons Attribution 4.0 (CC BY 4.0).
- This is an empirical motion/contact benchmark candidate, not a soft-tissue contact or cartilage contact-pressure dataset. Its measured ground-reaction forces and kinematics can validate whole-body external contact and inverse-dynamics outputs.
- Exact dataset release/version and download manifest must be recorded at acquisition; do not use the live aggregate without snapshotting its version/checksum.

### Cartilage: D1WX12 remains a compact candidate, no new acquisition
Dryad DOI 10.7280/D1WX12, published 2022-01-06, 499.77 KB; CSVs include Permeability, Shear_Modulus, Frequencies and ExpVSmodel(freq). Source page exposes the 2021 primary study and reported experiment/model frequency R²=0.93. Dataset landing page: https://datadryad.org/dataset/doi%3A10.7280/D1WX12. No raw data bytes or DOI-specific license file were acquired in this run. R² is the source paper's result, not BodyFoundry's.

## V21 release re-audit
The GitHub releases endpoint still lists v21.0.0-research (published 2026-12-05) as latest, ahead of v20.0.0-development. V21 release notes state all 16 synthetic contact configurations fail the continuous-gap acceptance test. APK asset is 233,802,584 bytes; source ZIP is 220,406,092 bytes with published SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. Release assets are listed at https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research. Binary archive retrieval/inspection is not supported by the current GitHub fetch connector (UTF-8 repository resources only); checksum metadata is not proof that the archive contents have been inspected.

## Experimental status and next reproducible gates
- No new dataset bytes were acquired in this audit; no new empirical metrics or model fit are claimed.
- Next small-data gate: download Nuri's five XLSX files and run a subject/limb-aware repeated-contraction comparison with reported strain trajectories and uncertainty; preserve units and sample-level rows.
- Next ligament gate: obtain Readioff raw tensile curves, parse specimen-level force/displacement and fit viscoelastic models on training specimens only; report held-out stress-relaxation/creep prediction errors.
- Next integrated contact gate: pin an AddBiomechanics 1.0 release snapshot and validate predicted vertical/lateral/anteroposterior ground-reaction forces and contact timing against held-out measured trials; this does not validate internal cartilage contact.
- Cartilage still needs actual D1WX12 files and independent reproduction of experimental-vs-model frequency comparisons.
- No animation review, clinical accuracy, or exercise safety validation is established.

## Integrity
No raw datasets were downloaded or copied. No external people contacted; no money spent. No APK, production release, or user-facing animation modified.