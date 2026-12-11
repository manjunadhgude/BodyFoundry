# B072 — Re-execution of V21 contact-profile distribution audit

Date: 2026-12-11. Research-only; no production changes.

## Prior-state and release verification
Read the current research ledger, B071 and B070. Queried the GitHub Releases API. The newest returned published release remains `v21.0.0-research` (published 2026-12-05, prerelease=true), based on `research/v21-candidate`; V20 remains the requested baseline. The V21 release lists an APK (233,802,584 bytes; GitHub SHA-256 metadata `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`) and source ZIP (220,406,092 bytes; metadata digest `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`). These are GitHub asset metadata digests, not locally recomputed hashes. No release asset was downloaded.

## New executed reproducibility check
Fetched the exact archived input `research/experiments/benchmark_020_profiles.json` from `research/v21-candidate`. Git blob SHA: `6a170623ef124ddc1a04a368ed904f72bafe8753`.

Executed the B070 reaction-sum/Hertz-reference calculation independently in the connected JavaScript runtime, with additional integrity checks:
- exactly 16 profiles;
- case_index matches array position 0–15;
- each point has six fields with finite numeric coordinates/displacements/pressures/reaction, and a boolean contact flag;
- sum nodal reaction column and compare against the frozen nu mapping and analytic Hertz force.

All 16 profile/schema/order checks passed. Recomputed absolute force-error distribution:
- minimum: 0.90609775%;
- median: 3.39507607%;
- maximum: 13.00432991%;
- 14/16 profiles exceed 2%.

Corrected histogram (the prior conversational chart's bins were wrong):
- <1%: 1;
- 1–2%: 1;
- 2–5%: 11;
- 5–10%: 1;
- >10%: 2.

The prior summary's median, maximum and count above 2% were correct, but its chart showed 10 in 2–5% and 2 in 5–10%; actual recomputation gives 11 and 1 respectively. This correction is material for accurate reporting.

Key exact cases:
- case 4: 10.50627734%;
- case 9: 0.90609775%;
- case 14 (standard, nu=.499): 13.00432991%;
- case 15 (B-bar, nu=.499): 2.67238596%.

This is a fresh post-processing execution of archived synthetic output, not a finite-element solver rerun or biological benchmark. It does not establish physiological tissue/contact accuracy.

## Reproducibility and scope
The existing B070 Node.js script remains the committed reproduction artifact. This run independently reimplemented its arithmetic and added strict profile-order/schema validation; no source solver changes were made. No AddBiomechanics data, tissue datasets, APK or source archive were downloaded. No specimen-level fit, animation review, clinical assessment or production change was performed.

## Sources
- V21 release: https://github.com/manjunadhgude/BodyFoundry/releases/tag/v21.0.0-research
- Exact profile input: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020_profiles.json
- Solver/benchmark source: https://github.com/manjunadhgude/BodyFoundry/blob/research/v21-candidate/research/experiments/benchmark_020.py
- B070 method: https://github.com/manjunadhgude/BodyFoundry/blob/research/biomechanics-validation/research/experiments/070_profile_reaction_audit.mjs

No external contact or expenditure. All six scientific validation gates remain open.
