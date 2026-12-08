#!/usr/bin/env python3
"""Independent Python reproduction of BodyFoundry B021 reduced drainage test.

Numerical verification only: dimensionless 1-D linear confined-compression
surrogate, not a tissue-specific or clinical cartilage model.
Run: python3 research/experiments/022_independent_reproduction.py
Dependencies: Python 3 standard library only.
"""
import math

TARGETS = (0.01, 0.05, 0.1, 0.5, 1.0)

def solve(n, dt):
    dx = 1.0 / n
    a = dt / (dx * dx)
    p = [1.0] * n
    drained = 0.0
    max_balance_error = 0.0
    samples = {}
    for step in range(1, round(1.0 / dt) + 1):
        rhs = p[:]
        diag = [1.0 + 2.0 * a] * n
        diag[0] = 1.0 + a
        diag[-1] = 1.0 + 3.0 * a
        for i in range(1, n):
            multiplier = -a / diag[i - 1]
            diag[i] += multiplier * a
            rhs[i] -= multiplier * rhs[i - 1]
        q = [0.0] * n
        q[-1] = rhs[-1] / diag[-1]
        for i in range(n - 2, -1, -1):
            q[i] = (rhs[i] + a * q[i + 1]) / diag[i]
        drained += dt * 2.0 * q[-1] / dx
        p = q
        mean_p = sum(p) / n
        max_balance_error = max(max_balance_error,
                                abs(mean_p + drained - 1.0))
        t = step * dt
        for target in TARGETS:
            if abs(target - t) < dt / 10.0:
                exact_cells = []
                for i in range(n):
                    value = 0.0
                    for j in range(100):
                        z = (j + 0.5) * math.pi
                        value += (2.0 * (-1) ** j / z * math.exp(-z*z*t)
                                  * (math.sin(z*(i+1)*dx)
                                     - math.sin(z*i*dx)) / (z*dx))
                    exact_cells.append(value)
                exact_mean = sum(exact_cells) / n
                rmse = math.sqrt(sum((x-y)**2 for x, y
                                     in zip(exact_cells, p)) / n)
                samples[target] = (abs(mean_p-exact_mean), rmse)
    return max_balance_error, samples

def main():
    configs = ((20, 0.001), (40, 0.00025), (80, 0.0000625))
    results = [solve(n, dt) for n, dt in configs]
    for (n, dt), (balance, samples) in zip(configs, results):
        assert balance < 2e-14, (n, balance)
        print(f"n={n:2d} dt={dt:g} max_mass_balance_error={balance:.3e}")
        for t in TARGETS:
            force_error, pressure_rmse = samples[t]
            print(f"  t={t:g} force_error={force_error:.9g} "
                  f"pressure_RMSE={pressure_rmse:.9g}")
    for t in TARGETS:
        errors = [r[1][t][0] for r in results]
        assert errors[2] < errors[1] < errors[0], (t, errors)
    print("PASS: conservation threshold and monotonic grid/time refinement")
    print("SCOPE: numerical verification against the script's Fourier reference; "
          "no empirical tissue validation.")

if __name__ == "__main__":
    main()
