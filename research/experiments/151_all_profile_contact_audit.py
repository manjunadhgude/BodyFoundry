#!/usr/bin/env python3
"""Audit all 16 archived V21 synthetic Hertz profiles; no FE solver execution."""
import json, math, sys
if len(sys.argv)!=2: raise SystemExit("usage: python 151_all_profile_contact_audit.py benchmark_020_profiles.json")
with open(sys.argv[1],encoding="utf-8") as f: data=json.load(f)
assert len(data["profiles"])==16
E,nu,R,delta=1.0,.30,100.0,.01
ref=(4/3)*E/(1-nu**2)*math.sqrt(R)*delta**1.5
rows=[]
for i,p in enumerate(data["profiles"]):
 pts=p["points"]; assert p["case_index"]==i and len(pts)>=3
 assert all(len(x)==6 and all(math.isfinite(float(v)) for v in x if not isinstance(v,bool)) for x in pts)
 force=sum(float(x[5]) for x in pts)
 rmse=math.sqrt(sum((float(x[2])-float(x[3]))**2 for x in pts)/len(pts))
 gapmax=-math.inf
 for a,b in zip(pts,pts[1:]):
  for j in range(101):
   t=j/100; r=float(a[0])+t*(float(b[0])-float(a[0])); u=float(a[1])+t*(float(b[1])-float(a[1]))
   gapmax=max(gapmax,delta-r*r/(2*R)-u)
 rows.append({"case_index":i,"radial_points":len(pts),"n_inferred_from_profile":(len(pts)-1)//2,
 "reaction_N":force,"force_error_pct":abs(force-ref)/ref*100,
 "nodal_pressure_rmse_N_per_mm2":rmse,"max_positive_gap_mm":max(0,gapmax)})
out={"source_blob":"6a170623ef124ddc1a04a368ed904f72bafe8753","reference_force_N":ref,"rows":rows,
 "checks":{"sixteen_profiles":len(rows)==16,"finite":all(math.isfinite(r["force_error_pct"]) for r in rows),"positive_reactions":all(r["reaction_N"]>0 for r in rows)},
 "scope":"archived synthetic output post-processing only; no FE solver rerun, no verified UI-case mapping, no full-factorial causal inference, no tissue validation"}
assert all(out["checks"].values()); print(json.dumps(out,indent=2))
