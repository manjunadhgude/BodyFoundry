# B045 — Fresh release and research-branch state verification

Date: 2026-12-10
Branch: research/biomechanics-validation
Scope: verify current release metadata and reconcile prior checkpoint state. No biological experiment.

## Prior work inspected
Fetched research/README.md, B044 and B043 directly from the research branch. Confirmed the branch exists and its head is 4bb1dd27110a1c5aa85b7afc5a65c14cba7978d8 (B044). B044 remains the current research head; no intervening research commits were found.

## Fresh official release listing
Fetched https://github.com/manjunadhgude/BodyFoundry/releases and GitHub REST /repos/manjunadhgude/BodyFoundry/releases?per_page=5 during this run.

Newest release in returned listing: v21.0.0-research, published 2026-12-05T11:18:33Z, target_commitish research/v21-candidate. Next is v20.0.0-development, published 2026-12-04T19:04:54Z. Thus V21 is freshly reconfirmed as latest in the returned five-release listing on 2026-12-10; V20 remains the user's requested baseline, not the latest release.

V21 release assets and metadata:
- BodyFoundry-V21-Research.apk, 233,802,584 bytes, digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147.
- BodyFoundry-V21-source.zip, 220,406,092 bytes, digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
- V21-SHA256SUMS.txt, 188 bytes, asset digest sha256:a6160a67d341e0c37bf64690169ac84c966c234d66595aff2f4ac4718d713f2a.
- Release body says synthetic contact benchmark has 16 configurations and all 16 fail continuous-gap acceptance; no corrected-contact or physiological-accuracy claim. JavaScript regression and mobile-size Chromium WebGL smoke tests are reported passed; physical Android installation and migration remain pending.

Source acquisition:
- Attempted direct download of the V21 source ZIP after confirming its browser_download_url in the official release metadata.
- Web retrieval cannot open the binary release asset; container download failed because the URL could not be opened/viewed by the retrieval layer.
- Therefore source archive is publicly available and its GitHub asset digest is known, but its contents are not locally extracted or independently hashed. No source build was performed.
- The Bologna AMSActa 9129 archive direct download was retried and failed again; no archive or data measurements acquired.

Research status:
- No new biological experiment, numerical validation, or animation review was performed.
- B031 remains numerical verification of a dimensionless drainage surrogate only.
- B044 remains the latest research discovery: the Bologna human knee multiaxial loading dataset, CC BY 4.0, 6 limbs from 5 donors, with combined-loading trials. The dataset remains unacquired.
- No new dataset, version, license, or measured benchmark was established in this run.

Access and integrity:
- Repository is public; current branch research/biomechanics-validation exists and its head is B044.
- The branch API reports protection disabled. This is a repository governance observation, not a biomechanics result.
- Recent commit search returned only the initial commit, inconsistent with direct branch-head and file reads; use direct branch API and fetched file refs as authoritative for current state, not that search endpoint.
- No APK, production release, or exercise animation modified. No external people contacted; no money spent.

Next actionable experiment remains acquisition of the small AMSActa ZIP, followed by parsing README and specimen-level raw data before any model fitting. Do not report experimental validation until actual measured files are acquired and held-out predictions are run.
