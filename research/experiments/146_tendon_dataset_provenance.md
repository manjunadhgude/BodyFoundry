# B146 — 2026 human foot-tendon dataset provenance audit

Date: 2026-12-14. Research-only; no production changes.

## New source discovered

Fontanella, Pettenuzzo, Nuzzolese & Carniel (2026), **Mechanical tests on human fresh-frozen foot tendons**, Research Data Unipd, DOI [10.25430/researchdata.cab.unipd.it.00001897](https://doi.org/10.25430/researchdata.cab.unipd.it.00001897).

Primary repository record: https://researchdata.cab.unipd.it/1897/

The record describes raw force, displacement and time measurements from tensile-to-failure and stress-relaxation tests on human fresh-frozen flexor and extensor foot tendon specimens. Collection period 2020–2024. One public file is listed: `experimental data.xlsx`, 21 MB, XLSX MIME type, visible to anyone, explicitly licensed Creative Commons Attribution 4.0 (CC BY 4.0).

This is a materially better direct tendon-mechanics candidate than a paper-only summary because it advertises raw measured force/displacement/time and both failure and relaxation protocols. It does not, from the metadata alone, establish specimen count, tendon-specific anatomical labels, preload/preconditioning, strain rate, gauge length, temperature, sample storage history, or donor-level grouping. Those must be read from the workbook and its documentation before fitting.

## Executed provenance experiment

Ran `146_tendon_dataset_provenance.py` using Python standard library only. Eight deterministic assertions passed:
- DOI identifier;
- three measured signal types;
- two mechanical protocols;
- flexor/extensor tissue scope;
- public file visibility;
- explicit CC BY 4.0 licence;
- XLSX format;
- 2020–2024 collection period.

These are assertions against the repository metadata inspected at https://researchdata.cab.unipd.it/1897/ (not raw workbook assertions).

## Acquisition attempt and limitation

The repository exposes a direct file path:
https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx

A direct retrieval attempt from the research container failed. No workbook bytes, local SHA-256, specimen IDs, rows, units or curves were obtained. This is an environment retrieval failure; it is not evidence that the public repository denies access.

No force–elongation or relaxation fit is claimed. Do not treat this as tendon model validation until workbook parsing, metadata extraction, unit verification, and specimen/donor-aware splits are complete.

## Related implementation candidate

OpenSim Core release 4.6 is the current release surfaced in its official release listing; the repository changelog also contains 4.6.1 updates. The official source repository states Apache-2.0 licensing and includes musculoskeletal dynamics, muscle models, bindings, and contact-force components (including ExponentialContactForce in 4.6). Exact release/tag and third-party component licences must be pinned before integration. OpenSim is a candidate reference implementation, not evidence that BodyFoundry's tissue/contact models are validated.

Sources:
- Dataset record and file licence: https://researchdata.cab.unipd.it/1897/
- OpenSim release history: https://github.com/opensim-org/opensim-core/releases
- OpenSim source and Apache-2.0 licence: https://github.com/opensim-org/opensim-core

## Release and prior-work status

The BodyFoundry ledger and B145 report were inspected first. B145's Mendeley acquisition blocker remains separate; this run did not repeat the cartilage metadata test. The latest BodyFoundry release could not be freshly verified through the available GitHub release endpoint in this run; do not infer a newer tag. V21.0.0-research remains the last previously verified prerelease and V20.0.0-development the requested baseline.

No production/APK/animation changes, external contact, or expenditure. The new workbook was not redistributed.
