# B043 — Release/source-asset verification and B031 rerun

Date: 2026-12-09
Branch: research/biomechanics-validation
Scope: release metadata, source availability, and reproduction of the existing numerical refinement check. No biological experiment.

## Prior work inspected
- Fetched research/README.md, B041, B042, B031 report and B031 Python script from the research branch.
- Inspected the complete recursive tree of research/biomechanics-validation. B031 exists at research/experiments/031_refinement_axis_audit.py and research/experiments/031_refinement_axis_audit.md. The earlier B041 note's claim that the B031 path returned 404 referred to a different filename (031_numerical_refinement_experiment.md); it did not establish that B031 was absent.
- Inspected latest release API and research/v21-candidate tree/README/patch.

## Latest release verification
Fresh official GitHub API listing (GET /repos/manjunadhgude/BodyFoundry/releases?per_page=10) returned V21.0.0-research as newest, published 2026-12-05T11:18:33Z, followed by V20.0.0-development, published 2026-12-04T19:04:54Z. No later release appeared in the returned listing.

V21 release:
- APK: BodyFoundry-V21-Research.apk, 233,802,584 bytes, GitHub asset digest sha256:a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147.
- Full source archive: BodyFoundry-V21-source.zip, 220,406,092 bytes, asset digest sha256:ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1.
- Direct source URL: https://github.com/manjunadhgude/BodyFoundry/releases/download/v21.0.0-research/BodyFoundry-V21-source.zip

V20 baseline:
- Full source archive: BodyFoundry-V20-source.zip, 220,303,572 bytes, asset digest sha256:b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698.
- Direct source URL: https://github.com/manjunadhgude/BodyFoundry/releases/download/v20.0.0-development/BodyFoundry-V20-source.zip

## Source inspection correction
The V21 candidate branch contains research/v21-candidate/v21-source.patch (114,883 bytes) and README. The README explicitly instructs applying the patch to the V20 source archive with SHA-256 b9182557936872bd1784eae0bf49f7a0a80c9bf59a4b674eefeceaba19430698. The patch was successfully fetched as text and inspected. It confirms V21's contact tab is a research-only synthetic benchmark and the existing native DEX is reused unchanged in the release build notes.

The full V20/V21 source ZIP assets are publicly listed with exact sizes and GitHub SHA-256 asset digests. However, the binary archive could not be transferred into this execution container: the GitHub connector returns UTF-8 text only, and container download rejected the release asset because the binary URL could not be opened by the web retrieval layer. Thus the source is available to download directly from the linked GitHub release, but its archive contents were not extracted or locally verified in this run. Do not say the source archive is absent. APK internals and physical Android installation were not inspected.

## Re-executed B031 numerical verification
Executed the exact standard-library algorithm in 031_refinement_axis_audit.py in the research Python runtime, using the code fetched from GitHub. It is a dimensionless 1-D drainage surrogate compared against a 500-term analytical Fourier reference, not a tissue experiment.

Temporal sweep (n=40, end time 0.1):
- dt=0.002: RMSE 0.0018115799157998524
- dt=0.001: RMSE 0.0009829979911197097
- dt=0.0005: RMSE 0.0005690039150254649
- dt=0.00025: RMSE 0.0003636372618168694
- dt=0.000125: RMSE 0.00026269997817063425

Spatial sweep (dt=0.00025, end time 0.1):
- n=20: RMSE 0.0008553274125422303
- n=40: RMSE 0.0003636372618168694
- n=80: RMSE 0.00024590692238171826
- n=160: RMSE 0.00021768713089916094

Both strict monotonic-decrease assertions passed (5 temporal points, 4 spatial points). This reproduces B031's reported outputs. It is numerical verification only; no measured cartilage/tendon/muscle data were used, and it does not validate contact mechanics.

## Release body boundary
V21 release notes state all 16 synthetic contact configurations fail the continuous-gap acceptance gate, despite nodal checks; this remains a known open contact issue. No biological/clinical or independent exercise-animation validation is claimed.

## Acquisition blocker and next action
The Mendeley V2 cartilage record remains CC BY 4.0, but the API path needs OAuth authorization; no credentials were supplied. The direct landing-page file download could not be acquired in this environment. The next empirical step remains acquiring the Mendeley raw CSVs (or another openly downloadable measured benchmark), preserving specimen pairing/order, and testing creep traces. V21 source archive can be downloaded from its public release URL outside this container; do not rebuild or overwrite production as part of this audit.

No APK, release, production asset, or exercise animation modified. No external people contacted; no money spent.
