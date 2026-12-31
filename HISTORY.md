# Earlier construction tables

[All formats](catalogue/README.md) · [Current schemes by construction](catalogue/by_method.md) · [Verification](README.md#verification)

These tables document the 194-format release. Links marked **Current file** lead to the selected coefficients for that format. Construction notes and verification commands refer to the original files. The 187- and 302-product schemes remain available for rings in which only 2 is invertible.

## Four block sums

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨3,10,16⟩<br>[Current file](schemes/rebuilt/3x10x16_m349_Q.json.gz) | **349** | 240 + 29 + 2 × 40 | [JSON](schemes/3x10x16_m349_Q.json) · [TXT](schemes/3x10x16_349.txt) · [Maple](catalogue/maple/3x10x16_rank349_tensor.mpl) |
| ⟨3,10,25⟩<br>[Current file](schemes/rebuilt/3x10x25_m542_ZT.json.gz) | **549** | 200 + 349 | [JSON](schemes/3x10x25_m549_Q.json) · [TXT](schemes/3x10x25_549.txt) · [Maple](catalogue/maple/3x10x25_rank549_tensor.mpl) |
| ⟨3,11,25⟩<br>[Current file](schemes/rebuilt/3x11x25_m585_ZT.json.gz) | **585** | 552 + 33 | [JSON](schemes/3x11x25_m585_ZT.json) · [TXT](schemes/3x11x25_585.txt) · [Maple](catalogue/maple/3x11x25_rank585_tensor.mpl) |
| ⟨3,21,25⟩<br>[Current file](schemes/rebuilt/3x21x25_m1127_ZT.json.gz) | **1134** | 549 + 585 | [JSON](schemes/3x21x25_m1134_Q.json) · [TXT](schemes/3x21x25_1134.txt) · [Maple](catalogue/maple/3x21x25_rank1134_tensor.mpl) |

For **349**, split the inner dimension into 7 + 3. The first part uses [240 products](schemes/3x7x16_240.txt). The second splits 16 columns into 4 + 6 + 6 and uses 29 + 40 + 40 products. For **549**, use [Aviv Orly’s 200-product scheme](SOURCES.md#four-block-sums) with its last two axes exchanged for the first 9 columns and the 349-product scheme for the remaining 16.

For **585**, append one column to the [552-product scheme](schemes/3x11x24_552.txt). The extra column costs 3 × 11 products. For **1134**, split the inner dimension into 10 + 11 and add the outputs of the 549- and 585-product schemes.

The 585-product scheme uses only 0 and ±1. The other three work over ℤ[1/2]. Run `python3 verify.py --block-sums` to check all 12 coefficient files independently. Run `python3 construction/block_sums.py` to reproduce them from the input schemes.

[Results CSV](catalogue/block_sums.csv) · [Construction](construction/block_sums.py) · [Input sources](SOURCES.md#four-block-sums)

## Grouped products and three sums

The [190-format release](https://github.com/compxed/fmm-4x4x6/tree/241ad0a2dfcf6585c78b1e6fa1a383149b2c1b0b) added 36 formats. The largest decreases are 20 products each for ⟨8,13,17⟩ (1142 to **1122**) and ⟨8,13,18⟩ (1178 to **1158**). Seven of the 36 schemes have integer coefficients. All 36 are exact over ℚ.

[36 results as CSV](catalogue/grouped.csv) · [Construction](GROUPED.md) · [Block lengths](construction/grouped_plan.json) · [Verify these 36 schemes](GROUPED.md#verification)

The [75-product scheme for ⟨3,4,8⟩](construction/seeds/3x4x8_75_ZT.txt) gives 15 pairs and 15 triples of proportional factors. Each group multiplies two smaller matrices sized to its active rows and columns. For ⟨8,16,23⟩, eleven groups use the [73-product scheme](construction/seeds/3x4x8_73.txt) inside the 75-product construction.

The first 33 rows use this grouping directly. The last three append another product along the dimension of length eight. The [CSV](catalogue/grouped.csv) gives the arithmetic and denominator for each row. Here Z marks integer coefficients and Q marks schemes with fractions.

| Format | Products | Class | Coefficients |
|---|---:|:---:|---|
| ⟨8,9,22⟩ | **989** | Q | [JSON](schemes/8x9x22_m989_Q.json) · [TXT](schemes/8x9x22_989.txt) · [Maple](catalogue/maple/8x9x22_rank989_tensor.mpl) |
| ⟨8,9,23⟩ | **1020** | Q | [JSON](schemes/8x9x23_m1020_Q.json) · [TXT](schemes/8x9x23_1020.txt) · [Maple](catalogue/maple/8x9x23_rank1020_tensor.mpl) |
| ⟨8,9,25⟩ | **1110** | Q | [JSON](schemes/8x9x25_m1110_Q.json) · [TXT](schemes/8x9x25_1110.txt) · [Maple](catalogue/maple/8x9x25_rank1110_tensor.mpl) |
| ⟨8,10,23⟩ | **1163** | Q | [JSON](schemes/8x10x23_m1163_Q.json) · [TXT](schemes/8x10x23_1163.txt) · [Maple](catalogue/maple/8x10x23_rank1163_tensor.mpl) |
| ⟨8,13,17⟩ | **1122** | Q | [JSON](schemes/8x13x17_m1122_Q.json) · [TXT](schemes/8x13x17_1122.txt) · [Maple](catalogue/maple/8x13x17_rank1122_tensor.mpl) |
| ⟨8,13,18⟩ | **1158** | Q | [JSON](schemes/8x13x18_m1158_Q.json) · [TXT](schemes/8x13x18_1158.txt) · [Maple](catalogue/maple/8x13x18_rank1158_tensor.mpl) |
| ⟨8,13,19⟩ | **1251** | Q | [JSON](schemes/8x13x19_m1251_Q.json) · [TXT](schemes/8x13x19_1251.txt) · [Maple](catalogue/maple/8x13x19_rank1251_tensor.mpl) |
| ⟨8,13,20⟩ | **1307** | Q | [JSON](schemes/8x13x20_m1307_Q.json) · [TXT](schemes/8x13x20_1307.txt) · [Maple](catalogue/maple/8x13x20_rank1307_tensor.mpl) |
| ⟨8,14,18⟩<br>[Current file](schemes/8x14x18_m1251_Q.json.gz) | **1254** | Q | [JSON](schemes/8x14x18_m1254_Q.json) · [TXT](schemes/8x14x18_1254.txt) · [Maple](catalogue/maple/8x14x18_rank1254_tensor.mpl) |
| ⟨8,14,23⟩ | **1603** | Q | [JSON](schemes/8x14x23_m1603_Q.json) · [TXT](schemes/8x14x23_1603.txt) · [Maple](catalogue/maple/8x14x23_rank1603_tensor.mpl) |
| ⟨8,14,24⟩ | **1645** | Z | [JSON](schemes/8x14x24_m1645_Z.json) · [TXT](schemes/8x14x24_1645.txt) · [Maple](catalogue/maple/8x14x24_rank1645_tensor.mpl) |
| ⟨8,14,28⟩ | **1916** | Q | [JSON](schemes/8x14x28_m1916_Q.json) · [TXT](schemes/8x14x28_1916.txt) · [Maple](catalogue/maple/8x14x28_rank1916_tensor.mpl) |
| ⟨8,15,17⟩ | **1275** | Q | [JSON](schemes/8x15x17_m1275_Q.json) · [TXT](schemes/8x15x17_1275.txt) · [Maple](catalogue/maple/8x15x17_rank1275_tensor.mpl) |
| ⟨8,15,19⟩ | **1422** | Q | [JSON](schemes/8x15x19_m1422_Q.json) · [TXT](schemes/8x15x19_1422.txt) · [Maple](catalogue/maple/8x15x19_rank1422_tensor.mpl) |
| ⟨8,15,22⟩ | **1622** | Z | [JSON](schemes/8x15x22_m1622_Z.json) · [TXT](schemes/8x15x22_1622.txt) · [Maple](catalogue/maple/8x15x22_rank1622_tensor.mpl) |
| ⟨8,15,23⟩ | **1683** | Z | [JSON](schemes/8x15x23_m1683_Z.json) · [TXT](schemes/8x15x23_1683.txt) · [Maple](catalogue/maple/8x15x23_rank1683_tensor.mpl) |
| ⟨8,15,25⟩ | **1815** | Z | [JSON](schemes/8x15x25_m1815_Z.json) · [TXT](schemes/8x15x25_1815.txt) · [Maple](catalogue/maple/8x15x25_rank1815_tensor.mpl) |
| ⟨8,16,17⟩<br>[Current file](schemes/8x16x17_m1344_Q.json.gz) | **1346** | Q | [JSON](schemes/8x16x17_m1346_Q.json) · [TXT](schemes/8x16x17_1346.txt) · [Maple](catalogue/maple/8x16x17_rank1346_tensor.mpl) |
| ⟨8,16,23⟩<br>[Current file](schemes/8x16x23_m1791_Q.json.gz) | **1802** | Q | [JSON](schemes/8x16x23_m1802_Q.json) · [TXT](schemes/8x16x23_1802.txt) · [Maple](catalogue/maple/8x16x23_rank1802_tensor.mpl) |
| ⟨8,16,27⟩ | **2070** | Q | [JSON](schemes/8x16x27_m2070_Q.json) · [TXT](schemes/8x16x27_2070.txt) · [Maple](catalogue/maple/8x16x27_rank2070_tensor.mpl) |
| ⟨8,17,20⟩ | **1664** | Z | [JSON](schemes/8x17x20_m1664_Z.json) · [TXT](schemes/8x17x20_1664.txt) · [Maple](catalogue/maple/8x17x20_rank1664_tensor.mpl) |
| ⟨8,17,21⟩ | **1740** | Q | [JSON](schemes/8x17x21_m1740_Q.json) · [TXT](schemes/8x17x21_1740.txt) · [Maple](catalogue/maple/8x17x21_rank1740_tensor.mpl) |
| ⟨8,17,23⟩ | **1915** | Q | [JSON](schemes/8x17x23_m1915_Q.json) · [TXT](schemes/8x17x23_1915.txt) · [Maple](catalogue/maple/8x17x23_rank1915_tensor.mpl) |
| ⟨8,17,27⟩ | **2226** | Q | [JSON](schemes/8x17x27_m2226_Q.json) · [TXT](schemes/8x17x27_2226.txt) · [Maple](catalogue/maple/8x17x27_rank2226_tensor.mpl) |
| ⟨8,17,28⟩ | **2295** | Q | [JSON](schemes/8x17x28_m2295_Q.json) · [TXT](schemes/8x17x28_2295.txt) · [Maple](catalogue/maple/8x17x28_rank2295_tensor.mpl) |
| ⟨8,18,22⟩ | **1911** | Q | [JSON](schemes/8x18x22_m1911_Q.json) · [TXT](schemes/8x18x22_1911.txt) · [Maple](catalogue/maple/8x18x22_rank1911_tensor.mpl) |
| ⟨8,19,20⟩<br>[Current file](schemes/variants/8x19x20_m1847_Z.json.gz) | **1847** | Z | [JSON](schemes/8x19x20_m1847_Z.json) · [TXT](schemes/8x19x20_1847.txt) · [Maple](catalogue/maple/8x19x20_rank1847_tensor.mpl) |
| ⟨8,19,32⟩ | **2915** | Q | [JSON](schemes/8x19x32_m2915_Q.json) · [TXT](schemes/8x19x32_2915.txt) · [Maple](catalogue/maple/8x19x32_rank2915_tensor.mpl) |
| ⟨8,21,21⟩<br>[Current file](schemes/variants/8x21x21_m2130_Q.json.gz) | **2130** | Q | [JSON](schemes/8x21x21_m2130_Q.json) · [TXT](schemes/8x21x21_2130.txt) · [Maple](catalogue/maple/8x21x21_rank2130_tensor.mpl) |
| ⟨8,21,28⟩ | **2790** | Z | [JSON](schemes/8x21x28_m2790_Z.json) · [TXT](schemes/8x21x28_2790.txt) · [Maple](catalogue/maple/8x21x28_rank2790_tensor.mpl) |
| ⟨8,21,32⟩ | **3165** | Q | [JSON](schemes/8x21x32_m3165_Q.json) · [TXT](schemes/8x21x32_3165.txt) · [Maple](catalogue/maple/8x21x32_rank3165_tensor.mpl) |
| ⟨8,24,27⟩ | **3045** | Q | [JSON](schemes/8x24x27_m3045_Q.json) · [TXT](schemes/8x24x27_3045.txt) · [Maple](catalogue/maple/8x24x27_rank3045_tensor.mpl) |
| ⟨8,25,27⟩ | **3201** | Q | [JSON](schemes/8x25x27_m3201_Q.json) · [TXT](schemes/8x25x27_3201.txt) · [Maple](catalogue/maple/8x25x27_rank3201_tensor.mpl) |
| ⟨16,17,24⟩<br>[Current file](schemes/16x17x24_m3711_Q.json.gz) | **3731** | Q | [JSON](schemes/16x17x24_m3731_Q.json) · [TXT](schemes/16x17x24_3731.txt) · [Maple](catalogue/maple/16x17x24_rank3731_tensor.mpl) |
| ⟨19,20,28⟩<br>[Current file](schemes/rebuilt/19x20x28_m5761_Q.json.gz) | **5761** | Q | [JSON](schemes/19x20x28_m5761_Q.json) · [TXT](schemes/19x20x28_5761.txt) · [Maple](catalogue/maple/19x20x28_rank5761_tensor.mpl) |
| ⟨21,21,28⟩<br>[Current file](schemes/rebuilt/21x21x28_m6592_Q.json.gz) | **6592** | Q | [JSON](schemes/21x21x28_m6592_Q.json) · [TXT](schemes/21x21x28_6592.txt) · [Maple](catalogue/maple/21x21x28_rank6592_tensor.mpl) |

## Three revised bounds

The [154-format release](https://github.com/compxed/fmm-4x4x6/tree/1ce33e0f60624e3b8111c04b0cba498095faa308) added **18 formats** and lowered **three earlier bounds**. Each of the 21 schemes has full TXT, MMC JSON and Maple coefficients. The [construction](SHORTENED.md) uses dual bases to identify blocks that can be multiplied at a smaller size. For ⟨9,24,26⟩ six of the 80 blocks cost 30 products each instead of 40, bringing the total to **3140**.

[Three revisions](#three-revised-bounds) · [18 additions](#eighteen-additional-formats) · [21 results as CSV](catalogue/shortened.csv) · [Construction plan](construction/shortened_plan.json)

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨9,23,27⟩<br>[Current file](schemes/9x23x27_m3147_Q.json.gz) | **3172** | 73 × 40 + 7 × 36 | [JSON](schemes/9x23x27_m3172_Q.json) · [TXT](schemes/9x23x27_3172.txt) · [Maple](catalogue/maple/9x23x27_rank3172_tensor.mpl) |
| ⟨9,24,26⟩<br>[Current file](schemes/variants/9x24x26_m3138_Q.json.gz) | **3140** | 74 × 40 + 6 × 30 | [JSON](schemes/9x24x26_m3140_Q.json) · [TXT](schemes/9x24x26_3140.txt) · [Maple](catalogue/maple/9x24x26_rank3140_tensor.mpl) |
| ⟨12,17,27⟩<br>[Current file](schemes/12x17x27_m3137_Q.json.gz) | **3144** | 66 × 40 + 14 × 36 | [JSON](schemes/12x17x27_m3144_Q.json) · [TXT](schemes/12x17x27_3144.txt) · [Maple](catalogue/maple/12x17x27_rank3144_tensor.mpl) |

## Eighteen additional formats

Fifteen use shortened blocks directly. The other three extend ⟨9,24,26⟩ by a sum. The two ternary schemes in this group for ⟨13,14,32⟩ and ⟨14,14,31⟩ use only 0, 1 and −1. The [CSV](catalogue/shortened.csv) lists the least common denominator for every scheme in this update.

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨5,28,30⟩<br>[Current file](schemes/5x28x30_m2658_Q.json.gz) | **2660** | 20 × 94 + 12 × 65 | [JSON](schemes/5x28x30_m2660_Q.json) · [TXT](schemes/5x28x30_2660.txt) · [Maple](catalogue/maple/5x28x30_rank2660_tensor.mpl) |
| ⟨7,9,27⟩<br>[Current file](schemes/7x9x27_m1089_Q.json.gz) | **1098** | 9 × 80 + 6 × 63 | [JSON](schemes/7x9x27_m1098_Q.json) · [TXT](schemes/7x9x27_1098.txt) · [Maple](catalogue/maple/7x9x27_rank1098_tensor.mpl) |
| ⟨7,12,27⟩ | **1416** | 9 × 104 + 6 × 80 | [JSON](schemes/7x12x27_m1416_Q.json) · [TXT](schemes/7x12x27_1416.txt) · [Maple](catalogue/maple/7x12x27_rank1416_tensor.mpl) |
| ⟨7,16,27⟩<br>[Current file](schemes/7x16x27_m1884_Q.json.gz) | **1888** | 12 × 104 + 8 × 80 | [JSON](schemes/7x16x27_m1888_Q.json) · [TXT](schemes/7x16x27_1888.txt) · [Maple](catalogue/maple/7x16x27_rank1888_tensor.mpl) |
| ⟨7,27,27⟩ | **3117** | 9 × 225 + 6 × 182 | [JSON](schemes/7x27x27_m3117_Q.json) · [TXT](schemes/7x27x27_3117.txt) · [Maple](catalogue/maple/7x27x27_rank3117_tensor.mpl) |
| ⟨8,11,27⟩<br>[Current file](schemes/8x11x27_m1460_Q.json.gz) | **1464** | 11 × 104 + 4 × 80 | [JSON](schemes/8x11x27_m1464_Q.json) · [TXT](schemes/8x11x27_1464.txt) · [Maple](catalogue/maple/8x11x27_rank1464_tensor.mpl) |
| ⟨9,24,25⟩<br>[Current file](schemes/variants/9x24x25_m3064_Q.json.gz) | **3068** | 74 × 40 + 6 × 18 | [JSON](schemes/9x24x25_m3068_Q.json) · [TXT](schemes/9x24x25_3068.txt) · [Maple](catalogue/maple/9x24x25_rank3068_tensor.mpl) |
| ⟨9,25,26⟩<br>[Current file](schemes/9x25x26_m3319_Q.json.gz) | **3374** | 3140 + 234 | [JSON](schemes/9x25x26_m3374_Q.json) · [TXT](schemes/9x25x26_3374.txt) · [Maple](catalogue/maple/9x25x26_rank3374_tensor.mpl) |
| ⟨9,26,26⟩<br>[Current file](schemes/variants/9x26x26_m3485_Q.json.gz) | **3487** | 3140 + 347 | [JSON](schemes/9x26x26_m3487_Q.json) · [TXT](schemes/9x26x26_3487.txt) · [Maple](catalogue/maple/9x26x26_rank3487_tensor.mpl) |
| ⟨9,26,32⟩<br>[Current file](schemes/9x26x32_m4292_Q.json.gz) | **4298** | 3140 + 1158 | [JSON](schemes/9x26x32_m4298_Q.json) · [TXT](schemes/9x26x32_4298.txt) · [Maple](catalogue/maple/9x26x32_rank4298_tensor.mpl) |
| ⟨11,18,27⟩<br>[Current file](schemes/11x18x27_m3120_Q.json.gz) | **3130** | 73 × 40 + 7 × 30 | [JSON](schemes/11x18x27_m3130_Q.json) · [TXT](schemes/11x18x27_3130.txt) · [Maple](catalogue/maple/11x18x27_rank3130_tensor.mpl) |
| ⟨12,18,25⟩<br>[Current file](schemes/12x18x25_m3042_Q.json.gz) | **3068** | 74 × 40 + 6 × 18 | [JSON](schemes/12x18x25_m3068_Q.json) · [TXT](schemes/12x18x25_3068.txt) · [Maple](catalogue/maple/12x18x25_rank3068_tensor.mpl) |
| ⟨12,18,26⟩<br>[Current file](schemes/variants/12x18x26_m3138_Q.json.gz) | **3140** | 74 × 40 + 6 × 30 | [JSON](schemes/12x18x26_m3140_Q.json) · [TXT](schemes/12x18x26_3140.txt) · [Maple](catalogue/maple/12x18x26_rank3140_tensor.mpl) |
| ⟨13,14,32⟩<br>[Current file](schemes/13x14x32_m3343_Q.json.gz) | **3403** | 473 × 7 + 23 × 4 | [JSON](schemes/13x14x32_m3403_ZT.json) · [TXT](schemes/13x14x32_3403.txt) · [Maple](catalogue/maple/13x14x32_rank3403_tensor.mpl) |
| ⟨14,14,31⟩<br>[Current file](schemes/14x14x31_m3433_ZT.json.gz) | **3463** | 493 × 7 + 3 × 4 | [JSON](schemes/14x14x31_m3463_ZT.json) · [TXT](schemes/14x14x31_3463.txt) · [Maple](catalogue/maple/14x14x31_rank3463_tensor.mpl) |
| ⟨16,18,20⟩<br>[Archive](archive/README.md) | **3294** | 42 × 63 + 12 × 54 | [JSON](schemes/16x18x20_m3294_Q.json) · [TXT](schemes/16x18x20_3294.txt) · [Maple](catalogue/maple/16x18x20_rank3294_tensor.mpl) |
| ⟨16,18,26⟩<br>[Current file](schemes/16x18x26_m4224_Q.json.gz) | **4230** | 74 × 54 + 6 × 39 | [JSON](schemes/16x18x26_m4230_Q.json) · [TXT](schemes/16x18x26_4230.txt) · [Maple](catalogue/maple/16x18x26_rank4230_tensor.mpl) |
| ⟨16,24,29⟩ | **6078** | 42 × 115 + 12 × 104 | [JSON](schemes/16x24x29_m6078_Q.json) · [TXT](schemes/16x24x29_6078.txt) · [Maple](catalogue/maple/16x24x29_rank6078_tensor.mpl) |

## The 80-product grid and its consequences

The [⟨3,4,9⟩ scheme](GRID.md) uses 48 node pairs, 24 block pairs and eight mixed pairs. The following tables list 63 schemes from this construction. The three restrictions improved in the [latest revision](#three-revised-bounds) appear above.

[63 results as CSV](catalogue/grid.csv) · [Grid plan](construction/grid_plan.json)

### Six earlier revisions

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨3,4,9⟩<br>[Current file](schemes/variants/3x4x9_m80_Q.json.gz) | **80** | 48 + 24 + 8 | [JSON](schemes/3x4x9_m80_Q.json) · [TXT](schemes/3x4x9_80.txt) · [Maple](catalogue/maple/3x4x9_rank80_tensor.mpl) |
| ⟨3,9,28⟩<br>[Current file](schemes/variants/3x9x28_m553_Q.json.gz) | **553** | 80 + 473 | [JSON](schemes/3x9x28_m553_Q.json) · [TXT](schemes/3x9x28_553.txt) · [Maple](catalogue/maple/3x9x28_rank553_tensor.mpl) |
| ⟨4,9,23⟩<br>[Current file](schemes/variants/4x9x23_m560_Q.json.gz) | **560** | 80 + 480 | [JSON](schemes/4x9x23_m560_Q.json) · [TXT](schemes/4x9x23_560.txt) · [Maple](catalogue/maple/4x9x23_rank560_tensor.mpl) |
| ⟨9,24,27⟩<br>[Current file](schemes/variants/9x24x27_m3200_Q.json.gz) | **3200** | 40 × 80 | [JSON](schemes/9x24x27_m3200_Q.json) · [TXT](schemes/9x24x27_3200.txt) · [Maple](catalogue/maple/9x24x27_rank3200_tensor.mpl) |
| ⟨9,26,27⟩<br>[Current file](schemes/variants/9x26x27_m3560_Q.json.gz) | **3560** | 147 + 213 + 3200 | [JSON](schemes/9x26x27_m3560_Q.json) · [TXT](schemes/9x26x27_3560.txt) · [Maple](catalogue/maple/9x26x27_rank3560_tensor.mpl) |
| ⟨12,18,27⟩<br>[Current file](schemes/variants/12x18x27_m3200_Q.json.gz) | **3200** | 40 × 80 | [JSON](schemes/12x18x27_m3200_Q.json) · [TXT](schemes/12x18x27_3200.txt) · [Maple](catalogue/maple/12x18x27_rank3200_tensor.mpl) |

The original 80-product scheme works over ℚ and over rings where 2, 3, 5, 7 and 31 are invertible. The [selected weights](schemes/variants/3x4x9_m80_Q.json.gz) require only 2 and 3 to be invertible. The [earlier scheme with 82 products](https://github.com/compxed/fmm-4x4x6/blob/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2/schemes/3x4x9_m82_Q.json) remains available for characteristics 5, 7 and 31. See the [denominators for these 63 schemes](catalogue/grid.csv).

### Smallest dimension 3

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨3,4,11⟩<br>[Current file](schemes/reduced/3x4x11_m100_Q.json.gz) | **100** | 20 + 80 | [JSON](schemes/3x4x11_m100_Q.json) · [TXT](schemes/3x4x11_100.txt) · [Maple](catalogue/maple/3x4x11_rank100_tensor.mpl) |
| ⟨3,4,15⟩<br>[Current file](schemes/reduced/3x4x15_m134_Q.json.gz) | **134** | 54 + 80 | [JSON](schemes/3x4x15_m134_Q.json) · [TXT](schemes/3x4x15_134.txt) · [Maple](catalogue/maple/3x4x15_rank134_tensor.mpl) |
| ⟨3,4,16⟩<br>[Current file](schemes/reduced/3x4x16_m143_Q.json.gz) | **143** | 63 + 80 | [JSON](schemes/3x4x16_m143_Q.json) · [TXT](schemes/3x4x16_143.txt) · [Maple](catalogue/maple/3x4x16_rank143_tensor.mpl) |
| ⟨3,4,19⟩<br>[Current file](schemes/variants/3x4x19_m170_Q.json.gz) | **170** | 80 + 90 | [JSON](schemes/3x4x19_m170_Q.json) · [TXT](schemes/3x4x19_170.txt) · [Maple](catalogue/maple/3x4x19_rank170_tensor.mpl) |
| ⟨3,4,21⟩<br>[Current file](schemes/reduced/3x4x21_m188_Q.json.gz) | **188** | 54 + 134 | [JSON](schemes/3x4x21_m188_Q.json) · [TXT](schemes/3x4x21_188.txt) · [Maple](catalogue/maple/3x4x21_rank188_tensor.mpl) |
| ⟨3,4,22⟩<br>[Current file](schemes/reduced/3x4x22_m197_Q.json.gz) | **197** | 54 + 143 | [JSON](schemes/3x4x22_m197_Q.json) · [TXT](schemes/3x4x22_197.txt) · [Maple](catalogue/maple/3x4x22_rank197_tensor.mpl) |
| ⟨3,4,23⟩<br>[Current file](schemes/reduced/3x4x23_m206_Q.json.gz) | **206** | 63 + 143 | [JSON](schemes/3x4x23_m206_Q.json) · [TXT](schemes/3x4x23_206.txt) · [Maple](catalogue/maple/3x4x23_rank206_tensor.mpl) |
| ⟨3,8,9⟩<br>[Current file](schemes/reduced/3x8x9_m160_Q.json.gz) | **160** | 80 + 80 | [JSON](schemes/3x8x9_m160_Q.json) · [TXT](schemes/3x8x9_160.txt) · [Maple](catalogue/maple/3x8x9_rank160_tensor.mpl) |
| ⟨3,8,26⟩<br>[Current file](schemes/3x8x26_m444_Q.json.gz) | **458** | 160 + 298 | [JSON](schemes/3x8x26_m458_Q.json) · [TXT](schemes/3x8x26_458.txt) · [Maple](catalogue/maple/3x8x26_rank458_tensor.mpl) |
| ⟨3,9,9⟩<br>[Current file](schemes/reduced/3x9x9_m182_Q.json.gz) | **182** | 80 + 102 | [JSON](schemes/3x9x9_m182_Q.json) · [TXT](schemes/3x9x9_182.txt) · [Maple](catalogue/maple/3x9x9_rank182_tensor.mpl) |
| ⟨3,9,11⟩<br>[Current file](schemes/reduced/3x9x11_m221_Q.json.gz) | **221** | 80 + 141 | [JSON](schemes/3x9x11_m221_Q.json) · [TXT](schemes/3x9x11_221.txt) · [Maple](catalogue/maple/3x9x11_rank221_tensor.mpl) |
| ⟨3,9,15⟩<br>[Current file](schemes/reduced/3x9x15_m299_Q.json.gz) | **299** | 134 + 165 | [JSON](schemes/3x9x15_m299_Q.json) · [TXT](schemes/3x9x15_299.txt) · [Maple](catalogue/maple/3x9x15_rank299_tensor.mpl) |
| ⟨3,9,19⟩<br>[Current file](schemes/3x9x19_m377_ZT.json.gz) | **379** | 80 + 299 | [JSON](schemes/3x9x19_m379_Q.json) · [TXT](schemes/3x9x19_379.txt) · [Maple](catalogue/maple/3x9x19_rank379_tensor.mpl) |
| ⟨3,9,32⟩<br>[Current file](schemes/variants/3x9x32_m633_Q.json.gz) | **633** | 80 + 553 | [JSON](schemes/3x9x32_m633_Q.json) · [TXT](schemes/3x9x32_633.txt) · [Maple](catalogue/maple/3x9x32_rank633_tensor.mpl) |
| ⟨3,10,21⟩<br>[Current file](schemes/3x10x21_m459_ZT.json.gz) | **461** | 188 + 273 | [JSON](schemes/3x10x21_m461_Q.json) · [TXT](schemes/3x10x21_461.txt) · [Maple](catalogue/maple/3x10x21_rank461_tensor.mpl) |
| ⟨3,11,16⟩<br>[Current file](schemes/reduced/3x11x16_m383_Q.json.gz) | **383** | 143 + 240 | [JSON](schemes/3x11x16_m383_Q.json) · [TXT](schemes/3x11x16_383.txt) · [Maple](catalogue/maple/3x11x16_rank383_tensor.mpl) |
| ⟨3,11,19⟩<br>[Current file](schemes/3x11x19_m453_Q.json.gz) | **459** | 76 + 383 | [JSON](schemes/3x11x19_m459_Q.json) · [TXT](schemes/3x11x19_459.txt) · [Maple](catalogue/maple/3x11x19_rank459_tensor.mpl) |
| ⟨3,11,22⟩<br>[Current file](schemes/rebuilt/3x11x22_m523_Q.json.gz) | **531** | 148 + 383 | [JSON](schemes/3x11x22_m531_Q.json) · [TXT](schemes/3x11x22_531.txt) · [Maple](catalogue/maple/3x11x22_rank531_tensor.mpl) |
| ⟨3,11,28⟩<br>[Current file](schemes/variants/3x11x28_m652_Q.json.gz) | **652** | 100 + 552 | [JSON](schemes/3x11x28_m652_Q.json) · [TXT](schemes/3x11x28_652.txt) · [Maple](catalogue/maple/3x11x28_rank652_tensor.mpl) |
| ⟨3,14,15⟩<br>[Current file](schemes/reduced/3x14x15_m462_ZT.json.gz) | **464** | 134 + 330 | [JSON](schemes/3x14x15_m464_Q.json) · [TXT](schemes/3x14x15_464.txt) · [Maple](catalogue/maple/3x14x15_rank464_tensor.mpl) |
| ⟨3,15,23⟩<br>[Current file](schemes/rebuilt/3x15x23_m741_Q.json.gz) | **755** | 206 + 549 | [JSON](schemes/3x15x23_m755_Q.json) · [TXT](schemes/3x15x23_755.txt) · [Maple](catalogue/maple/3x15x23_rank755_tensor.mpl) |
| ⟨3,15,28⟩<br>[Current file](schemes/variants/3x15x28_m900_Q.json.gz) | **900** | 134 + 766 | [JSON](schemes/3x15x28_m900_Q.json) · [TXT](schemes/3x15x28_900.txt) · [Maple](catalogue/maple/3x15x28_rank900_tensor.mpl) |
| ⟨3,16,18⟩<br>[Current file](schemes/reduced/3x16x18_m623_Q.json.gz) | **623** | 143 + 480 | [JSON](schemes/3x16x18_m623_Q.json) · [TXT](schemes/3x16x18_623.txt) · [Maple](catalogue/maple/3x16x18_rank623_tensor.mpl) |
| ⟨3,16,25⟩<br>[Current file](schemes/rebuilt/3x16x25_m852_Q.json.gz) | **863** | 143 + 720 | [JSON](schemes/3x16x25_m863_Q.json) · [TXT](schemes/3x16x25_863.txt) · [Maple](catalogue/maple/3x16x25_rank863_tensor.mpl) |
| ⟨3,16,28⟩<br>[Current file](schemes/rebuilt/3x16x28_m952_Q.json.gz) | **959** | 143 + 816 | [JSON](schemes/3x16x28_m959_Q.json) · [TXT](schemes/3x16x28_959.txt) · [Maple](catalogue/maple/3x16x28_rank959_tensor.mpl) |
| ⟨3,18,19⟩<br>[Current file](schemes/rebuilt/3x18x19_m742_Q.json.gz) | **743** | 120 + 623 | [JSON](schemes/3x18x19_m743_Q.json) · [TXT](schemes/3x18x19_743.txt) · [Maple](catalogue/maple/3x18x19_rank743_tensor.mpl) |
| ⟨3,18,20⟩<br>[Current file](schemes/3x18x20_m772_Q.json.gz) | **783** | 160 + 623 | [JSON](schemes/3x18x20_m783_Q.json) · [TXT](schemes/3x18x20_783.txt) · [Maple](catalogue/maple/3x18x20_rank783_tensor.mpl) |
| ⟨3,18,22⟩<br>[Current file](schemes/3x18x22_m854_Q.json.gz) | **863** | 120 + 743 | [JSON](schemes/3x18x22_m863_Q.json) · [TXT](schemes/3x18x22_863.txt) · [Maple](catalogue/maple/3x18x22_rank863_tensor.mpl) |
| ⟨3,18,23⟩<br>[Current file](schemes/rebuilt/3x18x23_m882_Q.json.gz) | **898** | 275 + 623 | [JSON](schemes/3x18x23_m898_Q.json) · [TXT](schemes/3x18x23_898.txt) · [Maple](catalogue/maple/3x18x23_rank898_tensor.mpl) |
| ⟨3,18,28⟩<br>[Current file](schemes/variants/3x18x28_m1072_Q.json.gz) | **1072** | 420 + 652 | [JSON](schemes/3x18x28_m1072_Q.json) · [TXT](schemes/3x18x28_1072.txt) · [Maple](catalogue/maple/3x18x28_rank1072_tensor.mpl) |
| ⟨3,18,31⟩<br>[Current file](schemes/3x18x31_m1184_Q.json.gz) | **1192** | 120 + 1072 | [JSON](schemes/3x18x31_m1192_Q.json) · [TXT](schemes/3x18x31_1192.txt) · [Maple](catalogue/maple/3x18x31_rank1192_tensor.mpl) |
| ⟨3,19,26⟩<br>[Current file](schemes/rebuilt/3x19x26_m1051_Q.json.gz) | **1065** | 458 + 607 | [JSON](schemes/3x19x26_m1065_Q.json) · [TXT](schemes/3x19x26_1065.txt) · [Maple](catalogue/maple/3x19x26_rank1065_tensor.mpl) |
| ⟨3,19,28⟩<br>[Current file](schemes/rebuilt/3x19x28_m1130_Q.json.gz) | **1146** | 170 + 976 | [JSON](schemes/3x19x28_m1146_Q.json) · [TXT](schemes/3x19x28_1146.txt) · [Maple](catalogue/maple/3x19x28_rank1146_tensor.mpl) |
| ⟨3,20,21⟩<br>[Current file](schemes/rebuilt/3x20x21_m895_Q.json.gz) | **908** | 188 + 720 | [JSON](schemes/3x20x21_m908_Q.json) · [TXT](schemes/3x20x21_908.txt) · [Maple](catalogue/maple/3x20x21_rank908_tensor.mpl) |
| ⟨3,22,28⟩<br>[Current file](schemes/variants/3x22x28_m1301_Q.json.gz) | **1301** | 197 + 1104 | [JSON](schemes/3x22x28_m1301_Q.json) · [TXT](schemes/3x22x28_1301.txt) · [Maple](catalogue/maple/3x22x28_rank1301_tensor.mpl) |
| ⟨3,23,28⟩<br>[Current file](schemes/rebuilt/3x23x28_m1365_Q.json.gz) | **1379** | 420 + 959 | [JSON](schemes/3x23x28_m1379_Q.json) · [TXT](schemes/3x23x28_1379.txt) · [Maple](catalogue/maple/3x23x28_rank1379_tensor.mpl) |
| ⟨3,24,32⟩<br>[Current file](schemes/rebuilt/3x24x32_m1620_Q.json.gz) | **1625** | 633 + 992 | [JSON](schemes/3x24x32_m1625_Q.json) · [TXT](schemes/3x24x32_1625.txt) · [Maple](catalogue/maple/3x24x32_rank1625_tensor.mpl) |

### Smallest dimension 4

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨4,7,9⟩<br>[Current file](schemes/reduced/4x7x9_m184_Q.json.gz) | **184** | 80 + 104 | [JSON](schemes/4x7x9_m184_Q.json) · [TXT](schemes/4x7x9_184.txt) · [Maple](catalogue/maple/4x7x9_rank184_tensor.mpl) |
| ⟨4,7,17⟩<br>[Current file](schemes/4x7x17_m344_ZT.json.gz) | **345** | 161 + 184 | [JSON](schemes/4x7x17_m345_Q.json) · [TXT](schemes/4x7x17_345.txt) · [Maple](catalogue/maple/4x7x17_rank345_tensor.mpl) |
| ⟨4,9,27⟩<br>[Current file](schemes/variants/4x9x27_m664_Q.json.gz) | **664** | 80 + 584 | [JSON](schemes/4x9x27_m664_Q.json) · [TXT](schemes/4x9x27_664.txt) · [Maple](catalogue/maple/4x9x27_rank664_tensor.mpl) |
| ⟨4,15,23⟩<br>[Current file](schemes/variants/4x15x23_m902_Q.json.gz) | **902** | 134 + 768 | [JSON](schemes/4x15x23_m902_Q.json) · [TXT](schemes/4x15x23_902.txt) · [Maple](catalogue/maple/4x15x23_rank902_tensor.mpl) |
| ⟨4,19,27⟩<br>[Current file](schemes/variants/4x19x27_m1318_Q.json.gz) | **1318** | 170 + 1148 | [JSON](schemes/4x19x27_m1318_Q.json) · [TXT](schemes/4x19x27_1318.txt) · [Maple](catalogue/maple/4x19x27_rank1318_tensor.mpl) |
| ⟨4,21,27⟩<br>[Current file](schemes/variants/4x21x27_m1437_Q.json.gz) | **1437** | 188 + 1249 | [JSON](schemes/4x21x27_m1437_Q.json) · [TXT](schemes/4x21x27_1437.txt) · [Maple](catalogue/maple/4x21x27_rank1437_tensor.mpl) |

### Smallest dimension at least 8

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨8,9,27⟩<br>[Current file](schemes/variants/8x9x27_m1185_Q.json.gz) | **1200** | 15 × 80 | [JSON](schemes/8x9x27_m1200_Q.json) · [TXT](schemes/8x9x27_1200.txt) · [Maple](catalogue/maple/8x9x27_rank1200_tensor.mpl) |
| ⟨9,11,27⟩<br>[Current file](schemes/9x11x27_m1616_Q.json.gz) | **1621** | 221 + 1400 | [JSON](schemes/9x11x27_m1621_Q.json) · [TXT](schemes/9x11x27_1621.txt) · [Maple](catalogue/maple/9x11x27_rank1621_tensor.mpl) |
| ⟨9,24,29⟩<br>[Current file](schemes/variants/9x24x29_m3520_Q.json.gz) | **3520** | 320 + 3200 | [JSON](schemes/9x24x29_m3520_Q.json) · [TXT](schemes/9x24x29_3520.txt) · [Maple](catalogue/maple/9x24x29_rank3520_tensor.mpl) |
| ⟨9,25,27⟩<br>[Current file](schemes/variants/9x25x27_m3398_Q.json.gz) | **3443** | 243 + 3200 | [JSON](schemes/9x25x27_m3443_Q.json) · [TXT](schemes/9x25x27_3443.txt) · [Maple](catalogue/maple/9x25x27_rank3443_tensor.mpl) |
| ⟨9,27,27⟩<br>[Current file](schemes/variants/9x27x27_m3735_Q.json.gz) | **3736** | 536 + 3200 | [JSON](schemes/9x27x27_m3736_Q.json) · [TXT](schemes/9x27x27_3736.txt) · [Maple](catalogue/maple/9x27x27_rank3736_tensor.mpl) |
| ⟨9,27,29⟩<br>[Current file](schemes/9x27x29_m4004_Q.json.gz) | **4018** | 818 + 3200 | [JSON](schemes/9x27x29_m4018_Q.json) · [TXT](schemes/9x27x29_4018.txt) · [Maple](catalogue/maple/9x27x29_rank4018_tensor.mpl) |
| ⟨9,27,32⟩<br>[Current file](schemes/variants/9x27x32_m4385_Q.json.gz) | **4400** | 1200 + 3200 | [JSON](schemes/9x27x32_m4400_Q.json) · [TXT](schemes/9x27x32_4400.txt) · [Maple](catalogue/maple/9x27x32_rank4400_tensor.mpl) |
| ⟨12,18,29⟩<br>[Current file](schemes/variants/12x18x29_m3515_Q.json.gz) | **3515** | 315 + 3200 | [JSON](schemes/12x18x29_m3515_Q.json) · [TXT](schemes/12x18x29_3515.txt) · [Maple](catalogue/maple/12x18x29_rank3515_tensor.mpl) |
| ⟨12,20,27⟩<br>[Current file](schemes/variants/12x20x27_m3668_Q.json.gz) | **3668** | 468 + 3200 | [JSON](schemes/12x20x27_m3668_Q.json) · [TXT](schemes/12x20x27_3668.txt) · [Maple](catalogue/maple/12x20x27_rank3668_tensor.mpl) |
| ⟨14,18,27⟩<br>[Current file](schemes/variants/14x18x27_m3884_Q.json.gz) | **3884** | 684 + 3200 | [JSON](schemes/14x18x27_m3884_Q.json) · [TXT](schemes/14x18x27_3884.txt) · [Maple](catalogue/maple/14x18x27_rank3884_tensor.mpl) |
| ⟨16,18,27⟩<br>[Current file](schemes/16x18x27_m4314_Q.json.gz) | **4320** | 54 × 80 | [JSON](schemes/16x18x27_m4320_Q.json) · [TXT](schemes/16x18x27_4320.txt) · [Maple](catalogue/maple/16x18x27_rank4320_tensor.mpl) |
| ⟨16,21,27⟩<br>[Current file](schemes/16x21x27_m5034_Q.json.gz) | **5040** | 63 × 80 | [JSON](schemes/16x21x27_m5040_Q.json) · [TXT](schemes/16x21x27_5040.txt) · [Maple](catalogue/maple/16x21x27_rank5040_tensor.mpl) |
| ⟨16,27,27⟩<br>[Current file](schemes/variants/16x27x27_m6398_Q.json.gz) | **6400** | 80 × 80 | [JSON](schemes/16x27x27_m6400_Q.json) · [TXT](schemes/16x27x27_6400.txt) · [Maple](catalogue/maple/16x27x27_rank6400_tensor.mpl) |
| ⟨21,27,27⟩<br>[Archive](archive/README.md) | **8248** | 1437 + 6811 | [JSON](schemes/21x27x27_m8248_Q.json) · [TXT](schemes/21x27x27_8248.txt) · [Maple](catalogue/maple/21x27x27_rank8248_tensor.mpl) |

## Two node grids and five column sums

The [two node grids](NODE_GRIDS.md) give **360 products for ⟨4,5,25⟩** and **614 for ⟨4,6,36⟩**. Five more bounds follow by splitting columns. All seven work over ℤ[1/30]. Run `python3 verify.py --nodes` to check the 21 files or `python3 construction/nodes.py` to reconstruct them from the nodes and five small schemes.

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨4,5,25⟩<br>[Current file](schemes/variants/4x5x25_m350_Q.json.gz) | **360** | 180 + 120 + 50 + 10 | [JSON](schemes/4x5x25_m360_Q.json) · [TXT](schemes/4x5x25_360.txt) · [Maple](catalogue/maple/4x5x25_rank360_tensor.mpl) |
| ⟨4,5,27⟩<br>[Current file](schemes/rebuilt/4x5x27_m382_Q.json.gz) | **392** | 360 + 32 | [JSON](schemes/4x5x27_m392_Q.json) · [TXT](schemes/4x5x27_392.txt) · [Maple](catalogue/maple/4x5x27_rank392_tensor.mpl) |
| ⟨4,5,28⟩<br>[Current file](schemes/rebuilt/4x5x28_m397_Q.json.gz) | **407** | 360 + 47 | [JSON](schemes/4x5x28_m407_Q.json) · [TXT](schemes/4x5x28_407.txt) · [Maple](catalogue/maple/4x5x28_rank407_tensor.mpl) |
| ⟨4,5,29⟩<br>[Current file](schemes/rebuilt/4x5x29_m411_Q.json.gz) | **421** | 360 + 61 | [JSON](schemes/4x5x29_m421_Q.json) · [TXT](schemes/4x5x29_421.txt) · [Maple](catalogue/maple/4x5x29_rank421_tensor.mpl) |
| ⟨4,5,30⟩<br>[Current file](schemes/rebuilt/4x5x30_m426_Q.json.gz) | **436** | 360 + 76 | [JSON](schemes/4x5x30_m436_Q.json) · [TXT](schemes/4x5x30_436.txt) · [Maple](catalogue/maple/4x5x30_rank436_tensor.mpl) |
| ⟨4,5,31⟩<br>[Current file](schemes/rebuilt/4x5x31_m440_Q.json.gz) | **450** | 360 + 90 | [JSON](schemes/4x5x31_m450_Q.json) · [TXT](schemes/4x5x31_450.txt) · [Maple](catalogue/maple/4x5x31_rank450_tensor.mpl) |
| ⟨4,6,36⟩<br>[Current file](schemes/variants/4x6x36_m592_Q.json.gz) | **614** | 294 + 210 + 90 + 20 | [JSON](schemes/4x6x36_m614_Q.json) · [TXT](schemes/4x6x36_614.txt) · [Maple](catalogue/maple/4x6x36_rank614_tensor.mpl) |

See the [five auxiliary schemes](SOURCES.md#node-grids-and-column-sums) for the column sums.

## Two improved bounds

The [63-format release](https://github.com/compxed/fmm-4x4x6/tree/f0d25a1973b94a02bfe33f10b7bf646207bc1a19) added [15 formats](#fifteen-additional-formats) and improved two of the [earlier 48](https://github.com/compxed/fmm-4x4x6/tree/5ae3458153f9d9330105cb0b271511e0b532f2b0). Run `python3 verify.py --restrictions` to check those 17 schemes.

| Format | Products | Coefficients |
|---|---:|---|
| ⟨3,8,31⟩<br>[Current file](schemes/rebuilt/3x8x31_m533_Q.json.gz) | **548** | [JSON](schemes/3x8x31_m548_Q.json) · [TXT](schemes/3x8x31_548.txt) · [Maple](catalogue/maple/3x8x31_rank548_tensor.mpl) |
| ⟨11,11,23⟩<br>[Current file](schemes/variants/11x11x23_m1683_ZT.json.gz) | **1700** | [JSON](schemes/11x11x23_m1700_ZT.json) · [TXT](schemes/11x11x23_1700.txt) · [Maple](catalogue/maple/11x11x23_rank1700_tensor.mpl) |

For **⟨3,8,31⟩** the first 17 columns use the 298-product scheme below. The last 14 use [Aviv Orly’s 250-product scheme](SOURCES.md#auxiliary-schemes). The sum has least common denominator 64 and works over ℤ[1/2].

For **⟨11,11,23⟩**, the successive counts are 2171 → 2132 → 1966 → 1835 → 1704 → 1700. Its coefficients are all −1, 0 or 1.

## Fifteen additional formats

All 15 use only −1, 0 and 1 and work over any associative ring. Starting with the cyclic parent, each letter reduces a dimension by one. The letters `a`, `b` and `c` refer to the first, second and third dimensions, respectively. See [the restriction maps and merging rule](CYCLIC.md#structured-restrictions) or [the exact steps](construction/restrictions.py).

| Format | Products | Parent / steps | Coefficients |
|---|---:|---|---|
| ⟨3,8,17⟩<br>[Current file](schemes/variants/3x8x17_m296_ZT.json.gz) | **298** | ⟨4,9,20⟩ / abccc | [JSON](schemes/3x8x17_m298_ZT.json) · [TXT](schemes/3x8x17_298.txt) · [Maple](catalogue/maple/3x8x17_rank298_tensor.mpl) |
| ⟨3,10,23⟩<br>[Current file](schemes/variants/3x10x23_m492_ZT.json.gz) | **501** | ⟨3,11,24⟩ / bc | [JSON](schemes/3x10x23_m501_ZT.json) · [TXT](schemes/3x10x23_501.txt) · [Maple](catalogue/maple/3x10x23_rank501_tensor.mpl) |
| ⟨3,14,31⟩<br>[Current file](schemes/variants/3x14x31_m912_ZT.json.gz) | **925** | ⟨3,15,32⟩ / bc | [JSON](schemes/3x14x31_m925_ZT.json) · [TXT](schemes/3x14x31_925.txt) · [Maple](catalogue/maple/3x14x31_rank925_tensor.mpl) |
| ⟨4,8,19⟩<br>[Current file](schemes/variants/4x8x19_m419_ZT.json.gz) | **426** | ⟨4,9,20⟩ / bc | [JSON](schemes/4x8x19_m426_ZT.json) · [TXT](schemes/4x8x19_426.txt) · [Maple](catalogue/maple/4x8x19_rank426_tensor.mpl) |
| ⟨4,10,21⟩<br>[Current file](schemes/variants/4x10x21_m570_ZT.json.gz) | **573** | ⟨5,11,24⟩ / bcacc | [JSON](schemes/4x10x21_m573_ZT.json) · [TXT](schemes/4x10x21_573.txt) · [Maple](catalogue/maple/4x10x21_rank573_tensor.mpl) |
| ⟨5,6,13⟩<br>[Current file](schemes/reduced/5x6x13_m270_ZT.json.gz)<br>Earlier version<br>[**270** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | **274** | ⟨6,6,14⟩ / ac | [JSON](schemes/5x6x13_m274_ZT.json) · [TXT](schemes/5x6x13_274.txt) · [Maple](catalogue/maple/5x6x13_rank274_tensor.mpl) |
| ⟨5,10,23⟩<br>[Current file](schemes/variants/5x10x23_m754_ZT.json.gz) | **763** | ⟨5,11,24⟩ / bc | [JSON](schemes/5x10x23_m763_ZT.json) · [TXT](schemes/5x10x23_763.txt) · [Maple](catalogue/maple/5x10x23_rank763_tensor.mpl) |
| ⟨5,12,25⟩<br>[Current file](schemes/variants/5x12x25_m972_ZT.json.gz) | **976** | ⟨6,13,28⟩ / abccc | [JSON](schemes/5x12x25_m976_ZT.json) · [TXT](schemes/5x12x25_976.txt) · [Maple](catalogue/maple/5x12x25_rank976_tensor.mpl) |
| ⟨5,13,26⟩<br>[Current file](schemes/variants/5x13x26_m1114_ZT.json.gz) | **1122** | ⟨6,13,28⟩ / acc | [JSON](schemes/5x13x26_m1122_ZT.json) · [TXT](schemes/5x13x26_1122.txt) · [Maple](catalogue/maple/5x13x26_rank1122_tensor.mpl) |
| ⟨6,7,15⟩<br>[Current file](schemes/reduced/6x7x15_m420_ZT.json.gz)<br>Earlier version<br>[**420** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | **425** | ⟨7,7,16⟩ / ac | [JSON](schemes/6x7x15_m425_ZT.json) · [TXT](schemes/6x7x15_425.txt) · [Maple](catalogue/maple/6x7x15_rank425_tensor.mpl) |
| ⟨7,8,17⟩<br>[Current file](schemes/variants/7x8x17_m616_ZT.json.gz) | **622** | ⟨8,8,18⟩ / ac | [JSON](schemes/7x8x17_m622_ZT.json) · [TXT](schemes/7x8x17_622.txt) · [Maple](catalogue/maple/7x8x17_rank622_tensor.mpl) |
| ⟨7,14,31⟩<br>[Current file](schemes/variants/7x14x31_m1868_ZT.json.gz) | **1881** | ⟨7,15,32⟩ / bc | [JSON](schemes/7x14x31_m1881_ZT.json) · [TXT](schemes/7x14x31_1881.txt) · [Maple](catalogue/maple/7x14x31_rank1881_tensor.mpl) |
| ⟨9,10,21⟩<br>[Current file](schemes/variants/9x10x21_m1170_ZT.json.gz) | **1178** | ⟨10,10,22⟩ / ac | [JSON](schemes/9x10x21_m1178_ZT.json) · [TXT](schemes/9x10x21_1178.txt) · [Maple](catalogue/maple/9x10x21_rank1178_tensor.mpl) |
| ⟨10,11,23⟩<br>[Current file](schemes/variants/10x11x23_m1540_ZT.json.gz) | **1549** | ⟨11,11,24⟩ / ac | [JSON](schemes/10x11x23_m1549_ZT.json) · [TXT](schemes/10x11x23_1549.txt) · [Maple](catalogue/maple/10x11x23_rank1549_tensor.mpl) |
| ⟨13,14,29⟩<br>[Current file](schemes/13x14x29_m3094_ZT.json.gz) | **3106** | ⟨14,14,30⟩ / ac | [JSON](schemes/13x14x29_m3106_ZT.json) · [TXT](schemes/13x14x29_3106.txt) · [Maple](catalogue/maple/13x14x29_rank3106_tensor.mpl) |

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

## Two earlier column sums

These [column sums](CYCLIC.md#three-sums) improve on the [earlier interpolation schemes](https://github.com/compxed/fmm-4x4x6/tree/a5a114fffe1da04ad22b81cd571095a23bf9050e). They use the 240-product scheme for ⟨3,7,16⟩ and [published building blocks](SOURCES.md#auxiliary-schemes). The 381-product scheme is ternary. The 397-product scheme has least common denominator 8 and works over ℤ[1/2].

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨3,7,25⟩<br>[Current file](schemes/rebuilt/3x7x25_m381_ZT.json.gz) | **381** | 240 + 141 | [JSON](schemes/3x7x25_m381_ZT.json) · [TXT](schemes/3x7x25_381.txt) · [Maple](catalogue/maple/3x7x25_rank381_tensor.mpl) |
| ⟨3,7,26⟩<br>[Current file](schemes/rebuilt/3x7x26_m397_Q.json.gz) | **397** | 240 + (40 + 54) + 63 | [JSON](schemes/3x7x26_m397_Q.json) · [TXT](schemes/3x7x26_397.txt) · [Maple](catalogue/maple/3x7x26_rank397_tensor.mpl) |

## Cyclic schemes

For each listed triple (N,M,K), K is divisible by N and M. The [construction](CYCLIC.md) uses K cuts, each with NM − 2 products, for ⟨N−1,M−1,2K⟩. All 17 schemes in this table have coefficients in {−1,0,1} and work over any associative ring.

| Format | Products | (N,M,K) | Coefficients |
|---|---:|---|---|
| ⟨3,5,24⟩<br>[Current file](schemes/variants/3x5x24_m264_ZT.json.gz) | **264** | (4,6,12) | [JSON](schemes/3x5x24_m264_ZT.json) · [TXT](schemes/3x5x24_264.txt) · [Maple](catalogue/maple/3x5x24_rank264_tensor.mpl) |
| ⟨3,7,16⟩<br>[Current file](schemes/variants/3x7x16_m240_ZT.json.gz) | **240** | (4,8,8) | [JSON](schemes/3x7x16_m240_ZT.json) · [TXT](schemes/3x7x16_240.txt) · [Maple](catalogue/maple/3x7x16_rank240_tensor.mpl) |
| ⟨3,11,24⟩<br>[Current file](schemes/variants/3x11x24_m552_ZT.json.gz) | **552** | (4,12,12) | [JSON](schemes/3x11x24_m552_ZT.json) · [TXT](schemes/3x11x24_552.txt) · [Maple](catalogue/maple/3x11x24_rank552_tensor.mpl) |
| ⟨3,15,32⟩<br>[Current file](schemes/variants/3x15x32_m992_ZT.json.gz) | **992** | (4,16,16) | [JSON](schemes/3x15x32_m992_ZT.json) · [TXT](schemes/3x15x32_992.txt) · [Maple](catalogue/maple/3x15x32_rank992_tensor.mpl) |
| ⟨4,9,20⟩<br>[Current file](schemes/variants/4x9x20_m480_ZT.json.gz) | **480** | (5,10,10) | [JSON](schemes/4x9x20_m480_ZT.json) · [TXT](schemes/4x9x20_480.txt) · [Maple](catalogue/maple/4x9x20_rank480_tensor.mpl) |
| ⟨4,14,30⟩<br>[Current file](schemes/variants/4x14x30_m1095_ZT.json.gz) | **1095** | (5,15,15) | [JSON](schemes/4x14x30_m1095_ZT.json) · [TXT](schemes/4x14x30_1095.txt) · [Maple](catalogue/maple/4x14x30_rank1095_tensor.mpl) |
| ⟨5,11,24⟩<br>[Current file](schemes/variants/5x11x24_m840_ZT.json.gz) | **840** | (6,12,12) | [JSON](schemes/5x11x24_m840_ZT.json) · [TXT](schemes/5x11x24_840.txt) · [Maple](catalogue/maple/5x11x24_rank840_tensor.mpl) |
| ⟨6,6,14⟩<br>[Current file](schemes/variants/6x6x14_m329_ZT.json.gz) | **329** | (7,7,7) | [JSON](schemes/6x6x14_m329_ZT.json) · [TXT](schemes/6x6x14_329.txt) · [Maple](catalogue/maple/6x6x14_rank329_tensor.mpl) |
| ⟨6,13,28⟩<br>[Current file](schemes/variants/6x13x28_m1344_ZT.json.gz) | **1344** | (7,14,14) | [JSON](schemes/6x13x28_m1344_ZT.json) · [TXT](schemes/6x13x28_1344.txt) · [Maple](catalogue/maple/6x13x28_rank1344_tensor.mpl) |
| ⟨7,7,16⟩<br>[Current file](schemes/variants/7x7x16_m496_ZT.json.gz) | **496** | (8,8,8) | [JSON](schemes/7x7x16_m496_ZT.json) · [TXT](schemes/7x7x16_496.txt) · [Maple](catalogue/maple/7x7x16_rank496_tensor.mpl) |
| ⟨7,15,32⟩<br>[Current file](schemes/variants/7x15x32_m2016_ZT.json.gz) | **2016** | (8,16,16) | [JSON](schemes/7x15x32_m2016_ZT.json) · [TXT](schemes/7x15x32_2016.txt) · [Maple](catalogue/maple/7x15x32_rank2016_tensor.mpl) |
| ⟨8,8,18⟩<br>[Current file](schemes/variants/8x8x18_m711_ZT.json.gz) | **711** | (9,9,9) | [JSON](schemes/8x8x18_m711_ZT.json) · [TXT](schemes/8x8x18_711.txt) · [Maple](catalogue/maple/8x8x18_rank711_tensor.mpl) |
| ⟨9,9,20⟩<br>[Current file](schemes/variants/9x9x20_m980_ZT.json.gz) | **980** | (10,10,10) | [JSON](schemes/9x9x20_m980_ZT.json) · [TXT](schemes/9x9x20_980.txt) · [Maple](catalogue/maple/9x9x20_rank980_tensor.mpl) |
| ⟨10,10,22⟩<br>[Current file](schemes/variants/10x10x22_m1309_ZT.json.gz) | **1309** | (11,11,11) | [JSON](schemes/10x10x22_m1309_ZT.json) · [TXT](schemes/10x10x22_1309.txt) · [Maple](catalogue/maple/10x10x22_rank1309_tensor.mpl) |
| ⟨11,11,24⟩<br>[Current file](schemes/variants/11x11x24_m1704_ZT.json.gz) | **1704** | (12,12,12) | [JSON](schemes/11x11x24_m1704_ZT.json) · [TXT](schemes/11x11x24_1704.txt) · [Maple](catalogue/maple/11x11x24_rank1704_tensor.mpl) |
| ⟨13,13,28⟩<br>[Current file](schemes/variants/13x13x28_m2716_ZT.json.gz) | **2716** | (14,14,14) | [JSON](schemes/13x13x28_m2716_ZT.json) · [TXT](schemes/13x13x28_2716.txt) · [Maple](catalogue/maple/13x13x28_rank2716_tensor.mpl) |
| ⟨14,14,30⟩<br>[Current file](schemes/variants/14x14x30_m3345_ZT.json.gz) | **3345** | (15,15,15) | [JSON](schemes/14x14x30_m3345_ZT.json) · [TXT](schemes/14x14x30_3345.txt) · [Maple](catalogue/maple/14x14x30_rank3345_tensor.mpl) |

## Column restrictions

Remove the first column of B and the matching column of the output. In each listed case exactly three terms vanish. The remaining coefficients still belong to {−1,0,1}.

| Format | Products | Parent | Coefficients |
|---|---:|---|---|
| ⟨3,11,23⟩<br>[Current file](schemes/3x11x23_m539_ZT.json.gz) | **549** | ⟨3,11,24⟩, 552 products | [JSON](schemes/3x11x23_m549_ZT.json) · [TXT](schemes/3x11x23_549.txt) · [Maple](catalogue/maple/3x11x23_rank549_tensor.mpl) |
| ⟨3,15,31⟩<br>[Current file](schemes/3x15x31_m975_ZT.json.gz) | **989** | ⟨3,15,32⟩, 992 products | [JSON](schemes/3x15x31_m989_ZT.json) · [TXT](schemes/3x15x31_989.txt) · [Maple](catalogue/maple/3x15x31_rank989_tensor.mpl) |
| ⟨5,11,23⟩<br>[Current file](schemes/5x11x23_m825_ZT.json.gz) | **837** | ⟨5,11,24⟩, 840 products | [JSON](schemes/5x11x23_m837_ZT.json) · [TXT](schemes/5x11x23_837.txt) · [Maple](catalogue/maple/5x11x23_rank837_tensor.mpl) |
| ⟨7,7,15⟩<br>[Current file](schemes/reduced/7x7x15_m483_ZT.json.gz) | **493** | ⟨7,7,16⟩, 496 products | [JSON](schemes/7x7x15_m493_ZT.json) · [TXT](schemes/7x7x15_493.txt) · [Maple](catalogue/maple/7x7x15_rank493_tensor.mpl) |
| ⟨13,13,27⟩<br>[Current file](schemes/13x13x27_m2691_ZT.json.gz) | **2713** | ⟨13,13,28⟩, 2716 products | [JSON](schemes/13x13x27_m2713_ZT.json) · [TXT](schemes/13x13x27_2713.txt) · [Maple](catalogue/maple/13x13x27_rank2713_tensor.mpl) |

## Interpolation

Eight schemes follow directly from the [interpolation identity](INTERPOLATION.md). Four restrict a larger parent. The construction column gives the type (r,s,t) or parent and number of columns removed. Each row works over any associative ring with identity in which the listed primes are invertible.

| Format | Products | Construction | Invert | Coefficients |
|---|---:|---|---|---|
| ⟨3,4,10⟩<br>[Current file](schemes/variants/3x4x10_m90_Q.json.gz) | **90** | (1,2,3) | 2, 3 | [JSON](schemes/3x4x10_m90_Q.json) · [TXT](schemes/3x4x10_90.txt) · [Maple](catalogue/maple/3x4x10_rank90_tensor.mpl) |
| ⟨3,5,15⟩<br>[Current file](schemes/variants/3x5x15_m165_Q.json.gz) | **165** | (1,2,4) | 2, 3, 5 | [JSON](schemes/3x5x15_m165_Q.json) · [TXT](schemes/3x5x15_165.txt) · [Maple](catalogue/maple/3x5x15_rank165_tensor.mpl) |
| ⟨3,6,20⟩ | **265** | ⟨3,6,21⟩ − 1 col. | 2, 3, 5 | [JSON](schemes/3x6x20_m265_Q.json) · [TXT](schemes/3x6x20_265.txt) · [Maple](catalogue/maple/3x6x20_rank265_tensor.mpl) |
| ⟨3,6,21⟩<br>[Current file](schemes/variants/3x6x21_m273_Q.json.gz) | **273** | (1,2,5) | 2, 3, 5 | [JSON](schemes/3x6x21_m273_Q.json) · [TXT](schemes/3x6x21_273.txt) · [Maple](catalogue/maple/3x6x21_rank273_tensor.mpl) |
| ⟨3,7,27⟩ | **411** | ⟨3,7,28⟩ − 1 col. | 2, 3, 5, 7 | [JSON](schemes/3x7x27_m411_Q.json) · [TXT](schemes/3x7x27_411.txt) · [Maple](catalogue/maple/3x7x27_rank411_tensor.mpl) |
| ⟨3,7,28⟩<br>[Current file](schemes/variants/3x7x28_m420_Q.json.gz) | **420** | (1,2,6) | 2, 3, 5, 7 | [JSON](schemes/3x7x28_m420_Q.json) · [TXT](schemes/3x7x28_420.txt) · [Maple](catalogue/maple/3x7x28_rank420_tensor.mpl) |
| ⟨3,8,32⟩<br>[Current file](schemes/3x8x32_m550_Q.json.gz) | **566** | ⟨3,8,36⟩ − 4 col. | 2, 3, 5, 7 | [JSON](schemes/3x8x32_m566_Q.json) · [TXT](schemes/3x8x32_566.txt) · [Maple](catalogue/maple/3x8x32_rank566_tensor.mpl) |
| ⟨4,5,32⟩<br>[Current file](schemes/rebuilt/4x5x32_m454_Q.json.gz) | **463** | ⟨4,5,35⟩ − 3 col. | 2, 3, 5 | [JSON](schemes/4x5x32_m463_Q.json) · [TXT](schemes/4x5x32_463.txt) · [Maple](catalogue/maple/4x5x32_rank463_tensor.mpl) |
| ⟨6,6,6⟩ | **151** | (2,2,2) | 2, 3 | [JSON](schemes/6x6x6_m151_Q.json) · [TXT](schemes/6x6x6_151.txt) · [Maple](catalogue/maple/6x6x6_rank151_tensor.mpl) |
| ⟨6,10,10⟩ | **395** | (2,2,3) | 2, 3, 5 | [JSON](schemes/6x10x10_m395_Q.json) · [TXT](schemes/6x10x10_395.txt) · [Maple](catalogue/maple/6x10x10_rank395_tensor.mpl) |
| ⟨6,15,15⟩ | **855** | (2,2,4) | 2, 3, 5 | [JSON](schemes/6x15x15_m855_Q.json) · [TXT](schemes/6x15x15_855.txt) · [Maple](catalogue/maple/6x15x15_rank855_tensor.mpl) |
| ⟨10,10,20⟩ | **1220** | (2,3,3) | 2, 3, 5 | [JSON](schemes/10x10x20_m1220_Q.json) · [TXT](schemes/10x10x20_1220.txt) · [Maple](catalogue/maple/10x10x20_rank1220_tensor.mpl) |

For **⟨6,6,6⟩**, the three levels have 90 + 60 + 1 = **151** products. The file uses the projective nodes ∞, 0, 1, −1, 2 and 1/2. The largest individual denominator is 108. The **least common denominator is 216**. For example, the coefficient of product 94 in C[3,2] is −1/8, using one-based indices. The supplied scheme works over ℤ[1/6]. Choosing six distinct projective points in the [general construction](INTERPOLATION.md) gives the same upper bound over any field with at least five elements.

## Triangle construction

The ⟨4,4,6⟩ scheme uses 48 triangle products and 12 correction blocks of two products each. The two larger schemes append one or two copies of [the 115-product scheme from FastMatrixMultiplication](SOURCES.md#auxiliary-schemes) for ⟨4,4,10⟩. All three work over ℤ[1/2]. See [the construction and proof](CONSTRUCTION.md).

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨4,4,6⟩<br>[Current file](schemes/variants/4x4x6_m72_Q.json.gz) | **72** | 48 + 12 × 2 | [JSON](schemes/4x4x6_m72_Q.json) · [TXT](schemes/4x4x6_72.txt) · [Maple](catalogue/maple/4x4x6_rank72_tensor.mpl) |
| ⟨4,4,16⟩<br>[Current file](schemes/variants/4x4x16_m182_Q.json.gz) | **187** | 72 + 115 | [JSON](schemes/4x4x16_m187_Q.json) · [TXT](schemes/4x4x16_187.txt) · [Maple](catalogue/maple/4x4x16_rank187_tensor.mpl) |
| ⟨4,4,26⟩<br>[Current file](schemes/rebuilt/4x4x26_m297_Q.json.gz) | **302** | 72 + 115 + 115 | [JSON](schemes/4x4x26_m302_Q.json) · [TXT](schemes/4x4x26_302.txt) · [Maple](catalogue/maple/4x4x26_rank302_tensor.mpl) |

## Reproduction of the earlier constructions

The following commands compare the generated coefficients with the published files byte for byte. The first eight support `--out DIR` to recreate the directory structure elsewhere. The triangle generator writes its nine files directly into the specified output directory and by default reads the base text file for ⟨4,4,6⟩.

```sh
python3 construction/block_sums.py
python3 construction/grouped.py
python3 construction/shortened.py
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
