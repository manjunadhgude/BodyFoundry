#!/usr/bin/env python3
"""B159: independent adaptive-quadrature cross-check of B158."""
import json
import numpy as np
import scipy
from scipy.integrate import quad

def gauss_moment(q, R, delta, start_fraction, u0, u1, basis):
    a = np.sqrt(2*R*delta-delta**2)
    r0, r1 = start_fraction*a, a
    x, w = np.polynomial.legendre.leggauss(q)
    r = (r0+r1)/2 + (r1-r0)*x/2
    w = w*(r1-r0)/2
    s = (r-r0)/(r1-r0)
    u = u0+(u1-u0)*s
    g = u-delta+R-np.sqrt(R*R-r*r)
    phi = (1-s) if basis == 0 else s
    return float(np.sum(w*phi*g))

def adaptive_reference(R, delta, start_fraction, u0, u1, basis):
    a = np.sqrt(2*R*delta-delta**2)
    r0, r1 = start_fraction*a, a
    def integrand(r):
        s = (r-r0)/(r1-r0)
        u = u0+(u1-u0)*s
        g = u-delta+R-np.sqrt(R*R-r*r)
        return ((1-s) if basis == 0 else s)*g
    return float(quad(integrand, r0, r1, epsabs=1e-25,
                      epsrel=1e-12, limit=500)[0])

def run():
    rows=[]
    for R in (25.,100.,500.):
        for delta in (1e-3,1e-2):
            for frac in (0.,.4):
                errors={}
                for q in (2,3,4,8,16,512):
                    errors[str(q)] = max(
                        abs(gauss_moment(q,R,delta,frac,2e-4,-1e-4,k)-
                            adaptive_reference(R,delta,frac,2e-4,-1e-4,k))
                        for k in (0,1))
                rows.append({"R_mm":R,"indentation_mm":delta,
                             "start_fraction":frac,
                             "max_moment_error_mm2":errors})
    summary={str(q):max(r["max_moment_error_mm2"][str(q)] for r in rows)
             for q in (2,3,4,8,16,512)}
    checks={"12_cases":len(rows)==12,
            "q3_all_below_1e-12":summary["3"]<1e-12,
            "q2_not_all_below_1e-12":summary["2"]>1e-12,
            "q4_all_below_1e-12":summary["4"]<1e-12,
            "q512_agrees_with_adaptive_quad":summary["512"]<1e-12}
    assert all(checks.values()), checks
    return {"experiment":"B159 independent adaptive-quadrature cross-check of B158",
            "software":{"numpy":np.__version__,"scipy":scipy.__version__},
            "reference":"scipy.integrate.quad; epsabs=1e-25, epsrel=1e-12, limit=500",
            "cases":rows,"summary_max_error_mm2":summary,"checks":checks,
            "limitations":"Manufactured straight-edge spherical-sagitta weak-gap moments only; no mortar KKT solver, FE contact solve, tissue data, or biological validation."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
