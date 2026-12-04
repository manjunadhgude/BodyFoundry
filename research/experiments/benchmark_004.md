# Benchmark 004 — human knee ligament geometry

Source: Ashton et al. 2024, https://doi.org/10.1177/03635465241260054. Workbook https://doi.org/10.7910/DVN/XUTODT v3.1 (CC BY-SA 4.0); https://dataverse.harvard.edu/api/access/datafile/7602318. Original workbook not redistributed.

32 rows (four ligament types, eight donors aged 49–65); one missing MCL row, two missing PCL ultrasound areas. Compare a pooled training mean and tissue-specific training means under leave-one-donor-out validation. The held-out donor is never used for either mean. This is a comparison of two morphology baselines, not a comparison against the V20 mesh.

| Measurement | n | Pooled MAE | Tissue-specific MAE |
|---|---:|---:|---:|
| Free tissue length (mm) | 31 | 9.48 | 5.52 |
| Mid-scan ultrasound CSA (mm²) | 29 | 22.79 | 11.79 |
| Micrometer CSA (mm²) | 31 | 23.23 | 10.37 |

The MCL and LCL mean free lengths were 57.14 and 29.38 mm; micrometer areas 25.03 and 15.03 mm². These support separate anatomical priors, not a universal patient parameter. V20 currently also reuses MCL material coefficients for LCL; this dataset does not resolve that assumption because all 32 selected rows lack failure strain and maximum modulus. Neither injury thresholds nor constitutive curves are inferred from peak force.

Run: `python benchmark_004.py ashton-ligaments.xlsx benchmark_004_results.json` (Python, pandas, NumPy, openpyxl). The original workbook is checksum-verified. Do not deploy these aggregate estimates to the coaching app as individualized mechanics. Next require tissue-specific stress-strain / relaxation trajectories and held-out donors.
