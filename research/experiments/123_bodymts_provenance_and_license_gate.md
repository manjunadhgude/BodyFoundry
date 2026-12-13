# B123 — gym-form benchmark provenance and license gate

Date: 2026-12-13. Research-only; no production or animation changes.

## Prior state inspected
Read the current research ledger through B122 and the complete B122 cartilage donor/order audit. The live branch exists as `research/biomechanics-validation`. The ledger's latest recorded release verification is V21.0.0-research (2026-12-05 prerelease), with V20.0.0-development as the requested baseline. A fresh Releases listing could not be retrieved through the available GitHub/web interfaces in this run, so no newer-release claim is made.

## New source audit: BodyMTS
Inspected the complete upstream README at:
https://github.com/Privcy/mts-squats-deadlifts
Default-branch README blob SHA: `030520930f79db714a1c13d33feadfe2ca25d872`.

The README describes an implementation and a dataset of 1,905 repetition videos from 14 participants, five exercises (back/front/dumbbell/goblet squats and stiff-leg deadlift), and correct/incorrect labels said to have been independently checked by two licensed physical therapists. It reports Cohen's kappa 0.694 and 85% raw agreement. It reports an 80/10/10 split, but the inspected README does not state whether this split is participant-independent, repetition-random, or session-independent. It also does not expose participant IDs/split manifests or raw videos in the inspected repository README.

The README reports test accuracies of 93.89% overall for RTMPose+ROCKET, with exercise-specific values including 89.19% on stiff-leg deadlift. These are author-reported results; this audit did not rerun the pipeline or inspect the underlying videos/labels.

## Material provenance/access blockers
Two expected repository paths returned GitHub API 404:
- `LICENSE`
- `requirements.txt`

The README has a License table-of-contents entry but the retrieved content does not include an actual licence statement or licence grant. Therefore the repository code licence is unverified, and the dataset/video redistribution licence is also unverified. A 404 for these paths does not prove no licence exists under another filename or external agreement; it means no licence file was available at those exact paths.

The README's installation section refers generically to requirements.txt and lists sktime, scikit-learn, MediaPipe/OpenPose/RTMPose, NumPy and pandas, but no exact package versions or lockfile were available at the inspected paths. Exact reproducible environment cannot be pinned from this README.

## Critical distinction for BodyFoundry
The two physical-therapist reviewers reportedly labelled the source repetition clips. This is evidence of expert-labelled source data, not independent review of BodyFoundry's rendered incorrect-form animations. It cannot authorize those animations as safe or validated exercise instruction.

Before using this benchmark:
1. Obtain explicit dataset/video use and redistribution terms.
2. Obtain the actual video files and their manifest/hashes.
3. Obtain the participant-level split manifest and confirm no participant leakage.
4. Verify reviewer credentials/protocol and the label definitions per exercise/error class.
5. Run a locked environment and report subject-held-out performance, per-class sensitivity/specificity, confusion matrices and uncertainty.
6. Separately compare BodyFoundry's rendered animation against measured source kinematics and obtain independent qualified review of the rendered result.

## Result
This is a provenance and validation-gate audit, not a new classifier experiment. No raw videos were downloaded, no model was run, no animation was reviewed, and no new accuracy score is claimed. The candidate is useful for discovering a possible evaluation pipeline, but not yet a cleared data asset or independently reviewed animation benchmark.

## Sources
- BodyMTS README: https://github.com/Privcy/mts-squats-deadlifts/blob/main/README.md
- Repository: https://github.com/Privcy/mts-squats-deadlifts
- Search result summary of the same README: https://github.com/Privcy/mts-squats-deadlifts

No external people contacted, no money spent, no production/APK/animation changes.
