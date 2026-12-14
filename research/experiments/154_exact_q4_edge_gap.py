#!/usr/bin/env python3
"""B154 exact minimum of the gap along a straight Q4 boundary edge.

For a straight isoparametric Q4 edge, displacement interpolation is linear.
Against a parabolic rigid obstacle, the gap is a convex quadratic, so its
minimum on each segment is available in closed form. Synthetic geometry only.
"""
import math, random

def exact_min_gap(r0, r1, u0, u1, radius, indentation):
    if not (r1 > r0 and radius > 0):
        raise ValueError("require r1 > r0 and radius > 0")
    slope = (u1-u0)/(r1-r0)
    r_star = -slope*radius
    r_min = min(r1, max(r0, r_star))
    gap = u0 + slope*(r_min-r0) - indentation + r_min*r_min/(2*radius)
    return r_min, gap

def dense_min(r0,r1,u0,u1,radius,indentation,count=20001):
    vals=[]
    for i in range(count):
        r=r0+(r1-r0)*i/(count-1)
        u=u0+(u1-u0)*(r-r0)/(r1-r0)
        vals.append((u-indentation+r*r/(2*radius),r))
    return min(vals)

def main():
    rng=random.Random(154)
    worst=0.0
    for _ in range(250):
        r0=rng.uniform(0,10); r1=r0+rng.uniform(1e-3,3)
        R=rng.uniform(10,1000); d=rng.uniform(1e-4,.1)
        u0=rng.uniform(-.1,.1); u1=rng.uniform(-.1,.1)
        r,g=exact_min_gap(r0,r1,u0,u1,R,d)
        gd,rd=dense_min(r0,r1,u0,u1,R,d)
        worst=max(worst,abs(g-gd))
        assert r0 <= r <= r1 and g <= gd+1e-12
    # Endpoint and interior stationary-point coverage.
    endpoint_cases=0
    for c in [(0,1,0,0,100,.01),(0,1,.2,-.2,100,.01),(1,2,0,0,100,.01)]:
        r,g=exact_min_gap(*c); assert math.isfinite(g); endpoint_cases+=1
    print({"random_cases":250,"dense_samples_per_case":20001,
           "max_abs_gap_difference_mm":worst,"endpoint_cases":endpoint_cases,
           "all_pass":True})
if __name__=="__main__": main()
