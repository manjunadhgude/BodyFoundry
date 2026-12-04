"""Test V20's affine thickness proxy against human isometric ultrasound observations.
Kelp et al. (2023) Figshare 10.6084/m9.figshare.23164502 v1.
Research only; width and true 3D deformation are not observed here.
"""
import argparse,csv,hashlib,json,math
import numpy as np

def run(path):
    rows=list(csv.DictReader(open(path,encoding='utf-8-sig')))
    usable=[]; missing=0
    for r in rows:
        if r['flc_percent'] in ('','NA','NaN') or r['thc_percent'] in ('','NA','NaN'):
            missing+=1;continue
        s=1+float(r['flc_percent'])/100; t=1+float(r['thc_percent'])/100
        assert s>0 and t>0 and math.isfinite(s) and math.isfinite(t)
        usable.append((r['subject'],r['muscle'],int(r['condition']),s,t))
    subjects=np.array([r[0] for r in usable]); muscle=np.array([r[1] for r in usable])
    condition=np.array([r[2] for r in usable]); s=np.array([r[3] for r in usable]); obs=np.array([r[4] for r in usable])
    assert len(set((r[0],r[1],r[2]) for r in usable))==len(usable)
    x=-np.log(s); y=np.log(obs)
    # Hypothesis: thickness scale s^-beta, unobserved width scale s^(beta-1).
    # The volume product is mathematically one; NOT validation of volume.
    # Predefined models: unchanged, V20 equal radial expansion, global fitted
    # exponent, separate MG/LG exponents. Fit with held-out subject, log error.
    def exponent(idx):
        return float(np.clip(np.dot(x[idx],y[idx])/np.dot(x[idx],x[idx]),-2,2))
    models={'constant_thickness':np.ones(len(s)),
            'v20_equal_radial':s**(-.5),
            'global_anisotropic':np.zeros(len(s)),
            'muscle_specific_anisotropic':np.zeros(len(s)),
            'exploratory_condition_model':np.zeros(len(s))}
    fold_betas=[]
    for sid in sorted(set(subjects)):
        test=subjects==sid;train=~test
        beta=exponent(train); models['global_anisotropic'][test]=s[test]**(-beta)
        by={}
        for m in sorted(set(muscle)):
            subset=test&(muscle==m); b=exponent(train&(muscle==m))
            models['muscle_specific_anisotropic'][subset]=s[subset]**(-b);by[m]=b
        fold_betas.append({'global':beta,**by})
        # Exploratory second-stage extension after inspecting original baselines.
        # Use observed fascicle stretch and relative torque condition only,
        # separately for each muscle. Predict log-thickness change.
        # No subject identifiers or test outcomes used to fit coefficients.
        for m in sorted(set(muscle)):
            a=train&(muscle==m);b=test&(muscle==m)
            c=condition/100
            D=np.column_stack([np.ones(len(s)), x, c, x*c])
            # Fixed ridge penalty (unpenalized intercept) to stabilize collinearity.
            coeff=np.linalg.solve(D[a].T@D[a]+np.diag([0,.05,.05,.05]),D[a].T@y[a])
            models['exploratory_condition_model'][b]=np.exp(D[b]@coeff)
    def metrics(pred,mask):
        # Difference in measured relative thickness change, percentage points.
        err=100*(pred[mask]-obs[mask])
        observed=100*(obs[mask]-1); predicted=100*(pred[mask]-1)
        return {'n':int(mask.sum()),'mae_percentage_points':float(np.abs(err).mean()),
                'rmse_percentage_points':float(np.sqrt((err**2).mean())),
                'bias_percentage_points':float(err.mean()),
                'max_absolute_error_percentage_points':float(np.abs(err).max()),
                'opposite_direction_count':int(np.count_nonzero(observed*predicted<0))}
    allmask=np.ones(len(s),dtype=bool)
    results={name:{'all':metrics(p,allmask),
                   'by_muscle':{m:metrics(p,muscle==m) for m in sorted(set(muscle))},
                   'by_condition':{str(c):metrics(p,condition==c) for c in sorted(set(condition))}}
             for name,p in models.items()}
    for name,p in models.items():
        # Check exactly-preserved hypothetical affine volume product.
        width=1/(s*p);assert np.max(abs(s*p*width-1))<1e-12
        results[name]['hypothetical_volume_ratio_max_numerical_error']=float(np.max(abs(s*p*width-1)))
    return {'source_sha256':hashlib.file_digest(open(path,'rb'),'sha256').hexdigest(),
            'total_rows':len(rows),'missing_rows':missing,'complete_rows':len(s),
            'subjects':len(set(subjects)),'observed_thickness_decrease_count':int((obs<1).sum()),
            'observed_thickness_increase_count':int((obs>1).sum()),
            'fascicle_shortening_with_thickness_decrease_count':int(((s<1)&(obs<1)).sum()),
            'fold_exponent_ranges':{key:[min(r[key] for r in fold_betas),max(r[key] for r in fold_betas)] for key in fold_betas[0]},
            'models':results,
            'scope':'Subject-held-out prediction of ultrasound-derived thickness change GIVEN measured fascicle length change; not forward dynamic muscle force, mesh geometry or volume validation.'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('csv');a=p.parse_args();print(json.dumps(run(a.csv),indent=2,allow_nan=False))
