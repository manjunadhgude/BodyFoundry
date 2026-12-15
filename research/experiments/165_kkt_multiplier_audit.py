#!/usr/bin/env python3
"""B165: independent KKT multiplier audit of B164's 36 synthetic cases."""
import json, sys
import numpy as np, scipy
from scipy.optimize import minimize, LinearConstraint, nnls
from numpy.polynomial.legendre import leggauss

def exact_min(u, x, R, delta):
    best=(float("inf"),None,None)
    for e in range(len(x)-1):
        xa,xb=x[e:e+2]; m=(u[e+1]-u[e])/(xb-xa)
        r=float(np.clip(-m*R/np.sqrt(1+m*m),xa,xb)); s=(r-xa)/(xb-xa)
        g=(1-s)*u[e]+s*u[e+1]-(delta-R+np.sqrt(R*R-r*r))
        if g<best[0]: best=(float(g),e,r)
    return best

def build(n,R,delta,load,q=4):
    x=np.linspace(-2.,2.,n+1); K=np.zeros((n+1,n+1))
    for e in range(n):
        k=20*n; K[e,e]+=k; K[e+1,e+1]+=k; K[e,e+1]-=k; K[e+1,e]-=k
    K+=2*np.eye(n+1); f=load*np.ones(n+1); z,w=leggauss(q); C=[]; d=[]
    for e in range(n):
        xa,xb=x[e:e+2]; L=xb-xa
        for a in range(2):
            row=np.zeros(n+1); rhs=0.
            for zz,ww in zip(z,w):
                s=(zz+1)/2; wt=ww*L/2; N=np.array([1-s,s]); r=xa+L*s
                h=delta-100+np.sqrt(10000-r*r)
                row[e:e+2]+=wt*N[a]*N; rhs+=wt*N[a]*h
            C.append(row); d.append(rhs)
    return x,K,f,np.asarray(C),np.asarray(d)

def solve_qp(K,f,C,d):
    u0=np.linalg.solve(K,f)
    res=minimize(lambda u:.5*u@K@u-f@u,u0,jac=lambda u:K@u-f,
        constraints=[LinearConstraint(C,d,np.inf)],method="SLSQP",
        options={"maxiter":5000,"ftol":1e-13})
    if not res.success: raise RuntimeError("SLSQP: "+str(res.message))
    return res.x,res

def run(n,delta,load):
    x,K,f,C,d=build(n,100.,delta,load); cuts=[]; iterations=0
    for outer in range(200):
        u,res=solve_qp(K,f,C,d); iterations+=res.nit
        gm,e,r=exact_min(u,x,100.,delta)
        if gm>=-1e-10: break
        if any(ee==e and abs(rr-r)<1e-11 for ee,rr in cuts):
            raise RuntimeError("duplicate separation cut")
        s=(r-x[e])/(x[e+1]-x[e]); row=np.zeros(len(u))
        row[e]=1-s; row[e+1]=s
        C=np.vstack((C,row)); d=np.r_[d,delta-100+np.sqrt(10000-r*r)]
        cuts.append((e,r))
    else: raise RuntimeError("separation loop limit")
    gaps=C@u-d; grad=K@u-f
    sl=np.asarray(res.multipliers)
    active=np.where(gaps<=1e-7)[0]; recovered=np.zeros(len(d))
    if len(active): recovered[active]=nnls(C[active].T,grad,maxiter=100000)[0]
    return {
      "segments":n,"indentation_mm":delta,"load":load,"cuts":len(cuts),
      "iterations":iterations,"min_continuous_gap_mm":float(gm),
      "min_constraint_gap_mm":float(gaps.min()),
      "slsqp_stationarity_inf":float(np.linalg.norm(grad-C.T@sl,np.inf)),
      "slsqp_min_multiplier":float(sl.min()),
      "slsqp_complementarity":float(np.max(np.abs(sl*gaps))),
      "nnls_active_count":int(len(active)),
      "nnls_stationarity_inf":float(np.linalg.norm(grad-C.T@recovered,np.inf)),
      "nnls_complementarity":float(np.max(np.abs(recovered*gaps))),
      "slsqp_total_multiplier":float(sl.sum()),
      "nnls_total_multiplier":float(recovered.sum())
    }

def main():
    rows=[]
    for n in (8,16,32,64):
      for delta in (.005,.01,.02):
        for load in (.005,.01,.02): rows.append(run(n,delta,load))
    out={"experiment":"B165 independent KKT multiplier audit of B164",
      "dependencies":{"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__},
      "cases":rows,"summary":{
        "completed":len(rows),
        "max_slsqp_stationarity_inf":max(r["slsqp_stationarity_inf"] for r in rows),
        "max_nnls_stationarity_inf":max(r["nnls_stationarity_inf"] for r in rows),
        "max_slsqp_complementarity":max(r["slsqp_complementarity"] for r in rows),
        "max_nnls_complementarity":max(r["nnls_complementarity"] for r in rows),
        "min_slsqp_multiplier":min(r["slsqp_min_multiplier"] for r in rows),
        "max_continuous_penetration_mm":max(max(0.,-r["min_continuous_gap_mm"]) for r in rows),
        "max_cuts":max(r["cuts"] for r in rows),
        "max_iterations":max(r["iterations"] for r in rows)},
      "acceptance":{"all_36_primal_solves":len(rows)==36,
        "continuous_gap_1e-10_mm":max(max(0.,-r["min_continuous_gap_mm"]) for r in rows)<=1e-10,
        "dual_nonnegative":min(r["slsqp_min_multiplier"] for r in rows)>=-1e-12,
        "complementarity_1e-10":max(r["slsqp_complementarity"] for r in rows)<=1e-10,
        "stationarity_1e-8":max(r["slsqp_stationarity_inf"] for r in rows)<=1e-8},
      "scope":"Synthetic reduced-order elastic-foundation optimization only; not continuum FE, Hertz validation, tissue measurement or clinical biomechanics."}
    print(json.dumps(out,indent=2,allow_nan=False))
if __name__=="__main__": main()
