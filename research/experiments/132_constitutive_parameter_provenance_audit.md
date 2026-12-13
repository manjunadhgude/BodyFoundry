# B132 — constitutive parameter provenance and comparability audit

Date: 2026-12-14. Research-only. No production or exercise guidance.

## Fresh repository and release inspection
- Official Releases API returned V21.0.0-research as newest published prerelease (2026-12-05), followed by V20.0.0-development (2026-12-04). V21 remains a prerelease, not a stable release.
- V21 source ZIP asset is listed at 220,406,092 bytes with GitHub asset digest `sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`. This is GitHub's reported digest; no local binary hash was calculated.
- The V20 main-branch commit tree fetched in this run contains only `README.md`. V20 source is attached as a release ZIP asset (233,786,061? APK; source asset metadata should be consulted separately); no V20 material source file was available in the branch tree.
- The `research/v21-candidate` branch contains research scripts and batch artifacts, not the full Android application source. The research ledger head inspected before this run was `120bfb7aa6cebbe85d9354fe193acef4419c0c60`, matching the B131 checkpoint.

## What the actual B003 source says
Inspected the complete `research/v21-candidate/research/experiments/batch_003_120.py` and its report. Its energy-function coefficient tuples are:
- active_muscle: `(mu=.10, nu=.02, K=5, k=.3, b=4, T=.05)`
- tendon_ligament: `(mu=.12, nu=.05, K=10, k=3, b=5, T=0)`
- cartilage_solid: `(mu=.30, nu=.12, K=15, k=0, b=1, T=0)`

The source and B003 report explicitly classify these as synthetic coefficients. The parameter tuple is not a table of Young's moduli; its entries feed a particular six-parameter hyperelastic/fiber-reinforcement energy expression. The inspected source does not declare physical units or a human-data calibration provenance for these coefficients.

## Executed reproducibility gate
Added and ran `132_constitutive_parameter_provenance_audit.py` with Python 3 standard library. Assertions passed for:
- exact six-parameter tuple shape for all three families;
- nonnegative coefficient values;
- five published human tendon regional modulus references retained from B131;
- explicit absence of unit declaration and empirical calibration declaration in the B003 source.

Result: a dimensional comparison between B003's `tendon_ligament` tuple and Blaker et al.'s human regional modulus means is **not permitted**. It would be scientifically invalid to say the synthetic coefficients are above/below human tendon modulus or to convert them to a Young's modulus without deriving the constitutive tangent under a specified state, direction, and unit system. Even such a derived tangent would remain synthetic unless calibrated and independently validated.

Blaker et al. (2026) report regional mean moduli of 623.45–798.88 MPa. These are published descriptive group means from eight donors, not individual specimen rows. B131 already documents donor clustering and the same-cohort relationship to Ashton et al. 2024.

## Important distinction: benchmark_020
V21's `benchmark_020.py` uses `E=1.0` with an explicitly synthetic axisymmetric linear-elastic contact benchmark. Its source defines force in N and length in mm, so its numerical E has the dimensional unit N/mm² (= MPa) inside that benchmark. It is nevertheless a synthetic contact test coefficient, not a tendon material parameter and not a measured cartilage modulus. It must not be substituted into the tendon comparison.

## Failed/access checks and remaining blocker
- No V20 source archive bytes were acquired; therefore no V20 constitutive table was inspected.
- No V21 release source ZIP bytes were acquired; the visible V21 candidate research scripts are not a substitute for the Android source archive.
- No specimen-level tendon/ligament raw data were acquired or fitted.
- No FE solver was run in this audit. This was a source-provenance and dimensional-validity experiment only.

## Six priorities
- Muscle deformation: B003's active-muscle coefficients are synthetic; no new measured 3D deformation validation.
- Tendon: B003 tendon/ligament tuple has no physical unit declaration or empirical calibration provenance; no legitimate comparison to human MPa means yet.
- Ligament: same synthetic tuple limitation; no new ligament material validation.
- Cartilage: B003 cartilage-solid tuple is synthetic; no measured biphasic parameter validation.
- Incorrect-form animations: no actual rendered animation was independently reviewed.
- Integrated biomechanics/contact: benchmark_020 remains a synthetic contact verification; no new solver run.

## Reproduction
```bash
python 132_constitutive_parameter_provenance_audit.py
```
Python 3, standard library only. The script and report are source-derived audits; no raw human data are redistributed.

## Sources
- B003 source: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/batch_003_120.py
- B003 report: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/batch_003_120.md
- Blaker et al. 2026: https://doi.org/10.1177/23259671261425673
- V21 release and source asset: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- V20 release and source asset: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v20.0.0-development
