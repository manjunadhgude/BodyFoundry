#!/usr/bin/env python3
"""B155 exact straight-Q4-edge gap audit; requires NumPy and SciPy."""
import math,json,sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
def Dmat(E,nu):
 mu=E/(2*(1+nu)); lam=E*nu/((1+nu)*(1-2*nu)); D=np.zeros((4,4))
 D[:3,:3]=lam; D[:3,:3]+=2*mu*np.eye(3); D[3,3]=mu; return D
def grid(a,n,L):
 q=np.linspace(0,2*a,2*n+1).tolist(); step=a/n
 while q[-1]+step<L*a: q.append(q[-1]+step); step*=1.18
 if q[-1]<L*a: q.append(L*a)
 return np.array(q)
def exact_edge_min(r0,r1,u0,u1,R,d):
 m=(u1-u0)/(r1-r0); rm=min(r1,max(r0,-m*R))
 return rm,u0+m*(rm-r0)-d+rm*rm/(2*R)
def solve_case(n,L,samples=2001):
 E,nu,R,d=1.,.3,100.,.01; a=math.sqrt(R*d); Fh=4/3*E/(1-nu**2)*math.sqrt(R)*d**1.5
 r=grid(a,n,L); z=grid(a,n,L); nr,nz=len(r),len(z)
 Rg,Zg=np.meshgrid(r,z,indexing='ij'); xyz=np.c_[Rg.ravel(),Zg.ravel()]
 i,j=np.meshgrid(np.arange(nr-1),np.arange(nz-1),indexing='ij'); b=(i*nz+j).ravel()
 conn=np.c_[b,b+nz,b+nz+1,b+1]; x=xyz[conn]; hr=x[:,1,0]-x[:,0,0]; hz=x[:,3,1]-x[:,0,1]
 D=Dmat(E,nu); Ke=np.zeros((len(conn),8,8))
 for xi in (-1/np.sqrt(3),1/np.sqrt(3)):
  for eta in (-1/np.sqrt(3),1/np.sqrt(3)):
   sx=np.array([-1,1,1,-1]); sy=np.array([-1,-1,1,1]); N=(1+sx*xi)*(1+sy*eta)/4
   dr=(sx*(1+sy*eta)/4)[None,:]*2/hr[:,None]; dz=(sy*(1+sx*xi)/4)[None,:]*2/hz[:,None]
   rad=x[:,:,0]@N; B=np.zeros((len(conn),4,8))
   B[:,0,::2]=dr; B[:,1,1::2]=dz; B[:,2,::2]=N[None,:]/rad[:,None]
   B[:,3,::2]=dz; B[:,3,1::2]=dr
   Ke+=np.einsum('nai,ab,nbj,n->nij',B,D,B,2*np.pi*rad*hr*hz/4,optimize=True)
 dof=np.stack((2*conn,2*conn+1),axis=-1).reshape(-1,8)
 K=coo_matrix((Ke.ravel(),(np.broadcast_to(dof[:,:,None],Ke.shape).ravel(),
  np.broadcast_to(dof[:,None,:],Ke.shape).ravel())),shape=(2*len(xyz),)*2).tocsr()
 rad,dep=xyz.T; top=np.flatnonzero(dep==0); base=np.flatnonzero(dep==z[-1])
 axis=np.flatnonzero(rad==0); outer=np.flatnonzero(rad==r[-1])
 fixed=np.array(sorted(set(list(2*base)+list(2*base+1)+list(2*axis)+list(2*outer))))
 td=2*top+1; obstacle=d-r*r/(2*R); active=obstacle>0; seen=set()
 for it in range(100):
  key=tuple(active)
  if key in seen: raise RuntimeError("active-set cycle")
  seen.add(key); fix=np.r_[fixed,td[active]]; vals=np.r_[np.zeros(len(fixed)),obstacle[active]]
  free=np.setdiff1d(np.arange(K.shape[0]),fix); u=np.zeros(K.shape[0]); u[fix]=vals
  u[free]=spsolve(K[free,:][:,free],-K[free,:][:,fix]@vals)
  f=K@u; ng=u[td]-obstacle; lam=f[td]; new=active.copy()
  new[active & (lam < -1e-11*Fh)]=False; new[~active & (ng < -1e-10*d)]=True
  if np.array_equal(new,active): break
  active=new
 else: raise RuntimeError("active-set nonconvergence")
 uz=u[td]; gmin=float("inf"); worst=None; dense=float("inf")
 for k in range(len(r)-1):
  r0,r1=float(r[k]),float(r[k+1]); u0,u1=float(uz[k]),float(uz[k+1])
  rm,gm=exact_edge_min(r0,r1,u0,u1,R,d)
  if gm<gmin: gmin,worst=gm,(k,rm)
  rr=np.linspace(r0,r1,samples); uu=np.linspace(u0,u1,samples)
  dense=min(dense,float(np.min(uu-d+rr*rr/(2*R))))
 force=float(lam[active].sum())
 return dict(mesh=n,domain_radii=L,nodes=len(xyz),elements=len(conn),iterations=it+1,
  active_nodes=int(active.sum()),force_N=force,hertz_force_N=Fh,
  force_error_pct=abs(force-Fh)/Fh*100,exact_min_gap_mm=gmin,
  max_exact_penetration_mm=max(0.,-gmin),worst_segment_index=worst[0],worst_radius_mm=worst[1],
  dense_min_gap_mm=dense,exact_minus_dense_mm=gmin-dense,
  free_residual_N=float(np.max(np.abs(f[free]))),
  force_balance_N=abs(force+float(f[2*base+1].sum())),
  complementarity_Nmm=float(np.max(np.abs(lam[active]*ng[active]))),boundary_nodes=len(r))
def main():
 rows=[solve_case(n,L) for n in (8,16,32) for L in (10,30,60,120)]
 checks={"12_unique_cases":len(rows)==12 and len({(x["mesh"],x["domain_radii"]) for x in rows})==12,
 "finite_exact_gaps":all(math.isfinite(x["exact_min_gap_mm"]) for x in rows),
 "exact_vs_dense_below_1e-12_mm":all(abs(x["exact_minus_dense_mm"])<1e-12 for x in rows),
 "positive_penetration_all_cases":all(x["max_exact_penetration_mm"]>0 for x in rows),
 "free_residual_below_1e-8_N":all(x["free_residual_N"]<1e-8 for x in rows),
 "force_balance_below_1e-8_N":all(x["force_balance_N"]<1e-8 for x in rows),
 "complementarity_below_1e-8_Nmm":all(x["complementarity_Nmm"]<1e-8 for x in rows),
 "active_set_converged":all(1<=x["iterations"]<100 for x in rows)}
 assert all(checks.values()),checks
 out={"experiment":"B155 exact straight-Q4-edge gap audit","checks":checks,
 "parameters":{"mesh":[8,16,32],"domain_radii":[10,30,60,120],"E_N_per_mm2":1.0,
 "nu":0.3,"R_mm":100.0,"indentation_mm":0.01},"rows":rows,
 "limitations":"Synthetic homogeneous isotropic small-strain elastic Hertz benchmark. Exact only for straight Q4 boundary-edge interpolation against a parabolic obstacle; not cartilage or physiological validation."}
 p=sys.argv[1] if len(sys.argv)>1 else "155_exact_12_case_gap_results.json"
 with open(p,"w") as f: json.dump(out,f,indent=2,allow_nan=False)
 print(json.dumps({"checks":checks,"output":p}))
if __name__=="__main__": main()
