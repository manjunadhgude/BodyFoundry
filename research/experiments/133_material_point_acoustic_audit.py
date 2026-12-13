#!/usr/bin/env python3
"""B133: finite-difference material-point acoustic audit of B003 synthetic laws.
Python 3.13.5 / NumPy 2.3.5; diagnostic only, not tissue calibration."""
import itertools, json
import numpy as np
PARAMS={"active_muscle":(.10,.02,5.,.3,4.,.05),"tendon_ligament":(.12,.05,10.,3.,5.,0.),"cartilage_solid":(.30,.12,15.,0.,1.,0.)}
STATES={"identity":np.eye(3),"axial_12pct":np.diag([1.12,1/np.sqrt(1.12),1/np.sqrt(1.12)]),"compression_6pct":np.diag([.94,1/np.sqrt(.94),1/np.sqrt(.94)]),"shear_12pct":np.array([[1.,.12,0.],[0.,1.,0.],[0.,0.,1.]])}
def energy(F,p):
    mu,nu,K,k,b,T=p; J=np.linalg.det(F)
    if J<=0: raise ValueError("non-positive deformation Jacobian")
    D=F.T@F; I1=np.trace(D); I2=.5*(I1**2-np.trace(D@D)); lam=np.linalg.norm(F[:,0])
    return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)
def stress(F,p,h=1e-6):
    P=np.zeros((3,3))
    for i,j in itertools.product(range(3),repeat=2):
        E=np.zeros((3,3)); E[i,j]=h
        P[i,j]=(energy(F+E,p)-energy(F-E,p))/(2*h)
    return P
def run():
    rows=[]
    for family,p in PARAMS.items():
        for state,F in STATES.items():
            h=2e-5; H=np.empty((3,3,3,3))
            for k,l in itertools.product(range(3),repeat=2):
                E=np.zeros((3,3)); E[k,l]=h
                H[:,:,k,l]=(stress(F+E,p)-stress(F-E,p))/(2*h)
            H9=H.reshape(9,9); defect=float(np.max(np.abs(H9-H9.T)))
            axis=[]
            for n in np.eye(3):
                Q=np.einsum("ijkl,j,l->ik",H,n,n)
                axis.append(np.linalg.eigvalsh((Q+Q.T)/2).tolist())
            minimum=float(min(min(v) for v in axis))
            assert np.linalg.det(F)>0 and minimum>0,(family,state,minimum)
            rows.append({"family":family,"state":state,"detF":float(np.linalg.det(F)),"stress_frobenius":float(np.linalg.norm(stress(F,p))),"major_symmetry_defect_inf_norm":defect,"axis_acoustic_eigenvalues":axis,"minimum_sampled_axis_acoustic_eigenvalue":minimum})
    assert len(rows)==12
    return {"source":"research/v21-candidate/research/experiments/batch_003_120.py","method":"central finite differences of B003 energy -> first Piola stress -> tangent; acoustic tensor only for n=e1,e2,e3","energy_to_stress_step":1e-6,"stress_to_tangent_step":2e-5,"case_count":len(rows),"minimum_sampled_axis_acoustic_eigenvalue":min(r["minimum_sampled_axis_acoustic_eigenvalue"] for r in rows),"maximum_major_symmetry_defect_inf_norm":max(r["major_symmetry_defect_inf_norm"] for r in rows),"results":rows,"limitations":["synthetic coefficients have no declared physical units or empirical calibration","three propagation directions only; not a global strong-ellipticity proof","material-point calculation only; no FE assembly, boundary conditions or contact","finite-difference tangent; symmetry defect is numerical"]}
if __name__=="__main__": print(json.dumps(run(),indent=2))
