"""Research-only cartilage endpoint falsification and independent PDE check.
Usage: python benchmark_005.py BodyFoundry-V20-source.zip benchmark_005_results.json
Chokhandre et al. (2015), PLOS ONE doi:10.1371/journal.pone.0138226, table 2.
Four sites from ONE human specimen, not four people. No physical time fitting.
"""
import sys, json, zipfile, subprocess
import numpy as np
from scipy.linalg import eigh_tridiagonal
source, out=sys.argv[1:]
sites=[('medial femoral condyle',.61,4.04),('lateral femoral condyle',.48,6.48),
       ('medial tibial plateau',.42,6.73),('lateral tibial plateau',.54,16.90)]
rows=[]
for site, relaxed, instantaneous in sites:
    # If a rate-independent modulus is used for both endpoints, the
    # minimax absolute error across them cannot be less than half the gap.
    rows.append(dict(site=site,relaxed_MPa=relaxed,instantaneous_MPa=instantaneous,
        ratio=instantaneous/relaxed,minimum_max_absolute_error_MPa=(instantaneous-relaxed)/2))
times=np.geomspace(.001,3,81).tolist()
with zipfile.ZipFile(source) as z: js=z.read('assets/v20-physics.js').decode()
actual=json.loads(subprocess.check_output(['node','-e',js+'\nconsole.log(JSON.stringify('+json.dumps(times)+'.map(t=>v20CartilageCreep(t))))']))
def finite_volume(n):
    # Cell-centered finite volume discretisation of p_tau = p_zz.
    # Zero flux at z=0; Dirichlet p=0 at z=1, initial p=1.
    dia=np.full(n,-2.0);dia[0]=-1;dia[-1]=-3
    vals, vecs=eigh_tridiagonal(dia*n*n,np.ones(n-1)*n*n)
    weights=(vecs.T@np.ones(n))**2/n
    return np.array([float(weights@np.exp(vals*t)) for t in times])
ref=np.array([v['averagePressure'] for v in actual])
checks=[]
for n in [50,100,200,400]:
    independent=finite_volume(n)
    err=np.abs(ref-independent)
    checks.append(dict(cells=n,max_absolute_error=float(err.max()),mean_absolute_error=float(err.mean())))
assert checks[-1]['max_absolute_error']<1e-4
assert checks[-1]['max_absolute_error']<checks[0]['max_absolute_error']
result=dict(source='10.1371/journal.pone.0138226 Table 2',human_specimens=1,site_endpoints=rows,
    v20_numerical_verification=dict(time_samples=len(times),dimensionless=True,grid_convergence=checks),
    limitation='The published endpoints reject a single time-independent modulus as a representation of both states. They do not identify permeability, validate V20 physical-time performance, or validate whole-joint contact or personalized tissue mechanics. FVM is independent numerical verification of the same idealized equation, not biological validation.')
with open(out,'w') as f:json.dump(result,f,indent=2,allow_nan=False)
print(json.dumps(result,indent=2))
