# B061 — Public Zenodo mirror discovery for soleus ultrasound

Date: 2026-12-10. Continues B060. Research only; no production changes.

## Material change: a public file-level mirror exists

The B059/B060 work treated the Dryad authenticated file-byte endpoint as the only practical route. A new source inspection found that the same dataset DOI is also represented by a public Zenodo record:

- Zenodo record: https://zenodo.org/records/4895233
- Dataset DOI: 10.5061/dryad.vq83bk3rp
- Exact target: `s1-raises.mat`
- Public file URL exposed by Zenodo: https://zenodo.org/records/4895233/files/s1-raises.mat?download=1
- File MD5 displayed by the Zenodo record: `c9fb301bb5a14bd1d57f916f8a2379a0`
- Displayed size: 289.1 MB
- README public file URL: https://zenodo.org/records/4895233/files/README.txt?download=1
- README MD5: `9d1c3d29392a353771d5a8b1a71ac151`

Zenodo lists the same 30 MAT files (six subjects × five tasks), matching the Dryad record's filenames, tasks and approximate sizes. The record says the files are B-mode soleus ultrasound data in MATLAB format, approximately 24 seconds at 60 frames/s per task. This provides an alternate public download route that does not require using Dryad's authenticated /files/{id}/download endpoint.

Primary record pages:
- Zenodo record: https://zenodo.org/records/4895233
- Dryad DOI record: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
- Original paper: https://doi.org/10.1371/journal.pone.0246611
- Dryad API docs: https://github.com/datadryad/dryad-app/blob/main/documentation/apis/README.md
- Dryad file API docs: https://datadryad.org/api/v2/docs

## License and provenance caution

Dryad's dataset reuse guidance identifies published Dryad datasets as CC0. The Zenodo HTML record's parsed Rights/License field was blank in the retrieved page, so this audit does not claim an independently displayed Zenodo license. Treat the Dryad DOI's CC0 statement as the governing dataset reuse evidence and preserve the original DOI/citation. The dataset is a mirror/record of the same DOI, not a second independent cohort.

The associated UltraTrack software remains separately licensed. Do not infer the newer UltraTrack v5_4 repository license from the older MIT-licensed glichtwark/Ultratrack repository. The dataset MAT files are already processed by UltraTrack from EchoWaveII .tvd recordings; this experiment can assess trajectory extraction from the distributed MAT data, but cannot reproduce raw RF acquisition or claim independent manual ground truth unless the file contents provide reference annotations.

## Download attempt and execution status

The public Zenodo file URL was opened via the web retrieval route, which reported that the binary file was not accessible to that retrieval tool. A separate runtime download attempt for the small README also failed. Therefore:
- no file bytes were acquired;
- no MD5/SHA-256 was independently verified;
- no MAT structure or variable names were inspected;
- no ultrasound frames or fascicle trajectories were extracted;
- no empirical prediction error was calculated.

This is a newly discovered alternate access path, not a completed dataset acquisition. The next action should use an ordinary browser/download client that can retrieve the public Zenodo file URL, starting with the 1 KB README and then s1-raises.mat. If the user's execution environment cannot fetch Zenodo, the blocker is network/tool egress rather than Dryad authentication alone.

## Experimental plan after successful acquisition

1. Verify downloaded README MD5 against `9d1c3d29392a353771d5a8b1a71ac151`.
2. Verify `s1-raises.mat` MD5 against `c9fb301bb5a14bd1d57f916f8a2379a0`; also calculate SHA-256 for internal provenance.
3. Inspect MAT version, variables, image array dimensions, frame rate, image calibration, annotations and time vectors. Record units and missing values.
4. Use a subject-held-out design. Do not split adjacent frames randomly across train/test.
5. If manual fascicle reference trajectories exist, compare automated tracking against them using length MAE/RMSE, correlation, orientation error and temporal drift. If no independent reference annotations exist, report repeatability/trajectory plausibility only—not accuracy.
6. Keep the scope explicit: a single ultrasound plane and one subject/task do not validate full 3D muscle deformation.

## Other validation areas

No new primary measured benchmark was acquired for tendon, ligament or cartilage in this run. The existing B050 ledger identifies earlier retrospective tendon force-relaxation, muscle subject-fold and ligament donor-fold evaluations; their raw source data, licenses and preprocessing provenance still need recovery before independent reruns. Open Knee(s) remains a candidate specimen-specific joint/contact resource, but its file-level dataset terms and usable measurement package must be checked per asset. No actual BodyFoundry incorrect-form rendered animation was independently reviewed.

## Release status

The official BodyFoundry Releases page could not be fetched by the available web retrieval route during this run. The B060 record's V21.0.0-research / V20.0.0-development state is historical context only; no fresh latest-release claim is made here. V20 remains the requested project baseline.

No external people contacted, no money spent, no production APK/release or user-facing animation modified.
