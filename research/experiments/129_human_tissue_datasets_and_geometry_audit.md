# B129 — human tissue benchmark expansion and geometry provenance audit

Date: 2026-12-13. Research-only; no production or exercise guidance.

## What was inspected
Re-read the live research ledger through B128, the committed B128 exact quadratic segment-gap script/report, and current research branch artifacts. The B128 primitive remains narrowly scoped: exact minimum for a quadratic segment gap; no FE contact equilibrium or biological validation.

## New primary datasets and implementations

### 1. Human lower-limb tendon + ligament tensile mechanics (2024)
Ashton et al., *American Journal of Sports Medicine* 52(9):2391–2401, DOI 10.1177/03635465241260054; PMID 38910352.
- Eight fresh-frozen human cadaver donors (5 male, 3 female; ages 49–65).
- Nineteen distinct lower-limb tendon/ligament tissue types, including Achilles, tibialis anterior/posterior, fibularis longus/brevis, FHL, EHL, FDL, quadriceps, patellar, semitendinosus, gracilis, ACL, PCL, MCL and LCL.
- Reported outcomes include tissue length, ultrasound CSA, major/minor axes, failure load, UTS, failure strain, elastic modulus, sGAG and hydroxyproline.
- Paper says complete dataset is provided. This is a valuable consistent-method comparison across tendon and ligament tissues, but its abstract does not establish that the downloadable files contain full raw force-displacement-time traces or cyclic/relaxation histories. Do not assume it supports viscoelastic calibration until file inventory confirms.
- Primary source: https://doi.org/10.1177/03635465241260054
- PubMed record: https://pubmed.ncbi.nlm.nih.gov/38910352/
- Dataset license and direct file path not confirmed in this audit; paper's phrase "open-access" is not treated as a specific data licence.

### 2. Human fresh-frozen foot tendon raw mechanical tests (2026)
Fontanella, Pettenuzzo, Nuzzolese & Carniel, Research Data Unipd collection 1897; dataset record DOI 10.25430/researchdata.cab.unipd.it.00001897.
- Data collection period 2020–2024; deposited 2026-08-02, modified 2026-08-03.
- One public XLSX, 21 MB, metadata revision 2, visible to anyone.
- Raw force, displacement and time for tensile-to-failure and stress-relaxation tests on human fresh-frozen flexor/extensor foot tendon specimens.
- Explicit CC BY 4.0 at the file record.
- Exact access path: https://researchdata.cab.unipd.it/1897/ ; file link resolves to https://researchdata.cab.unipd.it/1897/1/experimental%20data.xlsx
- Attempted binary download via container tool failed. No file bytes, checksum, workbook sheet inventory or mechanical curve analysis obtained. This is an acquisition blocker, not a data-quality failure.

### 3. Visible Human lower-extremity 3D geometry (2023 paper / repository)
Andreassen et al., *Scientific Data* 10, 34 (2023), DOI 10.1038/s41597-022-01905-2; repository record DOI 10.56902/COB.vh.2022.0.
- 260 geometries extracted from one male and one female Visible Human subject: 76 muscles, 28 bones, 16 cartilage structures, 8 ligament structures and 2 fat structures per subject.
- Includes raw STL, smoothed/resampled STL, MHD/NRRD/TIFF/MAT masks and final tissue geometries.
- CC BY 4.0.
- Documented tool versions: ScanIP S-2021.06; 3D Slicer 4.11.20210226; MATLAB R2020b; MeshMixer 3.5.474.
- Processed target edge lengths: muscle 1.5 mm, bone 1.0 mm, cartilage 0.75 mm, ligament 0.75 mm.
- The authors' overclosure-removal pipeline explicitly establishes a minimum 0.05 mm gap between geometries using custom MATLAB radial-basis-function code. This is relevant to integrated contact: final meshes are intentionally separated, and this clearance must be preserved/understood when building contact initial conditions rather than interpreted as native physiological joint spacing.
- Primary record: https://digitalcommons.du.edu/visiblehuman/
- Open implementation: https://github.com/thor-andreassen/femors
- Limitation: only two anatomical donors; geometry is not measured dynamic deformation or tissue constitutive response. It is a geometric reference, not a population model or contact validation dataset.

### 4. Muscle dataset index
Ritsche et al. (2026), UMUD, *BMC Medical Imaging* 26:139, DOI 10.1186/s12880-026-02170-0.
- Curated index of 14 datasets, 76,124 images and/or 2,674 videos from 1,901 participants as reported in the article.
- Includes multi-expert benchmarks (35 architecture images and 30 panoramic CSA images, six expert operators), overlays and labelled training data.
- UMUD code: GPL-3.0; exact individual dataset rights remain those of the source repositories and must be checked individually.
- Access: https://universalmuscledatabase.streamlit.app/ ; source https://github.com/PaulRitsche/UMUD
- This is a dataset discovery/indexing resource, not a single uniformly licensed dataset.

## Experiment / numerical results
No new tissue-level numerical experiment was run because the raw tendon XLSX download failed and the geometry repository files were not downloaded. No force-displacement curves, mesh distances, volumes or specimen parameters were fabricated.

A direct download attempt for the 21 MB XLSX returned a container download failure. The metadata page remained readable and provided a public file URL and CC BY 4.0 statement. The direct binary endpoint also returned an access error through the web retrieval path.

## Research implications
- Tendon and ligament now have a particularly strong common-method human cadaver dataset for failure properties and morphology, plus a separate raw foot-tendon time-series dataset candidate for tensile/relaxation reproduction.
- The Denver Visible Human library can supply geometrically consistent muscle/cartilage/ligament meshes, but only two individuals and static anatomy.
- The 0.05 mm geometric clearance inserted during overclosure correction is a preprocessing convention, not an experimentally observed physiological joint gap.
- For muscle deformation, UMUD helps find genuinely annotated ultrasound data, but each dataset must be checked for raw video, reference labels, acquisition rate, plane and license.
- No BodyMTS animation was independently reviewed; no gym-form instruction was published.

## Remaining gates
1. Acquire and hash the 21 MB tendon workbook; inspect sheets, specimen IDs, units, sampling and loading protocols; reproduce at least one tensile and one relaxation curve without fitting.
2. Obtain the Ashton et al. complete data files and establish their licence and whether raw curves are included.
3. Download a small selected Denver geometry subset under CC BY 4.0 and audit topology, units, watertightness, volume and inter-structure gaps before any contact model use.
4. Use UMUD to select a dynamic muscle dataset with expert reference annotations and explicit reuse rights.
5. Keep continuous-contact FE equilibrium and independent rendered-animation review separate from these dataset discovery gates.

No APK/source archive was acquired or built in this run. No production change, external contact or expenditure.
