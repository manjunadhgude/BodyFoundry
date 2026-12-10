#!/usr/bin/env python3
"""B052: finite-difference material Hessian vs rank-one (Legendre-Hadamard) probes.

Reproduces the B003 synthetic tendon_ligament constitutive energy at state 3.
This is a local material-point diagnostic, NOT the 3-D FE solve and NOT biological validation.
Requires Python 3.10+ and NumPy 2.x. Seed and finite-difference steps are fixed.
"""
import json
import numpy as np

PARAMS = {
    "active_muscle": (.10, .02, 5., .3, 4., .05),
    "tendon_ligament": (.12, .05, 10., 3., 5., 0.),
    "cartilage_solid": (.3, .12, 15., 0., 1., 0.),
}
STATES = [
    np.diag([1.12, 1/np.sqrt(1.12), 1/np.sqrt(1.12)]),
    np.diag([.94, 1/np.sqrt(.94), 1/np.sqrt(.94)]),
    np.array([[1., .12, 0.], [0., 1., 0.], [0., 0., 1.]]),
    np.array([[1.08, .07, .01], [.025, .96, .03], [0., .02, 1.02]]),
    np.diag([1.03, .98, .97]),
]

def energy(F, p):
    mu, nu, K, k, b, T = p
    J = np.linalg.det(F)
    if J <= 0:
        raise ValueError("non-positive deformation Jacobian")
    C = F.T @ F
    I1 = np.trace(C)
    I2 = .5 * (I1**2 - np.trace(C @ C))
    lam = np.linalg.norm(F[:, 0])
    return (mu/2*(I1/J**(2/3)-3) + nu/2*(I2/J**(4/3)-3)
            + K/2*np.log(J)**2 + k/(2*b)*np.expm1(b*max(lam-1, 0)**2)
            + T*(lam-1))

def full_hessian_eigenvalues(F, p, h=2e-4):
    H = np.zeros((9, 9))
    for i in range(9):
        for j in range(9):
            A = np.zeros((3, 3)); B = np.zeros((3, 3))
            A.flat[i] = h; B.flat[j] = h
            H[i,j] = (energy(F+A+B,p)-energy(F+A-B,p)
                      -energy(F-A+B,p)+energy(F-A-B,p))/(4*h*h)
    return np.linalg.eigvalsh((H+H.T)/2)

def rank_one_second_variation(F, p, a, n, h):
    D = np.outer(a, n)
    return (energy(F+h*D,p)-2*energy(F,p)+energy(F-h*D,p))/(h*h)

def main():
    rng = np.random.default_rng(20261210)
    rows=[]
    for family,p in PARAMS.items():
        for state,F in enumerate(STATES):
            vals=[]
            for _ in range(5000):
                a=rng.normal(size=3); a/=np.linalg.norm(a)
                n=rng.normal(size=3); n/=np.linalg.norm(n)
                vals.append(rank_one_second_variation(F,p,a,n,1e-4))
            eig=full_hessian_eigenvalues(F,p)
            rows.append({
                "family":family,"state":state,
                "full_hessian_min_eigenvalue":float(eig[0]),
                "full_hessian_negative_modes":int(np.sum(eig < -1e-7)),
                "rank_one_samples":len(vals),
                "rank_one_min_second_variation":float(min(vals)),
                "rank_one_p01":float(np.percentile(vals,1)),
                "rank_one_negative_samples":int(np.sum(np.asarray(vals)<-1e-6)),
            })
    # Finite-difference step sensitivity for the failed B003 tendon/ligament state 3.
    F=STATES[3]; p=PARAMS["tendon_ligament"]; sens=[]
    for h in [1e-3,3e-4,1e-4,3e-5]:
        vals=[]
        for _ in range(3000):
            a=rng.normal(size=3); a/=np.linalg.norm(a)
            n=rng.normal(size=3); n/=np.linalg.norm(n)
            vals.append(rank_one_second_variation(F,p,a,n,h))
        sens.append({"h":h,"samples":len(vals),"minimum":float(min(vals)),
                     "p01":float(np.percentile(vals,1)),
                     "negative_count":int(np.sum(np.asarray(vals)<-1e-5))})
    result={
        "experiment":"B052",
        "scope":"local constitutive energy at homogeneous deformation gradients; no mesh, boundary conditions, continuation, contact, or tissue measurements",
        "numpy_version":np.__version__,
        "seed":20261210,
        "rows":rows,
        "tendon_state3_step_sensitivity":sens,
        "interpretation":"A negative unrestricted 9x9 Hessian eigenvalue is not by itself a loss of strong ellipticity. Random rank-one probes are necessary-condition diagnostics only; a finite sample cannot prove rank-one convexity or explain the global FE negative eigenvalues."
    }
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
