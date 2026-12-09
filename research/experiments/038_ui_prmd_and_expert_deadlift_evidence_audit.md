# B038 — Human movement-form evidence audit: UI-PRMD and 2026 expert-reviewed deadlift study

Date: 2026-12-09
Branch: research/biomechanics-validation

## Prior work and release baseline inspected

Read directly from the research branch:
- research/README.md (blob 3fce6903a299b0097d0df44505d12c7ea38a0fcd)
- B035 (blob 0444e082f27f2b700d4c3a4516de80d63b4182a9)
- B036 (blob c911f8311d68902b726a5773c904396faaeac32d)
- B037 (blob 8fa8fddb9eb4076c60f8f46b9af7a337c91f2e8b)
- Confirmed research/biomechanics-validation branch exists through GitHub branch search.

Latest BodyFoundry release could not be freshly retrieved through the available release-page/API route in this run. V21.0.0-research (published 2026-12-05) is therefore the last previously verified release, not newly re-certified latest. V20.0.0-development remains the stated development baseline. Do not claim V21 source archive inspected.

## New benchmark A — UI-PRMD v1.0, public incorrect/suboptimal movement data

Primary record: https://zenodo.org/records/23104965
DOI: 10.5281/zenodo.23104965
Version: 1.0, published 2018-01-11 (record created 2026-10-02)
Creators: Aleksandar Vakanski, Hyung-pil Jun, David Paul, Russell Baker.
Dataset size: 1.3 GB.
Modality: simultaneous Vicon optical motion capture and Microsoft Kinect; skeletal joint positions/angles.
Participants/tasks: 10 healthy subjects, 10 repetitions of 10 rehabilitation movements.
Crucial distinction: the record includes correct recordings plus intentionally incorrect or suboptimal movements. These are rehabilitation movements, not loaded resistance-training gym exercises, and the public description does not establish that incorrect labels were independently adjudicated by qualified clinicians. Do not call this an independently reviewed gym-form dataset.

Explicit file sizes and record MD5 values:
- Incorrect Movements.zip, 277.9 MB, MD5 d3cdc4f9e56e817a3e5651959441786c
- Incorrect Segmented Movements.zip, 213.5 MB, MD5 edce6554a6a295729a23f8209f50dea4
- Movements.zip, 271.2 MB, MD5 1b5e3b8ce1506200c630f42f6ca7f4a2
- README.md, 8.0 kB, MD5 e0e598d5f0a9e1276705ca63e944c349
- Reduced Data.zip, 287.6 MB, MD5 bae7191933e681e686ac862a050cba09
- Segmented Movements.zip, 207.0 MB, MD5 7626dfdd0ceb3a7cebf9e1e0d0cb173f
- UI-PRMD Visualize.zip, 255.3 kB, MD5 384ce6d58afabfc39524f76ab9419eef

The University of Idaho project page explicitly identifies the dataset license as Open Data Commons Public Domain Dedication and License (PDDL) v1.0: https://www.idahofallshighered.org/vakanski/ui-prmd.html
Zenodo record v1.0 metadata lists the files and MD5s but its rendered Rights/License field is blank; retain the original project license statement with the record citation and re-check archived README/metadata before redistribution.

Direct small-file route attempted:
https://zenodo.org/records/23104965/files/UI-PRMD%20Visualize.zip?download=1
The download tool returned an error. No bytes, SHA-256 or parsed samples were obtained. This is an access failure, not a license restriction.

## New benchmark B — 2026 expert-reviewed deadlift study

Shoaib O, Attia NA, Yu Z, Khoriba G, Arafa T. “Sparse frame selection for graph-based deadlift form assessment.” Scientific Reports 16, 28456 (2026-09-11). DOI: 10.1038/s41598-026-67912-0.
Paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC13569836/

Study reports:
- Internal dataset: 377 deadlift repetition clips, 3 male participants aged 19–25, weights from PVC pipe to 200 kg, two smartphones and five views.
- Internal form labels: a single certified IFPA trainer, independently/blinded to model outputs; not multi-rater consensus for the internal cohort.
- External robustness set: 54 clips from 16 lifters, reviewed by a three-annotator consensus protocol; only clips retained when consensus good-form label was achieved. Combined expanded evaluation set N=130 with held-out internal test set. External samples were not used for training.
- Paper reports 89.5% accuracy for proposed T-GCN, 85.3% for lightweight ST-GCN; AAGCN 92.9% in its comparison table. These are paper results, not BodyFoundry results.
- The article itself states internal dataset is available from corresponding author on reasonable request, so raw videos are not currently a public direct-download dataset.
- Code snapshot is openly deposited at Zenodo DOI 10.5281/zenodo.20802956: https://doi.org/10.5281/zenodo.20802956
- Article license: CC BY 4.0. This article license does not automatically license the underlying participant videos.
- Key limitation: only 3 male participants in internal training cohort; 2D COCO keypoints cannot recover depth-sensitive spinal curvature or 3D bar path. Paper explicitly acknowledges single-site pilot/generalization limits.
- Source code exact Zenodo snapshot/commit and data-file reuse license were not independently downloaded/pinned in this run.

This is stronger expert annotation evidence than the prior lead but not an open raw-video benchmark. Do not claim a BodyFoundry animation has been independently reviewed: reviewers assessed study videos, not BodyFoundry renders.

## Important cross-check — BodyMTS repository claim is not independently corroborated

Repository: https://github.com/Privcy/mts-squats-deadlifts
Its README claims 1,905 videos, 14 participants, two licensed physical therapist labelers, Cohen's kappa 0.694 and an 80/10/10 split. However:
- Repository has only seven commits and one star in inspected page.
- Its file listing does not show an obvious LICENSE file; no dataset license or raw-data download path was verified.
- Its reported 1,905-video/two-PT cohort differs from the 377-video/three-male/single-IFPA-trainer cohort in the 2026 Scientific Reports paper. Do not assume they are the same dataset or that one validates the other.
- Treat BodyMTS dataset counts and performance as repository-author claims pending independent paper/data verification; do not redistribute or use as licensed source data until rights are explicit.

## Implications for six BodyFoundry priorities

1. Muscle deformation: no new muscle tissue benchmark acquired.
2. Tendon mechanics: no new tensile/relaxation data acquired.
3. Ligament mechanics: no new ligament material data acquired.
4. Cartilage mechanics: no new biological cartilage validation; B031 remains analytical convergence only.
5. Incorrect-form gym animations: the 2026 deadlift paper supplies a credible review protocol and code, but raw data is request-only; UI-PRMD is openly described as PDDL v1.0 but concerns rehab movements, not loaded gym lifts. Neither independently reviews BodyFoundry's rendered animations.
6. Integrated biomechanics/contact: UI-PRMD provides measured Vicon skeleton trajectories but no force-plate/tissue contact measurements in its public description. It cannot validate local contact mechanics.

## Execution outcome

- UI-PRMD Visualize.zip (255.3 kB) download attempted and failed.
- No data bytes acquired, no checksum independently computed, no parser run, no numerical test.
- 2026 deadlift paper and code DOI identified; raw videos are request-only.
- No fabricated accuracy result.
- No APK/source archive modified, no production release or exercise animation changed.
- No external people contacted; no money spent.

## Next evidence gate

First recover the UI-PRMD README/visualizer archive through an authorized working Zenodo route and verify the archive checksum; then inspect coordinate conventions and incorrect-movement labels. Separately, use the 2026 deadlift paper's public code snapshot as an implementation audit only until its raw clips are lawfully accessible. For gym-form review, keep the acceptance requirement as expert review of BodyFoundry's actual rendered animation, not merely training on externally labeled videos.
