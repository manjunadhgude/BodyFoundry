# B032 — Natural Knee Data experimental package access audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Prior checkpoint inspected: B031, B030, B029 and the research README.
Release audit: GitHub Releases API currently returns V21.0.0-research (2026-12-05) ahead of V20.0.0-development (2026-12-04). V21 remains prerelease, not production.

## New primary experimental source

University of Denver Center for Orthopaedic Biomechanics, Natural Knee Data, record DU01 (archive date 2015):
https://digitalcommons.du.edu/natural_knee_data/1/

This is not merely a generic motion dataset. The DU01 record exposes distinct downloads, including:
- Kinematics & Loads during Knee Extension Testing: 12 KB
- Kinematics & Loads during Laxity Testing: 2.3 MB
- 3D Reconstructions & Experimental Probe Points: 6.6 MB
- CT: 73.0 MB; MR: 20.8 MB
- Finite-element model packages for laxity and knee-extension testing.

The 12 KB knee-extension package is a much smaller acquisition target than the previously considered 199 MB IntelliRehabDS archive or 8.8 GB ultrasound corpus.

### Exact access path

The DU01 page's link 19 resolves to:
https://digitalcommons.du.edu/cgi/viewcontent.cgi?article=1000&context=natural_knee_data&filename=4&type=additional

The web retrieval and container download both failed to retrieve the package in this run. Therefore no bytes, checksum, columns, or measured values were acquired. The page's listed size is not a verified downloaded file size.

### Measurement design and relevance

The page states that dynamic cadaveric knee-extension experiments used quadriceps force to extend the knee while force and motion were recorded. The experiment was performed on DU01, DU02 and DU03; it was repeated after ACL and PCL transection. The associated 2016 study reports model predictions of patellar motion and loading in healthy and cruciate-deficient conditions.

The same DU01 record also provides subject-specific femur/tibia/fibula and femoral/tibial cartilage reconstructions (STL), plus digitized attachment points for ACL, PCL, MCL and LCL. These support a coherent geometry + ligament attachment + measured kinematics/load benchmark. They do not by themselves provide local cartilage stress/strain ground truth.

Primary citations listed by the repository:
- Harris et al. (2016), “A combined experimental and computational approach to subject-specific analysis of knee joint laxity,” Journal of Biomechanical Engineering 138(8), DOI: 10.1115/1.4033882.
- Ali et al. (2016), “Validation of predicted patellofemoral mechanics in a finite element model of the healthy and cruciate-deficient knee,” Journal of Biomechanics 49, 302–309.

### License and restrictions

The DU repository's own use agreement permits free use, copying, merging and publication for non-commercial research and teaching, subject to citing the relevant University of Denver publications and including University personnel as co-authors where applicable. Any commercial application requires explicit permission from the University of Denver Center for Orthopaedic Biomechanics. This is not an OSI-style blanket open-source license and is not permission for commercial BodyFoundry use.

Exact dataset version: the record is archived 2015; no semantic version or immutable file checksum is exposed in the page text inspected. Record the downloaded file hashes and exact metadata if acquisition succeeds.

## Release inspection

The GitHub Releases endpoint returned:
- V21.0.0-research, published 2026-12-05, prerelease; source ZIP 220,406,092 bytes, asset SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
- V20.0.0-development, published 2026-12-04, prerelease; source ZIP 220,303,572 bytes, asset SHA-256 b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698.

V21 notes state all 16 synthetic contact configurations fail its continuous-gap gate. V21 source ZIP remains uninspected; the GitHub text-file connector does not download binary release archives.

## Acquisition attempt and result

Attempted the 12 KB DU01 knee-extension file via its repository-provided download URL. Both browser retrieval and direct container download failed. No data parsing, solver calibration, or numerical validation was performed. Do not infer a pass from the page's description of prior published model validation.

## Research implications

1. Cartilage: DU01 offers segmented cartilage geometry and joint force/motion, but not necessarily local cartilage pressure/strain labels. Do not claim direct cartilage constitutive validation from kinematics alone.
2. Ligament: ACL/PCL resection conditions and attachment points can constrain joint-level ligament response, but require the actual files and compatible boundary conditions.
3. Integrated biomechanics/contact: dynamic force and motion plus specimen-specific geometry are a substantially better benchmark than a synthetic contact-only test.
4. Muscle/tendon: this package does not replace dynamic muscle fascicle imaging or direct tendon force–elongation measurements.
5. Incorrect-form gym animations: no gym-form animation review evidence is supplied.

No production code, APK, release, or exercise animation changed. No external people were contacted and no money was spent.

## Sources
- DU01 primary data record and exact file inventory: https://digitalcommons.du.edu/natural_knee_data/1/
- Dataset overview and license: https://digitalcommons.du.edu/natural_knee_data/
- Harris et al. DOI: https://doi.org/10.1115/1.4033882
- Ali et al. paper: https://doi.org/10.1016/j.jbiomech.2015.11.033
- Latest release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
