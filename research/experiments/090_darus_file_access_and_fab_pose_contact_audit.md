# B090 — DaRUS file-level access and modern pose/contact implementation audit

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Baseline: V20.0.0-development. No production files changed.

## Prior work inspected
Re-read the current research ledger and B089 report from the research branch. B089 identified DaRUS DARUS-4729 v1.0 (Egli et al., 2025) and Open Knee(s), but no raw files had been acquired or FEBio executed.

## New actionable DaRUS file-level route
Re-opened the live DaRUS record and its individual file-preview pages. The record is version 1.0, published 2025-07-24, with 409 files and custom dataset terms. Public file entries include:
- readme_general.txt, fileId 361153, 1.6 KB, published MD5 db50462590ad6f35fcdad4baca0c30ea.
- requirements.txt, fileId 361172, 177 B, published MD5 8b49b6b1080dc92bf54639b035ad07c4.
- BVPs.pdf, fileId 361146, 413.4 KB (record manifest).
The individual file page confirms Public access and exposes the Dataverse download prefix https://darus.uni-stuttgart.de/api/access/datafile/; therefore exact direct file endpoints are:
https://darus.uni-stuttgart.de/api/access/datafile/361153
https://darus.uni-stuttgart.de/api/access/datafile/361172
This is a concrete public-file access path and corrects the previous generic API-prefix-only note. However, this environment's downloader rejected the endpoints; no file bytes or local hashes were obtained. The published MD5s remain repository metadata only.

The file preview explicitly restates the custom terms: bundled FEBio 4.2 is based on upstream MIT but includes additional user files licensed LGPL-3.0; Intel OpenMP runtime BSD-3-Clause; SALib MIT; supplied morrisPlots.py CC-BY 4.0; remaining dataset files CC-BY 4.0. Do not flatten these into one dataset-wide open-source licence.

## New observed-motion/contact implementation lead: FAB
Inspected the public noahcao/FAB repository page. FAB is a 2026 body-estimation system that predicts 2D/3D keypoints, dense surface points, body parts and foot/hand/knee contacts, and provides a world-motion/retargeting path. README reports FAB-L 32.7 mm 3DPW PA-MPJPE and 39.2 fps on RTX 4070 Ti SUPER (reported benchmark, not independently reproduced here). Install notes require Python 3.10+, PyTorch 2.4+, plus model assets and licensed body models. Code is Apache-2.0 except identified SAM 3D Body-derived and vendored DINOv3 components; weights are research/non-commercial, and SMPL/SAM/MHR assets have separate terms. Repository: https://github.com/noahcao/FAB ; paper: https://arxiv.org/abs/2611.25801 .
This is a useful candidate for pose/contact observation and kinematic reconstruction, not an experimentally validated joint-force, cartilage-contact-pressure or tissue-strain solver. Its reported 3DPW metric is not a BodyFoundry result.

## Release verification limitation
A fresh official release-listing response could not be obtained from the GitHub connector or web search in this run. The prior B089 record states V21.0.0-research was the newest returned prerelease and V20.0.0-development the requested baseline; this run does not independently reconfirm that status. No new release claim is made.

## Execution
- Inspected B089 and current research ledger.
- Opened live DaRUS dataset record and readme/requirements file-preview pages.
- Confirmed exact public file IDs, file sizes, published MD5s, public access status and individual download endpoint format.
- Attempted direct file download through the available container downloader; failed before bytes were acquired.
- Inspected FAB repository README for reported metrics, software requirements and licence distinctions.
- No FEBio execution, cartilage curve reconstruction, model fitting, FAB inference, contact-pressure comparison or animation review.
- No local checksum or numerical validation result.
- No APK/source build, production modification, external contact or expenditure.

## Remaining gates
All six remain open: physiological muscle deformation; tendon mechanics; ligament mechanics; cartilage mechanics; independent review of incorrect-form rendered gym animations; integrated biomechanics/contact. FAB may assist the observed-motion portion, while Open Knee(s) remains the experimental contact-pressure reference. Neither substitutes for tissue/joint experimental validation.

## Sources
- DaRUS dataset: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4729
- DaRUS README preview: https://darus.uni-stuttgart.de/file.xhtml?fileId=361153&toolType=PREVIEW&version=1.0
- DaRUS requirements preview: https://darus.uni-stuttgart.de/file.xhtml?fileId=361172&toolType=PREVIEW&version=1.0
- FAB implementation and licence notes: https://github.com/noahcao/FAB
- FAB paper: https://arxiv.org/abs/2611.25801
- Open Knee(s): https://doi.org/10.1016/j.dib.2021.106824
