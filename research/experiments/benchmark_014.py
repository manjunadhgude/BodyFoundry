"""Specimen-held-out coupled-load and nonlinear knee-response benchmark.
Usage: python benchmark_014.py KRLM_ARCHIVE_ZIP OUTPUT_JSON
No anatomical mesh registration, tissue stress prediction or exercise recommendation.
"""
import sys,zipfile,io,re,json,hashlib, pathlib
import numpy as np
archive,out=map(pathlib.Path,sys.argv[1:])
grid=np.arange(10.,111.,5.)
channels=['AA_deg','IE_deg','AP_mm','PD_mm','ML_mm']
# First ascending crossings between 10 and 110 deg after last return below 10 before reaching 110.
# Select a single forward branch rather than sort flexion and merge descent/extension.
def sample(x):
    assert x.ndim==2 and x.shape[1]==6 and np.isfinite(x).all()
    a=x[:,0];end=np.flatnonzero(a>=grid[-1])
    if not len(end):return None
    end=int(end[0]);start=np.flatnonzero(a[:end]<=grid[0])
    if not len(start):return None
    start=int(start[-1]);x=x[start:end+1];a=x[:,0]
    vals=[]
    for target in grid:
        i=np.flatnonzero((a[:-1]<=target)&(a[1:]>=target)&(a[1:]>a[:-1]))
        if not len(i):return None
        i=int(i[0]);w=(target-a[i])/(a[i+1]-a[i]);vals.append(x[i,1:]+w*(x[i+1,1:]-x[i,1:]))
    return np.array(vals)
# Synthetic branch sanity: distinguish first ascending from second, and exclude descending.
test=np.array([[0,0,0,0,0,0],[120,120,240,360,480,600],[0,1000,1000,1000,1000,1000]])
assert np.allclose(sample(test),grid[:,None]*np.arange(1,6))
def metrics(a,b):
    r=np.asarray(a)-np.asarray(b)
    return dict(rmse_by_channel=dict(zip(channels,np.sqrt(np.mean(r*r,axis=0)).tolist())),mae_by_channel=dict(zip(channels,np.mean(abs(r),axis=0).tolist())),max_absolute_by_channel=dict(zip(channels,np.max(abs(r),axis=0).tolist())))
legs={};rejected=[];nrows=0;counts={'passive':0,'mono':0,'combined':0}
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    for n in z.namelist():
        if not n.endswith('.txt'):continue
        m=re.fullmatch(r'Leg(\d\d)/KRLM_Leg\1_IT-BO_\d{8}_(PHR|LHR)-(.+)\.txt',n);assert m,n
        leg,kind,condition=m.groups();x=np.loadtxt(io.BytesIO(z.read(n)));nrows+=len(x)
        s=sample(x)
        if kind=='PHR':kind='passive'
        else:
            condition=re.sub(r'_rep\d+$','',condition)
            kind='combined' if condition.count('_')>2 else 'mono'
        counts[kind]+=1
        if s is None:rejected.append(n);continue
        legs.setdefault(leg,{'passive':{},'mono':{},'combined':{}})[kind].setdefault(condition,[]).append(s)
for d in legs.values():
    for kind in d:
        d[kind]={k:np.median(np.array(v),axis=0) for k,v in d[kind].items()}
def load_pair(x):
    a,s,num=x.split('_');return a,float(num)*(1 if s=='p' else -1)
def linear_fit(mono,baseline,axis,sign=None):
    xs=[];ys=[]
    for c,a in mono.items():
        ax,x=load_pair(c)
        if ax==axis and (sign is None or x*sign>0):xs.append(x);ys.append(a-baseline)
    xs=np.array(xs);ys=np.array(ys)
    if not len(xs):return None
    return np.einsum('i,ijk->jk',xs,ys)/(xs@xs)
# Every model trained without combined measurements from the target leg.
# Nonlinear mono basis fixed a priori: normalized x, x^2, x*abs(x), x^3.
# Ridge fits per angle/channel (no cross-unit loss); penalize nonlinear terms only.
scale={'Fx':100.,'Fy':100.,'Fz':100.,'Mx':10.,'My':10.}
def features(x):
    return np.array([x,x*x,x*abs(x),x*x*x])
def mono_poly(mono,b,axis):
    xs=[];ys=[]
    for c,a in mono.items():
        ax,x=load_pair(c)
        if ax==axis:xs.append(features(x/scale[axis]));ys.append(a-b)
    X=np.asarray(xs);Y=np.array(ys)
    if not len(X):return None
    # No tuning on combined observations.
    p=np.diag([1e-8,.10,.10,.10])
    return np.linalg.solve(X.T@X+p,X.T@Y.reshape(len(X),-1)).reshape(4,len(grid),len(channels))
def poly_pred(coeff,x,axis):
    return np.einsum('i,ijk->jk',features(x/scale[axis]),coeff)
# Interaction terms vanish when either load is zero; cannot learn these from mono data.
# In this dataset combined conditions are ONLY negative Fy and +/- My.
def coupling_x(f,m):return np.array([f/100*m/10,f/100*abs(m/10)])
assert np.all(features(0.)==0) and np.all(coupling_x(0.,10.)==0) and np.all(coupling_x(-100.,0.)==0)
baseline={leg:np.median(np.array(list(d['passive'].values())),axis=0) for leg,d in legs.items()}
assert counts=={'passive':18,'mono':159,'combined':12} and not rejected
records=[]
for leg,d in sorted(legs.items()):
    b=baseline[leg]
    for c,obs in sorted(d['combined'].items()):
        p=c.split('_');k1='_'.join(p[:3]);k2='_'.join(p[3:]);ax1,x1=load_pair(k1);ax2,x2=load_pair(k2)
        assert ax1=='Fy' and ax2=='My' and x1<0 and k1 in d['mono'] and k2 in d['mono']
        preds={'passive':b,
           'linear_additive':b+x1*linear_fit(d['mono'],b,ax1)+x2*linear_fit(d['mono'],b,ax2),
           'exact_additive':d['mono'][k1]+d['mono'][k2]-b,
           'nonlinear_additive':b+poly_pred(mono_poly(d['mono'],b,ax1),x1,ax1)+poly_pred(mono_poly(d['mono'],b,ax2),x2,ax2)}
        records.append(dict(leg=leg,condition=c,obs=obs,f=x1,m=x2,preds=preds))
assert len(records)==12 and len(set(r['leg'] for r in records))==3
# Identifiability: every mono trial has product f*m=0, so the interaction block is rank zero.
mono_design=np.array([coupling_x(x if a=='Fy' else 0.,x if a=='My' else 0.) for d in legs.values() for a,x in map(load_pair,d['mono'])])
assert np.linalg.matrix_rank(mono_design)==0
def fit_coupling(train,base,mode):
    X=np.array([coupling_x(r['f'],r['m']) for r in train])
    if mode=='signed':X=X[:,:1]
    Y=np.array([r['obs']-r['preds'][base] for r in train])
    assert np.linalg.matrix_rank(X)==X.shape[1]
    # Fixed ridge coefficient; does not use test leg outcomes.
    B=np.linalg.solve(X.T@X+np.eye(X.shape[1])*.5,X.T@Y.reshape(len(X),-1))
    return B.reshape(X.shape[1],len(grid),len(channels))
evaluated=[];folds=[];support_audit=[]
for leg in sorted({r['leg'] for r in records}):
    train=[r for r in records if r['leg']!=leg];test=[r for r in records if r['leg']==leg]
    assert len(train)==8 and len(test)==4 and all(r['leg']!=leg for r in train)
    fold=dict(test_leg=leg,training_combined_legs=sorted({r['leg'] for r in train}),training_combined_trials=len(train),test_trials=len(test))
    folds.append(fold)
    for r in test:
        p=dict(r['preds'])
        for base in ['linear_additive','nonlinear_additive','exact_additive']:
            for mode in ['signed','asymmetric']:
                B=fit_coupling(train,base,mode);x=coupling_x(r['f'],r['m'])
                if mode=='signed':x=x[:1]
                p[base+'_coupled_'+mode]=p[base]+np.einsum('i,ijk->jk',x,B)
        # Passive-calibrated transfer: no target-leg loaded data at all.
        # Average each other leg's mono model (including those without combined experiments).
        others=[k for k in legs if k!=leg]
        support=[]
        for k in others:
            d=legs[k]['mono'];ranges={a:[v for c in d for ax,v in [load_pair(c)] if ax==a] for a in ('Fy','My')}
            if all(min(ranges[a])<=x<=max(ranges[a]) for a,x in [('Fy',r['f']),('My',r['m'])]):support.append(k)
        support_audit.append({'leg':leg,'condition':r['condition'],'supported_training_legs':support,'excluded_training_legs':[k for k in others if k not in support]})
        assert support
        for model in ['linear','nonlinear']:
            terms=[];supported_terms=[]
            for k in others:
                d=legs[k]['mono'];b=baseline[k]
                if model=='linear':
                    a=linear_fit(d,b,'Fy');c=linear_fit(d,b,'My')
                    if a is not None and c is not None:
                        term=r['f']*a+r['m']*c;terms.append(term)
                        if k in support:supported_terms.append(term)
                else:
                    a=mono_poly(d,b,'Fy');c=mono_poly(d,b,'My')
                    if a is not None and c is not None:
                        term=poly_pred(a,r['f'],'Fy')+poly_pred(c,r['m'],'My');terms.append(term)
                        if k in support:supported_terms.append(term)
            assert len(terms)==5
            p['passive_calibrated_transfer_'+model]=baseline[leg]+np.mean(terms,axis=0)
            p['support_filtered_transfer_'+model]=baseline[leg]+np.mean(supported_terms,axis=0)
        evaluated.append(dict(leg=leg,condition=r['condition'],obs=r['obs'],preds=p))
models=list(evaluated[0]['preds'])
def aggregate(rs):
    return {m:metrics(np.concatenate([r['preds'][m] for r in rs]),np.concatenate([r['obs'] for r in rs])) for m in models}
# Model-family diagnostic on 157 mono conditions; no combined tuning.
mono_errors={'linear':[],'nonlinear':[]}
for leg,d in legs.items():
    b=baseline[leg]
    for c,obs in d['mono'].items():
        a,x=load_pair(c);train={k:v for k,v in d['mono'].items() if k!=c}
        lf=linear_fit(train,b,a);pf=mono_poly(train,b,a)
        if lf is None or pf is None:continue
        mono_errors['linear'].append(b+x*lf-obs)
        mono_errors['nonlinear'].append(b+poly_pred(pf,x,a)-obs)
assert len(mono_errors['linear'])==157
def compact(v):
    if isinstance(v,float):return round(v,8)
    if isinstance(v,dict):return {k:compact(x) for k,x in v.items()}
    if isinstance(v,list):return [compact(x) for x in v]
    return v
summary={'source_doi':'10.6092/unibo/amsacta/9129','source_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'trial_counts':counts,'data_rows':nrows,'grid_deg':grid.tolist(),
    'mono_interaction_design_rank':int(np.linalg.matrix_rank(mono_design)),'combined_design_rank_by_fold':[int(np.linalg.matrix_rank(np.array([coupling_x(r['f'],r['m']) for r in records if r['leg']!=f['test_leg']]))) for f in folds],
    'folds':folds,'transfer_support_audit':support_audit,'aggregate_combined':aggregate(evaluated),
    'per_leg':{leg:aggregate([r for r in evaluated if r['leg']==leg]) for leg in sorted({r['leg'] for r in evaluated})},
    'per_trial':[{'leg':r['leg'],'condition':r['condition'],'rmse_by_model':{m:metrics(r['preds'][m],r['obs'])['rmse_by_channel'] for m in models}} for r in evaluated],
    'mono_leave_one_condition_out':{k:metrics(np.concatenate(v),np.zeros_like(np.concatenate(v))) for k,v in mono_errors.items()},
    'scope':'Leg-held-out combined response with target mono/passive calibration except transfer models, which use target passive only. No donor-independent claim (mapping unknown); 3 legs, 12 combined trials; correlated angle samples. No geometry registration, forces in living squat, muscle/tissue mechanics or form validation.'}
assert np.isfinite(np.array([x for m in summary['aggregate_combined'].values() for x in m['rmse_by_channel'].values()])).all()
out.write_text(json.dumps(compact(summary),separators=(',',':'),allow_nan=False)+'\n')
print('mono rank',summary['mono_interaction_design_rank'],'combined rank',summary['combined_design_rank_by_fold'])
for name,m in summary['aggregate_combined'].items():
    print(name,*[round(v,3) for v in m['rmse_by_channel'].values()])
for leg,rr in summary['per_leg'].items():
    print('leg',leg)
    for name,m in rr.items():print(' ',name,*[round(v,3) for v in m['rmse_by_channel'].values()])
print('mono', {k:{n:round(v,3) for n,v in d['rmse_by_channel'].items()} for k,d in summary['mono_leave_one_condition_out'].items()})
