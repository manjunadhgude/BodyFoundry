#!/usr/bin/env python3
"""B144: audit published unconfined cartilage Zener parameter convergence by test duration.
Standard library only. Uses published Table 3 summary means, not raw specimen data.
"""
import json
ROWS = [
(15,6.5,3.6,287,-3.92,.14),(30,5.5,3.3,482,-1.03,.09),
(45,5.0,3.2,644,-.04,.06),(60,4.7,3.2,781,.40,.05),
(90,4.3,3.2,998,.75,.03),(120,4.1,3.2,1165,.87,.02),
(180,3.8,3.2,1405,.94,.01),(240,3.7,3.2,1568,.96,.01),
(300,3.6,3.2,1688,.96,.01)]
REF = (3.6,3.2,1688)
out=[]
for minutes,e1,e2,tau,r2,rmse in ROWS:
    errs=[abs(v-r)/r*100 for v,r in zip((e1,e2,tau),REF)]
    out.append({"minutes":minutes,"E1_MPa":e1,"E2_MPa":e2,"tau_s":tau,
                "R2":r2,"RMSE_strain":rmse,
                "relative_error_pct":{"E1":errs[0],"E2":errs[1],"tau":errs[2]}})
gate=next(x for x in out if x["R2"]>=.90 and max(x["relative_error_pct"].values())<=10)
assert len(out)==9 and gate["minutes"]==240
assert out[6]["relative_error_pct"]["tau"]>10
assert out[3]["R2"]<.90
print(json.dumps({"reference_5h":{"E1_MPa":REF[0],"E2_MPa":REF[1],"tau_s":REF[2]},
 "gate":"R2 >= 0.90 and all parameter relative errors <= 10% versus 5h",
 "first_passing_duration_minutes":gate["minutes"],"rows":out,
 "scope":"published aggregate table audit only; not raw-data refit"},indent=2))
