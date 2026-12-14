#!/usr/bin/env python3
"""Post-process the four archived V21 Hertz mesh-refinement profiles.

Usage:
  python 149_hertz_mesh_refinement_audit.py benchmark_020_profiles.json
Uses only the Python standard library. This does not rerun the FE solver.
"""
import json, math, sys

if len(sys.argv) != 2:
    raise SystemExit("usage: 149_hertz_mesh_refinement_audit.py <profiles.json>")
with open(sys.argv[1], encoding="utf-8") as f:
    data = json.load(f)
assert data["columns"] == ["r_mm", "u_z_mm", "lumped_pressure_N_per_mm2",
                           "hertz_pressure_N_per_mm2", "contact", "reaction_N"]
profiles = data["profiles"]
assert len(profiles) >= 4
n_values = [4, 8, 16, 32]
E, nu, R, delta = 1.0, 0.30, 100.0, 0.01
reference = (4.0 / 3.0) * E / (1.0 - nu**2) * math.sqrt(R) * delta**1.5
rows = []
for i, n in enumerate(n_values):
    profile = profiles[i]
    assert profile["case_index"] == i
    pts = profile["points"]
    assert len(pts) == 2*n + 1
    assert all(len(p) == 6 and all(math.isfinite(float(v)) for v in p if not isinstance(v, bool)) for p in pts)
    reaction = sum(float(p[5]) for p in pts)
    err = abs(reaction-reference)/reference*100.0
    rows.append({"case_index": i, "n_per_contact_radius": n,
                 "radial_points": len(pts), "reaction_N": reaction,
                 "hertz_reference_N": reference, "relative_error_pct": err})
orders = [math.log(rows[i]["relative_error_pct"]/rows[i+1]["relative_error_pct"], 2)
          for i in range(3)]
x = [math.log(1.0/n) for n in n_values]
y = [math.log(r["relative_error_pct"]) for r in rows]
xm, ym = sum(x)/4, sum(y)/4
slope = sum((a-xm)*(b-ym) for a,b in zip(x,y))/sum((a-xm)**2 for a in x)
result = {
 "input": sys.argv[1],
 "source_profile_blob": "6a170623ef124ddc1a04a368ed904f72bafe8753",
 "method": "sum archived synthetic nodal reactions and compare with analytic Hertz half-space force",
 "rows": rows,
 "successive_apparent_slopes": orders,
 "least_squares_loglog_slope": slope,
 "coarse_to_fine_error_reduction_pct": 100.0*(1.0-rows[-1]["relative_error_pct"]/rows[0]["relative_error_pct"]),
 "checks": {"four_profiles": len(rows)==4, "positive_errors": all(r["relative_error_pct"]>0 for r in rows),
            "fine_error_below_coarse": rows[-1]["relative_error_pct"]<rows[0]["relative_error_pct"]},
 "limitation": "Descriptive post-processing only. No FE solver rerun, asymptotic order claim, measured tissue data, or physiological validation."
}
assert all(result["checks"].values())
print(json.dumps(result, indent=2))
