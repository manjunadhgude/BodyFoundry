# B103 — cartilage licence and incorrect-motion benchmark scope correction

Date: 2026-12-12 (Asia/Kolkata). Research-only. No production changes.

## Prior state inspected
Read the complete research ledger through B102, the B102 report, and the live branch ref. The branch head before this checkpoint was 6acdec47bb00d65be7889b6921306baed71bbebf. Queried the official GitHub Releases API; the returned collection lists v21.0.0-research (2026-12-05) followed by v20.0.0-development (2026-12-04), both prereleases. V20 remains the requested development baseline.

## New verified correction: cartilage dataset licence
The exact Mendeley record is version 2, DOI 10.17632/xymm6fyfb4.2. Its live file page explicitly states **CC BY 4.0**. B102's statement that the licence was not confirmed is now superseded. The dataset describes 20 ex-vivo bovine full-thickness cartilage samples, 6 mm diameter, confined and unconfined force-controlled creep, 1 MPa held for five hours with 10 Hz force/displacement recording, plus 24-hour PBS recovery and CSV/MAT/MATLAB extraction material. This establishes an explicit reuse licence for the version-2 dataset record, subject to attribution and checking any third-party components. It does not make the data human or in-vivo. No files were downloaded, so no local checksum or numerical model fit is claimed.

Source: https://data.mendeley.com/datasets/xymm6fyfb4/2

## New verified correction: what the V20 incorrect-motion subset represents
V20's published release notes state that its motion lab contains 52 source-recorded rehabilitation motion samples covering nine gestures, including 25 labelled incorrect by the source annotators, and 1,889 sampled frames. The V20 notes say source labels were preserved and explicitly state that source annotators did not review BodyFoundry's rendering.

The primary IntelliRehabDS paper reports the much larger source collection: 2,589 gesture files from 29 participants (15 patients, 14 controls), 25 Kinect joints at 30 fps, nine rehabilitation gestures, binary correct/incorrect labels plus 12 ambiguous label-3 sequences. Two annotators independently labelled each gesture; reported inner-annotator agreement was 88%; 290 recordings were revisited by both annotators for a final decision. Most incorrect repetitions were performed by patients (paper reports 98%). The dataset is CC BY 4.0 and distributed via Zenodo DOI 10.5281/zenodo.4610859.

This is useful source-observed rehabilitation movement evidence, but it is **not a gym-lifting form dataset** and does not validate squat, deadlift, bench press or loaded exercise technique. The 52 V20 records are a small selected subset, not the full 2,589-file dataset. The source annotations support motion-classification research, but the paper itself notes correctness is subjective. The 88% figure is reported inner-annotator agreement, not proof of clinical consensus or independent approval of BodyFoundry's 3D rendering. No assertion is made about the exact sampling method for V20's 52 records because the source ZIP has not been inspected.

Primary paper: https://www.mdpi.com/2306-5729/6/5/46
Zenodo record: https://doi.org/10.5281/zenodo.4610859
V20 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v20.0.0-development

## Consequence for acceptance criteria
1. Keep the 52 V20 samples as a source-reproduction/animation geometry check only; preserve source IDs and original correctness labels.
2. Any claim about incorrect gym-form animation requires exercise-specific loaded gym motion data and independent review of BodyFoundry's actual rendered animation. IntelliRehabDS cannot satisfy that gate.
3. A valid animation audit should compare rendered joint trajectories against source trajectories, report per-joint and temporal errors, and separately record reviewer decisions. Source labels must never be presented as reviewer approval of our render.
4. Cartilage creep can now be planned under CC BY 4.0 using specimen-held-out fits; do not mix confined and unconfined boundary conditions or treat bovine ex-vivo fits as human joint-contact validation.

## Execution record
- Official releases API returned V21 then V20; both prereleases.
- Research branch ref read before writing: B102 head 6acdec47bb00d65be7889b6921306baed71bbebf.
- Primary Mendeley v2 page and IntelliRehabDS paper were opened and inspected.
- No dataset archive was downloaded; no numerical experiment, checksum, rendered-animation review, APK build or production modification was performed.
- No external people contacted and no money spent.

All six scientific/animation acceptance gates remain open. See citations and source links above.
