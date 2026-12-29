# Proposed Lille catalogue updates

[All 194 Maple tensors](maple/) · [Coefficient tables](../README.md) · [Verification](../README.md#verification)

The [seven larger cyclic formats](../README.md#seven-larger-cyclic-schemes) and [⟨4,6,36⟩](maple/4x6x36_rank614_tensor.mpl) have Maple files here. These eight formats exceed the dimension limit of 32. The patches cover the 186 formats that have existing entries.

The patches update rank bounds and exponents in the [16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). Each patch applies to that original snapshot. Use [all.patch](all.patch) for the full set, or select a smaller patch to review a single group.

| Patch | Formats |
|---|---:|
| [All bounds in the digest range](all.patch) | 186 |
| [Four block sums](block_sums.patch) | 4 |
| [Grouped products and three sums](grouped.patch) | 36 |
| [360-product grid and five column sums](nodes.patch) | 6 |
| [Shortened blocks and three sums](shortened.patch) | 21 |
| [80-product grid and 62 derived bounds](grid.patch) | 63 |
| [Structured restrictions and the 548-product sum](restrictions.patch) | 17 |
| [Cyclic schemes, single-column restrictions and two sums](cyclic.patch) | 24 |
| [Interpolation schemes and restrictions](interpolation.patch) | 12 |
| [Triangle construction and its two sums](fmm_digest.patch) | 3 |

The digest and the [Lille website](https://fmm.univ-lille.fr/) differed in [eight of these formats](../SOURCES.md#comparison-snapshots) on 29 December 2026. Below, the reference column uses the digest. The main README uses the website. Each proposed value improves both. The exponent is `3 log(r) / log(mkn)`, rounded to six decimal places, for product count r and dimensions m, k, n.

Use [block_sums.patch](block_sums.patch) for the [four block sums](block_sums.csv). For ⟨3,11,25⟩ the patch starts from 615 in the digest. The website lists 613. The scheme uses 585 products. For the 36 grouped results, see [grouped.patch](grouped.patch) and the [comparison file](grouped.csv). The [previous 21 changes](shortened.patch) include [three revisions](shortened.csv) from 3200 products. The remaining 63 grid schemes have their own [patch](grid.patch) and [comparison file](grid.csv). For the earlier ⟨4,5,25⟩ family use [nodes.patch](nodes.patch). Struck-through counts and their exponents describe the historical patches. The lower counts link to the [three improved schemes in FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/commit/91f7a3312282ef0bb24837ebad02420166f21bb6).

## Coefficients and digest values

Each Maple file contains U, V and the transpose of W in each triad, followed by a check expression. The independent Python verifier parses them as data and checks the exact coefficient identities without installing Maple.

| Format and Maple file | Digest | In patch | Patch exponent |
|---|---:|---:|---:|
| [⟨3,4,9⟩](maple/3x4x9_rank80_tensor.mpl) | 83 | **80** | 2.807713 |
| [⟨3,4,10⟩](maple/3x4x10_rank90_tensor.mpl) | 92 | **90** | 2.819729 |
| [⟨3,4,11⟩](maple/3x4x11_rank100_tensor.mpl) | 101 | **100** | 2.829423 |
| [⟨3,4,15⟩](maple/3x4x15_rank134_tensor.mpl) | 136 | **134** | 2.829509 |
| [⟨3,4,16⟩](maple/3x4x16_rank143_tensor.mpl) | 146 | **143** | 2.831868 |
| [⟨3,4,19⟩](maple/3x4x19_rank170_tensor.mpl) | 171 | **170** | 2.837800 |
| [⟨3,4,21⟩](maple/3x4x21_rank188_tensor.mpl) | 189 | **188** | 2.841039 |
| [⟨3,4,22⟩](maple/3x4x22_rank197_tensor.mpl) | 199 | **197** | 2.842496 |
| [⟨3,4,23⟩](maple/3x4x23_rank206_tensor.mpl) | 209 | **206** | 2.843859 |
| [⟨3,5,15⟩](maple/3x5x15_rank165_tensor.mpl) | 169 | **165** | 2.828204 |
| [⟨3,5,24⟩](maple/3x5x24_rank264_tensor.mpl) | 268 | **264** | 2.841922 |
| [⟨3,6,20⟩](maple/3x6x20_rank265_tensor.mpl) | 268 | **265** | 2.843849 |
| [⟨3,6,21⟩](maple/3x6x21_rank273_tensor.mpl) | 280 | **273** | 2.835504 |
| [⟨3,7,16⟩](maple/3x7x16_rank240_tensor.mpl) | 251 | **240** | 2.826475 |
| [⟨3,7,25⟩](maple/3x7x25_rank381_tensor.mpl) | 392 | **381** | 2.846442 |
| [⟨3,7,26⟩](maple/3x7x26_rank397_tensor.mpl) | 407 | **397** | 2.848309 |
| [⟨3,7,27⟩](maple/3x7x27_rank411_tensor.mpl) | 423 | **411** | 2.847753 |
| [⟨3,7,28⟩](maple/3x7x28_rank420_tensor.mpl) | 438 | **420** | 2.841703 |
| [⟨3,8,9⟩](maple/3x8x9_rank160_tensor.mpl) | 162 | **160** | 2.832508 |
| [⟨3,8,17⟩](maple/3x8x17_rank298_tensor.mpl) | 304 | **298** | 2.843208 |
| [⟨3,8,26⟩](maple/3x8x26_rank458_tensor.mpl) | 466 | **458** | 2.855839 |
| [⟨3,8,31⟩](maple/3x8x31_rank548_tensor.mpl) | 554 | **548** | 2.861269 |
| [⟨3,8,32⟩](maple/3x8x32_rank566_tensor.mpl) | 573 | **566** | 2.862189 |
| [⟨3,9,9⟩](maple/3x9x9_rank182_tensor.mpl) | 183 | **182** | 2.842135 |
| [⟨3,9,11⟩](maple/3x9x11_rank221_tensor.mpl) | 222 | **221** | 2.844266 |
| [⟨3,9,15⟩](maple/3x9x15_rank299_tensor.mpl) | 302 | **299** | 2.848376 |
| [⟨3,9,19⟩](maple/3x9x19_rank379_tensor.mpl) | 381 | **379** | 2.854459 |
| [⟨3,9,28⟩](maple/3x9x28_rank553_tensor.mpl) | 560 | **553** | 2.858473 |
| [⟨3,9,32⟩](maple/3x9x32_rank633_tensor.mpl) | 640 | **633** | 2.861969 |
| [⟨3,10,16⟩](maple/3x10x16_rank349_tensor.mpl) | 355 | **349** | 2.845129 |
| [⟨3,10,21⟩](maple/3x10x21_rank461_tensor.mpl) | 468 | **461** | 2.854638 |
| [⟨3,10,23⟩](maple/3x10x23_rank501_tensor.mpl) | 512 | **501** | 2.853097 |
| [⟨3,10,25⟩](maple/3x10x25_rank549_tensor.mpl) | 555 | **549** | 2.858623 |
| [⟨3,11,16⟩](maple/3x11x16_rank383_tensor.mpl) | 394 | **383** | 2.846360 |
| [⟨3,11,19⟩](maple/3x11x19_rank459_tensor.mpl) | 467 | **459** | 2.854728 |
| [⟨3,11,22⟩](maple/3x11x22_rank531_tensor.mpl) | 542 | **531** | 2.857555 |
| [⟨3,11,23⟩](maple/3x11x23_rank549_tensor.mpl) | 567 | **549** | 2.853482 |
| [⟨3,11,24⟩](maple/3x11x24_rank552_tensor.mpl) | 588 | **552** | 2.837736 |
| [⟨3,11,25⟩](maple/3x11x25_rank585_tensor.mpl) | 615 | **585** | 2.846425 |
| [⟨3,11,28⟩](maple/3x11x28_rank652_tensor.mpl) | 688 | **652** | 2.846823 |
| [⟨3,14,15⟩](maple/3x14x15_rank464_tensor.mpl) | 469 | **464** | 2.857657 |
| [⟨3,14,31⟩](maple/3x14x31_rank925_tensor.mpl) | 967 | **925** | 2.856994 |
| [⟨3,15,23⟩](maple/3x15x23_rank755_tensor.mpl) | 769 | **755** | 2.863685 |
| [⟨3,15,28⟩](maple/3x15x28_rank900_tensor.mpl) | 934 | **900** | 2.858603 |
| [⟨3,15,31⟩](maple/3x15x31_rank989_tensor.mpl) | 1035 | **989** | 2.857490 |
| [⟨3,15,32⟩](maple/3x15x32_rank992_tensor.mpl) | 1068 | **992** | 2.846264 |
| [⟨3,16,18⟩](maple/3x16x18_rank623_tensor.mpl) | 640 | **623** | 2.854904 |
| [⟨3,16,25⟩](maple/3x16x25_rank863_tensor.mpl) | 889 | **863** | 2.860511 |
| [⟨3,16,28⟩](maple/3x16x28_rank959_tensor.mpl) | 995 | **959** | 2.859435 |
| [⟨3,18,19⟩](maple/3x18x19_rank743_tensor.mpl) | 760 | **743** | 2.860360 |
| [⟨3,18,20⟩](maple/3x18x20_rank783_tensor.mpl) | 800 | **783** | 2.861877 |
| [⟨3,18,22⟩](maple/3x18x22_rank863_tensor.mpl) | 880 | **863** | 2.864572 |
| [⟨3,18,23⟩](maple/3x18x23_rank898_tensor.mpl) | 920 | **898** | 2.863439 |
| [⟨3,18,28⟩](maple/3x18x28_rank1072_tensor.mpl) | 1120 | **1072** | 2.859077 |
| [⟨3,18,31⟩](maple/3x18x31_rank1192_tensor.mpl) | 1240 | **1192** | 2.862757 |
| [⟨3,19,26⟩](maple/3x19x26_rank1065_tensor.mpl) | 1098 | **1065** | 2.864233 |
| [⟨3,19,28⟩](maple/3x19x28_rank1146_tensor.mpl) | 1183 | **1146** | 2.865270 |
| [⟨3,20,21⟩](maple/3x20x21_rank908_tensor.mpl) | 934 | **908** | 2.862322 |
| [⟨3,21,25⟩](maple/3x21x25_rank1134_tensor.mpl) | 1158 | **1134** | 2.866135 |
| [⟨3,22,28⟩](maple/3x22x28_rank1301_tensor.mpl) | 1365 | **1301** | 2.860020 |
| [⟨3,23,28⟩](maple/3x23x28_rank1379_tensor.mpl) | 1419 | **1379** | 2.866303 |
| [⟨3,24,32⟩](maple/3x24x32_rank1625_tensor.mpl) | 1672 | **1625** | 2.864717 |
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
| [⟨4,7,9⟩](maple/4x7x9_rank184_tensor.mpl) | 185 | **184** | 2.829371 |
| [⟨4,7,17⟩](maple/4x7x17_rank345_tensor.mpl) | 346 | **345** | 2.843381 |
| [⟨4,8,19⟩](maple/4x8x19_rank426_tensor.mpl) | 430 | **426** | 2.833514 |
| [⟨4,9,20⟩](maple/4x9x20_rank480_tensor.mpl) | 500 | **480** | 2.815116 |
| [⟨4,9,23⟩](maple/4x9x23_rank560_tensor.mpl) | 575 | **560** | 2.825387 |
| [⟨4,9,27⟩](maple/4x9x27_rank664_tensor.mpl) | 673 | **664** | 2.833819 |
| [⟨4,10,21⟩](maple/4x10x21_rank573_tensor.mpl) | 579 | **573** | 2.829574 |
| [⟨4,14,30⟩](maple/4x14x30_rank1095_tensor.mpl) | 1114 | **1095** | 2.827091 |
| [⟨4,15,23⟩](maple/4x15x23_rank902_tensor.mpl) | 912 | **902** | 2.823554 |
| [⟨4,19,27⟩](maple/4x19x27_rank1318_tensor.mpl) | 1353 | **1318** | 2.825859 |
| [⟨4,21,27⟩](maple/4x21x27_rank1437_tensor.mpl) | 1440 | **1437** | 2.822818 |
| [⟨5,6,13⟩](maple/5x6x13_rank274_tensor.mpl)<br>**Superseded**<br>[**270** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | 278 | ~~274~~ | 2.822489 |
| [⟨5,10,23⟩](maple/5x10x23_rank763_tensor.mpl) | 787 | **763** | 2.825360 |
| [⟨5,11,23⟩](maple/5x11x23_rank837_tensor.mpl) | 864 | **837** | 2.826538 |
| [⟨5,11,24⟩](maple/5x11x24_rank840_tensor.mpl) | 891 | **840** | 2.811290 |
| [⟨5,12,25⟩](maple/5x12x25_rank976_tensor.mpl) | 996 | **976** | 2.823706 |
| [⟨5,13,26⟩](maple/5x13x26_rank1122_tensor.mpl) | 1134 | **1122** | 2.834665 |
| [⟨5,28,30⟩](maple/5x28x30_rank2660_tensor.mpl) | 2721 | **2660** | 2.835754 |
| [⟨6,6,6⟩](maple/6x6x6_rank151_tensor.mpl) | 153 | **151** | 2.800197 |
| [⟨6,6,14⟩](maple/6x6x14_rank329_tensor.mpl) | 336 | **329** | 2.794369 |
| [⟨6,7,15⟩](maple/6x7x15_rank425_tensor.mpl)<br>**Superseded**<br>[**420** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | 430 | ~~425~~ | 2.816794 |
| [⟨6,10,10⟩](maple/6x10x10_rank395_tensor.mpl) | 406 | **395** | 2.803948 |
| [⟨6,13,28⟩](maple/6x13x28_rank1344_tensor.mpl) | 1379 | **1344** | 2.810568 |
| [⟨6,15,15⟩](maple/6x15x15_rank855_tensor.mpl) | 859 | **855** | 2.809892 |
| [⟨7,7,15⟩](maple/7x7x15_rank493_tensor.mpl)<br>**Superseded**<br>[**483** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json) | 507 | ~~493~~ | 2.818469 |
| [⟨7,7,16⟩](maple/7x7x16_rank496_tensor.mpl) | 537 | **496** | 2.793905 |
| [⟨7,8,17⟩](maple/7x8x17_rank622_tensor.mpl) | 635 | **622** | 2.813828 |
| [⟨7,9,27⟩](maple/7x9x27_rank1098_tensor.mpl) | 1109 | **1098** | 2.823473 |
| [⟨7,12,27⟩](maple/7x12x27_rank1416_tensor.mpl) | 1434 | **1416** | 2.817102 |
| [⟨7,14,31⟩](maple/7x14x31_rank1881_tensor.mpl) | 1958 | **1881** | 2.820651 |
| [⟨7,15,32⟩](maple/7x15x32_rank2016_tensor.mpl) | 2110 | **2016** | 2.811264 |
| [⟨7,16,27⟩](maple/7x16x27_rank1888_tensor.mpl) | 1935 | **1888** | 2.823668 |
| [⟨7,27,27⟩](maple/7x27x27_rank3117_tensor.mpl) | 3123 | **3117** | 2.826781 |
| [⟨8,8,18⟩](maple/8x8x18_rank711_tensor.mpl) | 728 | **711** | 2.794624 |
| [⟨8,9,22⟩](maple/8x9x22_rank989_tensor.mpl) | 1005 | **989** | 2.808211 |
| [⟨8,9,23⟩](maple/8x9x23_rank1020_tensor.mpl) | 1052 | **1020** | 2.803862 |
| [⟨8,9,25⟩](maple/8x9x25_rank1110_tensor.mpl) | 1134 | **1110** | 2.806514 |
| [⟨8,9,27⟩](maple/8x9x27_rank1200_tensor.mpl) | 1224 | **1200** | 2.808877 |
| [⟨8,10,23⟩](maple/8x10x23_rank1163_tensor.mpl) | 1176 | **1163** | 2.816923 |
| [⟨8,11,27⟩](maple/8x11x27_rank1464_tensor.mpl) | 1476 | **1464** | 2.813109 |
| [⟨8,13,17⟩](maple/8x13x17_rank1122_tensor.mpl) | 1144 | **1122** | 2.817561 |
| [⟨8,13,18⟩](maple/8x13x18_rank1158_tensor.mpl) | 1195 | **1158** | 2.808761 |
| [⟨8,13,19⟩](maple/8x13x19_rank1251_tensor.mpl) | 1273 | **1251** | 2.819288 |
| [⟨8,13,20⟩](maple/8x13x20_rank1307_tensor.mpl) | 1330 | **1307** | 2.817555 |
| [⟨8,14,18⟩](maple/8x14x18_rank1254_tensor.mpl) | 1274 | **1254** | 2.812807 |
| [⟨8,14,23⟩](maple/8x14x23_rank1603_tensor.mpl) | 1626 | **1603** | 2.818808 |
| [⟨8,14,24⟩](maple/8x14x24_rank1645_tensor.mpl) | 1678 | **1645** | 2.813441 |
| [⟨8,14,28⟩](maple/8x14x28_rank1916_tensor.mpl) | 1946 | **1916** | 2.816398 |
| [⟨8,15,17⟩](maple/8x15x17_rank1275_tensor.mpl) | 1294 | **1275** | 2.814976 |
| [⟨8,15,19⟩](maple/8x15x19_rank1422_tensor.mpl) | 1434 | **1422** | 2.816820 |
| [⟨8,15,22⟩](maple/8x15x22_rank1622_tensor.mpl) | 1644 | **1622** | 2.814514 |
| [⟨8,15,23⟩](maple/8x15x23_rank1683_tensor.mpl) | 1713 | **1683** | 2.812702 |
| [⟨8,15,25⟩](maple/8x15x25_rank1815_tensor.mpl) | 1846 | **1815** | 2.811702 |
| [⟨8,16,17⟩](maple/8x16x17_rank1346_tensor.mpl) | 1358 | **1346** | 2.812491 |
| [⟨8,16,23⟩](maple/8x16x23_rank1802_tensor.mpl) | 1823 | **1802** | 2.815635 |
| [⟨8,16,27⟩](maple/8x16x27_rank2070_tensor.mpl) | 2072 | **2070** | 2.811277 |
| [⟨8,17,20⟩](maple/8x17x20_rank1664_tensor.mpl) | 1672 | **1664** | 2.813587 |
| [⟨8,17,21⟩](maple/8x17x21_rank1740_tensor.mpl) | 1769 | **1740** | 2.813174 |
| [⟨8,17,23⟩](maple/8x17x23_rank1915_tensor.mpl) | 1946 | **1915** | 2.817097 |
| [⟨8,17,27⟩](maple/8x17x27_rank2226_tensor.mpl) | 2277 | **2226** | 2.817069 |
| [⟨8,17,28⟩](maple/8x17x28_rank2295_tensor.mpl) | 2345 | **2295** | 2.815750 |
| [⟨8,18,22⟩](maple/8x18x22_rank1911_tensor.mpl) | 1925 | **1911** | 2.811878 |
| [⟨8,19,20⟩](maple/8x19x20_rank1847_tensor.mpl) | 1870 | **1847** | 2.813596 |
| [⟨8,19,32⟩](maple/8x19x32_rank2915_tensor.mpl) | 2958 | **2915** | 2.819076 |
| [⟨8,21,21⟩](maple/8x21x21_rank2130_tensor.mpl) | 2156 | **2130** | 2.814675 |
| [⟨8,21,28⟩](maple/8x21x28_rank2790_tensor.mpl) | 2823 | **2790** | 2.814678 |
| [⟨8,21,32⟩](maple/8x21x32_rank3165_tensor.mpl) | 3213 | **3165** | 2.814967 |
| [⟨8,24,27⟩](maple/8x24x27_rank3045_tensor.mpl) | 3074 | **3045** | 2.813379 |
| [⟨8,25,27⟩](maple/8x25x27_rank3201_tensor.mpl) | 3204 | **3201** | 2.817456 |
| [⟨9,9,20⟩](maple/9x9x20_rank980_tensor.mpl) | 1028 | **980** | 2.795961 |
| [⟨9,10,21⟩](maple/9x10x21_rank1178_tensor.mpl) | 1184 | **1178** | 2.812008 |
| [⟨9,11,27⟩](maple/9x11x27_rank1621_tensor.mpl) | 1672 | **1621** | 2.809849 |
| [⟨9,23,27⟩](maple/9x23x27_rank3172_tensor.mpl) | 3280 | **3172** | 2.803059 |
| [⟨9,24,25⟩](maple/9x24x25_rank3068_tensor.mpl) | 3120 | **3068** | 2.802643 |
| [⟨9,24,26⟩](maple/9x24x26_rank3140_tensor.mpl) | 3240 | **3140** | 2.797971 |
| [⟨9,24,27⟩](maple/9x24x27_rank3200_tensor.mpl) | 3320 | **3200** | 2.792342 |
| [⟨9,24,29⟩](maple/9x24x29_rank3520_tensor.mpl) | 3576 | **3520** | 2.802224 |
| [⟨9,25,26⟩](maple/9x25x26_rank3374_tensor.mpl) | 3449 | **3374** | 2.809662 |
| [⟨9,25,27⟩](maple/9x25x27_rank3443_tensor.mpl) | 3563 | **3443** | 2.804462 |
| [⟨9,26,26⟩](maple/9x26x26_rank3487_tensor.mpl) | 3581 | **3487** | 2.808357 |
| [⟨9,26,27⟩](maple/9x26x27_rank3560_tensor.mpl) | 3683 | **3560** | 2.803349 |
| [⟨9,26,32⟩](maple/9x26x32_rank4298_tensor.mpl) | 4352 | **4298** | 2.813312 |
| [⟨9,27,27⟩](maple/9x27x27_rank3736_tensor.mpl) | 3861 | **3736** | 2.807782 |
| [⟨9,27,29⟩](maple/9x27x29_rank4018_tensor.mpl) | 4053 | **4018** | 2.809776 |
| [⟨9,27,32⟩](maple/9x27x32_rank4400_tensor.mpl) | 4443 | **4400** | 2.809315 |
| [⟨10,10,20⟩](maple/10x10x20_rank1220_tensor.mpl) | 1246 | **1220** | 2.804906 |
| [⟨10,10,22⟩](maple/10x10x22_rank1309_tensor.mpl) | 1365 | **1309** | 2.797617 |
| [⟨10,11,23⟩](maple/10x11x23_rank1549_tensor.mpl) | 1575 | **1549** | 2.812170 |
| [⟨11,11,23⟩](maple/11x11x23_rank1700_tensor.mpl) | 1708 | **1700** | 2.813561 |
| [⟨11,11,24⟩](maple/11x11x24_rank1704_tensor.mpl) | 1748 | **1704** | 2.799428 |
| [⟨11,18,27⟩](maple/11x18x27_rank3130_tensor.mpl) | 3183 | **3130** | 2.812916 |
| [⟨12,17,27⟩](maple/12x17x27_rank3144_tensor.mpl) | 3219 | **3144** | 2.804722 |
| [⟨12,18,25⟩](maple/12x18x25_rank3068_tensor.mpl) | 3101 | **3068** | 2.802643 |
| [⟨12,18,26⟩](maple/12x18x26_rank3140_tensor.mpl) | 3228 | **3140** | 2.797971 |
| [⟨12,18,27⟩](maple/12x18x27_rank3200_tensor.mpl) | 3320 | **3200** | 2.792342 |
| [⟨12,18,29⟩](maple/12x18x29_rank3515_tensor.mpl) | 3588 | **3515** | 2.801736 |
| [⟨12,20,27⟩](maple/12x20x27_rank3668_tensor.mpl) | 3740 | **3668** | 2.805478 |
| [⟨13,13,27⟩](maple/13x13x27_rank2713_tensor.mpl) | 2790 | **2713** | 2.814880 |
| [⟨13,13,28⟩](maple/13x13x28_rank2716_tensor.mpl) | 2874 | **2716** | 2.803174 |
| [⟨13,14,29⟩](maple/13x14x29_rank3106_tensor.mpl) | 3181 | **3106** | 2.814423 |
| [⟨13,14,32⟩](maple/13x14x32_rank3403_tensor.mpl) | 3519 | **3403** | 2.814067 |
| [⟨14,14,30⟩](maple/14x14x30_rank3345_tensor.mpl) | 3418 | **3345** | 2.805023 |
| [⟨14,14,31⟩](maple/14x14x31_rank3463_tensor.mpl) | 3575 | **3463** | 2.806403 |
| [⟨14,18,27⟩](maple/14x18x27_rank3884_tensor.mpl) | 3960 | **3884** | 2.809418 |
| [⟨16,17,24⟩](maple/16x17x24_rank3731_tensor.mpl) | 3750 | **3731** | 2.808937 |
| [⟨16,18,20⟩](maple/16x18x20_rank3294_tensor.mpl) | 3328 | **3294** | 2.806379 |
| [⟨16,18,26⟩](maple/16x18x26_rank4230_tensor.mpl) | 4305 | **4230** | 2.807949 |
| [⟨16,18,27⟩](maple/16x18x27_rank4320_tensor.mpl) | 4420 | **4320** | 2.803170 |
| [⟨16,21,27⟩](maple/16x21x27_rank5040_tensor.mpl) | 5205 | **5040** | 2.806500 |
| [⟨16,24,29⟩](maple/16x24x29_rank6078_tensor.mpl) | 6145 | **6078** | 2.805051 |
| [⟨16,27,27⟩](maple/16x27x27_rank6400_tensor.mpl) | 6450 | **6400** | 2.807713 |
| [⟨19,20,28⟩](maple/19x20x28_rank5761_tensor.mpl) | 5834 | **5761** | 2.801504 |
| [⟨21,21,28⟩](maple/21x21x28_rank6592_tensor.mpl) | 6685 | **6592** | 2.800142 |
| [⟨21,27,27⟩](maple/21x27x27_rank8248_tensor.mpl) | 8316 | **8248** | 2.807454 |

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

The combined patch makes 186 insertions and 186 deletions in one file and leaves the release metadata unchanged. For newer snapshots, retain any stronger bounds already present. To undo the change in the temporary checkout, run `git apply --reverse "$patch_file"`.
