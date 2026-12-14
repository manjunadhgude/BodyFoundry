#!/usr/bin/env python3
"""Audit the archived B001 compact case files; no model fitting is performed.

Usage:
  python 148_b001_archive_integrity_audit.py cases_001_030.json cases_031_060.json cases_061_090.json cases_091_120.json batch_001_120_results.json
"""
import json, sys
from collections import Counter, defaultdict

def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main(paths):
    if len(paths) != 5:
        raise SystemExit("expected four case JSON files and one summary JSON")
    chunks = [load(p) for p in paths[:4]]
    summary = load(paths[4])
    cases = [case for chunk in chunks for case in chunk]
    ids = [case["id"] for case in cases]
    status = Counter(case["status"] for case in cases)
    families = defaultdict(Counter)
    for case in cases:
        families[case["family"]][case["status"]] += 1
    cartilage = [c for c in cases if c["family"] == "cartilage_coupled_solid_fluid"]
    empirical_families = {"tendon_flexor", "tendon_extensor", "muscle_subject_holdout", "ligament_donor_holdout"}
    empirical = [c for c in cases if c["family"] in empirical_families]
    checks = {
        "120_records": len(cases) == 120,
        "120_unique_ids": len(set(ids)) == 120,
        "stable_B001_ids": all(__import__("re").fullmatch(r"B001-[0-9]{3}", x) for x in ids),
        "status_matches_summary": dict(status) == summary["status_counts"],
        "60_cartilage_cases": len(cartilage) == 60,
        "cartilage_all_numerical_pass": all(c["status"] == "pass" for c in cartilage),
        "59_empirical_cases": len(empirical) == 59,
        "empirical_not_mislabelled_pass": all(c["status"] == "evaluated" for c in empirical),
        "family_counts_sum": sum(sum(v.values()) for v in families.values()) == 120,
    }
    result = {
        "classification": "archive_integrity_and_summary_consistency_only",
        "model_rerun": False,
        "raw_source_rehashed": False,
        "checks": checks,
        "passed": sum(checks.values()),
        "total_checks": len(checks),
        "status_counts": dict(status),
        "family_status_counts": {k: dict(v) for k, v in families.items()},
        "cartilage": {
            "records": len(cartilage),
            "max_normalized_pressure_error": max(c["normalized_pressure_max_abs_error"] for c in cartilage),
            "max_normalized_mass_balance_residual": max(c["normalized_mass_balance_max_abs"] for c in cartilage),
        },
        "empirical": {
            "records": len(empirical),
            "families": sorted(empirical_families),
            "all_classified_evaluated_not_pass": all(c["status"] == "evaluated" for c in empirical),
        },
        "limitations": [
            "This validates the archived JSON record structure and internal counts, not the original solver or fitting code.",
            "Historical source fingerprints were not recomputed because raw workbooks/CSV files are absent.",
            "Empirical cases are retrospective and must not be called independent validation.",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    main(sys.argv[1:])
