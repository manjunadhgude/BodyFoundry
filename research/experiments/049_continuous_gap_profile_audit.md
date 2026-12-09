# B049 — Independent continuous-gap profile audit

Date: 2026-12-10 (Asia/Kolkata)
Branch: `research/biomechanics-validation`
Parent: `e3b219972275d7c4b9d1ec9800411a29ae4bb2c3`

## Fresh release and prior-work inspection

Queried the GitHub releases collection and confirmed `v21.0.0-research` is the newest returned published release (published 2026-12-05); it is explicitly a prerelease. Its release notes state that all 16 synthetic contact configurations fail the continuous-gap gate. V20.0.0-development remains the requested baseline prerelease.

Read the current research ledger and B048. Inspected the V21 candidate's `benchmark_020.py`, `benchmark_020_profiles.json`, and `benchmark_020B.md`. The V21 source archive remains a 220,406,092-byte release asset; its listed SHA-256 digest is `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`. Binary retrieval still fails in this execution environment, so the full source archive was not extracted or locally hashed.

## New executed check

Rather than claiming to have rerun the finite-element solver, this experiment independently post-processes the 16 archived surface profiles. For each profile it linearly interpolates nodal vertical displacement at 4,001 radial sample points over 0 to 2 contact radii, evaluates the analytical paraboloid obstacle (indentation 0.01 mm, indenter radius 100 mm), and records the largest positive obstacle-minus-surface gap.

This is an independent profile audit, not a solver rerun. The script is `audit_049.py`; its pinned input is the existing candidate-branch `benchmark_020_profiles.json` (blob `6a170623ef124ddc1a04a368ed904f72bafe8753`).

### Results

All 16 archived profiles were processed. Maximum between-node penetration:

- 4 elements/contact radius (9 surface nodes): **0.000078125 mm** at r=0.125 mm.
- 8 elements/contact radius (17 nodes): **0.00001953125 mm** at r=0.0625 mm.
- 16 elements/contact radius (33 nodes): **0.0000048825 mm** at r=0.0315 mm.
- 32 elements/contact radius (65 nodes): **0.000001220625 mm** at r=0.0155 mm.

The four-point refinement sequence decreases strictly; the coarse-to-finest reduction is 64×. The other 12 configurations each reproduce a maximum of 0.0000048825 mm at r=0.0315 mm under this archived profile interpolation and sampling convention.

### Interpretation and limitations

The archived profiles reproduce the continuous-gap failure in a transparent independent post-processing check. Refinement reduces the sampled penetration, but does not make it identically zero. Whether the finest value is acceptable depends on a predeclared physically meaningful tolerance and the units/scales of the actual application; no tolerance is invented here.

This does not establish the UI case-ID mapping, prove a complete contact algorithm, or validate biological cartilage/joint contact. The profile file contains already-computed synthetic results. No biological dataset was acquired. No human tissue validation or independent gym-animation review occurred.

## Reproducibility

Run:
```bash
python audit_049.py benchmark_020_profiles.json audit_049_results.json
```

The script uses only Python's standard library. It asserts 16 ordered profiles, 4,001 samples/profile, the expected four refinement values (within 1e-12 mm), and strictly decreasing refinement penetration. The calculation was executed in this run in an isolated JavaScript runtime against the exact fetched JSON; the committed Python script is the portable repeatable implementation, but was not itself executed here because the repository source ZIP/raw download is blocked by DNS in the container.

## Scope

No production APK, release, exercise animation or V21 source was modified. No external people contacted; no spending.
