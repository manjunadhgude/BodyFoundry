#!/usr/bin/env python3
"""B164: robust primal-QP fallback for B163 synthetic contact cases."""
import json,sys,numpy as np,scipy
from scipy.optimize import minimize,LinearConstraint,nnls
from numpy.polynomial.legendre import leggauss
def exact_min(u,x,R,delta):
 b=(float("inf"),None,None)
 for e in range(len(x)-1):
  xa,xb=x[e:e+2];m=(u[e+1]-u[e])/(xb-xa);r=float(np.clip(-m*R/np.sqrt(1+m*m),xa,xb));s=(r-xa)/(xb-xa)
  g=(1-s)*u[e]+s*u[e+1]-(delta-R+np.sqrt(R*R-r*r))
  if g<b[0]:b=(float(g),e,r)
 return b
def build(n,R,delta,load,q=4):
 x=np.linspace(-2.,2.,n+1);K=np.zeros((n+1,n+1))
 for e in range(n):
  k=20*n;K[e,e]+=k;K[e+1,e+1]+=k;K[e,e+1]-=k;K[e+1,e]-=k
 K+=2*np.eye(n+1);f=load*np.ones(n+1);z,w=leggauss(q);C=[];d=[]
 for e in range(n):
  xa,xb=x[e:e+2];L=xb-xa
  for a in range(2):
   row=np.zeros(n+1);rhs=0.
   for zz,ww in zip(z,w):
    s=(zz+1)/2;wt=ww*L/2;N=np.array([1-s,s]);r=xa+L*s;h=delta-100+np.sqrt(10000-r*r)
    row[e:e+2]+=wt*N[a]*N;rhs+=wt*N[a]*h
   C.append(row);d.append(rhs)
 return x,K,f,np.asarray(C),np.asarray(d)
def qp(K,f,C,d):
 u0=np.linalg.solve(K,f);res=minimize(lambda u:.5*u@K@u-f@u,u0,jac=lambda u:K@u-f,constraints=[LinearConstraint(C,d,np.inf)],method="SLSQP",options={"maxiter":5000,"ftol":1e-13})
 if not res.success:raise RuntimeError("SLSQP: "+str(res.message))
 return res.x,res
def run(n,delta,load):
 x,K,f,C,d=build(n,100.,delta,load);cuts=[];its=0
 for outer in range(200):
  u,res=qp(K,f,C,d);its+=res.nit;gm,e,r=exact_min(u,x,100.,delta)
  if gm>=-1e-10:break
  if any(ee==e and abs(rr-r)<1e-11 for ee,rr in cuts):raise RuntimeError("duplicate separation cut")
  s=(r-x[e])/(x[e+1]-x[e]);row=np.zeros(len(u));row[e]=1-s;row[e+1]=s
  C=np.vstack((C,row));d=np.r_[d,delta-100+np.sqrt(10000-r*r)];cuts.append((e,r))
 else:raise RuntimeError("separation loop limit")
 gaps=C@u-d;act=np.where(gaps<1e-7)[0];lam=np.zeros(len(d))
 if len(act):lam[act]=nnls(C[act].T,K@u-f,maxiter=100000)[0]
 return {"segments":n,"indentation_mm":delta,"load":load,"cuts":len(cuts),"iterations":its,"outer_iterations":outer+1,"min_continuous_gap_mm":gm,"min_constraint_gap_mm":float(gaps.min()),"reaction":float(lam.sum()),"stationarity_NNLS_diagnostic":float(np.linalg.norm(K@u-f-C.T@lam,np.inf)),"complementarity_NNLS_diagnostic":float(np.max(np.abs(lam*gaps))),"success":bool(res.success)}
def main():
 rows=[];fails=[]
 for n in (8,16,32,64):
  for d in (.005,.01,.02):
   for load in (.005,.01,.02):
    try:rows.append(run(n,d,load))
    except Exception as e:fails.append({"segments":n,"indentation_mm":d,"load":load,"error":str(e)})
 return {"experiment":"B164 robust primal-QP fallback","dependencies":{"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__},"completed":len(rows),"failed":len(fails),"results":rows,"failures":fails,"scope":"Synthetic reduced-order verification only; NNLS multipliers are diagnostics, not certified KKT duals; not continuum FE, Hertz or biological validation."}
if __name__=="__main__":print(json.dumps(main(),indent=2,allow_nan=False))