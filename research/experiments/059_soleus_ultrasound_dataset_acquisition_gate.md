# B059 — Human soleus ultrasound dataset acquisition gate

Date: 2026-12-10. Continues B058. Research only; no production changes.

## New primary-data finding

Re-opened the original Dryad record for Rosa et al. (2021), DOI 10.5061/dryad.vq83bk3rp. The current record explicitly lists 30 individual MATLAB files (six subjects × five tasks) plus README.txt, total package size 8.77 GB, version published 2021-06-02. The task set is constrained ankle plantarflexion, free ankle dorsiflexion/plantarflexion, weight-bearing calf raises, walking, and mixed motion. Each acquisition is approximately 24 seconds at 60 frames/s and images the soleus. File names follow s{1..6}-{constrained|free|raises|walking|zmix}.mat. Individual file links are exposed by the Dryad record; example subject-1 files are approximately 289–295 MB. This is a stronger directly task-matched muscle benchmark for calf motion than a static anatomical image collection, but it measures 2D ultrasound/fascicle architecture, not full 3D muscle volume deformation or internal stress.

Dryad's current reuse guide states datasets are CC0. Cite the dataset as: Rosa, Luis (2021), *Machine learning to extract muscle fascicle length changes from dynamic ultrasound images in real-time* [Dataset], Dryad, https://doi.org/10.5061/dryad.vq83bk3rp. Do not assume the associated software has the same license.

## Tracking implementation provenance

The original UltraTrack project describes semi-automated fascicle tracking in B-mode ultrasound and points to the Farris & Lichtwark 2016 implementation. Its maintainer page now directs users to brentrat/UltraTrack_v5_3 as the newer code line. That repository README identifies UltraTrack_v5_4 as available, says it was tested on Windows with MATLAB R2022a 64-bit, and documents KLT feature tracking, affine frame-to-frame motion, and known drift over long sequences. The separate glichtwark/Ultratrack repository is MIT licensed, but it is an older codebase; do not transfer that MIT license to brentrat/UltraTrack_v5_3 without checking its own license file. Exact current repository commit/tag and license for v5_4 remain to be pinned.

## Acquisition attempt and blocker

The Dryad HTML record was retrieved and inspected. The direct README file stream URL (Dryad file id 717591) was attempted through the available download path but the transfer failed. No MAT file was downloaded, no checksum was generated, and no MATLAB/Python data parser was run. The dataset is therefore identified and rights-screened, but not yet acquired or experimentally evaluated. Avoid claiming a new empirical result.

## Next executable experiment

Acquire only one subject/task file first (prefer s1-raises.mat, about 289 MB) plus README. Record exact file size and SHA-256 before parsing. Inspect MAT structure and units; identify image frames and any stored/manual fascicle annotations. Compare a tracked fascicle-length time series against the provided reference/manual tracking if present. Split by subject, never random frames. Do not infer 3D deformation from a single 2D ultrasound plane.

## Sources

- Dryad dataset record and exact files/tasks/sizes: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
- Dataset paper: https://doi.org/10.1371/journal.pone.0246611
- Dryad reuse/licensing guide (CC0): https://v3.datadryad.org/help/guides/reuse
- UltraTrack maintainer's version guidance: https://sites.google.com/site/ultratracksoftware/home
- UltraTrack v5_3/v5_4 method and MATLAB version note: https://github.com/brentrat/UltraTrack_v5_3
- Older glichtwark repository's separate MIT license: https://github.com/glichtwark/Ultratrack

## Release verification

The GitHub Releases page could not be fetched in this run. Do not claim a fresh newest-release determination. V20 remains the explicit project baseline; V21 status remains historical until the release page can be rechecked.

## Remaining six gates

Muscle: acquire and parse one Dryad task, then subject-held-out trajectory validation; 2D fascicle evidence only.
Tendon: measured force–elongation/relaxation and exact source-data provenance.
Ligament: donor-specific path mechanics and independent specimen holdouts.
Cartilage: measured creep/contact fields, not conservation residuals alone.
Incorrect-form animations: independently review actual rendered BodyFoundry outputs; source dataset labels are not a review.
Integrated contact: actual equilibrium continuation, tangent diagnostics, and comparison with measured joint loads.
