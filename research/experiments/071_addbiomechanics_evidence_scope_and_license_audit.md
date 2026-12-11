# B071 — AddBiomechanics evidence-scope and licensing audit

Date: 2026-12-11. Research-only; no production changes.

## Prior-state inspection
Read the live `research/README.md` and B070 report from `research/biomechanics-validation`. B070 is the latest recorded experiment. Its V21 contact analysis is archived synthetic-profile post-processing, not biological validation. The ledger identifies the six open validation gates.

## New source verification
Inspected the official AddBiomechanics Dataset download page and the AddBiomechanics source repository at tag `v2.2`.

Primary dataset page: https://www.addbiomechanics.org/download_data.html
Dataset paper: Werling et al., ECCV 2024, DOI 10.1007/978-3-031-73223-2_27.
Dataset version: 1.0.
Dataset licence stated by the official download page: CC BY 4.0.
Official download route: http://archive.simtk.org/addbiomechanics/addbiomechanics.zip
The download page lists 15 source cohorts, 273 participants, 71.47 total motion hours and 57.55 hours with ground-reaction-force (GRF) data. It describes >24 million frames and 9 activity types.

Important evidence-scope discrepancy: the page's prose says each frame contains measured ground-reaction forces/moments, but its source table totals only 57.55 GRF hours out of 71.47 motion hours. Therefore the entire 71.47-hour collection must not be described as having measured GRF at every frame. Any benchmark must inspect each trial's actual force-plate channels and valid time range. The official summary reports marker reconstruction error 2.17 ± 2.44 cm, linear residual 0.046 ± 0.027 BW against 0.05 BW threshold, and angular residual 0.11 ± 0.02 BW·h against 0.10 BW·h threshold. The angular mean is above its stated threshold; do not characterize every quality metric as passing.

## Software licensing correction
Fetched the repository's exact `LICENSE.txt` at release tag `v2.2` (release commit shown by GitHub as `05890f1`). The file states GPL-3.0 **with an additional Stanford data-sharing agreement** requiring all data generated or processed using the software to be publicly shared and a copy provided to Stanford. This is materially more restrictive than casually describing the implementation as simply GPL-3.0. BodyFoundry should not integrate or use this software pipeline until the additional agreement's applicability and compatibility are reviewed. This audit does not provide legal advice.

Source code: https://github.com/keenon/AddBiomechanics/tree/v2.2
License file: https://github.com/keenon/AddBiomechanics/blob/v2.2/LICENSE.txt
Release history: https://github.com/keenon/AddBiomechanics/releases

## Acquisition and execution status
The official dataset page provides a direct ZIP download route and states CC BY 4.0. This run did not download the archive, inspect its internal LICENSE.txt/source attribution manifests, calculate checksums, identify a squat trial, or execute a measured-force benchmark. No numerical validation result is claimed. The archive is large and the official page estimates several hours for a 50 Mbps download; no partial/unverified local copy is represented as acquired.

The GitHub repository's v2.2 source license was fetched and inspected. No code was copied into BodyFoundry.

## BodyFoundry release status
The GitHub releases API endpoint was not accessible through the available retrieval interface during this run. No fresh latest-release claim is made. The research branch exists and the B070 ledger/report were readable. The V21 state in B070 remains historical context only.

## Consequence for six research gates
- Integrated biomechanics: AddBiomechanics 1.0 is a strong candidate for motion/GRF/inverse-dynamics benchmarking, but use only trials with confirmed GRF channels and valid force windows; account for the angular residual metric exceeding its published mean threshold.
- Muscle: the dataset contains musculoskeletal estimates, not direct volumetric muscle-deformation ground truth.
- Tendon and ligament: inverse-dynamics torques are not direct tissue force/strain measurements.
- Cartilage: no local cartilage contact pressure, fluid transport or creep ground truth is supplied by this dataset.
- Incorrect-form animations: curated source motion is not independent review of BodyFoundry's rendered instructional animations.

No APK/source archive downloaded or built; no human tissue data acquired; no independent animation review; no production release, animation or user-facing guidance changed. No external people contacted and no money spent.
