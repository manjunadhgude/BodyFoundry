# Benchmark 005 — cartilage: measured endpoints and independent numerical verification

Source: Chokhandre et al., PLOS ONE (2015), https://doi.org/10.1371/journal.pone.0138226, Table 2, CC BY. Four sites from **one human specimen**, not four independent subjects. Confined compression.

| Region | Relaxed MPa | Instantaneous MPa | Ratio |
|---|---:|---:|---:|
| Medial femoral condyle | 0.61 | 4.04 | 6.62 |
| Lateral femoral condyle | 0.48 | 6.48 | 13.50 |
| Medial tibial plateau | 0.42 | 6.73 | 16.02 |
| Lateral tibial plateau | 0.54 | 16.90 | 31.30 |

A time-independent modulus cannot match both endpoints. The minimum possible worst endpoint error if using one modulus is half their difference (1.715–8.18 MPa). V20's unconfined elastic coupon is not directly comparable to these confined moduli; V20 separately has a dimensionless biphasic drainage function but does not connect it to measured physical time, local geometry or patient-specific loads.

A second experiment executes V20's actual JS drainage function at 81 dimensionless times and independently solves its idealized 1D diffusion equation using cell-centered finite volumes and a tridiagonal eigensolver. Maximum mean-pressure fraction discrepancy decreases from 0.000931 at 50 cells to 0.00001395 at 400 cells. This verifies the implementation of a mathematical model, **not human cartilage deformation or biological accuracy**.

Run: `python benchmark_005.py BodyFoundry-V20-source.zip benchmark_005_results.json` (Python, NumPy, SciPy, Node). Next obtain raw measured time-force-deformation and specimen thickness, fit region-specific poroviscoelastic model and test held-out specimens, then validate joint contact. No app release or injury inference from these data.
