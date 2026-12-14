#!/usr/bin/env python3
"""B136 single-tetra energy/tangent and permutation audit; Python 3.13, NumPy 2.3.5."""
import itertools,json,numpy as np
PARS={"active_muscle":(.10,.02,5.,.3,4.,.05),"tendon_ligament":(.12,.05,10.,3.,5.,0.),"cartilage_solid":(.30,.12,15.,0.,1.,0.)}
F=np.array([[1.08,.07,.01],[.025,.96,.03],[0.,.02,1.02]])
def W(F,p):
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F; I=np.trace(D); II=.5*(I**2-np.trace(D@D)); l=np.linalg.norm(F[:,0])
 return m/2*(I/J**(2/3)-3)+n/2*(II/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(l-1,0)**2)+T*(l-1)
def P(F,p):
 m,n,K,k,b,T=p; J=np.linalg.det(F); D=F.T@F; I=np.trace(D); II=.5*(I**2-np.trace(D@D)); H=np.linalg.inv(F).T; l=np.linalg.norm(F[:,0]); d=max(l-1,0)
 Q=m*J**(-2/3)*(F-I*H/3)+n*J**(-4/3)*(I*F-F@D-2*II*H/3)+K*np.log(J)*H
 Q[:,0]+=((k*d*np.exp(b*d*d)+T)/l)*F[:,0]; return Q
def geom(X):
 D=X[1:]-X[0]; G=np.zeros((4,3)); G[1:]=np.linalg.inv(D).T; G[0]=-G[1:].sum(0); return G,abs(np.linalg.det(D))/6
def elem(p,perm=(0,1,2,3)):
 X=np.array([[0.,0,0],[1,0,0],[0,1,0],[0,0,1]])[list(perm)]; G,V=geom(X); H=np.empty((3,3,3,3)); h=1e-6
 for i,j in itertools.product(range(3),repeat=2):
  e=np.zeros((3,3)); e[i,j]=h; H[:,:,i,j]=(P(F+e,p)-P(F-e,p))/(2*h)
 return np.einsum('ijkl,aj,bl->aibk',H,G,G).reshape(12,12)*V,X,G,V
def E(u,X,G,V,p):
 x=X@F.T+u.reshape(4,3); Fe=np.einsum('ai,aj->ij',x,G); return V*W(Fe,p)
def fdH(X,G,V,p,h=2e-4):
 H=np.zeros((12,12)); z=np.zeros(12); e0=E(z,X,G,V,p)
 for i in range(12):
  a=np.zeros(12); a[i]=h; H[i,i]=(E(a,X,G,V,p)-2*e0+E(-a,X,G,V,p))/h**2
  for j in range(i):
   b=np.zeros(12); b[j]=h
   H[i,j]=H[j,i]=(E(a+b,X,G,V,p)-E(a-b,X,G,V,p)-E(-a+b,X,G,V,p)+E(-a-b,X,G,V,p))/(4*h*h)
 return H
def main():
 out={"environment":"Python 3.13; NumPy 2.3.5","families":{}}
 maxh=maxp=0.
 for name,p in PARS.items():
  K,X,G,V=elem(p); H=fdH(X,G,V,p); dh=float(np.max(np.abs(K-H))); maxh=max(maxh,dh)
  ev,U=np.linalg.eigh(K); dif=[]
  for perm in itertools.permutations(range(4)): dif.append(float(np.max(np.abs(np.linalg.eigvalsh(elem(p,perm)[0])-np.linalg.eigvalsh(K)))))
  dp=max(dif); maxp=max(maxp,dp); mode=U[:,0].reshape(4,3); A=mode.T@G; u,s,vh=np.linalg.svd(A,full_matrices=False); A1=s[0]*np.outer(u[:,0],vh[0])
  def curv(d):
   d=d.reshape(4,3); d=d/max(np.max(np.abs(d)),1e-12); h=1e-3; z=np.zeros(12)
   return float((E(h*d.ravel(),X,G,V,p)-2*E(z,X,G,V,p)+E(-h*d.ravel(),X,G,V,p))/h**2)
  free=np.array([3,4,5]); cev=np.linalg.eigvalsh(K[np.ix_(free,free)])
  out["families"][name]={"volume":float(V),"max_abs_energy_hessian_difference":dh,"unconstrained_min_eigenvalue":float(ev[0]),"permutation_spectrum_max_abs_difference":dp,"mode_gradient_singular_values":s.tolist(),"mode_energy_curvature":curv(mode),"rank1_projection_curvature":curv(X@A1.T),"clamped_free_vertex_eigenvalues":cev.tolist()}
 out["summary"]={"total_permutations":72,"max_energy_hessian_difference":maxh,"max_permutation_difference":maxp}
 assert maxh<1e-5 and maxp<1e-7 and all(min(v["clamped_free_vertex_eigenvalues"])>0 for v in out["families"].values())
 return out
if __name__=="__main__": print(json.dumps(main(),indent=2))
