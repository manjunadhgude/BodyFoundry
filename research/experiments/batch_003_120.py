"""B003: 60 nonlinear 3D FE patch solves, 27 coupled u-p FE solves, 33 retrospective muscle folds.
Usage: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python batch_003_120.py INPUT_ROOT OUTPUT_DIR
Synthetic coefficients; no individual diagnosis, injuries, biological validation or app deployment.
"""
import sys,pathlib,json,hashlib,collections,itertools,concurrent.futures
import numpy as np
import pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.linalg import lu_factor,lu_solve
root,out=map(pathlib.Path,sys.argv[1:3]);out.mkdir(exist_ok=True,parents=True)
prefix='batch_003_120'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(s,v):(out/(prefix+s+'.json')).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
# Energy independently evaluated in scalar reference, analytical batched stress for FE.
def refenergy(F,par):
 mu,nu,K,k,b,T=par;J=np.linalg.det(F);D=F.T@F;I1=np.trace(D);I2=.5*(I1**2-np.trace(D@D));l=np.linalg.norm(F[:,0])
 return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(l-1,0)**2)+T*(l-1)
def refstress(F,par):
 r=np.zeros((3,3));h=1e-6
 for i,j in itertools.product(range(3),repeat=2):
  e=np.zeros((3,3));e[i,j]=h
  r[i,j]=(refenergy(F+e,par)-refenergy(F-e,par))/(2*h)
 return r
def material(F,p):
 mu,nu,K,k,b,T=p;J=np.linalg.det(F)
 if np.any(J<=0):raise ValueError('inverted element')
 D=F.transpose(0,2,1)@F;I1=np.trace(D,axis1=1,axis2=2);I2=.5*(I1**2-np.trace(D@D,axis1=1,axis2=2));H=np.linalg.inv(F).transpose(0,2,1)
 a=lambda x:x[:,None,None];l=np.linalg.norm(F[:,:,0],axis=1);d=np.maximum(l-1,0)
 E=.5*mu*(J**(-2/3)*I1-3)+.5*nu*(J**(-4/3)*I2-3)+.5*K*np.log(J)**2+k/(2*b)*np.expm1(b*d*d)+T*(l-1)
 P=mu*a(J**(-2/3))*(F-a(I1)*H/3)+nu*a(J**(-4/3))*(a(I1)*F-F@D-2*a(I2)*H/3)+K*a(np.log(J))*H
 P[:,:,0]+=((k*d*np.exp(b*d*d)+T)/l)[:,None]*F[:,:,0]
 return E,P,J
params={'active_muscle':(.10,.02,5.,.3,4.,.05),'tendon_ligament':(.12,.05,10.,3.,5.,0.),'cartilage_solid':(.3,.12,15.,0.,1.,0.)}
states=[np.diag([1.12,1/np.sqrt(1.12),1/np.sqrt(1.12)]),np.diag([.94,1/np.sqrt(.94),1/np.sqrt(.94)]),np.array([[1,.12,0],[0,1,0],[0,0,1]]),np.array([[1.08,.07,.01],[.025,.96,.03],[0,.02,1.02]]),np.diag([1.03,.98,.97])]
def mesh(n):
 X=np.array(list(itertools.product(np.linspace(0,1,n+1),repeat=3)));N=n+1;idx=lambda a:(a[0]*N+a[1])*N+a[2]
 C=[];eye=np.eye(3,dtype=int)
 for cell in itertools.product(range(n),repeat=3):
  a=np.array(cell)
  for perm in itertools.permutations(range(3)):
   b=a+eye[perm[0]];c=b+eye[perm[1]]
   C.append([idx(a),idx(b),idx(c),idx(a+1)])
 C=np.array(C);D=X[C[:,1:]]-X[C[:,0,None]];V=abs(np.linalg.det(D))/6
 G=np.zeros((len(C),4,3));G[:,1:]=np.linalg.inv(D).transpose(0,2,1);G[:,0]=-G[:,1:].sum(1)
 assert np.allclose(np.einsum('eai,eaj->eij',X[C],G),np.eye(3)) and abs(V.sum()-1)<1e-12
 dof=(C[:,:,None]*3+np.arange(3)).reshape(-1,12)
 return X,C,V,G,dof
meshes={n:mesh(n) for n in [2,3,4,5]}
def fem(name,s,n,initial="undeformed",max_steps=35):
 par=params[name];F0=states[s];X,C,V,G,dof=meshes[n];nd=X.size;target=X@F0.T;pref=refstress(F0,par)
 # Independent analytic face integration: reference cube face traction P*N at six faces.
 # Boundary triangles from tetra mesh; each gets one third of area-weighted traction at vertices.
 faces=np.concatenate([C[:,[0,1,2]],C[:,[0,1,3]],C[:,[0,2,3]],C[:,[1,2,3]]])
 sorted_faces=np.sort(faces,axis=1);unique,cnt=np.unique(sorted_faces,axis=0,return_counts=True)
 faces=unique[cnt==1];assert len(faces)==12*n*n
 ft=np.zeros_like(X)
 for f in faces:
  xx=X[f];normal=np.zeros(3);axis=np.flatnonzero(np.ptp(xx,axis=0)<1e-12);assert len(axis)==1;ax=axis[0];normal[ax]=1 if xx[0,ax]>.5 else -1
  A=np.linalg.norm(np.cross(xx[1]-xx[0],xx[2]-xx[0]))/2
  np.add.at(ft,f,(pref@normal)*A/3)
 assert np.linalg.norm(ft.sum(0))<1e-10
 fix=np.flatnonzero(np.repeat(X[:,0]==0,3));free=np.setdiff1d(np.arange(nd),fix)
 # Apply exact target values only on x=0, traction on all other surfaces.
 # Start from undeformed positions except fixed boundary, not target.
 x=X.copy() if initial=="undeformed" else target.copy()
 if initial=="near_affine":x.ravel()[free]+=np.random.default_rng(700+n).normal(0,.001,len(free))
 x.ravel()[fix]=target.ravel()[fix]
 scale=max(1.,np.linalg.norm(ft.ravel()[free]));rows=np.broadcast_to(dof[:,:,None],(len(C),12,12)).ravel();cols=np.broadcast_to(dof[:,None,:],(len(C),12,12)).ravel()
 def evaluate(x):
  F=np.einsum('eai,eaj->eij',x[C],G);en,P,J=material(F,par)
  fe=np.einsum('eij,eaj,e->eai',P,G,V)
  fint=np.bincount(dof.ravel(),weights=fe.ravel(),minlength=nd)
  r=fint-ft.ravel()
  potential=float(V@en-ft.ravel()@(x-X).ravel())
  return potential,r,F,J,fint
 minj=1.;converged=False;iters=0
 for it in range(max_steps):
  en,r,F,J,fint=evaluate(x);minj=min(minj,float(J.min()));iters=it
  if np.linalg.norm(r[free])/scale<1e-10:converged=True;break
  # Central-difference material tangent, assembled into a sparse global matrix.
  H=np.empty((len(C),3,3,3,3))
  for k,l in itertools.product(range(3),repeat=2):
   eps=np.zeros((3,3));eps[k,l]=1e-6
   H[:,:,:,k,l]=(material(F+eps,par)[1]-material(F-eps,par)[1])/2e-6
  ke=np.einsum('eijkl,eaj,ebl,e->eaibk',H,G,G,V,optimize=True).reshape(-1,12,12)
  K=coo_matrix((ke.ravel(),(rows,cols)),shape=(nd,nd)).tocsr();step=spsolve(K[free,:][:,free],-r[free])
  if not np.isfinite(step).all():break
  # Armijo energy line search; if Newton is not descent, use residual direction.
  slope=float(r[free]@step)
  if slope>=0:step=-r[free];slope=-float(r[free]@r[free])
  accepted=False
  for j in range(24):
   trial=x.copy();trial.ravel()[free]+=step*(.5**j)
   try:ev=evaluate(trial)
   except ValueError:continue
   if ev[0]<=en+1e-4*(.5**j)*slope+1e-15:
    x=trial;accepted=True;break
  if not accepted:break
 en,r,F,J,fint=evaluate(x);energy=float(V@material(F,par)[0]);ref=refenergy(F0,par)
 residual=float(np.linalg.norm(r[free])/scale);maxx=float(np.max(abs(x-target)));maxF=float(np.max(abs(F-F0)));energyerr=abs(energy-ref)/max(1.,abs(ref))
 reaction=r.copy();reaction[free]=0;forcebalance=float(np.linalg.norm(ft.sum(0)+reaction.reshape(-1,3).sum(0))/scale)
 # Moments in current configuration; applied tractions are dead loads.
 momentbalance=float(np.linalg.norm(np.cross(x,ft+reaction.reshape(-1,3)).sum(0))/scale)
 passed=bool(converged and maxx<2e-5 and maxF<5e-5 and energyerr<2e-5 and forcebalance<1e-8 and momentbalance<1e-8 and J.min()>0)
 return dict(status='pass' if passed else 'fail',converged=converged,iterations=iters,tetrahedra=len(C),nodes=len(X),max_coordinate_error=maxx,max_F_error=maxF,normalized_free_residual=residual,energy_error=energyerr,normalized_net_force=forcebalance,normalized_net_moment=momentbalance,min_final_J=float(J.min()),min_iterate_J=minj, signed_potential_difference_from_affine=float(en-(ref-ft.ravel()@(target-X).ravel())),initial=initial)
def affine_stability(n,name='tendon_ligament',state=3):
 X,C,V,G,dof=meshes[n];par=params[name];F=states[state][None,:,:];H=np.empty((3,3,3,3))
 for k,l in itertools.product(range(3),repeat=2):
  e=np.zeros((3,3));e[k,l]=1e-6
  H[:,:,k,l]=(material(F+e,par)[1][0]-material(F-e,par)[1][0])/2e-6
 ke=np.einsum('ijkl,eaj,ebl,e->eaibk',H,G,G,V,optimize=True).reshape(-1,12,12)
 rows=np.broadcast_to(dof[:,:,None],ke.shape).ravel();cols=np.broadcast_to(dof[:,None,:],ke.shape).ravel()
 K=coo_matrix((ke.ravel(),(rows,cols)),shape=(X.size,X.size)).toarray()
 free=np.flatnonzero(np.repeat(X[:,0]>0,3));K=K[np.ix_(free,free)]
 eig=np.linalg.eigvalsh((K+K.T)/2)
 return dict(min_eigenvalue=float(eig[0]),max_eigenvalue=float(eig[-1]),negative_eigenvalues=int(np.sum(eig<-1e-8)),free_dofs=len(free))
if len(sys.argv)>3 and sys.argv[3]=='stability':
 rows=[]
 for f in params:
  for state in range(5):
   for n in [2,3,4,5]:rows.append(dict(family=f,state=state,mesh_n=n,**affine_stability(n,f,state)))
 write('_stability',rows);print('negative tangent eigenvalues',sum(r['negative_eigenvalues']>0 for r in rows),'of',len(rows));sys.exit(0)
if len(sys.argv)>3 and sys.argv[3]=='diagnostic':
 diagnostic=[]
 for n in [2,3,4,5]:
  for initial in ['undeformed','near_affine']:
   r=fem('tendon_ligament',3,n,initial,100);diagnostic.append(dict(mesh_n=n,affine_stability=affine_stability(n),**r));print(n,initial,r['status'],r['signed_potential_difference_from_affine'],flush=True)
 write('_diagnostic',diagnostic);sys.exit(0)
# Fully coupled mixed P2 displacement/P1 pressure FE in 1D confined compression proxy.
# Tension-positive total stress M*u_x-alpha*p, zero traction on right.
# Fluid content alpha*u_x+S*p, conservation zeta_t-k*p_xx=0.
# Both ends drained, left fixed; prescribed sinusoidal initial pressure, exact relaxation mode.
biotsets=[(1.,1.,.02,.02,1),(2.,.8,.1,.01,2),(.6,.9,0.,.05,3)]
def biot(i,n,steps):
 M,alpha,S,k,mode=biotsets[i];h=1/n;nu=2*n+1;np_=n+1
 U=np.zeros((nu,nu));B=np.zeros((nu,np_));Mp=np.zeros((np_,np_));Kp=Mp.copy()
 for e in range(n):
  u=np.arange(2*e,2*e+3);p=np.arange(e,e+2)
  for q,w in zip(*np.polynomial.legendre.leggauss(3)):
   du=np.array([q-.5,-2*q,q+.5])*2/h;N=np.array([(1-q)/2,(1+q)/2]);dp=np.array([-1,1])/h;W=w*h/2
   U[np.ix_(u,u)]+=W*M*np.outer(du,du);B[np.ix_(u,p)]+=W*alpha*np.outer(du,N);Mp[np.ix_(p,p)]+=W*S*np.outer(N,N);Kp[np.ix_(p,p)]+=W*k*np.outer(dp,dp)
 uu=np.arange(1,nu);pp=np.arange(1,np_-1);C=S+alpha**2/M;freq=mode*np.pi;T=C/(k*freq**2);dt=T/steps
 A=np.block([[U[np.ix_(uu,uu)],-B[np.ix_(uu,pp)]],[B.T[np.ix_(pp,uu)],(Mp+dt*Kp)[np.ix_(pp,pp)]]])
 fac=lu_factor(A);xp=np.linspace(0,1,np_);xu=np.linspace(0,1,nu);p=np.sin(freq*xp);p[[0,-1]]=0.;u=np.zeros(nu);u[uu]=np.linalg.solve(U[np.ix_(uu,uu)],B[uu]@p)
 initial_content=float(np.sum(B.T@u+Mp@p));balance=0.;cumflux=0.;mom=0.;fluid=0.;diss=0.;energy=lambda u,p:float(.5*u@U@u+.5*p@Mp@p)
 last=energy(u,p);max_energy_increase=0.
 for _ in range(steps):
  z=B.T@u+Mp@p
  s=lu_solve(fac,np.r_[np.zeros(len(uu)),z[pp]])
  un=np.zeros_like(u);pn=np.zeros_like(p);un[uu]=s[:len(uu)];pn[pp]=s[len(uu):]
  zn=B.T@un+Mp@pn;rr=zn-z+dt*Kp@pn
  outflow=-float(rr[[0,-1]].sum());cumflux+=outflow
  balance=max(balance,abs(float((zn-z).sum())+outflow));mom=max(mom,float(np.max(abs((U@un-B@pn)[uu]))));fluid=max(fluid,float(np.max(abs(rr[pp]))))
  en=energy(un,pn);max_energy_increase=max(max_energy_increase,en-last)
  # BE exact energy identity: change + physical dissipation + step-increment numerical dissipation.
  inc=energy(un-u,pn-p);diss=max(diss,abs(en-last+dt*float(pn@Kp@pn)+inc))
  u,p=un,pn;last=en
 exactp=np.sin(freq*xp)*np.exp(-1);exactu=alpha/M/freq*(1-np.cos(freq*xu))*np.exp(-1)
 # Nodal normalized L2, not continuum L2; fixed grid/time tolerance scales with expected truncation.
 ep=float(np.linalg.norm(p-exactp)/np.linalg.norm(exactp));eu=float(np.linalg.norm(u-exactu)/np.linalg.norm(exactu))
 fluxerr=abs(cumflux-C*(1-np.cos(freq))/freq*(1-np.exp(-1)))
 tol=2*(freq*h)**2+2/steps
 passed=bool(ep<tol and eu<tol and balance<1e-10 and mom<1e-10 and fluid<1e-10 and diss<1e-10 and max_energy_increase<1e-10)
 return dict(status='pass' if passed else 'fail',pressure_relative_nodal_l2=ep,displacement_relative_nodal_l2=eu,tolerance=tol,max_step_mass_balance=balance,max_momentum_residual=mom,max_fluid_residual=fluid,max_BE_energy_identity_residual=diss,max_energy_increase=max_energy_increase,net_outflow_error=fluxerr,initial_fluid_content=initial_content,time_final=T)
# 33 subject-held-out muscle geometry predictions without contraction-time imaging inputs.
p=root/'kelp-isometric.csv';assert sha(p)=='4fdf5f69fc8bdafe829e71d722dc43a52d045b299a415eeed5b6536475a8ee8d'
d=pd.read_csv(p);d=d.dropna(subset=['thc_percent','flc_percent','pac_deg']);assert len(d)==255 and d.subject.nunique()==33
subjects=sorted(d.subject.unique());g=d.subject.to_numpy();m=d.muscle.to_numpy();c=d.condition.to_numpy()/100
Y=d[['thc_percent','flc_percent','pac_deg']].to_numpy(float)
# Only baseline measurements and nominal effort condition, never observed contracted FL, PA, TH.
X=d[['FL_mm','PA_deg','TH_mm','volume_cm3','age_year','Max_iso_torque_Nm']].to_numpy(float)
assert np.isfinite(X).all() and np.isfinite(Y).all()
def empirical(i):
 tr=g!=subjects[i];te=~tr;P={k:np.zeros((int(te.sum()),3)) for k in ['zero_change','condition_muscle_mean','effort_polynomial','effort_baseline_ridge']}
 for mm in ['MG','LG']:
  a=tr&(m==mm);b=te&(m==mm);idx=m[te]==mm
  for q in sorted(set(c[b])):
   assert np.any(a&(c==q));P['condition_muscle_mean'][idx&(c[te]==q)]=Y[a&(c==q)].mean(0)
  # No intercept: zero effort predicts zero change; fixed ridge in standardized baseline interaction.
  D=np.column_stack([c,c*c]);coef=np.linalg.solve(D[a].T@D[a]+np.eye(2)*.05,D[a].T@Y[a]);P['effort_polynomial'][idx]=D[b]@coef
  mean=X[a].mean(0);sd=X[a].std(0);sd[sd==0]=1;Z=(X-mean)/sd
  D=np.column_stack([c,c*c,c[:,None]*Z]);coef=np.linalg.solve(D[a].T@D[a]+np.diag([.05,.05]+[10.]*X.shape[1]),D[a].T@Y[a]);P['effort_baseline_ridge'][idx]=D[b]@coef
 return dict(status='evaluated',n=int(te.sum()),models={k:dict(mae=np.mean(abs(v-Y[te]),axis=0).tolist(),sse=np.sum((v-Y[te])**2,axis=0).tolist(),max_abs=np.max(abs(v-Y[te]),axis=0).tolist()) for k,v in P.items()})
jobs=[]
def add(family,config,f):jobs.append((dict(id=f'B003-{len(jobs)+1:03}',family=family,configuration=config),f))
for family,par in params.items():
 for s,F0 in enumerate(states):
  for n in [2,3,4,5]:add(family,dict(state=s,F=F0.tolist(),coefficients=par,mesh_n=n),lambda family=family,s=s,n=n:fem(family,s,n))
for i in range(3):
 for n in [8,16,32]:
  for t in [10,40,160]:add('coupled_biot',dict(parameters=biotsets[i],elements=n,time_steps=t),lambda i=i,n=n,t=t:biot(i,n,t))
for i in range(33):add('muscle_baseline_holdout',dict(fold=i+1),lambda i=i:empirical(i))
assert len(jobs)==120
write('_registry',dict(code_sha256=sha(pathlib.Path(__file__)),source_sha256={'kelp-isometric.csv':sha(p)},cases=[a for a,_ in jobs]))
def run(job):
 r,f=job
 try:return {**r,**f()}
 except Exception as e:return {**r,'status':'error','error':repr(e)}
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex,(out/(prefix+'_checkpoint.jsonl')).open('w') as cp:
 for r in ex.map(run,jobs):
  results.append(r);cp.write(json.dumps(r,allow_nan=False)+'\n');cp.flush()
  if len(results)%15==0:print(len(results),dict(collections.Counter(x['status'] for x in results)),flush=True)
assert len(set(r['id'] for r in results))==120
summary=dict(counts=dict(collections.Counter(r['status'] for r in results)),families={})
for f in sorted(set(r['family'] for r in results)):
 a=[r for r in results if r['family']==f];ok=[r for r in a if r['status']!='error'];s=dict(count=len(a),statuses=dict(collections.Counter(r['status'] for r in a)))
 if f=='muscle_baseline_holdout':
  s['channels']=['thickness_change_percentage_points','fascicle_length_change_percentage_points','pennation_change_degrees'];s['records']=sum(r['n'] for r in ok)
  s['models']={k:dict(mean_subject_mae=np.mean([r['models'][k]['mae'] for r in ok],axis=0).tolist(),pooled_rmse=np.sqrt(np.sum([r['models'][k]['sse'] for r in ok],axis=0)/s['records']).tolist(),max_abs=np.max([r['models'][k]['max_abs'] for r in ok],axis=0).tolist()) for k in ok[0]['models']}
 elif f=='coupled_biot':
  for k in ['pressure_relative_nodal_l2','displacement_relative_nodal_l2','max_step_mass_balance','max_momentum_residual','max_fluid_residual','max_BE_energy_identity_residual','max_energy_increase','net_outflow_error']:s['max_'+k]=max(r[k] for r in ok)
  fine=[r for r in ok if r['configuration']['elements']==32 and r['configuration']['time_steps']==160];s['fine_pressure_max']=max(r['pressure_relative_nodal_l2'] for r in fine);s['fine_displacement_max']=max(r['displacement_relative_nodal_l2'] for r in fine)
 else:
  for k in ['max_coordinate_error','max_F_error','normalized_free_residual','energy_error','normalized_net_force','normalized_net_moment','iterations']:s['max_'+k]=max(r[k] for r in ok)
 summary['families'][f]=s
write('_results',summary)
for offset in [0,30,60]:write(f'_numerical_{offset+1:03}_{min(offset+30,87):03}',results[offset:min(offset+30,87)])
print(json.dumps(summary,indent=2),flush=True)
