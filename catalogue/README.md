# Proposed update to the Lille matrix multiplication digest

[Download the patch](https://raw.githubusercontent.com/compxed/fmm-4x4x6/main/catalogue/fmm_digest.patch) · [Review the diff](fmm_digest.patch) · [Full coefficient files](../schemes/)

The [Lille catalogue](https://fmm.univ-lille.fr/) links to [sedoglavic/fmm_digest](https://github.com/sedoglavic/fmm_digest) for its machine-readable rank table. This patch targets [the 16 December 2026 snapshot](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). Applying it changes only the local copy of `fmm_sota.json`. The catalogue maintainer decides whether to incorporate the proposed bounds.

| Format | Previous rank bound | Proposed bound | Updated exponent |
|---|---:|---:|---:|
| [⟨4,4,6⟩](../schemes/4x4x6_72.txt) | 73 | 72 | 2.810916 |
| [⟨4,4,16⟩](../schemes/4x4x16_187.txt) | 188 | 187 | 2.830085 |
| [⟨4,4,26⟩](../schemes/4x4x26_302.txt) | 303 | 302 | 2.840686 |
| [⟨4,6,20⟩](../schemes/4x6x20_348.txt) | 349 | 348 | 2.843734 |
| [⟨4,16,29⟩](../schemes/4x16x29_1211.txt) | 1,212 | 1,211 | 2.829803 |

For each format ⟨m,k,n⟩ and proposed bound r, the exponent is `3 log(r) / log(mkn)`, rounded to six decimal places. All other rows and release metadata are unchanged.

## Verify the mathematical claims

From the root of [compxed/fmm-4x4x6](https://github.com/compxed/fmm-4x4x6), run the [independent verifier](../verify.py) with Python 3.10 or later. This step is independent of the patch and uses only the standard library.

```sh
python3 verify.py
```

Expect five passing files and 3,922,944 exact equations. The [construction](../CONSTRUCTION.md) explains the 72-product scheme and the four derived bounds over ℤ[1/2].

## Apply and inspect the patch

Start in the same repository root. These commands create a separate temporary checkout of the digest at the tested revision. The check runs before any edits.

```sh
patch_file="$PWD/catalogue/fmm_digest.patch"
work=$(mktemp -d)
git clone https://github.com/sedoglavic/fmm_digest.git "$work/fmm_digest"
cd "$work/fmm_digest"
git switch --detach 292ac448da19ffbcaa4df8a9a425dc78834e2d5a
git apply --check "$patch_file" && git apply "$patch_file"
git diff --check
git diff --stat
git diff -- fmm_sota.json
```

Expect one changed file, five insertions and five deletions. Compare the changed ranks and exponents to the table above. For a newer digest, check the current bounds first and retain any stronger results already present.

To undo the local changes, run the following in the same shell and digest directory.

```sh
git apply --reverse --check "$patch_file" && git apply --reverse "$patch_file"
git diff --exit-code
```
