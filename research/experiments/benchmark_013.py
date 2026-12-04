"""Held-out load-response benchmark on processed experimental KRLM knee kinematics.
Usage: python benchmark_013.py KRLM_ARCHIVE_ZIP OUTPUT_JSON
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
all_errors={name:[] for name in ('passive_only','additive_exact_mono','additive_linear_mono','additive_sign_specific_linear')}
mono_errors={name:[] for name in ('passive_only','linear_mono_leave_one_load_out','sign_specific_linear_leave_one_load_out')}
rows=[];mono_rows=[];passive={};repeat=[]
for leg,d in sorted(legs.items()):
    if not d['passive']:continue
    b=np.median(np.array(list(d['passive'].values())),axis=0)
    passive[leg]={'replicates':len(d['passive']),'relative_excursion_by_channel':dict(zip(channels,np.ptp(b,axis=0).tolist())),'endpoints':{'at_10_deg':b[0].tolist(),'at_110_deg':b[-1].tolist()}}
    if len(d['passive'])>1:
        for k,a in d['passive'].items():
            other=np.median(np.array([v for kk,v in d['passive'].items() if kk!=k]),axis=0)
            repeat.extend(a-other)
    for c,obs in sorted(d['mono'].items()):
        ax,x=load_pair(c);fit=linear_fit({k:v for k,v in d['mono'].items() if k!=c},b,ax)
        if fit is None:continue
        pred=b+x*fit
        signfit=linear_fit({k:v for k,v in d['mono'].items() if k!=c},b,ax,sign=x)
        # Use pooled fit if no other same-sign condition exists; record fallback.
        signpred=b+x*(fit if signfit is None else signfit)
        for name,v in [('passive_only',b),('linear_mono_leave_one_load_out',pred),('sign_specific_linear_leave_one_load_out',signpred)]:mono_errors[name].extend(v-obs)
        mono_rows.append({'leg':leg,'load':c,'sign_fallback':signfit is None,'linear':metrics(pred,obs),'sign_specific':metrics(signpred,obs),'passive':metrics(b,obs)})
    # All combined trials held out. No combined-condition fit or tuning.
    for c,obs in sorted(d['combined'].items()):
        p=c.split('_');k1='_'.join(p[:3]);k2='_'.join(p[3:]);ax1,x1=load_pair(k1);ax2,x2=load_pair(k2)
        if k1 not in d['mono'] or k2 not in d['mono']:
            rejected.append(f'Leg{leg}/{c}: exact matching mono trial unavailable');continue
        f1=linear_fit(d['mono'],b,ax1);f2=linear_fit(d['mono'],b,ax2)
        preds={'passive_only':b,'additive_exact_mono':d['mono'][k1]+d['mono'][k2]-b,'additive_linear_mono':b+x1*f1+x2*f2,'additive_sign_specific_linear':b+x1*linear_fit(d['mono'],b,ax1,sign=x1)+x2*linear_fit(d['mono'],b,ax2,sign=x2)}
        for name,pred in preds.items():all_errors[name].extend(pred-obs)
        rows.append({'leg':leg,'load':c,'metrics':{name:metrics(pred,obs) for name,pred in preds.items()}})
def aggregate(e):
    a=np.array(e);return metrics(a,np.zeros_like(a))
summary={'source_doi':'10.6092/unibo/amsacta/9129','source_license':'CC BY 4.0','source_archive_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'data_rows':nrows,'trial_counts':counts,'legs':len(legs),'flexion_grid_deg':grid.tolist(),'excluded':rejected,'passive_metrics_by_leg':passive,'held_out_passive_repeats':{'trials':sum(v['replicates'] for v in passive.values() if v['replicates']>1),'metrics':aggregate(repeat)},'mono_leave_one_load_out':{'trials':len(mono_rows),'aggregate':{k:aggregate(v) for k,v in mono_errors.items()},'per_trial':[{'leg':r['leg'],'load':r['load'],'sign_fallback':r['sign_fallback'],**{k:r[k]['rmse_by_channel'] for k in ('linear','sign_specific','passive')}} for r in mono_rows]},'combined_holdout':{'trials':len(rows),'aggregate':{k:aggregate(v) for k,v in all_errors.items()},'per_trial':[{'leg':r['leg'],'load':r['load'],'rmse_by_model':{k:v['rmse_by_channel'] for k,v in r['metrics'].items()}} for r in rows]},'limits':'Processed and anatomically scaled/realigned cadaver data, baseline compression 50N; no matching geometry in archive, no tissue strain, no in-vivo squat prediction, no expert-reviewed animation. Conditions are tibial external load signs; output is femur relative to tibia. Only single-session specimen-specific models, not generalization to other persons.'}
def compact(v):
    if isinstance(v,float):return round(v,8)
    if isinstance(v,dict):return {k:compact(x) for k,x in v.items()}
    if isinstance(v,list):return [compact(x) for x in v]
    return v
out.write_text(json.dumps(compact(summary),separators=(',',':'),allow_nan=False)+'\n')
print(json.dumps({k:summary[k] for k in ['source_archive_sha256','data_rows','trial_counts','legs','excluded','held_out_passive_repeats']},indent=2))
for a in ['mono_leave_one_load_out','combined_holdout']:
 print(a,summary[a]['trials'],json.dumps(summary[a]['aggregate'],indent=2))
