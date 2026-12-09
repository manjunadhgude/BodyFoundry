# B039 — Cartilage creep benchmark and tendon raw-data access audit

Date: 2026-12-09
Branch: research/biomechanics-validation

## Prior project state inspected

Read directly from the research branch:
- README.md
- research/README.md
- B038 UI-PRMD / expert-deadlift evidence audit
- B036 AnkleImage multimodal ultrasound audit
- B031 executable numerical refinement experiment

The six research gates remain unchanged. No experimental tissue files from the previously audited datasets were acquired in the prior checkpoints.

## New primary cartilage benchmark — Cartilage Creep Duration Dataset, version 2

Primary record: https://data.mendeley.com/datasets/xymm6fyfb4/2
DOI: 10.17632/xymm6fyfb4.2
Version: 2
Published: 2025-03-24
Creators: Bo Eitel Seiferheld, Hanna Isaksson, Viktor Jönsson, Petri Tanska, Michael Skipper Andersen
License: CC BY 4.0 (explicitly displayed on version 2 landing page).

The record documents confined and unconfined ex-vivo creep compression tests on 20 full-thickness bovine articular-cartilage samples (6 mm diameter) from weight-bearing lateral femoral condyle regions.

Protocol details:
- Instron 5944 material-testing machine; 2 kN load cell model 2580-107.
- Preload: 0.05 MPa, held 15 minutes.
- Loading ramp: 0.25 MPa/s to 1 MPa.
- Creep hold: 5 hours at 1 MPa.
- Continuous force/displacement acquisition: 10 Hz.
- Confined configuration: 6 mm piston, 6.2 mm chamber, porous plate nominal 40 µm; radial expansion constrained and fluid allowed to escape.
- Unconfined configuration: 12 mm piston in open chamber.
- PBS immersion; 24-hour recovery before retesting.
- Landing page describes CreepDurationData.mat with per-sample time, displacement, force, strain and initial thickness, and CSV source data plus MATLAB DataHandling.m extraction script.

Why this is a better next cartilage benchmark:
It contains long-duration measured creep responses under two distinct boundary conditions. It can support a held-out-sample comparison of displacement/strain-time curves and, if the model has appropriate boundary conditions, a confined-versus-unconfined response test. It is ex-vivo bovine tissue, not living human knee cartilage; it does not by itself validate joint contact pressure, human cartilage degeneration, or clinical safety.

Acquisition status:
The landing page's Download All control is visible, but the underlying file manifest and file-level direct URLs were not extracted in this run. No archive or CSV bytes were downloaded, no checksum was computed, and no experimental test was run. This is not a successful acquisition.

Source record: https://data.mendeley.com/datasets/xymm6fyfb4/2
Primary related article linked by dataset: https://www.sciencedirect.com/science/article/pii/S1751616125000980

## New tendon data lead — raw fatigue-test package

Dryad record: https://datadryad.org/dataset/doi:10.5061/dryad.8b35s
DOI: 10.5061/dryad.8b35s
Published: 2014-01-14
Data files: Fatigue test raw data.zip (20.69 MB), Confocal Images.zip (825.80 MB), two README files.
Primary paper: Thorpe et al., Journal of the Royal Society Interface, DOI 10.1098/rsif.2013.1058.

The actual experiment is on equine superficial digital flexor tendon fascicles, not human Achilles tendon. The raw package is relatively small and includes cyclic fatigue loading data; the confocal package documents microstructural grids at 0–10% strain increments. It is useful as a mechanistic energy-storing tendon/fascicle benchmark, but species and tendon type differences prevent direct transfer of numerical parameters to human Achilles.

The Dryad page states that its site content is licensed for reuse; the precise dataset reuse terms should be captured from the record's Usage notes/metadata before redistribution. No file was downloaded and no checksum was verified.

## Additional human Achilles loading dataset lead

Zenodo record: https://zenodo.org/records/3967533
DOI: 10.5281/zenodo.3967533
Baxter et al. 2020, Exercise Progression to Incrementally Load the Achilles Tendon, DOI 10.1249/MSS.0000000000002459.

Listed files:
- analysis.zip: 11.0 kB, MD5 6ade2c990ebbea356b1150515a1233cb
- opensim.zip: 32.9 kB, MD5 f67b4f0e98f762257e83405219aad370
- data.zip: 3.9 GB, MD5 628ce8cc3d2000c45f8987ff54fbad3b
- Supplemental Digital Content 1.xlsm: 21.8 kB, MD5 69ae32d6c1ca087e9cc990a3ac72c71b

The description says the package includes motion capture, C3D/ASCII exports, OpenSim analyses, MATLAB preprocessing and analysis scripts. It is a useful human Achilles-loading workflow lead, but the 3.9 GB main data archive is not a small first acquisition. A file-level license was not verified in this run. Do not assume reuse rights from the article citation.

## What changed across the six priorities

1. Muscle deformation: no new muscle measurement acquired.
2. Tendon mechanics: a compact equine fascicle fatigue raw-data route and a human Achilles-loading workflow were newly documented; no files acquired or parameters validated.
3. Ligament mechanics: no new primary ligament data acquired.
4. Cartilage mechanics: a versioned CC BY 4.0, 20-sample creep dataset with explicit 10 Hz / 5-hour protocol is now the strongest small-scope experimental target; no files acquired.
5. Incorrect-form gym animations: no new independently reviewed rendered-gym-animation evidence.
6. Integrated biomechanics/contact: no new measured joint-contact validation. The cartilage dataset can test material creep under controlled platen/chamber conditions, not whole-joint contact.

## Latest release verification

Attempted both:
- https://github.com/manjunadhgude/BodyFoundry/releases
- https://api.github.com/repos/manjunadhgude/BodyFoundry/releases?per_page=10

Both release retrieval routes failed in this run. V21.0.0-research (published 2026-12-05) remains the last previously verified release in the research notes; it is not newly certified latest. V20.0.0-development remains the user's requested baseline. The V21 source archive is still uninspected.

## Execution and integrity statement

- No new biological numerical experiment completed.
- No dataset bytes downloaded; no new SHA-256 checksums.
- No model accuracy or clinical validity improvement claimed.
- No APK, production release, or user-facing animation modified.
- No external people contacted; no money spent.

## Next executable gate

Acquire the version 2 Mendeley dataset files and inspect CSV/MATLAB structures. Pin exact file checksums and confirm units, specimen identifiers, test configuration, missing samples and recovery/retest pairing. Then implement a subject/specimen-held-out creep-curve benchmark: predict displacement/strain trajectories from measured force and geometry, report per-sample RMSE and endpoint/steady-state error separately for confined and unconfined conditions. Keep all model fitting separate from held-out specimens. Do not call this human clinical validation.
