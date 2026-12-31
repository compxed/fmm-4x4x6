# Two 615-product schemes for 7×11×12

Both schemes multiply a 7 × 11 matrix by an 11 × 12 matrix in **615 ordered products**. All coefficients are in {0, ±½, ±1}. The identity holds over any ring in which 2 is invertible, including matrix rings. The [main catalogue](../../matmulcatalog-index.json) selects a [balanced version of shared](../../schemes/balanced/7x11x12_m615_Q.json.gz). The addition plans below apply to the two original files. The [MMC index for this construction](matmulcatalog-index.json) includes both variants with paths relative to the repository root.

## Files

| Variant | Complete coefficients | Addition plans | Construction |
|---|---|---|---|
| **shared** | [JSON](../../schemes/7x11x12_m615_Q.json.gz) · [TXT](../../schemes/7x11x12_615.txt.gz) · [Maple](../../catalogue/maple/7x11x12_rank615_tensor.mpl.gz) | [Optimized](shared/sums-fast.json.gz) · [Baseline](shared/sums.json.gz) | [Recipe](shared/recipe.json) |
| direct | [JSON](../../schemes/direct/7x11x12_m615_Q.json.gz) · [TXT](../../schemes/direct/7x11x12_615.txt.gz) · [Maple](../../catalogue/maple/direct/7x11x12_rank615_tensor.mpl.gz) | [Optimized](direct/sums-fast.json.gz) · [Baseline](direct/sums.json.gz) | [Recipe](direct/recipe.json) |

[Counts and SHA-256 digests](results.csv) · [Coefficient order](../../README.md#coefficient-conventions) · [Input files](inputs.csv) · [Sources and notices](SOURCES.md)

## Addition counts

| Cost at one level | shared | direct |
|---|---:|---:|
| Nonzero coefficients | 13,135 | 13,042 |
| Additions without reuse | 11,821 | 11,728 |
| Baseline plan | 3,589 | 3,728 |
| **Optimized plan** | **3,213** | **3,209** |
| Additions saved from baseline | 376 | 519 |
| Additions for U + V + output | 720 + 1,143 + 1,350 | 761 + 1,103 + 1,345 |
| Scalings by ½ | 100 | 106 |
| Scalings by ⅛ | 18 | 36 |
| Longest addition chain, baseline → optimized | 22 → 20 | 27 → 20 |

The optimized `shared` plan saves 24 scalings at the cost of four more additions than `direct`. Each addition or subtraction counts once. Signs are free. The chain length counts dependent additions from input to output in evaluation order. Both plans retain the same number of scalings as their respective baselines. These are operation counts, with no runtime claim.

The [optimizer](optimize.py) combines common sums from several greedy searches. A known sum can also supply a missing summand by subtraction. For each intermediate form, the search counts which operations a replacement would add or remove and rejects cycles. For the output it groups terms by absolute weight, optimizes the transposed signed map, then reverses the graph and restores the group scales. Moving uniform factors from U and V into W explains the eighths in the plans.

## Six matching pairs

Split the axes as **4 + 3**, **5 + 6** and **6 + 6**. The seven outer products require 80 + 68 + 90 + 68 + 105 + 105 + 105 = 621 terms before merging. The `outer` field of each recipe gives the signed block maps.

1. For each of the last two ⟨4,6,6⟩ blocks, take the Kronecker product of Strassen's seven terms with the [15-term ⟨2,3,3⟩ interpolation scheme](../seeds/2x3x3_15_interp.txt). Change bases and move the two input norms of each interpolation term to W.
2. Number terms from zero. Strassen terms 4 and 6 combine with interpolation terms 3, 4 and 5 to give local indices **63, 64, 65, 93, 94, 95**. A permutation puts the entire support of V in row 5 and that of W in row 3 for each of the six terms.
3. Row 5 of V fits only in the six-row part of the 5 + 6 split. Row 3 of W fits only in the four-row part of the 4 + 3 split. The two outer maps agree there. After embedding, terms `i` and `i + 105` have the same V and W for each listed index. A common change of basis preserves these equalities.
4. Replace each pair by the single term $(U_i+U_{i+105})\otimes V_i\otimes W_i$. The first five blocks contribute 411 terms and the last two contribute 210 − 6 = 204, giving **615**.

The `VW` certificate uses indices within the last 210 terms. Add 411 to each index for the full list of 621 terms.

## Running a plan

Use Python 3.10 or later from the repository root. Inputs and outputs are flat arrays in row-major order.

~~~python
from construction.six_pairs import sumy

a, b = list(range(77)), list(range(132))
plan = sumy.load_plan()  # optimized shared plan
c = sumy.multiply(a, b, plan)
assert c == [sum(a[i*11+h] * b[h*12+j] for h in range(11))
             for i in range(7) for j in range(12)]
~~~

Use `sumy.load_plan("direct")` for the alternative or `optimized=False` for the corresponding baseline. A plan contains three stages, one for each of U, V and W. Each `shared` triple `[i,j,s]` appends node `x[i] + s*x[j]` with zero-based indices. Each output sums groups `[scale, tags]`. Each tag is a signed **one-based** node index.

## Reproduction and verification

~~~sh
python3 verify.py --six-pairs
python3 verify.py --six-pairs-mmc
python3 construction/six_pairs/rebuild.py
python3 construction/six_pairs/check_plans.py
python3 construction/six_pairs/optimize.py
python3 construction/six_pairs/ranks.py
~~~

* The [independent verifier](../../verify.py) checks 77 × 132 × 84 = **853,776 equations per file** using exact integers after clearing denominators. The first command checks all six files. The second selects only the two JSON files.
* [Reconstruction](rebuild.py) checks the five input digests, rebuilds the seven blocks and verifies the six pair relations. It compares all 615 resulting terms with each stored decomposition.
* The [schedule checker](check_plans.py) expands all four plans independently of the optimizer, checks each product against its coefficient rows up to transferred scales and counts operations and depths. The [optimizer](optimize.py) replays the selected searches and checks both optimized plans against the stored graphs.
* The [rank check](ranks.py) proves independence of all 615 columns of each of V⊗W, W⊗U and U⊗V over ℚ by reduction modulo 1,000,000,007. For fixed U it also adds Vᵢ⊗Wⱼ for distinct terms with proportional U, then repeats cyclically. The extended column sets have full ranks 669, 623, 705 for `shared` and 749, 623, 625 for `direct`. This rules out another simple pair elimination on these decompositions. Optimality of 615 remains open.
