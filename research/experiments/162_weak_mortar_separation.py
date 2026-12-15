#!/usr/bin/env python3
"""B162 weak-gap mortar-moment prototype with exact continuous-gap cuts.
Synthetic reduced-order diagnostic; not a production FE or biological model.
"""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

def exact_min(u,x,R,delta):
    best=(float("inf"),None,None)
    for e in range(len(x)-1):
        xa,xb=x[e:e+2]; m=(u[e+1]-u[e])/(xb-xa)
        r=float(np.clip(-m*R/np.sqrt(1+m*m),xa,xb)); s=(r-xa)/(xb-xa)
        g=(1-s)*u[e]+s*u[e+1]-(delta-R+np.sqrt(R*R-r*r))
        if g<best[0]: best=(float(g),e,r)
    return best

def problem(q,nseg=16,R=100.,delta=.01):
    n=nseg+1; x=np.linspace(-2.,2.,n); K=np.zeros((n,n))
    for e in range(nseg):
        k=20*nseg; K[e,e]+=k; K[e+1,e+1]+=k
        K[e,e+1]-=k; K[e+1,e]-=k
    K+=2*np.eye(n); f=.01*np.ones(n); z,w=leggauss(q); C=[]; d=[]
    for e in range(nseg):
        xa,xb=x[e:e+2]; L=xb-xa
        for a in range(2):
            row=np.zeros(n); rhs=0.
            for zz,ww in zip(z,w):
                s=(zz+1)/2; wt=ww*L/2; N=np.array([1-s,s])
                r=xa+L*s; h=delta-R+np.sqrt(R*R-r*r)
                row[e:e+2]+=wt*N[a]*N; rhs+=wt*N[a]*h
            C.append(row); d.append(rhs)
    return x,K,f,np.asarray(C),np.asarray(d)

def qp(K,f,C,d):
    active=[]
    for it in range(1,2001):
        if active:
            CA=C[active]; S=np.block([[K,-CA.T],[CA,np.zeros((len(active),len(active))) ]])
            sol=np.linalg.solve(S,np.r_[f,d[active]]); u,lam=sol[:len(f)],sol[len(f):]
            if lam.min() < -1e-10: active.pop(int(np.argmin(lam))); continue
        else: u=np.linalg.solve(K,f); lam=np.empty(0)
        gaps=C@u-d; j=int(np.argmin(gaps))
        if gaps[j]>=-1e-10: return u,lam,active,it,gaps
        if j in active: raise RuntimeError("active-set stalled")
        active.append(j)
    raise RuntimeError("active-set iteration limit")

def run(q,enrich):
    x,K,f,C,d=problem(q); cuts=[]
    for outer in range(100 if enrich else 1):
        u,lam,active,it,gaps=qp(K,f,C,d); gm,e,r=exact_min(u,x,100.,.01)
        if not enrich or gm>=-1e-10: break
        s=(r-x[e])/(x[e+1]-x[e]); row=np.zeros(len(u)); row[e]=1-s; row[e+1]=s
        if any(ee==e and abs(rr-r)<1e-10 for ee,rr in cuts): raise RuntimeError("duplicate cut")
        C=np.vstack((C,row)); d=np.r_[d,.01-100.+np.sqrt(100.**2-r*r)]; cuts.append((e,r))
    else: raise RuntimeError("separation loop limit")
    stat=np.linalg.norm(K@u-f-(C[active].T@lam if active else 0.),np.inf)
    comp=np.max(np.abs(lam*gaps[active])) if active else 0.
    return {"q":q,"mode":"weak moments + exact-gap cuts" if enrich else "weak moments only",
      "active":len(active),"cuts":len(cuts),"iterations":it,"min_weak_gap":float(gaps.min()),
      "min_multiplier":float(lam.min()) if len(lam) else 0.,"stationarity_inf":float(stat),
      "complementarity_inf":float(comp),"exact_continuous_min_gap":float(gm),
      "worst_segment":e,"worst_r_mm":float(r),"total_multiplier_reaction":float(lam.sum())}

def main():
    weak=[run(q,False) for q in (2,3,4,8)]
    cut=[run(q,True) for q in (2,3,4,8)]
    checks={"weak_moments_fail_continuous_feasibility":all(r["exact_continuous_min_gap"] < -1e-8 for r in weak),
      "cuts_restore_continuous_feasibility":all(r["exact_continuous_min_gap"] >= -1e-10 for r in cut),
      "stationarity":all(r["stationarity_inf"]<1e-10 for r in cut),
      "dual_feasibility":all(r["min_multiplier"]>=-1e-10 for r in cut),
      "complementarity":all(r["complementarity_inf"]<1e-10 for r in cut)}
    assert all(checks.values()),checks
    return {"experiment":"B162 weak-gap mortar-moment prototype with exact continuous-gap separation cuts",
      "model":"1D elastic-foundation chain; piecewise-linear trace; circular sagitta; element-local P1 multiplier moments plus pointwise cuts at exact segment minima",
      "dependencies":{"python":"3.x","numpy":np.__version__},
      "parameters":{"segments":16,"domain_mm":[-2,2],"R_mm":100.,"indentation_mm":.01,"foundation_diagonal":2.,"edge_stiffness":320.,"nodal_load":.01},
      "weak_only":weak,"separation_enriched":cut,"checks":checks,
      "scope":"Synthetic reduced-order diagnostic. Weak moments alone do not guarantee pointwise gap positivity. Enriched formulation is a hybrid cutting-plane prototype, not a production mortar FE implementation, not Hertz validation and not biological evidence."}
if __name__=="__main__": print(json.dumps(main(),indent=2,allow_nan=False))
