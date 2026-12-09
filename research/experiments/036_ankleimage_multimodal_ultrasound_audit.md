# B036 — AnkleImage multimodal ultrasound benchmark audit

Date: 2026-12-09
Branch: research/biomechanics-validation
Prior checkpoint inspected: B035 (blob SHA 0444e082f27f2b700d4c3a4516de80d63b4182a9).
Latest release rechecked through GitHub REST: v21.0.0-research, published 2026-12-05; v20.0.0-development precedes it. V21 is prerelease, target_commitish research/v21-candidate. Source archive asset is 220,406,092 bytes, SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. APK SHA-256 a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147. The release notes explicitly say all 16 synthetic contact configurations fail continuous-gap acceptance; no physiological or clinical validation is claimed.

## New primary multimodal muscle dataset: AnkleImage

Zhang Q, Hakam N, Akinniyi O, Iyer A, Bao X, Sharma N. “AnkleImage - An ultrafast ultrasound image dataset to understand the ankle joint muscle contractility.” Scientific Data 11, 1439 (published 2024-12-27). DOI: 10.1038/s41597-024-04285-x.
Paper: https://www.nature.com/articles/s41597-024-04285-x
BioImage Archive accession: S-BIAD1482
Data landing page: https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD1482
Article identifies the BioImage Archive record as the source for supplementary/custom processing and validation programs.

Why it materially improves on B035 Rosa soleus-only fascicle dataset:
- 10 healthy participants, multiple ankle tasks.
- Simultaneous ultrasound, sEMG, IMU, motion capture and instrumented treadmill/force-plate data, with task-dependent coverage.
- Includes tibialis anterior, lateral gastrocnemius, medial gastrocnemius and soleus across tasks.
- Isometric dorsiflexion and plantarflexion, isokinetic dorsiflexion, walking at five speeds (0.50, 0.75, 1.00, 1.25, 1.50 m/s), and additional functional tasks.
- 1,000-Hz RF ultrasound acquisition in specified protocols; walking B-mode image series are described as 1,000 FPS, with synchronized 100-Hz marker kinematics and 1,000-Hz GRF/EMG.
- Task 5 per-trial .mat variables include ankle angle, velocity, net ankle moment, EMG channels, soleus/gastrocnemius echogenicity and muscle thickness; some are processed/derived, not all raw measured quantities.
- Data descriptor explicitly warns that task sample sizes/protocols differ and some tasks have limited participant counts, limiting inter-subject generalization.

Primary evidence: https://www.nature.com/articles/s41597-024-04285-x (Data Records, Technical Validation, Code Availability). See also PMC full text https://pmc.ncbi.nlm.nih.gov/articles/PMC11680872/.

## License and access distinctions (important)

The article text is CC BY-NC-ND 4.0. That license governs the article and does not by itself establish the data-file license. BioImage Archive says individual accession licenses are stated in accession metadata; if none is stated, EMBL-EBI Terms of Use apply and do not restrict use or redistribution. The S-BIAD1482 accession's own license field has NOT been retrieved in this run. Do not assume CC BY, CC0, or NC-ND for the data until the accession metadata is inspected.

Official access instructions:
- BioImage Archive help: https://www.ebi.ac.uk/bioimage-archive/help-download/
- BioStudies API info: https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD1482/info (expected to expose httpLink/ftpLink and relPath).
- Official anonymous FTP access is supported; BioImage Archive documentation gives ftp://ftp.ebi.ac.uk/biostudies/<mode>/<path>/Files after resolving the accession info endpoint.
- Study record: https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD1482
The web retrieval environment returned an access error for the BioStudies accession/API endpoints, so no file manifest, file size, checksum, or dataset bytes were acquired. This is an access-path lead, not a successful download.

## Reproduction code

The paper describes customized MATLAB scripts for US RF preprocessing/beamforming, US image feature extraction, sEMG processing, cycle segmentation and normalization; it points to BioImage Archive S-BIAD1482 for code and technical-validation programs. Exact source archive revision and per-file licenses are not yet verified. MATLAB version compatibility and proprietary toolbox dependencies must be audited before execution. Do not claim reproducibility merely from code being deposited.

## Implications for six BodyFoundry priorities

1. Physiological muscle deformation: strongest new opportunity in this run. AnkleImage links muscle ultrasound morphology to synchronized activity and loading. Start with one task's processed .mat features and a small B-mode subset; validate units, synchronization and subject splits. It supports muscle architecture/contractility measures, not full 3D muscle belly mechanics or internal stress.
2. Tendon mechanics: no new tendon material test data. AnkleImage's cited Achilles ultrasound literature is contextual, not a substitute for tendon force–elongation measurements.
3. Ligament mechanics: no new ligament material benchmark.
4. Cartilage mechanics: no new cartilage tissue-level benchmark.
5. Incorrect-form gym animations: no independently reviewed gym-error labels; normal/functional ankle movement data is not an incorrect-form exercise corpus.
6. Integrated biomechanics/contact: synchronized kinematics, GRF and ankle moments offer an empirical joint-level benchmark for ankle loading; not local cartilage contact pressure or ligament strain ground truth.

## Execution status
No AnkleImage bytes downloaded; no checksum computed; no numerical experiment run. The article reports experimental protocols and quality procedures but these are not BodyFoundry validation metrics. No APK/source archive modified, no production release or animation changed, no external people contacted, no money spent.

## Next gate
Retrieve S-BIAD1482 accession metadata and file manifest; record the accession-level license and exact file checksums. Then download only one small, well-described Task 5 .mat file plus a corresponding ultrasound subset and reproduce the paper's reported feature extraction before any BodyFoundry model comparison.
