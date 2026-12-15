#!/usr/bin/env python3
"""B157 exact circular-obstacle weak-gap quadrature audit; NumPy 2.3.5."""
import json
import numpy as np
R, delta = 100.0, 0.01
a = float(np.sqrt(2*R*delta-delta**2))
CASES=[(0.0,a,0.0,0.0),(0.35*a,a,2e-4,-1e-4),(0.0,0.8*a,-3e-4,1.5e-4)]
def moments(q,c):
 r0,r1,u0,u1=c
 x,w=np.polynomial.legendre.leggauss(q)
 r=(r0+r1)/2+(r1-r0)*x/2; w=w*(r1-r0)/2
 s=(r-r0)/(r1-r0); u=u0+(u1-u0)*s
 g=u-delta+R-np.sqrt(R*R-r*r)
 return np.array([np.sum(w*(1-s)*g),np.sum(w*s*g)])
def run():
 rows=[]
 for i,c in enumerate(CASES,1):
  ref=moments(128,c)
  errors={str(q):float(np.max(np.abs(moments(q,c)-ref))) for q in (1,2,3,4,6,8,12,16)}
  rows.append({"case":i,"edge_mm":[c[0],c[1]],"displacements_mm":[c[2],c[3]],"moment_errors_mm2":errors})
 m2=max(x["moment_errors_mm2"]["2"] for x in rows)
 m3=max(x["moment_errors_mm2"]["3"] for x in rows)
 checks={"three_point_error_below_1e_12_mm2":m3<1e-12,
 "two_point_error_exceeds_1e_9_mm2":m2>1e-9,
 "four_through_sixteen_agree_below_1e_12":all(x["moment_errors_mm2"][str(q)]<1e-12 for x in rows for q in (4,6,8,12,16)),
 "three_distinct_segments":len({tuple(x["edge_mm"]) for x in rows})==3}
 assert all(checks.values()),checks
 return {"experiment":"B157 exact circular-obstacle weak-gap quadrature audit",
 "parameters":{"sphere_radius_mm":R,"indentation_mm":delta,"exact_contact_half_width_mm":a,"reference_gauss_order":128,"orders_tested":[1,2,3,4,6,8,12,16]},
 "cases":rows,"checks":checks,"summary":{"max_two_point_error_mm2":m2,"max_three_point_error_mm2":m3},
 "limitations":"Manufactured integration test only. Circular sagitta is non-polynomial; order 128 is a numerical reference, not an analytic integral. No mortar KKT solver or biological validation."}
if __name__=="__main__": print(json.dumps(run(),indent=2,allow_nan=False))
