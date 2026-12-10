# B060 — Dryad download authentication and release-state audit

Date: 2026-12-10. Continues B059. Research only; no production changes.

## Verified repository state

Fetched the research ledger and B059 report from branch `research/biomechanics-validation`. The branch head is `cab9a685b54340a93bebf84384abeee7a716fb7d`. The official GitHub Releases API currently returns V21.0.0-research as the newest published release, followed by V20.0.0-development. Both are prereleases. V21 asset metadata reports:
- APK: 233,802,584 bytes; SHA-256 `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`
- Source ZIP: 220,406,092 bytes; SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`
V20 remains the requested baseline. Asset metadata is not a binary checksum re-verification; neither archive was downloaded or extracted in this run.

## New acquisition-path finding

The official Dryad API documentation distinguishes public metadata access from file-byte downloads. The API README documents public GET metadata routes for datasets, versions and file manifests. The Files API OpenAPI description marks `GET /files/{id}/download` as bearer-authenticated; the endpoint returns binary bytes only when authorized. The dataset-level download routes are likewise documented with authentication in the current API descriptions. Therefore the prior failure to retrieve Dryad's direct file stream should not be treated as evidence that the data are missing or corrupt. The remaining blocker is that this research runtime has no Dryad API bearer token/account credential connected, and the current session cannot self-authenticate as the user.

Useful official API references:
- API overview and route examples: https://github.com/datadryad/dryad-app/blob/main/documentation/apis/README.md
- Files API/OpenAPI docs: https://datadryad.org/api/v2/docs
- Dryad download helper's documented account/config prerequisite: https://github.com/datadryad/dryad-app/tree/main/script/file-download
- Dataset record: https://datadryad.org/dataset/doi:10.5061/dryad.vq83bk3rp
- Dataset paper: https://doi.org/10.1371/journal.pone.0246611

Dryad identifies published dataset reuse as CC0; cite the dataset DOI. This is distinct from software licensing. The UltraTrack v5_4 line's exact commit and license are still unverified; do not infer them from the older MIT-licensed repository.

## What was and was not executed

- GitHub research branch, B059 report and ledger were fetched successfully.
- GitHub Releases API was freshly queried; newest published prerelease is V21.0.0-research; V20.0.0-development is next.
- No Dryad MAT/README bytes were downloaded.
- No file checksum, MAT structure inspection, image extraction, fascicle trajectory or empirical error metric was produced.
- No APK/source archive was downloaded, extracted or built.
- No solver, animation or biological experiment was run.

## Next executable gate

Once a user-authorized Dryad API bearer token is available in the execution environment, use the public dataset/version/file metadata to resolve the exact file ID for `s1-raises.mat` and README, then download only those files via the authenticated file-download endpoint. Verify byte count and SHA-256 against Dryad metadata before parsing. If no bearer token is available, the user can manually download the two files from the Dryad landing page and attach them; do not attempt to bypass Dryad's access controls.

After acquisition, inspect MAT version/variables, frame dimensions, timestamps, units and any manual annotations. Keep all splits subject-held-out. The dataset supports 2D soleus fascicle tracking, not full 3D muscle deformation.

## Six validation gates remain open

Muscle: one measured subject/task file acquired, hashed and parsed; then subject-held-out fascicle trajectory comparison.
Tendon: recover original measured force-relaxation/force-elongation source files, licenses and exact preprocessing.
Ligament: recover donor-level measured source data and anatomical path conventions.
Cartilage: compare local pressure/displacement/creep fields to measured experimental fields; conservation alone is insufficient.
Incorrect-form animations: obtain the actual rendered BodyFoundry outputs and independent qualified review; dataset labels alone do not qualify.
Integrated biomechanics/contact: reproduce the original FE equilibrium path, then compare joint/contact forces and gaps with measured task-specific data.

No external people were contacted, no money spent, and no production or user-facing exercise guidance changed.
