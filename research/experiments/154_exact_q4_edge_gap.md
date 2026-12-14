# B154 — exact straight-Q4-edge gap minimizer

Inspected B153 source/results, B151 ledger and the official Releases API. Latest published release remains V21.0.0-research (2026-12-05, prerelease); V20.0.0-development is the requested baseline (2026-12-04, prerelease). V21 notes continue to label the candidate research-only and state that all 16 contact configurations fail the continuous-gap gate.

## Mathematical correction
For the straight top edge of a bilinear Q4 element, the edge shape functions reduce to linear interpolation. Thus the vertical displacement along that edge is linear. With a parabolic rigid obstacle, the gap is a convex quadratic:
\[
g(r)=u_0 + m(r-r_0)-\delta+\frac{r^2}{2R},\quad
m=\frac{u_1-u_0}{r_1-r_0}.
\]
Its unconstrained stationary point is \(r^*=-mR\). Clamp \(r^*\) to the segment and evaluate \(g\) there. This is the exact minimum for this straight-edge/parabolic-obstacle geometry; it is not a general curved Q4 surface result.

## Executed test
Python deterministic test (seed 154): 250 generated segments, each compared with 20,001-point dense sampling, plus three endpoint/interior cases. All assertions passed. Maximum absolute difference between exact and sampled minima: 4.387740171196697e-12 mm. The analytic value was never above the dense-sampled minimum beyond 1e-12 mm.

## Critical data limitation
B153's committed JSON stores aggregate penetration maxima and solver diagnostics, but not the radial coordinates and vertical displacement at every top-edge node. Therefore B154 cannot honestly report exact recomputed minima for the original 12 solver cases. The prior B153 maxima remain sampled estimates. To evaluate those cases, the solver must be rerun with boundary vectors saved.

No APK, production release, animation or scientific source data changed. No raw biological validation or independent animation review was performed.