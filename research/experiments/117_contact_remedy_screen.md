# B117 — geometric contact remedy screening

Date: 2026-12-13. Research-only; no production changes.

## Provenance
Re-read the live ledger through B116, B116 diagnostic/report, V21 candidate benchmark script and archived profiles/results at commit `9e6acaf2b15e9212b7a76b76abbed70a35d7f908`. Fresh official Releases API confirms V21.0.0-research (published 2026-12-05; prerelease) remains newest; V20.0.0-development is next. Both are prereleases; V20 remains the requested baseline.

## Experiment
Recomputed exact between-node gaps across all 16 archived radial profiles by evaluating each segment's endpoints and stationary point. Screened two idealized geometric remedies: exact parabolic obstacle-conforming reconstruction, and minimum local lift at the worst violating point. This is analytical post-processing only; neither remedy was inserted into the FE assembly or active-set solver and no equilibrium re-solve was performed.

## Results
- Baseline positive gaps: 16/16.
- Ideal curved-surface reconstruction: zero geometric gap by construction for all 16 profiles.
- Maximum local lift needed at the worst point: 7.8125e-5 mm.
- Maximum baseline gap: 7.8125e-5 mm.
- Archived Hertz force-relative errors remain 0.9061% to 13.0043%; this post-process does not change them.

| Case | n/contact radius | Exact baseline gap (mm) | Minimum local lift (mm) | Force error |
|---:|---:|---:|---:|---:|
| 0 | 4 | 7.8125000e-5 | 7.8125000e-5 | 4.0795% |
| 1 | 8 | 1.9531250e-5 | 1.9531250e-5 | 3.5639% |
| 2 | 16 | 4.8828125e-6 | 4.8828125e-6 | 3.3951% |
| 3 | 32 | 1.2207031e-6 | 1.2207031e-6 | 3.3354% |
| 4 | 16 | 4.8828125e-6 | 4.8828125e-6 | 10.5063% |
| 5 | 16 | 4.8828125e-6 | 4.8828125e-6 | 1.7511% |
| 6 | 16 | 4.8828125e-6 | 4.8828125e-6 | 3.3951% |
| 7 | 16 | 4.8828125e-6 | 4.8828125e-6 | 4.7775% |
| 8 | 16 | 4.8828125e-6 | 4.8828125e-6 | 6.4088% |
| 9 | 32 | 1.2207031e-6 | 1.2207031e-6 | 0.9061% |
| 10 | 16 | 4.8828125e-6 | 4.8828125e-6 | 2.5068% |
| 11 | 16 | 4.8828125e-6 | 4.8828125e-6 | 2.2846% |
| 12 | 16 | 4.8828125e-6 | 4.8828125e-6 | 3.7777% |
| 13 | 16 | 4.8828125e-6 | 4.8828125e-6 | 2.5893% |
| 14 | 16 | 4.8828125e-6 | 4.8828125e-6 | 13.0043% |
| 15 | 16 | 4.8828125e-6 | 4.8828125e-6 | 2.6724% |

## Limits
Curved interpolation can alter the displacement field; local lifting changes strain, stress, energy and reactions. Neither has been assembled and solved. Force balance, energy consistency, complementarity, convergence and solver-level gap acceptance remain unverified. This is synthetic geometry, not cartilage validation.

## Reproduction
Run `b117_contact_remedy_screen.py` with V21 candidate `benchmark_020_profiles.json` and `benchmark_020_results.json`. Standard-library-only script. Input blob SHAs: profiles `6a170623ef124ddc1a04a368ed904f72bafe8753`; results `133dce24793b8b7b2d1cafb75ec6e35b51b82473`.

Next gate: implement one correction inside FE assembly and rerun all 16 solver cases with unchanged force, energy, complementarity and continuous-gap tolerances. No solver-level pass is claimed.
