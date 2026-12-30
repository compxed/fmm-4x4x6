# Block substitutions and two rounds of pair elimination

[All 215 results](results.csv) · [MMC index](matmulcatalog-index.json) · [Block plan](plan.json) · [Relations](relations.json) · [Pair ranks](independence.csv) · [Independent verifier](../../verify.py)

The [subsequent pair reductions](../pair_reductions/README.md#pair-elimination) include [⟨6,22,23⟩ in 1,846 products](../../schemes/6x22x23_m1846_Q.json.gz) and six blocks that use it. The files on this page reproduce the earlier release.

The release contains four bases and 211 derived schemes. Nine formats use fewer products. At equal product count, 80 schemes have a smaller least common denominator and 126 further schemes have fewer nonzeros. In total, 214 schemes have fewer nonzeros. For ⟨3,13,19⟩ the number of nonzeros stays at 31,037 and the common denominator is 60.

## Two base selections

* [⟨3,8,20⟩](../../schemes/rebuilt/3x8x20_m336_Q.json.gz) uses 336 products and 7,004 nonzero coefficients. The [XOR grid](../grid_variants/README.md#equal-product-counts) supplies 192 node products and 144 line products.
* [⟨8,8,13⟩](../../schemes/rebuilt/8x8x13_m554_Q.json.gz) uses 554 products and 14,315 nonzero coefficients. The weights come from the [coordinate alternative](../coordinates/alternatives/base/8x8x13_m554_Q.json.gz).

Both bases have least common denominator 2. The full audit covers 56 source formats and 380 disjoint block substitutions across the 211 derived schemes. It uses the XOR grid 69 times in 42 formats. No block in this set uses ⟨8,8,13⟩ directly.

## Shorter products

The first two rows are additional bases obtained by elimination. The seven larger schemes reuse one of them inside a sum. The least common denominator (LCM) must be invertible in the coefficient ring. The order of multiplication is preserved.

| Format | Products | LCM | Coefficients |
|---|---:|---:|---|
| ⟨6,19,22⟩ | **1,558** | 52,836 | [JSON](../../schemes/6x19x22_m1558_Q.json.gz) · [TXT](../../schemes/6x19x22_1558.txt.gz) · [Maple](../../catalogue/maple/6x19x22_rank1558_tensor.mpl.gz) |
| ⟨6,22,23⟩ | **1,847** | 52,836 | [JSON](../../schemes/6x22x23_m1847_Q.json.gz) · [TXT](../../schemes/6x22x23_1847.txt.gz) · [Maple](../../catalogue/maple/6x22x23_rank1847_tensor.mpl.gz) |
| ⟨19,22,28⟩ | **6,452** | 10,043,066,880 | [JSON](../../schemes/19x22x28_m6452_Q.json.gz) · [TXT](../../schemes/19x22x28_6452.txt.gz) · [Maple](../../catalogue/maple/19x22x28_rank6452_tensor.mpl.gz) |
| ⟨22,23,28⟩ | **7,260** | 18,077,520,384 | [JSON](../../schemes/22x23x28_m7260_Q.json.gz) · [TXT](../../schemes/22x23x28_7260.txt.gz) · [Maple](../../catalogue/maple/22x23x28_rank7260_tensor.mpl.gz) |
| ⟨22,23,29⟩ | **7,547** | 18,077,520,384 | [JSON](../../schemes/22x23x29_m7547_Q.json.gz) · [TXT](../../schemes/22x23x29_7547.txt.gz) · [Maple](../../catalogue/maple/22x23x29_rank7547_tensor.mpl.gz) |
| ⟨22,28,29⟩ | **9,484** | 18,077,520,384 | [JSON](../../schemes/22x28x29_m9484_Q.json.gz) · [TXT](../../schemes/22x28x29_9484.txt.gz) · [Maple](../../catalogue/maple/22x28x29_rank9484_tensor.mpl.gz) |
| ⟨22,28,32⟩ | **10,452** | 18,077,520,384 | [JSON](../../schemes/22x28x32_m10452_Q.json.gz) · [TXT](../../schemes/22x28x32_10452.txt.gz) · [Maple](../../catalogue/maple/22x28x32_rank10452_tensor.mpl.gz) |
| ⟨22,29,29⟩ | **9,839** | 18,077,520,384 | [JSON](../../schemes/22x29x29_m9839_Q.json.gz) · [TXT](../../schemes/22x29x29_9839.txt.gz) · [Maple](../../catalogue/maple/22x29x29_rank9839_tensor.mpl.gz) |
| ⟨22,29,32⟩ | **10,854** | 18,077,520,384 | [JSON](../../schemes/22x29x32_m10854_Q.json.gz) · [TXT](../../schemes/22x29x32_10854.txt.gz) · [Maple](../../catalogue/maple/22x29x32_rank10854_tensor.mpl.gz) |

## Two rounds of elimination

Write a term as $U_i \otimes V_i \otimes W_i$. A relation $\sum_i c_i W_i \otimes U_i = 0$ with $c_p=1$ allows us to delete product $p$. Replace each surviving $V_i$ by $V_i-c_iV_p$. The total change is the given zero tensor multiplied by $V_p$. Cyclically permuting the factors gives the other two rules.

For ⟨6,19,22⟩ we first eliminate four WU pivots. The modified V factors then give four VW relations. For ⟨6,22,23⟩ three WU eliminations expose two UV relations. The [certificates](relations.json) list the pivot, indices and rational coefficients for every relation. Each step uses zero-based product indices in the order left by the preceding step. The pivot columns in a single step form an identity matrix.

The [reconstruction](rebuild.py) checks every relation over the rationals. A relation found modulo a prime would be insufficient on its own. For each of the 215 final schemes, all three matrices with columns $U_i \otimes V_i$, $V_i \otimes W_i$ and $W_i \otimes U_i$ have full column rank modulo 1,000,000,007. All denominators are invertible modulo this prime, so each nonzero maximal minor certifies full column rank over the rationals as well. This rules out another elimination of this type with the current factors. Other decompositions could use fewer products.

## Reproduction

Run from the repository root with Python 3.10 or later. To reproduce a single format, pass its dimensions to the reconstruction or rank script. Omitting the formats processes the whole release.

~~~sh
python3 construction/replacements/rebuild.py 3x8x20 8x8x13 6x19x22 6x22x23
python3 construction/replacements/rebuild.py --jobs 2
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --rebuilt-mmc --kernel /tmp/fmm-check --jobs 2
python3 verify.py --rebuilt --kernel /tmp/fmm-check --jobs 2
g++ -std=c++17 -O3 construction/replacements/pair_rank.cpp -o /tmp/fmm-pairs
python3 construction/replacements/ranks.py --kernel /tmp/fmm-pairs --jobs 2
~~~

The [plan](plan.json) pins the input files by path and SHA-256. Each block specifies the half-open product interval [start, end) in the source, the target axis of each input dimension and the shift in target coordinates. Substitutions run from right to left so a reduction preserves the remaining interval indices. The reconstruction compares the decoded JSON digest with [results.csv](results.csv). Add `--out DIRECTORY` for uncompressed JSON. The manifest uses repository-relative paths. Its `sha256` field hashes the stored JSON file and the format-specific hashes cover decoded bytes.

The independent verifier reads the published coefficients directly. The JSON-only check covers 9,939,320,549 scalar equations. The full check covers the same identities in JSON, row-major TXT and Maple triads. See the [coefficient conventions](../../README.md#coefficient-conventions) and [input credits](../../SOURCES.md#substituted-blocks-and-two-rounds-of-elimination).
