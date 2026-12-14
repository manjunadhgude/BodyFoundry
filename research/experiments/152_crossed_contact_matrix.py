#!/usr/bin/env python3
"""B152 crossed synthetic Hertz mesh/domain matrix.
Independent compact reproduction of the axisymmetric linear-elastic Q4
solver/contact algorithm documented in benchmark_020.py. Not biological.
Requires numpy and scipy. Run: python 152_crossed_contact_matrix.py [output.json]
"""
import sys, json, math, pathlib
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

def constitutive(E,nu):
    mu=E/(2*(1+nu)); lam=E*nu/((1+nu)*(1-2*nu))
    D=np.zeros((4,4)); D[:3,:3]=lam; D[:3,:3]+=2*mu*np.eye(3); D[3,3]=mu
    return D

def assemble(r,z,E,nu):
    nr,nz=len(r),len(z)
    R,Z=np.meshgrid(r,z,indexing='ij'); xyz=np.column_stack((R.ravel(),Z.ravel()))
    i,j=np.meshgrid(np.arange(nr-1),np.arange(nz-1),indexing='ij')
    a=(i*nz+j).ravel(); conn=np.column_stack((a,a+nz,a+nz+1,a+1))
    x=xyz[conn]; hr=x[:,1,0]-x[:,0,0]; hz=x[:,3,1]-x[:,0,1]
    D=constitutive(E,nu); K=np.zeros((len(conn),8,8))
    for xi in [-1/np.sqrt(3),1/np.sqrt(3)]:
      for eta in [-1/np.sqrt(3),1/np.sqrt(3)]:
        sx=np.array([-1,1,1,-1]); sy=np.array([-1,-1,1,1])
        N=(1+sx*xi)*(1+sy*eta)/4
        dr=(sx*(1+sy*eta)/4)[None,:]*2/hr[:,None]
        dz=(sy*(1+sx*xi)/4)[None,:]*2/hz[:,None]
        rad=x[:,:,0]@N
        B=np.zeros((len(conn),4,8))
        B[:,0,::2]=dr; B[:,1,1::2]=dz; B[:,2,::2]=N[None,:]/rad[:,None]
        B[:,3,::2]=dz; B[:,3,1::2]=dr
        w=2*np.pi*rad*hr*hz/4
        K+=np.einsum('nai,ab,nbj,n->nij',B,D,B,w,optimize=True)
    dof=np.stack((2*conn,2*conn+1),axis=-1).reshape(-1,8)
    rows=np.broadcast_to(dof[:,:,None],K.shape).ravel()
    cols=np.broadcast_to(dof[:,None,:],K.shape).ravel()
    mat=coo_matrix((K.ravel(),(rows,cols)),shape=(2*len(xyz),2*len(xyz))).tocsr()
    return xyz,conn,dof,mat

def grid(a,n,extent):
    base=np.linspace(0,2*a,2*n+1).tolist(); step=a/n
    while base[-1]+step<extent*a:
        base.append(base[-1]+step); step*=1.18
    if base[-1]<extent*a: base.append(extent*a)
    return np.array(base)

def solve(K,fix,vals):
    fix=np.array(fix,int); vals=np.array(vals,float)
    free=np.setdiff1d(np.arange(K.shape[0]),fix)
    u=np.zeros(K.shape[0]); u[fix]=vals
    u[free]=spsolve(K[free,:][:,free],-K[free,:][:,fix]@vals)
    return u,K@u,free

def run_hertz(n,extent,nu=.30,E=1.,Ri=100.,delta=.01):
    a=math.sqrt(Ri*delta); Fh=4/3*(E/(1-nu**2))*math.sqrt(Ri)*delta**1.5
    r=grid(a,n,extent); z=grid(a,n,extent)
    xyz,conn,dof,K=assemble(r,z,E,nu)
    rad,dep=xyz.T
    top=np.flatnonzero(dep==0); base=np.flatnonzero(dep==z[-1])
    axis=np.flatnonzero(rad==0); outer=np.flatnonzero(rad==r[-1])
    fix=np.array(sorted(set(list(2*base)+list(2*base+1)+list(2*axis)+list(2*outer))))
    topd=2*top+1; obstacle=delta-r**2/(2*Ri); active=obstacle>0; seen=set()
    for it in range(100):
        key=tuple(active)
        if key in seen: raise RuntimeError("active-set cycled")
        seen.add(key)
        fixall=np.r_[fix,topd[active]]; vals=np.r_[np.zeros(len(fix)),obstacle[active]]
        u,f,free=solve(K,fixall,vals)
        gap=u[topd]-obstacle; lam=f[topd]; new=active.copy()
        new[active & (lam < -1e-11*Fh)]=False
        new[~active & (gap < -1e-10*delta)]=True
        if np.array_equal(new,active): break
        active=new
    else: raise RuntimeError("nonconvergence")
    force=float(lam[active].sum())
    return dict(n=n,extent=extent,nu=nu,nr=len(r),nz=len(z),nodes=len(xyz),
      elements=len(conn),iterations=it+1,force_N=force,analytic_N=Fh,
      error_pct=abs(force-Fh)/Fh*100,max_nodal_penetration_mm=max(0.,float(-gap.min())),
      free_residual_N=float(np.max(np.abs(f[free]))),
      force_balance_N=abs(force+float(f[2*base+1].sum())),
      complementarity_Nmm=float(np.max(np.abs(lam[active]*gap[active]))))

def main():
    rows=[run_hertz(n,e) for n in (8,16,32) for e in (10,30,60,120)]
    by={(x['n'],x['extent']):x for x in rows}
    contrasts={}
    for n in (8,16,32):
      contrasts[f'mesh_{n}_domain_10_to_120_error_reduction_pct']=(1-by[(n,120)]['error_pct']/by[(n,10)]['error_pct'])*100
    for e in (10,30,60,120):
      contrasts[f'domain_{e}_mesh_8_to_32_error_change_pp']=by[(32,e)]['error_pct']-by[(8,e)]['error_pct']
    checks={
      '12_unique_cells':len(rows)==12 and len(by)==12,
      'all_finite':all(math.isfinite(x['error_pct']) and math.isfinite(x['force_N']) for x in rows),
      'nonnegative_nodal_penetration':all(x['max_nodal_penetration_mm']<1e-9 for x in rows),
      'free_residual_below_1e_8_N':all(x['free_residual_N']<1e-8 for x in rows),
      'force_balance_below_1e_8_N':all(x['force_balance_N']<1e-8 for x in rows),
      'contact_active_set_converged':all(1<=x['iterations']<=100 for x in rows)}
    assert all(checks.values()),checks
    result={'experiment':'B152 crossed synthetic Hertz mesh/domain matrix',
      'source_method':'Independent compact reproduction of benchmark_020.py axisymmetric Q4 linear-elastic nodal-contact algorithm; same grid growth, material, geometry and active-set tolerances.',
      'parameters':{'mesh_elements_per_contact_radius':[8,16,32],'domain_contact_radii':[10,30,60,120],
        'E_N_per_mm2':1.0,'nu':0.30,'indenter_radius_mm':100.0,'indentation_mm':0.01},
      'analytic_Hertz_force_N':rows[0]['analytic_N'],'contrasts':contrasts,'checks':checks,'rows':rows,
      'limitations':'Synthetic isotropic single-phase small-strain linear elasticity; finite truncated domain; frictionless nodal contact; not cartilage, not biological validation. Independent transcription, not imported archived source.'}
    out=sys.argv[1] if len(sys.argv)>1 else '152_crossed_contact_matrix_results.json'
    pathlib.Path(out).write_text(json.dumps(result,indent=2,allow_nan=False))
    print(json.dumps({'checks':checks,'contrasts':contrasts,'output':out},indent=2))
if __name__=='__main__': main()
