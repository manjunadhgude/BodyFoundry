# B069 — Reproduction of rank-one energy-curvature cross-check and cartilage version comparison

Date: 2026-12-11. Research-only; no production changes.

## Prior-state inspection
Fetched the live research ledger, B068 and B067 from `research/biomechanics-validation`. B068 documents public CC BY 4.0 Padova human tendon workbook metadata and Mendeley cartilage V2 protocol/licence, but no acquired binary data. B067 documents that the richer 2026 UQ hamstring dataset is restricted. Existing B052–B054 synthetic material-point stability checks were inspected; these are not biological validation.

## Re-executed numerical check
Re-executed the exact B054 finite-difference rank-one energy-curvature calculation independently in the available Python environment (NumPy 2.3.5), using the committed B054 script's constants, deformation gradient, propagation direction and step sizes.

- det(F): 1.0551080000000002
- Acoustic eigenvalues: approximately 0.15671556, 0.17149663, 9.16046329
- Direct energy second-difference absolute discrepancies for delta = 1e-2, 3e-3, 1e-3, 3e-4, 1e-4: 4.15884e-9, 4.15547e-9, 4.10381e-9, 3.58879e-9, 4.43688e-9
- Maximum discrepancy: 4.436881390068592e-9; the committed <1e-7 assertion passes.

This is an independent execution/reproducibility check of a previously committed synthetic material-point calculation, not a new constitutive result, FE rerun, or tissue experiment. It verifies local numerical consistency for one rank-one direction/state only. It does not prove global strong ellipticity or resolve the assembled FE failures.

## Cartilage version comparison correction
The Mendeley comparison page exposes Version 1 and Version 2 descriptions side-by-side. Both describe the same 20-specimen bovine confined/unconfined creep protocol, same loading history (0.05 MPa preload for 15 min; ramp 0.25 MPa/s to 1 MPa; 5 h at 10 Hz; 24 h PBS relaxation/retest), and same MATLAB struct/CSV/DataHandling.m layout. Both list CC BY 4.0. Therefore the prior shorthand that V2 itself introduced a more complete protocol is unsupported: the protocol is already described in V1. V2 remains the selected pinned version, but the actual file-level differences between versions must be checked through file manifests/checksums before asserting that V2 adds data or fixes a defect.

Comparison: https://data.mendeley.com/datasets/compare/xymm6fyfb4
Pinned V2: https://data.mendeley.com/datasets/xymm6fyfb4/2
Source record confirms 20 bovine specimens, confined/unconfined configurations, 6 mm diameter, 10 Hz measurements, 5 h creep, 24 h PBS recovery, CSV and MAT content, and CC BY 4.0.

## Access and release status
- No tendon XLSX or cartilage MAT/CSV binary acquired.
- No dataset checksum, units audit, specimen/donor mapping, constitutive fit or measured residual generated.
- The current GitHub Releases listing could not be independently retrieved through the available connected GitHub actions in this run; no new latest-release assertion is made. V21 remains only previously verified context.
- No APK source archive/build, rendered animation review or independent exercise-form review.
- No external people contacted; no money spent.

## Next gate
Obtain the public Padova workbook or Mendeley V2 file manifest and data through a working authorized download path; verify bytes and SHA-256 before parsing. For cartilage, compare V1/V2 file UUIDs, sizes and checksums to identify actual version changes. Preserve specimen-level holdouts and do not treat multiple specimens from one donor as independent donors without metadata.

## Scope
All six validation priorities remain open. This report contains one reproducibility rerun of a prior synthetic diagnostic and a correction to dataset-version interpretation. It does not establish physiological accuracy, clinical validity, independent animation review, exercise safety or production readiness.
