# B114 — Fresh release and research-state verification

Date: 2026-12-13 (Asia/Kolkata). Research-only; no production changes.

## Prior-state inspected
Read the full research ledger through B113 and retrieved the complete B113 report from `research/biomechanics-validation`. B113's TimTrack finding is a source/implementation discovery only: no dataset bytes, algorithm execution or numerical validation. Earlier ledger entries also contain the historical B001–B003 experiments and the B050–B058 stability investigations; these were not repeated.

## Fresh official release verification
Queried the official GitHub Releases API. The newest returned release is `v21.0.0-research`, published 2026-12-05, marked prerelease. The next is `v20.0.0-development`, published 2026-12-04, also prerelease. V20 remains the requested development baseline.

V21 release description states it was built from checksum-verified V20 source and retains 3,676 V20 asset files. Its 16 synthetic finite-element contact configurations all fail the continuous-gap acceptance gate. JavaScript regression and mobile-size Chromium WebGL smoke tests passed; physical Android installation/migration remains pending. This is synthetic solver/contact evidence only, not biological contact validation.

V21 release asset metadata:
- Source ZIP: 220,406,092 bytes; GitHub asset digest SHA-256 `ac14ce57b79226381400512c9eedce4802d9970f33620151fa02b3670c3208e1`.
- APK: 233,802,584 bytes; GitHub asset digest SHA-256 `a204ec28d43517f1b09465cb3f17d39e6b27364ac6aabc4e1bf5a716c6306147`.
These are GitHub-reported asset digests, not locally recomputed. Direct source-archive access through the available web/container retrieval path failed before bytes were obtained; no extraction or local build. V20 source archive metadata is also present in the release collection, but not acquired.

## New verified result / limitation
The latest release state is now freshly confirmed rather than inherited from B113. It confirms the known 16/16 synthetic continuous-gap failures and gives an exact official source-archive asset path and server digest. It does not unblock local source execution: the 220 MB binary could not be fetched in this environment. No new numerical experiment, tissue dataset acquisition, animation review or APK build occurred.

## Next gate
If source retrieval becomes available, acquire the V21 source ZIP, recompute SHA-256 against the GitHub asset digest, inspect its benchmark implementation and map all 16 failed configurations to their source cases. Keep V20 as baseline and all experiments on this research branch. Do not modify production or publish exercise guidance based on these synthetic results.

No production files, APK or animations changed. No external people were contacted and no money was spent.
