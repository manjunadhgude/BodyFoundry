#!/usr/bin/env python3
"""Recompute between-node Hertz obstacle penetration from archived V21 profiles.

Research-only post-processing. This does not rerun the FE solver or validate tissue.
Usage: python audit_049.py benchmark_020_profiles.json [results.json]
"""
import json, math, sys
from pathlib import Path

src = Path(sys.argv[1])
dst = Path(sys.argv[2]) if len(sys.argv) > 2 else None
doc = json.loads(src.read_text())
assert len(doc["profiles"]) == 16
delta_mm, radius_mm, samples = 0.01, 100.0, 4001
contact_radius = math.sqrt(radius_mm * delta_mm)
rows = []
for profile in doc["profiles"]:
    pts = profile["points"]
    radii = [p[0] for p in pts]
    uz = [p[1] for p in pts]
    maximum, location = 0.0, 0.0
    j = 0
    for k in range(samples):
        x = 2.0 * contact_radius * k / (samples - 1)
        while j < len(radii) - 2 and radii[j + 1] < x:
            j += 1
        fraction = (x - radii[j]) / (radii[j + 1] - radii[j])
        interpolated_uz = uz[j] * (1.0 - fraction) + uz[j + 1] * fraction
        obstacle = delta_mm - x * x / (2.0 * radius_mm)
        penetration = max(0.0, obstacle - interpolated_uz)
        if penetration > maximum:
            maximum, location = penetration, x
    rows.append({
        "case_index": profile["case_index"],
        "max_between_node_penetration_mm": maximum,
        "location_mm": location,
        "surface_nodes": len(pts)
    })
assert [r["case_index"] for r in rows] == list(range(16))
refinement = [rows[i]["max_between_node_penetration_mm"] for i in range(4)]
assert all(refinement[i] > refinement[i + 1] for i in range(3))
assert abs(refinement[0] - 7.8125e-5) < 1e-12
assert abs(refinement[3] - 1.220625e-6) < 1e-12
result = {
    "classification": "independent profile post-processing; synthetic Hertz geometry; not biological validation",
    "source_profiles": str(src),
    "profiles": 16,
    "sampling_points_per_profile": samples,
    "indentation_mm": delta_mm,
    "indenter_radius_mm": radius_mm,
    "rows": rows,
    "refinement_sequence_mm": refinement,
    "all_16_profiles_processed": len(rows) == 16,
    "refinement_penetration_strictly_decreases": True
}
payload = json.dumps(result, indent=2) + "\n"
if dst:
    dst.write_text(payload)
print(payload, end="")
