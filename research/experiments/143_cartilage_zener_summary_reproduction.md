# B143 — published cartilage Zener equation audit

Date: 2026-12-14. Research-only; no production changes.

## Prior-work and release inspection
- Read the existing research ledger through B140 and the B141 measured-tissue benchmark report. The prior conversation's B142 licence finding is now independently confirmed against Mendeley Data V2 and the publisher PDF.
- Queried the official GitHub Releases API. V21.0.0-research (published 2026-12-05, prerelease) remains the newest returned release; V20.0.0-development remains the requested baseline. V21 assets list source ZIP 220,406,092 bytes with GitHub digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. This is GitHub asset metadata, not a local binary hash. Release notes explicitly say all 16 synthetic contact configurations fail the continuous-gap gate.
- Confirmed the research branch and B141 report exist. No B142 artifact exists on the branch; the prior B142 conversation report must not be represented as a GitHub commit.

## New primary-source details
Dataset: Seiferheld et al., *Cartilage Creep Duration Dataset*, Mendeley Data V2, DOI 10.17632/xymm6fyfb4.2, published 2025-03-24, CC BY 4.0.
Article: Seiferheld et al., *Confined and unconfined articular cartilage mechanics: Effect of creep duration on estimations of mechanical properties*, J Mech Behav Biomed Mater 167 (2025) 106982, DOI 10.1016/j.jmbbm.2025.106982, publisher PDF marked CC BY 4.0.

Newly confirmed design details from the article:
- 20 full-thickness bovine cartilage plugs harvested from 3 bovine knees; every sample underwent both confined and unconfined compression, with test order counterbalanced (10 each order).
- Hence 40 condition-specific traces, but only 20 paired biological samples and 3 source knees. Do not treat 40 traces as 40 independent biological specimens. A donor/knee-level holdout is the strongest leakage-resistant split available, though n=3 severely limits its precision.
- 1 MPa creep load for 5 h at 10 Hz; nominally 180,000 samples per trace, or 7.2 million time points across 40 traces if the full hold intervals are sampled exactly at 10 Hz. This is arithmetic, not verified CSV row counts.
- Confined configuration: 6 mm piston in 6.2 mm chamber, porous plate nominal pore size 40 micrometres; unconfined configuration uses 12 mm piston.
- Paper fits a Zener/Kelvin-Voigt representation to unconfined compression and a nonlinear finite-deformation biphasic model to confined compression. Do not use one model across both boundary conditions.
- MATLAB R2023b, lsqcurvefit for unconfined, lsqnonlin for confined, 15 spatial grid points and 0.5 s temporal step in the reported biphasic implementation.
- Reported unconfined 5 h mean parameters: E1=3.6 MPa, E2=3.2 MPa, tau=1688 s; 1 h fit: E1=4.7 MPa, E2=3.2 MPa, tau=781 s. The article reports 5 h unconfined R²=0.96±0.02 and strain RMSE about 0.01. Confined 5 h aggregate modulus HA=0.34±0.12 MPa; initial permeability k0=0.17e-15 m^4 N^-1 s^-1. These are published aggregate results, not newly fitted BodyFoundry values.
- Dataset V2 page explicitly specifies CC BY 4.0. Raw CSV/MAT download has not been obtained in this run.

## Executed reproducible test
Run:
```bash
python research/experiments/143_cartilage_zener_summary_reproduction.py
```
Python standard library only. Evaluates the published unconfined Zener equation at t=0, 60, 3600 and 18000 seconds using the two published parameter sets, then checks monotonicity and the zero-time equation. Expected five-hour-fit strains: 0.2777777778, 0.2886905022, 0.5532413098, 0.5902704706. Expected one-hour-fit parameter extrapolation: 0.2127659574, 0.2358746187, 0.5221543812, 0.5252659574. At 5 h the difference between the two fitted parameter sets' predictions is 0.0650045132 strain.
All assertions pass. This verifies equation implementation and arithmetic against published mean parameters only; it is NOT raw-data refitting, independent reproduction of paper's fitting pipeline, or empirical validation of BodyFoundry.

## Acquisition / validation gates still open
- The dataset's CC BY 4.0 rights are clear, but this run did not obtain CSV/MAT bytes. Mendeley Data API docs indicate public file metadata/download routes; no file UUID or final download URL was successfully resolved here.
- No raw curve row counts, missingness, force calibration, units, or checksum was verified.
- Do not claim BodyFoundry cartilage model validated until raw curves are parsed, confined/unconfined curves remain separate, and model fitting uses knee-level held-out evaluation.
- Bovine ex-vivo data do not directly establish human in-vivo cartilage behaviour.

## Sources
- Dataset V2 and licence: https://data.mendeley.com/datasets/xymm6fyfb4/2
- Version comparison and protocol: https://data.mendeley.com/datasets/compare/xymm6fyfb4
- Primary article DOI: https://doi.org/10.1016/j.jmbbm.2025.106982
- Publisher PDF: https://vbn.aau.dk/ws/files/780334943/1-s2.0-S1751616125000980-main.pdf

No data redistributed, no external contact, no expenditure, no APK/production/animation change.
