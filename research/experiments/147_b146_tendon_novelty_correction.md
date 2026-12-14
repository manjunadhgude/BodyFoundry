# B147 — B146 novelty correction and prior tendon evidence reconciliation

Date: 2026-12-14. Research-only; no production changes.

## Fresh release verification
Queried the official GitHub Releases API through the connected GitHub integration. The returned release collection contains V21.0.0-research (published 2026-12-05, prerelease) followed by V20.0.0-development (published 2026-12-04, prerelease). No newer published release was returned. V21 source ZIP: 220,406,092 bytes; GitHub asset digest SHA-256 ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1. APK: 233,802,584 bytes; digest a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147. These are GitHub-reported asset digests, not locally recomputed binary hashes. V21 release notes explicitly state all 16 synthetic contact configurations fail the continuous-gap gate; V21 is research-only. V20 remains the requested baseline.

## Material correction: B146 did not discover a new tendon dataset
A full audit of the existing ledger and B050 report shows that the University of Padua Fontanella dataset, DOI 10.25430/researchdata.cab.unipd.it.00001897, was already used in B001. B001 recorded the input fingerprint for `padua-tendon.xlsx` as SHA-256 `55e367b6fc3f204b03a6f749ffcfe3495a1c0a765e71005fc0ddfa42f1e680c3`. B001's 18 retrospective force-relaxation holdouts comprised 5 extensor and 13 flexor cases. Therefore B146's description of this as a newly discovered raw-measurement candidate is incorrect in the project-history context. The dataset record's 21 MB XLSX and CC BY 4.0 metadata are a useful provenance/access recheck, but not a new dataset or new experimental result.

The B001 result JSON reports:
- Extensor: constant baseline MAE 5.6007300781; double-exponential MAE 1.3585480207 (75.74% lower than constant).
- Flexor: constant baseline MAE 6.4146324560; stretched-exponential MAE 1.6437451795 (74.38% lower than constant).

These are prior B001 retrospective results, not rerun in B147 and not independent validation. B050 explicitly says the cohort had prior exposure and no new-subject validation. The B001 source fingerprint is recorded in the result JSON but was not independently recalculated in this run. The raw workbook is not currently present in the inspected B001 experiment directory, and B146's claimed direct download did not yield bytes or a local hash. Do not count B146's eight metadata assertions as new tendon-mechanics evidence.

## Reconciled next requirement
Recover the exact B001 workbook corresponding to the recorded SHA-256, verify its origin and CC BY 4.0 record, rerun the existing 18 retrospective cases in a clean environment, and clearly mark them as reproduction of previously seen data. A genuinely new validation cohort or protocol is still required before tendon model validation. Preserve the B001 outputs as historical exploratory evidence; do not overwrite them.

## OpenSim version correction
The official opensim-core Releases page currently marks 4.6 as Latest. The repository CHANGELOG contains a v4.6.1 section, but the release page does not show a separately published 4.6.1 release. Do not cite 4.6.1 as a released tag without verifying a tag/asset. The repository README states Apache-2.0; third-party components and contributed models retain their own terms. OpenSim remains a reference implementation, not a validated BodyFoundry dependency.

## Checks performed
- Retrieved the current release collection and confirmed the newest returned tag is V21.0.0-research, followed by V20.0.0-development.
- Fetched the B050 methodology, B001 results JSON, B050 audit and B146 report/script from the research branch.
- Confirmed the exact Fontanella DOI recurs in B001 and B146.
- Recomputed the two relative MAE improvements from stored B001 aggregate values (no source data or solver rerun).
- Confirmed branch head before this checkpoint: 08f6971fd2adeb620003c405110b3b374695e03a.

## Scope and limitations
This is a provenance and historical-results correction, not new biological validation. No raw workbook was downloaded; no source hash was independently verified; no B001 model fit was rerun. No muscle, ligament, cartilage, animation or contact model was modified. No Android source archive was extracted or built. No APK, production release or exercise animation changed; no external contact or expenditure.

Sources:
- B001/B050 historical research artifacts in this repository.
- Fontanella dataset record: https://researchdata.cab.unipd.it/1897/
- BodyFoundry release collection: https://github.com/manjunadhgude/BodyFoundry/releases
- OpenSim releases: https://github.com/opensim-org/opensim-core/releases
- OpenSim source/licence: https://github.com/opensim-org/opensim-core
