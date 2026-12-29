# Exact matrix multiplication schemes for 76 formats

This repository gives complete coefficients and an [independent verifier](verify.py) for 76 bilinear matrix multiplication schemes. Each scheme preserves the order of the two inputs, so it also works on matrix blocks. The format ⟨m,k,n⟩ means multiplying an m × k matrix by a k × n matrix. Counts include products of input forms and exclude additions and scalar multiplications by constants.

[MMC index](matmulcatalog-index.json) · [JSON and text files](schemes/) · [Maple tensors and Lille patches](catalogue/) · [Verification](#verification) · [Sources](SOURCES.md)

**29 December 2026.** The [two node grids](NODE_GRIDS.md) give **360 products for ⟨4,5,25⟩** and **614 for ⟨4,6,36⟩**. Five more bounds follow by splitting columns. All seven work over ℤ[1/30]. Run `python3 verify.py --nodes` to check the 21 files or `python3 construction/nodes.py` to reconstruct them from the nodes and five small schemes.

## Two node grids and five column sums

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨4,5,25⟩ | 365 | 365 | 365 | **360** | 180 + 120 + 50 + 10 | [JSON](schemes/4x5x25_m360_Q.json) · [TXT](schemes/4x5x25_360.txt) · [Maple](catalogue/maple/4x5x25_rank360_tensor.mpl) |
| ⟨4,5,27⟩ | 395 | 395 | 395 | **392** | 360 + 32 | [JSON](schemes/4x5x27_m392_Q.json) · [TXT](schemes/4x5x27_392.txt) · [Maple](catalogue/maple/4x5x27_rank392_tensor.mpl) |
| ⟨4,5,28⟩ | 409 | 409 | 409 | **407** | 360 + 47 | [JSON](schemes/4x5x28_m407_Q.json) · [TXT](schemes/4x5x28_407.txt) · [Maple](catalogue/maple/4x5x28_rank407_tensor.mpl) |
| ⟨4,5,29⟩ | 424 | 423 | 423 | **421** | 360 + 61 | [JSON](schemes/4x5x29_m421_Q.json) · [TXT](schemes/4x5x29_421.txt) · [Maple](catalogue/maple/4x5x29_rank421_tensor.mpl) |
| ⟨4,5,30⟩ | 438 | 437 | 437 | **436** | 360 + 76 | [JSON](schemes/4x5x30_m436_Q.json) · [TXT](schemes/4x5x30_436.txt) · [Maple](catalogue/maple/4x5x30_rank436_tensor.mpl) |
| ⟨4,5,31⟩ | 452 | 451 | 451 | **450** | 360 + 90 | [JSON](schemes/4x5x31_m450_Q.json) · [TXT](schemes/4x5x31_450.txt) · [Maple](catalogue/maple/4x5x31_rank450_tensor.mpl) |
| ⟨4,6,36⟩ | outside | outside | 620 (2 × 310) | **614** | 294 + 210 + 90 + 20 | [JSON](schemes/4x6x36_m614_Q.json) · [TXT](schemes/4x6x36_614.txt) · [Maple](catalogue/maple/4x6x36_rank614_tensor.mpl) |

For ⟨4,6,36⟩, both comparison tables stop at dimension 32. The 620-product benchmark combines [two copies of ⟨4,6,18⟩](SOURCES.md#node-grids-and-column-sums). For ⟨4,5,32⟩ the [463-product restriction](#interpolation) remains better than 360 + 104. See [the five auxiliary schemes](SOURCES.md#node-grids-and-column-sums) and [the six proposed Lille updates](catalogue/nodes.patch).

The Lille and MMC columns use the [Lille website](https://fmm.univ-lille.fr/) read on 29 December 2026 and [MMC](https://github.com/solven-eu/matmulcatalog/tree/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog) filtered to verified exact noncommutative schemes over ℚ. These values are upper bounds. The comparisons do not establish priority or optimality. See [the precise selection and dates](SOURCES.md#comparison-snapshots).

Struck-through counts mark schemes superseded by [Andrew Perminov on 29 December](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/CHANGELOG.md). The lower count next to each format links to his coefficients. The JSON, TXT and Maple links still point to our original coefficients.

## The 82-product grid and five derived bounds

The grid pairs four interpolation nodes with one another. Each of the 16 pairs contributes three products. Another 24 block products and 10 mixed products complete the identity. Five schemes work over ℤ[1/6]. The coefficients for ⟨3,9,28⟩ also require 5 to be invertible. See [the derivation and denominators](GRID.md) and [the source schemes](SOURCES.md#the-82-product-grid-and-its-consequences).

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨3,4,9⟩ | 83 | 83 | 83 | **82** | 48 + 24 + 10 | [JSON](schemes/3x4x9_m82_Q.json) · [TXT](schemes/3x4x9_82.txt) · [Maple](catalogue/maple/3x4x9_rank82_tensor.mpl) |
| ⟨3,9,28⟩ | 560 | 560 | 556 | **555** | 82 + (4 × 40 + 273 + 40) | [JSON](schemes/3x9x28_m555_Q.json) · [TXT](schemes/3x9x28_555.txt) · [Maple](catalogue/maple/3x9x28_rank555_tensor.mpl) |
| ⟨4,9,23⟩ | 575 | 569 | 563 | **562** | 82 + 480 | [JSON](schemes/4x9x23_m562_Q.json) · [TXT](schemes/4x9x23_562.txt) · [Maple](catalogue/maple/4x9x23_rank562_tensor.mpl) |
| ⟨9,24,27⟩ | 3320 | 3318 | 3318 | **3280** | 82 × 40 | [JSON](schemes/9x24x27_m3280_Q.json) · [TXT](schemes/9x24x27_3280.txt) · [Maple](catalogue/maple/9x24x27_rank3280_tensor.mpl) |
| ⟨9,26,27⟩ | 3683 | 3643 | 3643 | **3640** | 3280 + 147 + 213 | [JSON](schemes/9x26x27_m3640_Q.json) · [TXT](schemes/9x26x27_3640.txt) · [Maple](catalogue/maple/9x26x27_rank3640_tensor.mpl) |
| ⟨12,18,27⟩ | 3320 | 3318 | 3318 | **3280** | 82 × 40 | [JSON](schemes/12x18x27_m3280_Q.json) · [TXT](schemes/12x18x27_3280.txt) · [Maple](catalogue/maple/12x18x27_rank3280_tensor.mpl) |

**Before** includes bounds obtainable from earlier schemes by splitting a dimension, taking tensor products or reducing dimensions. For ⟨3,9,28⟩, 83 + 473 gives 556. For ⟨4,9,23⟩, 83 + 480 gives 563. Replacing 83 by 82 saves one product in each. For ⟨9,26,27⟩ the 360-product block comes from two schemes by [Aviv Orly](SOURCES.md#the-82-product-grid-and-its-consequences).

## Two improved bounds

The [63-format release](https://github.com/compxed/fmm-4x4x6/tree/f0d25a1973b94a02bfe33f10b7bf646207bc1a19) added [15 formats](#fifteen-additional-formats) and improved two of the [earlier 48](https://github.com/compxed/fmm-4x4x6/tree/5ae3458153f9d9330105cb0b271511e0b532f2b0). Run `python3 verify.py --restrictions` to check those 17 schemes.

| Format | Lille | MMC | Here | Change from the previous release | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,8,31⟩ | 554 | 553 | **548** | 550 → 548 by [column split](CYCLIC.md#three-sums), 298 + 250 | [JSON](schemes/3x8x31_m548_Q.json) · [TXT](schemes/3x8x31_548.txt) · [Maple](catalogue/maple/3x8x31_rank548_tensor.mpl) |
| ⟨11,11,23⟩ | 1708 | 1707 | **1700** | 1701 → 1700 by [five restrictions](CYCLIC.md#structured-restrictions) of ⟨12,12,26⟩ | [JSON](schemes/11x11x23_m1700_ZT.json) · [TXT](schemes/11x11x23_1700.txt) · [Maple](catalogue/maple/11x11x23_rank1700_tensor.mpl) |

For **⟨3,8,31⟩** the first 17 columns use the 298-product scheme below. The last 14 use [Aviv Orly’s 250-product scheme](SOURCES.md#auxiliary-schemes). The sum has least common denominator 64 and works over ℤ[1/2].

For **⟨11,11,23⟩**, the successive counts are 2171 → 2132 → 1966 → 1835 → 1704 → 1700. Its coefficients are all −1, 0 or 1.

## Fifteen additional formats

All 15 use only −1, 0 and 1 and work over any associative ring. Starting with the cyclic parent, each letter reduces a dimension by one. The letters `a`, `b` and `c` refer to the first, second and third dimensions, respectively. See [the restriction maps and merging rule](CYCLIC.md#structured-restrictions) or [the exact steps](construction/restrictions.py).

| Format | Lille | MMC | Here | Parent / steps | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,8,17⟩ | 304 | 303 | **298** | ⟨4,9,20⟩ / abccc | [JSON](schemes/3x8x17_m298_ZT.json) · [TXT](schemes/3x8x17_298.txt) · [Maple](catalogue/maple/3x8x17_rank298_tensor.mpl) |
| ⟨3,10,23⟩ | 512 | 512 | **501** | ⟨3,11,24⟩ / bc | [JSON](schemes/3x10x23_m501_ZT.json) · [TXT](schemes/3x10x23_501.txt) · [Maple](catalogue/maple/3x10x23_rank501_tensor.mpl) |
| ⟨3,14,31⟩ | 967 | 966 | **925** | ⟨3,15,32⟩ / bc | [JSON](schemes/3x14x31_m925_ZT.json) · [TXT](schemes/3x14x31_925.txt) · [Maple](catalogue/maple/3x14x31_rank925_tensor.mpl) |
| ⟨4,8,19⟩ | 430 | 430 | **426** | ⟨4,9,20⟩ / bc | [JSON](schemes/4x8x19_m426_ZT.json) · [TXT](schemes/4x8x19_426.txt) · [Maple](catalogue/maple/4x8x19_rank426_tensor.mpl) |
| ⟨4,10,21⟩ | 579 | 579 | **573** | ⟨5,11,24⟩ / bcacc | [JSON](schemes/4x10x21_m573_ZT.json) · [TXT](schemes/4x10x21_573.txt) · [Maple](catalogue/maple/4x10x21_rank573_tensor.mpl) |
| ⟨5,6,13⟩<br>**Superseded**<br>[**270** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/5x6x13_m270_ZT.json) | 278 | 278 | ~~274~~ | ⟨6,6,14⟩ / ac | [JSON](schemes/5x6x13_m274_ZT.json) · [TXT](schemes/5x6x13_274.txt) · [Maple](catalogue/maple/5x6x13_rank274_tensor.mpl) |
| ⟨5,10,23⟩ | 787 | 780 | **763** | ⟨5,11,24⟩ / bc | [JSON](schemes/5x10x23_m763_ZT.json) · [TXT](schemes/5x10x23_763.txt) · [Maple](catalogue/maple/5x10x23_rank763_tensor.mpl) |
| ⟨5,12,25⟩ | 996 | 989 | **976** | ⟨6,13,28⟩ / abccc | [JSON](schemes/5x12x25_m976_ZT.json) · [TXT](schemes/5x12x25_976.txt) · [Maple](catalogue/maple/5x12x25_rank976_tensor.mpl) |
| ⟨5,13,26⟩ | 1134 | 1130 | **1122** | ⟨6,13,28⟩ / acc | [JSON](schemes/5x13x26_m1122_ZT.json) · [TXT](schemes/5x13x26_1122.txt) · [Maple](catalogue/maple/5x13x26_rank1122_tensor.mpl) |
| ⟨6,7,15⟩<br>**Superseded**<br>[**420** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/6x7x15_m420_ZT.json) | 430 | 429 | ~~425~~ | ⟨7,7,16⟩ / ac | [JSON](schemes/6x7x15_m425_ZT.json) · [TXT](schemes/6x7x15_425.txt) · [Maple](catalogue/maple/6x7x15_rank425_tensor.mpl) |
| ⟨7,8,17⟩ | 635 | 636 | **622** | ⟨8,8,18⟩ / ac | [JSON](schemes/7x8x17_m622_ZT.json) · [TXT](schemes/7x8x17_622.txt) · [Maple](catalogue/maple/7x8x17_rank622_tensor.mpl) |
| ⟨7,14,31⟩ | 1958 | 1901 | **1881** | ⟨7,15,32⟩ / bc | [JSON](schemes/7x14x31_m1881_ZT.json) · [TXT](schemes/7x14x31_1881.txt) · [Maple](catalogue/maple/7x14x31_rank1881_tensor.mpl) |
| ⟨9,10,21⟩ | 1184 | 1181 | **1178** | ⟨10,10,22⟩ / ac | [JSON](schemes/9x10x21_m1178_ZT.json) · [TXT](schemes/9x10x21_1178.txt) · [Maple](catalogue/maple/9x10x21_rank1178_tensor.mpl) |
| ⟨10,11,23⟩ | 1575 | 1566 | **1549** | ⟨11,11,24⟩ / ac | [JSON](schemes/10x11x23_m1549_ZT.json) · [TXT](schemes/10x11x23_1549.txt) · [Maple](catalogue/maple/10x11x23_rank1549_tensor.mpl) |
| ⟨13,14,29⟩ | 3181 | 3149 | **3106** | ⟨14,14,30⟩ / ac | [JSON](schemes/13x14x29_m3106_ZT.json) · [TXT](schemes/13x14x29_3106.txt) · [Maple](catalogue/maple/13x14x29_rank3106_tensor.mpl) |

## Seven larger cyclic schemes

These [cyclic constructions](CYCLIC.md) use only −1, 0 and 1 and work over any associative ring. For each row, N = m + 1, M = k + 1 and K = lcm(N,M). The last dimension is 2K and the product count is K(NM − 2).

| Format | Products | (N,M,K) | Coefficients |
|---|---:|---|---|
| ⟨3,6,56⟩ | **728** | (4,7,28) | [JSON](schemes/3x6x56_m728_ZT.json) · [TXT](schemes/3x6x56_728.txt) · [Maple](catalogue/maple/3x6x56_rank728_tensor.mpl) |
| ⟨4,5,60⟩ | **840** | (5,6,30) | [JSON](schemes/4x5x60_m840_ZT.json) · [TXT](schemes/4x5x60_840.txt) · [Maple](catalogue/maple/4x5x60_rank840_tensor.mpl) |
| ⟨4,6,70⟩ | **1155** | (5,7,35) | [JSON](schemes/4x6x70_m1155_ZT.json) · [TXT](schemes/4x6x70_1155.txt) · [Maple](catalogue/maple/4x6x70_rank1155_tensor.mpl) |
| ⟨4,7,80⟩ | **1520** | (5,8,40) | [JSON](schemes/4x7x80_m1520_ZT.json) · [TXT](schemes/4x7x80_1520.txt) · [Maple](catalogue/maple/4x7x80_rank1520_tensor.mpl) |
| ⟨5,6,84⟩ | **1680** | (6,7,42) | [JSON](schemes/5x6x84_m1680_ZT.json) · [TXT](schemes/5x6x84_1680.txt) · [Maple](catalogue/maple/5x6x84_rank1680_tensor.mpl) |
| ⟨5,7,48⟩ | **1104** | (6,8,24) | [JSON](schemes/5x7x48_m1104_ZT.json) · [TXT](schemes/5x7x48_1104.txt) · [Maple](catalogue/maple/5x7x48_rank1104_tensor.mpl) |
| ⟨6,7,112⟩ | **3024** | (7,8,56) | [JSON](schemes/6x7x112_m3024_ZT.json) · [TXT](schemes/6x7x112_3024.txt) · [Maple](catalogue/maple/6x7x112_rank3024_tensor.mpl) |

All seven formats exceed the dimension limit of 32 in the Lille digest and the main MMC tables used here. The [comparison notes](SOURCES.md#seven-larger-formats) give the search scope and explicit benchmarks. These exact upper bounds carry no claim of priority or optimality.

## Two earlier column sums

These [column sums](CYCLIC.md#three-sums) improve on the [earlier interpolation schemes](https://github.com/compxed/fmm-4x4x6/tree/a5a114fffe1da04ad22b81cd571095a23bf9050e). They use the 240-product scheme for ⟨3,7,16⟩ and [published building blocks](SOURCES.md#auxiliary-schemes). The 381-product scheme is ternary. The 397-product scheme has least common denominator 8 and works over ℤ[1/2].

| Format | Lille | MMC | Earlier here | Now | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨3,7,25⟩ | 391 | 391 | 390 | **381** | 240 + 141 | [JSON](schemes/3x7x25_m381_ZT.json) · [TXT](schemes/3x7x25_381.txt) · [Maple](catalogue/maple/3x7x25_rank381_tensor.mpl) |
| ⟨3,7,26⟩ | 406 | 406 | 401 | **397** | 240 + (40 + 54) + 63 | [JSON](schemes/3x7x26_m397_Q.json) · [TXT](schemes/3x7x26_397.txt) · [Maple](catalogue/maple/3x7x26_rank397_tensor.mpl) |

## Cyclic schemes

For each listed triple (N,M,K), K is divisible by N and M. The [construction](CYCLIC.md) uses K cuts, each with NM − 2 products, for ⟨N−1,M−1,2K⟩. All 17 schemes in this table have coefficients in {−1,0,1} and work over any associative ring.

| Format | Lille | MMC | Here | (N,M,K) | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,5,24⟩ | 268 | 268 | **264** | (4,6,12) | [JSON](schemes/3x5x24_m264_ZT.json) · [TXT](schemes/3x5x24_264.txt) · [Maple](catalogue/maple/3x5x24_rank264_tensor.mpl) |
| ⟨3,7,16⟩ | 251 | 250 | **240** | (4,8,8) | [JSON](schemes/3x7x16_m240_ZT.json) · [TXT](schemes/3x7x16_240.txt) · [Maple](catalogue/maple/3x7x16_rank240_tensor.mpl) |
| ⟨3,11,24⟩ | 588 | 588 | **552** | (4,12,12) | [JSON](schemes/3x11x24_m552_ZT.json) · [TXT](schemes/3x11x24_552.txt) · [Maple](catalogue/maple/3x11x24_rank552_tensor.mpl) |
| ⟨3,15,32⟩ | 1068 | 1053 | **992** | (4,16,16) | [JSON](schemes/3x15x32_m992_ZT.json) · [TXT](schemes/3x15x32_992.txt) · [Maple](catalogue/maple/3x15x32_rank992_tensor.mpl) |
| ⟨4,9,20⟩ | 500 | 494 | **480** | (5,10,10) | [JSON](schemes/4x9x20_m480_ZT.json) · [TXT](schemes/4x9x20_480.txt) · [Maple](catalogue/maple/4x9x20_rank480_tensor.mpl) |
| ⟨4,14,30⟩ | 1114 | 1102 | **1095** | (5,15,15) | [JSON](schemes/4x14x30_m1095_ZT.json) · [TXT](schemes/4x14x30_1095.txt) · [Maple](catalogue/maple/4x14x30_rank1095_tensor.mpl) |
| ⟨5,11,24⟩ | 891 | 860 | **840** | (6,12,12) | [JSON](schemes/5x11x24_m840_ZT.json) · [TXT](schemes/5x11x24_840.txt) · [Maple](catalogue/maple/5x11x24_rank840_tensor.mpl) |
| ⟨6,6,14⟩ | 336 | 336 | **329** | (7,7,7) | [JSON](schemes/6x6x14_m329_ZT.json) · [TXT](schemes/6x6x14_329.txt) · [Maple](catalogue/maple/6x6x14_rank329_tensor.mpl) |
| ⟨6,13,28⟩ | 1379 | 1364 | **1344** | (7,14,14) | [JSON](schemes/6x13x28_m1344_ZT.json) · [TXT](schemes/6x13x28_1344.txt) · [Maple](catalogue/maple/6x13x28_rank1344_tensor.mpl) |
| ⟨7,7,16⟩ | 537 | 535 | **496** | (8,8,8) | [JSON](schemes/7x7x16_m496_ZT.json) · [TXT](schemes/7x7x16_496.txt) · [Maple](catalogue/maple/7x7x16_rank496_tensor.mpl) |
| ⟨7,15,32⟩ | 2110 | 2061 | **2016** | (8,16,16) | [JSON](schemes/7x15x32_m2016_ZT.json) · [TXT](schemes/7x15x32_2016.txt) · [Maple](catalogue/maple/7x15x32_rank2016_tensor.mpl) |
| ⟨8,8,18⟩ | 728 | 728 | **711** | (9,9,9) | [JSON](schemes/8x8x18_m711_ZT.json) · [TXT](schemes/8x8x18_711.txt) · [Maple](catalogue/maple/8x8x18_rank711_tensor.mpl) |
| ⟨9,9,20⟩ | 1028 | 1002 | **980** | (10,10,10) | [JSON](schemes/9x9x20_m980_ZT.json) · [TXT](schemes/9x9x20_980.txt) · [Maple](catalogue/maple/9x9x20_rank980_tensor.mpl) |
| ⟨10,10,22⟩ | 1365 | 1349 | **1309** | (11,11,11) | [JSON](schemes/10x10x22_m1309_ZT.json) · [TXT](schemes/10x10x22_1309.txt) · [Maple](catalogue/maple/10x10x22_rank1309_tensor.mpl) |
| ⟨11,11,24⟩ | 1748 | 1740 | **1704** | (12,12,12) | [JSON](schemes/11x11x24_m1704_ZT.json) · [TXT](schemes/11x11x24_1704.txt) · [Maple](catalogue/maple/11x11x24_rank1704_tensor.mpl) |
| ⟨13,13,28⟩ | 2874 | 2838 | **2716** | (14,14,14) | [JSON](schemes/13x13x28_m2716_ZT.json) · [TXT](schemes/13x13x28_2716.txt) · [Maple](catalogue/maple/13x13x28_rank2716_tensor.mpl) |
| ⟨14,14,30⟩ | 3418 | 3414 | **3345** | (15,15,15) | [JSON](schemes/14x14x30_m3345_ZT.json) · [TXT](schemes/14x14x30_3345.txt) · [Maple](catalogue/maple/14x14x30_rank3345_tensor.mpl) |

## Column restrictions

Remove the first column of B and the matching column of the output. In each listed case exactly three terms vanish. The remaining coefficients still belong to {−1,0,1}.

| Format | Lille | MMC | Here | Parent | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,11,23⟩ | 565 | 563 | **549** | ⟨3,11,24⟩, 552 products | [JSON](schemes/3x11x23_m549_ZT.json) · [TXT](schemes/3x11x23_549.txt) · [Maple](catalogue/maple/3x11x23_rank549_tensor.mpl) |
| ⟨3,15,31⟩ | 1035 | 1029 | **989** | ⟨3,15,32⟩, 992 products | [JSON](schemes/3x15x31_m989_ZT.json) · [TXT](schemes/3x15x31_989.txt) · [Maple](catalogue/maple/3x15x31_rank989_tensor.mpl) |
| ⟨5,11,23⟩ | 864 | 851 | **837** | ⟨5,11,24⟩, 840 products | [JSON](schemes/5x11x23_m837_ZT.json) · [TXT](schemes/5x11x23_837.txt) · [Maple](catalogue/maple/5x11x23_rank837_tensor.mpl) |
| ⟨7,7,15⟩<br>**Superseded**<br>[**483** by Perminov](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/schemes/results/ZT/7x7x15_m483_ZT.json) | 507 | 503 | ~~493~~ | ⟨7,7,16⟩, 496 products | [JSON](schemes/7x7x15_m493_ZT.json) · [TXT](schemes/7x7x15_493.txt) · [Maple](catalogue/maple/7x7x15_rank493_tensor.mpl) |
| ⟨13,13,27⟩ | 2782 | 2748 | **2713** | ⟨13,13,28⟩, 2716 products | [JSON](schemes/13x13x27_m2713_ZT.json) · [TXT](schemes/13x13x27_2713.txt) · [Maple](catalogue/maple/13x13x27_rank2713_tensor.mpl) |

## Interpolation

Eight schemes follow directly from the [interpolation identity](INTERPOLATION.md). Four restrict a larger parent. The construction column gives the type (r,s,t) or parent and number of columns removed. Each row works over any associative ring with identity in which the listed primes are invertible.

| Format | Lille | MMC | Products here | Construction | Invert | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨3,4,10⟩ | 92 | 92 | **90** | (1,2,3) | 2, 3 | [JSON](schemes/3x4x10_m90_Q.json) · [TXT](schemes/3x4x10_90.txt) · [Maple](catalogue/maple/3x4x10_rank90_tensor.mpl) |
| ⟨3,5,15⟩ | 169 | 169 | **165** | (1,2,4) | 2, 3, 5 | [JSON](schemes/3x5x15_m165_Q.json) · [TXT](schemes/3x5x15_165.txt) · [Maple](catalogue/maple/3x5x15_rank165_tensor.mpl) |
| ⟨3,6,20⟩ | 268 | 268 | **265** | ⟨3,6,21⟩ − 1 col. | 2, 3, 5 | [JSON](schemes/3x6x20_m265_Q.json) · [TXT](schemes/3x6x20_265.txt) · [Maple](catalogue/maple/3x6x20_rank265_tensor.mpl) |
| ⟨3,6,21⟩ | 280 | 280 | **273** | (1,2,5) | 2, 3, 5 | [JSON](schemes/3x6x21_m273_Q.json) · [TXT](schemes/3x6x21_273.txt) · [Maple](catalogue/maple/3x6x21_rank273_tensor.mpl) |
| ⟨3,7,27⟩ | 422 | 421 | **411** | ⟨3,7,28⟩ − 1 col. | 2, 3, 5, 7 | [JSON](schemes/3x7x27_m411_Q.json) · [TXT](schemes/3x7x27_411.txt) · [Maple](catalogue/maple/3x7x27_rank411_tensor.mpl) |
| ⟨3,7,28⟩ | 438 | 437 | **420** | (1,2,6) | 2, 3, 5, 7 | [JSON](schemes/3x7x28_m420_Q.json) · [TXT](schemes/3x7x28_420.txt) · [Maple](catalogue/maple/3x7x28_rank420_tensor.mpl) |
| ⟨3,8,32⟩ | 573 | 570 | **566** | ⟨3,8,36⟩ − 4 col. | 2, 3, 5, 7 | [JSON](schemes/3x8x32_m566_Q.json) · [TXT](schemes/3x8x32_566.txt) · [Maple](catalogue/maple/3x8x32_rank566_tensor.mpl) |
| ⟨4,5,32⟩ | 466 | 466 | **463** | ⟨4,5,35⟩ − 3 col. | 2, 3, 5 | [JSON](schemes/4x5x32_m463_Q.json) · [TXT](schemes/4x5x32_463.txt) · [Maple](catalogue/maple/4x5x32_rank463_tensor.mpl) |
| ⟨6,6,6⟩ | 153 | 153 | **151** | (2,2,2) | 2, 3 | [JSON](schemes/6x6x6_m151_Q.json) · [TXT](schemes/6x6x6_151.txt) · [Maple](catalogue/maple/6x6x6_rank151_tensor.mpl) |
| ⟨6,10,10⟩ | 406 | 406 | **395** | (2,2,3) | 2, 3, 5 | [JSON](schemes/6x10x10_m395_Q.json) · [TXT](schemes/6x10x10_395.txt) · [Maple](catalogue/maple/6x10x10_rank395_tensor.mpl) |
| ⟨6,15,15⟩ | 859 | 859 | **855** | (2,2,4) | 2, 3, 5 | [JSON](schemes/6x15x15_m855_Q.json) · [TXT](schemes/6x15x15_855.txt) · [Maple](catalogue/maple/6x15x15_rank855_tensor.mpl) |
| ⟨10,10,20⟩ | 1246 | 1246 | **1220** | (2,3,3) | 2, 3, 5 | [JSON](schemes/10x10x20_m1220_Q.json) · [TXT](schemes/10x10x20_1220.txt) · [Maple](catalogue/maple/10x10x20_rank1220_tensor.mpl) |

For **⟨6,6,6⟩**, the three levels have 90 + 60 + 1 = **151** products. The file uses the projective nodes ∞, 0, 1, −1, 2 and 1/2. The largest individual denominator is 108. The **least common denominator is 216**. For example, the coefficient of product 94 in C[3,2] is −1/8, using one-based indices. The supplied scheme works over ℤ[1/6]. Choosing six distinct projective points in the [general construction](INTERPOLATION.md) gives the same upper bound over any field with at least five elements.

## Triangle construction

The ⟨4,4,6⟩ scheme uses 48 triangle products and 12 correction blocks of two products each. The two larger schemes append one or two copies of [Perminov's 115-product scheme](SOURCES.md#auxiliary-schemes) for ⟨4,4,10⟩. All three work over ℤ[1/2]. See [the construction and proof](CONSTRUCTION.md).

| Format | Lille | MMC | Here | Products | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨4,4,6⟩ | 73 | 73 | **72** | 48 + 12 × 2 | [JSON](schemes/4x4x6_m72_Q.json) · [TXT](schemes/4x4x6_72.txt) · [Maple](catalogue/maple/4x4x6_rank72_tensor.mpl) |
| ⟨4,4,16⟩ | 188 | 188 | **187** | 72 + 115 | [JSON](schemes/4x4x16_m187_Q.json) · [TXT](schemes/4x4x16_187.txt) · [Maple](catalogue/maple/4x4x16_rank187_tensor.mpl) |
| ⟨4,4,26⟩ | 303 | 303 | **302** | 72 + 115 + 115 | [JSON](schemes/4x4x26_m302_Q.json) · [TXT](schemes/4x4x26_302.txt) · [Maple](catalogue/maple/4x4x26_rank302_tensor.mpl) |

## Verification

Run the following commands at the repository root with Python 3.10 or later. Verification uses only the standard library and needs no network access.

```sh
python3 verify.py --nodes
python3 verify.py --grid
python3 verify.py --restrictions
python3 verify.py --large
python3 verify.py schemes/*.json
python3 verify.py
python3 verify.py --seeds
python3 -m unittest discover -s tests -v
sha256sum --check SHA256SUMS
```

| Selection | Files | Exact coefficient checks |
|---|---:|---:|
| Two node grids and five column sums in all encodings (`--nodes`) | 21 | 8,047,488 |
| Grid and five derived bounds in all encodings (`--grid`) | 18 | 327,631,068 |
| Structured restrictions and the 548-product sum in all encodings (`--restrictions`) | 51 | 199,965,867 |
| Seven larger cyclic formats in all encodings (`--large`) | 21 | 124,789,440 |
| All MMC JSON files | 76 | 353,828,649 |
| Cyclic schemes, cuts and sums in all encodings (`--cyclic`) | 144 | 700,364,001 |
| Interpolation schemes in all encodings (`--interpolation`) | 36 | 24,699,966 |
| All 76 schemes in TXT, MMC JSON and Maple | 228 | 1,061,485,947 |
| All 228 files plus thirteen auxiliary TXT files (`--seeds`) | 241 | 1,061,833,468 |

For each basis matrix A = Eᵢⱼ, [verify.py](verify.py) checks that the induced map from B to C copies row j of B into row i of C and zeros the other rows. It clears denominators and compares every coefficient using arbitrary-precision integers. It imports no generator code and takes expected dimensions, product counts and denominators independently of the files and index. It parses Maple matrices as data. The tests also cross-check the encodings, exercise noncommuting blocks and reject corrupted inputs.

To verify a single scheme, pass its file path.

```sh
python3 verify.py schemes/4x6x36_m614_Q.json
python3 verify.py schemes/3x4x9_m82_Q.json
python3 verify.py schemes/11x11x23_1700.txt
python3 verify.py catalogue/maple/6x6x14_rank329_tensor.mpl
```

## Reproduction

The following commands compare the generated coefficients with the published files byte for byte. The first five support `--out DIR` to recreate the directory structure elsewhere. The triangle generator writes its nine files directly into the specified output directory and by default reads the base text file for ⟨4,4,6⟩.

```sh
python3 construction/nodes.py
python3 construction/grid.py
python3 construction/cyclic.py
python3 construction/restrictions.py
python3 construction/interpolation.py
python3 construction/build.py
```

The following optional commands require SymPy (tested with 1.14.0). Run without Python's `-O` flag.

```sh
python3 construction/build.py --from-signs
python3 construction/tangent_446.py
```

The first command reconstructs the base family from its sign matrices and block weights, verifies the identity symbolically for an invertible parameter, specializes to t = 1 and compares all nine files. The second certifies the tangent-space dimension at t = 1 in characteristic zero. See the [triangle construction and proof](CONSTRUCTION.md).

## Coefficient conventions

Each product adds the following contribution to a result initialized to zero.

$$
C_{i\ell} \mathrel{+}= W_{i\ell}
\left(\sum_{a,b} U_{ab} A_{ab}\right)
\left(\sum_{c,d} V_{cd} B_{cd}\right).
$$

[MMC JSON](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/PUBLISHING_SCHEMES.md) uses dense rows. The index lists 46 ternary schemes (`ZT`) and 30 rational schemes (`Q`). The key `n` holds the dimension triple and `m` holds the number of products. Arrays `u`, `v` and `w` each contain one full row per product. Integers are JSON integers. Other rationals are strings such as `"-1/8"`. The offsets below start at zero.

| Factor | Shape | MMC JSON | Text |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` (column-major) | `i*n+l` (row-major) |

Text files have no header. Each line contains U, V and W concatenated in that order, all row-major, with whitespace-separated integers or fractions and no omitted zeroes. The [Lille files](catalogue/maple/) contain Maple triads with matrices U, V and the transpose of W. Each scheme also applies to permutations of the three dimensions by the symmetries of the matrix multiplication tensor.

## Credits and scope

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions here. [Smirnov's 2023 algorithm](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication) uses 73 products for ⟨4,4,6⟩. The 48-product square algorithm studied by [Dumas, Pernet and Sedoglavic](https://arxiv.org/abs/2506.13242) motivated the triangle construction. See [sources and notices](SOURCES.md) for comparison data, the auxiliary schemes and applicable notices.
