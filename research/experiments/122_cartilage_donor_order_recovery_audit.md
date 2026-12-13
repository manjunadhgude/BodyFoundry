# B122 — cartilage specimen clustering, test-order and recovery audit

Date: 2026-12-13. Research-only; no production changes.

## Prior state and release inspected
Read the live research ledger through B121, B121 dataset gate, B105/B106 Mendeley API route corrections, and V21 benchmark_020 source/report. Queried the official GitHub Releases API and branch list. V21.0.0-research (published 2026-12-05) remains the newest returned prerelease; V20.0.0-development is the requested baseline. Both are prereleases. Research branch head before this checkpoint: 9e38a53f4576291929069a5135a5d96977cb38bb. V21 release body explicitly says all 16 synthetic contact configurations fail continuous-gap acceptance. This run did not download the V21 binary archive or execute its FE solver.

## New primary-paper audit
Retrieved the publisher-version PDF from Aalborg University's repository:
https://vbn.aau.dk/ws/files/780334943/1-s2.0-S1751616125000980-main.pdf
DOI 10.1016/j.jmbbm.2025.106982; publisher PDF states CC BY 4.0.

The Methods and Results sections clarify several design details that must govern any specimen-level analysis:

- 20 cartilage plugs came from only 3 bovine knees. Thus there are 20 specimen units but only 3 donor-knee clusters; these are not 20 independent donors.
- Every one of the 20 specimens was tested in both confined and unconfined compression (paired within specimen).
- Test order was counterbalanced: 10 specimens confined then unconfined; 10 unconfined then confined.
- The second test began the next day, described as retesting 24 h after the first test was initiated. This is not evidence that the specimen had fully recovered to its original baseline before test 2.
- The paper reports that initial thickness was reduced by approximately 4.5% from first to second test in both order groups (p<0.05), even though initial/final strain comparisons between order groups did not differ. This is direct evidence of a test-order/carryover effect on baseline thickness.
- A separate secondary recovery experiment involved only 4/20 samples: 0.03 MPa recovery stress for 10 h immediately after the 5 h creep test. Recovery to baseline thickness was 94.1 ± 1.1% after confined and 91.6 ± 3.1% after unconfined tests. This is not the same protocol as the main 24 h PBS interval and must not be used to claim complete recovery in the primary cohort.

Sources: publisher PDF, especially pp. 2–5 (Methods 2.1–2.3; Results 3.1), and the V2 dataset landing page. The paper's sample/test structure supersedes any loose interpretation of "20 samples" as 20 independent donor replicates.

## Numerical/protocol implications
- The paired contrast is n=20 specimen pairs, nested within 3 donor knees; donor-level generalization is highly limited.
- Counterbalancing reduces systematic order imbalance but does not erase the observed approximately 4.5% baseline-thickness reduction. Analysis must retain specimen ID, donor knee ID if present, and test order.
- A valid model comparison should report (a) within-specimen confined/unconfined contrasts, (b) first-test-only sensitivity, (c) order interaction/sensitivity, and (d) donor-cluster sensitivity. With only three donor knees, cluster-robust asymptotics are not credible; show donor-stratified results descriptively and avoid population-level inference.
- Keep the 4-sample 10 h recovery sub-study separate from the 20-sample primary paired creep experiment.
- Preserve the paper's measured equilibrium criterion (<0.6 micrometre displacement change over 1 min), and compute it from raw displacement traces rather than assuming the published aggregate mean is a per-file label.

## Dataset and access status
V2 landing page: https://data.mendeley.com/datasets/xymm6fyfb4/2 ; DOI 10.17632/xymm6fyfb4.2; licence CC BY 4.0. It lists CreepDurationData.mat, raw CSVs and DataHandling.m, and says each configuration contains all 20 sample records. The official Mendeley API documentation marks dataset snapshot, file-list and download routes as OAuth2-authorized. B106 correctly withdrew B105's stronger anonymous-access assumption. No OAuth token was available and no credential was requested. The human-facing landing page exposed Download All in the browser text but not a direct file URL. No CSV/MAT bytes, file hashes, file-level manifest or empirical fit were acquired.

## What was executed
This checkpoint is a primary-source methods/provenance audit, not a new constitutive simulation. The paper's explicit design statements and aggregate values were cross-checked against the V2 landing page and existing B121 gate. No synthetic numerical results are presented as measurements.

## Required data schema before fitting
At minimum preserve:
- donor knee ID (if the data provides it; do not infer it from specimen order),
- specimen ID shared across the two configurations,
- test configuration,
- order group / first-versus-second test,
- raw time, displacement, force and strain vectors,
- initial thickness at the start of each test,
- units, sample frequency and loading phase.

If donor IDs are absent from the public raw data, document that limitation; do not invent donor labels. Use specimen-paired validation, plus first-test-only and order-stratified sensitivity. Do not claim robust donor-held-out validation with only three clusters.

## Remaining limits
No raw experimental data was downloaded, parsed or fitted. No local SHA-256 hashes were produced. No FE solver execution, human-tissue transfer claim, independent animation review, APK build or production change. No external contact or expenditure.

Next gate: acquire the V2 CSV/MAT files via the public Download All UI or an authorized API route, verify hashes, and determine whether specimen and donor identifiers are explicitly present before creating any train/validation split.
