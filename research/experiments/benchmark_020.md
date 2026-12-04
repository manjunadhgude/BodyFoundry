# Benchmark 020 — confined creep numerical verification
Continuation of 019. Linear homogeneous biphasic confined compression under step stress, dimensionless x=z/h, t=physical time * aggregate modulus * permeability / h². Normalized displacement deficit w obeys diffusion with fixed base, drained loaded surface: w(0)=0, w_x(1)=0, w(x,0)=x. Exact normalized surface creep is 1-sum(2/lambda² exp(-lambda² t)), lambda=(j+1/2)pi. Cell-centred finite volume and matrix exponential via symmetric eigendecomposition; no time-stepping error. Synthetic analytical verification, not measured cartilage validation or 3D contact.
Executed with NumPy 2.3.5 and SciPy 1.17.0. Maximum absolute normalized surface displacement errors at seven times 0.001,0.01,0.05,0.1,0.5,1,2:
20 cells 0.0016755989158112605
40 cells 0.0000905261460634188
80 cells 0.000005567271882278568
160 cells 0.0000013920100423447934
320 cells 0.0000003480111957498977
All monotonic creep checks passed. Finest grid passed 1e-4 threshold; coarse 20-cell grid would fail that threshold. Last two refinements approximately second order. No empirical fit.
Reproduce:
```python
import numpy as np
from scipy.linalg import eigh_tridiagonal
t=np.array([.001,.01,.05,.1,.5,1,2])
lam=(np.arange(1000)+.5)*np.pi
exact=1-(2/lam**2)@np.exp(-lam[:,None]**2*t)
for n in [20,40,80,160,320]:
 h=1/n;x=(np.arange(n)+.5)*h;d=np.full(n,-2.);d[0]=-3;d[-1]=-1
 eig,V=eigh_tridiagonal(d/h**2,np.ones(n-1)/h**2)
 w=V@((V.T@x)[:,None]*np.exp(eig[:,None]*t))
 creep=1-(9*w[-1]-w[-2])/8
 err=np.max(abs(creep-exact));print(n,err)
 assert np.all(np.diff(creep)>0)
 if n==320:assert err<1e-4
```
Primary theory: Mow et al. https://doi.org/10.1115/1.3138202. Empirical target: Seiferheld et al. https://doi.org/10.17632/xymm6fyfb4.2 (20 bovine samples, confined/unconfined creep, time/displacement/force/strain MAT and CSV; metadata https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/). Attempted GET https://data.mendeley.com/public-api/datasets/xymm6fyfb4/versions/2/files failed DNS; license and actual bytes not verified. Additional candidate Egli et al. DaRUS V1 https://doi.org/10.18419/DARUS-4729, custom terms, 409 files including FEBio archive; exact solver version and terms not verified. No redistribution. Latest release page inaccessible; V20 last known baseline, original APK source not verified. Standalone research only. Next acquire measured curves, fit confined creep and test held-out specimens/protocols; unconfined and 3D contact require different equations. No clinical claims.

Related companion experiment: [020B — deformable continuum compression and frictionless contact verification](benchmark_020B.md). The single-phase solid/contact and dimensionless creep results are separate mathematical benchmarks, not independent biological validation.
