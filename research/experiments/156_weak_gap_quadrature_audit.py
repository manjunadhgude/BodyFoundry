#!/usr/bin/env python3
"""B156: exactness audit for Q4 straight-edge weak-gap moments.
Python 3; NumPy 2.x. No external dataset; deterministic manufactured polynomials.
"""
import json, math
import numpy as np

CASES = [
    (2.0e-4, -1.5e-3, 3.0e-3),
    (7.0e-4,  2.0e-3, -4.0e-3),
    (1.0e-4, -8.0e-4, 6.0e-3),
]

def exact_moments(a, b, c):
    # g(s)=a+b*s+c*s^2; moments against {1-s,s}, integrated 0..1
    return np.array([a/2+b/6+c/12, a/2+b/3+c/4], dtype=float)

def gauss_moments(order, a, b, c):
    x, w = np.polynomial.legendre.leggauss(order)
    s, w = (x+1)/2, w/2
    g = a+b*s+c*s*s
    return np.array([np.sum(w*(1-s)*g), np.sum(w*s*g)])

def run():
    rows=[]
    for idx, coeff in enumerate(CASES, 1):
        ref=exact_moments(*coeff)
        errors={str(q):float(np.max(np.abs(gauss_moments(q,*coeff)-ref))) for q in (1,2,3,4)}
        rows.append({"case":idx,"coefficients":list(coeff),"max_abs_moment_error":errors})
    two_point=max(r["max_abs_moment_error"]["2"] for r in rows)
    one_point=min(r["max_abs_moment_error"]["1"] for r in rows)
    checks={
      "two_point_exact_to_roundoff":two_point < 1e-15,
      "one_point_fails_all_manufactured_cases":all(r["max_abs_moment_error"]["1"]>1e-8 for r in rows),
      "three_and_four_point_agree_with_exact":all(max(r["max_abs_moment_error"][q] for q in ("3","4"))<1e-15 for r in rows),
      "three_distinct_cases":len({tuple(r["coefficients"]) for r in rows})==3,
    }
    assert all(checks.values()), checks
    return {"experiment":"B156 linear-multiplier weak-gap quadrature exactness",
      "method":"Manufactured quadratic gap; products with linear multiplier basis are cubic; exact polynomial moments compared with Gauss-Legendre quadrature on [0,1].",
      "quadrature_orders":[1,2,3,4],"cases":rows,"checks":checks,
      "summary":{"max_two_point_error":two_point,"min_one_point_error":one_point},
      "limitations":"This verifies polynomial integration exactness only. It does not implement mortar contact, solve a KKT system, or validate the BodyFoundry contact solver or biological tissue."}
if __name__=="__main__":
    print(json.dumps(run(),indent=2,allow_nan=False))
