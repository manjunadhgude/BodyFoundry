#!/usr/bin/env python3
"""B137: equilibrium-residual and energy-curvature audit of B135 n=2 modes.
Python 3.13, NumPy 2.3.5. Synthetic coefficients only; not tissue validation.
"""
import itertools, json
import numpy as np

PARS={"active_muscle":(.10,.02,5.,.3,4.,.05),
      "tendon_ligament":(.12,.05,10.,3.,5.,0.),
      "cartilage_solid":(.30,.12,15.,0.,1.,0.)}
STATES=[np.diag([1.12,1/np.sqrt(1.12),1/np.sqrt(1.12)]),
 np.diag([.94,1/np.sqrt(.94),1/np.sqrt(.94)]),
 np.array([[1.,.12,0.],[0.,1.,0.],[0.,0.,1.]]),
 np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]]),
 np.diag([1.03,.98,.97])]
def W(F,p):
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F; I=np.trace(D); II=.5*(I**2-np.trace(D@D)); l=np.linalg.norm(F[:,0])
 return m/2*(I/J**(2/3)-3)+n/2*(II/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(l-1,0)**2)+T*(l-1)
def P(F,p):
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F; I=np.trace(D); II=.5*(I**2-np.trace(D@D)); H=np.linalg.inv(F).T
 l=np.linalg.norm(F[:,0]); d=max(l-1,0)
 Q=m*J**(-2/3)*(F-I*H/3)+n*J**(-4/3)*(I*F-F@D-2*II*H/3)+K*np.log(J)*H
 Q[:,0]+=((k*d*np.exp(b*d*d)+T)/l)*F[:,0]
 return Q
def mesh(n):
 X=np.array(list(itertools.product(np.linspace(0,1,n+1),repeat=3))); N=n+1
 idx=lambda a:(a[0]*N+a[1])*N+a[2]; C=[]; eye=np.eye(3,dtype=int)
 for cell in itertools.product(range(n),repeat=3):
  a=np.array(cell)
  for perm in itertools.permutations(range(3)):
   b=a+eye[perm[0]]; c=b+eye[perm[1]]; C.append([idx(a),idx(b),idx(c),idx(a+1)])
 C=np.array(C); D=X[C[:,1:]]-X[C[:,0,None]]; V=np.abs(np.linalg.det(D))/6
 G=np.zeros((len(C),4,3)); G[:,1:]=np.linalg.inv(D).transpose(0,2,1); G[:,0]=-G[:,1:].sum(1)
 return X,C,V,G
def energy(u,X,C,V,G,p,F):
 xx=X@F.T+u.reshape(-1,3); Fs=np.einsum('eai,eaj->eij',xx[C],G)
 return float(np.sum(V*np.array([W(f,p) for f in Fs])))
def run():
 X,C,V,G=mesh(2); free=np.flatnonzero(np.repeat(X[:,0]>0,3)); rows=[]
 for name,p in PARS.items():
  for si,F in enumerate(STATES):
   H=np.empty((3,3,3,3)); dh=1e-6
   for i,j in itertools.product(range(3),repeat=2):
    e=np.zeros((3,3)); e[i,j]=dh
    H[:,:,i,j]=(P(F+e,p)-P(F-e,p))/(2*dh)
   Ke=np.einsum('ijkl,eaj,ebl,e->eaibk',H,G,G,V,optimize=True).reshape(-1,12,12)
   dof=(C[:,:,None]*3+np.arange(3)).reshape(-1,12)
   rr=np.broadcast_to(dof[:,:,None],Ke.shape).ravel(); cc=np.broadcast_to(dof[:,None,:],Ke.shape).ravel()
   Kglob=np.zeros((X.size,X.size)); np.add.at(Kglob,(rr,cc),Ke.ravel())
   Kglob=(Kglob+Kglob.T)/2; Kr=Kglob[np.ix_(free,free)]
   ev,U=np.linalg.eigh(Kr)
   if ev[0]>=-1e-8: continue
   # Internal force residual on the free DOFs at the affine configuration.
   force=np.zeros_like(X)
   for ei,conn in enumerate(C): force[conn]+=V[ei]*(G[ei]@P(F,p).T)
   rnorm=float(np.linalg.norm(force.reshape(-1)[free]))
   v=U[:,0]; full=np.zeros(X.size); full[free]=v
   scale=max(float(np.max(np.abs(full))),1e-14); d=full/scale
   e0=energy(np.zeros(X.size),X,C,V,G,p,F); curvs=[]
   for h in [2e-2,1e-2,5e-3,2e-3,1e-3,5e-4]:
    ep=energy(h*d,X,C,V,G,p,F); em=energy(-h*d,X,C,V,G,p,F)
    curvs.append(float((ep-2*e0+em)/h**2))
   ray=float(ev[0]/scale**2)
   rows.append({"material":name,"state_index_zero_based":si,"min_free_tangent_eigenvalue":float(ev[0]),
    "free_internal_force_residual_l2":rnorm,"mode_curvature_by_energy_second_difference":curvs,
    "rayleigh_curvature_same_mode_normalization":ray,"abs_error_at_h_5e-4":abs(curvs[-1]-ray)})
 return {"environment":"Python 3.13; NumPy 2.3.5","mesh":"B135 n=2, 48 tetrahedra, x=0 plane fixed, remaining DOFs free",
  "method":"B135 constitutive law and stress-tangent assembly; internal force residual from assembled P*gradN; direct central second difference of total mesh energy along each minimum-eigenvalue mode",
  "cases":rows,"interpretation":"Negative curvature at a nonstationary affine state is not by itself an equilibrium-stability result. The nonzero free residual demonstrates the tested state is not a force-balanced equilibrium under the stated displacement-only boundary condition."}
if __name__=="__main__":
 out=run(); print(json.dumps(out,indent=2))
 assert len(out["cases"])==4
 assert all(x["free_internal_force_residual_l2"]>1e-6 for x in out["cases"])
 assert all(x["mode_curvature_by_energy_second_difference"][-1]<0 for x in out["cases"])
 assert max(x["abs_error_at_h_5e-4"] for x in out["cases"])<1e-4
