# B033 — Bologna 2026 in-vitro tibiofemoral load-response dataset audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Parent observed: dd44373b5c68ba04c4a759c8bb842637a9f7ceb7 (B032)
Prior work inspected: B032 complete report, B031 numerical refinement audit, B021 reduced drainage implementation, current V21 release metadata.

## New primary dataset

Capetta, Lorenzo; Sancisi, Nicola; Conconi, Michele (2026), "In-Vitro Tibiofemoral Kinematics Dataset Under External Loading: Experimental Dataset for a Continuous Non-Linear Map of the Knee Response to Load." University of Bologna, AMSActa, DOI 10.6092/unibo/amsacta/9129.

Landing page:
https://amsacta.unibo.it/id/eprint/9129/

Exact archive:
https://amsacta.unibo.it/id/eprint/9129/3/KRLM_dataset_IT-BO_20260923_archive.zip
Listed size: 4 MB.
README:
https://amsacta.unibo.it/id/eprint/9129/2/KRLM_dataset_IT-BO_20260923_README.docx
Listed size: 32 kB.
License: Creative Commons Attribution 4.0 (CC BY 4.0).
Current deposited version: 24 September 2026 (metadata updated 25 September 2026). The repository explicitly says this update changes notation and adds references; underlying data are unchanged from the earlier contribution DOI 10.6092/unibo/amsacta/8903.

## Experimental design reported by the repository

- Six fresh-frozen cadaveric lower limbs from five donors.
- Continuous tibiofemoral kinematics over the full flexion range.
- Unloaded condition and multiple monoaxial loading cases.
- Forces along anterior-posterior, proximal-distal and medial-lateral axes.
- Torques about abduction-adduction and internal-external axes.
- Additional combined-loading experiments reserved for validation.
- Custom cable-driven loading rig and stereophotogrammetric acquisition.

This is a compact, direct experimental benchmark for load-dependent tibiofemoral kinematics and integrated joint response. It is a stronger near-term acquisition target than DU01's older 12 kB knee-extension package because it explicitly includes multiaxial and combined-load conditions, and its reuse license is CC BY 4.0 rather than DU's non-commercial-only agreement.

## Acquisition attempt and result

The exact 4 MB archive URL was opened through web retrieval and attempted through the container download facility. Both failed to retrieve the bytes in this run. The 32 kB README was identified but not downloaded either.

No archive checksum, internal file manifest, columns, measured values, curve fit, or model validation was produced. The 4 MB size is repository metadata, not an independently measured download. Do not claim successful acquisition.

## Correct validation use

A reproducible next experiment should:
1. Acquire the archive and README, record SHA-256 and preserve original files unchanged.
2. Inspect units, coordinate conventions, load magnitudes, flexion sampling, specimen IDs and missing-value codes from README/data.
3. Fit a load-dependent kinematic map using only monoaxial trials.
4. Predict held-out combined-loading trials, keeping specimens separated where sample size permits.
5. Report per-axis translation/rotation errors, per-specimen errors and uncertainty; do not treat frames from the same specimen as independent subjects.

This dataset directly measures joint kinematics under external loading. It does not, by itself, provide local cartilage contact pressure, cartilage strain, ligament fiber strain, or direct tendon/muscle deformation. Do not use it to claim those tissue-level quantities are validated.

## License and use boundary

CC BY 4.0: attribution required. The dataset record links the license explicitly for both README and archive. Preserve creator names, DOI and license in derivative research. This is materially less restrictive for reuse than the University of Denver Natural Knee Data agreement, which permits non-commercial research/teaching and requires explicit permission for commercial use.

## Release inspection

Fresh GitHub Releases API response lists V21.0.0-research as the newest release (published 2026-12-05), ahead of V20.0.0-development (2026-12-04). V21 remains a prerelease, not a production release. Its release notes still report all 16 synthetic contact configurations failing the continuous-gap gate. V21 source ZIP is listed at 220,406,092 bytes with SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1; binary archive contents remain uninspected.

## Sources

- Dataset record, experimental design, versions, exact file paths and CC BY 4.0: https://amsacta.unibo.it/id/eprint/9129/
- Earlier underlying contribution DOI: https://doi.org/10.6092/unibo/amsacta/8903
- Current dataset DOI: https://doi.org/10.6092/unibo/amsacta/9129
- V21 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research

## Outcome

New dataset lead established and documented. Archive acquisition failed in this environment; no measured data were parsed and no numerical validation was run. No production code, APK, release, or exercise animation changed. No external people were contacted and no money was spent.
