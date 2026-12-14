#!/usr/bin/env python3
"""B143: reproduce published mean-parameter Zener cartilage creep curves.

Standard library only. This is an equation/summary-statistic audit, NOT a
refit to raw specimens or independent validation of the constitutive model.
"""
import json, math

SIGMA_MPA = 1.0
CASES = {
    "five_hour_fit": {"E1_MPa": 3.6, "E2_MPa": 3.2, "tau_s": 1688.0},
    "one_hour_fit": {"E1_MPa": 4.7, "E2_MPa": 3.2, "tau_s": 781.0},
}
TIMES_S = (0, 60, 3600, 18000)

def strain(t_s, e1, e2, tau, sigma=SIGMA_MPA):
    if min(e1, e2, tau, sigma) <= 0 or t_s < 0:
        raise ValueError("positive moduli, time constant, stress and nonnegative time required")
    return sigma/e1 + sigma/e2 * (1.0 - math.exp(-t_s/tau))

def main():
    out = {"benchmark": "Seiferheld et al. 2025, unconfined Zener summary means",
           "equation": "eps(t)=sigma/E1 + sigma/E2*(1-exp(-t/tau))",
           "stress_MPa": SIGMA_MPA, "results": {}}
    for label, p in CASES.items():
        out["results"][label] = {
            "parameters": p,
            "strain": {str(t): strain(t, p["E1_MPa"], p["E2_MPa"], p["tau_s"])
                       for t in TIMES_S}
        }
    a = out["results"]["five_hour_fit"]["strain"]
    b = out["results"]["one_hour_fit"]["strain"]
    out["five_hour_minus_one_hour_fit_extrapolated_strain_at_5h"] = a["18000"] - b["18000"]
    assert abs(a["0"] - SIGMA_MPA/3.6) < 1e-12
    assert a["18000"] > a["3600"] > a["60"] > a["0"]
    assert b["18000"] > b["3600"] > b["60"] > b["0"]
    assert out["five_hour_minus_one_hour_fit_extrapolated_strain_at_5h"] > 0
    print(json.dumps(out, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
