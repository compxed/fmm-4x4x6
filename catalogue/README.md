# Proposed Lille catalogue updates

[All 76 Maple tensors](maple/) · [Coefficient tables](../README.md) · [Verification](../README.md#verification)

The [seven larger cyclic formats](../README.md#seven-larger-cyclic-schemes) and [⟨4,6,36⟩](maple/4x6x36_rank614_tensor.mpl) have Maple files here. These eight formats exceed the dimension limit of 32. The patches cover the 68 formats that have existing entries.

The patches update rank bounds and exponents in the [16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). Each patch applies to that original snapshot. Use [all.patch](all.patch) for the full set, or select a smaller patch to review a single group.

| Patch | Formats |
|---|---:|
| [All bounds in the digest range](all.patch) | 68 |
| [360-product grid and five column sums](nodes.patch) | 6 |
| [82-product grid and five derived bounds](grid.patch) | 6 |
| [Structured restrictions and the 548-product sum](restrictions.patch) | 17 |
| [Cyclic schemes, single-column restrictions and two sums](cyclic.patch) | 24 |
| [Interpolation schemes and restrictions](interpolation.patch) | 12 |
| [Triangle construction and its two sums](fmm_digest.patch) | 3 |

The digest and the [Lille website](https://fmm.univ-lille.fr/) differed in [five of these formats](../SOURCES.md#comparison-snapshots) on 29 December 2026. Below, the reference column uses the digest. The main README uses the website. Each proposed value improves both. The exponent is `3 log(r) / log(mkn)`, rounded to six decimal places, for product count r and dimensions m, k, n.

For the 29 December grids use [nodes.patch](nodes.patch) on its own. Struck-through counts and their exponents describe the historical patches. The lower count in each marked row links to the stronger scheme from [Perminov’s 29 December update](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/CHANGELOG.md).

## Coefficients and digest values

Each Maple file contains U, V and the transpose of W in each triad, followed by a check expression. The independent Python verifier parses them as data and checks the exact coefficient identities without installing Maple.

| Format and Maple file | Digest | In patch | Patch exponent |
|---|---:|---:|---:|
| [⟨3,4,9⟩](maple/3x4x9_rank82_tensor.mpl) | 83 | **82** | 2.823534 |
| [⟨3,4,10⟩](maple/3x4x10_rank90_tensor.mpl) | 92 | **90** | 2.819729 |
| [⟨3,5,15⟩](maple/3x5x15_rank165_tensor.mpl) | 169 | **165** | 2.828204 |
| [⟨3,5,24⟩](maple/3x5x24_rank264_tensor.mpl) | 268 | **264** | 2.841922 |
| [⟨3,6,20⟩](maple/3x6x20_rank265_tensor.mpl) | 268 | **265** | 2.843849 |
| [⟨3,6,21⟩](maple/3x6x21_rank273_tensor.mpl) | 280 | **273** | 2.835504 |
| [⟨3,7,16⟩](maple/3x7x16_rank240_tensor.mpl) | 251 | **240** | 2.826475 |
| [⟨3,7,25⟩](maple/3x7x25_rank381_tensor.mpl) | 392 | **381** | 2.846442 |
| [⟨3,7,26⟩](maple/3x7x26_rank397_tensor.mpl) | 407 | **397** | 2.848309 |
| [⟨3,7,27⟩](maple/3x7x27_rank411_tensor.mpl) | 423 | **411** | 2.847753 |
| [⟨3,7,28⟩](maple/3x7x28_rank420_tensor.mpl) | 438 | **420** | 2.841703 |
| [⟨3,8,17⟩](maple/3x8x17_rank298_tensor.mpl) | 304 | **298** | 2.843208 |
| [⟨3,8,31⟩](maple/3x8x31_rank548_tensor.mpl) | 554 | **548** | 2.861269 |
| [⟨3,8,32⟩](maple/3x8x32_rank566_tensor.mpl) | 573 | **566** | 2.862189 |
| [⟨3,9,28⟩](maple/3x9x28_rank555_tensor.mpl) | 560 | **555** | 2.860107 |
| [⟨3,10,23⟩](maple/3x10x23_rank501_tensor.mpl) | 512 | **501** | 2.853097 |
| [⟨3,11,23⟩](maple/3x11x23_rank549_tensor.mpl) | 567 | **549** | 2.853482 |
| [⟨3,11,24⟩](maple/3x11x24_rank552_tensor.mpl) | 588 | **552** | 2.837736 |
| [⟨3,14,31⟩](maple/3x14x31_rank925_tensor.mpl) | 967 | **925** | 2.856994 |
| [⟨3,15,31⟩](maple/3x15x31_rank989_tensor.mpl) | 1035 | **989** | 2.857490 |
| [⟨3,15,32⟩](maple/3x15x32_rank992_tensor.mpl) | 1068 | **992** | 2.846264 |
| [⟨4,4,6⟩](maple/4x4x6_rank72_tensor.mpl) | 73 | **72** | 2.810916 |
| [⟨4,4,16⟩](maple/4x4x16_rank187_tensor.mpl) | 188 | **187** | 2.830085 |
| [⟨4,4,26⟩](maple/4x4x26_rank302_tensor.mpl) | 303 | **302** | 2.840686 |
| [⟨4,5,25⟩](maple/4x5x25_rank360_tensor.mpl) | 365 | **360** | 2.841420 |
| [⟨4,5,27⟩](maple/4x5x27_rank392_tensor.mpl) | 395 | **392** | 2.847268 |
| [⟨4,5,28⟩](maple/4x5x28_rank407_tensor.mpl) | 409 | **407** | 2.848707 |
| [⟨4,5,29⟩](maple/4x5x29_rank421_tensor.mpl) | 424 | **421** | 2.848942 |
| [⟨4,5,30⟩](maple/4x5x30_rank436_tensor.mpl) | 438 | **436** | 2.850262 |
| [⟨4,5,31⟩](maple/4x5x31_rank450_tensor.mpl) | 452 | **450** | 2.850473 |
| [⟨4,5,32⟩](maple/4x5x32_rank463_tensor.mpl) | 466 | **463** | 2.849690 |
| [⟨4,8,19⟩](maple/4x8x19_rank426_tensor.mpl) | 430 | **426** | 2.833514 |
| [⟨4,9,20⟩](maple/4x9x20_rank480_tensor.mpl) | 500 | **480** | 2.815116 |
| [⟨4,9,23⟩](maple/4x9x23_rank562_tensor.mpl) | 575 | **562** | 2.826978 |
| [⟨4,10,21⟩](maple/4x10x21_rank573_tensor.mpl) | 579 | **573** | 2.829574 |
| [⟨4,14,30⟩](maple/4x14x30_rank1095_tensor.mpl) | 1114 | **1095** | 2.827091 |
| [⟨5,6,13⟩](maple/5x6x13_rank274_tensor.mpl)<br>**Superseded**<br>[**270** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/5x6x13_m270_ZT.json) | 278 | ~~274~~ | 2.822489 |
| [⟨5,10,23⟩](maple/5x10x23_rank763_tensor.mpl) | 787 | **763** | 2.825360 |
| [⟨5,11,23⟩](maple/5x11x23_rank837_tensor.mpl) | 864 | **837** | 2.826538 |
| [⟨5,11,24⟩](maple/5x11x24_rank840_tensor.mpl) | 891 | **840** | 2.811290 |
| [⟨5,12,25⟩](maple/5x12x25_rank976_tensor.mpl) | 996 | **976** | 2.823706 |
| [⟨5,13,26⟩](maple/5x13x26_rank1122_tensor.mpl) | 1134 | **1122** | 2.834665 |
| [⟨6,6,6⟩](maple/6x6x6_rank151_tensor.mpl) | 153 | **151** | 2.800197 |
| [⟨6,6,14⟩](maple/6x6x14_rank329_tensor.mpl) | 336 | **329** | 2.794369 |
| [⟨6,7,15⟩](maple/6x7x15_rank425_tensor.mpl)<br>**Superseded**<br>[**420** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/6x7x15_m420_ZT.json) | 430 | ~~425~~ | 2.816794 |
| [⟨6,10,10⟩](maple/6x10x10_rank395_tensor.mpl) | 406 | **395** | 2.803948 |
| [⟨6,13,28⟩](maple/6x13x28_rank1344_tensor.mpl) | 1379 | **1344** | 2.810568 |
| [⟨6,15,15⟩](maple/6x15x15_rank855_tensor.mpl) | 859 | **855** | 2.809892 |
| [⟨7,7,15⟩](maple/7x7x15_rank493_tensor.mpl)<br>**Superseded**<br>[**483** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/7x7x15_m483_ZT.json) | 507 | ~~493~~ | 2.818469 |
| [⟨7,7,16⟩](maple/7x7x16_rank496_tensor.mpl) | 537 | **496** | 2.793905 |
| [⟨7,8,17⟩](maple/7x8x17_rank622_tensor.mpl) | 635 | **622** | 2.813828 |
| [⟨7,14,31⟩](maple/7x14x31_rank1881_tensor.mpl) | 1958 | **1881** | 2.820651 |
| [⟨7,15,32⟩](maple/7x15x32_rank2016_tensor.mpl) | 2110 | **2016** | 2.811264 |
| [⟨8,8,18⟩](maple/8x8x18_rank711_tensor.mpl) | 728 | **711** | 2.794624 |
| [⟨9,9,20⟩](maple/9x9x20_rank980_tensor.mpl) | 1028 | **980** | 2.795961 |
| [⟨9,10,21⟩](maple/9x10x21_rank1178_tensor.mpl) | 1184 | **1178** | 2.812008 |
| [⟨9,24,27⟩](maple/9x24x27_rank3280_tensor.mpl) | 3320 | **3280** | 2.800885 |
| [⟨9,26,27⟩](maple/9x26x27_rank3640_tensor.mpl) | 3683 | **3640** | 2.810967 |
| [⟨10,10,20⟩](maple/10x10x20_rank1220_tensor.mpl) | 1246 | **1220** | 2.804906 |
| [⟨10,10,22⟩](maple/10x10x22_rank1309_tensor.mpl) | 1365 | **1309** | 2.797617 |
| [⟨10,11,23⟩](maple/10x11x23_rank1549_tensor.mpl) | 1575 | **1549** | 2.812170 |
| [⟨11,11,23⟩](maple/11x11x23_rank1700_tensor.mpl) | 1708 | **1700** | 2.813561 |
| [⟨11,11,24⟩](maple/11x11x24_rank1704_tensor.mpl) | 1748 | **1704** | 2.799428 |
| [⟨12,18,27⟩](maple/12x18x27_rank3280_tensor.mpl) | 3320 | **3280** | 2.800885 |
| [⟨13,13,27⟩](maple/13x13x27_rank2713_tensor.mpl) | 2790 | **2713** | 2.814880 |
| [⟨13,13,28⟩](maple/13x13x28_rank2716_tensor.mpl) | 2874 | **2716** | 2.803174 |
| [⟨13,14,29⟩](maple/13x14x29_rank3106_tensor.mpl) | 3181 | **3106** | 2.814423 |
| [⟨14,14,30⟩](maple/14x14x30_rank3345_tensor.mpl) | 3418 | **3345** | 2.805023 |

## Verify and inspect the update

From the repository root, verify the Maple files with Python 3.10+ and the standard library.

```sh
python3 verify.py catalogue/maple/*.mpl
```

To inspect the combined update in a temporary checkout of the digest, run the following commands at the same repository root.

```sh
patch_file="$PWD/catalogue/all.patch"
work=$(mktemp -d)
git clone https://github.com/sedoglavic/fmm_digest.git "$work/fmm_digest"
cd "$work/fmm_digest"
git switch --detach 292ac448da19ffbcaa4df8a9a425dc78834e2d5a
git apply --check "$patch_file" && git apply "$patch_file"
git diff --check
git diff --stat
git diff -- fmm_sota.json
```

The combined patch makes 68 insertions and 68 deletions in one file and leaves the release metadata unchanged. For newer snapshots, retain any stronger bounds already present. To undo the change in the temporary checkout, run `git apply --reverse "$patch_file"`.
