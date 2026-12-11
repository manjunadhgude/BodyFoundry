# B093 — 3D lower-limb muscle-volume benchmark and expert gym-form evidence audit

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Baseline: V20.0.0-development. No production files changed.

## Prior-state and release verification

Inspected B092, the complete research ledger, B092 report, branch listing and official GitHub Releases API. The research branch head before this checkpoint was 1ac6922e5d8d772cdf2ebb981ff6f2cb9da4d101. Official release collection currently returns V21.0.0-research (2026-12-05T11:18:33Z) as newest, followed by V20.0.0-development (2026-12-04T19:04:54Z); both are prereleases. V21 remains explicitly research-only and reports all 16 synthetic continuous-gap cases fail. V21 APK/source asset sizes and server-published digests remain as recorded in B091; binaries were not downloaded or locally hashed. The release body says V21 was built from checksum-verified V20 source, but this checkpoint did not independently reproduce that build or retrieve source bytes.

## New primary muscle benchmark — 3D freehand ultrasound volume/compression

Huet et al., Journal of Biomechanics 162 (2024), article 111878, DOI 10.1016/j.jbiomech.2023.111878. Dataset DOI 10.57745/6V57IC, version 2.0, deposited 2024-12-10:
https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi:10.57745/6V57IC

The dataset record describes 3D segmentations of four right lower-limb muscles (rectus femoris, vastus lateralis, tibialis anterior, medial gastrocnemius) from 15 healthy volunteers. Each muscle was scanned under three probe-compression conditions: standard compression, minimal compression and gel pad. It includes 3D Slicer volume calculations. The record lists 195 files, with a public README and public segmentation files. Original and archival ZIP downloads are each approximately 481.7 MB. The repository metadata declares Etalab Open Licence 2.0 (compatible with CC-BY 2.0); cite/retain attribution and verify any file-specific terms before redistribution. Software version recorded: 3D Slicer 5.2.2.

This is a materially different benchmark from B092's 500-fps dynamic gastrocnemius ultrasound: it offers multi-muscle 3D geometry and an experimentally varied probe-compression condition. It can support segmentation/volume reproducibility and sensitivity to probe compression. It is not a dynamic contraction/deformation dataset, not muscle force measurement, and not a direct fascicle strain benchmark. It is useful for a spatial geometry gate, not a substitute for the dynamic in-vivo deformation gate.

Manifest preview shows public file examples, including README.md (5.5 KB, published MD5 05183f632f0b5b7f71571a5207f1706d), medial gastrocnemius subject-1 segmentation (2.5 MB, MD5 00b676f5687c318fb9d14a413f30928b), and corresponding tabular volume record (61 B). These are source-published MD5s only; no bytes or local checksums were acquired in this checkpoint. Dataset metadata and file access are publicly listed. The 481.7 MB full archives were not downloaded.

## New exercise-form evidence comparison

A. Fitness-AQA (Parmar, Gharat & Rhodin, ECCV 2022):
- Primary paper page: https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/5907_ECCV_2022_paper.php
- Official code/data page: https://github.com/ParitoshParmar/Fitness-AQA
- Covers BackSquat, OverheadPress and BarbellRow with expert-trainer annotations of fine-grained errors.
- Dataset is not an unrestricted direct download: the authors require an access request form and terms agreement; stated use is non-commercial only.
- The repository includes a dataset-specific licence PDF, but the data access terms must be read before use. No request submitted, no data received, and no trainer has reviewed BodyFoundry's rendered animations.
This is a primary research benchmark with relevant error labels, but gated access and non-commercial terms limit immediate acquisition.

B. BodyMTS (2026 repository):
- Source: https://github.com/Privcy/mts-squats-deadlifts
- README describes 1,905 repetition videos from 14 participants across five squat/deadlift variants. It claims labels independently checked by two licensed physical therapists, Cohen's kappa 0.694 and 85% raw agreement; reports RTMPose average accuracy 93.89% under its stated split.
- The README's performance values are author-reported and were not independently reproduced. The repository currently has no verified open licence in the inspected README/record, so do not assume permission to redistribute or use the videos. Its 80/10/10 split's participant-level separation is not established in the inspected description. The dataset may be a promising evaluation lead, but not a validated animation-review authority.
- This is distinct from the B086 seven-exercise Mendeley dataset; it does not establish qualified independent review of BodyFoundry's own render output.

C. CFRep:
- Source: https://github.com/lc-leonardo/CFRep
- README describes 64 videos from eight participants and 856 repetitions across deadlift, squat and double-unders, labeled by a certified CrossFit Judge/L1 trainer according to competition judging rules.
- Useful for rep-validity classification under explicit competition standards, but not comprehensive biomechanical safety or injury-risk assessment. File licence and exact downloadable asset access need separate verification.

## Exact implementation/licensing/access distinctions

- 3D muscle dataset: dataset v2.0; 3D Slicer 5.2.2; Etalab Open Licence 2.0 per dataset record.
- Fitness-AQA: ECCV 2022 research implementation; dataset access by request and non-commercial-only terms. Code/data rights are not interchangeable.
- BodyMTS: public source repository; no permissive licence verified in this audit. Do not redistribute its dataset absent rights confirmation.
- CFRep: source repository inspected via public README; no licence assertion made here.
- PoliTO/Open-H-RF remains B092's dynamic fascicle candidate; no HDF5 data acquired or trajectories recomputed.

## Execution record

- Inspected B092, research ledger, report, branch list and fresh official release collection.
- Confirmed V21.0.0-research remains newest returned prerelease and V20.0.0-development remains baseline.
- Inspected the 3D ultrasound dataset v2.0 record, public manifest examples, licence, related publication and 3D Slicer version.
- Inspected Fitness-AQA primary conference page and official repository access conditions.
- Inspected BodyMTS source README and its claims; no licence or raw data verified.
- Inspected CFRep repository README; no raw videos or licence verified.
- No dataset bytes downloaded, no local hashes, no segmentation parsing, no volume calculation, no ultrasound trajectory comparison, no classifier execution, no FEBio/Open Knee run, and no animation review. No new numerical validation score.
- No APK/source build, production modification, user-facing animation, external contact, access request or expenditure.

## Six remaining gates

1. Physiological muscle deformation: still open. The 3D ultrasound dataset enables static spatial volume/compression validation; PoliTO enables dynamic fascicle tracking. Neither alone validates full 3D contraction mechanics.
2. Tendon mechanics: still open.
3. Ligament mechanics: still open.
4. Cartilage mechanics: still open.
5. Independent review of incorrect-form rendered gym animations: still open. Source video labels and model accuracy do not count as review of BodyFoundry's rendered output.
6. Integrated biomechanics/contact: still open.

## Next reproducible experiment

Acquire the public README plus one medial-gastrocnemius subject segmentation and its tabular volume record from dataset DOI 10.57745/6V57IC. Verify published MD5 locally, parse the NRRD geometry, reproduce the 3D Slicer 5.2.2 volume calculation, and compare the three compression-condition volumes within the same subject. Keep this explicitly as geometry/compression sensitivity, not contraction deformation. In parallel, only pursue Fitness-AQA if its stated non-commercial terms are compatible with intended research use; do not submit forms or contact authors without user authorization.
