"""Human cadaver ligament geometry benchmark; research only.
Usage: python benchmark_004.py ashton-ligaments.xlsx benchmark_004_results.json
Dataset: https://doi.org/10.7910/DVN/XUTODT (v3.1, CC BY-SA 4.0).
No rupture threshold or personalised joint safety prediction is produced.
"""
import sys, hashlib, json
import pandas as pd
import numpy as np

p, out = sys.argv[1:]
assert hashlib.md5(open(p,'rb').read()).hexdigest() == '77aa5a846820a1cdd74aba440e75336e'
raw=pd.read_excel(p,sheet_name='Dataset',header=None)
groups=['ACL','PCL','MCL','LCL']
d=raw[raw[6].isin(groups)][[0,6,11,12,26,27,28,29,30,38]].copy()
d.columns=['donor','tissue','length_mm','ultrasound_area_mm2','micrometer_area_mm2','peak_load_N','reported_UTS_MPa','failure_strain','max_modulus','failure_mode']
for c in d.columns[2:-1]:
    d[c]=pd.to_numeric(d[c],errors='coerce')
assert len(d)==32 and d.donor.nunique()==8
assert not d.duplicated(['donor','tissue']).any()
def summary(s):
    s=s.dropna()
    return dict(n=len(s),mean=float(s.mean()),sd=float(s.std(ddof=1))) if len(s)>1 else dict(n=len(s))
def evaluate(col):
    valid=d.dropna(subset=[col])
    records=[]
    for donor in valid.donor.unique():
        tr=valid[valid.donor!=donor]
        te=valid[valid.donor==donor]
        assert donor not in set(tr.donor)
        for _,r in te.iterrows():
            same=tr[tr.tissue==r.tissue][col]
            records.append(dict(donor=donor,tissue=r.tissue,actual=float(r[col]),
                pooled=float(tr[col].mean()),specific=float(same.mean())))
    records=pd.DataFrame(records)
    def metrics(a):
        return {m:float(np.abs(a[m]-a.actual).mean()) for m in ['pooled','specific']}
    return dict(n=len(records),mae=metrics(records),by_tissue={t:metrics(records[records.tissue==t]) for t in groups})
cols=['length_mm','ultrasound_area_mm2','micrometer_area_mm2']
result=dict(dataset='10.7910/DVN/XUTODT v3.1',donors=8,rows=32,
    geometry={c:evaluate(c) for c in cols},
    morphology={g:{c:summary(d[d.tissue==g][c]) for c in cols} for g in groups},
    missing_constitutive_measurements={c:int(d[c].notna().sum()) for c in ['failure_strain','max_modulus']},
    limitation='Cross-donor comparison of static specimen morphology only. Not validation of stress-strain, stiffness, injury risk, or dynamic geometry.')
with open(out,'w') as f:json.dump(result,f,indent=2,allow_nan=False)
print(json.dumps(result,indent=2))
