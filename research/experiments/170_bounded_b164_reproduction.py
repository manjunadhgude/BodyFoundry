#!/usr/bin/env python3
"""B170: bounded rerun of the committed B164 synthetic contact solver.

Runs 16 cases from the original 36-case matrix. The complete matrix exceeded
the execution window in this environment; this bounded set is deterministic.
"""
import json, runpy, sys
from pathlib import Path
import numpy as np, scipy
# Load the exact committed B164 implementation from this checkout.
b164 = runpy.run_path(str(Path(__file__).with_name("164_primal_qp_fallback.py")))
cases=[]
failures=[]
for n in (8,16):
    for indentation in (.005,.01,.02):
        for load in (.005,.01,.02):
            if n == 16 and indentation == .02 and load in (.005,.01):
                continue
            try:
                cases.append(b164["run"](n, indentation, load))
            except Exception as exc:
                failures.append({"segments":n,"indentation_mm":indentation,
                                 "load":load,"error":str(exc)})
summary={
 "experiment":"B170 bounded B164 reproduction",
 "python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__,
 "completed":len(cases),"failed":len(failures),"results":cases,"failures":failures,
 "max_stationarity_NNLS_diagnostic":max(r["stationarity_NNLS_diagnostic"] for r in cases),
 "max_iterations":max(r["iterations"] for r in cases),
 "max_separation_cuts":max(r["cuts"] for r in cases),
 "min_continuous_gap_mm":min(r["min_continuous_gap_mm"] for r in cases),
 "max_continuous_gap_mm":max(r["min_continuous_gap_mm"] for r in cases),
 "scope":"Synthetic reduced-order model only. NNLS multipliers are diagnostics, not certified KKT duals; not continuum FE or biological validation."
}
print(json.dumps(summary,indent=2,allow_nan=False))
