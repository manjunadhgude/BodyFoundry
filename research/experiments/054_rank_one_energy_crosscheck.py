#!/usr/bin/env python3
"""B054 direct rank-one energy-curvature check; Python >=3.10, NumPy."""
import numpy as np
P=(.12,.05,10.,3.,5.,0.)
F=np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]])
n=np.array([-2.90351324e-6,-.273631468,-.961834611]); n/=np.linalg.norm(n)
def W(X):
 mu,nu,K,k,b,T=P; J=np.linalg.det(X)
 if J<=0: raise ValueError('non-positive det(F)')
 C=X.T@X; I1=np.trace(C); I2=.5*(I1**2-np.trace(C@C)); lam=np.linalg.norm(X[:,0])
 return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)
H=np.zeros((9,9)); h=1e-4
for i in range(9):
 for j in range(9):
  A=np.zeros((3,3)); B=np.zeros((3,3)); A.flat[i]=h; B.flat[j]=h
  H[i,j]=(W(F+A+B)-W(F+A-B)-W(F-A+B)+W(F-A-B))/(4*h*h)
H=(H+H.T)/2
Q=np.zeros((3,3))
for i in range(3):
 for k in range(3): Q[i,k]=sum(H[3*i+J,3*k+L]*n[J]*n[L] for J in range(3) for L in range(3))
vals,U=np.linalg.eigh((Q+Q.T)/2); A=np.outer(U[:,0],n)
errs=[]
for d in (1e-2,3e-3,1e-3,3e-4,1e-4):
 v=(W(F+d*A)-2*W(F)+W(F-d*A))/(d*d); errs.append(abs(v-vals[0]))
print({'numpy':np.__version__,'detF':np.linalg.det(F),'acoustic_eigenvalues':vals.tolist(),'direct_energy_second_difference_max_abs_error':max(errs),'errors':errs})
assert np.linalg.det(F)>0 and max(errs)<1e-7
