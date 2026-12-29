# Archived patches for the Lille digest

[all.patch](../../catalogue/all.patch) covers 676 formats. It omits three superseded counts and 24 formats above 32. [quotients.patch](../../catalogue/quotients.patch) covers 141 schemes from the [quotient release](../quotients/results.csv). The earlier [projected_grids.patch](../../catalogue/projected_grids.patch) covers 39 results from the [606-format release](../projected_grids/results.csv). The [two_factor.patch](../../catalogue/two_factor.patch) covers the [five schemes based on 184 products](../two_factor/README.md). [blocks.patch](../../catalogue/blocks.patch) covers the earlier 434 changes. Each patch applies independently to the [16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). Exponents are 3 log(r) / log(mkn) rounded to six decimal places. Historical patches for individual groups correspond to earlier releases. These proposed changes are local to this repository.

From a checkout of the digest at the indicated commit use the following commands with the path to the downloaded patch.

```sh
git apply --check /path/to/quotients.patch
git apply /path/to/quotients.patch
git diff --check
git diff --stat
```
