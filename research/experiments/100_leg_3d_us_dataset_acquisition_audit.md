# B100 — Leg-3D-US empirical muscle geometry benchmark acquisition audit

Date: 2026-12-12 (Asia/Kolkata). Research-only; no production changes.

## Prior state inspected
Read the current research ledger, B098 and B099, the B003 source and diagnostic JSON. Confirmed the research branch was exactly at B099 head `5329f0e01f7167b51deb223ecb5a19306d33e399` before this checkpoint (GitHub compare returned identical, ahead 0 / behind 0).

## New primary dataset finding: Leg-3D-US
The Technical University of Munich CAMP dataset page documents an open-access 3D freehand ultrasound lower-leg muscle dataset:
- 44 healthy volunteers, ages 18–45.
- Three-dimensional MHA ultrasound volumes; average grid 564×632×1443 (±49×38×207), approximately isotropic 0.277 mm voxel spacing.
- Soleus, gastrocnemius medialis and gastrocnemius lateralis labels encoded as 100, 150 and 200 (background 0).
- Probe tracking with a six-camera OptiTrack system; multiple parallel sweeps at 5 mm spacing; leg immersed in a water bath to minimize probe pressure.
- Two double-blinded expert annotators; reported intra-operative volumetric error as low as 4%.
- Separate train, validation and test ZIPs are linked directly by the TUM page.
- Dataset license stated by TUM: GNU GPL (page does not specify a GPL version; do not assume GPL-3.0).

Primary access paths:
- Dataset description, measurements, license and ZIP links: https://www.cs.cit.tum.de/en/camp/publications/leg-3d-us-dataset/
- Test ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_test_data.zip
- Validation ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_validation_data.zip
- Train ZIP: https://www.campar.in.tum.de/public_datasets/2024_IPCAI_Vanessa/leg_train_data.zip
- Primary method paper: Duque et al., PLOS ONE, https://doi.org/10.1371/journal.pone.0268550
- Authors' code and datasheet: https://github.com/alexandra-marquardt/segmentation-border-analysis

## Code/version/license audit
Fetched the authors' public README from GitHub. It states the repository contains UNet, Attention UNet and UNet Transformer architectures, pretrained weights, example volume/labels and a GradCAM analysis notebook. Data and weights use Git LFS. The repository page reports 16 commits and a master branch; no release/version tag or pinned dependency environment was established in this audit. The dataset page says GPL without a version. Therefore code and data reuse require checking the repository's actual license file and exact commit, and the dataset's precise GPL version remains unresolved. Do not copy data or model weights into BodyFoundry until those terms are resolved.

## Scope distinction
This is a substantially better 3D anatomical geometry/segmentation benchmark than 2D ultrasound thickness tables. However, the scans are not a dynamic contraction sequence and do not directly validate physiological muscle deformation under load. The expert annotation statement concerns segmentation/volumetric evaluation, not an independent review of BodyFoundry animations.

## Acquisition attempt and failure
Attempted an HTTP HEAD request for the official test ZIP from the execution container. It failed before an HTTP response with DNS resolution error: `Temporary failure in name resolution`. No ZIP bytes were downloaded, no archive integrity or file hashes were checked, and no segmentation metric was computed. This is an environment/network access blocker, not evidence that the public endpoint is unavailable. No external person was contacted and no money was spent.

## Complementary dynamic dataset recheck
Rosa et al. (2021) Dryad dataset DOI 10.5061/dryad.vq83bk3rp is confirmed as 8.77 GB, 30 subject-task MAT files, six subjects and five soleus ultrasound tasks including calf raises and walking. Dryad's current page states files are available but requires login to download individual files. The linked study identifies B-mode ultrasound, 60 frames/s and approximately 24 s per task. The Dryad page did not expose a license field in the inspected page; an external mirror reports CC0 but this is not treated as authoritative licensing proof. Direct dataset page: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp. This remains a dynamic fascicle-length benchmark, not 3D whole-muscle deformation.

## Execution outcome
- Prior research branch and B098/B099 inspected: passed.
- B003 source and diagnostic JSON inspected: passed.
- TUM primary dataset page and direct access URLs inspected: passed.
- Authors' code README fetched: passed.
- ZIP acquisition: blocked by container DNS; no data bytes acquired.
- Numerical experiment: not run; no numerical validation result is claimed.
- Latest BodyFoundry release endpoint: not freshly verified in this run; V21.0.0-research is only the last previously recorded release finding.

## Next empirical gate
When network access permits, acquire only the test ZIP first; record URL, timestamp, byte size, SHA-256, archive listing, MHA spacing/orientation and label counts. Then run a held-out segmentation reproduction against the supplied expert labels (Dice, surface Dice, Hausdorff distance and per-muscle volume error), without training on test cases. This validates static 3D muscle geometry/segmentation only. Dynamic deformation still requires paired time-resolved scans and measured force/length or fascicle trajectories.

No APK, production release, animation or user-facing exercise guidance was changed. All six BodyFoundry empirical acceptance gates remain open.
