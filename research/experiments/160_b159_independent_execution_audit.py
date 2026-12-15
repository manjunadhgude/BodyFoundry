#!/usr/bin/env python3
"""B160: independent execution audit of committed B159 quadrature experiment."""
import json
import numpy as np
import scipy
from scipy.integrate import quad

def gauss_moment(q,R,delta,frac,u0,u1,basis):
    a=np.sqrt(2*R*delta-delta**2); r0,r1=frac*a,a
    x,w=np.polynomial.legendre.leggauss(q)
    r=(r0+r1)/2+(r1-r0)*x/2; w=w*(r1-r0)/2
    s=(r-r0)/(r1-r0); u=u0+(u1-u0)*s
    g=u-delta+R-np.sqrt(R*R-r*r)
    return float(np.sum(w*((1-s) if basis==0 else s)*g))

def adaptive_reference(R,delta,frac,u0,u1,basis):
    a=np.sqrt(2*R*delta-delta**2); r0,r1=frac*a,a
    def f(r):
        s=(r-r0)/(r1-r0); u=u0+(u1-u0)*s
        g=u-delta+R-np.sqrt(R*R-r*r)
        return ((1-s) if basis==0 else s)*g
    return float(quad(f,r0,r1,epsabs=1e-25,epsrel=1e-12,limit=500)[0])

def run():
    rows=[]
    for R in (25.,100.,500.):
      for d in (1e-3,1e-2):
       for frac in (0.,.4):
        errs={}
        for q in (2,3,4,8,16,512):
         errs[str(q)]=max(abs(gauss_moment(q,R,d,frac,2e-4,-1e-4,k)-
             adaptive_reference(R,d,frac,2e-4,-1e-4,k)) for k in (0,1))
        rows.append({"R_mm":R,"indentation_mm":d,"start_fraction":frac,"errors_mm2":errs})
    summary={str(q):max(r["errors_mm2"][str(q)] for r in rows) for q in (2,3,4,8,16,512)}
    checks={"12_cases":len(rows)==12,"q2_fails_1e-12":summary["2"]>1e-12,
            "q3_passes_1e-12":summary["3"]<1e-12,
            "q4_passes_1e-12":summary["4"]<1e-12,
            "q512_agrees_1e-12":summary["512"]<1e-12}
    assert all(checks.values()),checks
    return {"experiment":"B160 independent execution audit of B159",
      "python":"3.x","numpy":np.__version__,"scipy":scipy.__version__,
      "reference":"scipy.integrate.quad epsabs=1e-25 epsrel=1e-12 limit=500",
      "summary_max_error_mm2":summary,"cases":rows,"checks":checks,
      "scope":"Manufactured straight-edge spherical-sagitta weak-gap moments only; no mortar KKT or FE contact solve; no tissue/clinical validation."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
