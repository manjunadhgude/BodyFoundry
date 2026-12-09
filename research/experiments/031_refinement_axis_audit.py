#!/usr/bin/env python3
"""B031: separate temporal and spatial refinement checks for the reduced
1-D drainage surrogate. Standard library only; not a tissue model.
Run: python3 research/experiments/031_refinement_axis_audit.py
"""
import math

def exact_cells(n, t, terms=500):
    dx = 1.0 / n
    out = []
    for i in range(n):
        value = 0.0
        for j in range(terms):
            z = (j + 0.5) * math.pi
            value += (2.0 * (-1)**j / z * math.exp(-z*z*t)
                      * (math.sin(z*(i+1)*dx)-math.sin(z*i*dx))/(z*dx))
        out.append(value)
    return out

def solve(n, dt, end=0.1):
    steps = round(end / dt)
    assert abs(steps*dt-end) < 1e-12
    dx = 1.0/n
    a = dt/(dx*dx)
    p = [1.0]*n
    for _ in range(steps):
        rhs = p[:]
        diag = [1.0+2.0*a]*n
        diag[0], diag[-1] = 1.0+a, 1.0+3.0*a
        for i in range(1,n):
            m = -a/diag[i-1]
            diag[i] += m*a
            rhs[i] -= m*rhs[i-1]
        q = [0.0]*n
        q[-1] = rhs[-1]/diag[-1]
        for i in range(n-2,-1,-1):
            q[i] = (rhs[i]+a*q[i+1])/diag[i]
        p = q
    ref = exact_cells(n,end)
    return math.sqrt(sum((x-y)**2 for x,y in zip(p,ref))/n)

def main():
    temporal = [(dt, solve(40,dt)) for dt in (.002,.001,.0005,.00025,.000125)]
    spatial = [(n, solve(n,.00025)) for n in (20,40,80,160)]
    print("TEMPORAL_REFINEMENT fixed_n=40 at t=0.1; pressure_RMSE")
    for dt,e in temporal: print(f"dt={dt:.8g} rmse={e:.12g}")
    print("SPATIAL_REFINEMENT fixed_dt=0.00025 at t=0.1; pressure_RMSE")
    for n,e in spatial: print(f"n={n} rmse={e:.12g}")
    assert all(temporal[i+1][1] < temporal[i][1] for i in range(len(temporal)-1))
    assert all(spatial[i+1][1] < spatial[i][1] for i in range(len(spatial)-1))
    print("PASS: both independent refinement sweeps reduce pressure RMSE")
    print("LIMIT: reduced dimensionless analytical surrogate only; no experimental tissue data.")

if __name__ == "__main__":
    main()
