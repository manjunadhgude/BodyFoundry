# B104 — cartilage creep benchmark design and leakage audit

Date: 2026-12-12 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the complete research ledger through B103, B103 report and branch head commit 54ba9bd9a71c3ad1fba5ec2c9142388c8fdfff5a. Re-opened the live Mendeley Data V2 record and its version-comparison page. The official record confirms V2, DOI 10.17632/xymm6fyfb4.2, CC BY 4.0, 20 bovine full-thickness specimens, confined and unconfined creep, 1 MPa held for five hours at 10 Hz, plus 24-hour PBS recovery and CSV/MAT extraction material.

## New methodological finding: the experimental unit is the specimen, not the time point
At 10 Hz for five hours, each uninterrupted creep trace can contain approximately 180,000 samples. Those samples are serially correlated observations from one specimen; they are not 180,000 independent examples. A random row/time-point split would leak almost identical neighboring states into train and test and produce misleadingly optimistic errors.

The record's data description is nested by configuration then sample and says tissues were relaxed in PBS for 24 hours before being retested. This creates a key ambiguity to resolve from the actual CSV/MAT metadata: whether the same physical specimen has paired confined and unconfined traces, or whether configuration-specific sample IDs refer to distinct specimens. Do not assume independence from the folder structure alone.

## Reproducible analysis design (pre-data, not an executed fit)
1. Download V2 only; preserve the original archive, record its SHA-256, file inventory, sizes and timestamps. Keep the dataset read-only.
2. Parse the supplied CSV and compare extracted values against CreepDurationData.mat/DataHandling.m. Check sample IDs, configuration, units, monotonic time, sampling gaps, preload/ramp/hold/recovery boundaries, force plateau and initial-thickness definition.
3. Define the specimen as the split group. If IDs prove paired configurations on the same specimen, keep both traces in the same fold. Never split individual time points randomly.
4. Keep confined and unconfined constitutive fits separate because radial expansion and drainage boundary conditions differ.
5. Establish a transparent non-constitutive baseline first: per-trace interpolation of measured displacement from time, plus a training-fold mean/median curve baseline. Report per-specimen MAE/RMSE and end-of-hold strain error; do not treat this as a cartilage model.
6. Only then fit a poro-viscoelastic/ biphasic candidate. Estimate parameters using training specimens only, freeze them, and report held-out specimen force/displacement curves, residual autocorrelation and parameter uncertainty. Use the 24-hour recovery/retest data only if the raw records actually contain it and the protocol fields identify it.
7. Report specimen-level results and both configurations separately. With only 20 specimens, use leave-one-specimen-out or grouped folds; do not claim population generalization from a random trace split.

## Important scope limits
- Bovine ex-vivo creep at 1 MPa is not human in-vivo joint contact or a direct validation of cartilage pressure under exercise.
- A 5-hour constant-stress test does not by itself identify all biphasic parameters uniquely. Geometry, permeability, aggregate modulus, boundary conditions and platen friction can be confounded.
- The 10 Hz sampling rate does not make adjacent samples statistically independent.
- CC BY 4.0 is confirmed on the V2 record; attribute the dataset authors and DOI, and check individual files for third-party restrictions before redistribution.

## Access and execution
The Mendeley V2 page is live and accessible, with file list/download-all UI and explicit licence. The web page text does not expose the binary download link in the accessible page representation; the prior container DNS failure also prevents direct archive acquisition. No archive bytes, checksum, CSV/MAT parsing, numerical baseline, constitutive fit or validation score was produced in this run. This checkpoint is an experiment-design correction, not a numerical experiment.

Sources:
- https://data.mendeley.com/datasets/xymm6fyfb4/2
- https://data.mendeley.com/datasets/compare/xymm6fyfb4
- https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/

No APK/source archive build, production edits, animation publication, external contact or expenditure. All six acceptance gates remain open.
