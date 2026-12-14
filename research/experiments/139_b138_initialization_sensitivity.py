#!/usr/bin/env python3
"""B139 initialization-sensitivity probe for the B138 tendon/ligament control.
Requires NumPy 2.3.x and the adjacent B138 script. Synthetic law only.
"""
import importlib.util, pathlib, numpy as np
p=pathlib.Path(__file__).with_name("138_zero_traction_equilibrium_ablation.py")
spec=importlib.util.spec_from_file_location("b138",p); b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
X,C,V,G=b.mesh(); F=b.STATES[2]; pars=b.PARS["tendon_ligament"]
fixed=np.flatnonzero(np.repeat(X[:,0]==0,3)); free=np.setdiff1d(np.arange(X.size),fixed)
def solve(seed, amplitude=.15):
    u=np.zeros(X.size); u[free]=np.random.default_rng(seed).normal(0,amplitude,len(free))
    for it in range(60):
        r,K=b.assemble(u,X,C,V,G,pars,F); rf=r[free]; norm=float(np.linalg.norm(rf))
        if not np.isfinite(norm): return {"status":"nonfinite","iterations":it}
        if norm<1e-9:
            ev=np.linalg.eigvalsh(K[np.ix_(free,free)])
            return {"status":"converged","iterations":it,"residual":norm,
                    "minimum_eigenvalue":float(ev[0]),"displacement_norm":float(np.linalg.norm(u)),
                    "energy":b.energy(u,X,C,V,G,pars,F)}
        try: d=np.linalg.solve(K[np.ix_(free,free)],-rf)
        except np.linalg.LinAlgError: return {"status":"singular","iterations":it,"residual":norm}
        alpha=1.; accepted=False
        for _ in range(24):
            un=u.copy(); un[free]+=alpha*d
            rn,_=b.assemble(un,X,C,V,G,pars,F)
            if np.all(np.isfinite(rn)) and np.linalg.norm(rn[free])<norm*(1-1e-4*alpha):
                u=un; accepted=True; break
            alpha*=.5
        if not accepted: return {"status":"line_search_failed","iterations":it,"residual":norm}
    return {"status":"iteration_limit","iterations":60,"residual":float(np.linalg.norm(b.assemble(u,X,C,V,G,pars,F)[0][free]))}
def main():
    rows=[solve(i) for i in range(20)]
    good=[x for x in rows if x["status"]=="converged"]
    energies=[x["energy"] for x in good]
    assert len(good)==20
    assert max(x["residual"] for x in good)<1e-9
    assert max(energies)-min(energies)<1e-12
    assert max(x["minimum_eigenvalue"] for x in good)-min(x["minimum_eigenvalue"] for x in good)<1e-8
    print({"cases":len(rows),"converged":len(good),"energy_range":max(energies)-min(energies),
           "min_eigenvalue_range":max(x["minimum_eigenvalue"] for x in good)-min(x["minimum_eigenvalue"] for x in good),
           "max_iterations":max(x["iterations"] for x in good)})
    print(rows)
if __name__=="__main__": main()
