# B064 — Provenance correction and V21 release re-verification

Date: 2026-12-10. Research-only; no production changes.

## Scope and prior-state inspection

Inspected the research ledger, B050, B062, the branch list, the official Releases API, and the B063 path referenced in the preceding conversation.

- Research branch: research/biomechanics-validation
- Branch head before this checkpoint: b99bdd629117fda2df92529253637d45d7faf8df
- B062 exists and is retrievable.
- The purported B063 file research/experiments/063_cartilage_creep_dataset_v2_audit.md returns GitHub 404. Therefore the previous conversational statement that B063 was committed is not supported by repository state. No B063 commit or B063 artifact is present at that path.
- No branch write was attempted for B063 in this audit.

## Fresh release verification

Official Releases API queried again. The newest returned release is v21.0.0-research, published 2026-12-05T11:18:33Z. It is explicitly a prerelease, not a stable production release. It targets research/v21-candidate. V20.0.0-development remains the requested baseline and is also a prerelease.

V21 assets listed:
- BodyFoundry-V21-Research.apk: 233,802,584 bytes; GitHub asset digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147
- BodyFoundry-V21-source.zip: 220,406,092 bytes; GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1
- V21-SHA256SUMS.txt: 188 bytes

These are release metadata digests, not locally recomputed hashes. No asset was downloaded or extracted. Release description says all 16 synthetic continuous-gap contact configurations fail the gate. It explicitly makes no claim of corrected contact, physiological accuracy, independently reviewed gym-form animations, clinical validation, injury predictions or exercise guidance.

Release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
V20 baseline: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v20.0.0-development

## Important prior empirical work recovered from B050

The previous research ledger already records retrospective measured-data work, which should not be repeated as if it were new:

- Fontanella human foot tendon data: 18 within-series force-relaxation holdouts. This was retrospective within-cohort evaluation; not force–elongation or new-subject validation.
- Ashton human ligament data: 8 donor folds and 32 measurements. These were donor-fold descriptive evaluations, not a validated constitutive law or joint-level validation.
- Kelp muscle data: 33 subject folds, 255 records. Condition-model mean fold MAE was 5.581 percentage points versus 9.853 for a fixed radial proxy. The task predicts measured thickness change from measured fascicle change; it is not 3D muscle deformation validation.
- Cartilage B001: 60 one-dimensional linear confined solid-fluid numerical verification cases. Worst normalized mean-pressure discrepancy improved from 0.00430922 at 16 cells to 0.00006094 at 128 cells; worst normalized mass-balance residual 5.22e-13. This is numerical verification, not experimental 3D cartilage validation.
- B003 coupled Biot numerical cases passed stated residual/energy gates, but maximum nodal pressure and displacement relative L2 errors were 0.1096 and 0.2131. Conservation checks alone do not establish field accuracy.
- B003 tendon/ligament combined-load suite had 3 numerical failures among 20 cases; worst coordinate error 0.4008, force error 0.8895, normalized free residual 0.00592 and energy error 0.07362.

These are historical records inspected, not rerun in B064. B050 also states that the exact raw input files were not in the inspected experiments directory; recorded hashes are provenance fingerprints, not independently recalculated here.

## Cartilage Version 2 lead: status, not validation

B062 describes Mendeley Data DOI 10.17632/xymm6fyfb4 version 1 and an associated cartilage creep protocol. The prior conversation identified a Version 2 landing page DOI 10.17632/xymm6fyfb4.2 and claimed CC BY 4.0, but the V2 record/file metadata has not been fetched in this run and no V2 file has been downloaded. Therefore V2 version-specific license and file inventory remain unverified in repository evidence. Do not treat the conversational B063 claim as an acquisition or validation result.

Record links:
- https://data.mendeley.com/datasets/xymm6fyfb4/2
- https://data.mendeley.com/api/docs/

## Execution and failure record

- Repository inspection: passed.
- Research branch head verification: passed.
- V21 latest returned release verification: passed.
- B063 artifact lookup: failed (404; prior commit claim unsupported).
- V21 binary/source download and local hash verification: not attempted in this run.
- Cartilage V2 data acquisition, parsing and model comparison: not performed.
- No new numerical experiment was run.
- No new biological validation or independent animation review occurred.

## Next non-duplicative gate

Before any cartilage fitting, retrieve the Version 2 record's exact file manifest and per-file license, acquire a small raw CSV or MAT file, verify its byte size and SHA-256, parse protocol phases and units, then perform a specimen-held-out comparison. Keep the existing B001 one-dimensional numerical verification separate from measured cartilage experiments.

No APK, production branch, release, animation or user-facing exercise guidance was modified. No external person was contacted and no money was spent.
