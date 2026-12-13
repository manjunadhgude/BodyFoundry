# B120 — independent reproduction and accuracy-gate audit of B003 coupled Biot cases

Date: 2026-12-13. Research-only; no production changes.

## Provenance and scope
Inspected the live research ledger through B119, B119 report, B050 batch audit, B003 source and stored result summary. Reimplemented the exact 1-D P2 displacement / P1 pressure backward-Euler scheme from `batch_003_120.py`, including its three parameter sets, meshes 8/16/32 and time-step counts 10/40/160. This is a separate execution of the published formulation, not execution of the entire 120-case B003 script. All 27 combinations were rerun in Python 3.11, NumPy 2.3.5, SciPy 1.17.0.

## Results
- 27/27 synthetic cases completed.
- Maximum pressure nodal relative L2 error: 0.10964079723746231.
- Maximum displacement nodal relative L2 error: 0.21307528974247408.
- Maximum mass-balance residual: 9.35015953551499e-16.
- Maximum momentum residual: 3.87814780289375e-14.
- Maximum interior fluid residual: 2.918672248330978e-16.
- Maximum backward-Euler energy-identity residual: 1.3113642116646673e-14.
- Maximum net-outflow error: 0.015892567552141662.

All conservation/identity checks are near floating-point precision, while field error is materially larger. This independently confirms the B050 warning: passing conservation gates does not establish field accuracy.

## Resolution/time-step observations
At set 2 (zero storage, mode 3), 160 steps:
- n=8: pressure 0.1096408, displacement 0.2130753.
- n=16: pressure 0.0256069, displacement 0.0538000.
- n=32: pressure 0.00408384, displacement 0.0112839.

At set 0, n=32:
- 10 steps: pressure 0.0472501, displacement 0.0464090.
- 40 steps: pressure 0.0115782, displacement 0.0107657.
- 160 steps: pressure 0.00231626, displacement 0.00151120.

Not every mesh/time refinement is monotone for every field and parameter set. For example set 0 pressure error at n=16/160 is 8.48e-5, lower than n=32/160 (0.002316); this interaction warns against claiming a universal convergence order from this small matrix. The current tolerance in the source, 2(freq*h)^2+2/steps, is permissive (up to 2.7883 in the worst case), so all cases can pass despite the largest field errors. This is an acceptance-criterion weakness, not a solver crash.

## Failures and limits
No code execution failures. The independent run reproduces the synthetic scheme, not measured cartilage response. It does not verify 3-D biphasic contact, specimen parameters, physical units, permeability calibration or experimental creep curves. No raw cartilage data was acquired. Do not call these values cartilage accuracy or biological validation.

## Next gate
Before extending this model, tighten field-error acceptance against a predeclared convergence/reference criterion and add a measured creep/relaxation holdout with specimen metadata and licence. Retain conservation and energy gates as separate requirements. No production/APK/animation changes; no external contact or expenditure.
