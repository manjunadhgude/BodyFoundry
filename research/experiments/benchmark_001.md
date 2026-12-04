# Benchmark 001 — anatomical geometry and motion reconstruction
Date: 2026-12-05 IST. Research only. V20 source restored from official release; ZIP SHA-256 matched V20-SHA256SUMS.txt (b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698). No app code changed.

## Reproduce
Python 3, NumPy 2.3.5, SciPy 1.17.0. Download original archives (not redistributed here):
- Foster et al., *Shorter heels are linked with greater elastic energy storage in the Achilles tendon*, Scientific Reports (2021), DOI 10.1038/s41598-021-88774-8. https://github.com/adfoster/achillestendon/tree/f032412aa704f8f6f14d935f473ed51076e930e6 (file: Achilles Tendon.zip). Public data provided by authors; repository has no explicit standalone license, so no raw redistribution.
- Reyes Leiva et al., *Anthropometry and diagnostic aware deep learning for exercise assessment*, Frontiers in Medical Technology, DOI 10.3389/fmedt.2025.1725661. https://github.com/drkarlareyes/Xsens-IMU-Raw-Data-Squat-RDL/tree/cddfa3f1808baf8f8bb4349b9c9b62d6d0b4d1ab (subject_6.zip, subject_7.zip, subject_8.zip; CC BY 4.0). The repository explicitly says raw recordings have no segmentation or labels; do not infer form classes here. Xsens segment positions are model-derived, not independently measured anatomical positions.

Run: `python benchmark_001.py --achilles achilles.zip --xsens subject_6.zip subject_7.zip subject_8.zip`. See benchmark_001_results.json for exact input hashes, per-joint diagnostics and full numerical results.

## Results
Achilles: 24 subjects, ultrasound-derived average moment arms 31.208–50.081 mm. Leave-one-subject-out MAE: cohort mean 4.027 mm; height 3.878 mm; foot length 3.047 mm; height + foot length 3.281 mm. Foot length alone reduced mean absolute error by approximately 24.3% relative to cohort mean. This is an exploratory comparison on one small cohort, not a validated personalized force model. For an externally fixed torque, the foot model implies mean 7.15%, max 20.77% relative force error attributable to moment-arm uncertainty only; no measured force validation.

Xsens: 9,324 recorded frames, 23 segments, 22 joints, 205,128 joint-frame evaluations, 3 people. Fixed-rotation, exact-closure tree reconstruction anchored at pelvis yielded source-position RMSE 17.33, 22.01, 13.32 mm over all segments, and max non-pelvis discrepancy 120.88, 188.04, 59.51 mm respectively. Source connector gaps are largest at hips and ankles; forcing all connectors to coincide yields substantial propagated foot/toe displacement. Least-squares whole-skeleton translation gives only negligible improvement (17.32, 21.98, 13.31 mm), so this is not a satisfactory retargeting solution. Zero numerical closure error by construction is not physiological accuracy. Do not release as exercise instruction.

## Next experimental work
1. Diagnose source hip/ankle offsets and permissible translational behavior; compare contact-aware constrained retargeting with held-out participants, accounting for measured uncertainty.
2. Retrieve labeled rep data from ADA-exercise-assessment and evaluate temporal correspondence to raw recordings before assigning any source labels.
3. Find dynamic fascicle and directly measured force–elongation data; do not equate geometry validation with dynamic tissue validation.
4. All six original acceptance gates remain open.
