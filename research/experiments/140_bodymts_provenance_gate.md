# B140 — BodyMTS access, licensing and split audit

Date: 2026-12-14. Research-only; no participant videos downloaded, copied or redistributed.

## Source identity
- Repository: https://github.com/Privcy/mts-squats-deadlifts
- Inspected main commit: `ac6835a5759c7ae46d8861e29dd41deaa3dbb7c4` (2026-10-07).
- GitHub repository metadata reports `license: null`; no LICENSE file surfaced in the root listing.
- README claims 1,905 repetitions, 14 participants, five exercise variants, two licensed physical-therapist reviewers, Cohen's kappa 0.694 and raw agreement 85%.
- README describes an 80:10:10 split but does not document participant-grouped splitting or provide participant-level split IDs.
- The inspected `data/` tree contains only `rtmpose/DS/.DS_Store`; it does not expose the claimed raw repetition videos. No raw video download path is documented.
- `requirements.txt` is absent (API returned 404). Exact dependency versions and a locked environment are therefore not established.

## Executed metadata gate
The committed Python script performs eight deterministic metadata assertions. Result: 3 passed, 5 failed/unverified. Passed: public repository, two-reviewer claim present, inter-rater statistic present. Failed/unverified: licence, dependency manifest, raw videos in inspected data tree, participant-independent split evidence, raw-video access path.

This is not a replication of BodyMTS classification accuracy. The README's 93.89% RTMPose average is an author-reported result only; no model was trained or evaluated in this audit.

## Decision
**Do not ingest BodyMTS videos or use its reported accuracy as a BodyFoundry validation benchmark yet.** Public source-code visibility is not a data licence. Obtain a clear dataset licence/access route and participant-grouped evaluation manifest before any use. No contact was made.

## Important repository correction
The prior B140 note said B139's adjacent B138 dependency returned 404. Direct inspection on `research/biomechanics-validation` confirms both `138_zero_traction_equilibrium_ablation.py` and `139_b138_initialization_sensitivity.py` are present. B139's import path resolves in the repository tree; the earlier 404 was a transient/path-resolution failure, not a missing committed dependency.

## Stronger alternative for muscle measurement
Rosa et al. (2021) soleus ultrasound dataset:
- Dryad DOI: https://doi.org/10.5061/dryad.vq83bk3rp
- Zenodo version: v1, DOI 10.5281/zenodo.4895233
- 30 MAT files, six subjects × five tasks, 8.77 GB; `s1-raises.mat` is 289.13 MB.
- Dryad record lists 2021-06-02 version files; reuse terms indicate CC0. Zenodo record exposes per-file MD5 checksums.
- Tasks include weight-bearing calf raises and walking, 24 s at 60 fps per task.
- Primary paper reports fascicle tracking benchmark RMSE/correlation, including cross-participant performance. This measures 2D soleus fascicle motion, not whole-muscle 3D deformation.

No ultrasound file was downloaded or hashed in this run. Next data experiment should fetch only README plus one subject's raises file through the repository's documented dataset route, verify the published checksum, inspect MAT schema and tracking ground truth, and run a subject-held-out fascicle-trajectory baseline.

## Reproducibility
Run with Python 3.10+; standard library only:
```bash
python research/experiments/140_bodymts_provenance_gate.py
```
Expected deterministic output: 3 passed, 5 failed/unverified. No external packages or dataset needed.
