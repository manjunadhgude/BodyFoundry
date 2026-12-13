#!/usr/bin/env python3
"""B134: deterministic spherical acoustic scan of B003 synthetic material laws.
Python 3.13 / NumPy 2.3.5. Diagnostic only; not tissue validation."""
import itertools,json
import numpy as np
PARAMS={"active_muscle":(.10,.02,5.,.3,4.,.05),"tendon_ligament":(.12,.05,10.,3.,5.,0.),"cartilage_solid":(.30,.12,15.,0.,1.,0.)}
STATES={"identity":np.eye(3),"axial_12pct":np.diag([1.12,1/np.sqrt(1.12),1/np.sqrt(1.12)]),"compression_6pct":np.diag([.94,1/np.sqrt(.94),1/np.sqrt(.94)]),"shear_12pct":np.array([[1.,.12,0.],[0.,1.,0.],[0.,0.,1.]])}
def energy(F,p):
 mu,nu,K,k,b,T=p; J=np.linalg.det(F)
 if J<=0: raise ValueError("det(F) must be positive")
 D=F.T@F; I1=np.trace(D); I2=.5*(I1**2-np.trace(D@D)); lam=np.linalg.norm(F[:,0])
 return mu/2*(I1/J**(2/3)-3)+nu/2*(I2/J**(4/3)-3)+K/2*np.log(J)**2+k/(2*b)*np.expm1(b*max(lam-1,0)**2)+T*(lam-1)
def stress(F,p,h):
 P=np.zeros((3,3))
 for i,j in itertools.product(range(3),repeat=2):
  E=np.zeros((3,3)); E[i,j]=h; P[i,j]=(energy(F+E,p)-energy(F-E,p))/(2*h)
 return P
def tangent(F,p,he,hp):
 C=np.empty((3,3,3,3))
 for k,l in itertools.product(range(3),repeat=2):
  E=np.zeros((3,3)); E[k,l]=hp; C[:,:,k,l]=(stress(F+E,p,he)-stress(F-E,p,he))/(2*hp)
 return C
def sphere(n):
 i=np.arange(n); z=1-2*(i+.5)/n; phi=np.pi*(3-np.sqrt(5))*i
 return np.c_[np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z]
def main():
 dirs=sphere(512); rows=[]
 for family,p in PARAMS.items():
  for state,F in STATES.items():
   runs=[]
   for he,hp in ((1e-6,2e-5),(5e-7,1e-5),(2e-6,4e-5)):
    C=tangent(F,p,he,hp); vals=[]
    for n in dirs:
     Q=np.einsum("ijkl,j,l->ik",C,n,n); vals.append(np.linalg.eigvalsh((Q+Q.T)/2)[0])
    j=int(np.argmin(vals)); runs.append({"minimum":float(vals[j]),"direction":dirs[j].tolist(),"steps":[he,hp]})
   rows.append({"family":family,"state":state,"scan_directions":len(dirs),"runs":runs})
 # Explicit activation semantics check at identity
 active=PARAMS["active_muscle"]; passive=active[:-1]+(0.,)
 prestress={"T_0.05_stress_norm":float(np.linalg.norm(stress(np.eye(3),active,1e-6))),"T_0_stress_norm":float(np.linalg.norm(stress(np.eye(3),passive,1e-6)))}
 mins=[r["runs"][0]["minimum"] for r in rows]
 sens=max(abs(r["runs"][i]["minimum"]-r["runs"][0]["minimum"]) for r in rows for i in (1,2))
 assert len(rows)==12 and min(mins)>0 and sens<2e-5
 return {"method":"512-point Fibonacci sphere; min eigenvalue of symmetrized acoustic tensor includes polarization minimization; central finite differences","environment":"Python 3.13.5; NumPy 2.3.5","cases":len(rows),"directions_per_case_per_step":512,"step_pairs":[[1e-6,2e-5],[5e-7,1e-5],[2e-6,4e-5]],"minimum_acoustic_eigenvalue":min(mins),"maximum_step_sensitivity":sens,"reference_activation_comparison":prestress,"results":rows,"limitations":["finite spherical sample, not proof of strong ellipticity","material-point synthetic laws only; no FE assembly or contact equilibrium","coefficients have no declared physical units or experimental calibration","T=0 comparison is a diagnostic counterfactual, not a claim that passive muscle must be stress-free"]}
if __name__=="__main__": print(json.dumps(main(),indent=2))
