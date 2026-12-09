# B030 — Full IntelliRehabDS corpus and annotation audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Scope: independently verify the original motion corpus behind V20's recorded-motion examples and clarify what it can and cannot validate. No production changes.

## 1. Repository release and baseline check

Queried the official GitHub Releases API:
https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=5

Newest release in the response: v21.0.0-research (published 2026-12-05T11:18:33Z); previous: v20.0.0-development (published 2026-12-04T19:04:54Z).

V21 is a research prerelease. Its release notes state that all 16 synthetic contact configurations fail the continuous-gap gate. V20 release notes say its motion playback uses 52 source-recorded IntelliRehabDS samples, including 25 samples originally annotated incorrect. These are a selected playback subset, not the complete corpus.

The research branch prior B029 report was inspected. No new changes to production release or APK.

## 2. Original corpus verified

Primary data descriptor: Miron et al. (2021), Data 6(5), 46:
https://www.mdpi.com/2306-5729/6/5/46
DOI: 10.3390/data6050046

Canonical dataset: Zenodo DOI 10.5281/zenodo.4610859
https://zenodo.org/records/4610859

Current Zenodo record version observed: 2.0.1, published 2021-03-22.

Dataset page metadata states:
- 29 participants: 15 patients and 14 healthy controls.
- Nine rehabilitation gestures.
- 25 Kinect body joints, per-frame 3D coordinates; depth images also supplied.
- Two annotators independently assigned movement correctness labels.
- File labels: 1 correct, 2 incorrect; the research paper also describes 12 ambiguous label-3 files.
- Total recorded files: 2,589.
- Dataset license: Creative Commons Attribution 4.0 International.

Current record files:
- SkeletonData.zip: 199.0 MB; MD5 c243bcdbd1492e4928032e158accdd29.
- Depth image archives: nine ZIP parts totalling 41.4 GB; individual MD5 values are on the Zenodo record.
- readme.txt: 2.0 kB; MD5 655525729cd70a00ae5b6863e98141d3.

Zenodo record lines/data metadata and license were inspected at:
https://zenodo.org/records/4610859
The peer-reviewed data descriptor is the authoritative source for collection design and limitations.

## 3. Download attempt and result

Attempted to retrieve the 199 MB SkeletonData.zip from:
https://zenodo.org/records/4610859/files/SkeletonData.zip?download=1

The available download tool returned a retrieval failure. No archive bytes were obtained, no local MD5 was computed, and no participant-level analysis was run. The archive is publicly listed on Zenodo; this run's execution path could not retrieve it. Do not describe this as a dataset licensing or authentication blocker.

The 41.4 GB depth-image collection is not required for a first skeleton-trajectory benchmark and should not be downloaded until skeleton-only tests establish a need.

## 4. Critical scope and evidence correction

The dataset's independent annotators labelled rehabilitation gesture correctness. It does not provide:
- loaded resistance-training repetitions,
- barbell/dumbbell/equipment contact,
- exercise-specific joint loading or tissue strain,
- clinical injury-risk labels,
- approval of BodyFoundry's rendered animations.

Thus the original annotations may support provenance-preserving playback and a carefully subject-independent rehabilitation-motion benchmark. They do not independently review BodyFoundry's rendering and cannot establish gym technique safety.

V20's 52 selected samples (25 originally labelled incorrect) must not be represented as the complete dataset or as 25 independently reviewed BodyFoundry animations.

The 2026 leakage-controlled benchmark paper reports subject-independent evaluation on IntelliRehabDS and shows no single model dominates; this is a useful comparator, not a validation of BodyFoundry:
https://pmc.ncbi.nlm.nih.gov/articles/PMC13416899/

## 5. Reproducibility gates once authorized bytes are available

1. Preserve Zenodo record version 2.0.1, license text, readme and original archive MD5.
2. Verify archive MD5 before extraction.
3. Parse filename metadata; retain label-3 records separately rather than silently recoding them.
4. Split by participant, not by repetition/file, to prevent subject leakage.
5. Keep all normalization, resampling, feature selection and class balancing inside training folds.
6. Report subject-wise confusion matrices, incorrect-class recall, specificity, balanced accuracy and confidence intervals.
7. Do not convert dataset labels into animation approval.

## 6. Status

- New finding: the full source corpus is 2,589 recordings, whereas V20's 52 are only a selected subset.
- License/version/access path: CC BY 4.0; Zenodo record v2.0.1; public listing and direct ZIP URL verified.
- Download: attempted, failed in this execution environment; no bytes/checksum verification.
- Numerical BodyFoundry experiment: none.
- No external people contacted; no money spent.
- No production APK, release, or animation changed.
