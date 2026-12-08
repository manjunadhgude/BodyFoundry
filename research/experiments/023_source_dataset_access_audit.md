# B023 — source and dataset access audit (2026-12-08)

Branch: `research/biomechanics-validation`
Parent: `727edd7d9a4a2df9f184f1fa821b57f1a447150e`
Scope: evidence acquisition/access audit only. No production files or animations changed.

## 1. Corrected release/source availability

The GitHub releases page was successfully inspected. Latest research prerelease is V21, tag `v21.0.0-research`, published 2026-12-05. Its release record exposes:
- `BodyFoundry-V21-source.zip`, 220,406,092 bytes, SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`.
- `BodyFoundry-V21-Research.apk`, 233,802,584 bytes, SHA-256 `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`.
- `V21-SHA256SUMS.txt`, 188 bytes.

This supersedes the earlier statement that the source archive was not exposed by the release page. The archive's metadata and download URL are verified; its 220 MB payload was NOT downloaded or inspected in this run. V21's release notes state that all 16 synthetic contact configurations fail the continuous-gap gate; this is a research-only candidate, not a production release.

V20 also exposes a source ZIP (220,303,572 bytes; SHA-256 `b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698`). The release archive can now be targeted for later source inspection rather than treating source access as unavailable.

## 2. Muscle: concrete measured-data candidate

Rosa et al. Dryad dataset DOI `10.5061/dryad.vq83bk3rp`, mirrored on Zenodo record 4895233, has 30 MATLAB files: 6 participants × 5 tasks (constrained, free, raises, walking, zmix), total 8.8 GB. Each file is approximately 284–301 MB. The page lists exact MD5 checksums for each file; e.g. `s1-raises.mat` is 289.1 MB, MD5 `c9fb301bb5a14bd1d57f916f8a2379a0`. The files contain processed B-mode ultrasound from the soleus, approximately 24 seconds/task at 60 frames/s. Calf raises and walking are particularly relevant dynamic conditions.

Primary study: Rosa et al. (2021), PLOS ONE 16(5), e0246611, DOI `10.1371/journal.pone.0246611`. The paper is CC0. It reports fascicle-length tracking performance (across study conditions, SVM mean r=0.70 ±0.34 and RMSE=2.86 ±2.55 mm; cross-participant conditions r=0.65 ±0.35 and RMSE=3.28 ±2.64 mm). These are the paper's model-vs-reference results, not BodyFoundry results.

Access:
- Dataset landing page: https://doi.org/10.5061/dryad.vq83bk3rp
- Zenodo file manifest and per-file MD5s: https://zenodo.org/records/4895233
- Primary article: https://doi.org/10.1371/journal.pone.0246611
- Ultrasound processing/tracking code: UltraTrack is identified by the dataset notes; its exact version/commit and license were not verified in this audit.

License caveat: the Zenodo record's rendered rights field did not expose a license value in the inspected page. The article is CC0, but that alone does not establish the dataset's separate license. Verify Dryad's DOI-specific license metadata before redistribution. No MAT file was downloaded in this run; the 8.8 GB corpus is not a small data pull.

## 3. Incorrect-form gym motion: promising lead, not yet cleared

The public repository https://github.com/Privcy/mts-squats-deadlifts README describes 1,905 repetition videos from 14 participants, five squat/deadlift variants, two licensed physical-therapist annotators, 85% raw agreement and Cohen's kappa 0.694. It reports RTMPose + ROCKET/RidgeClassifierCV accuracy of 93.89% overall and 89.19% for stiff-leg deadlift.

Important access/evidence restrictions:
- The visible repository root lists code, figures and `data/rtmpose/DS`; it does not visibly expose the claimed 1,905 raw videos.
- A repository license file/license grant was not established in the inspected page. Do not copy code or data until checked.
- The PT annotations, even if authentic, are not an independent review of BodyFoundry's rendered animation. No animation review has occurred.
- README-reported accuracy is a claim from that repository, not independently reproduced here. The dataset split is described as 80/10/10; participant-level separation was not established.

Use this as a source-discovery lead only, not as a cleared data source or validation result.

## 4. Exact local numerical rerun

The B022 Python source was copied from the repository and executed in the available Python runtime using Python standard-library operations. Results matched its report:
- 20 cells: max conservation residual 1.9984014443252818e-15; t=0.01 force error 0.0032915458856408453; pressure RMSE 0.008680862895977979.
- 40 cells: 2.886579864025407e-15; 0.0007997862636598407; 0.002147189920371438.
- 80 cells: 1.1324274851176597e-14; 0.00019873658363245283; 0.0005355632242635708.
All B022 assertions passed. This is numerical verification against its own truncated Fourier reference, not tissue validation.

## 5. Remaining six gates

- Muscle: obtain a lawful small subset (prefer one subject's raises/walking) and UltraTrack ground-truth fascicle trajectories; pin parser/tracker version, units, frame timing and checksums; use subject holdout.
- Tendon: no new measured tendon force–elongation dataset acquired in this run.
- Ligament: no new measured ligament dataset acquired in this run.
- Cartilage: Dryad D1WX12 remains a candidate; DOI-specific raw-file manifest and measurements not acquired.
- Incorrect-form animation: BodyMTS repo lead is not sufficient; secure data license, original videos and annotation protocol, then separately review BodyFoundry renderings.
- Integrated contact: V21's own release notes report all 16 synthetic continuous-gap configurations fail. No empirical contact validation passed.

## Reproducibility and limitations

- B022 command remains: `python3 research/experiments/022_independent_reproduction.py`.
- No external scientific data were downloaded.
- No new model/animation was trained or rendered.
- No third-party reviewer was contacted.
- No production release or APK was changed.
- Source archive metadata is verified, but archive contents are still uninspected.
