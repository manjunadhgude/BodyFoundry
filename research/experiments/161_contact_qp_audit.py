#!/usr/bin/env python3
"""B161 synthetic quadrature-point unilateral contact QP diagnostic; NOT mortar."""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

def solve_case(q, nseg=16, R=100.0, delta=0.01, max_iter=500):
    n=nseg+1; x=np.linspace(-2.0,2.0,n); K=np.zeros((n,n))
    for i in range(nseg):
        k=20.0*nseg
        K[i,i]+=k; K[i+1,i+1]+=k; K[i,i+1]-=k; K[i+1,i]-=k
    K+=2.0*np.eye(n); f=0.010*np.ones(n)
    z,w=leggauss(q); rows=[]; rhs=[]
    for e in range(nseg):
        xa,xb=x[e],x[e+1]
        for zz in z:
            s=(zz+1.0)/2.0; r=xa+(xb-xa)*s
            row=np.zeros(n); row[e]=1.0-s; row[e+1]=s
            rows.append(row); rhs.append(delta-R+np.sqrt(R*R-r*r))
    C=np.asarray(rows); d=np.asarray(rhs); active=[]
    for iteration in range(1,max_iter+1):
        if active:
            CA=C[active]
            saddle=np.block([[K,-CA.T],[CA,np.zeros((len(active),len(active))) ]])
            sol=np.linalg.solve(saddle,np.r_[f,d[active]])
            u=sol[:n]; lam=sol[n:]
            if lam.min() < -1e-10:
                active.pop(int(np.argmin(lam))); continue
        else:
            u=np.linalg.solve(K,f); lam=np.empty(0)
        gaps=C@u-d; j=int(np.argmin(gaps))
        if gaps[j]>=-1e-10: break
        if j in active: raise RuntimeError("active-set stalled on violated constraint")
        active.append(j)
    else: raise RuntimeError("active-set iteration limit")
    min_gap=float("inf"); worst=None
    for e in range(nseg):
        rs=np.linspace(x[e],x[e+1],10001); s=(rs-x[e])/(x[e+1]-x[e])
        gap=(1-s)*u[e]+s*u[e+1]-(delta-R+np.sqrt(R*R-rs*rs))
        j=int(np.argmin(gap))
        if gap[j]<min_gap: min_gap=float(gap[j]); worst={"segment":e,"r_mm":float(rs[j])}
    ag=C[active]@u-d[active] if active else np.empty(0)
    return {"quadrature_order":q,"segments":nseg,"constraints":len(d),"active_constraints":len(active),
      "iterations":iteration,"minimum_quadrature_gap_mm":float((C@u-d).min()),
      "minimum_dense_continuous_gap_mm":min_gap,"worst_location":worst,
      "minimum_active_multiplier":float(lam.min()) if len(lam) else 0.0,
      "stationarity_inf_norm":float(np.linalg.norm(K@u-f-(C[active].T@lam if active else 0.0),np.inf)),
      "complementarity_inf":float(np.max(np.abs(lam*ag))) if len(lam) else 0.0,
      "total_active_reaction":float(lam.sum())}

def main():
    rows=[]; failures=[]
    for q in (1,2,3,4,8,16):
        try: rows.append(solve_case(q))
        except Exception as exc: failures.append({"quadrature_order":q,"error":str(exc)})
    checks={"at_least_three_orders_solved":len(rows)>=3,
      "stationarity_below_1e-10":all(r["stationarity_inf_norm"]<1e-10 for r in rows),
      "active_multipliers_nonnegative":all(r["minimum_active_multiplier"]>=-1e-10 for r in rows),
      "quadrature_feasible_but_continuously_penetrating":any(r["minimum_quadrature_gap_mm"]>=-1e-10 and r["minimum_dense_continuous_gap_mm"] < -1e-8 for r in rows)}
    assert all(checks.values()),checks
    return {"experiment":"B161 synthetic quadrature-point unilateral contact QP",
      "model":"1D elastic-foundation chain; piecewise-linear boundary displacement; exact circular sagitta obstacle; Lagrange multipliers at Gauss points",
      "dependencies":{"python":"3.x","numpy":np.__version__},
      "parameters":{"segments":16,"domain_mm":[-2,2],"R_mm":100.0,"indentation_mm":0.01,"foundation_diagonal":2.0,"edge_stiffness":320.0,"nodal_load":0.010,"continuous_check_samples_per_segment":10001},
      "results":rows,"failures":failures,"checks":checks,
      "scope":"Synthetic diagnostic only. Constraints are imposed at quadrature points, not integrated mortar multiplier moments. Not Q4 continuum FE, not Hertz validation, no tissue/clinical inference."}
if __name__=="__main__": print(json.dumps(main(),indent=2,allow_nan=False))
