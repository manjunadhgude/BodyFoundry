# B119 — independent re-execution audit of B118 projection

Date: 2026-12-13. Research-only. No production changes.

## Fresh state inspection
- Official Releases API: newest published release remains `v21.0.0-research` (published 2026-12-05, prerelease); next is `v20.0.0-development` (2026-12-04, prerelease). V20 remains the requested baseline.
- V21 release notes explicitly state all 16 synthetic contact configurations fail the continuous-gap gate. The V21 release includes an APK and source ZIP; the candidate Git tree is research-only and does not contain the Android application source.
- Research branch head before this checkpoint: `572100ed97bc84811ec306f316d93a52f7c77adb`.
- Re-read B118 source, report, ledger, V21 solver and both archived JSON inputs. Input blob SHAs remain profile `6a170623ef124ddc1a04a368ed904f72bafe8753`, results `133dce24793b8b7b2d1cafb75ec6e35b51b82473`.

## Independent execution
Reimplemented the B118 piecewise-linear segment maximum and greedy two-endpoint nodal-lift loop in a separate JavaScript runtime, using the fetched V21 JSON directly. This is an independent execution of the algorithm, not execution of the committed Python file or the FE solver.

The independent run exactly reproduced:
- 16/16 profiles at or below the (10^{-12}) mm geometric tolerance.
- Maximum initial gap: (7.812500000000007\times10^{-5}) mm.
- Maximum final gap: (1.734723475976807\times10^{-18}) mm.
- Maximum nodal lift: (1.220703125\times10^{-4}) mm.
- Iterations: 4, 6, 10 or 20; maximum 20.
- Case-level values are recorded in `119_independent_projection_reexecution.json`.

No case failed the projection loop or iteration limit. Floating-point residual in the two 65-node profiles is ~(1.73\times10^{-18}) mm, far below the specified tolerance.

## What this independently confirms
It confirms that the B118 algorithm and its reported geometric feasibility counts are reproducible from the archived profiles. It does not validate a finite-element correction. B118 lifts nodal displacements after the original solve; it does not reassemble stiffness, re-equilibrate, recompute reactions/stress/energy, or retest active-set complementarity. The archived Hertz force errors therefore remain baseline values, not post-projection values.

## Solver execution blocker
The V21 solver imports NumPy and SciPy sparse linear algebra/integration. The current GitHub file-reading route retrieves source and text JSON but does not provide a cloned working tree or a Python environment with the pinned dependencies and local files. The binary release source archive has not been materialized. Therefore no honest solver-level B119 rerun is claimed.

## Next solver gate
Do not treat geometric projection as a fix. The next implementation must insert the stationary-point gap constraint into the FE equilibrium solve, re-equilibrate each of the 16 cases, then report unchanged acceptance metrics: continuous gap, force error, free-DOF residual, force balance, energy identity, complementarity, deformation Jacobian and active-set convergence. Keep the original tolerances.

No measured biological dataset was used. No tissue validation, APK rebuild, rendered animation review or exercise guidance was produced. No production files, APK or animation changed; no external contact or expenditure.
