# B075 — Ultrasound ground-truth tissue-sliding benchmark audit

Date: 2026-12-11 (Asia/Kolkata)
Branch: research/biomechanics-validation
Parent branch head before this checkpoint: 9e7307dd6f46c1f172db86c747a8877b6d7aece3

## Purpose

Find a genuinely measured, independently calibrated motion benchmark that can test the image-motion measurement layer relevant to physiological muscle/fascial deformation. Avoid treating a soft-tissue phantom as biological tissue or as direct muscle constitutive validation.

## New primary source

Brandl A, van Amstel R, Schleip R (2025), *Ground truth and demographic data for ultrasound assessment of thoracolumbar fascia deformation and shearing*, Scientific Data 12:1403.
- Article DOI: 10.1038/s41597-025-05701-6
- Dataset DOI: 10.5281/zenodo.15606741
- Primary article: https://pmc.ncbi.nlm.nih.gov/articles/PMC12339725/
- Dataset record: https://zenodo.org/records/15606741
- Article licence: CC BY 4.0. Dataset-specific record licence was not independently inspected in this run; verify it before reuse/redistribution.
- Data contents described in the article: 36 ultrasound videos with known sliding distances 3–20 mm; 10 videos with known velocities 2.41–5.36 mm/s; demographic/deformation data from 199 people; ODS ground-truth tables; a MATLAB example script and step-by-step validation protocol.
- Video acquisition: 800×800 pixels, 3 frames/s. The authors note this frame rate limits fast-motion validation.
- Reference device: motorized sliding of two polyurethane gel-pad phantoms, with digital-caliper positioning accuracy ±1 µm and stated distance measurement uncertainty ±2 µm (k=2, 95% interval). The phantom is a controlled layered surrogate, not human muscle or fascia.
- The second layer mimics erector-spinae muscle and moves relative to a fixed first layer; no intramuscular fascicle deformation or tissue stress/strain field is supplied.

## Why this is useful, and what it cannot establish

This is a new measurement-pipeline benchmark for ultrasound landmark/speckle tracking: a predicted displacement trajectory can be compared against calibrated displacement and speed over known distances and velocities. It can quantify image-tracking bias, scale calibration error, drift, phase alignment and endpoint error before those methods are applied to in-vivo muscle/fascial recordings.

It does NOT validate a muscle constitutive law, muscle belly volume preservation, fascicle rotation/shortening, tendon force, ligament strain, cartilage mechanics, or loaded gym technique. The 199-person epidemiological table is not the same thing as the phantom ground-truth video cohort.

The article reports reliability/validity results for related static TLF measures (ICC values) and cites a separate speckle-tracking study; those results must not be presented as BodyFoundry's own test result.

## Access and implementation

The article identifies the Zenodo dataset DOI and describes the ZIP contents and MATLAB example. The Zenodo API/record could not be retrieved by the available web reader in this run; no file manifest, version-specific archive size, checksum, or dataset-specific licence was verified. No dataset bytes were downloaded and no speckle-tracking code was executed. The article itself is CC BY 4.0; do not infer the data archive's separate licence from the article licence.

Kinovea is identified by the paper as an open-source image-processing option; its exact release/version and licence were not checked. The included MATLAB example is described, but the dataset record and code licence were not independently inspected. No software was copied into BodyFoundry.

## Reproducible experiment to run after acquisition

1. Pin Zenodo record version, file list, file sizes, checksums and data licence.
2. Select the 36 known-distance videos; preserve their supplied ground-truth ODS table.
3. Calibrate pixel-to-mm independently per clip from the supplied scale/reference; do not fit scale against the same displacement output.
4. Track the moving marker with (a) supplied MATLAB example and (b) a separately implemented baseline tracker.
5. Report per-video signed bias, MAE/RMSE in mm, endpoint error, drift, and error by target displacement (3–20 mm); use clip-level results, not frame-level pseudo-replication.
6. Separately test the 10 velocity videos; report velocity bias/RMSE in mm/s and phase lag.
7. Keep phantom results labelled as instrument/method validation only. Do not transfer their accuracy directly to in-vivo muscle.

## Research/release boundary

Freshly inspected B074 and the full research ledger before this audit. Fresh official GitHub Releases API response still lists v21.0.0-research (published 2026-12-05) as newest returned release; it is a prerelease targeting research/v21-candidate. V20.0.0-development remains the requested baseline and is also a prerelease. V21 asset metadata remains 233,802,584-byte APK and 220,406,092-byte source ZIP with GitHub-published digests; neither binary was downloaded or locally hashed.

No biological data bytes, APK/source archive, or rendered animation were acquired. No new numerical experiment or independent animation review was performed. No production code, APK, release, or exercise guidance changed. No external people contacted and no money spent.

## Decision

Add this source as a measurement-method validation candidate only. It is a meaningful bridge between ultrasound image processing and tissue-motion measurements, but it does not close the physiological muscle-deformation gate. Prioritize verifying the Zenodo file-level licence/manifest and acquiring only the small ground-truth video subset before running the experiment.
