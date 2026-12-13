#!/usr/bin/env python3
"""B118 geometry-only nodal-lift projection for archived V21 contact profiles.

Usage:
  python b118_nodal_lift_projection.py benchmark_020_profiles.json benchmark_020_results.json output.json

This is NOT an FE equilibrium solve. It computes a continuous-gap-feasible
piecewise-linear top-boundary displacement by monotonically lifting the two
endpoints of the currently worst violating interval. Force, stress, energy,
complementarity and solver convergence are intentionally not inferred.
"""
import json, math, pathlib, sys

def worst_gap(points, lifts, radius, indentation):
    best = 0.0
    where = None
    for i, (a, b) in enumerate(zip(points, points[1:])):
        r0, u0 = map(float, a[:2])
        r1, u1 = map(float, b[:2])
        if not r1 > r0:
            raise ValueError("radial coordinates must be strictly increasing")
        h = r1-r0
        slope = ((u1+lifts[i+1])-(u0+lifts[i]))/h
        for r in (r0, r1, -radius*slope):
            if r0 <= r <= r1:
                t=(r-r0)/h
                u=(1-t)*(u0+lifts[i])+t*(u1+lifts[i+1])
                gap=indentation-r*r/(2*radius)-u
                if gap > best:
                    best=gap
                    where={"interval":i,"radius_mm":r,"shape_weights":[1-t,t]}
    return best, where

def project(points, radius, indentation, tol=1e-12, max_iter=100000):
    lifts=[0.0]*len(points)
    initial,_=worst_gap(points,lifts,radius,indentation)
    for iteration in range(max_iter+1):
        gap,where=worst_gap(points,lifts,radius,indentation)
        if gap <= tol:
            return {"initial_gap_mm":initial,"final_gap_mm":gap,
                    "iterations":iteration,"max_node_lift_mm":max(lifts),
                    "sum_node_lift_mm":sum(lifts),"lifts_mm":lifts,
                    "worst_before_stop":where}
        if where is None:
            raise RuntimeError("positive gap reported without a violating interval")
        i=where["interval"]
        # A common lift of both endpoints shifts the whole linear segment up
        # by exactly gap. Neighbouring segments are rechecked on next iteration.
        lifts[i]+=gap
        lifts[i+1]+=gap
    raise RuntimeError("projection iteration limit exceeded")

def main():
    profiles=json.loads(pathlib.Path(sys.argv[1]).read_text())["profiles"]
    results=json.loads(pathlib.Path(sys.argv[2]).read_text())["hertz_cases"]
    if len(profiles)!=16 or len(results)!=16:
        raise AssertionError("expected exactly 16 archived cases")
    rows=[]
    for p,c in zip(profiles,results):
        if int(p["case_index"]) != len(rows):
            raise AssertionError("profile order/case index mismatch")
        out=project(p["points"],float(c["indenter_radius_mm"]),float(c["indentation_mm"]))
        out.update(case_index=int(p["case_index"]),node_count=len(p["points"]),
                   archived_force_relative_error=float(c["force_relative_error"]))
        if out["final_gap_mm"]>1e-12:
            raise AssertionError("continuous-gap tolerance failed")
        rows.append(out)
    report={"experiment":"B118","classification":"geometry-only post-processing; not FE equilibrium or biological validation",
            "case_count":len(rows),"all_cases_gap_feasible":all(x["final_gap_mm"]<=1e-12 for x in rows),
            "maximum_initial_gap_mm":max(x["initial_gap_mm"] for x in rows),
            "maximum_final_gap_mm":max(x["final_gap_mm"] for x in rows),
            "maximum_node_lift_mm":max(x["max_node_lift_mm"] for x in rows),
            "maximum_iterations":max(x["iterations"] for x in rows),"cases":rows,
            "limitations":["Greedy sequential projection is feasible, not proven globally minimal.",
            "No FE stiffness/re-equilibration; archived forces are unchanged and not post-correction forces.",
            "No force balance, energy, complementarity, active-set convergence or tissue validation."]}
    pathlib.Path(sys.argv[3]).write_text(json.dumps(report,indent=2)+"\n")
    print("B118",len(rows),"cases; feasible",sum(x["final_gap_mm"]<=1e-12 for x in rows),
          "max gap",report["maximum_initial_gap_mm"],"max lift",report["maximum_node_lift_mm"],
          "max iterations",report["maximum_iterations"])
if __name__=="__main__":
    main()
