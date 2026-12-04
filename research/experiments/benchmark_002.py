"""Research benchmark: retrospective same-specimen tendon relaxation prediction.
Uses raw force/time from Fontanella et al. 2026, DOI 10.25430/researchdata.cab.unipd.it.00001897.
Not stress-strain (no gauge length or CSA in these sheets) or a safe loading model.
"""
import argparse, hashlib, json
import numpy as np
import openpyxl
from scipy.optimize import least_squares

def metric(pred,y,scale):
    e=pred-y
    return {"mae_N":float(np.mean(abs(e))),"rmse_N":float(np.sqrt(np.mean(e**2))),
            "rmse_percent_initial_force":float(100*np.sqrt(np.mean(e**2))/scale)}

def evaluate(t,f):
    # Published workbook groups three ramps in one series. Focus on final
    # nominal ~600-900 s block; exclude first 30 s transition.
    # No individual displacement in these relaxation sheets: not proof of hold.
    grid=np.arange(630.,901.)
    if len(t)<100 or np.any(np.diff(t)<0) or t[0]>grid[0] or t[-1]<grid[-1]:
        return None,"coverage/time"
    # Average duplicates; interpolation uses only adjacent points.
    t,idx,cnt=np.unique(t,return_inverse=True,return_counts=True)
    f=np.bincount(idx,weights=f)/cnt
    seg=t[(t>=629)&(t<=901)]
    if len(seg)<2 or np.max(np.diff(seg))>2:
        return None,"sampling gap"
    y=np.interp(grid,t,f)*0.00980665 # gram-force to newtons
    y*=np.sign(np.median(y))
    if np.min(y)<=0:
        return None,"unstable force sign"
    init=y[0]
    # Exclude gross discontinuities in sampled relaxation phase.
    if np.max(abs(np.diff(y)))>0.15*init:
        return None,"large force discontinuity"
    x=grid-grid[0]; train=x<=100; test=~train
    yn=y/init
    # All model choices fixed before reading test errors. Fit only first 101s.
    tx=x[train]; ty=yn[train]
    const=np.full_like(x,np.mean(ty[-10:]))
    def exp1(z,t):return z[0]+z[1]*np.exp(-t/z[2])
    def exp2(z,t):return z[0]+z[1]*np.exp(-t/z[2])+z[3]*np.exp(-t/z[4])
    def solve(fun,start,upper):
        return least_squares(lambda z:fun(z,tx)-ty,start,bounds=(np.zeros(len(start))+1e-9,upper),max_nfev=3000)
    z1=solve(exp1,[.75,.25,80],[3,3,3000])
    z2=solve(exp2,[.65,.15,10,.2,100],[3,3,3000,3,3000])
    predictions={"constant":const,"single_exponential":exp1(z1.x,x),"double_exponential":exp2(z2.x,x)}
    return {"initial_force_N":float(init),"observed_force_retention_270s":float(yn[-1]),
            "fit_converged":{"single":bool(z1.success),"double":bool(z2.success)},
            "test_metrics":{k:metric(p[test]*init,y[test],init) for k,p in predictions.items()}},None

def run(path):
    wb=openpyxl.load_workbook(path,read_only=True,data_only=True)
    results={}
    for name in ["SR flexor","SR extensor"]:
        s=wb[name]
        heads=list(s.iter_rows(min_row=1,max_row=3,values_only=True))
        cols=[i for i,v in enumerate(heads[0]) if v is not None]
        assert all(heads[1][i]=="1-2-3 ramps" and heads[2][i]=="Time, s" and heads[2][i+1]=="Fz, gf" for i in cols)
        series={i:([],[]) for i in cols}
        for row in s.iter_rows(min_row=4,values_only=True):
            for i in cols:
                a,b=row[i:i+2]
                if isinstance(a,(int,float)) and isinstance(b,(int,float)):
                    series[i][0].append(a);series[i][1].append(b)
        tested=[]; excluded={}
        for i,(t,f) in series.items():
            out,why=evaluate(np.array(t),np.array(f))
            if out is None:excluded[str(heads[0][i])]=why
            else:tested.append(out)
        summary={}
        if tested:
            for model in ["constant","single_exponential","double_exponential"]:
                vals=np.array([r["test_metrics"][model]["rmse_percent_initial_force"] for r in tested])
                summary[model]={"mean_rmse_percent_initial_force":float(vals.mean()),"median":float(np.median(vals)),
                                "worst":float(vals.max())}
        results[name]={"candidate_series":len(cols),"analyzed_series":len(tested),"excluded":excluded,
                       "model_summary":summary,"individual_results":tested}
    return {"source_sha256":hashlib.file_digest(open(path,"rb"),"sha256").hexdigest(),
            "scope":"Same-specimen time-holdout force forecast; not external physiological validation.",
            "fit_seconds":[630,730],"test_seconds":[731,900],"groups":results}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("xlsx");a=p.parse_args()
    print(json.dumps(run(a.xlsx),indent=2,allow_nan=False))
