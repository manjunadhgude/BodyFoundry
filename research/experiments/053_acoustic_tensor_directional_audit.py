#!/usr/bin/env python3
"""B053 deterministic acoustic-tensor audit; synthetic material point only.
Requires Python >=3.10 and NumPy >=2.0. No stochastic sampling.
"""
import json
import numpy as np
P=(0.12,0.05,10.0,3.0,5.0,0.0)
F=np.array([[1.08,0.07,0.01],[0.025,0.96,0.03],[0.0,0.02,1.02]])
def energy(X):
    mu,nu,K,k,b,T=P; J=np.linalg.det(X)
    if J<=0: raise ValueError("non-positive J")
    C=X.T@X; I1=np.trace(C); I2=0.5*(I1**2-np.trace(C@C)); lam=np.linalg.norm(X[:,0])
    return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)
def hessian(step):
    H=np.zeros((9,9))
    for i in range(9):
        for j in range(9):
            A=np.zeros((3,3)); B=np.zeros((3,3)); A.flat[i]=step; B.flat[j]=step
            H[i,j]=(energy(F+A+B)-energy(F+A-B)-energy(F-A+B)+energy(F-A-B))/(4*step**2)
    return (H+H.T)/2
def acoustic(H,n):
    Q=np.zeros((3,3))
    for i in range(3):
        for k in range(3):
            Q[i,k]=sum(H[3*i+J,3*k+L]*n[J]*n[L] for J in range(3) for L in range(3))
    return (Q+Q.T)/2
def sphere(N):
    i=np.arange(N); z=1-2*(i+0.5)/N; phi=np.pi*(3-np.sqrt(5))*i; r=np.sqrt(1-z*z)
    return np.stack((r*np.cos(phi),r*np.sin(phi),z),axis=1)
def main():
    N=30000; ns=sphere(N); rows=[]
    for step in (2e-4,1e-4,5e-5,2e-5):
        H=hessian(step); vals=np.array([np.linalg.eigvalsh(acoustic(H,n))[0] for n in ns]); idx=int(np.argmin(vals))
        rows.append({"step":step,"directions":N,"min_sampled_acoustic_eigenvalue":float(vals[idx]),"direction":ns[idx].tolist(),"negative_directions":int(np.sum(vals < -1e-8)),"full_hessian_min_eigenvalue":float(np.linalg.eigvalsh(H)[0])})
    out={"experiment":"B053","scope":"Deterministic directional acoustic-tensor search for B003 synthetic tendon_ligament state-3 material point; no FE mesh, boundary conditions, continuation, contact or tissue measurements","numpy_version":np.__version__,"direction_grid":"Fibonacci sphere, 30000 unit propagation directions","results":rows,"interpretation":"Positive minima on this finite directional grid do not prove strong ellipticity over the continuum. They are consistent with B052's random rank-one screen at this single material point. Negative unrestricted 9x9 Hessian eigenvalue is not sufficient to infer rank-one instability."}
    print(json.dumps(out,indent=2,allow_nan=False))
    assert all(r["negative_directions"]==0 for r in rows)
    assert max(r["min_sampled_acoustic_eigenvalue"] for r in rows)-min(r["min_sampled_acoustic_eigenvalue"] for r in rows)<1e-6
if __name__=="__main__": main()
