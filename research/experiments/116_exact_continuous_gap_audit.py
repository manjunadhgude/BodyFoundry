#!/usr/bin/env python3
"""Exact between-node gap audit for V21 benchmark_020 archived radial profiles.

Usage:
  python audit_116_contact_gap.py benchmark_020_profiles.json benchmark_020_results.json output.json

Only post-processes archived nodal profiles. It does not rerun the FE solver.
For piecewise-linear displacement and a parabolic obstacle, the maximum
penetration on each interval is found analytically (including the interior
stationary point), rather than approximated by a dense sampling grid.
"""
import json
import math
import pathlib
import sys

profiles = json.loads(pathlib.Path(sys.argv[1]).read_text())
results = json.loads(pathlib.Path(sys.argv[2]).read_text())
rows = []
for profile, case in zip(profiles["profiles"], results["hertz_cases"]):
    pts = profile["points"]
    radius = float(case["indenter_radius_mm"])
    delta = float(case["indentation_mm"])
    best = {"penetration_mm": 0.0, "radius_mm": None, "interval": None}
    for j, (p0, p1) in enumerate(zip(pts, pts[1:])):
        r0, u0 = float(p0[0]), float(p0[1])
        r1, u1 = float(p1[0]), float(p1[1])
        slope = (u1-u0)/(r1-r0)
        candidates = [r0, r1, -radius*slope]
        for r in candidates:
            if r < r0 or r > r1:
                continue
            u = u0 + slope*(r-r0)
            penetration = delta - r*r/(2*radius) - u
            if penetration > best["penetration_mm"]:
                best = {"penetration_mm": penetration,
                        "radius_mm": r, "interval": j}
    h = max(float(b[0])-float(a[0]) for a,b in zip(pts,pts[1:]))
    rows.append({
        "case_index": profile["case_index"],
        "n_per_contact_radius": case["n_per_contact_radius"],
        "extent_contact_radii": case["extent_contact_radii"],
        "nu": case["nu"],
        "formulation": case["formulation"],
        "initial_active_set": case["initial_active_set"],
        "max_interval_spacing_mm": h,
        "exact_max_penetration_mm": best["penetration_mm"],
        "max_penetration_radius_mm": best["radius_mm"],
        "max_penetration_interval": best["interval"],
        "stored_4001_sample_penetration_mm": case["sampled_between_node_penetration_mm"],
        "force_relative_error": case["force_relative_error"],
        "mesh_nodes": case["mesh_nodes"],
        "mesh_elements": case["mesh_elements"]
    })
    expected = h*h/(8*radius)
    # The central interval is the worst one in these archived profiles.
    assert math.isclose(best["penetration_mm"], expected, rel_tol=1e-9, abs_tol=1e-14), (profile["case_index"], best, expected)
assert len(rows) == 16
assert all(x["exact_max_penetration_mm"] > 0 for x in rows)
out = {
    "experiment": 116,
    "classification": "Exact analytic post-processing of stored synthetic FE radial profiles; not a solver rerun or biological validation.",
    "method": "For each piecewise-linear nodal displacement interval, maximize delta-r^2/(2R)-u_linear(r) at endpoints and stationary point r=-R*du/dr.",
    "cases": rows,
    "all_16_have_positive_between_node_penetration": True,
    "coarse_to_fine_case_0_to_3_penetration_ratio": rows[0]["exact_max_penetration_mm"]/rows[3]["exact_max_penetration_mm"],
    "interpretation": "For the central interval, both nodal displacements lie on the parabola; the FE surface chord lies below the curved obstacle by the geometric sagitta h^2/(8R). This explains the observed continuous-gap failure for the archived profile interpolation. It does not prove this is the only cause in the full 3D application or establish a biological contact model."
}
pathlib.Path(sys.argv[3]).write_text(json.dumps(out, indent=2)+"\\n")
print("cases:", len(rows))
print("positive continuous penetrations:", sum(x["exact_max_penetration_mm"] > 0 for x in rows))
print("coarse/fine ratio:", out["coarse_to_fine_case_0_to_3_penetration_ratio"])
print("maximum penetration (mm):", max(x["exact_max_penetration_mm"] for x in rows))
