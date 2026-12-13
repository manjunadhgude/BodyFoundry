#!/usr/bin/env python3
"""Independent reproduction of B003's 27 synthetic 1-D Biot checks.
Requires Python 3.11, NumPy 2.3.5, SciPy 1.17.0. Not tissue validation.
"""
import json, numpy as np, scipy
from scipy.linalg import lu_factor, lu_solve
SETS=[(1.,1.,.02,.02,1),(2.,.8,.1,.01,2),(.6,.9,0.,.05,3)]
def run(i,n,steps):
 M,a,S,k,mode=SETS[i]; h=1/n; nu=2*n+1; np_=n+1
 U=np.zeros((nu,nu)); B=np.zeros((nu,np_)); Mp=np.zeros((np_,np_)); Kp=Mp.copy()
 for e in range(n):
  u=np.arange(2*e,2*e+3); p=np.arange(e,e+2)
  for q,w in zip(*np.polynomial.legendre.leggauss(3)):
   du=np.array([q-.5,-2*q,q+.5])*2/h; N=np.array([(1-q)/2,(1+q)/2]); dp=np.array([-1,1])/h; W=w*h/2
   U[np.ix_(u,u)]+=W*M*np.outer(du,du); B[np.ix_(u,p)]+=W*a*np.outer(du,N)
   Mp[np.ix_(p,p)]+=W*S*np.outer(N,N); Kp[np.ix_(p,p)]+=W*k*np.outer(dp,dp)
 uu=np.arange(1,nu); pp=np.arange(1,np_-1); C=S+a*a/M; freq=mode*np.pi
 T=C/(k*freq**2); dt=T/steps
 A=np.block([[U[np.ix_(uu,uu)],-B[np.ix_(uu,pp)]],[B.T[np.ix_(pp,uu)],(Mp+dt*Kp)[np.ix_(pp,pp)]]])
 fac=lu_factor(A); xp=np.linspace(0,1,np_); xu=np.linspace(0,1,nu)
 p=np.sin(freq*xp); p[[0,-1]]=0.; u=np.zeros(nu)
 u[uu]=np.linalg.solve(U[np.ix_(uu,uu)],B[uu]@p)
 bal=mom=fluid=diss=incmax=flux=0.; energy=lambda x,y:float(.5*x@U@x+.5*y@Mp@y)
 last=energy(u,p)
 for _ in range(steps):
  z=B.T@u+Mp@p; s=lu_solve(fac,np.r_[np.zeros(len(uu)),z[pp]])
  un=np.zeros_like(u); pn=np.zeros_like(p); un[uu]=s[:len(uu)]; pn[pp]=s[len(uu):]
  zn=B.T@un+Mp@pn; rr=zn-z+dt*Kp@pn
  flux-=float(rr[[0,-1]].sum()); bal=max(bal,abs(float((zn-z).sum())+float(rr[[0,-1]].sum())))
  mom=max(mom,float(np.max(abs((U@un-B@pn)[uu])))); fluid=max(fluid,float(np.max(abs(rr[pp]))))
  en=energy(un,pn); inc=energy(un-u,pn-p); diss=max(diss,abs(en-last+dt*float(pn@Kp@pn)+inc)); incmax=max(incmax,en-last)
  u,p,last=un,pn,en
 ep=float(np.linalg.norm(p-np.sin(freq*xp)*np.exp(-1))/np.linalg.norm(np.sin(freq*xp)))
 eu_ref=a/M/freq*(1-np.cos(freq*xu))*np.exp(-1)
 eu=float(np.linalg.norm(u-eu_ref)/np.linalg.norm(eu_ref))
 exactflux=C*(1-np.cos(freq))/freq*(1-np.exp(-1))
 return dict(set=i,mesh=n,steps=steps,pressure_l2=ep,displacement_l2=eu,
  tolerance=2*(freq*h)**2+2/steps,mass_balance=bal,momentum=mom,fluid=fluid,
  BE_energy_identity=diss,max_energy_increase=incmax,outflow_error=abs(flux-exactflux))
def main():
 rows=[run(i,n,t) for i in range(3) for n in (8,16,32) for t in (10,40,160)]
 assert len(rows)==27
 assert max(r["mass_balance"] for r in rows)<1e-10
 assert max(r["momentum"] for r in rows)<1e-10
 assert max(r["fluid"] for r in rows)<1e-10
 assert max(r["BE_energy_identity"] for r in rows)<1e-10
 out={"environment":{"python":"3.11","numpy":np.__version__,"scipy":scipy.__version__},
      "classification":"synthetic numerical verification only","cases":rows}
 print(json.dumps(out,indent=2))
if __name__=="__main__": main()
