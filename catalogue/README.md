# Proposed updates to the Lille matrix multiplication digest

The [Lille catalogue](https://fmm.univ-lille.fr/) links to [sedoglavic/fmm_digest](https://github.com/sedoglavic/fmm_digest) for its machine-readable rank table. Both patches target [the 16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). Each changes only the indicated ranks and exponents in `fmm_sota.json`. Neither changes the release metadata. The patches can be applied separately or in either order. The catalogue maintainer decides whether to incorporate the proposed bounds.

## Fifteen schemes from interpolation

[Download the 15-row patch](https://raw.githubusercontent.com/compxed/fmm-4x4x6/main/catalogue/interpolation.patch) · [Review the diff](interpolation.patch) · [Maple tensors](maple/) · [Coefficient table](../README.md#fifteen-schemes-from-interpolation)

The previous values in this table come from the GitHub digest. The [live index read on 28 December](../SOURCES.md#interpolation-schemes) already improved three of them by one. All 15 proposed bounds improve both sources. Each linked Maple file provides a complete list of triads, including the transposed output factor, followed by a check expression.

| Format and Maple file | Previous rank bound | Proposed bound | Updated exponent |
|---|---:|---:|---:|
| [⟨3,4,10⟩](maple/3x4x10_rank90_tensor.mpl) | 92 | 90 | 2.819729 |
| [⟨3,5,15⟩](maple/3x5x15_rank165_tensor.mpl) | 169 | 165 | 2.828204 |
| [⟨3,6,20⟩](maple/3x6x20_rank265_tensor.mpl) | 268 | 265 | 2.843849 |
| [⟨3,6,21⟩](maple/3x6x21_rank273_tensor.mpl) | 280 | 273 | 2.835504 |
| [⟨3,7,25⟩](maple/3x7x25_rank390_tensor.mpl) | 392 | 390 | 2.857624 |
| [⟨3,7,26⟩](maple/3x7x26_rank401_tensor.mpl) | 407 | 401 | 2.853081 |
| [⟨3,7,27⟩](maple/3x7x27_rank411_tensor.mpl) | 423 | 411 | 2.847753 |
| [⟨3,7,28⟩](maple/3x7x28_rank420_tensor.mpl) | 438 | 420 | 2.841703 |
| [⟨3,8,31⟩](maple/3x8x31_rank552_tensor.mpl) | 554 | 552 | 2.864568 |
| [⟨3,8,32⟩](maple/3x8x32_rank566_tensor.mpl) | 573 | 566 | 2.862189 |
| [⟨4,5,32⟩](maple/4x5x32_rank463_tensor.mpl) | 466 | 463 | 2.849690 |
| [⟨6,6,6⟩](maple/6x6x6_rank151_tensor.mpl) | 153 | 151 | 2.800197 |
| [⟨6,10,10⟩](maple/6x10x10_rank395_tensor.mpl) | 406 | 395 | 2.803948 |
| [⟨6,15,15⟩](maple/6x15x15_rank855_tensor.mpl) | 859 | 855 | 2.809892 |
| [⟨10,10,20⟩](maple/10x10x20_rank1220_tensor.mpl) | 1246 | 1220 | 2.804906 |

## Three earlier schemes from the triangle construction

[Download the 3-row patch](https://raw.githubusercontent.com/compxed/fmm-4x4x6/main/catalogue/fmm_digest.patch) · [Review the diff](fmm_digest.patch) · [Full coefficient files](../schemes/)

| Format | Previous rank bound | Proposed bound | Updated exponent |
|---|---:|---:|---:|
| [⟨4,4,6⟩](../schemes/4x4x6_72.txt) | 73 | 72 | 2.810916 |
| [⟨4,4,16⟩](../schemes/4x4x16_187.txt) | 188 | 187 | 2.830085 |
| [⟨4,4,26⟩](../schemes/4x4x26_302.txt) | 303 | 302 | 2.840686 |

For format ⟨m,k,n⟩ and proposed bound r, the exponent in both tables is `3 log(r) / log(mkn)` rounded to six decimal places.

## Verify the mathematical claims

From the repository root, run the [independent verifier](../verify.py) with Python 3.10 or later. No patch, Maple installation or external libraries are required.

```sh
python3 verify.py catalogue/maple/*.mpl
python3 verify.py --interpolation
python3 verify.py
```

The first command checks 9,360,599 equations from 15 Maple files. The second verifies all three encodings of those schemes. The last checks all 51 files in the repository, covering 18 formats. See the [interpolation proof](../INTERPOLATION.md) and [triangle construction](../CONSTRUCTION.md).

## Apply and inspect a patch

Start in the same repository root. Select `catalogue/interpolation.patch` for the 15 rows or `catalogue/fmm_digest.patch` for the earlier three rows. These commands create a separate temporary checkout of the digest at the tested revision.

```sh
patch_file="$PWD/catalogue/interpolation.patch"
work=$(mktemp -d)
git clone https://github.com/sedoglavic/fmm_digest.git "$work/fmm_digest"
cd "$work/fmm_digest"
git switch --detach 292ac448da19ffbcaa4df8a9a425dc78834e2d5a
git apply --check "$patch_file" && git apply "$patch_file"
git diff --check
git diff --stat
git diff -- fmm_sota.json
```

The interpolation patch gives 15 insertions and 15 deletions in one file. The earlier patch gives three of each. Compare the changed ranks and exponents with the corresponding table. For a newer digest, check the current bounds first and retain any stronger results already present.

To undo the local changes, run the following in the same shell and digest directory.

```sh
git apply --reverse --check "$patch_file" && git apply --reverse "$patch_file"
git diff --exit-code
```
