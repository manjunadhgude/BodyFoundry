"""Exact minimum of a quadratic inter-node contact gap.

Research-only primitive. For a linearly interpolated nodal displacement and
quadratic obstacle, the gap on one segment is quadratic. Endpoint checks alone
are insufficient; this function checks the exact segment minimum.
No FE equilibrium, contact force, or biological validation is implemented.
"""
from __future__ import annotations


def segment_gap_minimum(g0: float, g1: float, curvature: float) -> tuple[float, float]:
    """Return (natural_coordinate, minimum_gap) for t in [0, 1].

    g(t) = (1-t)*g0 + t*g1 + curvature*t*(1-t).
    """
    a = -curvature
    b = g1 - g0 + curvature
    candidates = [(0.0, g0), (1.0, g1)]
    if abs(a) > 1e-15:
        t = -b / (2.0 * a)
        if 0.0 < t < 1.0:
            candidates.append((t, a*t*t + b*t + g0))
    return min(candidates, key=lambda item: item[1])


def _self_test() -> None:
    tests = [
        ("safe_linear", 0.1, 0.2, 0.0, 0.1),
        ("hidden_midspan_penetration", 0.0, 0.0, -0.4, -0.1),
        ("positive_bulge", 0.0, 0.0, 0.4, 0.0),
        ("endpoint_minimum", 0.0, 0.3, -0.2, 0.0),
        ("asymmetric_hidden_penetration", 0.02, 0.12, -0.5, -0.06),
    ]
    for name, g0, g1, curvature, expected in tests:
        t, gap = segment_gap_minimum(g0, g1, curvature)
        assert 0.0 <= t <= 1.0, (name, t)
        assert abs(gap - expected) < 1e-12, (name, t, gap, expected)
        print(f"{name}: t={t:.6f}, min_gap={gap:.12g} mm-equivalent")


if __name__ == "__main__":
    _self_test()
