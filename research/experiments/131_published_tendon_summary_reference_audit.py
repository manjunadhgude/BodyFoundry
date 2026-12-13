#!/usr/bin/env python3
"""Reproducible arithmetic audit of published regional tendon summaries.

Source: Blaker et al. 2026, OJSM, DOI 10.1177/23259671261425673.
These are published group means, NOT raw specimen data or model validation.
Python standard library only.
"""
import json

regions = ["shoulder", "elbow", "wrist", "fingers", "thumb"]
elastic_modulus_mpa = [623.45, 629.59, 698.32, 723.52, 798.88]
uts_mpa = [32.83, 85.16, 88.37, 93.83, 97.22]
failure_strain_pct = [17.45, 19.41, 17.82, 17.82, 16.03]

assert len(regions) == len(elastic_modulus_mpa) == len(uts_mpa) == len(failure_strain_pct) == 5
assert all(x > 0 for x in elastic_modulus_mpa + uts_mpa + failure_strain_pct)

result = {
    "source_doi": "10.1177/23259671261425673",
    "source_units": {"elastic_modulus": "MPa", "UTS": "MPa", "failure_strain": "%"},
    "regional_means": [
        {"region": r, "elastic_modulus_mpa": e, "uts_mpa": u, "failure_strain_pct": f}
        for r, e, u, f in zip(regions, elastic_modulus_mpa, uts_mpa, failure_strain_pct)
    ],
    "derived_checks": {
        "elastic_modulus_max_min_ratio": max(elastic_modulus_mpa) / min(elastic_modulus_mpa),
        "elastic_modulus_range_mpa": max(elastic_modulus_mpa) - min(elastic_modulus_mpa),
        "uts_max_min_ratio": max(uts_mpa) / min(uts_mpa),
        "uts_range_mpa": max(uts_mpa) - min(uts_mpa),
    },
    "interpretation_limit": "Regional published means are descriptive reference targets only; they are not specimen-level distributions, confidence intervals, or independent validation data."
}
assert abs(result["derived_checks"]["elastic_modulus_max_min_ratio"] - 1.281385836875451) < 1e-12
assert abs(result["derived_checks"]["uts_max_min_ratio"] - 2.961315869631435) < 1e-12
print(json.dumps(result, indent=2))
