# Grid weights, sums and pair elimination

The [current ⟨3,19,28⟩ coefficients](../../schemes/rebuilt/3x19x28_m1130_Q.json.gz) use updated inner blocks. The 74 entries here preserve the original release.

[All 74 results](results.csv) · [JSON index](matmulcatalog-index.json) · [Recipes](recipes.json) · [Block inputs](blocks.json) · [Pair ranks](independence.csv) · [Full catalogue](../../catalogue/README.md)

There are 16 lower product counts, one additional format and 57 sparser selections at equal counts. The reference is the [preceding repository index](https://github.com/compxed/fmm-4x4x6/blob/d543d96aee976887a74cfda410a5e7051ae29f3c/matmulcatalog-index.json). These are explicit upper bounds. The catalogue makes no claim of optimality or priority.

## The two grids

Both 80-product grids for ⟨3,4,9⟩ have least common denominator 6. The [sparse input](../edge_groups/inputs/3x4x9_80_sparse.txt) has 1,226 nonzero entries across U, V and W. The [practical input](../grid_variants/inputs/3x4x9_m80_practical.json) has 1,415 and allows an extra pair of proportional factors to be grouped. The [selected scheme](../../schemes/variants/3x4x9_m80_Q.json.gz) uses the sparse weights. The [original 80-product file](../../schemes/3x4x9_m80_Q.json) is retained for the [original derivation](../../GRID.md).

We compared both grids on 66 existing formats. Holding the block plans fixed, the sparse grid gave fewer nonzero coefficients in all 66. After allowing changes to the plans, 3 of the 66 used fewer products, 41 used sparser coefficients at the same count and 22 kept their existing files. The tables also cover 30 results from additional block plans, sums and eliminations. In ⟨16,27,27⟩ the outer grid uses the practical weights and the inner grid uses the sparse weights. The combination costs 6,398 products. Sparsity alone does not determine execution time.

## Pair elimination

A change of coordinates can expose relations between the factors of different blocks. For each term write its three factors as Uᵢ, Vᵢ and Wᵢ. If ∑ᵢ hᵢ Uᵢ ⊗ Vᵢ = 0 and hₚ = 1, replace Wᵢ with Wᵢ − hᵢWₚ for every i ≠ p and drop term p. The change to the full tensor is zero. The same rule works cyclically for V ⊗ W and W ⊗ U. Removing zero factors and combining proportional terms can save further products.

* In ⟨9,23,27⟩ there are 18 independent W ⊗ U relations among the 3,168 terms. Simplification removes 21 terms in all, leaving **3,147**.
* In ⟨9,35,35⟩ the inner coordinates expose 28 W ⊗ U relations. The complete reduction removes 35 products and leaves **6,193**.
* In ⟨16,29,35⟩ a second pass finds three V ⊗ W relations and leaves **8,866**.

Twelve lower counts use ⟨3,4,9⟩ within the construction. Three others apply pair elimination to the [grouped ⟨2,3,4⟩ schemes](../grouped_234/README.md). For ⟨3,14,15⟩ two copies of [⟨3,7,15⟩](../../catalogue/README.md#dimension-3) give 231 + 231 = 462 products by a direct sum.

For each of the 74 results the three matrices of pair columns have full column rank modulo 1,000,000,007. All denominators are invertible modulo this prime. A maximal minor nonzero modulo the prime is nonzero over the rationals. This rules out another direct elimination on these fixed pairs. Changing the block plan may create new dependencies.

## Reproduction

Run from the repository root with Python 3.10 or later. The reconstruction checks each stored relation over the rationals and compares decompressed JSON byte for byte. It accepts a list of formats or defaults to all 74. The independent verifier checks all ordered Brent equations directly from the files. There are 3,314,363,850 equations per encoding.

~~~sh
python3 construction/family_349/rebuild.py 3x4x9 9x23x27
python3 construction/family_349/rebuild.py
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --family-349 --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-349-mmc --kernel /tmp/fmm-check --jobs 3
g++ -std=c++17 -O3 construction/family_349/pair_rank.cpp -o /tmp/fmm-pairs
python3 construction/family_349/ranks.py --kernel /tmp/fmm-pairs --jobs 2
~~~

The [manifest](results.csv) lists repository-relative paths, a hash of each stored JSON file and hashes of the three decoded files. The [recipes](recipes.json) give the final plans and sparse rational relations. The block and relation indices start at zero. The [block plan](blocks.json) pins direct inputs by SHA-256. See [sources and notices](../../SOURCES.md) for the other block libraries and attribution. The [licensing notice](../../NOTICE.md) covers data and code.

## Reading the tables

LCM denotes the least common denominator of all entries of the three factors. It must be invertible in the coefficient ring. Nonzeros count the nonzero entries across all three factors. For ⟨9,35,35⟩, ⟨11,35,35⟩, ⟨11,36,36⟩ and ⟨12,35,35⟩ the lower count has a larger LCM. For ⟨11,36,36⟩ the selected scheme requires 2, 3 and 5 to be invertible. The [alternative with denominator 4](../../schemes/11x36x36_m7944_Q.json.gz) needs only 2.

## Lower product counts

| Format | Products | LCM | Nonzeros | Coefficients |
|---|---:|---:|---:|---|
| ⟨3,14,15⟩ | **462** | 1 | 5,956 | [JSON](../../schemes/3x14x15_m462_ZT.json.gz) · [TXT](../../schemes/3x14x15_462.txt.gz) · [Maple](../../catalogue/maple/3x14x15_rank462_tensor.mpl.gz) |
| ⟨9,23,26⟩ | **3086** | 24 | 469,866 | [JSON](../../schemes/9x23x26_m3086_Q.json.gz) · [TXT](../../schemes/9x23x26_3086.txt.gz) · [Maple](../../catalogue/maple/9x23x26_rank3086_tensor.mpl.gz) |
| ⟨9,23,27⟩ | **3147** | 24 | 468,743 | [JSON](../../schemes/9x23x27_m3147_Q.json.gz) · [TXT](../../schemes/9x23x27_3147.txt.gz) · [Maple](../../catalogue/maple/9x23x27_rank3147_tensor.mpl.gz) |
| ⟨9,35,35⟩ | **6193** | 36 | 627,493 | [JSON](../../schemes/9x35x35_m6193_Q.json.gz) · [TXT](../../schemes/9x35x35_6193.txt.gz) · [Maple](../../catalogue/maple/9x35x35_rank6193_tensor.mpl.gz) |
| ⟨11,16,35⟩ | **3619** | 360 | 351,692 | [JSON](../../schemes/11x16x35_m3619_Q.json.gz) · [TXT](../../schemes/11x16x35_3619.txt.gz) · [Maple](../../catalogue/maple/11x16x35_rank3619_tensor.mpl.gz) |
| ⟨11,16,36⟩ | **3680** | 360 | 376,326 | [JSON](../../schemes/11x16x36_m3680_Q.json.gz) · [TXT](../../schemes/11x16x36_3680.txt.gz) · [Maple](../../catalogue/maple/11x16x36_rank3680_tensor.mpl.gz) |
| ⟨11,35,35⟩ | **7655** | 8 | 1,165,948 | [JSON](../../schemes/11x35x35_m7655_Q.json.gz) · [TXT](../../schemes/11x35x35_7655.txt.gz) · [Maple](../../catalogue/maple/11x35x35_rank7655_tensor.mpl.gz) |
| ⟨11,36,36⟩ | **7943** | 720 | 882,587 | [JSON](../../schemes/11x36x36_m7943_Q.json.gz) · [TXT](../../schemes/11x36x36_7943.txt.gz) · [Maple](../../catalogue/maple/11x36x36_rank7943_tensor.mpl.gz) |
| ⟨12,17,26⟩ | **3074** | 48 | 318,579 | [JSON](../../schemes/12x17x26_m3074_Q.json.gz) · [TXT](../../schemes/12x17x26_3074.txt.gz) · [Maple](../../catalogue/maple/12x17x26_rank3074_tensor.mpl.gz) |
| ⟨12,17,27⟩ | **3137** | 48 | 342,979 | [JSON](../../schemes/12x17x27_m3137_Q.json.gz) · [TXT](../../schemes/12x17x27_3137.txt.gz) · [Maple](../../catalogue/maple/12x17x27_rank3137_tensor.mpl.gz) |
| ⟨12,17,35⟩ | **4127** | 24 | 339,062 | [JSON](../../schemes/12x17x35_m4127_Q.json.gz) · [TXT](../../schemes/12x17x35_4127.txt.gz) · [Maple](../../catalogue/maple/12x17x35_rank4127_tensor.mpl.gz) |
| ⟨12,32,35⟩ | **7320** | 4 | 693,516 | [JSON](../../schemes/12x32x35_m7320_Q.json.gz) · [TXT](../../schemes/12x32x35_7320.txt.gz) · [Maple](../../catalogue/maple/12x32x35_rank7320_tensor.mpl.gz) |
| ⟨12,35,35⟩ | **8041** | 8 | 1,210,838 | [JSON](../../schemes/12x35x35_m8041_Q.json.gz) · [TXT](../../schemes/12x35x35_8041.txt.gz) · [Maple](../../catalogue/maple/12x35x35_rank8041_tensor.mpl.gz) |
| ⟨15,16,35⟩ | **4763** | 6 | 298,769 | [JSON](../../schemes/15x16x35_m4763_Q.json.gz) · [TXT](../../schemes/15x16x35_4763.txt.gz) · [Maple](../../catalogue/maple/15x16x35_rank4763_tensor.mpl.gz) |
| ⟨16,29,35⟩ | **8866** | 360 | 861,881 | [JSON](../../schemes/16x29x35_m8866_Q.json.gz) · [TXT](../../schemes/16x29x35_8866.txt.gz) · [Maple](../../catalogue/maple/16x29x35_rank8866_tensor.mpl.gz) |
| ⟨16,29,36⟩ | **9016** | 360 | 910,048 | [JSON](../../schemes/16x29x36_m9016_Q.json.gz) · [TXT](../../schemes/16x29x36_9016.txt.gz) · [Maple](../../catalogue/maple/16x29x36_rank9016_tensor.mpl.gz) |

## Additional format

The sum of ⟨9,23,27⟩ and a permutation of ⟨8,9,23⟩ costs 3,147 + 1,020 = 4,167 products.

| Format | Products | LCM | Nonzeros | Coefficients |
|---|---:|---:|---:|---|
| ⟨9,23,35⟩ | **4167** | 24 | 518,416 | [JSON](../../schemes/9x23x35_m4167_Q.json.gz) · [TXT](../../schemes/9x23x35_4167.txt.gz) · [Maple](../../catalogue/maple/9x23x35_rank4167_tensor.mpl.gz) |

## Equal counts with sparser coefficients

In 38 of the 57 selections the common denominator is also smaller.

| Format | Products | LCM | Nonzeros | Coefficients |
|---|---:|---:|---:|---|
| ⟨3,4,9⟩ | **80** | 6 | 1,226 | [JSON](../../schemes/variants/3x4x9_m80_Q.json.gz) · [TXT](../../schemes/variants/3x4x9_80.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x9_rank80_tensor.mpl.gz) |
| ⟨3,4,11⟩ | **100** | 6 | 1,362 | [JSON](../../schemes/variants/3x4x11_m100_Q.json.gz) · [TXT](../../schemes/variants/3x4x11_100.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x11_rank100_tensor.mpl.gz) |
| ⟨3,4,15⟩ | **134** | 6 | 2,052 | [JSON](../../schemes/variants/3x4x15_m134_Q.json.gz) · [TXT](../../schemes/variants/3x4x15_134.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x15_rank134_tensor.mpl.gz) |
| ⟨3,4,16⟩ | **143** | 6 | 1,961 | [JSON](../../schemes/variants/3x4x16_m143_Q.json.gz) · [TXT](../../schemes/variants/3x4x16_143.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x16_rank143_tensor.mpl.gz) |
| ⟨3,4,19⟩ | **170** | 12 | 2,237 | [JSON](../../schemes/variants/3x4x19_m170_Q.json.gz) · [TXT](../../schemes/variants/3x4x19_170.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x19_rank170_tensor.mpl.gz) |
| ⟨3,4,21⟩ | **188** | 6 | 2,878 | [JSON](../../schemes/variants/3x4x21_m188_Q.json.gz) · [TXT](../../schemes/variants/3x4x21_188.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x21_rank188_tensor.mpl.gz) |
| ⟨3,4,22⟩ | **197** | 6 | 2,787 | [JSON](../../schemes/variants/3x4x22_m197_Q.json.gz) · [TXT](../../schemes/variants/3x4x22_197.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x22_rank197_tensor.mpl.gz) |
| ⟨3,4,23⟩ | **206** | 6 | 2,696 | [JSON](../../schemes/variants/3x4x23_m206_Q.json.gz) · [TXT](../../schemes/variants/3x4x23_206.txt.gz) · [Maple](../../catalogue/maple/variants/3x4x23_rank206_tensor.mpl.gz) |
| ⟨3,8,9⟩ | **160** | 6 | 2,452 | [JSON](../../schemes/variants/3x8x9_m160_Q.json.gz) · [TXT](../../schemes/variants/3x8x9_160.txt.gz) · [Maple](../../catalogue/maple/variants/3x8x9_rank160_tensor.mpl.gz) |
| ⟨3,9,9⟩ | **182** | 6 | 2,275 | [JSON](../../schemes/variants/3x9x9_m182_Q.json.gz) · [TXT](../../schemes/variants/3x9x9_182.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x9_rank182_tensor.mpl.gz) |
| ⟨3,9,11⟩ | **221** | 6 | 2,583 | [JSON](../../schemes/variants/3x9x11_m221_Q.json.gz) · [TXT](../../schemes/variants/3x9x11_221.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x11_rank221_tensor.mpl.gz) |
| ⟨3,9,15⟩ | **299** | 60 | 4,159 | [JSON](../../schemes/variants/3x9x15_m299_Q.json.gz) · [TXT](../../schemes/variants/3x9x15_299.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x15_rank299_tensor.mpl.gz) |
| ⟨3,9,19⟩ | **379** | 60 | 5,385 | [JSON](../../schemes/variants/3x9x19_m379_Q.json.gz) · [TXT](../../schemes/variants/3x9x19_379.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x19_rank379_tensor.mpl.gz) |
| ⟨3,9,28⟩ | **553** | 60 | 9,830 | [JSON](../../schemes/variants/3x9x28_m553_Q.json.gz) · [TXT](../../schemes/variants/3x9x28_553.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x28_rank553_tensor.mpl.gz) |
| ⟨3,9,32⟩ | **633** | 60 | 11,056 | [JSON](../../schemes/variants/3x9x32_m633_Q.json.gz) · [TXT](../../schemes/variants/3x9x32_633.txt.gz) · [Maple](../../catalogue/maple/variants/3x9x32_rank633_tensor.mpl.gz) |
| ⟨3,10,21⟩ | **461** | 60 | 6,682 | [JSON](../../schemes/variants/3x10x21_m461_Q.json.gz) · [TXT](../../schemes/variants/3x10x21_461.txt.gz) · [Maple](../../catalogue/maple/variants/3x10x21_rank461_tensor.mpl.gz) |
| ⟨3,11,16⟩ | **383** | 6 | 5,187 | [JSON](../../schemes/variants/3x11x16_m383_Q.json.gz) · [TXT](../../schemes/variants/3x11x16_383.txt.gz) · [Maple](../../catalogue/maple/variants/3x11x16_rank383_tensor.mpl.gz) |
| ⟨3,11,28⟩ | **652** | 6 | 11,372 | [JSON](../../schemes/variants/3x11x28_m652_Q.json.gz) · [TXT](../../schemes/variants/3x11x28_652.txt.gz) · [Maple](../../catalogue/maple/variants/3x11x28_rank652_tensor.mpl.gz) |
| ⟨3,15,28⟩ | **900** | 6 | 15,340 | [JSON](../../schemes/variants/3x15x28_m900_Q.json.gz) · [TXT](../../schemes/variants/3x15x28_900.txt.gz) · [Maple](../../catalogue/maple/variants/3x15x28_rank900_tensor.mpl.gz) |
| ⟨3,16,18⟩ | **623** | 6 | 8,413 | [JSON](../../schemes/variants/3x16x18_m623_Q.json.gz) · [TXT](../../schemes/variants/3x16x18_623.txt.gz) · [Maple](../../catalogue/maple/variants/3x16x18_rank623_tensor.mpl.gz) |
| ⟨3,18,28⟩ | **1072** | 420 | 17,606 | [JSON](../../schemes/variants/3x18x28_m1072_Q.json.gz) · [TXT](../../schemes/variants/3x18x28_1072.txt.gz) · [Maple](../../catalogue/maple/variants/3x18x28_rank1072_tensor.mpl.gz) |
| ⟨3,19,28⟩ | **1130** | 12 | 57,292 | [JSON](../../schemes/variants/3x19x28_m1130_Q.json.gz) · [TXT](../../schemes/variants/3x19x28_1130.txt.gz) · [Maple](../../catalogue/maple/variants/3x19x28_rank1130_tensor.mpl.gz) |
| ⟨3,22,28⟩ | **1301** | 6 | 22,807 | [JSON](../../schemes/variants/3x22x28_m1301_Q.json.gz) · [TXT](../../schemes/variants/3x22x28_1301.txt.gz) · [Maple](../../catalogue/maple/variants/3x22x28_rank1301_tensor.mpl.gz) |
| ⟨4,7,9⟩ | **184** | 120 | 2,895 | [JSON](../../schemes/variants/4x7x9_m184_Q.json.gz) · [TXT](../../schemes/variants/4x7x9_184.txt.gz) · [Maple](../../catalogue/maple/variants/4x7x9_rank184_tensor.mpl.gz) |
| ⟨4,9,23⟩ | **560** | 6 | 9,488 | [JSON](../../schemes/variants/4x9x23_m560_Q.json.gz) · [TXT](../../schemes/variants/4x9x23_560.txt.gz) · [Maple](../../catalogue/maple/variants/4x9x23_rank560_tensor.mpl.gz) |
| ⟨4,9,27⟩ | **664** | 120 | 11,157 | [JSON](../../schemes/variants/4x9x27_m664_Q.json.gz) · [TXT](../../schemes/variants/4x9x27_664.txt.gz) · [Maple](../../catalogue/maple/variants/4x9x27_rank664_tensor.mpl.gz) |
| ⟨4,15,23⟩ | **902** | 6 | 43,720 | [JSON](../../schemes/variants/4x15x23_m902_Q.json.gz) · [TXT](../../schemes/variants/4x15x23_902.txt.gz) · [Maple](../../catalogue/maple/variants/4x15x23_rank902_tensor.mpl.gz) |
| ⟨4,19,27⟩ | **1318** | 12 | 191,192 | [JSON](../../schemes/variants/4x19x27_m1318_Q.json.gz) · [TXT](../../schemes/variants/4x19x27_1318.txt.gz) · [Maple](../../catalogue/maple/variants/4x19x27_rank1318_tensor.mpl.gz) |
| ⟨4,21,27⟩ | **1437** | 8562 | 429,936 | [JSON](../../schemes/variants/4x21x27_m1437_Q.json.gz) · [TXT](../../schemes/variants/4x21x27_1437.txt.gz) · [Maple](../../catalogue/maple/variants/4x21x27_rank1437_tensor.mpl.gz) |
| ⟨6,8,36⟩ | **1116** | 12 | 29,940 | [JSON](../../schemes/variants/6x8x36_m1116_Q.json.gz) · [TXT](../../schemes/variants/6x8x36_1116.txt.gz) · [Maple](../../catalogue/maple/variants/6x8x36_rank1116_tensor.mpl.gz) |
| ⟨6,16,34⟩ | **2000** | 12 | 76,940 | [JSON](../../schemes/variants/6x16x34_m2000_Q.json.gz) · [TXT](../../schemes/variants/6x16x34_2000.txt.gz) · [Maple](../../catalogue/maple/variants/6x16x34_rank2000_tensor.mpl.gz) |
| ⟨6,16,36⟩ | **2072** | 12 | 82,596 | [JSON](../../schemes/variants/6x16x36_m2072_Q.json.gz) · [TXT](../../schemes/variants/6x16x36_2072.txt.gz) · [Maple](../../catalogue/maple/variants/6x16x36_rank2072_tensor.mpl.gz) |
| ⟨6,20,35⟩ | **2512** | 12 | 217,250 | [JSON](../../schemes/variants/6x20x35_m2512_Q.json.gz) · [TXT](../../schemes/variants/6x20x35_2512.txt.gz) · [Maple](../../catalogue/maple/variants/6x20x35_rank2512_tensor.mpl.gz) |
| ⟨8,9,35⟩ | **1568** | 6 | 52,654 | [JSON](../../schemes/variants/8x9x35_m1568_Q.json.gz) · [TXT](../../schemes/variants/8x9x35_1568.txt.gz) · [Maple](../../catalogue/maple/variants/8x9x35_rank1568_tensor.mpl.gz) |
| ⟨8,9,36⟩ | **1598** | 6 | 54,603 | [JSON](../../schemes/variants/8x9x36_m1598_Q.json.gz) · [TXT](../../schemes/variants/8x9x36_1598.txt.gz) · [Maple](../../catalogue/maple/variants/8x9x36_rank1598_tensor.mpl.gz) |
| ⟨9,24,25⟩ | **3064** | 24 | 366,697 | [JSON](../../schemes/variants/9x24x25_m3064_Q.json.gz) · [TXT](../../schemes/variants/9x24x25_3064.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x25_rank3064_tensor.mpl.gz) |
| ⟨9,24,26⟩ | **3138** | 24 | 377,463 | [JSON](../../schemes/variants/9x24x26_m3138_Q.json.gz) · [TXT](../../schemes/variants/9x24x26_3138.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x26_rank3138_tensor.mpl.gz) |
| ⟨9,24,27⟩ | **3200** | 24 | 408,384 | [JSON](../../schemes/variants/9x24x27_m3200_Q.json.gz) · [TXT](../../schemes/variants/9x24x27_3200.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x27_rank3200_tensor.mpl.gz) |
| ⟨9,24,29⟩ | **3520** | 2543640 | 443,422 | [JSON](../../schemes/variants/9x24x29_m3520_Q.json.gz) · [TXT](../../schemes/variants/9x24x29_3520.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x29_rank3520_tensor.mpl.gz) |
| ⟨9,24,35⟩ | **4230** | 24 | 345,140 | [JSON](../../schemes/variants/9x24x35_m4230_Q.json.gz) · [TXT](../../schemes/variants/9x24x35_4230.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x35_rank4230_tensor.mpl.gz) |
| ⟨9,24,36⟩ | **4314** | 6 | 346,014 | [JSON](../../schemes/variants/9x24x36_m4314_Q.json.gz) · [TXT](../../schemes/variants/9x24x36_4314.txt.gz) · [Maple](../../catalogue/maple/variants/9x24x36_rank4314_tensor.mpl.gz) |
| ⟨9,26,26⟩ | **3485** | 24 | 396,428 | [JSON](../../schemes/variants/9x26x26_m3485_Q.json.gz) · [TXT](../../schemes/variants/9x26x26_3485.txt.gz) · [Maple](../../catalogue/maple/variants/9x26x26_rank3485_tensor.mpl.gz) |
| ⟨9,26,27⟩ | **3560** | 24 | 428,695 | [JSON](../../schemes/variants/9x26x27_m3560_Q.json.gz) · [TXT](../../schemes/variants/9x26x27_3560.txt.gz) · [Maple](../../catalogue/maple/variants/9x26x27_rank3560_tensor.mpl.gz) |
| ⟨9,26,32⟩ | **4296** | 24 | 475,713 | [JSON](../../schemes/variants/9x26x32_m4296_Q.json.gz) · [TXT](../../schemes/variants/9x26x32_4296.txt.gz) · [Maple](../../catalogue/maple/variants/9x26x32_rank4296_tensor.mpl.gz) |
| ⟨9,27,27⟩ | **3735** | 24 | 417,695 | [JSON](../../schemes/variants/9x27x27_m3735_Q.json.gz) · [TXT](../../schemes/variants/9x27x27_3735.txt.gz) · [Maple](../../catalogue/maple/variants/9x27x27_rank3735_tensor.mpl.gz) |
| ⟨9,27,32⟩ | **4385** | 24 | 473,914 | [JSON](../../schemes/variants/9x27x32_m4385_Q.json.gz) · [TXT](../../schemes/variants/9x27x32_4385.txt.gz) · [Maple](../../catalogue/maple/variants/9x27x32_rank4385_tensor.mpl.gz) |
| ⟨9,28,34⟩ | **4865** | 24 | 300,794 | [JSON](../../schemes/variants/9x28x34_m4865_Q.json.gz) · [TXT](../../schemes/variants/9x28x34_4865.txt.gz) · [Maple](../../catalogue/maple/variants/9x28x34_rank4865_tensor.mpl.gz) |
| ⟨9,28,35⟩ | **4950** | 12 | 312,422 | [JSON](../../schemes/variants/9x28x35_m4950_Q.json.gz) · [TXT](../../schemes/variants/9x28x35_4950.txt.gz) · [Maple](../../catalogue/maple/variants/9x28x35_rank4950_tensor.mpl.gz) |
| ⟨9,28,36⟩ | **5034** | 12 | 324,399 | [JSON](../../schemes/variants/9x28x36_m5034_Q.json.gz) · [TXT](../../schemes/variants/9x28x36_5034.txt.gz) · [Maple](../../catalogue/maple/variants/9x28x36_rank5034_tensor.mpl.gz) |
| ⟨9,35,36⟩ | **6295** | 12 | 497,393 | [JSON](../../schemes/variants/9x35x36_m6295_Q.json.gz) · [TXT](../../schemes/variants/9x35x36_6295.txt.gz) · [Maple](../../catalogue/maple/variants/9x35x36_rank6295_tensor.mpl.gz) |
| ⟨12,18,26⟩ | **3138** | 24 | 336,134 | [JSON](../../schemes/variants/12x18x26_m3138_Q.json.gz) · [TXT](../../schemes/variants/12x18x26_3138.txt.gz) · [Maple](../../catalogue/maple/variants/12x18x26_rank3138_tensor.mpl.gz) |
| ⟨12,18,27⟩ | **3200** | 24 | 362,688 | [JSON](../../schemes/variants/12x18x27_m3200_Q.json.gz) · [TXT](../../schemes/variants/12x18x27_3200.txt.gz) · [Maple](../../catalogue/maple/variants/12x18x27_rank3200_tensor.mpl.gz) |
| ⟨12,18,29⟩ | **3515** | 2545224 | 408,365 | [JSON](../../schemes/variants/12x18x29_m3515_Q.json.gz) · [TXT](../../schemes/variants/12x18x29_3515.txt.gz) · [Maple](../../catalogue/maple/variants/12x18x29_rank3515_tensor.mpl.gz) |
| ⟨12,20,27⟩ | **3668** | 24 | 394,852 | [JSON](../../schemes/variants/12x20x27_m3668_Q.json.gz) · [TXT](../../schemes/variants/12x20x27_3668.txt.gz) · [Maple](../../catalogue/maple/variants/12x20x27_rank3668_tensor.mpl.gz) |
| ⟨14,18,27⟩ | **3884** | 37621555260362444424 | 624,778 | [JSON](../../schemes/variants/14x18x27_m3884_Q.json.gz) · [TXT](../../schemes/variants/14x18x27_3884.txt.gz) · [Maple](../../catalogue/maple/variants/14x18x27_rank3884_tensor.mpl.gz) |
| ⟨16,27,27⟩ | **6398** | 12 | 544,461 | [JSON](../../schemes/variants/16x27x27_m6398_Q.json.gz) · [TXT](../../schemes/variants/16x27x27_6398.txt.gz) · [Maple](../../catalogue/maple/variants/16x27x27_rank6398_tensor.mpl.gz) |
| ⟨21,27,27⟩ | **8248** | 1123402896 | 1,290,837 | [JSON](../../schemes/variants/21x27x27_m8248_Q.json.gz) · [TXT](../../schemes/variants/21x27x27_8248.txt.gz) · [Maple](../../catalogue/maple/variants/21x27x27_rank8248_tensor.mpl.gz) |
