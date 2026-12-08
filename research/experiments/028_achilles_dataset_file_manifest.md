# B028 — Achilles dataset file-level acquisition manifest

Date: 2026-12-09
Branch: research/biomechanics-validation
Scope: resolve the exact file-level access paths for the previously selected Nuri et al. Achilles repeated-loading dataset; do not claim data acquisition or model validation.

## Dataset identity
- Dryad DOI: https://doi.org/10.5061/dryad.3n15h
- Dataset version/date: 2017-07-31 (Dryad landing page)
- Study: Nuri et al., 2017, Journal of Experimental Biology, DOI https://doi.org/10.1242/jeb.159764
- Participants/protocol: 10 adults with unilateral mid-portion Achilles tendinopathy; 10 successive 25-second, 50% voluntary isometric plantarflexion contractions, both legs.
- Rights: CC0 1.0 Universal is identified by the US National Library of Medicine dataset catalog record: https://datasetcatalog.nlm.nih.gov/dataset?q=0002328369 (record identifies Dryad DOI 10.5061/dryad.3n15h and Rights: CC0 1.0). Dryad's dataset page links its reuse terms; preserve attribution/citation even though CC0 does not require it.

## Exact downloadable files
Dryad landing page lists five XLSX files, total 78.12 KB. File-stream IDs were resolved by following the individual download links:
1. Free Achilles Tendon Cross Sectional Area Deformation and Strain for the Contralateral and Tendinopathic Sides.xlsx — 18.23 KB — https://datadryad.org/downloads/file_stream/47568
2. Free Achilles Tendon Longitudinal Elongation and Strain for the Contralateral and Tendinopathic Sides.xlsx — 14.70 KB — https://datadryad.org/downloads/file_stream/47569
3. Free Achilles Tendon Volume Deformation and Strain for the Contralateral and Tendinopathic Sides.xlsx — 14.44 KB — https://datadryad.org/downloads/file_stream/47570
4. Proximal Achilles Tendon Longitudinal Elongation and Strain for the Contralateral and Tendinopathic Sides.xlsx — 14.62 KB — https://datadryad.org/downloads/file_stream/47571
5. Whole Achilles Tendon Longitudinal Elongation and Strain for the Contralateral and Tendinopathic Sides.xlsx — 16.14 KB — https://datadryad.org/downloads/file_stream/47572

## Acquisition attempt and failure
- Attempted direct download of file_stream/47568 to the research runtime; transfer failed.
- Web open/click also reported that the file-stream URL was inaccessible.
- No workbook bytes, worksheets, row counts, numeric values, or checksums were obtained.
- Consequently no participant-level curve was fitted, no effect size recalculated, and no numerical validation is claimed.

## Scientific benchmark encoded for a future test
The primary study's abstract reports:
- Tendinopathic free tendon reached steady state after five contractions versus three in the contralateral tendon.
- Free tendon CSA and volume strain were greater on the tendinopathic side from the first contraction.
- Longitudinal strain became greater only from the fourth contraction.
- The measured modalities are separate endpoints; do not infer a constitutive material law or tissue pressure from these aggregate observations alone.

A future reproducible analysis must:
1. Preserve all five source workbooks unmodified and record SHA-256.
2. Inspect workbook sheets, headers, units, missing values, and participant-level structure before analysis.
3. Keep both legs paired within participant; do not treat repeated contractions as independent participants.
4. Pre-register steady-state operational definition and compare it with the paper's stated contraction counts.
5. Report paired participant-level trajectories and uncertainty, not only group means.
6. Keep fitting and held-out participants separate if any model parameters are estimated.

## Release/repository status
- The previous B027 report was fetched from the research branch and inspected.
- GitHub branch search confirms research/biomechanics-validation exists.
- The GitHub connector did not expose a release-list operation in this run, and the release page could not be opened. Thus no claim is made that V21 is still the latest release; latest-release status remains unverified this run.
- No production files, APK, or user-facing animation changed. No external reviewer contacted; no money spent.
