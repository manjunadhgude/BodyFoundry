"""BodyFoundry batch 001, 120 actual test cases (not 120 independent research milestones).
Usage: python batch_001_120.py INPUT_ROOT OUTPUT_JSON [workers]
61 synthetic numerical tests and 59 retrospective held-out data evaluations.
Research only; no clinical validation, personalized predictions or production APK.
"""
import sys,pathlib,json,hashlib,csv,collections,concurrent.futures,time
import numpy as np
import pandas as pd
import openpyxl
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import least_squares
root,out=map(pathlib.Path,sys.argv[1:3]);workers=int(sys.argv[3]) if len(sys.argv)>3 else 4
assert 1<=workers<=8
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
source_hashes={f:hashfile(root/f) for f in ["padua-tendon.xlsx","kelp-isometric.csv","ashton-ligaments.xlsx"]}
assert source_hashes["padua-tendon.xlsx"]=="55e367b6fc3f204b03a6f749ffcfe3495a1c0a765e71005fc0ddfa42f1e680c3"
assert source_hashes["kelp-isometric.csv"]=="4fdf5f69fc8bdafe829e71d722dc43a52d045b299a415eeed5b6536475a8ee8d"
assert source_hashes["ashton-ligaments.xlsx"]=="a59f9cd203029f4cd62e18e91d6deb3b5126f5d704e5958ab0e3fe6247d05def"
def metric(p,y):
 e=np.array(p)-np.array(y)
 return dict(n=len(e),mae=float(np.mean(np.abs(e))),rmse=float(np.sqrt(np.mean(e*e))),max_abs=float(np.max(np.abs(e))))
def finite(v):assert np.isfinite(v).all()
# 1D quasistatic, linear Biot confined consolidation with compression-positive stress s:
# e=(sigma-alpha*p)/M, zeta=-alpha*sigma/M+C*p, C=S+alpha^2/M.
# tau=k*t/(C*H^2), normalized p_t=p_xx+normalized sigma_t.
# impermeable base x=0, drained x=1. FV and independent cosine series.
physical=[(1.,.02,1.,0.,.002),(2.,.04,.9,.01,.005),(3.,.06,.8,.04,.001),(1.5,.03,.7,.02,.01),(2.5,.05,1.,.10,.003)]
# H mm, stress MPa, alpha, storage 1/MPa, hydraulic conductivity mm^2/(MPa*s);
# synthetic M varied independently, no biological parameter claim.
moduli=[.6,1.0,1.5,2.0,.4]
protocols={'step':([0,.005,.02,.1,.4,1.,2.],[1,1,1,1,1,1,1]),
           'ramp_hold':([0,.005,.02,.1,.4,1.,2.],[0,.025,.1,.5,1,1,1]),
           'load_unload_reload':([0,.005,.02,.1,.2,.4,.6,1.,2.],[0,.05,.2,1,1,0,0,.6,0])}
def coeff_update(c,eig,forcing,dt):
 exp=np.exp(eig*dt);it=np.expm1(eig*dt)/eig
 # Integral over time of modal coefficients; convolution with constant slope.
 return exp*c+forcing*it,c*it+forcing*(it-dt)/eig
def consolidation(i,n,protocol):
 H,sigma0,alpha,S,k=physical[i];M=moduli[i];C=S+alpha*alpha/M
 pscale=alpha*sigma0/(M*C);dscale=H*sigma0/M;beta=alpha*alpha/(M*C)
 tt,ss=map(np.array,protocols[protocol])
 diag=np.full(n,-2.);diag[0]=-1;diag[-1]=-3
 eig,V=eigh_tridiagonal(diag*n*n,np.ones(n-1)*n*n)
 ones=V.T@np.ones(n)
 c=ss[0]*ones
 # analytical cosine expansion of normalized unit source under mixed boundaries.
 roots=(np.arange(4096)+.5)*np.pi;er=-roots**2;weights=2/roots**2
 ca=np.full(len(er),ss[0])
 pmean=[float(ss[0])];ref=[float(ss[0])];mass_res=[];disp=[float(dscale*(ss[0]-beta*ss[0]))];disp_ref=disp.copy();fluxint=0.
 for j,dt in enumerate(np.diff(tt)):
  slope=(ss[j+1]-ss[j])/dt
  cn,integ=coeff_update(c,eig,slope*ones,dt)
  ca,_=coeff_update(ca,er,slope,dt)
  # Boundary Darcy flux computed from integrated last cell pressure (half-cell distance).
  q=2*n*float(V[-1]@integ);mold=float(ones@c/n);mnew=float(ones@cn/n)
  mass_res.append(mnew-mold-(ss[j+1]-ss[j])+q);fluxint+=q
  c=cn;pr=float(weights@ca)
  pmean.append(mnew);ref.append(pr)
  disp.append(float(dscale*(ss[j+1]-beta*mnew)));disp_ref.append(float(dscale*(ss[j+1]-beta*pr)))
 pmean=np.array(pmean);ref=np.array(ref);disp=np.array(disp);disp_ref=np.array(disp_ref)
 e=float(np.max(abs(pmean-ref)));m=float(np.max(abs(np.array(mass_res))))
 d=float(np.max(abs(disp-disp_ref))/dscale)
 physical_mass=H*C*pscale*m
 tol=.005 if n==16 else .002 if n==32 else .0006 if n==64 else .0002
 passed=bool(e<tol and d<tol and m<1e-9)
 return dict(status='pass' if passed else 'fail',n_cells=n,protocol=protocol,parameters=dict(H_mm=H,reference_stress_MPa=sigma0,alpha=alpha,storage_per_MPa=S,hydraulic_conductivity_mm2_per_MPa_s=k,constrained_modulus_MPa=M),time_scale_s=H*H*C/k,pressure_scale_MPa=pscale,displacement_scale_mm=dscale,normalized_pressure_max_abs_error=e,normalized_displacement_max_abs_error=d,normalized_mass_balance_max_abs=m,physical_fluid_content_residual_mm=physical_mass,tolerance=tol,time_s=(tt*H*H*C/k).tolist(),normalized_stress=ss.tolist(),mean_pressure_MPa=(pmean*pscale).tolist(),reference_mean_pressure_MPa=(ref*pscale).tolist(),compression_displacement_mm=disp.tolist(),reference_compression_mm=disp_ref.tolist(),integrated_normalized_outflow=fluxint)
# Steady heterogeneous-permeability manufactured test: p(0)=1,p(1)=0,k=1+x.
def heterogeneous():
 checks=[]
 for n in [16,32,64,128]:
  dx=1/n;x=(np.arange(n)+.5)*dx;k=1+x
  conduct=np.empty(n+1);conduct[0]=2/dx;conduct[-1]=4/dx
  conduct[1:-1]=2*k[:-1]*k[1:]/(k[:-1]+k[1:])/dx
  diag=conduct[:-1]+conduct[1:]
  A=np.diag(diag)-np.diag(conduct[1:-1],1)-np.diag(conduct[1:-1],-1);rhs=np.zeros(n);rhs[0]=conduct[0]
  p=np.linalg.solve(A,rhs)
  flux=np.r_[conduct[0]*(1-p[0]),conduct[1:-1]*(p[:-1]-p[1:]),conduct[-1]*p[-1]]
  exact=1-np.log(1+x)/np.log(2);q=1/np.log(2)
  checks.append(dict(cells=n,pressure_error=float(np.max(abs(p-exact))),flux_error=float(np.max(abs(flux-q))),flux_conservation=float(np.ptp(flux))))
 passed=checks[-1]['pressure_error']<1e-4 and checks[-1]['flux_error']<1e-3 and checks[-1]['flux_conservation']<1e-9 and checks[-1]['pressure_error']<checks[0]['pressure_error']
 return dict(status='pass' if passed else 'fail',checks=checks)
# Empirical tendon repeat analysis: altered predetermined training cutoff and additional fixed
# stretched exponential model; source cohort previously explored, NOT independent replication.
def tendon(t,f):
 t,ix,cnt=np.unique(t,return_inverse=True,return_counts=True);f=np.bincount(ix,weights=f)/cnt
 grid=np.arange(630.,901.);assert t[0]<=grid[0] and t[-1]>=grid[-1]
 seg=t[(t>=629)&(t<=901)];assert len(seg)>1 and max(np.diff(seg))<=2
 y=np.interp(grid,t,f)*.00980665;y*=np.sign(np.median(y));assert np.min(y)>0
 init=y[0];assert max(abs(np.diff(y)))<=.15*init
 yn=y/init;x=grid-grid[0];train=x<=80;test=~train
 def e1(p,t):return p[0]+p[1]*np.exp(-t/p[2])
 def e2(p,t):return p[0]+p[1]*np.exp(-t/p[2])+p[3]*np.exp(-t/p[4])
 def stretched(p,t):return p[0]+p[1]*np.exp(-(t/p[2])**p[3])
 specs={'single_exp':(e1,[.75,.25,80],[0,0,.001],[3,3,3000]),'double_exp':(e2,[.65,.15,10,.2,100],[0,0,.001,0,.001],[3,3,3000,3,3000]),'stretched_exp':(stretched,[.75,.25,80,.8],[0,0,.001,.2],[3,3,3000,2])}
 pred={'constant':np.full_like(x,np.mean(yn[train][-10:]))}
 for n,(fn,p,lo,hi) in specs.items():
  fit=least_squares(lambda v:fn(v,x[train])-yn[train],p,bounds=(lo,hi),max_nfev=3000)
  if not fit.success:raise RuntimeError('fit failed '+n)
  pred[n]=fn(fit.x,x)
 return dict(status='evaluated',metric_units='percentage points initial force',training_seconds=[630,710],holdout_seconds=[711,900],metrics={k:metric(100*v[test],100*yn[test]) for k,v in pred.items()})
# Muscle test: subject-held-out robust fitting vs fixed-radial model; measured fascicle
# length input, measured thickness output; no predictions for real workout without measurement.
def muscle_fold(data,sid):
 subj,ms,cond,x,y=data;te=subj==sid;tr=~te
 pred={'constant':np.zeros(te.sum()),'fixed_radial':.5*x[te],'robust_muscle_exponent':np.zeros(te.sum()),'robust_condition_model':np.zeros(te.sum())}
 mte=ms[te];xt=x[te];ct=cond[te]
 for m in sorted(set(ms)):
  train=tr&(ms==m);test=mte==m
  a=least_squares(lambda b:b[0]*x[train]-y[train],[.5],bounds=([-2],[2]),loss='huber',f_scale=.04)
  assert a.success
  pred['robust_muscle_exponent'][test]=a.x[0]*xt[test]
  D=np.column_stack((np.ones(train.sum()),x[train],cond[train],x[train]*cond[train]))
  DT=np.column_stack((np.ones(test.sum()),xt[test],ct[test],xt[test]*ct[test]))
  # fixed ridge, robust data fitting; penalty not fitted on held-out subjects.
  b=least_squares(lambda z:np.r_[D@z-y[train],np.sqrt(.05)*z[1:]],np.zeros(4),loss='huber',f_scale=.04)
  assert b.success
  pred['robust_condition_model'][test]=DT@b.x
 obs=100*np.expm1(y[te]);return dict(status='evaluated',metric_units='thickness change percentage points',metrics={k:metric(100*np.expm1(v),obs) for k,v in pred.items()})
# Ligament held-out donor: cross-sectional area estimated from length + tissue class,
# compared with tissue median/mean. No material behavior, safe load or rupture prediction.
def ligament_fold(frame,donor):
 tr=frame[frame.donor!=donor];te=frame[frame.donor==donor];metrics={}
 for target in ['ultrasound_area_mm2','micrometer_area_mm2']:
  a=tr.dropna(subset=[target,'length_mm']);b=te.dropna(subset=[target,'length_mm'])
  assert len(b)>0 and np.all(a[target]>0) and np.all(b[target]>0)
  cats=['ACL','PCL','MCL','LCL'];avg={t:float(a[a.tissue==t][target].mean()) for t in cats};med={t:float(a[a.tissue==t][target].median()) for t in cats}
  # log-linear class intercepts plus one shared within-tissue log-length slope, fixed ridge.
  centers={t:float(np.log(a[a.tissue==t].length_mm).mean()) for t in cats}
  def design(df):
   return np.column_stack([np.array(df.tissue==t,float) for t in cats]+[np.log(df.length_mm.to_numpy())-np.array([centers[t] for t in df.tissue])])
  D=design(a);coef=np.linalg.solve(D.T@D+np.diag([1e-9]*4+[.2]),D.T@np.log(a[target].to_numpy()))
  pred={'tissue_mean':[avg[t] for t in b.tissue],'tissue_median':[med[t] for t in b.tissue],'length_tissue_ridge':np.exp(design(b)@coef)}
  metrics[target]={k:metric(v,b[target].to_numpy()) for k,v in pred.items()}
 return dict(status='evaluated',metric_units='mm^2',metrics=metrics)
# Freeze job registry before evaluating; source checks against earlier manifests/results supplied.
jobs=[]
def add(family,fn,*args):jobs.append((f'B001-{len(jobs)+1:03d}',family,fn,args))
for protocol in protocols:
 for i in range(5):
  for n in [16,32,64,128]:add('cartilage_coupled_solid_fluid',consolidation,i,n,protocol)
add('heterogeneous_permeability',heterogeneous)
wb=openpyxl.load_workbook(root/'padua-tendon.xlsx',read_only=True,data_only=True)
for name in ['SR flexor','SR extensor']:
 s=wb[name];heads=list(s.iter_rows(min_row=1,max_row=3,values_only=True));cols=[i for i,v in enumerate(heads[0]) if v is not None]
 assert all(heads[1][i]=='1-2-3 ramps' and heads[2][i]=='Time, s' and heads[2][i+1]=='Fz, gf' for i in cols)
 vals={i:([],[]) for i in cols}
 for row in s.iter_rows(min_row=4,values_only=True):
  for i in cols:
   a,b=row[i:i+2]
   if isinstance(a,(int,float)) and isinstance(b,(int,float)):vals[i][0].append(a);vals[i][1].append(b)
 for i in cols:add('tendon_'+name.split()[1],tendon,np.array(vals[i][0]),np.array(vals[i][1]))
wb.close()
rows=list(csv.DictReader(open(root/'kelp-isometric.csv',encoding='utf-8-sig')))
usable=[r for r in rows if r['flc_percent'] not in ('','NA','NaN') and r['thc_percent'] not in ('','NA','NaN')]
subj=np.array([r['subject'] for r in usable]);ms=np.array([r['muscle'] for r in usable]);cond=np.array([float(r['condition'])/100 for r in usable]);x=-np.log(1+np.array([float(r['flc_percent'])/100 for r in usable]));y=np.log(1+np.array([float(r['thc_percent'])/100 for r in usable]))
finite(x);finite(y);assert len(set(subj))==33 and len(x)==255
for sid in sorted(set(subj)):add('muscle_subject_holdout',muscle_fold,(subj,ms,cond,x,y),sid)
p=root/'ashton-ligaments.xlsx';assert hashlib.md5(p.read_bytes()).hexdigest()=='77aa5a846820a1cdd74aba440e75336e'
raw=pd.read_excel(p,sheet_name='Dataset',header=None);fr=raw[raw[6].isin(['ACL','PCL','MCL','LCL'])][[0,6,11,12,26]].copy();fr.columns=['donor','tissue','length_mm','ultrasound_area_mm2','micrometer_area_mm2']
for c in fr.columns[2:]:fr[c]=pd.to_numeric(fr[c],errors='coerce')
assert len(fr)==32 and fr.donor.nunique()==8
for donor in sorted(fr.donor.unique()):add('ligament_donor_holdout',ligament_fold,fr,donor)
assert len(jobs)==120
print('Registry frozen:',collections.Counter(x[1] for x in jobs),flush=True)
def run(job):
 ident,fam,fn,args=job
 try:r=fn(*args)
 except Exception as e:r=dict(status='error',exception=type(e).__name__,message=str(e))
 return dict(id=ident,family=fam,**r)
# Registry and append-only checkpoint before reduction. No source participant IDs exported.
registry=dict(batch='B001',code_sha256=hashfile(pathlib.Path(__file__)),source_sha256=source_hashes,
 cases=[dict(id=i,family=f,parameters=list(a) if f=='cartilage_coupled_solid_fluid' else None) for i,f,fn,a in jobs])
regpath=out.with_name('batch_001_120_registry.json')
regpath.write_text(json.dumps(registry,indent=2)+'\n')
check=out.with_name('batch_001_120_checkpoint.jsonl')
completed=[]
with check.open('w') as ck, concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
 ck.write(json.dumps({'registry_sha256':hashfile(regpath)})+'\n');ck.flush()
 for future in concurrent.futures.as_completed([ex.submit(run,j) for j in jobs]):
  r=future.result();ck.write(json.dumps(r,allow_nan=False)+'\n');ck.flush();completed.append(r)
results=sorted(completed,key=lambda r:r['id'])
assert len(results)==120 and len(set(r['id'] for r in results))==120
counts=collections.Counter(r['status'] for r in results);families={}
for fam in sorted(set(r['family'] for r in results)):
 a=[r for r in results if r['family']==fam];families[fam]=dict(cases=len(a),status_counts=dict(collections.Counter(r['status'] for r in a)))
 # Aggregate metric per case/fold equally, not measured population estimate.
 valid=[r for r in a if r['status']=='evaluated']
 if valid:
  if fam=='ligament_donor_holdout':
   families[fam]['mean_fold_mae']={t:{k:float(np.mean([r['metrics'][t][k]['mae'] for r in valid])) for k in valid[0]['metrics'][t]} for t in valid[0]['metrics']}
  else:families[fam]['mean_fold_mae']={k:float(np.mean([r['metrics'][k]['mae'] for r in valid])) for k in valid[0]['metrics']}
report=dict(batch='B001',total_cases=len(results),status_counts=dict(counts),family_summary=families,workers=workers,source_sha256=source_hashes,registry_sha256=hashfile(regpath),results=results,limitations='61 numerical verification cases and 59 retrospective evaluations on previously used empirical datasets. Same parameterized solver and cohort folds are not independent scientific discoveries. Evaluated does not imply validated; no tissue injury, clinical or app use. Prior data exposure makes all empirical model comparisons exploratory.')
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps(dict(counts=counts,families=families),indent=2),flush=True)
