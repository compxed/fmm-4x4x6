# Exact matrix multiplication schemes for 586 formats

Bartosz Paprzycki · [Complete table](catalogue/README.md) · [CSV](catalogue/results.csv) · [MMC index](matmulcatalog-index.json) · [Independent verifier](verify.py) · [Sources](SOURCES.md)

Each scheme computes the product of an m × k matrix and a k × n matrix. We write its format as ⟨m,k,n⟩. Costs count products of two input forms. Additions and scalar multiplications by constants are excluded. The order of the inputs is preserved, so the schemes also work with matrix blocks.

**29 December 2026.** This release adds 392 formats and improves 42 of the [previous 194](https://github.com/compxed/fmm-4x4x6/tree/bb89c263f8e9908cbdce665dfc9e29af4e238a76). The other 152 counts are unchanged. [All 434 changes](catalogue/changes.csv) have complete MMC JSON, row-major TXT and Maple coefficients. New files are gzip-compressed. Old links still work. The [index](matmulcatalog-index.json) selects exactly one scheme per format.

The original ⟨4,4,6⟩ construction takes **72 products**, with 48 triangles and 12 pairs of correction products. [Proof and one-parameter family](CONSTRUCTION.md) · [Coefficients](schemes/4x4x6_m72_Q.json)

## Reductions by linear dependence

The largest reduction is **⟨20,28,32⟩ from 9652 to 9615**. Grouping proportional output factors first removes 28 products. Grouping proportional first-input factors next removes another 9. Reversing the order of the groups gives 9622. The final scheme uses only dyadic coefficients.

We first reduced four schemes in a collection of 202. The subsequent [survey of 504 distinct schemes](construction/dependencies/survey.csv) detected removable terms in 21 other formats. Eliminating them removed 141 products. Reusing the shorter schemes in [90 block sums](construction/block_sums/plan.json) improved eight more counts by a total of 37 and produced 82 additional formats. This gives 504 + 82 = 586. These are upper bounds. The rank survey does not prove optimality.

[Elimination rule and construction details](BLOCKS.md) · [All 25 certificates](construction/dependencies/eliminations.json) · [Replay](construction/dependencies/check.py)

| Format | Input | Result | Removed | Coefficients |
|---|---:|---:|---:|---|
| ⟨3,8,17⟩ | [298](schemes/3x8x17_m298_ZT.json) | **296** | 2 | [ZT JSON](schemes/3x8x17_m296_ZT.json.gz) |
| ⟨3,8,26⟩ | [458](schemes/3x8x26_m458_Q.json) | **456** | 2 | [Q JSON](schemes/3x8x26_m456_Q.json.gz) |
| ⟨3,8,31⟩ | [548](schemes/3x8x31_m548_Q.json) | **546** | 2 | [Q JSON](schemes/3x8x31_m546_Q.json.gz) |
| ⟨3,10,23⟩ | [501](schemes/3x10x23_m501_ZT.json) | **492** | 9 | [ZT JSON](schemes/3x10x23_m492_ZT.json.gz) |
| ⟨3,14,31⟩ | [925](schemes/3x14x31_m925_ZT.json) | **912** | 13 | [ZT JSON](schemes/3x14x31_m912_ZT.json.gz) |
| ⟨3,19,26⟩ | [1065](schemes/3x19x26_m1065_Q.json) | **1063** | 2 | [Q JSON](schemes/3x19x26_m1063_Q.json.gz) |
| ⟨4,8,19⟩ | [426](schemes/4x8x19_m426_ZT.json) | **419** | 7 | [ZT JSON](schemes/4x8x19_m419_ZT.json.gz) |
| ⟨4,10,21⟩ | [573](schemes/4x10x21_m573_ZT.json) | **570** | 3 | [ZT JSON](schemes/4x10x21_m570_ZT.json.gz) |
| ⟨5,6,13⟩ | [274](schemes/5x6x13_m274_ZT.json) | **270** · [matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | 4 | [ZT JSON](schemes/5x6x13_m270_ZT.json.gz) |
| ⟨5,10,23⟩ | [763](schemes/5x10x23_m763_ZT.json) | **754** | 9 | [ZT JSON](schemes/5x10x23_m754_ZT.json.gz) |
| ⟨5,12,25⟩ | [976](schemes/5x12x25_m976_ZT.json) | **972** | 4 | [ZT JSON](schemes/5x12x25_m972_ZT.json.gz) |
| ⟨5,13,26⟩ | [1122](schemes/5x13x26_m1122_ZT.json) | **1114** | 8 | [ZT JSON](schemes/5x13x26_m1114_ZT.json.gz) |
| ⟨6,7,15⟩ | [425](schemes/6x7x15_m425_ZT.json) | **420** · [matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | 5 | [ZT JSON](schemes/6x7x15_m420_ZT.json.gz) |
| ⟨7,8,17⟩ | [622](schemes/7x8x17_m622_ZT.json) | **616** | 6 | [ZT JSON](schemes/7x8x17_m616_ZT.json.gz) |
| ⟨7,14,31⟩ | [1881](schemes/7x14x31_m1881_ZT.json) | **1868** | 13 | [ZT JSON](schemes/7x14x31_m1868_ZT.json.gz) |
| ⟨9,10,21⟩ | [1178](schemes/9x10x21_m1178_ZT.json) | **1170** | 8 | [ZT JSON](schemes/9x10x21_m1170_ZT.json.gz) |
| ⟨10,11,23⟩ | [1549](schemes/10x11x23_m1549_ZT.json) | **1540** | 9 | [ZT JSON](schemes/10x11x23_m1540_ZT.json.gz) |
| ⟨11,11,23⟩ | [1700](schemes/11x11x23_m1700_ZT.json) | **1683** | 17 | [ZT JSON](schemes/11x11x23_m1683_ZT.json.gz) |
| ⟨13,13,31⟩ | [3073](construction/dependencies/inputs/13x13x31_m3073_Q.json.gz) | **3069** | 4 | [Q JSON](schemes/13x13x31_m3069_Q.json.gz) |
| ⟨13,14,29⟩ | [3106](schemes/13x14x29_m3106_ZT.json) | **3094** | 12 | [ZT JSON](schemes/13x14x29_m3094_ZT.json.gz) |
| ⟨13,16,25⟩ | [3058](construction/dependencies/inputs/13x16x25_m3058_Q.json.gz) | **3056** | 2 | [Q JSON](schemes/13x16x25_m3056_Q.json.gz) |
| ⟨5,28,29⟩ | [2595](construction/dependencies/inputs/5x28x29_m2595_Q.json.gz) | **2594** | 1 | [Q JSON](schemes/5x28x29_m2594_Q.json.gz) |
| ⟨7,26,27⟩ | [3030](construction/dependencies/inputs/7x26x27_m3030_Q.json.gz) | **3029** | 1 | [Q JSON](schemes/7x26x27_m3029_Q.json.gz) |
| ⟨13,13,32⟩ | [3172](construction/dependencies/inputs/13x13x32_m3172_Q.json.gz) | **3169** | 3 | [Q JSON](schemes/13x13x32_m3169_Q.json.gz) |
| ⟨20,28,32⟩ | [9652](construction/dependencies/inputs/20x28x32_m9652_Q.json.gz) | **9615** | 37 | [Q JSON](schemes/20x28x32_m9615_Q.json.gz) |

The input column names the particular scheme that was reduced. For ⟨13,13,32⟩ the earlier collection also contained a 3170-product scheme. The new count of 3169 improves that bound by one.

## Comparison

The [complete table](catalogue/README.md) uses the Lille index read on 29 December 2026 and a snapshot of verified exact noncommutative MMC entries over ℚ. All 578 formats with dimensions at most 32 improve both snapshot columns. Eight larger formats have no comparable row. [Sources and dates](SOURCES.md#comparison-snapshots) · [Proposed Lille patches](catalogue/README.md#proposed-lille-updates)

Counts of **270 for ⟨5,6,13⟩** and **420 for ⟨6,7,15⟩** match earlier results available in [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/commit/91f7a3312282ef0bb24837ebad02420166f21bb6). For **⟨7,7,15⟩** our archived ~~493~~ is superseded by [483 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json). The source links identify the collection hosting the coefficients. Comparisons with snapshots do not establish priority.

## Verification

Python 3.10 or later suffices. The verifier reads the coefficients directly, without running any generator. It accepts both compressed and ordinary files. To check a single case or reproduce all elementary reductions, run

~~~sh
python3 verify.py schemes/3x8x17_m296_ZT.json.gz
python3 construction/dependencies/check.py
sha256sum --quiet -c SHA256SUMS
~~~

For the full set use a little-endian host and a C++17 compiler with unsigned 128-bit integer support. The following commands verify the current 586 JSON files, reproduce 90 sums, and repeat the two rank surveys.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --mmc --kernel /tmp/fmm-check --jobs 3
python3 construction/block_sums/compose.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
~~~

There are **25,988,498,585** coefficient equations across the 586 current schemes. For each matrix unit A = Eᵢⱼ the target map sends row j of B to row i of C and zeros the other rows. After clearing denominators the verifier checks every residual exactly. The C++ kernel uses a modulus strictly larger than the [absolute bound](GRID.md#exact-verification) for each residual. For larger bounds the driver checks disjoint blocks or uses Python integers.

Run the following longer checks to include all three encodings, the 66 auxiliary files of the earlier release, its 42 retained predecessors, and the regression tests. The Maple check parses literal arrays without invoking Maple.

~~~sh
python3 verify.py --kernel /tmp/fmm-check --jobs 3 --seeds
python3 verify.py --history --kernel /tmp/fmm-check --jobs 3
FMM_TEST_KERNEL=/tmp/fmm-check python3 -m unittest discover -s tests -v
~~~

## Coefficient conventions

The [MMC format](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/PUBLISHING_SCHEMES.md) stores the dimensions in n and the product count in m. Rows of u, v and w describe input forms and the output weights of a single product. Integer coefficients are JSON integers. Fractions are strings such as "-1/8". The current index has 90 ternary (ZT), 22 other integer (Z), and 474 rational (Q) schemes. For Q it suffices that the least common denominator listed in the [CSV](catalogue/results.csv) is invertible.

| Factor | Shape | MMC JSON | Text |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` (column-major) | `i*n+l` (row-major) |

Text files have no header. Each line contains U, V and W concatenated in that order, all row-major, with whitespace-separated integers or fractions and no omitted zeroes. The [Lille files](catalogue/maple/) contain Maple triads with matrices U, V and the transpose of W. Each scheme also applies to permutations of the three dimensions by the symmetries of the matrix multiplication tensor.


To extract a specific TXT and Maple pair from the JSON, run the command below. Omitting the output option compares the reconstructed bytes with both stored files.

~~~sh
python3 construction/encode_blocks.py 11x11x23 --out extracted
~~~

## Construction history

The following sections document the earlier 194-format release. Where a count has since fallen, the new value links to the current coefficients. The other links, comparisons, constructions and group-specific verification commands in these sections refer to the earlier files. See the [complete table](catalogue/README.md) for all 586 current entries.

## Four block sums

| Format | Lille | MMC | Here | Products | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,10,16⟩ | 355 | 355 | **349** | 240 + 29 + 2 × 40 | [JSON](schemes/3x10x16_m349_Q.json) · [TXT](schemes/3x10x16_349.txt) · [Maple](catalogue/maple/3x10x16_rank349_tensor.mpl) |
| ⟨3,10,25⟩<br>[**Now 542**](schemes/3x10x25_m542_ZT.json.gz) | 555 | 555 | ~~549~~ | 200 + 349 | [JSON](schemes/3x10x25_m549_Q.json) · [TXT](schemes/3x10x25_549.txt) · [Maple](catalogue/maple/3x10x25_rank549_tensor.mpl) |
| ⟨3,11,25⟩ | 613 | 613 | **585** | 552 + 33 | [JSON](schemes/3x11x25_m585_ZT.json) · [TXT](schemes/3x11x25_585.txt) · [Maple](catalogue/maple/3x11x25_rank585_tensor.mpl) |
| ⟨3,21,25⟩<br>[**Now 1127**](schemes/3x21x25_m1127_ZT.json.gz) | 1158 | 1145 | ~~1134~~ | 549 + 585 | [JSON](schemes/3x21x25_m1134_Q.json) · [TXT](schemes/3x21x25_1134.txt) · [Maple](catalogue/maple/3x21x25_rank1134_tensor.mpl) |

For **349**, split the inner dimension into 7 + 3. The first part uses [240 products](schemes/3x7x16_240.txt). The second splits 16 columns into 4 + 6 + 6 and uses 29 + 40 + 40 products. For **549**, use [Aviv Orly’s 200-product scheme](SOURCES.md#four-block-sums) with its last two axes exchanged for the first 9 columns and the 349-product scheme for the remaining 16.

For **585**, append one column to the [552-product scheme](schemes/3x11x24_552.txt). The extra column costs 3 × 11 products. For **1134**, split the inner dimension into 10 + 11 and add the outputs of the 549- and 585-product schemes.

The 585-product scheme uses only 0 and ±1. The other three work over ℤ[1/2]. Run `python3 verify.py --block-sums` to check all 12 coefficient files independently. Run `python3 construction/block_sums.py` to reproduce them from the input schemes.

[Comparison CSV](catalogue/block_sums.csv) · [Construction](construction/block_sums.py) · [Input sources](SOURCES.md#four-block-sums) · [Lille patch](catalogue/block_sums.patch)

## Grouped products and three sums

The [190-format release](https://github.com/compxed/fmm-4x4x6/tree/241ad0a2dfcf6585c78b1e6fa1a383149b2c1b0b) added 36 formats. The largest decreases are 20 products each for ⟨8,13,17⟩ (1142 to **1122**) and ⟨8,13,18⟩ (1178 to **1158**). Seven of the 36 schemes have integer coefficients. All 36 are exact over ℚ.

[36 results as CSV](catalogue/grouped.csv) · [Construction](GROUPED.md) · [Block lengths](construction/grouped_plan.json) · [Lille patch](catalogue/grouped.patch) · [Verify these 36 schemes](GROUPED.md#verification)

The [75-product scheme for ⟨3,4,8⟩](construction/seeds/3x4x8_75_ZT.txt) gives 15 pairs and 15 triples of proportional factors. Each group multiplies two smaller matrices sized to its active rows and columns. For ⟨8,16,23⟩, eleven groups use the [73-product scheme](construction/seeds/3x4x8_73.txt) inside the 75-product construction.

The first 33 rows use this grouping directly. The last three append another product along the dimension of length eight. **Before** is the lowest count in the [comparison](SOURCES.md#grouped-products) after taking sums, tensor products and restrictions through dimension 32. The [CSV](catalogue/grouped.csv) gives the arithmetic and denominator for each row. Here Z marks integer coefficients and Q marks schemes with fractions.

| Format | Lille | MMC | Before | Here | Saved | Class | Coefficients |
|---|---:|---:|---:|---:|---:|:---:|---|
| ⟨8,9,22⟩ | 1005 | 994 | 994 | **989** | 5 | Q | [JSON](schemes/8x9x22_m989_Q.json) · [TXT](schemes/8x9x22_989.txt) · [Maple](catalogue/maple/8x9x22_rank989_tensor.mpl) |
| ⟨8,9,23⟩ | 1052 | 1029 | 1029 | **1020** | 9 | Q | [JSON](schemes/8x9x23_m1020_Q.json) · [TXT](schemes/8x9x23_1020.txt) · [Maple](catalogue/maple/8x9x23_rank1020_tensor.mpl) |
| ⟨8,9,25⟩ | 1134 | 1134 | 1122 | **1110** | 12 | Q | [JSON](schemes/8x9x25_m1110_Q.json) · [TXT](schemes/8x9x25_1110.txt) · [Maple](catalogue/maple/8x9x25_rank1110_tensor.mpl) |
| ⟨8,10,23⟩ | 1176 | 1168 | 1168 | **1163** | 5 | Q | [JSON](schemes/8x10x23_m1163_Q.json) · [TXT](schemes/8x10x23_1163.txt) · [Maple](catalogue/maple/8x10x23_rank1163_tensor.mpl) |
| ⟨8,13,17⟩ | 1143 | 1142 | 1142 | **1122** | 20 | Q | [JSON](schemes/8x13x17_m1122_Q.json) · [TXT](schemes/8x13x17_1122.txt) · [Maple](catalogue/maple/8x13x17_rank1122_tensor.mpl) |
| ⟨8,13,18⟩ | 1195 | 1178 | 1178 | **1158** | 20 | Q | [JSON](schemes/8x13x18_m1158_Q.json) · [TXT](schemes/8x13x18_1158.txt) · [Maple](catalogue/maple/8x13x18_rank1158_tensor.mpl) |
| ⟨8,13,19⟩ | 1273 | 1269 | 1269 | **1251** | 18 | Q | [JSON](schemes/8x13x19_m1251_Q.json) · [TXT](schemes/8x13x19_1251.txt) · [Maple](catalogue/maple/8x13x19_rank1251_tensor.mpl) |
| ⟨8,13,20⟩ | 1330 | 1316 | 1316 | **1307** | 9 | Q | [JSON](schemes/8x13x20_m1307_Q.json) · [TXT](schemes/8x13x20_1307.txt) · [Maple](catalogue/maple/8x13x20_rank1307_tensor.mpl) |
| ⟨8,14,18⟩ | 1274 | 1258 | 1258 | **1254** | 4 | Q | [JSON](schemes/8x14x18_m1254_Q.json) · [TXT](schemes/8x14x18_1254.txt) · [Maple](catalogue/maple/8x14x18_rank1254_tensor.mpl) |
| ⟨8,14,23⟩ | 1626 | 1610 | 1610 | **1603** | 7 | Q | [JSON](schemes/8x14x23_m1603_Q.json) · [TXT](schemes/8x14x23_1603.txt) · [Maple](catalogue/maple/8x14x23_rank1603_tensor.mpl) |
| ⟨8,14,24⟩ | 1678 | 1653 | 1653 | **1645** | 8 | Z | [JSON](schemes/8x14x24_m1645_Z.json) · [TXT](schemes/8x14x24_1645.txt) · [Maple](catalogue/maple/8x14x24_rank1645_tensor.mpl) |
| ⟨8,14,28⟩ | 1946 | 1920 | 1920 | **1916** | 4 | Q | [JSON](schemes/8x14x28_m1916_Q.json) · [TXT](schemes/8x14x28_1916.txt) · [Maple](catalogue/maple/8x14x28_rank1916_tensor.mpl) |
| ⟨8,15,17⟩ | 1294 | 1284 | 1284 | **1275** | 9 | Q | [JSON](schemes/8x15x17_m1275_Q.json) · [TXT](schemes/8x15x17_1275.txt) · [Maple](catalogue/maple/8x15x17_rank1275_tensor.mpl) |
| ⟨8,15,19⟩ | 1434 | 1427 | 1427 | **1422** | 5 | Q | [JSON](schemes/8x15x19_m1422_Q.json) · [TXT](schemes/8x15x19_1422.txt) · [Maple](catalogue/maple/8x15x19_rank1422_tensor.mpl) |
| ⟨8,15,22⟩ | 1644 | 1623 | 1623 | **1622** | 1 | Z | [JSON](schemes/8x15x22_m1622_Z.json) · [TXT](schemes/8x15x22_1622.txt) · [Maple](catalogue/maple/8x15x22_rank1622_tensor.mpl) |
| ⟨8,15,23⟩ | 1713 | 1686 | 1686 | **1683** | 3 | Z | [JSON](schemes/8x15x23_m1683_Z.json) · [TXT](schemes/8x15x23_1683.txt) · [Maple](catalogue/maple/8x15x23_rank1683_tensor.mpl) |
| ⟨8,15,25⟩ | 1846 | 1818 | 1818 | **1815** | 3 | Z | [JSON](schemes/8x15x25_m1815_Z.json) · [TXT](schemes/8x15x25_1815.txt) · [Maple](catalogue/maple/8x15x25_rank1815_tensor.mpl) |
| ⟨8,16,17⟩<br>[**Now 1344**](schemes/8x16x17_m1344_Q.json.gz) | 1358 | 1352 | 1352 | ~~1346~~ | 6 | Q | [JSON](schemes/8x16x17_m1346_Q.json) · [TXT](schemes/8x16x17_1346.txt) · [Maple](catalogue/maple/8x16x17_rank1346_tensor.mpl) |
| ⟨8,16,23⟩ | 1823 | 1803 | 1803 | **1802** | 1 | Q | [JSON](schemes/8x16x23_m1802_Q.json) · [TXT](schemes/8x16x23_1802.txt) · [Maple](catalogue/maple/8x16x23_rank1802_tensor.mpl) |
| ⟨8,16,27⟩ | 2072 | 2072 | 2072 | **2070** | 2 | Q | [JSON](schemes/8x16x27_m2070_Q.json) · [TXT](schemes/8x16x27_2070.txt) · [Maple](catalogue/maple/8x16x27_rank2070_tensor.mpl) |
| ⟨8,17,20⟩ | 1672 | 1666 | 1666 | **1664** | 2 | Z | [JSON](schemes/8x17x20_m1664_Z.json) · [TXT](schemes/8x17x20_1664.txt) · [Maple](catalogue/maple/8x17x20_rank1664_tensor.mpl) |
| ⟨8,17,21⟩ | 1769 | 1757 | 1757 | **1740** | 17 | Q | [JSON](schemes/8x17x21_m1740_Q.json) · [TXT](schemes/8x17x21_1740.txt) · [Maple](catalogue/maple/8x17x21_rank1740_tensor.mpl) |
| ⟨8,17,23⟩ | 1946 | 1923 | 1923 | **1915** | 8 | Q | [JSON](schemes/8x17x23_m1915_Q.json) · [TXT](schemes/8x17x23_1915.txt) · [Maple](catalogue/maple/8x17x23_rank1915_tensor.mpl) |
| ⟨8,17,27⟩ | 2277 | 2241 | 2241 | **2226** | 15 | Q | [JSON](schemes/8x17x27_m2226_Q.json) · [TXT](schemes/8x17x27_2226.txt) · [Maple](catalogue/maple/8x17x27_rank2226_tensor.mpl) |
| ⟨8,17,28⟩ | 2345 | 2311 | 2311 | **2295** | 16 | Q | [JSON](schemes/8x17x28_m2295_Q.json) · [TXT](schemes/8x17x28_2295.txt) · [Maple](catalogue/maple/8x17x28_rank2295_tensor.mpl) |
| ⟨8,18,22⟩ | 1925 | 1924 | 1914 | **1911** | 3 | Q | [JSON](schemes/8x18x22_m1911_Q.json) · [TXT](schemes/8x18x22_1911.txt) · [Maple](catalogue/maple/8x18x22_rank1911_tensor.mpl) |
| ⟨8,19,20⟩ | 1870 | 1850 | 1848 | **1847** | 1 | Z | [JSON](schemes/8x19x20_m1847_Z.json) · [TXT](schemes/8x19x20_1847.txt) · [Maple](catalogue/maple/8x19x20_rank1847_tensor.mpl) |
| ⟨8,19,32⟩ | 2958 | 2916 | 2916 | **2915** | 1 | Q | [JSON](schemes/8x19x32_m2915_Q.json) · [TXT](schemes/8x19x32_2915.txt) · [Maple](catalogue/maple/8x19x32_rank2915_tensor.mpl) |
| ⟨8,21,21⟩ | 2156 | 2142 | 2142 | **2130** | 12 | Q | [JSON](schemes/8x21x21_m2130_Q.json) · [TXT](schemes/8x21x21_2130.txt) · [Maple](catalogue/maple/8x21x21_rank2130_tensor.mpl) |
| ⟨8,21,28⟩ | 2823 | 2793 | 2793 | **2790** | 3 | Z | [JSON](schemes/8x21x28_m2790_Z.json) · [TXT](schemes/8x21x28_2790.txt) · [Maple](catalogue/maple/8x21x28_rank2790_tensor.mpl) |
| ⟨8,21,32⟩ | 3210 | 3179 | 3179 | **3165** | 14 | Q | [JSON](schemes/8x21x32_m3165_Q.json) · [TXT](schemes/8x21x32_3165.txt) · [Maple](catalogue/maple/8x21x32_rank3165_tensor.mpl) |
| ⟨8,24,27⟩ | 3074 | 3057 | 3057 | **3045** | 12 | Q | [JSON](schemes/8x24x27_m3045_Q.json) · [TXT](schemes/8x24x27_3045.txt) · [Maple](catalogue/maple/8x24x27_rank3045_tensor.mpl) |
| ⟨8,25,27⟩ | 3204 | 3204 | 3204 | **3201** | 3 | Q | [JSON](schemes/8x25x27_m3201_Q.json) · [TXT](schemes/8x25x27_3201.txt) · [Maple](catalogue/maple/8x25x27_rank3201_tensor.mpl) |
| ⟨16,17,24⟩<br>[**Now 3711**](schemes/16x17x24_m3711_Q.json.gz) | 3750 | 3752 | 3737 | ~~3731~~ | 6 | Q | [JSON](schemes/16x17x24_m3731_Q.json) · [TXT](schemes/16x17x24_3731.txt) · [Maple](catalogue/maple/16x17x24_rank3731_tensor.mpl) |
| ⟨19,20,28⟩ | 5834 | 5855 | 5762 | **5761** | 1 | Q | [JSON](schemes/19x20x28_m5761_Q.json) · [TXT](schemes/19x20x28_5761.txt) · [Maple](catalogue/maple/19x20x28_rank5761_tensor.mpl) |
| ⟨21,21,28⟩ | 6685 | 6685 | 6597 | **6592** | 5 | Q | [JSON](schemes/21x21x28_m6592_Q.json) · [TXT](schemes/21x21x28_6592.txt) · [Maple](catalogue/maple/21x21x28_rank6592_tensor.mpl) |

For ⟨8,24,27⟩ the [3027-product entry](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section27/8x24x27-r3027-metaflip_2026-1563230.json) is specific to the field with two elements. The comparison over ℚ is 3057 to **3045**.

## Three revised bounds

The [154-format release](https://github.com/compxed/fmm-4x4x6/tree/1ce33e0f60624e3b8111c04b0cba498095faa308) added **18 formats** and lowered **three earlier bounds**. Each of the 21 schemes has full TXT, MMC JSON and Maple coefficients. The [construction](SHORTENED.md) uses dual bases to identify blocks that can be multiplied at a smaller size. For ⟨9,24,26⟩ six of the 80 blocks cost 30 products each instead of 40, bringing the total to **3140**.

[Three revisions](#three-revised-bounds) · [18 additions](#eighteen-additional-formats) · [21 results as CSV](catalogue/shortened.csv) · [Construction plan](construction/shortened_plan.json) · [Lille patch](catalogue/shortened.patch)

The [earlier release](https://github.com/compxed/fmm-4x4x6/tree/a275ea506180f52ed01badd5bd4354420a3bb2f1/schemes) used 3200 products for each of these formats. The **Before** column in this table and the next gives the best count from the [comparison data](SOURCES.md#shortened-blocks) before the shortened block construction.

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨9,23,27⟩<br>[**Now 3168**](schemes/9x23x27_m3168_Q.json.gz) | 3280 | 3231 | 3200 | ~~3172~~ | 73 × 40 + 7 × 36 | [JSON](schemes/9x23x27_m3172_Q.json) · [TXT](schemes/9x23x27_3172.txt) · [Maple](catalogue/maple/9x23x27_rank3172_tensor.mpl) |
| ⟨9,24,26⟩ | 3236 | 3204 | 3200 | **3140** | 74 × 40 + 6 × 30 | [JSON](schemes/9x24x26_m3140_Q.json) · [TXT](schemes/9x24x26_3140.txt) · [Maple](catalogue/maple/9x24x26_rank3140_tensor.mpl) |
| ⟨12,17,27⟩ | 3219 | 3206 | 3200 | **3144** | 66 × 40 + 14 × 36 | [JSON](schemes/12x17x27_m3144_Q.json) · [TXT](schemes/12x17x27_3144.txt) · [Maple](catalogue/maple/12x17x27_rank3144_tensor.mpl) |

## Eighteen additional formats

Fifteen use shortened blocks directly. The other three extend ⟨9,24,26⟩ by a sum. The two ternary schemes in this group for ⟨13,14,32⟩ and ⟨14,14,31⟩ use only 0, 1 and −1. The [CSV](catalogue/shortened.csv) lists the least common denominator for every scheme in this update.

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨5,28,30⟩<br>[**Now 2658**](schemes/5x28x30_m2658_Q.json.gz) | 2721 | 2665 | 2665 | ~~2660~~ | 20 × 94 + 12 × 65 | [JSON](schemes/5x28x30_m2660_Q.json) · [TXT](schemes/5x28x30_2660.txt) · [Maple](catalogue/maple/5x28x30_rank2660_tensor.mpl) |
| ⟨7,9,27⟩<br>[**Now 1089**](schemes/7x9x27_m1089_Q.json.gz) | 1109 | 1100 | 1100 | ~~1098~~ | 9 × 80 + 6 × 63 | [JSON](schemes/7x9x27_m1098_Q.json) · [TXT](schemes/7x9x27_1098.txt) · [Maple](catalogue/maple/7x9x27_rank1098_tensor.mpl) |
| ⟨7,12,27⟩ | 1434 | 1427 | 1427 | **1416** | 9 × 104 + 6 × 80 | [JSON](schemes/7x12x27_m1416_Q.json) · [TXT](schemes/7x12x27_1416.txt) · [Maple](catalogue/maple/7x12x27_rank1416_tensor.mpl) |
| ⟨7,16,27⟩<br>[**Now 1884**](schemes/7x16x27_m1884_Q.json.gz) | 1935 | 1890 | 1890 | ~~1888~~ | 12 × 104 + 8 × 80 | [JSON](schemes/7x16x27_m1888_Q.json) · [TXT](schemes/7x16x27_1888.txt) · [Maple](catalogue/maple/7x16x27_rank1888_tensor.mpl) |
| ⟨7,27,27⟩ | 3123 | 3123 | 3123 | **3117** | 9 × 225 + 6 × 182 | [JSON](schemes/7x27x27_m3117_Q.json) · [TXT](schemes/7x27x27_3117.txt) · [Maple](catalogue/maple/7x27x27_rank3117_tensor.mpl) |
| ⟨8,11,27⟩ | 1476 | 1471 | 1471 | **1464** | 11 × 104 + 4 × 80 | [JSON](schemes/8x11x27_m1464_Q.json) · [TXT](schemes/8x11x27_1464.txt) · [Maple](catalogue/maple/8x11x27_rank1464_tensor.mpl) |
| ⟨9,24,25⟩ | 3120 | 3073 | 3073 | **3068** | 74 × 40 + 6 × 18 | [JSON](schemes/9x24x25_m3068_Q.json) · [TXT](schemes/9x24x25_3068.txt) · [Maple](catalogue/maple/9x24x25_rank3068_tensor.mpl) |
| ⟨9,25,26⟩<br>[**Now 3355**](schemes/9x25x26_m3355_Q.json.gz) | 3449 | 3387 | 3387 | ~~3374~~ | 3140 + 234 | [JSON](schemes/9x25x26_m3374_Q.json) · [TXT](schemes/9x25x26_3374.txt) · [Maple](catalogue/maple/9x25x26_rank3374_tensor.mpl) |
| ⟨9,26,26⟩ | 3581 | 3522 | 3522 | **3487** | 3140 + 347 | [JSON](schemes/9x26x26_m3487_Q.json) · [TXT](schemes/9x26x26_3487.txt) · [Maple](catalogue/maple/9x26x26_rank3487_tensor.mpl) |
| ⟨9,26,32⟩ | 4348 | 4299 | 4299 | **4298** | 3140 + 1158 | [JSON](schemes/9x26x32_m4298_Q.json) · [TXT](schemes/9x26x32_4298.txt) · [Maple](catalogue/maple/9x26x32_rank4298_tensor.mpl) |
| ⟨11,18,27⟩<br>[**Now 3120**](schemes/11x18x27_m3120_Q.json.gz) | 3183 | 3136 | 3132 | ~~3130~~ | 73 × 40 + 7 × 30 | [JSON](schemes/11x18x27_m3130_Q.json) · [TXT](schemes/11x18x27_3130.txt) · [Maple](catalogue/maple/11x18x27_rank3130_tensor.mpl) |
| ⟨12,18,25⟩<br>[**Now 3042**](schemes/12x18x25_m3042_Q.json.gz) | 3101 | 3073 | 3073 | ~~3068~~ | 74 × 40 + 6 × 18 | [JSON](schemes/12x18x25_m3068_Q.json) · [TXT](schemes/12x18x25_3068.txt) · [Maple](catalogue/maple/12x18x25_rank3068_tensor.mpl) |
| ⟨12,18,26⟩ | 3228 | 3204 | 3195 | **3140** | 74 × 40 + 6 × 30 | [JSON](schemes/12x18x26_m3140_Q.json) · [TXT](schemes/12x18x26_3140.txt) · [Maple](catalogue/maple/12x18x26_rank3140_tensor.mpl) |
| ⟨13,14,32⟩<br>[**Now 3355**](schemes/13x14x32_m3355_Q.json.gz) | 3519 | 3443 | 3443 | ~~3403~~ | 473 × 7 + 23 × 4 | [JSON](schemes/13x14x32_m3403_ZT.json) · [TXT](schemes/13x14x32_3403.txt) · [Maple](catalogue/maple/13x14x32_rank3403_tensor.mpl) |
| ⟨14,14,31⟩<br>[**Now 3433**](schemes/14x14x31_m3433_ZT.json.gz) | 3575 | 3552 | 3472 | ~~3463~~ | 493 × 7 + 3 × 4 | [JSON](schemes/14x14x31_m3463_ZT.json) · [TXT](schemes/14x14x31_3463.txt) · [Maple](catalogue/maple/14x14x31_rank3463_tensor.mpl) |
| ⟨16,18,20⟩ | 3328 | 3300 | 3300 | **3294** | 42 × 63 + 12 × 54 | [JSON](schemes/16x18x20_m3294_Q.json) · [TXT](schemes/16x18x20_3294.txt) · [Maple](catalogue/maple/16x18x20_rank3294_tensor.mpl) |
| ⟨16,18,26⟩ | 4305 | 4240 | 4240 | **4230** | 74 × 54 + 6 × 39 | [JSON](schemes/16x18x26_m4230_Q.json) · [TXT](schemes/16x18x26_4230.txt) · [Maple](catalogue/maple/16x18x26_rank4230_tensor.mpl) |
| ⟨16,24,29⟩ | 6145 | 6145 | 6145 | **6078** | 42 × 115 + 12 × 104 | [JSON](schemes/16x24x29_m6078_Q.json) · [TXT](schemes/16x24x29_6078.txt) · [Maple](catalogue/maple/16x24x29_rank6078_tensor.mpl) |

## The 80-product grid and its consequences

The [⟨3,4,9⟩ scheme](GRID.md) uses 48 node pairs, 24 block pairs and eight mixed pairs. The following tables list 63 schemes from this construction. The three restrictions improved in the [latest revision](#three-revised-bounds) appear above.

[63 results as CSV](catalogue/grid.csv) · [Grid plan](construction/grid_plan.json) · [Lille patch](catalogue/grid.patch)

### Six earlier revisions

The **Before** column in the next four tables gives the best count obtained from the comparison data before adding 80. For the six revisions it equals our earlier count. For the remaining 57 additions it includes [external schemes](SOURCES.md#grid-comparisons) and their consequences under splitting, restriction and tensor products through dimension 32.

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨3,4,9⟩ | 83 | 83 | 82 | **80** | 48 + 24 + 8 | [JSON](schemes/3x4x9_m80_Q.json) · [TXT](schemes/3x4x9_80.txt) · [Maple](catalogue/maple/3x4x9_rank80_tensor.mpl) |
| ⟨3,9,28⟩ | 560 | 560 | 555 | **553** | 80 + 473 | [JSON](schemes/3x9x28_m553_Q.json) · [TXT](schemes/3x9x28_553.txt) · [Maple](catalogue/maple/3x9x28_rank553_tensor.mpl) |
| ⟨4,9,23⟩ | 575 | 569 | 562 | **560** | 80 + 480 | [JSON](schemes/4x9x23_m560_Q.json) · [TXT](schemes/4x9x23_560.txt) · [Maple](catalogue/maple/4x9x23_rank560_tensor.mpl) |
| ⟨9,24,27⟩ | 3320 | 3318 | 3280 | **3200** | 40 × 80 | [JSON](schemes/9x24x27_m3200_Q.json) · [TXT](schemes/9x24x27_3200.txt) · [Maple](catalogue/maple/9x24x27_rank3200_tensor.mpl) |
| ⟨9,26,27⟩ | 3683 | 3643 | 3640 | **3560** | 147 + 213 + 3200 | [JSON](schemes/9x26x27_m3560_Q.json) · [TXT](schemes/9x26x27_3560.txt) · [Maple](catalogue/maple/9x26x27_rank3560_tensor.mpl) |
| ⟨12,18,27⟩ | 3320 | 3318 | 3280 | **3200** | 40 × 80 | [JSON](schemes/12x18x27_m3200_Q.json) · [TXT](schemes/12x18x27_3200.txt) · [Maple](catalogue/maple/12x18x27_rank3200_tensor.mpl) |

The 80-product scheme works over ℚ and over rings where 2, 3, 5, 7 and 31 are invertible. The [earlier scheme with 82 products](https://github.com/compxed/fmm-4x4x6/blob/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2/schemes/3x4x9_m82_Q.json) remains available for characteristics 5, 7 and 31. See the [denominators for these 63 schemes](catalogue/grid.csv).

### Smallest dimension 3

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨3,4,11⟩ | 101 | 101 | 101 | **100** | 20 + 80 | [JSON](schemes/3x4x11_m100_Q.json) · [TXT](schemes/3x4x11_100.txt) · [Maple](catalogue/maple/3x4x11_rank100_tensor.mpl) |
| ⟨3,4,15⟩ | 136 | 136 | 136 | **134** | 54 + 80 | [JSON](schemes/3x4x15_m134_Q.json) · [TXT](schemes/3x4x15_134.txt) · [Maple](catalogue/maple/3x4x15_rank134_tensor.mpl) |
| ⟨3,4,16⟩ | 146 | 146 | 144 | **143** | 63 + 80 | [JSON](schemes/3x4x16_m143_Q.json) · [TXT](schemes/3x4x16_143.txt) · [Maple](catalogue/maple/3x4x16_rank143_tensor.mpl) |
| ⟨3,4,19⟩ | 171 | 171 | 171 | **170** | 80 + 90 | [JSON](schemes/3x4x19_m170_Q.json) · [TXT](schemes/3x4x19_170.txt) · [Maple](catalogue/maple/3x4x19_rank170_tensor.mpl) |
| ⟨3,4,21⟩ | 189 | 189 | 189 | **188** | 54 + 134 | [JSON](schemes/3x4x21_m188_Q.json) · [TXT](schemes/3x4x21_188.txt) · [Maple](catalogue/maple/3x4x21_rank188_tensor.mpl) |
| ⟨3,4,22⟩ | 199 | 198 | 198 | **197** | 54 + 143 | [JSON](schemes/3x4x22_m197_Q.json) · [TXT](schemes/3x4x22_197.txt) · [Maple](catalogue/maple/3x4x22_rank197_tensor.mpl) |
| ⟨3,4,23⟩ | 209 | 207 | 207 | **206** | 63 + 143 | [JSON](schemes/3x4x23_m206_Q.json) · [TXT](schemes/3x4x23_206.txt) · [Maple](catalogue/maple/3x4x23_rank206_tensor.mpl) |
| ⟨3,8,9⟩ | 162 | 162 | 162 | **160** | 80 + 80 | [JSON](schemes/3x8x9_m160_Q.json) · [TXT](schemes/3x8x9_160.txt) · [Maple](catalogue/maple/3x8x9_rank160_tensor.mpl) |
| ⟨3,8,26⟩<br>[**Now 456**](schemes/3x8x26_m456_Q.json.gz) | 466 | 463 | 460 | ~~458~~ | 160 + 298 | [JSON](schemes/3x8x26_m458_Q.json) · [TXT](schemes/3x8x26_458.txt) · [Maple](catalogue/maple/3x8x26_rank458_tensor.mpl) |
| ⟨3,9,9⟩ | 183 | 183 | 183 | **182** | 80 + 102 | [JSON](schemes/3x9x9_m182_Q.json) · [TXT](schemes/3x9x9_182.txt) · [Maple](catalogue/maple/3x9x9_rank182_tensor.mpl) |
| ⟨3,9,11⟩ | 222 | 222 | 222 | **221** | 80 + 141 | [JSON](schemes/3x9x11_m221_Q.json) · [TXT](schemes/3x9x11_221.txt) · [Maple](catalogue/maple/3x9x11_rank221_tensor.mpl) |
| ⟨3,9,15⟩ | 302 | 302 | 301 | **299** | 134 + 165 | [JSON](schemes/3x9x15_m299_Q.json) · [TXT](schemes/3x9x15_299.txt) · [Maple](catalogue/maple/3x9x15_rank299_tensor.mpl) |
| ⟨3,9,19⟩ | 381 | 381 | 381 | **379** | 80 + 299 | [JSON](schemes/3x9x19_m379_Q.json) · [TXT](schemes/3x9x19_379.txt) · [Maple](catalogue/maple/3x9x19_rank379_tensor.mpl) |
| ⟨3,9,32⟩ | 640 | 640 | 635 | **633** | 80 + 553 | [JSON](schemes/3x9x32_m633_Q.json) · [TXT](schemes/3x9x32_633.txt) · [Maple](catalogue/maple/3x9x32_rank633_tensor.mpl) |
| ⟨3,10,21⟩ | 468 | 468 | 462 | **461** | 188 + 273 | [JSON](schemes/3x10x21_m461_Q.json) · [TXT](schemes/3x10x21_461.txt) · [Maple](catalogue/maple/3x10x21_rank461_tensor.mpl) |
| ⟨3,11,16⟩ | 394 | 393 | 384 | **383** | 143 + 240 | [JSON](schemes/3x11x16_m383_Q.json) · [TXT](schemes/3x11x16_383.txt) · [Maple](catalogue/maple/3x11x16_rank383_tensor.mpl) |
| ⟨3,11,19⟩ | 467 | 466 | 460 | **459** | 76 + 383 | [JSON](schemes/3x11x19_m459_Q.json) · [TXT](schemes/3x11x19_459.txt) · [Maple](catalogue/maple/3x11x19_rank459_tensor.mpl) |
| ⟨3,11,22⟩ | 540 | 540 | 532 | **531** | 148 + 383 | [JSON](schemes/3x11x22_m531_Q.json) · [TXT](schemes/3x11x22_531.txt) · [Maple](catalogue/maple/3x11x22_rank531_tensor.mpl) |
| ⟨3,11,28⟩ | 688 | 686 | 653 | **652** | 100 + 552 | [JSON](schemes/3x11x28_m652_Q.json) · [TXT](schemes/3x11x28_652.txt) · [Maple](catalogue/maple/3x11x28_rank652_tensor.mpl) |
| ⟨3,14,15⟩ | 469 | 468 | 466 | **464** | 134 + 330 | [JSON](schemes/3x14x15_m464_Q.json) · [TXT](schemes/3x14x15_464.txt) · [Maple](catalogue/maple/3x14x15_rank464_tensor.mpl) |
| ⟨3,15,23⟩<br>[**Now 747**](schemes/3x15x23_m747_Q.json.gz) | 769 | 763 | 756 | ~~755~~ | 206 + 549 | [JSON](schemes/3x15x23_m755_Q.json) · [TXT](schemes/3x15x23_755.txt) · [Maple](catalogue/maple/3x15x23_rank755_tensor.mpl) |
| ⟨3,15,28⟩ | 934 | 927 | 902 | **900** | 134 + 766 | [JSON](schemes/3x15x28_m900_Q.json) · [TXT](schemes/3x15x28_900.txt) · [Maple](catalogue/maple/3x15x28_rank900_tensor.mpl) |
| ⟨3,16,18⟩ | 640 | 639 | 624 | **623** | 143 + 480 | [JSON](schemes/3x16x18_m623_Q.json) · [TXT](schemes/3x16x18_623.txt) · [Maple](catalogue/maple/3x16x18_rank623_tensor.mpl) |
| ⟨3,16,25⟩ | 889 | 880 | 864 | **863** | 143 + 720 | [JSON](schemes/3x16x25_m863_Q.json) · [TXT](schemes/3x16x25_863.txt) · [Maple](catalogue/maple/3x16x25_rank863_tensor.mpl) |
| ⟨3,16,28⟩ | 995 | 989 | 960 | **959** | 143 + 816 | [JSON](schemes/3x16x28_m959_Q.json) · [TXT](schemes/3x16x28_959.txt) · [Maple](catalogue/maple/3x16x28_rank959_tensor.mpl) |
| ⟨3,18,19⟩ | 760 | 756 | 744 | **743** | 120 + 623 | [JSON](schemes/3x18x19_m743_Q.json) · [TXT](schemes/3x18x19_743.txt) · [Maple](catalogue/maple/3x18x19_rank743_tensor.mpl) |
| ⟨3,18,20⟩ | 800 | 786 | 784 | **783** | 160 + 623 | [JSON](schemes/3x18x20_m783_Q.json) · [TXT](schemes/3x18x20_783.txt) · [Maple](catalogue/maple/3x18x20_rank783_tensor.mpl) |
| ⟨3,18,22⟩ | 880 | 876 | 864 | **863** | 120 + 743 | [JSON](schemes/3x18x22_m863_Q.json) · [TXT](schemes/3x18x22_863.txt) · [Maple](catalogue/maple/3x18x22_rank863_tensor.mpl) |
| ⟨3,18,23⟩<br>[**Now 896**](schemes/3x18x23_m896_Q.json.gz) | 920 | 906 | 899 | ~~898~~ | 275 + 623 | [JSON](schemes/3x18x23_m898_Q.json) · [TXT](schemes/3x18x23_898.txt) · [Maple](catalogue/maple/3x18x23_rank898_tensor.mpl) |
| ⟨3,18,28⟩ | 1120 | 1103 | 1073 | **1072** | 420 + 652 | [JSON](schemes/3x18x28_m1072_Q.json) · [TXT](schemes/3x18x28_1072.txt) · [Maple](catalogue/maple/3x18x28_rank1072_tensor.mpl) |
| ⟨3,18,31⟩<br>[**Now 1189**](schemes/3x18x31_m1189_Q.json.gz) | 1240 | 1223 | 1193 | ~~1192~~ | 120 + 1072 | [JSON](schemes/3x18x31_m1192_Q.json) · [TXT](schemes/3x18x31_1192.txt) · [Maple](catalogue/maple/3x18x31_rank1192_tensor.mpl) |
| ⟨3,19,26⟩<br>[**Now 1063**](schemes/3x19x26_m1063_Q.json.gz) | 1098 | 1086 | 1067 | ~~1065~~ | 458 + 607 | [JSON](schemes/3x19x26_m1065_Q.json) · [TXT](schemes/3x19x26_1065.txt) · [Maple](catalogue/maple/3x19x26_rank1065_tensor.mpl) |
| ⟨3,19,28⟩<br>[**Now 1144**](schemes/3x19x28_m1144_Q.json.gz) | 1183 | 1162 | 1147 | ~~1146~~ | 170 + 976 | [JSON](schemes/3x19x28_m1146_Q.json) · [TXT](schemes/3x19x28_1146.txt) · [Maple](catalogue/maple/3x19x28_rank1146_tensor.mpl) |
| ⟨3,20,21⟩ | 934 | 921 | 909 | **908** | 188 + 720 | [JSON](schemes/3x20x21_m908_Q.json) · [TXT](schemes/3x20x21_908.txt) · [Maple](catalogue/maple/3x20x21_rank908_tensor.mpl) |
| ⟨3,22,28⟩ | 1365 | 1331 | 1302 | **1301** | 197 + 1104 | [JSON](schemes/3x22x28_m1301_Q.json) · [TXT](schemes/3x22x28_1301.txt) · [Maple](catalogue/maple/3x22x28_rank1301_tensor.mpl) |
| ⟨3,23,28⟩ | 1419 | 1396 | 1380 | **1379** | 420 + 959 | [JSON](schemes/3x23x28_m1379_Q.json) · [TXT](schemes/3x23x28_1379.txt) · [Maple](catalogue/maple/3x23x28_rank1379_tensor.mpl) |
| ⟨3,24,32⟩ | 1672 | 1659 | 1627 | **1625** | 633 + 992 | [JSON](schemes/3x24x32_m1625_Q.json) · [TXT](schemes/3x24x32_1625.txt) · [Maple](catalogue/maple/3x24x32_rank1625_tensor.mpl) |

### Smallest dimension 4

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨4,7,9⟩ | 185 | 185 | 185 | **184** | 80 + 104 | [JSON](schemes/4x7x9_m184_Q.json) · [TXT](schemes/4x7x9_184.txt) · [Maple](catalogue/maple/4x7x9_rank184_tensor.mpl) |
| ⟨4,7,17⟩ | 346 | 346 | 346 | **345** | 161 + 184 | [JSON](schemes/4x7x17_m345_Q.json) · [TXT](schemes/4x7x17_345.txt) · [Maple](catalogue/maple/4x7x17_rank345_tensor.mpl) |
| ⟨4,9,27⟩ | 673 | 667 | 665 | **664** | 80 + 584 | [JSON](schemes/4x9x27_m664_Q.json) · [TXT](schemes/4x9x27_664.txt) · [Maple](catalogue/maple/4x9x27_rank664_tensor.mpl) |
| ⟨4,15,23⟩ | 912 | 904 | 904 | **902** | 134 + 768 | [JSON](schemes/4x15x23_m902_Q.json) · [TXT](schemes/4x15x23_902.txt) · [Maple](catalogue/maple/4x15x23_rank902_tensor.mpl) |
| ⟨4,19,27⟩ | 1353 | 1319 | 1319 | **1318** | 170 + 1148 | [JSON](schemes/4x19x27_m1318_Q.json) · [TXT](schemes/4x19x27_1318.txt) · [Maple](catalogue/maple/4x19x27_rank1318_tensor.mpl) |
| ⟨4,21,27⟩ | 1440 | 1438 | 1438 | **1437** | 188 + 1249 | [JSON](schemes/4x21x27_m1437_Q.json) · [TXT](schemes/4x21x27_1437.txt) · [Maple](catalogue/maple/4x21x27_rank1437_tensor.mpl) |

### Smallest dimension at least 8

| Format | Lille | MMC | Before | Here | Products | Coefficients |
|---|---:|---:|---:|---:|---|---|
| ⟨8,9,27⟩<br>[**Now 1185**](schemes/8x9x27_m1185_Q.json.gz) | 1224 | 1215 | 1212 | ~~1200~~ | 15 × 80 | [JSON](schemes/8x9x27_m1200_Q.json) · [TXT](schemes/8x9x27_1200.txt) · [Maple](catalogue/maple/8x9x27_rank1200_tensor.mpl) |
| ⟨9,11,27⟩<br>[**Now 1616**](schemes/9x11x27_m1616_Q.json.gz) | 1672 | 1646 | 1622 | ~~1621~~ | 221 + 1400 | [JSON](schemes/9x11x27_m1621_Q.json) · [TXT](schemes/9x11x27_1621.txt) · [Maple](catalogue/maple/9x11x27_rank1621_tensor.mpl) |
| ⟨9,24,29⟩ | 3576 | 3548 | 3548 | **3520** | 320 + 3200 | [JSON](schemes/9x24x29_m3520_Q.json) · [TXT](schemes/9x24x29_3520.txt) · [Maple](catalogue/maple/9x24x29_rank3520_tensor.mpl) |
| ⟨9,25,27⟩<br>[**Now 3398**](schemes/9x25x27_m3398_Q.json.gz) | 3563 | 3491 | 3491 | ~~3443~~ | 243 + 3200 | [JSON](schemes/9x25x27_m3443_Q.json) · [TXT](schemes/9x25x27_3443.txt) · [Maple](catalogue/maple/9x25x27_rank3443_tensor.mpl) |
| ⟨9,27,27⟩ | 3861 | 3776 | 3776 | **3736** | 536 + 3200 | [JSON](schemes/9x27x27_m3736_Q.json) · [TXT](schemes/9x27x27_3736.txt) · [Maple](catalogue/maple/9x27x27_rank3736_tensor.mpl) |
| ⟨9,27,29⟩<br>[**Now 4004**](schemes/9x27x29_m4004_Q.json.gz) | 4053 | 4020 | 4020 | ~~4018~~ | 818 + 3200 | [JSON](schemes/9x27x29_m4018_Q.json) · [TXT](schemes/9x27x29_4018.txt) · [Maple](catalogue/maple/9x27x29_rank4018_tensor.mpl) |
| ⟨9,27,32⟩<br>[**Now 4385**](schemes/9x27x32_m4385_Q.json.gz) | 4443 | 4420 | 4420 | ~~4400~~ | 1200 + 3200 | [JSON](schemes/9x27x32_m4400_Q.json) · [TXT](schemes/9x27x32_4400.txt) · [Maple](catalogue/maple/9x27x32_rank4400_tensor.mpl) |
| ⟨12,18,29⟩ | 3588 | 3540 | 3540 | **3515** | 315 + 3200 | [JSON](schemes/12x18x29_m3515_Q.json) · [TXT](schemes/12x18x29_3515.txt) · [Maple](catalogue/maple/12x18x29_rank3515_tensor.mpl) |
| ⟨12,20,27⟩ | 3744 | 3677 | 3677 | **3668** | 468 + 3200 | [JSON](schemes/12x20x27_m3668_Q.json) · [TXT](schemes/12x20x27_3668.txt) · [Maple](catalogue/maple/12x20x27_rank3668_tensor.mpl) |
| ⟨14,18,27⟩ | 3960 | 3906 | 3906 | **3884** | 684 + 3200 | [JSON](schemes/14x18x27_m3884_Q.json) · [TXT](schemes/14x18x27_3884.txt) · [Maple](catalogue/maple/14x18x27_rank3884_tensor.mpl) |
| ⟨16,18,27⟩ | 4420 | 4395 | 4392 | **4320** | 54 × 80 | [JSON](schemes/16x18x27_m4320_Q.json) · [TXT](schemes/16x18x27_4320.txt) · [Maple](catalogue/maple/16x18x27_rank4320_tensor.mpl) |
| ⟨16,21,27⟩ | 5205 | 5090 | 5090 | **5040** | 63 × 80 | [JSON](schemes/16x21x27_m5040_Q.json) · [TXT](schemes/16x21x27_5040.txt) · [Maple](catalogue/maple/16x21x27_rank5040_tensor.mpl) |
| ⟨16,27,27⟩ | 6450 | 6408 | 6408 | **6400** | 80 × 80 | [JSON](schemes/16x27x27_m6400_Q.json) · [TXT](schemes/16x27x27_6400.txt) · [Maple](catalogue/maple/16x27x27_rank6400_tensor.mpl) |
| ⟨21,27,27⟩ | 8316 | 8316 | 8249 | **8248** | 1437 + 6811 | [JSON](schemes/21x27x27_m8248_Q.json) · [TXT](schemes/21x27x27_8248.txt) · [Maple](catalogue/maple/21x27x27_rank8248_tensor.mpl) |

## Two node grids and five column sums

The [two node grids](NODE_GRIDS.md) give **360 products for ⟨4,5,25⟩** and **614 for ⟨4,6,36⟩**. Five more bounds follow by splitting columns. All seven work over ℤ[1/30]. Run `python3 verify.py --nodes` to check the 21 files or `python3 construction/nodes.py` to reconstruct them from the nodes and five small schemes.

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

## Two improved bounds

The [63-format release](https://github.com/compxed/fmm-4x4x6/tree/f0d25a1973b94a02bfe33f10b7bf646207bc1a19) added [15 formats](#fifteen-additional-formats) and improved two of the [earlier 48](https://github.com/compxed/fmm-4x4x6/tree/5ae3458153f9d9330105cb0b271511e0b532f2b0). Run `python3 verify.py --restrictions` to check those 17 schemes.

| Format | Lille | MMC | Here | Change from the previous release | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,8,31⟩<br>[**Now 546**](schemes/3x8x31_m546_Q.json.gz) | 554 | 553 | ~~548~~ | 550 → 548 by [column split](CYCLIC.md#three-sums), 298 + 250 | [JSON](schemes/3x8x31_m548_Q.json) · [TXT](schemes/3x8x31_548.txt) · [Maple](catalogue/maple/3x8x31_rank548_tensor.mpl) |
| ⟨11,11,23⟩<br>[**Now 1683**](schemes/11x11x23_m1683_ZT.json.gz) | 1708 | 1707 | ~~1700~~ | 1701 → 1700 by [five restrictions](CYCLIC.md#structured-restrictions) of ⟨12,12,26⟩ | [JSON](schemes/11x11x23_m1700_ZT.json) · [TXT](schemes/11x11x23_1700.txt) · [Maple](catalogue/maple/11x11x23_rank1700_tensor.mpl) |

For **⟨3,8,31⟩** the first 17 columns use the 298-product scheme below. The last 14 use [Aviv Orly’s 250-product scheme](SOURCES.md#auxiliary-schemes). The sum has least common denominator 64 and works over ℤ[1/2].

For **⟨11,11,23⟩**, the successive counts are 2171 → 2132 → 1966 → 1835 → 1704 → 1700. Its coefficients are all −1, 0 or 1.

## Fifteen additional formats

All 15 use only −1, 0 and 1 and work over any associative ring. Starting with the cyclic parent, each letter reduces a dimension by one. The letters `a`, `b` and `c` refer to the first, second and third dimensions, respectively. See [the restriction maps and merging rule](CYCLIC.md#structured-restrictions) or [the exact steps](construction/restrictions.py).

| Format | Lille | MMC | Here | Parent / steps | Coefficients |
|---|---:|---:|---:|---|---|
| ⟨3,8,17⟩<br>[**Now 296**](schemes/3x8x17_m296_ZT.json.gz) | 304 | 303 | ~~298~~ | ⟨4,9,20⟩ / abccc | [JSON](schemes/3x8x17_m298_ZT.json) · [TXT](schemes/3x8x17_298.txt) · [Maple](catalogue/maple/3x8x17_rank298_tensor.mpl) |
| ⟨3,10,23⟩<br>[**Now 492**](schemes/3x10x23_m492_ZT.json.gz) | 512 | 512 | ~~501~~ | ⟨3,11,24⟩ / bc | [JSON](schemes/3x10x23_m501_ZT.json) · [TXT](schemes/3x10x23_501.txt) · [Maple](catalogue/maple/3x10x23_rank501_tensor.mpl) |
| ⟨3,14,31⟩<br>[**Now 912**](schemes/3x14x31_m912_ZT.json.gz) | 967 | 966 | ~~925~~ | ⟨3,15,32⟩ / bc | [JSON](schemes/3x14x31_m925_ZT.json) · [TXT](schemes/3x14x31_925.txt) · [Maple](catalogue/maple/3x14x31_rank925_tensor.mpl) |
| ⟨4,8,19⟩<br>[**Now 419**](schemes/4x8x19_m419_ZT.json.gz) | 430 | 430 | ~~426~~ | ⟨4,9,20⟩ / bc | [JSON](schemes/4x8x19_m426_ZT.json) · [TXT](schemes/4x8x19_426.txt) · [Maple](catalogue/maple/4x8x19_rank426_tensor.mpl) |
| ⟨4,10,21⟩<br>[**Now 570**](schemes/4x10x21_m570_ZT.json.gz) | 579 | 579 | ~~573~~ | ⟨5,11,24⟩ / bcacc | [JSON](schemes/4x10x21_m573_ZT.json) · [TXT](schemes/4x10x21_573.txt) · [Maple](catalogue/maple/4x10x21_rank573_tensor.mpl) |
| ⟨5,6,13⟩<br>[**Now 270**](schemes/5x6x13_m270_ZT.json.gz)<br>Earlier version<br>[**270** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | 278 | 278 | ~~274~~ | ⟨6,6,14⟩ / ac | [JSON](schemes/5x6x13_m274_ZT.json) · [TXT](schemes/5x6x13_274.txt) · [Maple](catalogue/maple/5x6x13_rank274_tensor.mpl) |
| ⟨5,10,23⟩<br>[**Now 754**](schemes/5x10x23_m754_ZT.json.gz) | 787 | 780 | ~~763~~ | ⟨5,11,24⟩ / bc | [JSON](schemes/5x10x23_m763_ZT.json) · [TXT](schemes/5x10x23_763.txt) · [Maple](catalogue/maple/5x10x23_rank763_tensor.mpl) |
| ⟨5,12,25⟩<br>[**Now 972**](schemes/5x12x25_m972_ZT.json.gz) | 996 | 989 | ~~976~~ | ⟨6,13,28⟩ / abccc | [JSON](schemes/5x12x25_m976_ZT.json) · [TXT](schemes/5x12x25_976.txt) · [Maple](catalogue/maple/5x12x25_rank976_tensor.mpl) |
| ⟨5,13,26⟩<br>[**Now 1114**](schemes/5x13x26_m1114_ZT.json.gz) | 1134 | 1130 | ~~1122~~ | ⟨6,13,28⟩ / acc | [JSON](schemes/5x13x26_m1122_ZT.json) · [TXT](schemes/5x13x26_1122.txt) · [Maple](catalogue/maple/5x13x26_rank1122_tensor.mpl) |
| ⟨6,7,15⟩<br>[**Now 420**](schemes/6x7x15_m420_ZT.json.gz)<br>Earlier version<br>[**420** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | 430 | 429 | ~~425~~ | ⟨7,7,16⟩ / ac | [JSON](schemes/6x7x15_m425_ZT.json) · [TXT](schemes/6x7x15_425.txt) · [Maple](catalogue/maple/6x7x15_rank425_tensor.mpl) |
| ⟨7,8,17⟩<br>[**Now 616**](schemes/7x8x17_m616_ZT.json.gz) | 635 | 636 | ~~622~~ | ⟨8,8,18⟩ / ac | [JSON](schemes/7x8x17_m622_ZT.json) · [TXT](schemes/7x8x17_622.txt) · [Maple](catalogue/maple/7x8x17_rank622_tensor.mpl) |
| ⟨7,14,31⟩<br>[**Now 1868**](schemes/7x14x31_m1868_ZT.json.gz) | 1958 | 1901 | ~~1881~~ | ⟨7,15,32⟩ / bc | [JSON](schemes/7x14x31_m1881_ZT.json) · [TXT](schemes/7x14x31_1881.txt) · [Maple](catalogue/maple/7x14x31_rank1881_tensor.mpl) |
| ⟨9,10,21⟩<br>[**Now 1170**](schemes/9x10x21_m1170_ZT.json.gz) | 1184 | 1181 | ~~1178~~ | ⟨10,10,22⟩ / ac | [JSON](schemes/9x10x21_m1178_ZT.json) · [TXT](schemes/9x10x21_1178.txt) · [Maple](catalogue/maple/9x10x21_rank1178_tensor.mpl) |
| ⟨10,11,23⟩<br>[**Now 1540**](schemes/10x11x23_m1540_ZT.json.gz) | 1575 | 1566 | ~~1549~~ | ⟨11,11,24⟩ / ac | [JSON](schemes/10x11x23_m1549_ZT.json) · [TXT](schemes/10x11x23_1549.txt) · [Maple](catalogue/maple/10x11x23_rank1549_tensor.mpl) |
| ⟨13,14,29⟩<br>[**Now 3094**](schemes/13x14x29_m3094_ZT.json.gz) | 3181 | 3149 | ~~3106~~ | ⟨14,14,30⟩ / ac | [JSON](schemes/13x14x29_m3106_ZT.json) · [TXT](schemes/13x14x29_3106.txt) · [Maple](catalogue/maple/13x14x29_rank3106_tensor.mpl) |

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
| ⟨7,7,15⟩<br>**Superseded**<br>[**483** products](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json) | 507 | 503 | ~~493~~ | ⟨7,7,16⟩, 496 products | [JSON](schemes/7x7x15_m493_ZT.json) · [TXT](schemes/7x7x15_493.txt) · [Maple](catalogue/maple/7x7x15_rank493_tensor.mpl) |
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
| ⟨3,8,32⟩<br>[**Now 564**](schemes/3x8x32_m564_Q.json.gz) | 573 | 570 | ~~566~~ | ⟨3,8,36⟩ − 4 col. | 2, 3, 5, 7 | [JSON](schemes/3x8x32_m566_Q.json) · [TXT](schemes/3x8x32_566.txt) · [Maple](catalogue/maple/3x8x32_rank566_tensor.mpl) |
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

## Credits and scope

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions here. [Smirnov's 2023 algorithm](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication) uses 73 products for ⟨4,4,6⟩. The 48-product square algorithm studied by [Dumas, Pernet and Sedoglavic](https://arxiv.org/abs/2506.13242) motivated the triangle construction. See [sources and notices](SOURCES.md) for comparison data, the auxiliary schemes and applicable notices.
