#!/usr/bin/env python3
"""B158 independent rerun and geometry-sensitivity audit of B157."""
import json
import numpy as np

def moments(q, R, delta, frac, u0, u1):
    a=np.sqrt(2*R*delta-delta**2)
    r0,r1=frac*a,a
    x,w=np.polynomial.legendre.leggauss(q)
    r=(r0+r1)/2+(r1-r0)*x/2
    w=w*(r1-r0)/2
    s=(r-r0)/(r1-r0)
    u=u0+(u1-u0)*s
    g=u-delta+R-np.sqrt(R*R-r*r)
    return np.array([np.sum(w*(1-s)*g),np.sum(w*s*g)])

def main():
    base=[(100.,.01,0.,0.,0.),(100.,.01,.35,2e-4,-1e-4),(100.,.01,0.,-3e-4,1.5e-4)]
    base_rows=[]
    for i,(R,d,f,u0,u1) in enumerate(base,1):
        ref=moments(128,R,d,f,u0,u1)
        errs={str(q):float(np.max(np.abs(moments(q,R,d,f,u0,u1)-ref))) for q in (1,2,3,4,6,8,12,16)}
        base_rows.append({"case":i,"errors_mm2":errs})
    grid=[]
    for R in (25.,100.,500.):
        for d in (1e-3,1e-2):
            for frac in (0.,.4):
                e=float(np.max(np.abs(moments(3,R,d,frac,2e-4,-1e-4)-moments(512,R,d,frac,2e-4,-1e-4))))
                grid.append({"R_mm":R,"indentation_mm":d,"segment_start_fraction":frac,"q3_vs_q512_max_error_mm2":e})
    max2=max(x["errors_mm2"]["2"] for x in base_rows)
    max3=max(x["errors_mm2"]["3"] for x in base_rows)
    maxgrid=max(x["q3_vs_q512_max_error_mm2"] for x in grid)
    checks={
      "three_point_base_below_1e-12":max3<1e-12,
      "two_point_base_above_1e-9":max2>1e-9,
      "three_point_geometry_grid_below_1e-12":maxgrid<1e-12,
      "all_higher_orders_base_below_1e-12":all(x["errors_mm2"][str(q)]<1e-12 for x in base_rows for q in (4,6,8,12,16)),
      "12_geometry_cases":len(grid)==12}
    assert all(checks.values()),checks
    out={"experiment":"B158 independent B157 rerun and spherical-geometry sensitivity",
         "software":{"python":"3.13-compatible","numpy":"2.3.5"},
         "base_cases":base_rows,"geometry_sensitivity":grid,
         "summary":{"max_q2_base_error_mm2":max2,"max_q3_base_error_mm2":max3,"max_q3_vs_q512_grid_error_mm2":maxgrid},
         "checks":checks,
         "limitations":"Manufactured quadrature verification only. Does not implement mortar KKT contact, solve tissue mechanics, or validate biological data. q512 is a numerical reference, not an analytic integral."}
    print(json.dumps(out,indent=2,allow_nan=False))
if __name__=="__main__": main()
