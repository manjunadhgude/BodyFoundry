"""Research-only contact detection benchmark against GroundLink raw force plates.
Usage: python benchmark_009.py DIRECTORY OUTPUT_JSON
Requires ezc3d, numpy. No raw data or participant records published.
"""
import json,sys,pathlib,hashlib
import numpy as np
import ezc3d
from scipy.signal import savgol_filter
folder=pathlib.Path(sys.argv[1]);out=pathlib.Path(sys.argv[2])
files=sorted(folder.glob('s001*')) 
files=[p for p in files if p.suffix=='.c3d' and any(x in p.name for x in ['_squat_','_walk_','_balletsmalljump_'])]
assert len(files)==9
# GroundLink authors' process_force.py: subject s001 squat L=1, R=2;
# walk L=1+3, R=2; balletsmalljump L=2, R=3. Only assess when foot markers lie on assigned plate area.
# Prespecified engineering heuristics, NOT clinical/safety recommendations.
HEIGHT=20.0; SPEED=100.0; FORCE=20.0
records=[]; audit=[]
for path in files:
    c=ezc3d.c3d(str(path),extract_forceplat_data=True)
    rate=float(c['parameters']['POINT']['RATE']['value'][0]); arate=float(c['parameters']['ANALOG']['RATE']['value'][0])
    assert rate==250 and arate==2000 and c['parameters']['POINT']['UNITS']['value'][0]=='mm'
    names=[x.strip() for x in c['parameters']['POINT']['LABELS']['value']]
    points=c['data']['points'];n=points.shape[2]
    platforms=c['data']['platform']; assert len(platforms)==5
    f=[]
    for p in platforms:
        assert p['force'].shape==(3,n*8) and p['unit_force'].strip()=='N'
        assert np.allclose(p['corners'][2],0)
        # Plate z is vertical. Absolute sign accommodates reaction/load convention;
        # aggregate raw 2kHz samples into their corresponding 250Hz motion frame.
        f.append(np.abs(p['force'][2].reshape(n,8).mean(axis=1)))
    f=np.array(f)
    task='squat' if '_squat_' in path.name else ('walk' if '_walk_' in path.name else 'jump')
    pair={'squat':((0,),(1,)),'walk':((0,2),(1,)),'jump':((1,),(2,))}[task]
    by={}
    for side,plate_ids in zip(['l','r'],pair):
        ids=[names.index('QTMMod_'+side+'_foot_'+k) for k in ['heel','toe']]
        raw=points[:3,ids,:].transpose(2,1,0)
        valid=np.isfinite(raw).all(axis=(1,2)) & (points[3,ids,:]>=0).all(axis=0)
        # Safely reject missing windows, not fabricate markers.
        smooth=raw.copy(); speed=np.full((n,2),np.nan)
        for j in range(2):
            for dim in range(3):
                vals=raw[:,j,dim]
                good=np.isfinite(vals)&valid
                assert good.sum()>50
                filled=np.interp(np.arange(n),np.flatnonzero(good),vals[good])
                smooth[:,j,dim]=savgol_filter(filled,11,2)
        # Valid only when entire 11-frame smoothing and derivative support is valid.
        support=np.convolve(valid.astype(int),np.ones(13,dtype=int),mode='same')==13
        speed=np.linalg.norm(np.gradient(smooth,1/rate,axis=0),axis=2)
        covered=np.zeros(n,dtype=bool)
        for k in plate_ids:
            corners=platforms[k]['corners']; lo=corners[:2].min(axis=1);hi=corners[:2].max(axis=1)
            inside=((raw[:,:,:2]>=lo)&(raw[:,:,:2]<=hi)).all(axis=(1,2))
            covered|=inside
        eligible=support&covered
        # The relative height baseline is estimated only from marker positions,
        # not force labels; offline trial-wide calibration.
        low=np.percentile(smooth[support,:,2],5,axis=0)
        h=(smooth[:,:,2]-low)<=HEIGHT
        v=speed<=SPEED
        ref=(f[list(plate_ids)].sum(axis=0)>=FORCE)
        pred={'height_only':h.any(axis=1),'speed_only':v.any(axis=1),'height_and_speed':(h&v).any(axis=1)}
        records.append((task,eligible,ref,pred))
        by[side]={'eligible':int(eligible.sum()),'positive':int((ref&eligible).sum()),'negative':int((~ref&eligible).sum()),'total_frames':n,'plate_force_N_p95':float(np.percentile(f[list(plate_ids)].sum(axis=0),95))}
    audit.append(dict(trial=task,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),feet=by))
def summarize(task):
    subset=[x for x in records if task=='all' or x[0]==task]
    y=np.concatenate([ref[mask] for _,mask,ref,_ in subset])
    summary={'evaluated_foot_frames':len(y),'positive':int(y.sum()),'negative':int((~y).sum()),'methods':{}}
    for m in ['height_only','speed_only','height_and_speed']:
        p=np.concatenate([pred[m][mask] for _,mask,_,pred in subset])
        tp=int((y&p).sum());tn=int((~y&~p).sum());fp=int((~y&p).sum());fn=int((y&~p).sum())
        summary['methods'][m]=dict(tp=tp,tn=tn,fp=fp,fn=fn,accuracy=(tp+tn)/len(y),sensitivity=tp/(tp+fn) if tp+fn else None,specificity=tn/(tn+fp) if tn+fp else None,precision=tp/(tp+fp) if tp+fp else None)
    h=np.concatenate([pred['height_only'][mask] for _,mask,_,pred in subset])
    v=np.concatenate([pred['speed_only'][mask] for _,mask,_,pred in subset])
    # An uncertainty-aware variant: require agreement, otherwise abstain.
    contact=h&v;noncontact=~h&~v;decided=contact|noncontact
    summary['agreement_with_abstention']=dict(decided=int(decided.sum()),abstained=int((~decided).sum()),
        coverage=float(decided.mean()),incorrect_contact=int((contact&~y).sum()),
        incorrect_noncontact=int((noncontact&y).sum()),accepted_contact=int(contact.sum()),accepted_noncontact=int(noncontact.sum()))
    return summary
result={'source':'GroundLink https://csr.bu.edu/groundlink/ (Han et al. 2023)','participants':1,'trials':9,'marker_rate_hz':250,'force_rate_hz':2000,'thresholds':dict(height_mm=HEIGHT,speed_mm_s=SPEED,force_N=FORCE),'results':{t:summarize(t) for t in ['all','squat','walk','jump']},'trial_audit':audit,'limit':'Single-person exploratory offline comparison, force-based reference only when heel and toe markers are within an assigned force-plate footprint. No true anatomical contact surface, sole pressure distribution, collision geometry, or clinical validation.'}
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(result['results'],indent=2))
