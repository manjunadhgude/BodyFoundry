# B144 — unconfined cartilage creep-duration convergence audit

Date: 2026-12-14. Baseline: V20. Research branch only.

## Question
How long must the unconfined creep record be before the published Zener parameter estimates converge sufficiently toward the five-hour reference?

## Source and version
Seiferheld et al., *Journal of the Mechanical Behavior of Biomedical Materials* 167 (2025), 106982, DOI 10.1016/j.jmbbm.2025.106982. Table 3, unconfined Zener model. Dataset: Mendeley Data V2, DOI 10.17632/xymm6fyfb4.2, CC BY 4.0. MATLAB fitting in the paper: R2023b, lsqcurvefit. This audit reads the published summary table, not the raw traces.

## Reproducible acceptance rule
For this engineering audit only: R² >= 0.90 and absolute relative error <=10% for each of E1, E2 and tau against the published five-hour means. This is an explicitly chosen screening threshold, not a clinical standard.

## Result
First passing interval: **240 minutes (4 hours)**. At 3 hours R²=0.94 and E1/E2 are within 10%, but tau error remains 16.77%. At 4 hours R²=0.96; E1 error=2.78%, E2 error=0%, tau error=7.11%. At 1 hour R²=0.40, so the one-hour fit is poor despite its E2 estimate being close to the five-hour value.

This sharpens B143: the 0.065 strain difference between two summary-parameter extrapolations is not itself an empirical prediction-error estimate. The one-hour fit has low reported goodness of fit; do not treat its five-hour extrapolation as validated.

## Scope and limitations
- Nine duration rows transcribed from the published aggregate table.
- No CSV/MAT data downloaded or fitted.
- Summary means conceal specimen-level covariance and uncertainty.
- The 20 paired specimens originate from only three bovine knees; knee-level holdout has very low cluster count.
- Applies only to this ex-vivo bovine unconfined Zener analysis, not confined biphasic cartilage, human in-vivo cartilage, or BodyFoundry validation.

## Run
Python 3 standard library only: `python 144_unconfined_duration_convergence.py`.
