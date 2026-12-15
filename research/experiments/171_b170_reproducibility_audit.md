# B171 — B170 regression artifact audit

Date: 2026-12-16 (Asia/Kolkata)

## Scope
Re-read the live research ledger and fetched the exact committed B170 script and report from `research/biomechanics-validation`. This is a static reproducibility/interpretation audit; no new solver execution or biological experiment is claimed.

## Verified artifacts
- B170 script blob: `d735d8fc1f1f31e5daecf48fe1b85c19026d38ee`
- B170 report blob: `9a37db60327a6136fee210e5b401c20c91b7b561`
- Ledger blob before this entry: `2794e510ba162e1bdc7214dc22e25a9d5e658128`

## Two reproducibility/reporting defects identified

1. **The bounded matrix is 16 cases, not a full 18-case 8/16-segment subset.** The script runs 8 and 16 segments, three indentations and three loads (18 combinations), but explicitly skips two 16-segment, 0.02-mm-indentation cases at loads 0.005 and 0.01. The report does disclose the omission. Future regression summaries must list the exact omitted IDs prominently and avoid describing this as a complete 8/16 mesh block.

2. **The field `max_continuous_gap_mm` is misnamed.** It computes `max(r["min_continuous_gap_mm"] for r in cases)`: the maximum, across cases, of each case's *minimum* gap. It is not the maximum gap over the boundary or domain. The report's prose says "maximum reported continuous gap", which could be mistaken for a spatial maximum. Rename it to `max_case_minimum_gap_mm` in a future schema version, preserving the old field only with an explicit deprecation note. The physically relevant penetration gate is `min_case_minimum_gap_mm` (most negative case minimum), not the maximum of minima.

## Reproducibility limitation
The script prints a JSON summary to stdout but does not save the per-case result JSON itself. The report links no machine-readable captured output. A fresh-checkout rerun therefore needs an explicit output path or CI artifact capture and a pinned environment/lock file. The committed source uses the adjacent B164 implementation via `runpy`, which is appropriate for same-checkout execution, but a standalone copied script will fail if that dependency is absent.

## Acceptance status
- B170's reported 16/16 bounded results are retained as historical reported results; this audit did not rerun them.
- Full 36-case matrix remains incomplete in the available 60-second execution window.
- Full KKT certification remains open; NNLS stationarity is diagnostic only.
- No raw tissue or measured human-motion dataset acquired; no independent rendered-animation review.
- No APK/source archive rebuild, production change, external contact or expenditure.

## Required correction for next executable run
Capture the exact stdout JSON as a committed result file; add case IDs and skipped-case registry; use unambiguous gap metric names; run from a clean checkout with pinned Python/NumPy/SciPy versions; and separately report full-matrix timeout rather than treating a bounded subset as the complete regression.
