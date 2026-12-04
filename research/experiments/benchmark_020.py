"""Axisymmetric solid-deformation and unilateral contact verification, research-only.
Usage: python benchmark_020.py OUTPUT_JSON
Synthetic single-phase linear elasticity; not validated biological cartilage or exercise model.
"""
import sys,json,pathlib,math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
out=pathlib.Path(sys.argv[1])
# Engineering shear strain gamma_rz, normal engineering strains [rr,zz,theta-theta].
def constitutive(E,nu):
 assert E>0 and -1<nu<.5
 mu=E/(2*(1+nu));lam=E*nu/((1+nu)*(1-2*nu))
 D=np.zeros((4,4));D[:3,:3]=lam
 D[:3,:3]+=2*mu*np.eye(3);D[3,3]=mu
 return D
def assemble(r,z,E,nu,formulation="standard"):
 nr,nz=len(r),len(z);R,Z=np.meshgrid(r,z,indexing='ij')
 xyz=np.column_stack((R.ravel(),Z.ravel()))
 i,j=np.meshgrid(np.arange(nr-1),np.arange(nz-1),indexing='ij')
 a=(i*nz+j).ravel();conn=np.column_stack((a,a+nz,a+nz+1,a+1))
 x=xyz[conn];hr=x[:,1,0]-x[:,0,0];hz=x[:,3,1]-x[:,0,1]
 assert np.all(hr>0) and np.all(hz>0)
 D=constitutive(E,nu);K=np.zeros((len(conn),8,8));Bmat=[];weights=[]
 for xi in [-1/np.sqrt(3),1/np.sqrt(3)]:
  for eta in [-1/np.sqrt(3),1/np.sqrt(3)]:
   sx=np.array([-1,1,1,-1]);sy=np.array([-1,-1,1,1])
   N=(1+sx*xi)*(1+sy*eta)/4
   dr=(sx*(1+sy*eta)/4)[None,:]*2/hr[:,None]
   dz=(sy*(1+sx*xi)/4)[None,:]*2/hz[:,None]
   rad=x[:,:,0]@N
   assert np.all(rad>0)
   B=np.zeros((len(conn),4,8))
   B[:,0,::2]=dr;B[:,1,1::2]=dz;B[:,2,::2]=N[None,:]/rad[:,None]
   B[:,3,::2]=dz;B[:,3,1::2]=dr
   w=2*np.pi*rad*hr*hz/4
   K+=np.einsum('nai,ab,nbj,n->nij',B,D,B,w,optimize=True);Bmat.append(B);weights.append(w)
 if formulation=="bbar":
  # Element-volume-weighted mean dilatation projection; full deviatoric integration.
  volume=sum(weights)
  avg=sum(w[:,None]*B[:,:3,:].sum(1) for B,w in zip(Bmat,weights))/volume[:,None]
  K.fill(0);projected=[]
  for B,w in zip(Bmat,weights):
   Bb=B.copy();Bb[:,:3,:]+=(avg-B[:,:3,:].sum(1))[:,None,:]/3
   K+=np.einsum('nai,ab,nbj,n->nij',Bb,D,Bb,w,optimize=True);projected.append(Bb)
  Bmat=projected
 elif formulation!="standard":raise ValueError(formulation)
 dof=np.stack((2*conn,2*conn+1),axis=-1).reshape(-1,8)
 rows=np.broadcast_to(dof[:,:,None],K.shape).ravel();cols=np.broadcast_to(dof[:,None,:],K.shape).ravel()
 mat=coo_matrix((K.ravel(),(rows,cols)),shape=(2*len(xyz),2*len(xyz))).tocsr()
 assert np.max(np.abs((mat-mat.T).data),initial=0)<1e-9*max(1,np.max(np.abs(mat.data)))
 return xyz,conn,dof,mat,D,Bmat,weights
def solve(K,fix,vals):
 fix=np.array(fix,int);vals=np.array(vals,float);assert len(np.unique(fix))==len(fix)
 free=np.setdiff1d(np.arange(K.shape[0]),fix)
 u=np.zeros(K.shape[0]);u[fix]=vals
 u[free]=spsolve(K[free,:][:,free],-K[free,:][:,fix]@vals)
 f=K@u
 assert np.isfinite(u).all()
 return u,f,free
def field(u,dof,D,Bmat,weights):
 strain=np.concatenate([np.einsum('nai,ni->na',B,u[dof]) for B in Bmat])
 stress=strain@D.T
 energy=sum(float(np.sum(.5*np.einsum('ni,ij,nj->n',np.einsum('nai,ni->na',b,u[dof]),D,np.einsum('nai,ni->na',b,u[dof]))*w)) for b,w in zip(Bmat,weights))
 return strain,stress,energy
# Compression patch tests on a cylinder: top moves down, depth z increases downwards, base axial fixed.
# Bottom radial freedom preserved for homogeneous unconfined state.
compression=[]
for formulation in ["standard","bbar"]:
 for E,nu in [(1.,.30),(1.,.45),(1.,.49)]:
  for mesh in [(3,3),(9,7)]:
   for confined in [False,True]:
    R,H,d=2.,3.,.03;strain=d/H
    r=np.linspace(0,R,mesh[0]+1);z=np.linspace(0,H,mesh[1]+1)
    xyz,conn,dof,K,D,B,W=assemble(r,z,E,nu,formulation)
    rad,dep=xyz.T;top=np.flatnonzero(dep==0);base=np.flatnonzero(dep==H);axis=np.flatnonzero(rad==0)
    fix=list(2*axis)+list(2*top+1)+list(2*base+1);val=[0.]*len(axis)+[d]*len(top)+[0.]*len(base)
    if confined:
     outer=np.flatnonzero(rad==R);fix+=list(2*outer);val+=[0.]*len(outer)
    u,f,free=solve(K,fix,val)
    exact=np.column_stack((np.zeros(len(rad)) if confined else nu*strain*rad,d*(1-dep/H))).ravel()
    M=E*(1-nu)/((1+nu)*(1-2*nu)) if confined else E
    target=M*strain*np.pi*R*R
    pred=float(f[2*top+1].sum());bot=float(f[2*base+1].sum())
    eps,sig,en=field(u,dof,D,B,W)
    exeps=np.array([0 if confined else nu*strain,-strain,0 if confined else nu*strain,0])
    exsig=D@exeps
    row=dict(formulation=formulation,E_N_per_mm2=E,nu=nu,mode='confined' if confined else 'unconfined',elements=len(conn),applied_displacement_mm=d,analytic_force_N=target,computed_force_N=pred,relative_force_error=abs(pred-target)/target,max_displacement_error_mm=float(np.max(abs(u-exact))),max_strain_error=float(np.max(abs(eps-exeps))),max_stress_error_N_per_mm2=float(np.max(abs(sig-exsig))),force_balance_N=abs(pred+bot),free_dof_residual_N=float(np.max(abs(f[free]))),strain_energy_Nmm=en,energy_balance_abs_Nmm=abs(en-.5*pred*d))
    assert row['relative_force_error']<1e-9 and row['max_displacement_error_mm']<1e-10 and row['energy_balance_abs_Nmm']<1e-9
    compression.append(row)
print('compression tests',len(compression),max(x['relative_force_error'] for x in compression),flush=True)
# Axisymmetric Hertz contact. Linearized paraboloidal rigid obstacle, frictionless vertical contact,
# unilateral node-wise complementarity; contact geometry linearized about reference coordinates.
def grid(a,n,extent):
 base=np.linspace(0,2*a,2*n+1).tolist();step=a/n
 while base[-1]+step<extent*a:
  base.append(base[-1]+step);step*=1.18
 if base[-1]<extent*a:base.append(extent*a)
 return np.array(base)
def surface_weights(r):
 # Integrate shape functions 2*pi*r dr exactly with 2-point Gauss.
 w=np.zeros(len(r))
 for j in range(len(r)-1):
  a,b=r[j:j+2]
  w[j]+=2*np.pi*(b-a)*(2*a+b)/6
  w[j+1]+=2*np.pi*(b-a)*(a+2*b)/6
 return w
def hertz(n,extent,nu=.3,start='candidate',delta=.01,Ri=100,E=1.,formulation='standard'):
 a=np.sqrt(Ri*delta);Estar=E/(1-nu**2);Fh=4/3*Estar*np.sqrt(Ri)*delta**1.5;p0=3*Fh/(2*np.pi*a*a)
 r=grid(a,n,extent);z=grid(a,n,extent)
 xyz,conn,dof,K,D,B,W=assemble(r,z,E,nu,formulation)
 rad,dep=xyz.T;top=np.flatnonzero(dep==0);base=np.flatnonzero(dep==z[-1]);axis=np.flatnonzero(rad==0);outer=np.flatnonzero(rad==r[-1])
 # Far field clamped bottom, radial roller at outer wall and symmetry axis.
 bfix=np.array(sorted(set(list(2*base)+list(2*base+1)+list(2*axis)+list(2*outer))))
 topd=2*top+1
 obstacle=delta-r**2/(2*Ri)
 assert len(topd)==len(r)
 active=np.zeros(len(r),bool)
 if start=='candidate':active=obstacle>0
 elif start=='center':active[0]=True
 else:raise ValueError(start)
 repeats=set()
 for it in range(100):
  key=tuple(active)
  if key in repeats:raise RuntimeError('active set cycled')
  repeats.add(key)
  fix=np.r_[bfix,topd[active]];val=np.r_[np.zeros(len(bfix)),obstacle[active]]
  u,f,free=solve(K,fix,val)
  gap=u[topd]-obstacle;lam=f[topd]
  new=active.copy();new[active & (lam < -1e-11*Fh)]=False;new[~active & (gap < -1e-10*delta)]=True
  if np.array_equal(new,active):break
  active=new
 else:raise RuntimeError('active-set nonconvergence')
 assert active.any() and np.all(active[:np.where(active)[0][-1]+1]) # contiguous disk, not imposed
 force=float(lam[active].sum());bottom_force=float(f[2*base+1].sum());w=surface_weights(r)
 # Reaction divided by nodal lumped reference area = approximate traction, not element integration pressure.
 p=np.where(active,lam/w,0)
 ph=p0*np.sqrt(np.maximum(0,1-(r/a)**2))
 # independently integrate analytical traction against linear surface basis functions (not point samples).
 true_nodal=np.zeros(len(r))
 for j in range(len(r)-1):
  lo,hi=r[j],min(r[j+1],a)
  if hi<=lo:continue
  dr=r[j+1]-r[j]
  g=lambda x:2*np.pi*x*p0*np.sqrt(max(0,1-(x/a)**2))
  true_nodal[j]+=quad(lambda x:g(x)*(r[j+1]-x)/dr,lo,hi,epsabs=1e-13)[0]
  true_nodal[j+1]+=quad(lambda x:g(x)*(x-r[j])/dr,lo,hi,epsabs=1e-13)[0]
 assert abs(true_nodal.sum()-Fh)<1e-10*Fh
 # Dense sample between contact nodes shows discretization sagitta; node constraints alone don't enforce continuous surface.
 rf=np.linspace(0,min(r[-1],2*a),4001)
 uf=np.interp(rf,r,u[topd]);obf=delta-rf**2/(2*Ri)
 continuous_penetration=float(max(0,np.max(obf-uf)))
 eps,sig,en=field(u,dof,D,B,W)
 active_idx=np.where(active)[0];last=active_idx[-1]
 # Axisymmetric candidate element deformation gradient J at quadrature for small strain displacement.
 # J=(1+ur/r)*det([[1+dur/dr,dur/dz],[duz/dr,1+duz/dz]]) ; compute derivatives independently.
 x=xyz[conn];hr=x[:,1,0]-x[:,0,0];hz=x[:,3,1]-x[:,0,1]
 uu=u[dof].reshape(-1,4,2);js=[]
 for xi in [-1/np.sqrt(3),1/np.sqrt(3)]:
  for eta in [-1/np.sqrt(3),1/np.sqrt(3)]:
   sx=np.array([-1,1,1,-1]);sy=np.array([-1,-1,1,1])
   N=(1+sx*xi)*(1+sy*eta)/4
   dr=(sx*(1+sy*eta)/4)[None,:]*2/hr[:,None];dz=(sy*(1+sx*xi)/4)[None,:]*2/hz[:,None]
   rad0=x[:,:,0]@N;ur=uu[:,:,0]@N
   gr=np.einsum('ni,nij->nj',dr,uu);gz=np.einsum('ni,nij->nj',dz,uu)
   js.extend(((1+ur/rad0)*((1+gr[:,0])*(1+gz[:,1])-gz[:,0]*gr[:,1])).tolist())
 report=dict(formulation=formulation,n_per_contact_radius=n,extent_contact_radii=extent,nu=nu,E_N_per_mm2=E,indentation_mm=delta,indenter_radius_mm=Ri,mesh_elements=len(conn),mesh_nodes=len(xyz),initial_active_set=start,iterations=it+1,analytical_contact_radius_mm=float(a),analytical_force_N=float(Fh),computed_force_N=force,force_relative_error=abs(force-Fh)/Fh,analytical_peak_pressure_N_per_mm2=float(p0),lumped_center_pressure_N_per_mm2=float(p[0]),center_pressure_relative_error=abs(p[0]-p0)/p0,contact_radius_bracket_mm=[float(r[last]),float(r[last+1])],nodal_reaction_L1_relative_to_integrated_Hertz=float(np.sum(abs(np.where(active,lam,0)-true_nodal))/Fh),max_nodal_penetration_mm=float(max(0,-gap.min())),sampled_between_node_penetration_mm=continuous_penetration,most_negative_active_reaction_N=float(min(0,lam[active].min())),free_residual_N=float(np.max(abs(f[free]))),force_balance_N=abs(force+bottom_force),complementarity_max_Nmm=float(np.max(abs(lam[active]*gap[active]))),strain_energy_Nmm=en,energy_work_identity_error_Nmm=abs(en-.5*float(u@f)),max_abs_formulation_strain=float(np.max(abs(eps))),min_sampled_deformation_jacobian=float(min(js)),radial_profile=[dict(r_mm=float(x),u_z_mm=float(y),lumped_pressure_N_per_mm2=float(pv),hertz_pressure_N_per_mm2=float(phv),contact=bool(ac),reaction_N=float(lv)) for x,y,pv,phv,ac,lv in zip(r,u[topd],p,ph,active,lam) if x<=2*a])
 assert report['max_nodal_penetration_mm']<1e-9 and report['most_negative_active_reaction_N']>-1e-9
 assert report['force_balance_N']<1e-8 and report['free_residual_N']<1e-8
 assert min(js)>0
 print('Hertz',n,extent,nu,start,formulation,'F err',report['force_relative_error'],'radius',report['contact_radius_bracket_mm'],'iters',it+1,flush=True)
 return report
cases=[]
for n in [4,8,16,32]:cases.append(hertz(n,30))
for ex in [10,60]:cases.append(hertz(16,ex))
cases.append(hertz(16,30,start='center'))
cases.append(hertz(16,30,nu=.45))
cases.append(hertz(16,30,nu=.49))
cases.append(hertz(32,120))
for nu in [.45,.49,.499]:
 cases.append(hertz(16,60,nu=nu,formulation='standard'))
 cases.append(hertz(16,60,nu=nu,formulation='bbar'))
a=cases[2];b=cases[6]
assert abs(a['computed_force_N']-b['computed_force_N'])<1e-9
gates={'all_compression_force_error_below_1e_9':max(x['relative_force_error'] for x in compression)<1e-9,
 'finest_large_domain_hertz_force_error_below_1_percent':cases[9]['force_relative_error']<.01,
 'nodal_nonpenetration_below_1e_9_mm':max(x['max_nodal_penetration_mm'] for x in cases)<1e-9,
 'bbar_0_499_error_below_3_percent':cases[-1]['force_relative_error']<.03,
 'bbar_0_499_improves_on_standard':cases[-1]['force_relative_error']<cases[-2]['force_relative_error'],
 'refined_between_node_gap_decreases':all(cases[i]['sampled_between_node_penetration_mm']>cases[i+1]['sampled_between_node_penetration_mm'] for i in range(3))}
gates={k:bool(v) for k,v in gates.items()}
assert all(gates.values()),gates
r=dict(experiment=20,numerical_gates=gates,classification='Synthetic axisymmetric linear-elastic continuum + frictionless unilateral nodal contact code verification. Not patient-specific or biphasic cartilage.',compression_cases=compression,hertz_cases=cases,initialization_force_difference_N=abs(a['computed_force_N']-b['computed_force_N']),references=['https://pmc.ncbi.nlm.nih.gov/articles/PMC3615644/','https://sfepy.org/doc/examples/linear_elasticity-elastic2D_axisymmetric.html','https://mooseframework.inl.gov/docs/site/modules/solid_mechanics/VolumetricLocking.html','https://pubmed.ncbi.nlm.nih.gov/7382457/'],limits='Hertz half-space approximation; finite truncated domain and nodal contact introduce errors. Small strain, single-phase isotropic linear elastic parameters synthetic. No collagen architecture, fluid flow, viscoelasticity, contact friction, real cartilage shapes or biological validation. Near-incompressibility: compares standard and element-volume-averaged dilatation (B-bar) formulations; B-bar is not a fully validated mixed/biphasic solver. No pressure/strain injury maps, exercise or APK use.')
out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
