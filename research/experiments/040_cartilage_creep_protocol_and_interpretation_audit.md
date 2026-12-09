# B040 — Cartilage benchmark protocol and interpretation correction

Date: 2026-12-09
Branch: research/biomechanics-validation
Baseline: V20.0.0-development (user-requested); V21.0.0-research remains the last previously verified release, not freshly verified latest.

## Prior work inspected
Read directly from this branch:
- research/README.md
- B039 cartilage creep and tendon data audit
- B038 incorrect-form evidence audit
- B036 AnkleImage ultrasound audit
- B031 numerical refinement experiment

The branch exists. B039 correctly identified the dataset and access gap. This checkpoint adds a source-grounded protocol/interpretation audit, not a new experiment.

## Primary benchmark identity and rights
Cartilage Creep Duration Dataset, Mendeley Data V2, DOI 10.17632/xymm6fyfb4.2, published 2025-03-24.
Landing page: https://data.mendeley.com/datasets/xymm6fyfb4/2
Aalborg University research portal record: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/
Dataset license: CC BY 4.0, explicitly shown on Mendeley V2 record.
Primary article: Seiferheld et al. (2025), Journal of the Mechanical Behavior of Biomedical Materials 167, 106982, DOI 10.1016/j.jmbbm.2025.106982.
Open publisher-version PDF hosted by Aalborg University: https://vbn.aau.dk/ws/files/780334943/1-s2.0-S1751616125000980-main.pdf
Article PDF license: CC BY 4.0.

## Verified experimental protocol
- 20 full-thickness bovine cartilage specimens from 3 knees; lateral femoral condyle weight-bearing region.
- Both confined and unconfined compression tested on each specimen; test order counterbalanced (10 per order group).
- Instron 5944, 2 kN load cell model 2580-107.
- Preload 0.05 MPa held 15 min; ramp 0.25 MPa/s to 1 MPa; 5 h creep hold; force/displacement sampled at 10 Hz.
- Confined: 6 mm piston, 6.2 mm chamber, porous plate nominal 40 µm; radial expansion constrained.
- Unconfined: open chamber, 12 mm piston.
- Samples held in PBS; retested 24 h after first test began.
- Initial thickness for second test was approximately 4.5% lower than for first test. This order/history effect must be accounted for in paired analysis.
- Four samples received a separate 0.03 MPa recovery stress for 10 h; this is a subset analysis, not a full n=20 recovery benchmark.

## Important model distinction
The paper does NOT fit one identical constitutive model to both configurations:
- Unconfined: Zener model (spring E1 in series with Kelvin-Voigt E2 and eta1), fitted to strain-time response.
- Confined: 1D nonlinear finite-deformation biphasic model, fitted to displacement-time response; it includes nonlinear stretch-dependent permeability.
- Confined numerical method in the paper: 15 spatial grid points, 0.5 s temporal spacing, central/backward differences and Newton-Raphson per time step. MATLAB R2023b was used for fitting.
- The article reports R² and RMSE as fit metrics, and compares truncated-duration parameter estimates against each configuration's full 5 h fit. These are within-dataset fit/parameter-stability results, not external subject-held-out validation and not a BodyFoundry result.

## Published numerical reference values
- Full 5 h fits: confined R² = 0.997 ± 0.003; unconfined R² = 0.96 ± 0.02.
- Strain RMSE for unconfined full-duration Zener fit: approximately 0.01.
- Equilibrium time: confined 71 ± 23 min; unconfined 94 ± 25 min. Equilibrium criterion: displacement change <0.6 µm/min.
- Confined aggregate modulus HA: 0.34 ± 0.12 MPa at 5 h versus 0.27 ± 0.12 MPa at 1 h (~20% relative error).
- Confined initial permeability k0: 0.17 × 10^-15 m^4 N^-1 s^-1 at 5 h versus 0.56 × 10^-15 at 1 h (~49% relative error).
- Unconfined E1: 3.6 ± 0.7 MPa at 5 h versus 4.7 ± 1.0 MPa at 1 h (~29% relative error).
- Unconfined E2: 3.2 ± 0.3 MPa at both 5 h and 1 h (~2% relative error).
- Unconfined relaxation time tau: 1688 ± 556 s at 5 h versus 781 ± 170 s at 1 h (~54–57% relative error).
- The paper reports benefit of longer duration diminishing after 1–1.5 h for confined and 2 h for unconfined non-rate-dependent stiffness parameters; nonlinear response parameters require longer durations (up to 4 h unconfined and 1.5 h confined for ~10% RE).
- Mean end strain after 5 h: 0.61 ± 0.05 in both configurations; initial thickness 1.55 ± 0.33 mm confined and 1.54 ± 0.32 mm unconfined.

## What this means for BodyFoundry
1. Treat confined and unconfined protocols as distinct benchmarks and do not pool their constitutive parameters.
2. Preserve specimen pairing and test order; account for the ~4.5% lower initial thickness on second test.
3. Fit on truncated durations and compare against the same specimen/configuration's 5 h reference, but also reserve whole specimens for external holdout before claiming generalization.
4. Report trajectory errors separately from parameter relative errors. A high R² alone can hide poor parameter identification.
5. The material is bovine ex-vivo cartilage, n=20 from only 3 knees. It is not human in-vivo or clinical validation and does not establish whole-joint contact pressure.
6. The dataset can validate compression creep under these apparatus boundary conditions; it cannot independently validate cartilage shear/friction, spatial contact pressure, osteoarthritis prediction, or whole-knee mechanics.

## Acquisition and execution status
The Mendeley Data API documentation was located at https://data.mendeley.com/api/docs/ and specifies dataset snapshot/version and file-list endpoints. However, attempts to open the public dataset API endpoints from the current retrieval environment failed. No data archive/CSV/MAT bytes were downloaded, no file SHA-256 was computed, and no code experiment was run. The dataset's landing page and full paper were accessible and were inspected. No numerical BodyFoundry validation is claimed.

## Latest release status
The GitHub releases page could not be refreshed through available web retrieval in this run. V21.0.0-research (2026-12-05) remains the last previously verified release in prior project notes; this run does not certify it as latest. V21 source archive remains uninspected. User-requested baseline remains V20.0.0-development.

## Integrity
No APK, production release, or user-facing animation modified. No external people contacted; no money spent. No independent review or safety claim made.
