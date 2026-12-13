#!/usr/bin/env python3
"""B135: assembled FE Hessian versus local acoustic scan.
Diagnostic reproduction of B003's affine_stability formulation.
Python 3.13, NumPy 2.3.5. Synthetic coefficients; not tissue validation.
"""
import itertools, json
import numpy as np

PARAMS = {
 "active_muscle": (.10,.02,5.,.3,4.,.05),
 "tendon_ligament": (.12,.05,10.,3.,5.,0.),
 "cartilage_solid": (.30,.12,15.,0.,1.,0.),
}
STATES = [
 np.diag([1.12,1/np.sqrt(1.12),1/np.sqrt(1.12)]),
 np.diag([.94,1/np.sqrt(.94),1/np.sqrt(.94)]),
 np.array([[1.,.12,0.],[0.,1.,0.],[0.,0.,1.]]),
 np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]]),
 np.diag([1.03,.98,.97]),
]
def energy(F,p):
 mu,nu,K,k,b,T=p; J=np.linalg.det(F)
 D=F.T@F; I1=np.trace(D); I2=.5*(I1**2-np.trace(D@D)); lam=np.linalg.norm(F[:,0])
 return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)
def material(F,p):
 mu,nu,K,k,b,T=p; J=np.linalg.det(F)
 D=F.transpose(0,2,1)@F; I1=np.trace(D,axis1=1,axis2=2); I2=.5*(I1**2-np.trace(D@D,axis1=1,axis2=2)); H=np.linalg.inv(F).transpose(0,2,1)
 a=lambda x:x[:,None,None]; lam=np.linalg.norm(F[:,:,0],axis=1); d=np.maximum(lam-1,0)
 E=.5*mu*(J**(-2/3)*I1-3)+.5*nu*(J**(-4/3)*I2-3)+.5*K*np.log(J)**2+k/(2*b)*np.expm1(b*d*d)+T*(lam-1)
 P=mu*a(J**(-2/3))*(F-a(I1)*H/3)+nu*a(J**(-4/3))*(a(I1)*F-F@D-2*a(I2)*H/3)+K*a(np.log(J))*H
 P[:,:,0]+=((k*d*np.exp(b*d*d)+T)/lam)[:,None]*F[:,:,0]
 return E,P,J
def mesh(n):
 X=np.array(list(itertools.product(np.linspace(0,1,n+1),repeat=3))); N=n+1
 idx=lambda a:(a[0]*N+a[1])*N+a[2]
 C=[]; eye=np.eye(3,dtype=int)
 for cell in itertools.product(range(n),repeat=3):
  a=np.array(cell)
  for perm in itertools.permutations(range(3)):
   b=a+eye[perm[0]]; c=b+eye[perm[1]]
   C.append([idx(a),idx(b),idx(c),idx(a+1)])
 C=np.array(C); D=X[C[:,1:]]-X[C[:,0,None]]; V=abs(np.linalg.det(D))/6
 G=np.zeros((len(C),4,3)); G[:,1:]=np.linalg.inv(D).transpose(0,2,1); G[:,0]=-G[:,1:].sum(1)
 dof=(C[:,:,None]*3+np.arange(3)).reshape(-1,12)
 return X,C,V,G,dof
def assemble(n,name,state):
 X,C,V,G,dof=mesh(n); p=PARAMS[name]; F=STATES[state][None,:,:]; H=np.empty((3,3,3,3))
 for k,l in itertools.product(range(3),repeat=2):
  e=np.zeros((3,3)); e[k,l]=1e-6
  H[:,:,k,l]=(material(F+e,p)[1][0]-material(F-e,p)[1][0])/2e-6
 ke=np.einsum('ijkl,eaj,ebl,e->eaibk',H,G,G,V,optimize=True).reshape(-1,12,12)
 rows=np.broadcast_to(dof[:,:,None],ke.shape).ravel(); cols=np.broadcast_to(dof[:,None,:],ke.shape).ravel()
 K=np.zeros((X.size,X.size)); np.add.at(K,(rows,cols),ke.ravel())
 free=np.flatnonzero(np.repeat(X[:,0]>0,3)); K=K[np.ix_(free,free)]
 return X,C,V,G,(K+K.T)/2
def sphere(n):
 i=np.arange(n); z=1-2*(i+.5)/n; phi=np.pi*(3-np.sqrt(5))*i
 return np.c_[np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z]
def local_acoustic_min(name,state,n_dir=2048):
 p=PARAMS[name]; F=STATES[state]; H=np.empty((3,3,3,3)); h=1e-6
 for k,l in itertools.product(range(3),repeat=2):
  e=np.zeros((3,3));e[k,l]=h
  H[:,:,k,l]=(material((F+e)[None,:,:],p)[1][0]-material((F-e)[None,:,:],p)[1][0])/(2*h)
 dirs=sphere(n_dir); best=(float("inf"),None)
 for d in dirs:
  Q=np.einsum('ijkl,j,l->ik',H,d,d); val=float(np.linalg.eigvalsh((Q+Q.T)/2)[0])
  if val<best[0]: best=(val,d.tolist())
 return best
def mode_curvature(n,name,state,K):
 X,C,V,G,dof=mesh(n); eig,U=np.linalg.eigh(K); v=U[:,0]
 free=np.flatnonzero(np.repeat(X[:,0]>0,3)); disp=np.zeros(X.size); disp[free]=v
 disp/=np.max(np.abs(disp)); x0=X@STATES[state].T; p=PARAMS[name]
 def total(eps):
  xx=x0+eps*disp.reshape(-1,3); Fs=np.einsum('eai,eaj->eij',xx[C],G)
  return float(sum(V[e]*energy(Fs[e],p) for e in range(len(C))))
 h=1e-3
 return float((total(h)-2*total(0.)+total(-h))/h**2)
def main():
 rows=[]
 for name in PARAMS:
  for state in range(5):
   local, direction=local_acoustic_min(name,state)
   for n in (2,3,4,5):
    X,C,V,G,K=assemble(n,name,state); ev=np.linalg.eigvalsh(K)
    rows.append({"family":name,"state_index":state,"mesh_n":n,"free_dofs":len(ev),
      "min_assembled_eigenvalue":float(ev[0]),"negative_eigenvalues":int(np.sum(ev < -1e-8)),
      "local_acoustic_min_2048":local,"local_min_direction":direction,
      "global_mode_energy_curvature_n2_only":mode_curvature(n,name,state,K) if n==2 and ev[0]<-1e-8 else None,
      "major_symmetry_max_abs":float(np.max(np.abs(K-K.T)))})
 assert len(rows)==60
 neg=[r for r in rows if r["negative_eigenvalues"]]
 out={"method":"B003 affine_stability assembly reproduced; central difference dP/dF at h=1e-6; local acoustic min over 2048 Fibonacci-sphere directions; meshes n=2,3,4,5",
  "environment":"Python 3.13; NumPy 2.3.5","case_count":len(rows),"negative_case_count":len(neg),
  "negative_cases":neg,"all_rows":rows,
  "limitations":["synthetic coefficients with no physical units","affine homogeneous deformation only; no contact or empirical data",
   "positive sampled acoustic tensor is not a proof of global quasiconvexity or FE coercivity",
   "global eigenvalue depends on mesh, constraints and assembly; results diagnose this discretized patch, not a living tissue"]}
 assert sum(r["negative_eigenvalues"] for r in rows)>0
 return out
if __name__=="__main__": print(json.dumps(main(),indent=2))
