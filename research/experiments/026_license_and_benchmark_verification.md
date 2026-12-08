# B026 — license and quantitative benchmark verification

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent observed before write: a43b6abdac1a20717db91bf7cb358764476c5321
Scope: verify source-specific reuse terms and extract published quantitative acceptance metrics for the next measured-data experiments. No production changes.

## 1. Tendon dataset: exact version and reuse terms confirmed

Nuri et al. (2017), Dryad DOI 10.5061/dryad.3n15h, version deposited 2017-07-31:
- Five XLSX files, 78.12 KB total.
- 10 adults with unilateral mid-portion Achilles tendinopathy; paired tendinopathic and contralateral limbs; 10 successive 25 s isometric plantarflexion contractions at 50% voluntary effort.
- Measured whole/proximal/free tendon longitudinal elongation and strain, free tendon cross-sectional-area deformation/strain, and volume deformation/strain.
- NLM Dataset Catalog explicitly records CC0 1.0 Universal rights for this DOI. Dryad's reuse guide independently states Dryad datasets are CC0.
- Exact file manifest and study observations: https://datadryad.org/dataset/doi%3A10.5061/dryad.3n15h
- Primary paper: https://doi.org/10.1242/jeb.159764
- Direct XLSX download remains blocked in this runtime; no raw rows or checksums are claimed.

Important limitation: this is repeated-load 3-D morphology/strain data in a tendinopathy cohort, not a healthy normative force–elongation constitutive dataset. It can test transverse/volume deformation and repeated-contraction response, but cannot alone identify a general Achilles stress–strain law.

## 2. ACL dataset: exact license and version confirmed

Readioff (2021), Mendeley Data DOI 10.17632/2bp2y5bk86.1, Version 1, published 2021-01-04:
- CC BY 4.0, confirmed on the dataset's own record.
- Dataset describes raw tensile-machine data plus stress–strain, tangent modulus, creep, stress relaxation, hysteresis, recovery and biochemical assays.
- Control and proteoglycan-reduced ACL groups.
- Source: https://data.mendeley.com/datasets/2bp2y5bk86/1
- No raw data files downloaded; no model fitting or held-out prediction results exist.
- Exact sample/specimen counts and test protocol still need extraction from the primary article and raw-data README before analysis.

## 3. Integrated external-contact benchmark: AddBiomechanics 1.0 quantified

Official AddBiomechanics download page reports:
- Dataset version: AddBiomechanics 1.0 high-quality core dataset.
- 273 participants; 71.47 total hours, including 57.55 hours with ground-reaction forces; >24 million frames; 15 source datasets from 12 laboratories; nine activity types.
- CC BY 4.0 data license.
- Reported aggregate quality metrics: marker error 2.17 ± 2.44 cm; linear residual 0.046 ± 0.027 bodyweights (Hicks threshold 0.05 BW); angular residual 0.11 ± 0.02 BW·height (threshold 0.1 BW·height).
- Official download instructions: https://www.addbiomechanics.org/download_data.html
- Primary dataset paper: Werling et al. (2025), ECCV 2024 proceedings, DOI 10.1007/978-3-031-73223-2_27.
- Dataset includes measured external ground contact forces, kinematics and inverse-dynamics torques. It does not provide direct validation of internal cartilage contact pressure, ligament strain, or muscle deformation.
- Download is large (official page estimates ~4 hours at 50 Mbps); not downloaded in this run. The source page offers a pinned 1.0 dataset, which is preferable to a moving user-generated aggregate.

## 4. Release and research branch audit

GitHub releases page was fetched again. Latest release remains v21.0.0-research (published 2026-12-05), ahead of v20.0.0-development. V21 release notes explicitly state all 16 synthetic contact configurations fail the continuous-gap gate. V21 source ZIP asset is 220,406,092 bytes, SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. Archive metadata is verified; binary payload is not inspected by the text-only GitHub connector.

Research branch head observed before this report: a43b6abdac1a20717db91bf7cb358764476c5321.

## 5. Reproducible gates and no-claim boundary

- Tendon next test: acquire the five CC0 XLSX files; preserve participant/limb/contraction rows and units; report paired trajectories for longitudinal, CSA and volume strain; hold out participants, not individual repeated contractions.
- ACL next test: acquire CC BY 4.0 raw tensile files and protocol; fit viscoelastic model on training specimens; predict held-out creep and stress-relaxation curves; report specimen-level RMSE and parameter uncertainty. Do not pool repeated time points across train/test.
- AddBiomechanics next test: pin exact 1.0 archive, record checksum and LICENSE/citation files; hold out subjects; compare predicted vertical/AP/ML GRF, contact onset/offset, and inverse-dynamics torques with measured data. Respect source-level participant grouping. This is external contact validation, not internal joint-surface contact validation.
- B022 remains numerical verification of a reduced 1-D drainage surrogate only; no experimental cartilage fit.
- No muscle thickness spreadsheets, tendon XLSX, ACL raw files, or AddBiomechanics archive were acquired in this run.
- No new numerical model result or empirical validation is claimed.
- No external reviewers contacted; no money spent; no APK, production release, or user-facing animation changed.
