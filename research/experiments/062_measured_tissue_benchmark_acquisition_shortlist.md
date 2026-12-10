# B062 — Measured tissue benchmark acquisition shortlist

Date: 2026-12-10. Research-only; no production changes.

## Fresh repository/release inspection

Read research/README.md and B061 directly from research/biomechanics-validation. The ledger's B061 entry is absent even though the B061 report exists; do not assume the ledger is complete.

Fresh GitHub Releases API listing confirms V21.0.0-research is the newest returned release, published 2026-12-05, and V20.0.0-development is the requested baseline. Both are prereleases. V21 release body explicitly says all 16 continuous-gap configurations fail; it is not a production or validated-contact release. V21 source ZIP is listed (220,406,092 bytes; GitHub asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1). V20 source ZIP is listed (220,303,572 bytes; digest sha256:b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698). Neither archive was downloaded/extracted here; no local build.

## New measured dataset leads with exact acquisition details

### Cartilage — highest immediate acquisition priority
Seiferheld et al., Cartilage Creep Duration Dataset, Mendeley Data DOI 10.17632/xymm6fyfb4, made available 2025-03-24. Record describes 20 full-thickness bovine cartilage specimens, confined and unconfined creep compression; 6 mm diameter samples from weight-bearing lateral femoral condyle; preload 0.05 MPa for 15 min; creep load 1 MPa held 5 h; force/displacement sampled at 10 Hz. MATLAB file CreepDurationData.mat and underlying CSVs plus DataHandling.m are described. This is a direct measured time-dependent cartilage benchmark, substantially more specific than a generic knee mesh. Landing page: https://vbn.aau.dk/en/datasets/cartilage-creep-duration-dataset/ . DOI landing page: https://data.mendeley.com/datasets/xymm6fyfb4/1 . License was not displayed in the retrieved metadata; check record/file license before redistribution. No files downloaded and no test executed.

### Tendon — direct human raw mechanical data
Fontanella et al., Mechanical tests on human fresh-frozen foot tendons, University of Padova Research Data DOI 10.25430/researchdata.cab.unipd.it.00001897, deposited 2026-08-02. Publicly visible file: experimental data.xlsx, 21 MB, CC BY 4.0. Contains raw force, displacement and time from tensile-to-failure and stress-relaxation tests on human flexor/extensor foot tendons, collected 2020–2024. Landing page: https://researchdata.cab.unipd.it/1897/ . This is a stronger direct experimental rerun target than the prior synthetic material-point checks. No file bytes acquired or numerical fit run.

### Tendon + ligament — harmonized cadaveric comparison
Ashton et al. (2024), 19 human cadaveric lower-limb tendons and ligaments, 8 donors, 5 male/3 female, ages 49–65. Tensile tests to failure at 5% strain/s; force and crosshead displacement at 100 Hz; specimen groups include Achilles and ACL/PCL/MCL/LCL among others. Supplemental XLSX is 149.46 KB at https://journals.sagepub.com/doi/10.1177/03635465241260054 . Article DOI 10.1177/03635465241260054. A further data deposit is identified as Harvard Dataverse DOI 10.7910/DVN/XUTODT (Appendix 3). Article is © 2024 authors; SAGE supplementary-material reuse rights depend on article's OA status/license; do not assume CC-BY from the term “open-access data set”. Verify Dataverse terms/file-level license before reuse. No files downloaded.

### Integrated joint mechanics / contact
Capetta, Sancisi & Conconi (2026), University of Bologna AMSActa DOI 10.6092/unibo/amsacta/9129. Updated dataset record published 2026; CC BY 4.0. Archive is listed at 4 MB and README DOCX at 32 KB. Six fresh-frozen lower limbs from five donors; stereophotogrammetric tibiofemoral kinematics under unloaded, monoaxial forces/torques and combined loading. Supports load-dependent knee kinematics/compliance and combined-load validation. Landing page: https://amsacta.unibo.it/id/eprint/9129/ . Earlier DOI 8903 is an earlier version of this dataset, not an independent cohort. No archive downloaded or test run.

### Integrated joint mechanics — separate measured knee cohort
University of Denver Natural Knee Data provides experimental, imaging and computational data for seven knees from five cadaveric subjects. Individual DU01 page lists 104.2 MB package and separate CT/MR, laxity kinematics/load, extension kinematics, 3D reconstructions and FE model files. License permits non-commercial use, requires citation; commercial use requires explicit permission. Pages: https://digitalcommons.du.edu/natural_knee_data/ and https://digitalcommons.du.edu/natural_knee_data/1/ . This is not cartilage creep or healthy in-vivo evidence; use as specimen-specific joint mechanics/geometry benchmark. No files downloaded.

## Important scope correction

The B050 historical ledger references prior retrospective Fontanella tendon relaxation and Ashton ligament donor-fold evaluations. Those are historical reported evaluations, not proof that current source data, exact preprocessing, or licenses were reacquired and rerun. B062 identifies the current primary records and access/rights checks; it does not claim new empirical results.

## Execution status

No dataset bytes were downloaded, no checksums computed, no parser or solver run, and no measured error/fit metric produced in this checkpoint. No independent gym-animation review. The six research gates remain open. No external contacts, purchases, APK/release or production modifications.

## Next executable benchmark

Acquire the 21 MB Padova XLSX (CC BY 4.0) and the cartilage creep package after confirming its file license. Pin source files and SHA-256, parse raw time/force/displacement, check units, sample frequency, missing values and loading phases, then fit a preregistered viscoelastic/poroelastic model on selected specimens and evaluate held-out specimens. Report residual curves, parameter identifiability and failures; do not call fit quality physiological validation outside the tested specimen/protocol range.
