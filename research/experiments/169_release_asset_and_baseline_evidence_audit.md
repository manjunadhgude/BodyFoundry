# B169 — release asset and baseline evidence audit (2026-12-15)

## Continuity and release verification
Inspected the research branch `research/biomechanics-validation`, the full research ledger (blob SHA before this checkpoint: `3c02db1982bc8ae9811106a1649e0f30631f7ce5`), and B168 report (blob SHA `85a04265a610efd37f522675ad08070f4ac9c34f`). Branch search confirms `research/biomechanics-validation` exists.

Freshly queried the official GitHub Releases API (five most recent records). V21.0.0-research, published 2026-12-05 and marked prerelease, is the newest published release returned. V20.0.0-development, published 2026-12-04 and marked prerelease, is the requested baseline. Neither is a stable release.

V21 release assets:
- APK 233,802,584 bytes; GitHub asset digest SHA-256 `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`.
- Source ZIP 220,406,092 bytes; GitHub asset digest SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`.
V21 release notes explicitly say its 16 synthetic contact configurations all fail the continuous-gap gate. The release remains research-only.

V20 baseline assets:
- APK 233,786,061 bytes; GitHub asset digest SHA-256 `6457f4484be25b9917513ff15e7fe5ce3ce47bc3cb409688b9502890a9efa909`.
- Source ZIP 220,303,572 bytes; GitHub asset digest SHA-256 `b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698`.
These are GitHub API asset digests, not locally recomputed checksums. Binary source ZIP was not downloaded/extracted, so no local source inspection or Android build was possible.

## New baseline content recovered from the official V20 release notes
The V20 release notes explicitly describe the following existing research assets:
1. Six OpenSim Arm26 static muscle–tendon equilibrium solvers coupled to volume-preserving affine deformation of six selected Z-Anatomy surfaces; 2,989 supported states out of 3,000 attempted, eleven withheld, and 30 mesh volume-invariance checks. The notes explicitly state this is not an in-vivo deformation model.
2. Seven homogeneous tissue specimen models using published Open Knee(s) coefficients, including six tendon/ligament materials and articular cartilage; 329 cases tested with numerical energy-derivative checks. A separate linear biphasic cartilage drainage model was compared with a numerical diffusion solution. The notes explicitly disclaim patient-specific force or injury prediction.
3. 52 source-recorded IntelliRehabDS motion samples across nine gestures, including 25 samples labelled incorrect by the original study annotators, with 1,889 sampled frames and CC BY 4.0 attribution. The original annotators did not review BodyFoundry's rendering; these are not loaded gym-technique assessments and do not establish independent review of BodyFoundry animations.

This clarifies that V20 already contains substantial synthetic tissue mechanics and a small source-labelled incorrect-motion playback set. The remaining gap is not absence of all tissue code or all incorrect labels; it is independent measured validation of physiological deformation, specimen-level constitutive response, task-relevant loading, and qualified review of the actual rendered animation.

## B168 dataset access re-check
The Zenodo record 4895233 was opened again. It lists 30 MAT files (six subjects × five tasks), 8.8 GB total, and the s1-raises.mat file at 289.1 MB with publisher MD5 `c9fb301bb5a14bd1d57f916f8a2379a0`. Record date/version: v1, published 2021-06-02. The page exposes the public direct file URL and the ultrasound task description (soleus B-mode, 60 fps, ~24 s/task). A fresh binary download was not completed; no local checksum, MAT parsing, fascicle tracking or numerical result is claimed. This remains an acquisition lead, not empirical validation.

## Execution and acceptance
No new numerical biomechanics experiment was run in B169. This checkpoint is a source-of-truth audit of official release metadata and release-note claims. The B20/V21 asset digests above are server-provided metadata, not local verification.

No production release, APK, animation or user-facing exercise guidance was modified. No external people were contacted and no money was spent. Next evidence gate remains acquisition and hashing of one licensed raw ultrasound MAT file, followed by a subject-aware 2D fascicle tracking evaluation; separately, extract the V20/V21 source ZIP only when binary transfer is available and inspect the existing tissue/contact code before designing another solver experiment.
