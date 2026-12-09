# B034 — Human foot-tendon raw mechanics dataset audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Prior work inspected: research/README.md and B033 Bologna tibiofemoral dataset audit. Latest release list refreshed from the official GitHub Releases API: V21.0.0-research is newest, V20.0.0-development is next.

## New primary dataset

Fontanella, Chiara Giulia; Pettenuzzo, Sofia; Nuzzolese, Roccangelo; Carniel, Emanuele Luigi (2026), "Mechanical tests on human fresh-frozen foot tendons", Research Data Unipd, record 1897.
Landing page: https://researchdata.cab.unipd.it/1897/
Persistent identifier: 10.25430/researchdata.cab.unipd.it.00001897
Deposited: 2 August 2026; repository resource date 30 July 2026; metadata revision 2.
File: experimental data.xlsx
Listed size: 21 MB
MIME: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
Visibility: Anyone
License: Creative Commons Attribution 4.0.

The repository describes raw force, displacement and time measurements from tensile-to-failure and stress-relaxation tests on human fresh-frozen flexor and extensor foot tendon specimens. Collection period: 2020–2024.

Exact file URL exposed by the repository:
https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx

The file endpoint was attempted through browser retrieval and returned inaccessible. No bytes, checksum, workbook sheets, specimen count, units or measured values were obtained. The 21 MB size and CC BY 4.0 license are repository metadata, not independently verified from the file itself.

## Why this is a useful new lead

Unlike the previously identified Achilles ultrasound deformation study, this is direct mechanical testing with raw force/displacement/time signals and stress-relaxation records. It may support:
- force–displacement curve reconstruction;
- specimen-level toe-region and tangent-stiffness analysis where dimensions and gauge lengths are supplied;
- stress-relaxation curve fitting;
- time-dependent constitutive-model comparisons.

Do not infer stress, strain, modulus or normalized material properties until the workbook confirms specimen geometry, cross-sectional area, gauge length, units, preload, test rate, and test protocol. Do not conflate tendon material behavior with whole-muscle deformation or loaded in-vivo tendon behavior.

## Related cross-check

Ashton et al. (2024), "The Biomechanical, Biochemical, and Morphological Properties of 19 Human Cadaveric Lower Limb Tendons and Ligaments", American Journal of Sports Medicine, DOI 10.1177/03635465241260054, reports 19 tissues from 8 fresh-frozen human cadavers, including Achilles and ACL/PCL/MCL/LCL, with tissue dimensions, ultrasound CSA, failure load, ultimate tensile strength, failure strain and elastic modulus. The journal article describes the complete dataset as provided, but the journal landing page itself is restricted access. Do not treat this paper as a downloadable raw time-series substitute without locating and checking the supplementary dataset and its license.

Source: https://doi.org/10.1177/03635465241260054

## Latest release verification

Official API: https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=10
Latest: v21.0.0-research, published 2026-12-05, prerelease=true.
V20.0.0-development is the preceding release.
V21 source ZIP: 220,406,092 bytes; published asset digest SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
V21 release notes state all 16 synthetic contact configurations fail the continuous-gap acceptance criterion. The source ZIP remains uninspected.

## Result and limitations

New high-value human tendon dataset located with an exact public file path and CC BY 4.0 metadata. Download failed; no experiment was possible. No numerical result, tissue accuracy, or validated model improvement is claimed. No production APK, release, or animation changed. No external people contacted and no money spent.

Next empirical gate: acquire the XLSX, preserve original bytes and SHA-256, inspect README/metadata and workbook structure, then run specimen-level raw force–displacement and stress-relaxation analyses with unit and geometry audit before fitting any constitutive model.
