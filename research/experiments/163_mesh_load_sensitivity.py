#!/usr/bin/env python3
"""B163 mesh/load sensitivity of B162 exact-gap cuts; synthetic 1-D model only."""
import json, sys
import numpy as np
from numpy.polynomial.legendre import leggauss

def exact_min(u,x,R,delta):
    best=(float('inf'),None,None)
    for e in range(len(x)-1):
        xa,xb=x[e:e+2]; m=(u[e+1]-u[e])/(xb-xa)
        r=float(np.clip(-m*R/np.sqrt(1+m*m),xa,xb)); s=(r-xa)/(xb-xa)
        g=(1-s)*u[e]+s*u[e+1]-(delta-R+np.sqrt(R*R-r*r))
        if g<best[0]: best=(float(g),e,r)
    return best

def build(nseg,R,delta,load,q=4):
    n=nseg+1; x=np.linspace(-2.,2.,n); K=np.zeros((n,n))
    for e in range(nseg):
        k=20*nseg; K[e,e]+=k; K[e+1,e+1]+=k; K[e,e+1]-=k; K[e+1,e]-=k
    K+=2*np.eye(n); f=load*np.ones(n); z,w=leggauss(q); C=[]; d=[]
    for e in range(nseg):
        xa,xb=x[e:e+2]; L=xb-xa
        for a in range(2):
            row=np.zeros(n); rhs=0.
            for zz,ww in zip(z,w):
                s=(zz+1)/2; wt=ww*L/2; N=np.array([1-s,s]); r=xa+L*s
                h=delta-R+np.sqrt(R*R-r*r); row[e:e+2]+=wt*N[a]*N; rhs+=wt*N[a]*h
            C.append(row); d.append(rhs)
    return x,K,f,np.asarray(C),np.asarray(d)

def qp(K,f,C,d):
    active=[]
    for it in range(1,4001):
        if active:
            CA=C[active]; S=np.block([[K,-CA.T],[CA,np.zeros((len(active),len(active))) ]])
            sol=np.linalg.solve(S,np.r_[f,d[active]]); u,lam=sol[:len(f)],sol[len(f):]
            if lam.min() < -1e-10: active.pop(int(np.argmin(lam))); continue
        else: u=np.linalg.solve(K,f); lam=np.empty(0)
        gaps=C@u-d; j=int(np.argmin(gaps))
        if gaps[j]>=-1e-10: return u,lam,active,it,gaps
        if j in active: raise RuntimeError('active-set stalled')
        active.append(j)
    raise RuntimeError('active-set iteration limit')

def run(nseg,delta,load,q=4):
    R=100.; x,K,f,C,d=build(nseg,R,delta,load,q); cuts=[]; total_qp=0
    for outer in range(200):
        u,lam,active,it,gaps=qp(K,f,C,d); total_qp+=it; gm,e,r=exact_min(u,x,R,delta)
        if gm>=-1e-10: break
        if any(ee==e and abs(rr-r)<1e-11 for ee,rr in cuts): raise RuntimeError('duplicate separation cut')
        s=(r-x[e])/(x[e+1]-x[e]); row=np.zeros(len(u)); row[e]=1-s; row[e+1]=s
        C=np.vstack((C,row)); d=np.r_[d,delta-R+np.sqrt(R*R-r*r)]; cuts.append((e,r))
    else: raise RuntimeError('separation loop limit')
    stat=np.linalg.norm(K@u-f-(C[active].T@lam if active else 0.),np.inf)
    comp=float(np.max(np.abs(lam*gaps[active]))) if active else 0.
    return {'segments':nseg,'delta_mm':delta,'load':load,'cuts':len(cuts),'qp_iterations_total':total_qp,
      'min_continuous_gap_mm':gm,'total_reaction':float(lam.sum()),'stationarity_inf':float(stat),
      'min_active_multiplier':float(lam.min()) if len(lam) else 0.,'complementarity_inf':comp}

def main():
    rows=[]; failures=[]
    for n in (8,16,32,64):
        for delta in (.005,.01,.02):
            for load in (.005,.01,.02):
                try: rows.append(run(n,delta,load))
                except Exception as exc: failures.append({'segments':n,'delta_mm':delta,'load':load,'error_type':type(exc).__name__,'error':str(exc)})
    checks={'all_36_cases_completed':len(rows)==36,'no_solver_failures':len(failures)==0,
      'continuous_gap_tolerance':all(r['min_continuous_gap_mm']>=-1.01e-10 for r in rows),
      'stationarity':all(r['stationarity_inf']<1e-9 for r in rows),
      'dual_feasibility':all(r['min_active_multiplier']>=-1e-10 for r in rows),
      'complementarity':all(r['complementarity_inf']<1e-9 for r in rows),
      'nonnegative_reaction':all(r['total_reaction']>=-1e-10 for r in rows)}
    return {'experiment':'B163 mesh/load sensitivity','dependencies':{'python':sys.version.split()[0],'numpy':np.__version__},
      'matrix':{'segments':[8,16,32,64],'indentations_mm':[.005,.01,.02],'uniform_nodal_loads':[.005,.01,.02]},
      'results':rows,'failures':failures,'checks':checks,
      'scope':'Synthetic reduced-order numerical verification only; not continuum FE, Hertz validation or biological evidence.'}
if __name__=='__main__': print(json.dumps(main(),indent=2,allow_nan=False))