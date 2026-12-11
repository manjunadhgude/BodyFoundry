# B092 — Multi-expert ultrasound benchmark and high-frame-rate muscle tracking audit

Date: 2026-12-12 (Asia/Kolkata)
Branch: research/biomechanics-validation
Baseline: V20.0.0-development. No production files changed.

## Prior checkpoint reconciliation

Inspected B090, the B091 report and the full research ledger. The B091 report exists and documents a successful fresh V21/V20 release-listing check plus DNS failures for DaRUS file downloads. However, the B091 entry was missing from the ledger tail. This checkpoint repairs that audit-trail omission by adding B091 to the ledger before this B092 entry. B091's reported release metadata is retained as a prior verified result; this run did not independently retrieve a new release collection, so it does not claim a new latest-release check.

## New muscle evidence source A — UMUD multi-expert benchmark

Ritsche et al., “UMUD: a web application for easy access to musculoskeletal ultrasonography datasets,” BMC Medical Imaging 26, article 139 (published 2026-02-06), DOI 10.1186/s12880-026-02170-0.

Primary paper:
https://doi.org/10.1186/s12880-026-02170-0
Platform:
https://universalmuscledatabase.streamlit.app/
Source repository:
https://github.com/PaulRitsche/UMUD

The paper reports a catalog of 14 datasets containing 76,124 images and/or 2,674 videos from 1,901 participants. It describes a multi-expert benchmark comprising 35 muscle-architecture images and 30 panoramic cross-sectional-area images, analyzed by six expert operators, plus expert-drawn geometry overlays and labeled training benchmarks. This is a high-value reference for measuring observer variability and validating image-derived fascicle/CSA measurements. It is not a whole-muscle 3D deformation or dynamic force benchmark.

Implementation/version/licence: UMUD web app reports Streamlit 1.35.0, Pydantic 1.10.0 and GPL-3.0 for the catalog software. UMUD indexes externally hosted datasets and does not own/host all underlying data; each underlying dataset's own licence and access terms must be checked before acquisition or redistribution. The paper's benchmark description is not itself proof that all raw benchmark assets are downloadable without conditions. No files downloaded in this checkpoint.

## New muscle evidence source B — PoliTO high-frame-rate fascicle tracking

Open-H-RF v1.1 catalog, dataset folder politorino, dataset README pinned in the indexed repository at commit 0e2d4ed90c7baedbb7a09756a0d1c86e78dd15a:
https://huggingface.co/datasets/nvidia/Open-H-RF/tree/main/politorino
Data card:
https://huggingface.co/datasets/nvidia/Open-H-RF/blob/main/politorino/README.md
Project:
https://github.com/open-h/Open-H-RF
Ultrasound toolbox:
https://github.com/zea-inc/zea

The Politecnico di Torino dataset card describes in-vivo medial gastrocnemius ultrasound from five healthy volunteers during cyclical heel raises at 60/90/120 bpm and treadmill walking at 2/4/5 km/h. Acquisition used a Verasonics Vantage 256 and 128-element L11-5v probe at 500 frames/s for 9.6 seconds per acquisition. It provides raw channel data, beamformed DAS/FDMAS images and automated UltraTimTrack fascicle tracking, with tracking exports at 25, 50 and 125 fps. The pinned data card reports 30 HDF5 files, 169.95 GB stored, six acquisitions per subject, with approximately 5.67 GB per file on average. Dataset card declares CC BY 4.0; the broader Open-H-RF v1.1 collection also declares CC BY 4.0. The Open-H-RF site documents streaming via the zea toolbox; the repository reports zea 0.1.6 in this dataset card.

This is a more direct high-temporal-resolution in-vivo muscle-fascicle tracking benchmark than the previously catalogued 60-fps soleus Dryad set, but it studies medial gastrocnemius rather than soleus and contains only five volunteers. It supports fascicle-tracking/architecture validation, not full 3D muscle belly deformation, muscle force, tendon force or whole-body biomechanics. No HDF5 bytes or model outputs were downloaded or recomputed here.

## Exact implementation and access notes

- Open-H-RF v1.1: public Hugging Face dataset nvidia/Open-H-RF; CC BY 4.0 as stated by project; streaming/inspection via zea. Dataset-specific data card is pinned above.
- UMUD catalog: Streamlit 1.35.0; Pydantic 1.10.0; software GPL-3.0. Underlying dataset licences remain source-specific.
- UltraTimTrack is named by the PoliTO data card as the fascicle tracking implementation; no new UltraTimTrack code version or licence is asserted in this checkpoint because its exact repository revision/terms were not independently audited.

## Reproducibility and execution

No raw data downloaded, no local file hashes calculated, no ultrasound frames parsed, no fascicle trajectories recalculated, and no numerical error metrics produced. The 500-fps acquisition and file sizes are dataset-card metadata, not locally verified measurements. No muscle/tendon solver run, no cartilage or joint-contact experiment, and no animation review.

## Why this changes the next experiment

Prioritize a small UMUD multi-expert subset if its individual asset URLs and source licences can be resolved, because six-expert annotations allow measurement of human inter-rater spread before judging an automated tracker. In parallel, acquire a single PoliTO subject/task HDF5 only if the host supports partial/streamed access; compare UltraTimTrack outputs against available tracked reference annotations at matched frames and report errors per subject, not randomly split frames. Do not equate fascicle-tracking accuracy with whole-muscle deformation accuracy.

## Remaining six gates

1. Physiological muscle deformation — still open; fascicle evidence is not 3D muscle deformation.
2. Tendon mechanics — still open.
3. Ligament mechanics — still open.
4. Cartilage mechanics — still open.
5. Independent review of incorrect-form rendered gym animations — still open.
6. Integrated biomechanics/contact — still open.

No APK/source build, production modification, user-facing animation, external contact or expenditure.
