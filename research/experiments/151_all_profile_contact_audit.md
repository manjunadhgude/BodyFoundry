# B151 — Full archived V21 contact-profile audit

Inspected B148–B150, the full research ledger, the V21 release collection, and the B048 solver methodology. Fresh Releases API confirms V21.0.0-research is the newest published prerelease (2026-12-05); V20.0.0-development remains the requested baseline. V21 release notes explicitly say all 16 synthetic contact configurations fail the continuous-gap gate.

## New result
Fetched the exact archived profile blob `6a170623ef124ddc1a04a368ed904f72bafe8753` and independently post-processed all 16 profiles. For the baseline analytical Hertz reference (E=1 N/mm², ν=.30, R=100 mm, δ=.01 mm), reaction-force error ranges from **0.9061% to 36.9295%**. Nodal pressure RMSE ranges from **6.92e-5 to 6.29e-4 N/mm²**. The first four profiles reproduce B149: force errors 4.0795%, 3.5639%, 3.3951%, 3.3354%. Their estimated maximum positive linearly interpolated gaps are 7.8125e-5, 1.953125e-5, 4.8828125e-6 and 1.220703125e-6 mm.

## Interpretation and limits
The wider 16-profile audit shows substantial heterogeneity, but it is **not** the requested crossed mesh/domain matrix. B048 documents 16 cases spanning mesh, domain, Poisson ratio and formulation changes; this audit does not reconstruct each exact input combination or UI-case mapping. Therefore no causal mesh/domain effects are inferred from the whole 16-row set. The gap calculation is a piecewise-linear radial post-processing estimate, not evaluation of the continuous FE field. This is synthetic code-verification evidence only.

## Reproduction
`python 151_all_profile_contact_audit.py benchmark_020_profiles.json` (standard library only). The equivalent calculation was executed in an isolated JavaScript runtime against the exact Git blob. The committed Python CLI was not executed from a fresh checkout.

No raw biological data, animation review, APK build or production modification. No external contact or expenditure.