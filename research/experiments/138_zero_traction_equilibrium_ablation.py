#!/usr/bin/env python3
"""B138 controlled zero-traction relaxation ablation; Python 3.13 / NumPy 2.3.
Synthetic B003 laws only. This is NOT the original B003 dead-traction solve.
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
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F
 I=np.trace(D); II=.5*(I**2-np.trace(D@D)); l=np.linalg.norm(F[:,0])
 return (m/2*(I/J**(2/3)-3)+n/2*(II/J**(4/3)-3)+K/2*np.log(J)**2
         +k/(2*b)*np.expm1(b*max(l-1,0)**2)+T*(l-1))

def P(F,p):
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F
 I=np.trace(D); II=.5*(I**2-np.trace(D@D)); H=np.linalg.inv(F).T
 l=np.linalg.norm(F[:,0]); d=max(l-1,0)
 Q=(m*J**(-2/3)*(F-I*H/3)+n*J**(-4/3)*(I*F-F@D-2*II*H/3)
    +K*np.log(J)*H)
 Q[:,0]+=((k*d*np.exp(b*d*d)+T)/l)*F[:,0]
 return Q

def mesh():
 X=np.array(list(itertools.product([0.,1.],repeat=3)))
 idx=lambda a:(a[0]*2+a[1])*2+a[2]
 C=[]; eye=np.eye(3,dtype=int)
 for perm in itertools.permutations(range(3)):
  a=np.zeros(3,dtype=int); b=a+eye[perm[0]]; c=b+eye[perm[1]]
  C.append([idx(a),idx(b),idx(c),idx(a+1)])
 C=np.array(C); D=X[C[:,1:]]-X[C[:,0,None]]
 V=np.abs(np.linalg.det(D))/6
 G=np.zeros((len(C),4,3)); G[:,1:]=np.linalg.inv(D).transpose(0,2,1)
 G[:,0]=-G[:,1:].sum(1)
 return X,C,V,G

def energy(u,X,C,V,G,p,F):
 xx=X@F.T+u.reshape(-1,3); Fs=np.einsum('eai,eaj->eij',xx[C],G)
 return float(sum(V[e]*W(Fs[e],p) for e in range(len(C))))

def assemble(u,X,C,V,G,p,F):
 xx=X@F.T+u.reshape(-1,3); Fs=np.einsum('eai,eaj->eij',xx[C],G)
 R=np.zeros_like(X); Kg=np.zeros((X.size,X.size))
 for e,conn in enumerate(C):
  R[conn]+=V[e]*(G[e]@P(Fs[e],p).T)
  H=np.empty((3,3,3,3)); dh=1e-6
  for i,j in itertools.product(range(3),repeat=2):
   E=np.zeros((3,3)); E[i,j]=dh
   H[:,:,i,j]=(P(Fs[e]+E,p)-P(Fs[e]-E,p))/(2*dh)
  Ke=V[e]*np.einsum('ijkl,aj,bl->aibk',H,G[e],G[e]).reshape(12,12)
  dof=(conn[:,None]*3+np.arange(3)).ravel()
  Kg[np.ix_(dof,dof)]+=Ke
 return R.ravel(),(Kg+Kg.T)/2

def solve(p,F,X,C,V,G):
 fixed=np.flatnonzero(np.repeat(X[:,0]==0,3))
 free=np.setdiff1d(np.arange(X.size),fixed); u=np.zeros(X.size)
 r0=None
 for it in range(30):
  r,K=assemble(u,X,C,V,G,p,F); rf=r[free]; norm=float(np.linalg.norm(rf))
  if r0 is None: r0=norm
  if norm<1e-9:
   ev=np.linalg.eigvalsh(K[np.ix_(free,free)])
   return {"converged":True,"iterations":it,"initial_residual":r0,
           "final_residual":norm,"energy":energy(u,X,C,V,G,p,F),
           "min_free_tangent_eigenvalue":float(ev[0]),
           "max_free_tangent_eigenvalue":float(ev[-1])}
  try: d=np.linalg.solve(K[np.ix_(free,free)],-rf)
  except np.linalg.LinAlgError:
   return {"converged":False,"iterations":it,"initial_residual":r0,
           "final_residual":norm,"failure":"singular Newton matrix"}
  alpha=1.; accepted=False
  for _ in range(24):
   un=u.copy(); un[free]+=alpha*d
   rn,_=assemble(un,X,C,V,G,p,F)
   if np.linalg.norm(rn[free])<norm*(1-1e-4*alpha):
    u=un; accepted=True; break
   alpha*=.5
  if not accepted:
   return {"converged":False,"iterations":it,"initial_residual":r0,
           "final_residual":norm,"failure":"residual line search exhausted"}
 return {"converged":False,"iterations":30,"initial_residual":r0,
         "final_residual":float(np.linalg.norm(assemble(u,X,C,V,G,p,F)[0][free])),
         "failure":"iteration limit"}

def run():
 X,C,V,G=mesh(); rows=[]
 for name,p in PARS.items():
  for si,F in enumerate(STATES):
   row={"material":name,"state_index_zero_based":si}
   row.update(solve(p,F,X,C,V,G)); rows.append(row)
 return {"environment":"Python 3.13; NumPy 2.3.5",
  "mesh":"single unit cube, six tetrahedra, affine initial placement",
  "boundary":"x=0 face displacement fixed; remaining DOFs relax under zero applied traction",
  "method":"damped Newton; central finite-difference first-Piola tangent dh=1e-6; residual-decrease backtracking",
  "cases":rows,
  "scope":"controlled zero-traction ablation, not reproduction of B003 dead-traction load or multi-element mesh"}

if __name__=="__main__":
 out=run(); print(json.dumps(out,indent=2))
 assert len(out["cases"])==15
 assert all(x["converged"] for x in out["cases"])
 assert max(x["final_residual"] for x in out["cases"])<1e-9
 assert min(x["min_free_tangent_eigenvalue"] for x in out["cases"])>0
