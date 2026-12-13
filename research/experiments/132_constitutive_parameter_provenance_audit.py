#!/usr/bin/env python3
"""Audit whether B003 synthetic FE coefficients can be compared with human tendon means.

Source inspected: research/v21-candidate/research/experiments/batch_003_120.py
Human comparator: Blaker et al. 2026, DOI 10.1177/23259671261425673.
This script intentionally refuses dimensional comparison when coefficient units
and calibration provenance are absent. Standard library only.
"""
import json

# Exact tuples transcribed from B003's params dictionary:
# (mu, nu, K, k, b, T), for its synthetic energy function.
families = {
    "active_muscle": (0.10, 0.02, 5.0, 0.3, 4.0, 0.05),
    "tendon_ligament": (0.12, 0.05, 10.0, 3.0, 5.0, 0.0),
    "cartilage_solid": (0.30, 0.12, 15.0, 0.0, 1.0, 0.0),
}
parameter_names = ("mu", "nu", "K", "k", "b", "T")
human_tendon_modulus_mpa = {
    "shoulder": 623.45, "elbow": 629.59, "wrist": 698.32,
    "fingers": 723.52, "thumb": 798.88,
}
# B003 labels these coefficients synthetic and supplies no unit declaration,
# specimen calibration, or fitted-data provenance for this dictionary.
metadata = {
    "coefficient_units_declared": False,
    "human_data_calibration_declared": False,
    "parameter_names_have_physical_units_in_source": False,
    "source_classification": "synthetic coefficients",
}
assert all(len(v) == len(parameter_names) for v in families.values())
assert all(all(x >= 0 for x in v) for v in families.values())
assert len(human_tendon_modulus_mpa) == 5
assert min(human_tendon_modulus_mpa.values()) == 623.45
assert max(human_tendon_modulus_mpa.values()) == 798.88
assert metadata["coefficient_units_declared"] is False
assert metadata["human_data_calibration_declared"] is False
assert metadata["parameter_names_have_physical_units_in_source"] is False
result = {
    "audit": "B003 coefficient provenance and dimensional-comparability gate",
    "source": "research/v21-candidate/research/experiments/batch_003_120.py",
    "source_parameter_order": parameter_names,
    "synthetic_coefficients": {k: dict(zip(parameter_names, v)) for k, v in families.items()},
    "published_human_tendon_modulus_mpa": human_tendon_modulus_mpa,
    "human_modulus_range_mpa": [
        min(human_tendon_modulus_mpa.values()), max(human_tendon_modulus_mpa.values())
    ],
    "metadata_audit": metadata,
    "dimensional_comparison": "NOT PERMITTED: B003 coefficients have no declared physical units or empirical calibration provenance.",
    "conclusion": "No claim that the synthetic tendon_ligament tuple is too soft, too stiff, or calibrated against human tendon. The six coefficients are parameters of a synthetic energy function, not a directly comparable Young's modulus table.",
    "v20_status": "Source ZIP is a release asset; V20 main-branch tree inspected in this run contains README.md only. No V20 material table could be audited without acquiring the ZIP.",
}
print(json.dumps(result, indent=2))
