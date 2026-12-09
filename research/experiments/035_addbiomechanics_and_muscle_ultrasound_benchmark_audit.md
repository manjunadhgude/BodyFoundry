# B035 — New empirical motion and muscle-fascicle benchmark audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Prior work inspected: B034, research README, official Releases API, branch list.
Latest release rechecked: v21.0.0-research (published 2026-12-05); v20.0.0-development precedes it. V21 remains prerelease and release notes explicitly state 16/16 synthetic contact configurations fail the continuous-gap gate.

## New primary dataset: AddBiomechanics 1.0 High Quality Core

Official dataset page: https://www.addbiomechanics.org/download_data.html
Version: AddBiomechanics Dataset 1.0 (High Quality Core Data)
License: CC BY 4.0, as stated on the official dataset page.
Download route: https://www.addbiomechanics.org/redirect/main_dataset_download.html (redirects to Google Drive); CLI mirror documented as http://archive.simtk.org/addbiomechanics/addbiomechanics.zip.
Official documentation and data summary: https://www.addbiomechanics.org/download_data.html

The official page reports 273 participants, 71.47 total motion hours, 57.55 ground-reaction-force hours, over 24 million frames, 15 source datasets and 12 laboratories. Each frame includes optical marker locations, measured ground-reaction forces and moments, plus estimated joint kinematics, joint torques and center-of-mass kinematics. It states the core set was manually reviewed for quality/correctness, distinguishing it from the larger user-generated snapshot which may vary in quality.

Published aggregate quality summaries on the official page:
- Marker error: 2.17 ± 2.44 cm RMS.
- Linear residual: 0.046 ± 0.027 body weights (Hicks threshold 0.05 BW).
- Angular residual: 0.11 ± 0.02 body-weight·height (Hicks threshold 0.1 BW·h).

These are dataset-wide reported quality summaries, not BodyFoundry validation results and not a guarantee for every trial. Ground reaction forces are measured; joint torques and kinematics are inverse-dynamics/model estimates. Preserve that distinction.

Open-source implementation lead:
https://github.com/keenon/InferBiomechanics
Repository exposes MIT license and example training/evaluation scripts. It describes AddBiomechanics data as .b3d files, requirements.txt and CLI commands. The README uses W&B for training logging; local inference/evaluation can be adapted without W&B if dependencies and data are available. Exact source revision was not pinned in this audit; pin a commit before execution. Do not assume MIT code license applies to dataset contents; dataset remains CC BY 4.0.

## New primary muscle fascicle dataset

Rosa, Luis (2021), "Machine learning to extract muscle fascicle length changes from dynamic ultrasound images in real-time", Zenodo record 4895233, version v1, DOI 10.5061/dryad.vq83bk3rp.
Record: https://zenodo.org/records/4895233
License: the record page's rights field did not expose a clear license string in the inspected content; verify license metadata before reuse/redistribution.
Data: 8.8 GB; 30 .mat files (6 participants × 5 tasks), each roughly 284–301 MB, with listed MD5 checksums. Soleus B-mode ultrasound; 60 frames/s, approximately 24 seconds/task. Tasks include constrained plantarflexion, free dorsiflexion/plantarflexion, weight-bearing calf raises, walking and mixed activity. README says files are compatible with UltraTrack and include ultrasound images for semi-automated fascicle tracking.
This is directly relevant to physiological muscle fascicle-length change, especially calf raises and walking, but does not directly measure full 3D muscle belly shape, volume, pennation across the entire muscle, or internal stress.

## New measurement-method validation resource (not skeletal muscle)

Brandl & van Amstel, Zenodo 15606741, DOI 10.5281/zenodo.15606741:
https://zenodo.org/records/15606741
1.3 GB dataset with 36 ultrasound videos with known 3–20 mm distances, 10 videos with known speeds 2.41–5.36 mm/s, ODS ground-truth tables, README and MATLAB demo. It validates ultrasound image-motion measurement for thoracolumbar fascia phantoms/measurements, not skeletal muscle mechanics. Useful only as an image-tracking pipeline calibration benchmark. Check record license metadata before reuse.

## Acquisition/execution status

No new archive was downloaded or parsed in this run. AddBiomechanics core dataset is a large download (official page estimates about four hours at 50 Mbps); muscle fascicle dataset is 8.8 GB. No experimental numerical validation was run. No dataset-derived result is claimed.

## Research implications across the six priorities

1. Muscle deformation: Rosa soleus ultrasound dataset provides actual dynamic fascicle imagery for calf raises and gait; acquire one participant/task first, verify license, checksum, MAT schema, frame rate and tracking ground truth before algorithm comparison.
2. Tendon mechanics: B034 Padua human foot tendon workbook remains an identified but unacquired tensile/stress-relaxation dataset.
3. Ligament mechanics: B034 Ashton et al. 2024 cadaveric multi-tissue paper remains a useful cross-check; supplementary raw-data licensing/access not yet established.
4. Cartilage mechanics: no new tissue-level cartilage benchmark acquired; B031 remains analytical-only.
5. Incorrect-form animations: AddBiomechanics is not an incorrect-form annotation corpus; it provides motion/force context, not expert gym-error labels. Independent gym-form review remains absent.
6. Integrated biomechanics/contact: AddBiomechanics 1.0 core offers the strongest new large-scale measured-GRF benchmark identified here. It can test external-force and inverse-dynamics consistency, but does not by itself validate cartilage contact pressure or local ligament strain.

## Limitations and next gate

- AddBiomechanics core download route redirects to Google Drive; no archive bytes/checksum acquired.
- InferBiomechanics code license is MIT; dataset license is CC BY 4.0. Pin repository commit and all dependency versions before running.
- Rosa dataset version v1; listed file checksums are MD5, so independently calculate SHA-256 after acquisition. Record page did not show an explicit license string in inspected lines; resolve before reuse.
- No APK/source archive was changed. No production release or animation modified. No external people contacted; no money spent.
