"""Research-only collision primitives. Synthetic geometric verification, not anatomy."""
import json,sys
import numpy as np
from scipy.optimize import minimize

def point_segment_distance(p,a,b):
    u=b-a; den=u@u
    t=np.clip((p-a)@u/den,0,1) if den>0 else 0.
    return np.linalg.norm(p-a-t*u)

def segment_distance(a,b,c,d):
    u=b-a;v=d-c;w=a-c
    candidates=[point_segment_distance(a,c,d),point_segment_distance(b,c,d),point_segment_distance(c,a,b),point_segment_distance(d,a,b)]
    cross=np.cross(u,v);den=cross@cross
    if den>1e-24*(u@u)*(v@v):
        # Solve infinite-line closest points using cross-product identities.
        s=np.cross(-w,v)@cross/den;t=np.cross(-w,u)@cross/den
        if 0<=s<=1 and 0<=t<=1:candidates.append(np.linalg.norm(w+s*u-t*v))
    return min(candidates)

def capsule_gap(a,b,r,c,d,s):
    if min(r,s)<0:raise ValueError('negative radius')
    return segment_distance(a,b,c,d)-r-s

def floor_gap(a,b,r,floor=0):
    if r<0:raise ValueError('negative radius')
    return min(a[1],b[1])-r-floor

def floor_project(a,b,r,floor=0):
    dy=max(0,-floor_gap(a,b,r,floor))
    delta=np.array([0.,dy,0.]);return a+delta,b+delta,dy

def reference(a,b,c,d):
    u=b-a;v=d-c;w=a-c
    def f(st):
        x=w+st[0]*u-st[1]*v
        return x@x,np.array([2*x@u,-2*x@v])
    # Convex box-constrained squared distance; multiple starts verify numerical solution.
    results=[minimize(f,x,jac=True,bounds=[(0,1),(0,1)],method='L-BFGS-B',options={'ftol':1e-15,'gtol':1e-11,'maxiter':150}) for x in ([.5,.5],[0,0],[1,1])]
    return np.sqrt(max(0,min(z.fun for z in results)))

rng=np.random.default_rng(20261205);errors=[];floor_errors=[];length_errors=[];overlap=0
for i in range(1000):
    a,b,c,d=rng.normal(size=(4,3))
    if i%10==0:b=a.copy()
    if i%11==0:d=c.copy()
    if i%13==0:d=c+(b-a)
    r,s=rng.uniform(0,.2,2);exact=segment_distance(a,b,c,d);ref=reference(a,b,c,d)
    errors.append(abs(exact-ref))
    gap=capsule_gap(a,b,r,c,d,s);overlap+=gap<0
    aa,bb,dy=floor_project(a,b,r)
    floor_errors.append(max(0,-floor_gap(aa,bb,r)))
    length_errors.append(abs(np.linalg.norm(aa-bb)-np.linalg.norm(a-b)))
    assert dy>=0 and np.allclose(aa-a,bb-b)
assert max(errors)<1e-5 and max(floor_errors)<1e-12 and max(length_errors)<1e-12
# exact hand-constructed degeneracy cases
v=lambda x:np.array(x,dtype=float)
assert abs(segment_distance(v([0,0,0]),v([1,0,0]),v([.5,-1,0]),v([.5,1,0])))<1e-12
assert abs(segment_distance(v([0,0,0]),v([1,0,0]),v([0,1,0]),v([1,1,0]))-1)<1e-12
assert abs(segment_distance(v([0,0,0]),v([0,0,0]),v([0,2,0]),v([0,2,0]))-2)<1e-12
result={'synthetic_cases':1000,'explicit_degeneracy_cases':3,'capsule_overlap_cases':int(overlap),'max_axis_distance_discrepancy_model_units':float(max(errors)),'max_floor_penetration_after_projection_model_units':float(max(floor_errors)),'max_segment_length_change_model_units':float(max(length_errors)),'limit':'Numerical verification of ideal capsule distance and rigid floor projection only. No fitted body geometry, multi-body joint closure, actual mesh contact, friction, load, or physiological validation.'}
open(sys.argv[1],'w').write(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
