"""Exploratory, noncommercial REHAB24-6 squat form benchmark.
No participant-level outputs, model weights, motion clips or app integration.
Usage: python benchmark_006.py SEGMENTATION_CSV EX6_NPY_DIR OUTPUT_JSON
Dataset: https://doi.org/10.5281/zenodo.13305826, CC BY-NC 4.0, stated research-use limits.
"""
import hashlib,json,sys,pathlib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, roc_auc_score, accuracy_score
from sklearn.model_selection import LeaveOneGroupOut

csv, directory, out=sys.argv[1:]
assert hashlib.md5(open(csv,'rb').read()).hexdigest()=='90b8fbd7445dd050bf27b17126c78fbe'
d=pd.read_csv(csv,sep=';')
d=d[(d.exercise_id==6)&(d.mocap_erroneous==0)].copy()
assert len(d)==191 and d.person_id.nunique()==9
assert not d.duplicated(['video_id','repetition_number']).any()

def angle(a,b):
    denom=np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)
    assert (denom>1e-8).all()
    return np.degrees(np.arccos(np.clip(np.sum(a*b,axis=1)/denom,-1,1)))

def features(x):
    assert x.ndim==3 and x.shape[1:]==(26,3) and np.isfinite(x).all()
    # Source skeleton: Hips=0, Spine1=2, Neck=3, L hip/knee/ankle=16/17/18,
    # R hip/knee/ankle=21/22/23. Y is vertical.
    lk=180-angle(x[:,16]-x[:,17],x[:,18]-x[:,17])
    rk=180-angle(x[:,21]-x[:,22],x[:,23]-x[:,22])
    trunk=x[:,3]-x[:,0]
    lh=180-angle(trunk,x[:,17]-x[:,16])
    rh=180-angle(trunk,x[:,22]-x[:,21])
    tilt=angle(trunk,np.tile([0.,1.,0.],(len(x),1)))
    leg=np.median((np.linalg.norm(x[:,16]-x[:,17],axis=1)+np.linalg.norm(x[:,17]-x[:,18],axis=1)+np.linalg.norm(x[:,21]-x[:,22],axis=1)+np.linalg.norm(x[:,22]-x[:,23],axis=1))/2)
    p=lambda a:float(np.percentile(a,95))
    return [p((lk+rk)/2),p(abs(lk-rk)),p((lh+rh)/2),p(abs(lh-rh)),p(tilt),
            float((np.percentile(x[:,0,1],95)-np.percentile(x[:,0,1],5))/leg)]

def run(one_based=True):
    cache={}; X=[]
    for r in d.itertuples():
        if r.video_id not in cache:
            a=np.load(pathlib.Path(directory)/(r.video_id+'-30fps.npy'),allow_pickle=False)
            assert a.shape[1:]==(26,4)
            assert np.allclose(a[:,:,3],1)
            cache[r.video_id]=a[:,:,:3]
        a=cache[r.video_id]
        start=int(r.first_frame)-(1 if one_based else 0)
        end=int(r.last_frame)+(0 if one_based else 1)
        assert 0<=start<end<=len(a) and end-start>=10
        X.append(features(a[start:end]))
    X=np.array(X); y=d.correctness.to_numpy(); groups=d.person_id.to_numpy()
    res={}
    for name,cols in [('depth_only',[0]),('six_kinematic_features',list(range(6)))]:
        hard=np.zeros(len(y),dtype=int); prob=np.zeros(len(y))
        for tr,te in LeaveOneGroupOut().split(X,y,groups):
            assert not set(groups[tr])&set(groups[te])
            model=make_pipeline(StandardScaler(),LogisticRegression(class_weight='balanced',max_iter=1000,C=1.0))
            model.fit(X[tr][:,cols],y[tr]); hard[te]=model.predict(X[te][:,cols]); prob[te]=model.predict_proba(X[te][:,cols])[:,1]
        cm=confusion_matrix(y,hard,labels=[0,1])
        res[name]=dict(accuracy=float(accuracy_score(y,hard)),balanced_accuracy=float(balanced_accuracy_score(y,hard)),auc=float(roc_auc_score(y,prob)),confusion_matrix_actual_rows_predicted_cols_0_1=cm.tolist(),incorrect_labeled_correct=int(cm[0,1]),incorrect_count=int(cm[0].sum()))
        # Fixed exploratory score thresholds, not calibrated probabilities.
        # No threshold is selected from the held-out findings for deployment.
        res[name]['abstention_sweep']=[]
        for threshold in [.5,.8,.9,.95]:
            accept=prob>=threshold
            reject=prob<=1-threshold
            decisions=accept|reject
            res[name]['abstention_sweep'].append(dict(accept_score=threshold,decisions=int(decisions.sum()),
                coverage=float(decisions.mean()),accepted_correct=int((accept&(y==1)).sum()),
                accepted_incorrect=int((accept&(y==0)).sum()),abstained=int((~decisions).sum())))
    return res

result=dict(dataset='10.5281/zenodo.13305826',exercise='unweighted rehabilitation squat',participants=9,repetitions=len(d),class_counts={str(k):int(v) for k,v in d.correctness.value_counts().items()},excluded_mocap_error=4,primary_one_based_inclusive=run(),alternate_zero_based_inclusive=run(False),limitation='Exploratory subject-held-out discrimination of binary source labels; no independent review of app animations, fault labels, injury inference, or commercial deployment. No tuning, weights or raw trajectories exported. Small sample and single dataset.')
open(out,'w').write(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps(result,indent=2))
