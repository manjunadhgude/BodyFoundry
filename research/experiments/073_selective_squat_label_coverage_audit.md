# B073 — Selective squat-label coverage audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: research/biomechanics-validation
Parent: 3f0bcb663552c8b5efb663adc469a9650033159e

## Purpose

Quantify the practical coverage of the already-recorded B002 nested squat threshold result before anyone interprets it as an incorrect-form detector. This is a re-analysis of recorded cohort counts, not a new model fit, new source-data execution, independent review, or evaluation of BodyFoundry renders.

## Source and provenance

The active research ledger and B050 audit report B002's nested squat classification as 191 labeled examples: 130 correct and 61 incorrect. Its conservative nested threshold accepted 5 correct and 0 incorrect examples, withholding 186/191. B050 explicitly warns that source-cohort labels do not constitute independent review of BodyFoundry's rendered animations.

Source report: research/experiments/050_existing_360_case_batch_audit.md (B002 summary).
The underlying B002 artifacts were inspected in the research tree; no raw video or animation was available in this run.

## Recomputed operational metrics

- Total examples: 191.
- Accepted: 5 (all labeled correct).
- Rejected/abstained: 186.
- Overall coverage: 5/191 = 2.6178%.
- Abstention rate: 186/191 = 97.3822%.
- Correct-class acceptance rate: 5/130 = 3.8462%.
- Incorrect examples accepted: 0/61 = 0% in this cohort.
- Accepted-set observed label precision: 5/5 = 100%, but this is only five accepted examples and is not a population guarantee.

The apparent 100% precision is inseparable from extreme abstention. The operating point accepts fewer than 4% of examples labeled correct and withholds more than 97% of all examples. The zero incorrect acceptances are cohort-specific; with only 61 incorrect examples, it does not establish a reliable false-accept bound for future movements, camera views, bodies, loads, or exercises.

## Decision

Do not use this threshold as an animation validator, exercise classifier, or user-facing form cue. It is at most a highly conservative selective rule on one source cohort. It does not satisfy the independent-review gate because:
1. The evaluated objects are source-labeled repetitions, not BodyFoundry's rendered incorrect-form animations.
2. No independent qualified review of the actual rendered outputs is recorded.
3. Coverage is only 2.62%, so it does not provide useful general exercise coverage.
4. No external subject/exercise/camera holdout evidence is established by this aggregate audit.

## Reproducibility

All reported percentages are direct arithmetic from the B050-reported integer counts; no third-party packages or raw files are required. The formulas are:
coverage = accepted / total;
abstention = (total - accepted) / total;
correct-class acceptance = accepted_correct / correct_total.

## Limitations

This is not a fresh run of B002, not a confidence interval, not a new confusion matrix reconstructed from per-example predictions, and not evidence of clinical safety. The original B002 row-level prediction file and exact threshold artifacts were not modified. No source videos, biological data or APK were downloaded. No production code or animations changed.
