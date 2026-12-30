# Interpolation and aligned blocks

[Coefficients](#schemes) · [Results and hashes](results.csv) · [MMC index](matmulcatalog-index.json) · [Reproduction](#reproduction) · [Origins of the two intermediate blocks](SOURCES.md) · [Full catalogue](../../catalogue/README.md)

This release adds 42 formats and reduces the number of products for [32 existing entries](predecessors.csv) by 150 in aggregate. The schemes give exact upper bounds and preserve the order of the input factors. We make no claim of optimality or priority.

The construction aligns two copies of a block in a seven-term multiplication. Matching pairs give an immediate saving. Looking for linear relations among the other pairs can save more. For ⟨14,22,22⟩ and ⟨16,22,22⟩ this removes 28 products from two 720-product blocks. The two full schemes use **3,980** and **4,432** products.

## Seven shared directions

Write a product as $U_i(A)V_i(B)W_i$ with $W_i$ in output order. Put $C_i=V_i\otimes W_i$. If $C_p+\sum_{i\ne p}a_i C_i=0$, remove term $p$ and replace $U_i$ by $U_i-a_iU_p$. The same identity works after cyclic permutation of the three tensor factors.

Start with the 15 terms of [interpolation](../../INTERPOLATION.md) of type $(1,1,2)$, permuted from ⟨2,3,3⟩ to ⟨3,3,2⟩. Consider the planes $F=\ker(-2,-2,1)$ for columns of $V$ and $E=\ker(1,2,2)$ for columns of $W$. The six indices $0,1,3,4,6,7$ satisfy both conditions. One more direction appears in the span, with zero-based indices and the original interpolation scaling.

$$
2C_{12}-2C_{13}+C_{14}
=\begin{pmatrix}1&0\\0&1\\2&2\end{pmatrix}
\otimes\begin{pmatrix}-2&2\\1&0\\0&-1\end{pmatrix}.
$$

The 15 pairs are independent. Contracting their two row indices separately with the plane normals gives a combined map of rank 8 on this span. Its kernel has dimension 7. The [exact calculation](rule.py) checks both ranks and the displayed identity.

Suppose an inner scheme has $p$ products. At $q$ of its positions the columns of the V factor lie on one fixed line and the columns of the W factor lie on another. After taking the Kronecker product, the two shared spaces are the tensor products of the planes with those lines. Each has dimension two. Dual basis changes move them to the two boundary coordinates where the two embeddings agree. For each matching position we can eliminate six individual differences and the difference of the displayed combinations. Their supports are disjoint, giving $7q$ independent relations.

For the [Dumas, Pernet and Sedoglavic scheme](SOURCES.md#sources-of-the-small-schemes) the two lines are spanned by $(0,0,1,1)$ and $(0,0,1,-1)$. The positions are $0,20,25,41$. Thus the pair of blocks costs $2\cdot15\cdot48-7\cdot4=1{,}412$ products. The five other blocks complete the multiplication.

* [⟨14,22,22⟩](recipes/14x22x22.json) uses 476 + 528 + 476 + 528 + 560 + 1,412 = **3,980**.
* [⟨16,22,22⟩](recipes/16x22x22.json) uses 622 + 528 + 622 + 528 + 720 + 1,412 = **4,432**.

Different boundary widths have their own certificates. For example, [⟨17,22,28⟩](recipes/17x22x28.json) starts at 5,904 products. It has 39 direct matches among 51 independent relations and finishes at **5,853**. Direct matches are already included in the relation count.

## Construction files

Each [recipe](recipes/) lists the inputs, axis order and placements. The 63 paired constructions also record the dual basis changes and the pivots of each elimination. The remaining eight sums and three Strassen decompositions reuse smaller products. A certificate indexes the concatenated copies after removal of zero terms. Its pivot coefficient is 1. The [reconstruction](rebuild.py) checks every relation before substitution and compares all resulting coefficients with the stored rows.

[Local reconstructions](blocks.py) of ⟨8,11,14⟩ in 796 products and ⟨8,12,15⟩ in 902 use the same inner costs as Srikanth Putumbaka's recombinations. [Source notes](SOURCES.md) explain the two original files and the new local builds. The [input manifest](inputs.csv) identifies the component versions. No network access or original archive is needed.

[Pair ranks](independence.csv) were computed modulo 1,000,000,007. All three pair families have full column rank for each selected scheme. All denominators are invertible modulo this prime, so the ranks are full over the rationals. A further elimination of this kind would first require changing the decomposition.

## Coefficients and rings

[Simplifications](simplifications.csv) reduce the number of nonzero coefficients by **54,938** across 24 schemes relative to the submitted files. The number of coefficients outside {0, ±1} falls by **34,498**. None of these replacements increases the product count, the denominator LCM or the largest absolute coefficient. These are counts of weights, without a runtime estimate.

The listed denominator LCM $D$ must be invertible for direct evaluation. Any associative unital ring supports the integer and ternary schemes. Two earlier selections need fewer invertible primes.

* ⟨13,16,29⟩ uses 3,549 products with $D=6$. The [3,552-product version](../../schemes/13x16x29_m3552_Q.json.gz) has $D=8$.
* ⟨17,23,32⟩ uses 6,835 products with $D=60$. The [6,842-product version](../../schemes/17x23x32_m6842_Q.json.gz) has $D=24$.

### Two scalings

Using the revised ⟨3,4,15⟩ and ⟨3,4,16⟩ inputs reduces $D$ from 78,120 to 144 for both selected schemes below. Their largest absolute coefficient is 6. The [alternative scalings](alternatives.csv) use $D=24$ and have peak 36. They preserve each rank-one tensor. The main index contains the selected scaling only. The release index includes both.

| Format | Products | D | Peak | Alternative files |
|---|---:|---:|---:|---|
| ⟨7,8,30⟩ | 1099 | 24 | 36 | [JSON](../../schemes/denominator24/7x8x30_m1099_Q.json.gz) · [TXT](../../schemes/denominator24/7x8x30_1099.txt.gz) · [Maple](../../catalogue/maple/denominator24/7x8x30_rank1099_tensor.mpl.gz) |
| ⟨7,8,31⟩ | 1128 | 24 | 36 | [JSON](../../schemes/denominator24/7x8x31_m1128_Q.json.gz) · [TXT](../../schemes/denominator24/7x8x31_1128.txt.gz) · [Maple](../../catalogue/maple/denominator24/7x8x31_rank1128_tensor.mpl.gz) |

## Reproduction

Run from the root with Python 3.10 or later. [verify.py](../../verify.py) reads each encoding directly and checks every ordered coefficient equation independently of the recipes. The C++ kernel accelerates exact arithmetic. Omit the kernel option to use Python alone.

~~~sh
python3 verify.py schemes/5x9x13_m410_ZT.json.gz
python3 construction/interpolation_pairs/rule.py
python3 construction/interpolation_pairs/rebuild.py 17x23x26 17x23x27
python3 construction/interpolation_pairs/rebuild.py --jobs 3

g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --interpolation-pairs --kernel /tmp/fmm-check --jobs 3
python3 verify.py --interpolation-pairs-mmc --kernel /tmp/fmm-check --jobs 3

g++ -std=c++17 -O3 construction/replacements/pair_rank.cpp -o /tmp/fmm-ranks
python3 construction/replacements/ranks.py --interpolation-pairs --kernel /tmp/fmm-ranks --jobs 3
~~~

The 74 selections contribute 5,066,026,890 equations per encoding. The two alternatives add 5,836,096 per encoding. Across all 228 files the independent verifier checks **15,215,588,958** equations. The JSON files store W in column-major order. See [coefficient conventions](../../README.md#coefficient-conventions) for the other encodings.

## Schemes

The table shows one selected row per format. The format link opens the recipe. Each coefficient link downloads a gzip-compressed file. The [CSV](results.csv) also gives the numbers of terms before reduction, nonzero entries, nonunit entries, peak coefficient and file digests.

| Format | Products | Class | D | Construction | Coefficients |
|---|---:|---|---:|---|---|
| [⟨5,6,11⟩](recipes/5x6x11.json) | **235** | Q | 4 | aligned block pairs | [JSON](../../schemes/5x6x11_m235_Q.json.gz) · [TXT](../../schemes/5x6x11_235.txt.gz) · [Maple](../../catalogue/maple/5x6x11_rank235_tensor.mpl.gz) |
| [⟨5,6,23⟩](recipes/5x6x23.json) | **485** | Q | 4 | aligned block pairs | [JSON](../../schemes/5x6x23_m485_Q.json.gz) · [TXT](../../schemes/5x6x23_485.txt.gz) · [Maple](../../catalogue/maple/5x6x23_rank485_tensor.mpl.gz) |
| [⟨5,7,11⟩](recipes/5x7x11.json) | **276** | Q | 4 | aligned block pairs | [JSON](../../schemes/5x7x11_m276_Q.json.gz) · [TXT](../../schemes/5x7x11_276.txt.gz) · [Maple](../../catalogue/maple/5x7x11_rank276_tensor.mpl.gz) |
| [⟨5,7,13⟩](recipes/5x7x13.json) | **322** | Q | 4 | aligned block pairs | [JSON](../../schemes/5x7x13_m322_Q.json.gz) · [TXT](../../schemes/5x7x13_322.txt.gz) · [Maple](../../catalogue/maple/5x7x13_rank322_tensor.mpl.gz) |
| [⟨5,7,15⟩](recipes/5x7x15.json) | **374** | Q | 12 | aligned block pairs | [JSON](../../schemes/5x7x15_m374_Q.json.gz) · [TXT](../../schemes/5x7x15_374.txt.gz) · [Maple](../../catalogue/maple/5x7x15_rank374_tensor.mpl.gz) |
| [⟨5,7,17⟩](recipes/5x7x17.json) | **421** | Q | 12 | aligned block pairs | [JSON](../../schemes/5x7x17_m421_Q.json.gz) · [TXT](../../schemes/5x7x17_421.txt.gz) · [Maple](../../catalogue/maple/5x7x17_rank421_tensor.mpl.gz) |
| [⟨5,7,19⟩](recipes/5x7x19.json) | **471** | Q | 12 | interpolation pairs | [JSON](../../schemes/5x7x19_m471_Q.json.gz) · [TXT](../../schemes/5x7x19_471.txt.gz) · [Maple](../../catalogue/maple/5x7x19_rank471_tensor.mpl.gz) |
| [⟨5,7,20⟩](recipes/5x7x20.json) | **493** | Q | 12 | interpolation pairs | [JSON](../../schemes/5x7x20_m493_Q.json.gz) · [TXT](../../schemes/5x7x20_493.txt.gz) · [Maple](../../catalogue/maple/5x7x20_rank493_tensor.mpl.gz) |
| [⟨5,8,11⟩](recipes/5x8x11.json) | **310** | Q | 2 | aligned block pairs | [JSON](../../schemes/5x8x11_m310_Q.json.gz) · [TXT](../../schemes/5x8x11_310.txt.gz) · [Maple](../../catalogue/maple/5x8x11_rank310_tensor.mpl.gz) |
| [⟨5,8,15⟩](recipes/5x8x15.json) | **416** | Q | 6 | aligned block pairs | [JSON](../../schemes/5x8x15_m416_Q.json.gz) · [TXT](../../schemes/5x8x15_416.txt.gz) · [Maple](../../catalogue/maple/5x8x15_rank416_tensor.mpl.gz) |
| [⟨5,8,17⟩](recipes/5x8x17.json) | **468** | Q | 6 | aligned block pairs | [JSON](../../schemes/5x8x17_m468_Q.json.gz) · [TXT](../../schemes/5x8x17_468.txt.gz) · [Maple](../../catalogue/maple/5x8x17_rank468_tensor.mpl.gz) |
| [⟨5,9,13⟩](recipes/5x9x13.json) | **410** | ZT | 1 | aligned block pairs | [JSON](../../schemes/5x9x13_m410_ZT.json.gz) · [TXT](../../schemes/5x9x13_410.txt.gz) · [Maple](../../catalogue/maple/5x9x13_rank410_tensor.mpl.gz) |
| [⟨5,11,30⟩](recipes/5x11x30.json) | **1075** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/5x11x30_m1075_Q.json.gz) · [TXT](../../schemes/5x11x30_1075.txt.gz) · [Maple](../../catalogue/maple/5x11x30_rank1075_tensor.mpl.gz) |
| [⟨5,11,31⟩](recipes/5x11x31.json) | **1116** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/5x11x31_m1116_Q.json.gz) · [TXT](../../schemes/5x11x31_1116.txt.gz) · [Maple](../../catalogue/maple/5x11x31_rank1116_tensor.mpl.gz) |
| [⟨5,11,32⟩](recipes/5x11x32.json) | **1150** | Q | 2 | sum of reduced blocks | [JSON](../../schemes/5x11x32_m1150_Q.json.gz) · [TXT](../../schemes/5x11x32_1150.txt.gz) · [Maple](../../catalogue/maple/5x11x32_rank1150_tensor.mpl.gz) |
| [⟨6,7,17⟩](recipes/6x7x17.json) | **482** | Q | 12 | aligned block pairs | [JSON](../../schemes/6x7x17_m482_Q.json.gz) · [TXT](../../schemes/6x7x17_482.txt.gz) · [Maple](../../catalogue/maple/6x7x17_rank482_tensor.mpl.gz) |
| [⟨6,11,29⟩](recipes/6x11x29.json) | **1185** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/6x11x29_m1185_Q.json.gz) · [TXT](../../schemes/6x11x29_1185.txt.gz) · [Maple](../../catalogue/maple/6x11x29_rank1185_tensor.mpl.gz) |
| [⟨7,7,10⟩](recipes/7x7x10.json) | **342** | Q | 4 | aligned block pairs | [JSON](../../schemes/7x7x10_m342_Q.json.gz) · [TXT](../../schemes/7x7x10_342.txt.gz) · [Maple](../../catalogue/maple/7x7x10_rank342_tensor.mpl.gz) |
| [⟨7,7,11⟩](recipes/7x7x11.json) | **373** | Q | 4 | aligned block pairs | [JSON](../../schemes/7x7x11_m373_Q.json.gz) · [TXT](../../schemes/7x7x11_373.txt.gz) · [Maple](../../catalogue/maple/7x7x11_rank373_tensor.mpl.gz) |
| [⟨7,7,12⟩](recipes/7x7x12.json) | **398** | Q | 4 | aligned block pairs | [JSON](../../schemes/7x7x12_m398_Q.json.gz) · [TXT](../../schemes/7x7x12_398.txt.gz) · [Maple](../../catalogue/maple/7x7x12_rank398_tensor.mpl.gz) |
| [⟨7,7,26⟩](recipes/7x7x26.json) | **838** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/7x7x26_m838_Q.json.gz) · [TXT](../../schemes/7x7x26_838.txt.gz) · [Maple](../../catalogue/maple/7x7x26_rank838_tensor.mpl.gz) |
| [⟨7,7,27⟩](recipes/7x7x27.json) | **869** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/7x7x27_m869_Q.json.gz) · [TXT](../../schemes/7x7x27_869.txt.gz) · [Maple](../../catalogue/maple/7x7x27_rank869_tensor.mpl.gz) |
| [⟨7,7,28⟩](recipes/7x7x28.json) | **894** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/7x7x28_m894_Q.json.gz) · [TXT](../../schemes/7x7x28_894.txt.gz) · [Maple](../../catalogue/maple/7x7x28_rank894_tensor.mpl.gz) |
| [⟨7,8,19⟩](recipes/7x8x19.json) | **697** | Q | 120 | aligned block pairs | [JSON](../../schemes/7x8x19_m697_Q.json.gz) · [TXT](../../schemes/7x8x19_697.txt.gz) · [Maple](../../catalogue/maple/7x8x19_rank697_tensor.mpl.gz) |
| [⟨7,8,27⟩](recipes/7x8x27.json) | **997** | Q | 120 | aligned block pairs | [JSON](../../schemes/7x8x27_m997_Q.json.gz) · [TXT](../../schemes/7x8x27_997.txt.gz) · [Maple](../../catalogue/maple/7x8x27_rank997_tensor.mpl.gz) |
| [⟨7,8,30⟩](recipes/7x8x30.json) | **1099** | Q | 144 | aligned block pairs | [JSON](../../schemes/7x8x30_m1099_Q.json.gz) · [TXT](../../schemes/7x8x30_1099.txt.gz) · [Maple](../../catalogue/maple/7x8x30_rank1099_tensor.mpl.gz) |
| [⟨7,8,31⟩](recipes/7x8x31.json) | **1128** | Q | 144 | aligned block pairs | [JSON](../../schemes/7x8x31_m1128_Q.json.gz) · [TXT](../../schemes/7x8x31_1128.txt.gz) · [Maple](../../catalogue/maple/7x8x31_rank1128_tensor.mpl.gz) |
| [⟨7,11,29⟩](recipes/7x11x29.json) | **1431** | Q | 4 | sum of reduced blocks | [JSON](../../schemes/7x11x29_m1431_Q.json.gz) · [TXT](../../schemes/7x11x29_1431.txt.gz) · [Maple](../../catalogue/maple/7x11x29_rank1431_tensor.mpl.gz) |
| [⟨7,29,29⟩](recipes/7x29x29.json) | **3619** | Q | 17138 | aligned block pairs | [JSON](../../schemes/7x29x29_m3619_Q.json.gz) · [TXT](../../schemes/7x29x29_3619.txt.gz) · [Maple](../../catalogue/maple/7x29x29_rank3619_tensor.mpl.gz) |
| [⟨7,29,31⟩](recipes/7x29x31.json) | **3818** | Q | 60 | aligned block pairs | [JSON](../../schemes/7x29x31_m3818_Q.json.gz) · [TXT](../../schemes/7x29x31_3818.txt.gz) · [Maple](../../catalogue/maple/7x29x31_rank3818_tensor.mpl.gz) |
| [⟨7,29,32⟩](recipes/7x29x32.json) | **3913** | Z | 1 | aligned block pairs | [JSON](../../schemes/7x29x32_m3913_Z.json.gz) · [TXT](../../schemes/7x29x32_3913.txt.gz) · [Maple](../../catalogue/maple/7x29x32_rank3913_tensor.mpl.gz) |
| [⟨8,25,31⟩](recipes/8x25x31.json) | **3633** | Q | 1064 | aligned block pairs | [JSON](../../schemes/8x25x31_m3633_Q.json.gz) · [TXT](../../schemes/8x25x31_3633.txt.gz) · [Maple](../../catalogue/maple/8x25x31_rank3633_tensor.mpl.gz) |
| [⟨8,27,31⟩](recipes/8x27x31.json) | **3878** | Q | 1064 | aligned block pairs | [JSON](../../schemes/8x27x31_m3878_Q.json.gz) · [TXT](../../schemes/8x27x31_3878.txt.gz) · [Maple](../../catalogue/maple/8x27x31_rank3878_tensor.mpl.gz) |
| [⟨8,29,29⟩](recipes/8x29x29.json) | **3886** | Q | 17138 | aligned block pairs | [JSON](../../schemes/8x29x29_m3886_Q.json.gz) · [TXT](../../schemes/8x29x29_3886.txt.gz) · [Maple](../../catalogue/maple/8x29x29_rank3886_tensor.mpl.gz) |
| [⟨10,11,25⟩](recipes/10x11x25.json) | **1690** | Q | 4 | aligned block pairs | [JSON](../../schemes/10x11x25_m1690_Q.json.gz) · [TXT](../../schemes/10x11x25_1690.txt.gz) · [Maple](../../catalogue/maple/10x11x25_rank1690_tensor.mpl.gz) |
| [⟨10,31,31⟩](recipes/10x31x31.json) | **5544** | Q | 360 | aligned block pairs | [JSON](../../schemes/10x31x31_m5544_Q.json.gz) · [TXT](../../schemes/10x31x31_5544.txt.gz) · [Maple](../../catalogue/maple/10x31x31_rank5544_tensor.mpl.gz) |
| [⟨11,11,20⟩](recipes/11x11x20.json) | **1509** | Q | 4 | aligned block pairs | [JSON](../../schemes/11x11x20_m1509_Q.json.gz) · [TXT](../../schemes/11x11x20_1509.txt.gz) · [Maple](../../catalogue/maple/11x11x20_rank1509_tensor.mpl.gz) |
| [⟨11,11,21⟩](recipes/11x11x21.json) | **1577** | Q | 4 | aligned block pairs | [JSON](../../schemes/11x11x21_m1577_Q.json.gz) · [TXT](../../schemes/11x11x21_1577.txt.gz) · [Maple](../../catalogue/maple/11x11x21_rank1577_tensor.mpl.gz) |
| [⟨11,11,22⟩](recipes/11x11x22.json) | **1645** | Q | 4 | aligned block pairs | [JSON](../../schemes/11x11x22_m1645_Q.json.gz) · [TXT](../../schemes/11x11x22_1645.txt.gz) · [Maple](../../catalogue/maple/11x11x22_rank1645_tensor.mpl.gz) |
| [⟨13,13,32⟩](recipes/13x13x32.json) | **3160** | Q | 12 | aligned block pairs | [JSON](../../schemes/13x13x32_m3160_Q.json.gz) · [TXT](../../schemes/13x13x32_3160.txt.gz) · [Maple](../../catalogue/maple/13x13x32_rank3160_tensor.mpl.gz) |
| [⟨13,14,22⟩](recipes/13x14x22.json) | **2445** | Q | 4 | Strassen with reduced blocks | [JSON](../../schemes/13x14x22_m2445_Q.json.gz) · [TXT](../../schemes/13x14x22_2445.txt.gz) · [Maple](../../catalogue/maple/13x14x22_rank2445_tensor.mpl.gz) |
| [⟨13,14,27⟩](recipes/13x14x27.json) | **2931** | Q | 4 | aligned block pairs | [JSON](../../schemes/13x14x27_m2931_Q.json.gz) · [TXT](../../schemes/13x14x27_2931.txt.gz) · [Maple](../../catalogue/maple/13x14x27_rank2931_tensor.mpl.gz) |
| [⟨13,14,28⟩](recipes/13x14x28.json) | **3001** | Q | 12 | aligned block pairs | [JSON](../../schemes/13x14x28_m3001_Q.json.gz) · [TXT](../../schemes/13x14x28_3001.txt.gz) · [Maple](../../catalogue/maple/13x14x28_rank3001_tensor.mpl.gz) |
| [⟨13,14,31⟩](recipes/13x14x31.json) | **3262** | Q | 12 | aligned block pairs | [JSON](../../schemes/13x14x31_m3262_Q.json.gz) · [TXT](../../schemes/13x14x31_3262.txt.gz) · [Maple](../../catalogue/maple/13x14x31_rank3262_tensor.mpl.gz) |
| [⟨13,16,29⟩](recipes/13x16x29.json) | **3549** | Q | 6 | aligned block pairs | [JSON](../../schemes/13x16x29_m3549_Q.json.gz) · [TXT](../../schemes/13x16x29_3549.txt.gz) · [Maple](../../catalogue/maple/13x16x29_rank3549_tensor.mpl.gz) |
| [⟨14,14,26⟩](recipes/14x14x26.json) | **3010** | Q | 4 | Strassen with reduced blocks | [JSON](../../schemes/14x14x26_m3010_Q.json.gz) · [TXT](../../schemes/14x14x26_3010.txt.gz) · [Maple](../../catalogue/maple/14x14x26_rank3010_tensor.mpl.gz) |
| [⟨14,14,27⟩](recipes/14x14x27.json) | **3103** | Q | 4 | Strassen with reduced blocks | [JSON](../../schemes/14x14x27_m3103_Q.json.gz) · [TXT](../../schemes/14x14x27_3103.txt.gz) · [Maple](../../catalogue/maple/14x14x27_rank3103_tensor.mpl.gz) |
| [⟨14,22,22⟩](recipes/14x22x22.json) | **3980** | Q | 4 | interpolation pairs | [JSON](../../schemes/14x22x22_m3980_Q.json.gz) · [TXT](../../schemes/14x22x22_3980.txt.gz) · [Maple](../../catalogue/maple/14x22x22_rank3980_tensor.mpl.gz) |
| [⟨14,23,23⟩](recipes/14x23x23.json) | **4304** | Q | 4 | interpolation pairs | [JSON](../../schemes/14x23x23_m4304_Q.json.gz) · [TXT](../../schemes/14x23x23_4304.txt.gz) · [Maple](../../catalogue/maple/14x23x23_rank4304_tensor.mpl.gz) |
| [⟨16,22,22⟩](recipes/16x22x22.json) | **4432** | Q | 4 | interpolation pairs | [JSON](../../schemes/16x22x22_m4432_Q.json.gz) · [TXT](../../schemes/16x22x22_4432.txt.gz) · [Maple](../../catalogue/maple/16x22x22_rank4432_tensor.mpl.gz) |
| [⟨16,22,23⟩](recipes/16x22x23.json) | **4618** | Q | 4 | interpolation pairs | [JSON](../../schemes/16x22x23_m4618_Q.json.gz) · [TXT](../../schemes/16x22x23_4618.txt.gz) · [Maple](../../catalogue/maple/16x22x23_rank4618_tensor.mpl.gz) |
| [⟨16,23,25⟩](recipes/16x23x25.json) | **5144** | Q | 2 | aligned block pairs | [JSON](../../schemes/16x23x25_m5144_Q.json.gz) · [TXT](../../schemes/16x23x25_5144.txt.gz) · [Maple](../../catalogue/maple/16x23x25_rank5144_tensor.mpl.gz) |
| [⟨16,29,31⟩](recipes/16x29x31.json) | **7858** | Q | 2 | aligned block pairs | [JSON](../../schemes/16x29x31_m7858_Q.json.gz) · [TXT](../../schemes/16x29x31_7858.txt.gz) · [Maple](../../catalogue/maple/16x29x31_rank7858_tensor.mpl.gz) |
| [⟨16,31,31⟩](recipes/16x31x31.json) | **8278** | Q | 2 | aligned block pairs | [JSON](../../schemes/16x31x31_m8278_Q.json.gz) · [TXT](../../schemes/16x31x31_8278.txt.gz) · [Maple](../../catalogue/maple/16x31x31_rank8278_tensor.mpl.gz) |
| [⟨17,20,23⟩](recipes/17x20x23.json) | **4434** | Q | 8 | aligned block pairs | [JSON](../../schemes/17x20x23_m4434_Q.json.gz) · [TXT](../../schemes/17x20x23_4434.txt.gz) · [Maple](../../catalogue/maple/17x20x23_rank4434_tensor.mpl.gz) |
| [⟨17,22,25⟩](recipes/17x22x25.json) | **5266** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x22x25_m5266_Q.json.gz) · [TXT](../../schemes/17x22x25_5266.txt.gz) · [Maple](../../catalogue/maple/17x22x25_rank5266_tensor.mpl.gz) |
| [⟨17,22,26⟩](recipes/17x22x26.json) | **5488** | Q | 16 | aligned block pairs | [JSON](../../schemes/17x22x26_m5488_Q.json.gz) · [TXT](../../schemes/17x22x26_5488.txt.gz) · [Maple](../../catalogue/maple/17x22x26_rank5488_tensor.mpl.gz) |
| [⟨17,22,28⟩](recipes/17x22x28.json) | **5853** | Q | 60 | aligned block pairs | [JSON](../../schemes/17x22x28_m5853_Q.json.gz) · [TXT](../../schemes/17x22x28_5853.txt.gz) · [Maple](../../catalogue/maple/17x22x28_rank5853_tensor.mpl.gz) |
| [⟨17,23,25⟩](recipes/17x23x25.json) | **5465** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x23x25_m5465_Q.json.gz) · [TXT](../../schemes/17x23x25_5465.txt.gz) · [Maple](../../catalogue/maple/17x23x25_rank5465_tensor.mpl.gz) |
| [⟨17,23,26⟩](recipes/17x23x26.json) | **5704** | Q | 8 | aligned block pairs | [JSON](../../schemes/17x23x26_m5704_Q.json.gz) · [TXT](../../schemes/17x23x26_5704.txt.gz) · [Maple](../../catalogue/maple/17x23x26_rank5704_tensor.mpl.gz) |
| [⟨17,23,27⟩](recipes/17x23x27.json) | **5909** | Q | 12 | aligned block pairs | [JSON](../../schemes/17x23x27_m5909_Q.json.gz) · [TXT](../../schemes/17x23x27_5909.txt.gz) · [Maple](../../catalogue/maple/17x23x27_rank5909_tensor.mpl.gz) |
| [⟨17,23,28⟩](recipes/17x23x28.json) | **6098** | Q | 60 | aligned block pairs | [JSON](../../schemes/17x23x28_m6098_Q.json.gz) · [TXT](../../schemes/17x23x28_6098.txt.gz) · [Maple](../../catalogue/maple/17x23x28_rank6098_tensor.mpl.gz) |
| [⟨17,23,32⟩](recipes/17x23x32.json) | **6835** | Q | 60 | aligned block pairs | [JSON](../../schemes/17x23x32_m6835_Q.json.gz) · [TXT](../../schemes/17x23x32_6835.txt.gz) · [Maple](../../catalogue/maple/17x23x32_rank6835_tensor.mpl.gz) |
| [⟨17,25,26⟩](recipes/17x25x26.json) | **6181** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x25x26_m6181_Q.json.gz) · [TXT](../../schemes/17x25x26_6181.txt.gz) · [Maple](../../catalogue/maple/17x25x26_rank6181_tensor.mpl.gz) |
| [⟨17,25,28⟩](recipes/17x25x28.json) | **6615** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x25x28_m6615_Q.json.gz) · [TXT](../../schemes/17x25x28_6615.txt.gz) · [Maple](../../catalogue/maple/17x25x28_rank6615_tensor.mpl.gz) |
| [⟨17,26,26⟩](recipes/17x26x26.json) | **6437** | Q | 2 | aligned block pairs | [JSON](../../schemes/17x26x26_m6437_Q.json.gz) · [TXT](../../schemes/17x26x26_6437.txt.gz) · [Maple](../../catalogue/maple/17x26x26_rank6437_tensor.mpl.gz) |
| [⟨17,29,29⟩](recipes/17x29x29.json) | **7901** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x29x29_m7901_Q.json.gz) · [TXT](../../schemes/17x29x29_7901.txt.gz) · [Maple](../../catalogue/maple/17x29x29_rank7901_tensor.mpl.gz) |
| [⟨17,31,31⟩](recipes/17x31x31.json) | **8807** | Q | 4 | aligned block pairs | [JSON](../../schemes/17x31x31_m8807_Q.json.gz) · [TXT](../../schemes/17x31x31_8807.txt.gz) · [Maple](../../catalogue/maple/17x31x31_rank8807_tensor.mpl.gz) |
| [⟨18,23,28⟩](recipes/18x23x28.json) | **6338** | Q | 12 | aligned block pairs | [JSON](../../schemes/18x23x28_m6338_Q.json.gz) · [TXT](../../schemes/18x23x28_6338.txt.gz) · [Maple](../../catalogue/maple/18x23x28_rank6338_tensor.mpl.gz) |
| [⟨18,29,29⟩](recipes/18x29x29.json) | **8253** | Q | 4 | aligned block pairs | [JSON](../../schemes/18x29x29_m8253_Q.json.gz) · [TXT](../../schemes/18x29x29_8253.txt.gz) · [Maple](../../catalogue/maple/18x29x29_rank8253_tensor.mpl.gz) |
| [⟨18,31,31⟩](recipes/18x31x31.json) | **9241** | Q | 4 | aligned block pairs | [JSON](../../schemes/18x31x31_m9241_Q.json.gz) · [TXT](../../schemes/18x31x31_9241.txt.gz) · [Maple](../../catalogue/maple/18x31x31_rank9241_tensor.mpl.gz) |
| [⟨19,31,31⟩](recipes/19x31x31.json) | **9894** | Q | 12 | aligned block pairs | [JSON](../../schemes/19x31x31_m9894_Q.json.gz) · [TXT](../../schemes/19x31x31_9894.txt.gz) · [Maple](../../catalogue/maple/19x31x31_rank9894_tensor.mpl.gz) |
| [⟨20,31,31⟩](recipes/20x31x31.json) | **10373** | Q | 12 | aligned block pairs | [JSON](../../schemes/20x31x31_m10373_Q.json.gz) · [TXT](../../schemes/20x31x31_10373.txt.gz) · [Maple](../../catalogue/maple/20x31x31_rank10373_tensor.mpl.gz) |
| [⟨23,31,32⟩](recipes/23x31x32.json) | **12028** | Q | 6 | aligned block pairs | [JSON](../../schemes/23x31x32_m12028_Q.json.gz) · [TXT](../../schemes/23x31x32_12028.txt.gz) · [Maple](../../catalogue/maple/23x31x32_rank12028_tensor.mpl.gz) |
