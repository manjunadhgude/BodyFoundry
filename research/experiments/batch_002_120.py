"""B002 research-only: 87 constitutive verification cases + 33 retrospective folds.
Usage: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python batch_002_120.py INPUT_ROOT OUTPUT_DIR
No biological validation, clinical advice, model weights, raw records or APK.
"""
import sys,pathlib,json,hashlib,csv,io,zipfile,concurrent.futures,collections
import numpy as np
import pandas as pd
from scipy.spatial.transform import Rotation
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
root,out=map(pathlib.Path,sys.argv[1:3]);out.mkdir(exist_ok=True,parents=True)
prefix='batch_002_120'
def write(s,v): (out/(prefix+s+'.json')).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
# All coefficients deliberately synthetic, not human physiological material parameters.
# psi=mu/2*(J^-2/3 I1-3)+nu/2*(J^-4/3 I2-3)+K/2*(log J)^2
# passive tension-only reinforcement + optional prescribed active tension potential.
def energy(F,par):
 mu,nu,K,k,b,T=par;J=np.linalg.det(F);C=F.T@F;I1=np.trace(C);I2=.5*(I1**2-np.trace(C@C))
 l=np.linalg.norm(F[:,0]);d=max(0.,l-1)
 return .5*mu*(J**(-2/3)*I1-3)+.5*nu*(J**(-4/3)*I2-3)+.5*K*np.log(J)**2+k/(2*b)*np.expm1(b*d*d)+T*(l-1)
def stress(F,par):
 mu,nu,K,k,b,T=par;J=np.linalg.det(F);C=F.T@F;I1=np.trace(C);I2=.5*(I1**2-np.trace(C@C));H=np.linalg.inv(F).T
 p=mu*J**(-2/3)*(F-I1*H/3)+nu*J**(-4/3)*(I1*F-F@C-2*I2*H/3)+K*np.log(J)*H
 l=np.linalg.norm(F[:,0]);d=max(0.,l-1);t=k*d*np.exp(b*d*d)+T
 p[:,0]+=t*F[:,0]/l
 return p
def fiber_force(F,par):
 p=np.array(par);q=p.copy();q[3]=q[5]=0
 return stress(F,p)-stress(F,q)
def fd(F,par,h):
 p=np.zeros((3,3))
 for i in range(3):
  for j in range(3):
   D=np.zeros((3,3));D[i,j]=h
   p[i,j]=(energy(F+D,par)-energy(F-D,par))/(2*h)
 return p
# Five contrasting finite-deformation paths: compression, extension,
# simple shear, coupled deformation, rotated stretch (not independent subjects).
states=[np.diag([.82,1/np.sqrt(.82),1/np.sqrt(.82)]),np.diag([1.25,1/np.sqrt(1.25),1/np.sqrt(1.25)]),np.array([[1,.31,0],[0,1,.12],[0,0,1]]),np.array([[1.08,.12,.03],[.08,.91,0],[0,.11,1.04]]),Rotation.from_rotvec([.4,-.5,.7]).as_matrix()@np.diag([1.12,.94,1/(1.12*.94)])]
muscle=[(.1,.02,5.,.3,4.,a) for a in [0.,.05,.2]]+[(.05,.08,20.,.5,12.,a) for a in [0.,.05,.2]]
ligament=[(.03,.01,10.,k,b,0.) for k,b in [(1.,2.),(3.,5.),(8.,12.)]]+[(.12,.05,50.,k,b,0.) for k,b in [(1.,2.),(3.,5.),(8.,12.)]]
cartilage=[(.08,.03,K,0.,1.,0.) for K in [1.,10.,100.]]+[(.3,.12,K,0.,1.,0.) for K in [1.,10.,100.]]+[(.6,.25,K,0.,1.,0.) for K in [1.,10.,100.]]
cartstates=[np.diag([.80,1.,1.]),np.array([[1,.18,0],[0,1,.09],[0,0,1]]),np.diag([1.05,.91,1.02])]
Q=Rotation.from_rotvec([.31,.44,-.68]).as_matrix()
def numerical(F,par,family):
 P=stress(F,par);scale=max(1.,np.linalg.norm(P))
 errors=[float(np.linalg.norm(fd(F,par,h)-P)/scale) for h in [1e-4,1e-5,1e-6]]
 objectivity=abs(energy(Q@F,par)-energy(F,par))/max(1.,abs(energy(F,par)))
 covariance=np.linalg.norm(stress(Q@F,par)-Q@P)/scale
 symmetry=np.linalg.norm(P@F.T-F@P.T)/scale
 # Symmetry of material tangent as second derivative of scalar potential.
 H=np.zeros((9,9));h=1e-6
 for i in range(9):
  d=np.zeros((3,3));d.flat[i]=h
  H[:,i]=((stress(F+d,par)-stress(F-d,par))/(2*h)).ravel()
 tang=np.linalg.norm(H-H.T)/max(1.,np.linalg.norm(H))
 length=np.linalg.norm(F[:,0]);f=fiber_force(F,par)
 tol=1e-5 if abs(length-1)<1e-7 else 1e-6
 tension_only=float(np.linalg.norm(f)) if family=='tendon_ligament' and length<=1 else 0.
 # No tangent symmetry requirement at the unilateral switching surface,
 # where the Hessian is not classically defined.
 at_switch=bool(abs(length-1)<1e-7 and par[3]>0)
 passed=errors[-1]<tol and objectivity<1e-10 and covariance<1e-10 and symmetry<1e-10 and (at_switch or tang<1e-5) and tension_only<1e-10
 return dict(status='pass' if passed else 'fail',J=float(np.linalg.det(F)),fiber_length=float(length),stress_fd_relative_errors=errors,energy_rotation_error=float(objectivity),stress_rotation_error=float(covariance),angular_momentum_symmetry_error=float(symmetry),tangent_symmetry_error=float(tang),tangent_at_nonsmooth_switch=at_switch,compression_fiber_stress_norm=tension_only,tolerance=tol)
# Achilles measured geometric target, side-specific transfer from contralateral measurement.
with zipfile.ZipFile(root/'achilles.zip') as z:
 assert z.testzip() is None
 def row(folder,i,suffix):
  name=f'Achilles Tendon/{folder}/Subject{i}_{suffix}.csv'
  return next(csv.DictReader(io.StringIO(z.read(name).decode('utf-8-sig'))))
 Y=[];X=[]
 for i in range(1,25):
  u=row('ImageJ',i,'ImageJ');m=row('Morphometrics',i,'Morphometrics')
  Y.append([10*np.mean([float(u[f'{s}_Ankle_{k}_MomentArm']) for k in ['Lat','Med']]) for s in ['Left','Right']])
  X.append([10*float(m[f'Foot_Length_{s}']) for s in ['L','R']])
Y=np.array(Y);X=np.array(X);assert np.isfinite(Y).all() and (Y>0).all() and (X>0).all()
def achilles(i):
 tr=np.arange(24)!=i;y=Y[i];x=X[i]
 # Both sides evaluated as a single subject fold; opposite side is an explicit measured input.
 pred={'population_side_mean':Y[tr].mean(0),'opposite_side':y[::-1],'opposite_side_scaled_foot':y[::-1]*x/x[::-1]}
 # fit left-right asymmetry relation only on 23 other subjects, no intercept (swap symmetry).
 dx=X[tr,0]-X[tr,1];dy=Y[tr,0]-Y[tr,1];b=np.dot(dx,dy)/np.dot(dx,dx)
 pred['opposite_side_plus_fit_asymmetry']=y[::-1]+b*(x-x[::-1])
 return dict(status='evaluated',models={k:dict(mae_mm=float(np.mean(abs(v-y))),rmse_mm=float(np.sqrt(np.mean((v-y)**2))),max_abs_mm=float(np.max(abs(v-y))),implied_fixed_torque_force_relative_error_percent=float(100*np.mean(abs(y/v-1)))) for k,v in pred.items()})
# Same previously seen physiotherapist-labelled squat dataset, exploratory new nested threshold test.
d=pd.read_csv(root/'rehab24_Segmentation.csv',sep=';');d=d[(d.exercise_id==6)&(d.mocap_erroneous==0)]
assert len(d)==191 and d.person_id.nunique()==9
def angle(a,b):
 norms=np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1);assert (norms>1e-8).all()
 return np.degrees(np.arccos(np.clip(np.sum(a*b,axis=1)/norms,-1,1)))
def features(x):
 lk=180-angle(x[:,16]-x[:,17],x[:,18]-x[:,17]);rk=180-angle(x[:,21]-x[:,22],x[:,23]-x[:,22])
 trunk=x[:,3]-x[:,0];lh=180-angle(trunk,x[:,17]-x[:,16]);rh=180-angle(trunk,x[:,22]-x[:,21])
 tilt=angle(trunk,np.tile([0.,1.,0.],(len(x),1)))
 leg=np.median((np.linalg.norm(x[:,16]-x[:,17],axis=1)+np.linalg.norm(x[:,17]-x[:,18],axis=1)+np.linalg.norm(x[:,21]-x[:,22],axis=1)+np.linalg.norm(x[:,22]-x[:,23],axis=1))/2)
 p=lambda a:float(np.percentile(a,95))
 return [p((lk+rk)/2),p(abs(lk-rk)),p((lh+rh)/2),p(abs(lh-rh)),p(tilt),float(np.ptp(np.percentile(x[:,0,1],[5,95]))/leg)]
cache={};fx=[]
for r in d.itertuples():
 if r.video_id not in cache:cache[r.video_id]=np.load(root/'rehab24_ex6'/(r.video_id+'-30fps.npy'),allow_pickle=False)
 a=cache[r.video_id];assert a.shape[1:]==(26,4) and np.allclose(a[:,:,3],1)
 x=a[int(r.first_frame)-1:int(r.last_frame),:,:3];assert len(x)>=10 and np.isfinite(x).all()
 fx.append(features(x))
fx=np.array(fx);fy=d.correctness.to_numpy();g=d.person_id.to_numpy();groups=sorted(set(g))
def model(train):
 m=make_pipeline(StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=1000,C=1.));m.fit(fx[train],fy[train]);return m
def form(i):
 te=g==groups[i];tr=~te;inner=np.full(len(fy),np.nan)
 for j in groups:
  if j==groups[i]:continue
  va=g==j;it=tr&~va;inner[va]=model(it).predict_proba(fx[va])[:,1]
 assert np.isfinite(inner[tr]).all() and np.isnan(inner[te]).all()
 threshold=max(.5,float(np.max(inner[tr&(fy==0)]))+1e-9);p=model(tr).predict_proba(fx[te])[:,1];y=fy[te]
 res={}
 for name,t in [('fixed_0.5',.5),('fixed_0.95',.95),('nested_zero_inner_false_accept',threshold)]:
  accepted=p>=t
  res[name]=dict(accepted_correct=int(sum(accepted&(y==1))),accepted_incorrect=int(sum(accepted&(y==0))),not_accepted=int(sum(~accepted)),correct=int(sum(y==1)),incorrect=int(sum(y==0)))
 # Thresholds and per-subject outputs kept local; only pooled counts published.
 return dict(status='evaluated',models=res)
jobs=[]
def add(family,params,fn):
 jobs.append((dict(id=f'B002-{len(jobs)+1:03}',family=family,configuration=params),fn))
for name,pars,ss in [('active_muscle_surrogate',muscle,states),('tendon_ligament',ligament,states),('cartilage_solid',cartilage,cartstates)]:
 for p,par in enumerate(pars):
  for s,F in enumerate(ss):
   add(name,dict(parameter_set=p,state=s,coefficients=par,F=F.tolist()),lambda F=F,par=par,name=name:numerical(F,par,name))
for i in range(24):add('achilles_bilateral_holdout',dict(fold=i+1),lambda i=i:achilles(i))
for i in range(9):add('squat_nested_holdout',dict(fold=i+1),lambda i=i:form(i))
assert len(jobs)==120
sources={n:sha(root/n) for n in ['achilles.zip','rehab24_Segmentation.csv']}
assert hashlib.md5((root/'rehab24_Segmentation.csv').read_bytes()).hexdigest()=='90b8fbd7445dd050bf27b17126c78fbe'
sources.update({str(p.relative_to(root)):sha(p) for p in sorted((root/'rehab24_ex6').glob('*.npy'))})
registry=dict(source_sha256=sources,code_sha256=sha(pathlib.Path(__file__)),cases=[r for r,_ in jobs])
write('_registry',registry)
def run(job):
 r,fn=job
 try:return {**r,**fn()}
 except Exception as e:return {**r,'status':'error','error':repr(e)}
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex, (out/(prefix+'_checkpoint.jsonl')).open('w') as cp:
 for r in ex.map(run,jobs):
  results.append(r);cp.write(json.dumps(r,allow_nan=False)+'\n');cp.flush()
assert len(set(r['id'] for r in results))==120
summary={'counts':dict(collections.Counter(r['status'] for r in results)),'families':{}}
for name in sorted(set(r['family'] for r in results)):
 a=[r for r in results if r['family']==name];s={'count':len(a),'statuses':dict(collections.Counter(r['status'] for r in a))}
 if name in ['active_muscle_surrogate','tendon_ligament','cartilage_solid']:
  for k in ['energy_rotation_error','stress_rotation_error','angular_momentum_symmetry_error','compression_fiber_stress_norm']:s['max_'+k]=max(r[k] for r in a if 'error' not in r)
  s['max_final_stress_fd_relative_error']=max(r['stress_fd_relative_errors'][-1] for r in a if 'error' not in r)
  s['max_tangent_symmetry_error_away_from_switch']=max(r['tangent_symmetry_error'] for r in a if 'error' not in r and not r['tangent_at_nonsmooth_switch'])
 elif name=='achilles_bilateral_holdout':
  s['models']={k:dict(mean_subject_mae_mm=float(np.mean([r['models'][k]['mae_mm'] for r in a])),pooled_rmse_mm=float(np.sqrt(np.mean([r['models'][k]['rmse_mm']**2 for r in a]))),worst_side_error_mm=max(r['models'][k]['max_abs_mm'] for r in a),mean_implied_fixed_torque_force_relative_error_percent=float(np.mean([r['models'][k]['implied_fixed_torque_force_relative_error_percent'] for r in a]))) for k in a[0]['models']}
 elif name=='squat_nested_holdout':
  s['models']={k:{m:sum(r['models'][k][m] for r in a) for m in a[0]['models'][k]} for k in a[0]['models']}
 summary['families'][name]=s
write('_results',summary)
# Only numerical case outputs published; empirical subject results remain private.
for offset in [0,30,60]:write(f'_numerical_{offset+1:03}_{min(offset+30,87):03}',results[offset:min(offset+30,87)])
print(json.dumps(summary,indent=2))
