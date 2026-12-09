# B047 — V21 candidate experiment inventory and contact-gate reconciliation

Date: 2026-12-10
Branch: research/biomechanics-validation
Parent checkpoint: B046 (8492017395eb5b2bc6dff67d9667cb1878ecceb6)
Scope: inspect the V21 candidate research tree and reconcile its pre-existing numerical contact benchmark with the V21 release-level continuous-gap failure. No new biological validation or production change.

## Fresh release check
Queried the official GitHub Releases API. The newest returned release remains v21.0.0-research (published 2026-12-05T11:18:33Z), followed by v20.0.0-development. V21 is a prerelease, not a production release. Its source ZIP asset is 220,406,092 bytes with GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. This is GitHub's asset metadata digest; the ZIP bytes were not acquired or independently hashed in this run.

Research branch head before this commit: 8492017395eb5b2bc6dff67d9667cb1878ecceb6 (B046). V21 candidate branch head: 9e6acaf2b15e9212b7a76b76abbed70a35d7f908. Both branches exist.

## New source inspection: V21 candidate experiment tree
The candidate branch has a substantial research/experiments inventory, not just the small contact UI described in prior notes. Inspected:
- research/README.md (candidate branch)
- research/experiments/benchmark_020B.md
- research/experiments/BATCH_METHODOLOGY.md
- experiments directory manifest

BATCH_METHODOLOGY.md distinguishes numerical verification from empirical validation and independent expert review; explicitly prohibits counting synthetic cases as clinical validation. It defines subject/donor/specimen holdouts and requires raw source hashes, physical units, uncertainty and failed-case records.

## Contact benchmark reconciliation
benchmark_020B.md reports an axisymmetric 4-node bilinear finite-element compression/contact verification:
- 24 homogeneous compression tests passed; maximum relative force residual 2.30e-14.
- Synthetic Hertz contact used E=1 N/mm², nu=0.30, indenter radius 100 mm, indentation 0.01 mm, analytical contact radius 1 mm.
- Finest large-domain case: 10,816 elements; computed force 0.0147847762 N vs analytical 0.0146520147 N (0.9061% relative error).
- 16 Hertz cases satisfied the recorded nodal nonpenetration, nonnegative-reaction, reaction-balance and free-residual checks.
- Dense inter-node sampling nevertheless found curved-obstacle penetration: 7.8125e-5 mm at 4 elements/contact radius, 1.220625e-6 mm at 32 elements/contact radius.
- The report explicitly states this is a synthetic, single-phase, small-strain isotropic elastic benchmark, not biological cartilage validation.

V21 release notes separately state all 16 synthetic contact configurations fail its continuous-gap acceptance gate. These statements are not necessarily contradictory: 020B's 16 cases passed its listed nodal/force/Jacobian gates, while the release-level gate concerns continuous gap. The release notes do not identify whether they use exactly the same 16 configurations or acceptance tolerances. Do not merge the two counts or call the contact solver accepted. A traceable mapping from release case IDs to 020B profiles and a single frozen continuous-gap tolerance is still missing.

## Important limitation / no overclaim
The 020B report was inspected but not re-executed in this run. Its numbers are recorded as prior repository-reported numerical results, not fresh run results. The V21 APK/source ZIP was not downloaded or extracted. No human tissue dataset was acquired. No empirical biological experiment, independent animation review, clinical validation or exercise-safety validation was performed.

## Next reproducible action
1. Obtain the V21 source ZIP bytes; verify SHA-256 against the release manifest independently.
2. Locate the exact V21 contact case registry and map all 16 release configurations to 020B profile IDs.
3. Re-run both the nodal and dense continuous-gap checks with one explicitly defined tolerance and preserve worst-case coordinates.
4. Only after synthetic gates are reconciled, proceed to empirical joint/contact data. Synthetic Hertz tests cannot establish cartilage contact-pressure accuracy.

## Sources
- V21 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- Candidate experiment report: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020B.md
- Candidate batch methodology: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/BATCH_METHODOLOGY.md
- Candidate branch: https://github.com/manjunadhgude/BodyFoundry/tree/research/v21-candidate

## Execution record
- Official release API queried successfully; V21 remains newest in returned listing.
- Both research branches and their heads verified.
- Candidate README, 020B report and batch methodology fetched successfully.
- No solver execution, source archive download, dataset download or biological validation this run.
- No production APK, release or animation modified; no external people contacted; no money spent.
