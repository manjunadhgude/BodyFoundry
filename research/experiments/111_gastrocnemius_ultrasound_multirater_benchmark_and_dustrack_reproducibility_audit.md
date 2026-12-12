# B111 — gastrocnemius ultrasound benchmark and DUSTrack reproducibility audit

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Fetched the full research ledger through B110, the complete B110 report, and confirmed the existing `research/biomechanics-validation` branch. B110 added the 36-participant upper-arm reaching ultrasound dataset; B111 deliberately adds a distinct lower-limb/gastrocnemius contraction benchmark. No prior B110 result was repeated as a new experiment.

## New primary experimental benchmark
Drazan, Hullfish & Baxter (2019), PeerJ 7:e7120, “An automatic fascicle tracking algorithm quantifying gastrocnemius architecture during maximal effort contractions,” DOI 10.7717/peerj.7120. The associated Zenodo dataset is version `ver1`, DOI 10.5281/zenodo.2598553, published 2019-03-19; record metadata explicitly lists CC BY 4.0.

Zenodo inventory lists 30.3 GB total and these files:
- `matlab.zip`: 487.4 kB, MD5 a5b4f7208f2b8e8ecc3322652234127d
- `mocap_biodex.zip`: 714.5 MB, MD5 721055a67a49a9401a4b1e1005657a30
- `readme.txt`: 618 B, MD5 5715c6110ed686541ba41e839071f30a
- `Sample Videos.zip`: 591.3 MB, MD5 064649b29bc328b3984355f11ea3ee0c
- Five participant ultrasound archives: AGR001 7.0 GB, AGR003 4.4 GB, AGR004 6.9 GB, AGR005 5.2 GB, GAP020 3.6 GB
- `validation_data.zip`: 1.9 GB, MD5 a2127121f4327dfe6b0efa59cff37718

The primary paper's data-availability statement says the archive includes MATLAB tracking code, ultrasound videos in TVD/MP4/AVI, motion-capture ultrasound trigger data, Biodex isokinetic dynamometer data, tracked data/videos and a turn-key example folder. Thus it is a useful measured muscle architecture benchmark linking fascicle behavior to dynamometer torque/angle rather than a video-only visual reference.

Sources:
- Primary paper: https://doi.org/10.7717/peerj.7120
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6611451/
- Exact dataset version/inventory/licence: https://zenodo.org/records/2598553

## New independent-annotation benchmark evidence
Namburi et al. (2026), “DUSTrack: Semi-automated point tracking in ultrasound videos,” Scientific Reports 16:13340, DOI 10.1038/s41598-026-42795-3, evaluated its gastrocnemius fascicle tracking on a five-participant dataset. The paper describes expert reference annotations from three raters, each annotating across three separate days: nine manual annotations per participant for 18 frames. The authors also annotated five landmarks per video (two points per aponeurosis and one muscle-belly point) to derive fascicle length and pennation angle.

This is a useful multi-rater reference design for BodyFoundry's muscle tracking pipeline. It is NOT an independent review of BodyFoundry's rendered animations, and 18 annotated frames per participant are a small reference subset rather than exhaustive frame-level ground truth. DUSTrack's reported algorithm performance must not be re-labelled as our own benchmark result.

Sources:
- Primary DUSTrack paper: https://doi.org/10.1038/s41598-026-42795-3
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13106711/

## Open-source implementation and exact version audit
DUSTrack upstream: https://github.com/praneethnamburi/DUSTrack
- Upstream LICENSE file explicitly MIT; copyright Praneeth Namburi, 2024-present.
- PyPI release current at audit: `dustrack==1.3.2`, released 2026-07-13.
- PyPI wheel SHA-256: `847e87aef9faead60c096d2f24345b177ce9c242444be6cbc07649338d0f6ad4`.
- PyPI source distribution SHA-256: `65b621708f21219ff977cec8aa9471c0f7e96e71c4edfab971c5942900072a1f`.
- Python metadata: >=3.7, <=3.13.
- Upstream `pyproject.toml` currently declares `numpy<2`, and `datanavigator[qt]>=1.5.1`, plus pandas, matplotlib, portion, ffmpeg-python, tables, dill, tqdm, scikit-image, opencv-python, pysampled, pyfilemanager and pyyaml.
- The separately committed `requirements.yml` is stale relative to `pyproject.toml`: it still constrains `datanavigator>=1.3.0,<1.4.0` and omits the current Qt extra. Do not use that YAML as the authoritative current environment without reconciling it. The project has no fully locked transitive environment in the inspected files.
- GitHub file blob SHAs observed during this audit: README 73d45bb26d869f7b868766400ad439740532716f; LICENSE 0fbd34bf7562cc966cbada130f04025a7e0a962a; pyproject 78231c074203a4d3089f3376ae9ad840bb72d407; requirements.yml 5fa34153c058d41c62be71a7933b41ba7c176d99.

Sources:
- Upstream README: https://github.com/praneethnamburi/DUSTrack/blob/main/README.md
- Upstream license: https://github.com/praneethnamburi/DUSTrack/blob/main/LICENSE
- Upstream pyproject: https://github.com/praneethnamburi/DUSTrack/blob/main/pyproject.toml
- Upstream environment file: https://github.com/praneethnamburi/DUSTrack/blob/main/requirements.yml
- PyPI release: https://pypi.org/project/dustrack/1.3.2/

## New technical conclusion
For BodyFoundry's calf/lower-leg muscle deformation work, the Drazan Zenodo archive is more directly relevant than B110's upper-arm reaching dataset: it contains medial gastrocnemius ultrasound during maximal-effort contractions plus Biodex dynamometer and motion-capture trigger measurements. The DUSTrack paper supplies a concrete three-rater × three-day annotation protocol on five participants, but only 18 manually annotated frames per participant. Use those annotations as a sparse multi-rater reference subset; do not infer continuous ground truth or clinical accuracy.

## Execution status and blockers
- Successfully inspected prior B110 ledger/report and current research branch.
- Retrieved the primary Zenodo record and file inventory through indexed source content; exact version and CC BY 4.0 are explicit.
- Retrieved DUSTrack upstream README, LICENSE, requirements.yml and pyproject.toml through GitHub's repository connector; file blob SHAs recorded above.
- Verified PyPI's latest listed package version 1.3.2 and published wheel/source SHA-256 values.
- No 30.3 GB archive, sample video, validation_data.zip or individual subject archive was downloaded; Zenodo MD5 values are server metadata, not locally recomputed checksums.
- No DUSTrack installation, dataset parser, tracking model, or numerical muscle-deformation experiment was executed. No performance values are claimed.
- No qualified reviewer inspected any BodyFoundry rendered animation.
- BodyFoundry release listing remains inaccessible in this run; do not claim a fresh latest-release result. V21.0.0-research remains only the last previously recorded newest prerelease; V20 remains the requested baseline.
- No APK/source build, production change, animation publication, external contact or expenditure.

## Next empirical gate
Use the archive's small turn-key sample folder and `validation_data.zip` first (after verifying exact files and licence), not the full 30.3 GB corpus. Reproduce the published five-participant, three-rater/three-day fascicle reference comparison using DUSTrack 1.3.2 with a reconciled, locked environment. Report per-rater and inter-rater fascicle-length/pennation differences, tracking error and repeatability; preserve subject-level separation. Only then extend to larger ultrasound archives and link measured fascicle geometry to Biodex torque/angle. This is a muscle-architecture validation, not full 3D muscle volume or direct force validation.

No acceptance gate is closed by this provenance audit.
