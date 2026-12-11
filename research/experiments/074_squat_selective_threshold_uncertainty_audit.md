# B074 — Squat selective-threshold uncertainty audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: research/biomechanics-validation
Parent: b3a37550b3a71f3285cfc55d71a8d2979907d308

## Purpose

Quantify how little statistical certainty is supported by the B073/B050 aggregate counts. This is an exact binomial arithmetic audit, not a model rerun or independent animation review.

## Inputs

From B073/B050: 191 repetitions; 130 labeled correct; 61 labeled incorrect; 5 accepted (all 5 labeled correct); 0 of 61 labeled-incorrect repetitions accepted.

## One-sided 95% exact binomial bounds

For 5 successes in 5 accepted examples, the one-sided 95% Clopper–Pearson lower bound on accepted-set label precision is:

(0.05)^(1/5) = 0.5492802717 = 54.93%.

For 0 incorrect acceptances among 61 labeled-incorrect examples, the one-sided 95% exact upper bound on the false-accept probability is:

1 - (0.05)^(1/61) = 0.0479239521 = 4.79%.

These are exact binomial bounds conditional on an independent, identically distributed Bernoulli sampling model. That assumption is not established: repetitions may be clustered within subjects, sessions, exercises or camera setups. Therefore these bounds are illustrative and may be overconfident; a subject-clustered analysis requires row-level subject IDs and predictions.

## Interpretation

The observed 100% precision (5/5) is compatible with a much lower underlying precision under this small sample. Likewise, zero observed false accepts among 61 incorrect examples does not rule out a nontrivial false-accept rate. Combined with 2.62% coverage, the operating point is unsuitable for user-facing form guidance or animation validation.

## Reproducibility

No third-party packages required. Values computed directly from the closed-form one-sided exact bounds above. Inputs are the previously recorded aggregate integer counts; no per-repetition records, raw videos, rendered animations or biological measurements were accessed.

## Decision

Keep the selective threshold research-only. Do not infer population-level safety, correctness or generalization. Before any further classifier evaluation, obtain per-example predictions and subject/session identifiers; use subject-grouped holdouts and report coverage-risk curves with cluster-aware uncertainty. Independently review actual rendered incorrect-form animations before considering any guidance.

No production code, APK, release or animation changed.
