# Pair elimination and grouped blocks

[64 schemes](#schemes) · [Results and checksums](results.csv) · [MMC index](matmulcatalog-index.json) · [Reconstruct](rebuild.py) · [Verify](../../verify.py)

This release adds 34 formats and lowers the product count for 30 others. All 64 schemes preserve multiplication order. The two ternary schemes use 394 products for ⟨3,9,20⟩ and 778 for ⟨3,13,28⟩. The other 62 use rational coefficients.

## Pair elimination

Write a term as $U_i \otimes V_i \otimes W_i$. If $\sum_i c_i U_i \otimes V_i=0$ and $c_p=1$, remove term $p$ and replace $W_i$ by $W_i-c_iW_p$ for the remaining terms. Any resulting zero terms also disappear. The same calculation works for the pairs VW and WU.

A flip changes the available pairs without changing the tensor. If $W_j=\lambda W_i$, replace $U_i$ by $U_i+t\lambda U_j$ and $V_j$ by $V_j-tV_i$. The two new cross terms cancel. We use this step and its cyclic permutations.

The [27 reduction plans](reductions.json) include 13 direct eliminations, seven schemes with flips, six substitutions and one sum. Six of the seven start with a flip. In ⟨7,26,27⟩ two VW relations come first, then a flip exposes one UV relation.

* For ⟨15,27,28⟩, 30 WU relations remove 30 terms and zero out 10 more, leaving **6,201** products.
* For ⟨6,22,23⟩, one flip and a WU relation give **1,846** products. Substituting this block saves one product in each of six larger schemes.
* For ⟨3,13,32⟩, append a four-column strip to ⟨3,13,28⟩. The strip splits into ⟨3,6,4⟩ and ⟨3,7,4⟩, giving 778 + 54 + 63 = **895**.

Plans use zero-based term indices at the start of each step. Pair codes 0, 1 and 2 mean UV, VW and WU. Each relation is normalized at its pivot. The reconstruction checks all relations exactly before redistribution. See also the [earlier pair method](../family_349/README.md#pair-elimination) and [two successive eliminations](../replacements/README.md#two-rounds-of-elimination).

## Grouped grids

The [25 grid plans](grids.json) orient the outer scheme using dual changes of basis. Along a dimension with outer size $s$, base width $b$, cut $d$ and `smallCount` equal to $c$, the target size is $sb-cd$. We shorten the final $c$ blocks. Terms with proportional factors can share a larger inner multiplication along the axis absent from that factor. After expansion we discard padded coordinates and zero terms. Three plans also use pair elimination. See the [earlier grouping construction](../coordinates/README.md#grouped-grid-blocks) and the [input manifest](inputs.csv).

The 75-product ⟨3,4,8⟩ scheme serves as the outer grid for twelve constructions. For ⟨18,25,32⟩ we use twelve ⟨6,7,8⟩ blocks, three ⟨6,6,8⟩ blocks and fifteen ⟨6,6,12⟩ blocks. Their cost is 12 × 238 + 3 × 203 + 15 × 280 = **7,665**. For ⟨19,25,32⟩, grouping costs 8,252 before restriction. Two terms vanish and one VW relation leaves **8,249**.

The [remaining twelve plans](blocks.json) use nine unequal Strassen products and three column sums. For example, ⟨19,26,32⟩ uses four copies of ⟨10,13,16⟩ and three of ⟨9,13,16⟩. This gives 4 × 1,294 + 3 × 1,143 = **8,605**.

## Coefficients and rings

The column D gives the least common multiple of the denominators of the stored U, V and W coefficients. These schemes work over rings in which D is invertible. Scalars act centrally.

[Scaling 21 schemes](scaling.csv) lowers D after elimination or block substitution. Three plans specify the two multipliers $a,b$ for U and V and use $1/(ab)$ for W. The other 18 use [scalar balancing](balance.py). Writing each factor as a scalar times a primitive integer vector leaves a product weight $q_i$ for term $i$. If $L$ is the least common denominator of these weights, the smallest attainable D under rescaling satisfies $L\mid D^3$. For that D, the algorithm distributes the integer $q_iD^3$ among the three factors while controlling large coefficients and retaining entries of magnitude one where possible.

In the six substitutions of ⟨6,22,23⟩, D falls from 18,077,520,384 to 3,487,176. Scaling preserves every term and its support. In eight of the 21 schemes fewer coefficients have magnitude one. In three the maximum absolute coefficient increases. The CSV records both measures.

For **⟨9,25,26⟩**, the 3,319-product choice has D = 859,320, divisible by 11. In characteristic 11, use the 3,354-product version with D = 3,749,760 in [JSON](../../schemes/9x25x26_m3354_Q.json.gz), [TXT](../../schemes/9x25x26_3354.txt.gz) or [Maple](../../catalogue/maple/9x25x26_rank3354_tensor.mpl.gz).

## Reproduction

Run these commands from the repository root with Python 3.10 or later. The reconstruction checks the input digests, replays the plans and compares all factors with the published JSON. A larger construction can use the published smaller schemes. Running the full reconstruction checks those schemes too.

~~~sh
python3 construction/pair_reductions/rebuild.py 3x9x20 19x25x32
python3 construction/pair_reductions/rebuild.py --jobs 3
~~~

The independent verifier reads the coefficient files directly. The optional C++17 kernel accelerates exact arithmetic. The 64 schemes have 7,002,256,326 Brent equations per encoding, or 21,006,768,978 across all 192 files.

~~~sh
python3 verify.py schemes/3x9x20_m394_ZT.json.gz
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --pair-reductions --kernel /tmp/fmm-check --jobs 3
python3 verify.py --pair-reductions-mmc --kernel /tmp/fmm-check --jobs 3
~~~

The [three pair ranks](independence.csv) equal the product count modulo 1,000,000,007 for all 64 schemes. Thus each pair family has independent columns over the rationals. A further reduction by this method would require changing the decomposition first. Optimality remains open.

~~~sh
g++ -std=c++17 -O3 construction/replacements/pair_rank.cpp -o /tmp/fmm-pairs
python3 construction/replacements/ranks.py --pair-reductions --kernel /tmp/fmm-pairs --jobs 3
~~~

[Sources and notices](../../SOURCES.md#pair-elimination-and-grouped-blocks) · [Licensing](../../NOTICE.md)

## Schemes

### 34 additional formats

| Format | Products | Class | D | Method | Coefficients |
|---|---:|---|---:|---|---|
| ⟨5,12,19⟩ | **763** | Q | 4 | grouped grid blocks | [JSON](../../schemes/5x12x19_m763_Q.json.gz) · [TXT](../../schemes/5x12x19_763.txt.gz) · [Maple](../../catalogue/maple/5x12x19_rank763_tensor.mpl.gz) |
| ⟨5,16,19⟩ | **1011** | Q | 2 | grouped grid blocks | [JSON](../../schemes/5x16x19_m1011_Q.json.gz) · [TXT](../../schemes/5x16x19_1011.txt.gz) · [Maple](../../catalogue/maple/5x16x19_rank1011_tensor.mpl.gz) |
| ⟨5,18,21⟩ | **1230** | Q | 20 | grouped grid blocks | [JSON](../../schemes/5x18x21_m1230_Q.json.gz) · [TXT](../../schemes/5x18x21_1230.txt.gz) · [Maple](../../catalogue/maple/5x18x21_rank1230_tensor.mpl.gz) |
| ⟨5,18,30⟩ | **1706** | Q | 4 | grouped grid blocks | [JSON](../../schemes/5x18x30_m1706_Q.json.gz) · [TXT](../../schemes/5x18x30_1706.txt.gz) · [Maple](../../catalogue/maple/5x18x30_rank1706_tensor.mpl.gz) |
| ⟨5,19,20⟩ | **1260** | Q | 4 | grouped grid blocks | [JSON](../../schemes/5x19x20_m1260_Q.json.gz) · [TXT](../../schemes/5x19x20_1260.txt.gz) · [Maple](../../catalogue/maple/5x19x20_rank1260_tensor.mpl.gz) |
| ⟨5,21,24⟩ | **1609** | Q | 20 | grouped grid blocks | [JSON](../../schemes/5x21x24_m1609_Q.json.gz) · [TXT](../../schemes/5x21x24_1609.txt.gz) · [Maple](../../catalogue/maple/5x21x24_rank1609_tensor.mpl.gz) |
| ⟨5,21,26⟩ | **1774** | Q | 20 | block sum | [JSON](../../schemes/5x21x26_m1774_Q.json.gz) · [TXT](../../schemes/5x21x26_1774.txt.gz) · [Maple](../../catalogue/maple/5x21x26_rank1774_tensor.mpl.gz) |
| ⟨5,21,27⟩ | **1842** | Q | 60 | block sum | [JSON](../../schemes/5x21x27_m1842_Q.json.gz) · [TXT](../../schemes/5x21x27_1842.txt.gz) · [Maple](../../catalogue/maple/5x21x27_rank1842_tensor.mpl.gz) |
| ⟨5,24,24⟩ | **1814** | Q | 4 | grouped grid blocks | [JSON](../../schemes/5x24x24_m1814_Q.json.gz) · [TXT](../../schemes/5x24x24_1814.txt.gz) · [Maple](../../catalogue/maple/5x24x24_rank1814_tensor.mpl.gz) |
| ⟨5,24,27⟩ | **2078** | Q | 4 | block sum | [JSON](../../schemes/5x24x27_m2078_Q.json.gz) · [TXT](../../schemes/5x24x27_2078.txt.gz) · [Maple](../../catalogue/maple/5x24x27_rank2078_tensor.mpl.gz) |
| ⟨5,24,30⟩ | **2267** | Q | 20 | grouped grid blocks | [JSON](../../schemes/5x24x30_m2267_Q.json.gz) · [TXT](../../schemes/5x24x30_2267.txt.gz) · [Maple](../../catalogue/maple/5x24x30_rank2267_tensor.mpl.gz) |
| ⟨5,28,32⟩ | **2826** | Q | 2 | grouped grid blocks | [JSON](../../schemes/5x28x32_m2826_Q.json.gz) · [TXT](../../schemes/5x28x32_2826.txt.gz) · [Maple](../../catalogue/maple/5x28x32_rank2826_tensor.mpl.gz) |
| ⟨5,30,30⟩ | **2837** | Q | 4 | grouped grid blocks | [JSON](../../schemes/5x30x30_m2837_Q.json.gz) · [TXT](../../schemes/5x30x30_2837.txt.gz) · [Maple](../../catalogue/maple/5x30x30_rank2837_tensor.mpl.gz) |
| ⟨7,12,17⟩ | **930** | Q | 4 | grouped grid blocks | [JSON](../../schemes/7x12x17_m930_Q.json.gz) · [TXT](../../schemes/7x12x17_930.txt.gz) · [Maple](../../catalogue/maple/7x12x17_rank930_tensor.mpl.gz) |
| ⟨7,16,17⟩ | **1230** | Q | 2 | grouped grid blocks | [JSON](../../schemes/7x16x17_m1230_Q.json.gz) · [TXT](../../schemes/7x16x17_1230.txt.gz) · [Maple](../../catalogue/maple/7x16x17_rank1230_tensor.mpl.gz) |
| ⟨9,10,23⟩ | **1293** | Q | 4 | grouped grid blocks | [JSON](../../schemes/9x10x23_m1293_Q.json.gz) · [TXT](../../schemes/9x10x23_1293.txt.gz) · [Maple](../../catalogue/maple/9x10x23_rank1293_tensor.mpl.gz) |
| ⟨9,13,16⟩ | **1143** | Q | 4 | grouped grid blocks | [JSON](../../schemes/9x13x16_m1143_Q.json.gz) · [TXT](../../schemes/9x13x16_1143.txt.gz) · [Maple](../../catalogue/maple/9x13x16_rank1143_tensor.mpl.gz) |
| ⟨10,13,16⟩ | **1294** | Q | 4 | grouping and elimination | [JSON](../../schemes/10x13x16_m1294_Q.json.gz) · [TXT](../../schemes/10x13x16_1294.txt.gz) · [Maple](../../catalogue/maple/10x13x16_rank1294_tensor.mpl.gz) |
| ⟨13,13,16⟩ | **1669** | Q | 2 | grouped grid blocks | [JSON](../../schemes/13x13x16_m1669_Q.json.gz) · [TXT](../../schemes/13x13x16_1669.txt.gz) · [Maple](../../catalogue/maple/13x13x16_rank1669_tensor.mpl.gz) |
| ⟨13,16,17⟩ | **2135** | Q | 4 | grouped grid blocks | [JSON](../../schemes/13x16x17_m2135_Q.json.gz) · [TXT](../../schemes/13x16x17_2135.txt.gz) · [Maple](../../catalogue/maple/13x16x17_rank2135_tensor.mpl.gz) |
| ⟨13,16,18⟩ | **2214** | Q | 4 | grouped grid blocks | [JSON](../../schemes/13x16x18_m2214_Q.json.gz) · [TXT](../../schemes/13x16x18_2214.txt.gz) · [Maple](../../catalogue/maple/13x16x18_rank2214_tensor.mpl.gz) |
| ⟨13,16,19⟩ | **2373** | Q | 4 | grouped grid blocks | [JSON](../../schemes/13x16x19_m2373_Q.json.gz) · [TXT](../../schemes/13x16x19_2373.txt.gz) · [Maple](../../catalogue/maple/13x16x19_rank2373_tensor.mpl.gz) |
| ⟨16,25,30⟩ | **6546** | Q | 2 | grouping and elimination | [JSON](../../schemes/16x25x30_m6546_Q.json.gz) · [TXT](../../schemes/16x25x30_6546.txt.gz) · [Maple](../../catalogue/maple/16x25x30_rank6546_tensor.mpl.gz) |
| ⟨17,25,32⟩ | **7400** | Q | 60 | block Strassen | [JSON](../../schemes/17x25x32_m7400_Q.json.gz) · [TXT](../../schemes/17x25x32_7400.txt.gz) · [Maple](../../catalogue/maple/17x25x32_rank7400_tensor.mpl.gz) |
| ⟨17,26,32⟩ | **7704** | Q | 4 | block Strassen | [JSON](../../schemes/17x26x32_m7704_Q.json.gz) · [TXT](../../schemes/17x26x32_7704.txt.gz) · [Maple](../../catalogue/maple/17x26x32_rank7704_tensor.mpl.gz) |
| ⟨17,28,29⟩ | **7648** | Q | 4 | block Strassen | [JSON](../../schemes/17x28x29_m7648_Q.json.gz) · [TXT](../../schemes/17x28x29_7648.txt.gz) · [Maple](../../catalogue/maple/17x28x29_rank7648_tensor.mpl.gz) |
| ⟨18,25,28⟩ | **6912** | Q | 4 | block Strassen | [JSON](../../schemes/18x25x28_m6912_Q.json.gz) · [TXT](../../schemes/18x25x28_6912.txt.gz) · [Maple](../../catalogue/maple/18x25x28_rank6912_tensor.mpl.gz) |
| ⟨18,25,32⟩ | **7665** | Q | 4 | grouped grid blocks | [JSON](../../schemes/18x25x32_m7665_Q.json.gz) · [TXT](../../schemes/18x25x32_7665.txt.gz) · [Maple](../../catalogue/maple/18x25x32_rank7665_tensor.mpl.gz) |
| ⟨18,26,32⟩ | **8001** | Q | 4 | grouped grid blocks | [JSON](../../schemes/18x26x32_m8001_Q.json.gz) · [TXT](../../schemes/18x26x32_8001.txt.gz) · [Maple](../../catalogue/maple/18x26x32_rank8001_tensor.mpl.gz) |
| ⟨18,31,32⟩ | **9433** | Q | 16 | block Strassen | [JSON](../../schemes/18x31x32_m9433_Q.json.gz) · [TXT](../../schemes/18x31x32_9433.txt.gz) · [Maple](../../catalogue/maple/18x31x32_rank9433_tensor.mpl.gz) |
| ⟨19,25,31⟩ | **8099** | Q | 4 | block Strassen | [JSON](../../schemes/19x25x31_m8099_Q.json.gz) · [TXT](../../schemes/19x25x31_8099.txt.gz) · [Maple](../../catalogue/maple/19x25x31_rank8099_tensor.mpl.gz) |
| ⟨19,26,31⟩ | **8433** | Q | 4 | block Strassen | [JSON](../../schemes/19x26x31_m8433_Q.json.gz) · [TXT](../../schemes/19x26x31_8433.txt.gz) · [Maple](../../catalogue/maple/19x26x31_rank8433_tensor.mpl.gz) |
| ⟨19,26,32⟩ | **8605** | Q | 4 | block Strassen | [JSON](../../schemes/19x26x32_m8605_Q.json.gz) · [TXT](../../schemes/19x26x32_8605.txt.gz) · [Maple](../../catalogue/maple/19x26x32_rank8605_tensor.mpl.gz) |
| ⟨19,29,32⟩ | **9602** | Q | 4 | grouped grid blocks | [JSON](../../schemes/19x29x32_m9602_Q.json.gz) · [TXT](../../schemes/19x29x32_9602.txt.gz) · [Maple](../../catalogue/maple/19x29x32_rank9602_tensor.mpl.gz) |

### 30 lower counts

| Format | Products | Class | D | Method | Coefficients |
|---|---:|---|---:|---|---|
| ⟨3,9,20⟩ | **394** | ZT | 1 | flip and pair elimination | [JSON](../../schemes/3x9x20_m394_ZT.json.gz) · [TXT](../../schemes/3x9x20_394.txt.gz) · [Maple](../../catalogue/maple/3x9x20_rank394_tensor.mpl.gz) |
| ⟨3,13,28⟩ | **778** | ZT | 1 | flip and pair elimination | [JSON](../../schemes/3x13x28_m778_ZT.json.gz) · [TXT](../../schemes/3x13x28_778.txt.gz) · [Maple](../../catalogue/maple/3x13x28_rank778_tensor.mpl.gz) |
| ⟨3,13,31⟩ | **867** | Q | 4 | flip and pair elimination | [JSON](../../schemes/3x13x31_m867_Q.json.gz) · [TXT](../../schemes/3x13x31_867.txt.gz) · [Maple](../../catalogue/maple/3x13x31_rank867_tensor.mpl.gz) |
| ⟨3,13,32⟩ | **895** | Q | 2 | block sum | [JSON](../../schemes/3x13x32_m895_Q.json.gz) · [TXT](../../schemes/3x13x32_895.txt.gz) · [Maple](../../catalogue/maple/3x13x32_rank895_tensor.mpl.gz) |
| ⟨3,17,20⟩ | **730** | Q | 2 | flip and pair elimination | [JSON](../../schemes/3x17x20_m730_Q.json.gz) · [TXT](../../schemes/3x17x20_730.txt.gz) · [Maple](../../catalogue/maple/3x17x20_rank730_tensor.mpl.gz) |
| ⟨5,28,29⟩ | **2592** | Q | 48 | pair elimination | [JSON](../../schemes/5x28x29_m2592_Q.json.gz) · [TXT](../../schemes/5x28x29_2592.txt.gz) · [Maple](../../catalogue/maple/5x28x29_rank2592_tensor.mpl.gz) |
| ⟨6,22,23⟩ | **1846** | Q | 52,836 | flip and pair elimination | [JSON](../../schemes/6x22x23_m1846_Q.json.gz) · [TXT](../../schemes/6x22x23_1846.txt.gz) · [Maple](../../catalogue/maple/6x22x23_rank1846_tensor.mpl.gz) |
| ⟨7,11,19⟩ | **953** | Q | 12 | pair elimination | [JSON](../../schemes/7x11x19_m953_Q.json.gz) · [TXT](../../schemes/7x11x19_953.txt.gz) · [Maple](../../catalogue/maple/7x11x19_rank953_tensor.mpl.gz) |
| ⟨7,26,27⟩ | **3026** | Q | 39,060 | flip and pair elimination | [JSON](../../schemes/7x26x27_m3026_Q.json.gz) · [TXT](../../schemes/7x26x27_3026.txt.gz) · [Maple](../../catalogue/maple/7x26x27_rank3026_tensor.mpl.gz) |
| ⟨9,15,23⟩ | **1837** | Q | 4 | pair elimination | [JSON](../../schemes/9x15x23_m1837_Q.json.gz) · [TXT](../../schemes/9x15x23_1837.txt.gz) · [Maple](../../catalogue/maple/9x15x23_rank1837_tensor.mpl.gz) |
| ⟨9,25,26⟩ | **3319** | Q | 859,320 | pair elimination | [JSON](../../schemes/9x25x26_m3319_Q.json.gz) · [TXT](../../schemes/9x25x26_3319.txt.gz) · [Maple](../../catalogue/maple/9x25x26_rank3319_tensor.mpl.gz) |
| ⟨9,26,29⟩ | **3882** | Q | 4 | pair elimination | [JSON](../../schemes/9x26x29_m3882_Q.json.gz) · [TXT](../../schemes/9x26x29_3882.txt.gz) · [Maple](../../catalogue/maple/9x26x29_rank3882_tensor.mpl.gz) |
| ⟨12,16,26⟩ | **2861** | Q | 4 | pair elimination | [JSON](../../schemes/12x16x26_m2861_Q.json.gz) · [TXT](../../schemes/12x16x26_2861.txt.gz) · [Maple](../../catalogue/maple/12x16x26_rank2861_tensor.mpl.gz) |
| ⟨12,19,26⟩ | **3356** | Q | 156,240 | pair elimination | [JSON](../../schemes/12x19x26_m3356_Q.json.gz) · [TXT](../../schemes/12x19x26_3356.txt.gz) · [Maple](../../catalogue/maple/12x19x26_rank3356_tensor.mpl.gz) |
| ⟨13,13,32⟩ | **3161** | Q | 12 | flip and pair elimination | [JSON](../../schemes/13x13x32_m3161_Q.json.gz) · [TXT](../../schemes/13x13x32_3161.txt.gz) · [Maple](../../catalogue/maple/13x13x32_rank3161_tensor.mpl.gz) |
| ⟨14,16,24⟩ | **3131** | Q | 4 | pair elimination | [JSON](../../schemes/14x16x24_m3131_Q.json.gz) · [TXT](../../schemes/14x16x24_3131.txt.gz) · [Maple](../../catalogue/maple/14x16x24_rank3131_tensor.mpl.gz) |
| ⟨15,27,28⟩ | **6201** | Q | 4 | pair elimination | [JSON](../../schemes/15x27x28_m6201_Q.json.gz) · [TXT](../../schemes/15x27x28_6201.txt.gz) · [Maple](../../catalogue/maple/15x27x28_rank6201_tensor.mpl.gz) |
| ⟨17,25,26⟩ | **6186** | Q | 4 | pair elimination | [JSON](../../schemes/17x25x26_m6186_Q.json.gz) · [TXT](../../schemes/17x25x26_6186.txt.gz) · [Maple](../../catalogue/maple/17x25x26_rank6186_tensor.mpl.gz) |
| ⟨17,29,32⟩ | **8550** | Q | 4 | block Strassen | [JSON](../../schemes/17x29x32_m8550_Q.json.gz) · [TXT](../../schemes/17x29x32_8550.txt.gz) · [Maple](../../catalogue/maple/17x29x32_rank8550_tensor.mpl.gz) |
| ⟨18,29,32⟩ | **8946** | Q | 4 | grouped grid blocks | [JSON](../../schemes/18x29x32_m8946_Q.json.gz) · [TXT](../../schemes/18x29x32_8946.txt.gz) · [Maple](../../catalogue/maple/18x29x32_rank8946_tensor.mpl.gz) |
| ⟨19,25,32⟩ | **8249** | Q | 4 | grouping and elimination | [JSON](../../schemes/19x25x32_m8249_Q.json.gz) · [TXT](../../schemes/19x25x32_8249.txt.gz) · [Maple](../../catalogue/maple/19x25x32_rank8249_tensor.mpl.gz) |
| ⟨19,31,31⟩ | **9901** | Q | 12 | pair elimination | [JSON](../../schemes/19x31x31_m9901_Q.json.gz) · [TXT](../../schemes/19x31x31_9901.txt.gz) · [Maple](../../catalogue/maple/19x31x31_rank9901_tensor.mpl.gz) |
| ⟨20,28,32⟩ | **9604** | Q | 4 | pair elimination | [JSON](../../schemes/20x28x32_m9604_Q.json.gz) · [TXT](../../schemes/20x28x32_9604.txt.gz) · [Maple](../../catalogue/maple/20x28x32_rank9604_tensor.mpl.gz) |
| ⟨20,31,31⟩ | **10381** | Q | 12 | pair elimination | [JSON](../../schemes/20x31x31_m10381_Q.json.gz) · [TXT](../../schemes/20x31x31_10381.txt.gz) · [Maple](../../catalogue/maple/20x31x31_rank10381_tensor.mpl.gz) |
| ⟨22,23,28⟩ | **7259** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x23x28_m7259_Q.json.gz) · [TXT](../../schemes/22x23x28_7259.txt.gz) · [Maple](../../catalogue/maple/22x23x28_rank7259_tensor.mpl.gz) |
| ⟨22,23,29⟩ | **7546** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x23x29_m7546_Q.json.gz) · [TXT](../../schemes/22x23x29_7546.txt.gz) · [Maple](../../catalogue/maple/22x23x29_rank7546_tensor.mpl.gz) |
| ⟨22,28,29⟩ | **9483** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x28x29_m9483_Q.json.gz) · [TXT](../../schemes/22x28x29_9483.txt.gz) · [Maple](../../catalogue/maple/22x28x29_rank9483_tensor.mpl.gz) |
| ⟨22,28,32⟩ | **10451** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x28x32_m10451_Q.json.gz) · [TXT](../../schemes/22x28x32_10451.txt.gz) · [Maple](../../catalogue/maple/22x28x32_rank10451_tensor.mpl.gz) |
| ⟨22,29,29⟩ | **9838** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x29x29_m9838_Q.json.gz) · [TXT](../../schemes/22x29x29_9838.txt.gz) · [Maple](../../catalogue/maple/22x29x29_rank9838_tensor.mpl.gz) |
| ⟨22,29,32⟩ | **10853** | Q | 3,487,176 | pair substitution | [JSON](../../schemes/22x29x32_m10853_Q.json.gz) · [TXT](../../schemes/22x29x32_10853.txt.gz) · [Maple](../../catalogue/maple/22x29x32_rank10853_tensor.mpl.gz) |
