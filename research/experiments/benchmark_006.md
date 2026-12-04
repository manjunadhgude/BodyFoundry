# Benchmark 006 — physiotherapist-supervised squat form, held-out persons

Source: Černek, Sedmidubsky, Budikova, REHAB24-6, https://doi.org/10.5281/zenodo.13305826. The original Zenodo deposit is CC BY-NC 4.0 and states academic/nonprofit noncommercial research use. **Research only.** Do not redistribute recordings, train a deployable commercial model, or transfer learned weights to the app without appropriate rights. No recordings, participant-level outputs or learned weights are included here.

The dataset's source clinician instructed correct and incorrect repetitions; an individual physiotherapist's supervision is not the same as independently reviewing BodyFoundry renders. Labels are binary and protocol-specific, not injury occurrence, type, severity, or risk. The squat is unweighted rehabilitation, not a loaded gym squat.

## Reproduction

Download Segmentation.csv (MD5 90b8fbd7445dd050bf27b17126c78fbe). The helper retrieves nine 30 FPS squat recordings from the original ZIP via byte ranges, verifying length and each ZIP CRC against the central directory. Full archive checksum is not claimed. Then run:

    python download_rehab24_subset.py local_data 6
    python benchmark_006.py Segmentation.csv local_data benchmark_006_results.json

Python dependencies: numpy, pandas, scikit-learn. 195 annotated squat repetitions, 4 explicitly flagged MoCap errors excluded; 191 remaining (130 correct, 61 incorrect), nine separate subjects. Primary segmentation one-based inclusive, alternate zero-based inclusive to test the documented indexing ambiguity. All model fitting, including feature standardization, uses eight subjects; the remaining subject is held out in each of nine folds. No tuning or threshold fitting on evaluation data.

## Results (primary segmentation)

| Model | Overall accuracy | Balanced accuracy | AUC | Incorrect labeled correct |
|---|---:|---:|---:|---:|
| Knee-flexion depth only | 67.02% | 69.24% | 0.752 | 15/61 |
| Six kinematic features | 73.30% | 73.42% | 0.833 | 16/61 |

Six features: peak bilateral knee/hip flexion proxies, left-right knee/hip asymmetry, trunk inclination and normalized vertical pelvis excursion. Skeleton-derived angles are geometric proxies, not bone-axis measurements.

Increasing the score threshold for accepting correctness from 0.5 to 0.95 reduced the six-feature model's incorrect acceptances from 16 to 2, while it accepted only 33 correct repetitions and abstained on 143 total repetitions. These are model score thresholds, not validated calibrated probabilities. The depth-only model at 0.95 accepted 11 correct and zero incorrect in this finite sample, abstaining on 180; that is not proof of zero future error. The richer model improved balanced accuracy but worsened incorrect acceptance at the standard threshold. It fails a coaching release gate.

## Decision

No automated positive form assurance, injury rating or app animation sign-off. Independent review requires actual BodyFoundry rendered sequences, exercise- and variation-specific fault labels, blind expert assessments and reconciled disagreement, evidence for any tissue-load claim, and separate evaluation of loaded and unloaded movements. This benchmark is a direct empirical check on potential form assessment, not review of the current animation. No new APK.
