# Exact matrix multiplication schemes

Bartosz Paprzycki · **[Browse by dimension](catalogue/README.md)** · **[Browse by construction](catalogue/by_method.md)** · [CSV](catalogue/results.csv) · [JSON index](matmulcatalog-index.json) · [Verify a scheme](#verification) · [Archive](archive/README.md)

A format ⟨m,k,n⟩ means multiplying an m × k matrix by a k × n matrix. Each scheme gives an explicit upper bound on the number of ordered bilinear products. Every format has a full set of coefficients in JSON, TXT and Maple.

Both catalogue views show **integer** and **fractional** schemes side by side when available. The [main CSV](catalogue/results.csv) and [MMC index](matmulcatalog-index.json) select one scheme per format. The [additional files](catalogue/ring_variants.csv) keep the other coefficient class accessible. For [⟨7,11,21⟩](construction/window_cuts/README.md#two-choices-for-71121) both fractional options are shown.

## Paired diagonal corrections

Two off-diagonal entries can share one output if we change the boundary correction before evaluating a smaller matrix product. For $b\ge a+3$, the [family proof](construction/diagonal/PROOF.md) gives

$$
R(a,b,2b-1)\le(a+1)b^2-3b+2+R(a,2,b-1).
$$

* [⟨4,7,13⟩](schemes/diagonal/4x7x13_m265_ZT.json.gz) uses **265 products** and 3,081 direct additions with coefficients in $\{0,\pm1\}$. The same alphabet gives [⟨3,10,19⟩ in 417](schemes/diagonal/3x10x19_m417_ZT.json.gz) and [⟨5,14,27⟩ in 1,238](schemes/diagonal/5x14x27_m1238_ZT.json.gz).
* A single pair gives [⟨5,13,25⟩ in 1,071](schemes/diagonal/5x13x25_m1071_Q.json.gz). Two pairs give [⟨5,17,31⟩ in 1,715](schemes/diagonal/5x17x31_m1715_Q.json.gz).
* For ⟨7,11,21⟩ choose [1,044 products with denominator 210](schemes/diagonal/7x11x21_m1044_Q.json.gz) or [1,048 with denominator 6](schemes/balanced/7x11x21_m1048_Q.json.gz). The latter also works in characteristics 5 and 7.

[All paired schemes and integer alternatives](construction/diagonal/README.md) · [Proof for any number of pairs](construction/diagonal/PROOF.md) · [Reconstruction and verification](construction/diagonal/README.md#reconstruction-and-verification) · [MMC release index](construction/diagonal/matmulcatalog-index.json)

<details>
<summary>Earlier releases and construction notes</summary>

**1 January 2027, unequal windows.** [Intersecting cuts and unequal cyclic windows](construction/window_cuts/README.md) give two ways to shorten a cyclic construction over $\mathbb Q$.

* **Intersecting cuts.** When two cuts meet, every product in the common group cancels. For $1\le a\le b$ this gives $R(a,b,2b)\le (a+1)b^2+2(a-1)(b-1)$. For example, [⟨5,10,20⟩ takes 672 products](schemes/window_cuts/5x10x20_m672_Q.json.gz).
* **Unequal cycles.** Three unpaired positions leave a smaller matrix multiplication. For $1\le a\le b-3$ this gives $R(a,b,2b-1)\le(a+1)b^2-3b+2a+2+R(2,a,b-2)$. The [⟨5,13,25⟩ scheme](schemes/window_cuts/5x13x25_m1073_Q.json.gz) uses **1,073 products** with common denominator 2.

The [original ⟨7,11,21⟩ construction](schemes/window_cuts/7x11x21_m1047_Q.json.gz) uses 1,047 products with denominator 210.

[General cut formula and block sums](construction/window_cuts/INTERSECTIONS.md) · [Proof for unequal cycles](construction/window_cuts/UNEQUAL.md) · [All coefficients](construction/window_cuts/README.md#coefficients) · [Reconstruction and verification](construction/window_cuts/README.md#reconstruction-and-verification) · [MMC release index](construction/window_cuts/matmulcatalog-index.json)

**1 January 2027.** [Odd cyclic windows](construction/odd_windows/README.md) give the following bound over $\mathbb Q$ for all positive integers $a,b$ and $k>\max(a,b)$.

$$
R(a,b,2k-1)\le k\big((a+1)(b+1)-2\big)-(a+b-1).
$$

One column constraint creates $a+b-1$ disjoint groups of dependent products. This gives [⟨10,16,33⟩ in **3,120 products**](schemes/odd_windows/10x16x33_m3120_Q.json.gz) and [⟨13,16,33⟩ in **3,984**](schemes/odd_windows/13x16x33_m3984_Q.json.gz). For ⟨10,16,33⟩ the [integer scheme](schemes/10x16x33_m3124_Z.json.gz) takes 3,124 products. The common denominator is now 12 for ⟨4,4,16⟩ and 2 for ⟨4,7,15⟩ and ⟨4,7,16⟩ at unchanged product counts.

[Family proof](construction/odd_windows/PROOF.md) · [Coefficients and earlier versions](construction/odd_windows/README.md#coefficients) · [Reconstruction and verification](construction/odd_windows/README.md#reconstruction-and-verification) · [MMC release index](construction/odd_windows/matmulcatalog-index.json)

**1 January 2027.** [Window projections and compositions](construction/window_derivatives/README.md) give [⟨4,7,15⟩ in **294 products**](schemes/window_derivatives/4x7x15_m294_Q.json.gz). Projecting the width-16 window removes four terms. Six linear relations among pairs of input forms remove six more. In [⟨13,14,28⟩](schemes/window_derivatives/13x14x28_m2979_Q.json.gz), aligning the edges of unequal Strassen blocks exposes eleven relations and leaves **2,979 products**.

The [⟨22,22,23⟩ input](construction/window_derivatives/README.md#trilinear-aggregation) uses 5,415 products from an independent trilinear aggregation. It gives [⟨22,22,29⟩ in 7,189](schemes/window_derivatives/22x22x29_m7189_Q.json.gz), [⟨22,28,29⟩ in 9,481](schemes/window_derivatives/22x28x29_m9481_Q.json.gz) and [⟨22,29,31⟩ in 10,488](schemes/window_derivatives/22x29x31_m10488_Q.json.gz).

[All schemes in this release](catalogue/by_method.md#window-projections-and-compositions) · [Reconstruction and verification](construction/window_derivatives/README.md#reconstruction-and-verification) · [Coefficient changes](construction/window_derivatives/balancing.csv) · [MMC release index](construction/window_derivatives/matmulcatalog-index.json)

**1 January 2027.** [Rectangular cyclic windows](construction/rectangular_windows/README.md) give bounds for every width $n=2k+e$ with $e\in\{0,1\}$ in three families over $\mathbb Q$.

* **⟨5,5,n⟩** uses at most $34k+23e$ products for $n\ge12$.
* **⟨6,6,n⟩** uses at most $47k+33e$ products for $n\ge14$. A [width-12 block](construction/rectangular_windows/README.md#bounds-for-all-widths) saves two products per copy.
* **⟨8,8,n⟩** uses at most $79k+56e$ products for $n\ge18$.

For [⟨8,8,19⟩ in **767 products**](schemes/rectangular_windows/8x8x19_m767_Q.json.gz), simplifying the coefficients reduces the number of nonzero entries from 27,201 to 15,465. The common denominator and largest absolute coefficient are both 2.

[All schemes in this release](catalogue/by_method.md#rectangular-cyclic-windows) · [Generate any width](construction/rectangular_windows/README.md#generate-any-width) · [Coefficient measures](construction/rectangular_windows/coefficients.csv) · [MMC index for this release](construction/rectangular_windows/matmulcatalog-index.json)

**31 December 2026.** [Cyclic windows for ⟨7,7,n⟩](construction/cyclic_windows/README.md#proof-for-all-widths) give $R_{\mathbb Q}(7,7,n)\le 31n+11(n\bmod 2)$ for every $n\ge16$. For [⟨7,7,19⟩ in **600 products**](schemes/cyclic_windows/7x7x19_m600_Q.json.gz), nine stages of 62 products share a 42-product correction. The largest coefficient magnitude is 8 and the common denominator is 420.

[Construction and files](construction/cyclic_windows/README.md) · [Generate any width](construction/cyclic_windows/README.md#generate-any-width) · [Coefficient measures](construction/cyclic_windows/coefficients.csv) · [MMC index for this release](construction/cyclic_windows/matmulcatalog-index.json)

**31 December 2026.** [Matching output directions](construction/frames/README.md#matching-output-directions) gives [⟨19,25,28⟩ in **7,375 products**](schemes/frames/19x25x28_m7375_Q.json.gz). A [restriction of trilinear aggregation](construction/frames/README.md#even-aggregation-and-restrictions) gives [⟨20,22,22⟩ in **4,952 products**](schemes/frames/20x22x22_m4952_Q.json.gz). The [⟨13,14,17⟩ scheme in **1,906 products**](schemes/frames/13x14x17_m1906_Z.json.gz) has integer coefficients of magnitude at most 2.

[Construction and files](construction/frames/README.md) · [Coefficient measures](construction/frames/coefficients.csv) · [Sources](construction/frames/SOURCES.md) · [MMC index for this release](construction/frames/matmulcatalog-index.json)

**31 December 2026.** [Pair elimination in grouped blocks](construction/paired_blocks/README.md) gives [⟨5,7,23⟩ in **567 products**](schemes/paired_blocks/5x7x23_m567_ZT.json.gz) with coefficients in {0, ±1} and [⟨10,23,32⟩ in **4,226 products**](schemes/paired_blocks/10x23x32_m4226_Z.json.gz) with integer coefficients of magnitude at most 2. For [⟨20,27,31⟩ in **9,046 products**](schemes/paired_blocks/20x27x31_m9046_Q.json.gz), balancing reduces the common denominator from 14,336 to 8.

[Construction and files](construction/paired_blocks/README.md#schemes) · [Coefficient measures](construction/paired_blocks/coefficients.csv) · [Sources](construction/paired_blocks/SOURCES.md) · [MMC index for this release](construction/paired_blocks/matmulcatalog-index.json)

**31 December 2026.** [Balancing the coefficients](construction/balanced/README.md) keeps each product count fixed. For [⟨5,8,19⟩](schemes/balanced/5x8x19_m526_Q.json.gz) the common denominator drops from 468,720 to 84. For [⟨19,20,28⟩](schemes/balanced/19x20x28_m5761_Q.json.gz) the number of nonzero entries drops from 1,327,663 to 354,266.

[Coefficient measures and files](construction/balanced/results.csv) · [Reconstruction](construction/balanced/README.md#reproduction) · [MMC index for this release](construction/balanced/matmulcatalog-index.json)

**31 December 2026.** A [four-edge cycle](construction/block_reductions/README.md#four-edge-cycle) gives [⟨4,4,4⟩ in **48 products**](schemes/4x4x4_m48_Q.json.gz) with coefficients in {0, ±1, ±1/2}. Restricting a square scheme gives [⟨18,19,19⟩ in **3,416**](schemes/18x19x19_m3416_Q.json.gz). A related restriction and a six-column block give [⟨19,22,28⟩ in **6,432**](schemes/19x22x28_m6432_Q.json.gz).

[Cycles, block reductions and refinements](construction/block_reductions/README.md) · [Coefficient files](construction/block_reductions/README.md#schemes) · [Sources](construction/block_reductions/SOURCES.md) · [MMC index for this release](construction/block_reductions/matmulcatalog-index.json)

**30 December 2026.** [Interpolation and aligned blocks](construction/interpolation_pairs/README.md) add **42 formats** and lower the product counts for **32 others**. Six matching pairs and a seventh shared direction save 28 products across two copies of a block. This gives [⟨14,22,22⟩ in **3,980** products](schemes/14x22x22_m3980_Q.json.gz) and [⟨16,22,22⟩ in **4,432**](schemes/16x22x22_m4432_Q.json.gz).

[All results and coefficients](construction/interpolation_pairs/README.md#schemes) · [Block origins](construction/interpolation_pairs/SOURCES.md) · [MMC index for this release](construction/interpolation_pairs/matmulcatalog-index.json) · [Reconstruction and verification](construction/interpolation_pairs/README.md#reproduction)

**30 December 2026.** [Two schemes for ⟨7,11,12⟩](construction/six_pairs/README.md) each use **615 products** over ℤ[1/2]. The original addition plan uses [`shared`](schemes/7x11x12_m615_Q.json.gz) with **3,213 additions and 118 scalings**. The [`direct` variant](schemes/direct/7x11x12_m615_Q.json.gz) uses **3,209 additions and 142 scalings**. These counts include subtractions.

[Coefficients and addition plans](construction/six_pairs/README.md#files) · [How six pairs save six products](construction/six_pairs/README.md#six-matching-pairs) · [MMC index for both variants](construction/six_pairs/matmulcatalog-index.json)

**30 December 2026.** [Pair elimination and grouped blocks](construction/pair_reductions/README.md) add **34 formats** and reduce the product counts for **30 others**. The schemes for [⟨3,9,20⟩ in **394** products](schemes/3x9x20_m394_ZT.json.gz) and [⟨3,13,28⟩ in **778**](schemes/3x13x28_m778_ZT.json.gz) use only 0 and ±1. Grouping and elimination give [⟨19,25,32⟩ in **8,249**](schemes/19x25x32_m8249_Q.json.gz) with a common denominator of 4.

[All 64 schemes](construction/pair_reductions/README.md#schemes) · [MMC index for this release](construction/pair_reductions/matmulcatalog-index.json) · [21 coefficient simplifications](construction/pair_reductions/scaling.csv) · [Reconstruction and verification](construction/pair_reductions/README.md#reproduction)

For ⟨9,25,26⟩, the [3,319-product scheme](schemes/9x25x26_m3319_Q.json.gz) requires 11 to be invertible. The [3,354-product scheme](schemes/9x25x26_m3354_Q.json.gz) remains available in characteristic 11.

**30 December 2026.** [Four cyclic families](construction/cyclic_families/README.md) give bounds for every positive width n. Two cuts give [⟨4,7,27⟩ in **540** products](schemes/4x7x27_m540_ZT.json.gz) and [⟨5,7,25⟩ in **616**](schemes/5x7x25_m616_ZT.json.gz). Appending a full period to the latter gives [⟨5,7,73⟩ in **1,720**](schemes/5x7x73_m1720_ZT.json.gz). All three use only −1, 0 and 1.

| Family | Upper bound with ternary coefficients | Other bounds and sufficient invertible denominator |
|---|---|---|
| ⟨4,6,n⟩ | 33n/2 + 20 for even n, 33n/2 + 43/2 for odd n | ⌊(148n + 197)/9⌋ with D = 480 |
| ⟨4,7,n⟩ | 19n + 29 | ⌊(930n + 1446)/49⌋ with D = 30,240 |
| ⟨5,7,n⟩ | 23n + 40, or 23n + 41 when n ≡ 25 (mod 48) | |
| ⟨5,8,n⟩ | 26n + 50 for even n, 26n + 52 for odd n | 26n + 46 with D = 2 |

[Proofs and generator](construction/cyclic_families/README.md#uniform-bounds) · [Three schemes in JSON, TXT and Maple](construction/cyclic_families/README.md#three-catalogue-entries) · [MMC index for this release](construction/cyclic_families/matmulcatalog-index.json) · [Earlier ⟨3,12,n⟩ bound of 25n + 42 over ℤ[1/2]](construction/two_periods/README.md#all-positive-widths)

**30 December 2026.** [Two periods and paired cuts](construction/two_periods/README.md) add **22 formats** and lower the product counts for **29 others**. Examples include [⟨4,7,31⟩ in **598** products](schemes/4x7x31_m598_ZT.json.gz) and [⟨3,12,25⟩ in **636**](schemes/3x12x25_m636_ZT.json.gz). Both use only 0 and ±1.

**For every positive n, ⟨3,12,n⟩ takes at most 25n + 42 products over ℤ[1/2].** The [proof and twelve blocks](construction/two_periods/README.md#all-positive-widths) use only denominators dividing 8. The [generator](construction/two_periods/family.py) writes the coefficients for a specified width.

[All 51 results](construction/two_periods/results.csv) · [MMC index for the 51 schemes](construction/two_periods/matmulcatalog-index.json) · [Reconstruction and verification](construction/two_periods/README.md#reproduction)

The earlier [block substitutions and pair eliminations](construction/replacements/README.md) cover **215 formats**. Both [⟨3,8,20⟩ in 336 products](schemes/rebuilt/3x8x20_m336_Q.json.gz) and the earlier [⟨8,8,13⟩ in 554](schemes/rebuilt/8x8x13_m554_Q.json.gz) use a common denominator of **2**. Two rounds of elimination give [⟨6,19,22⟩ in **1,558**](schemes/6x19x22_m1558_Q.json.gz) and [⟨6,22,23⟩ in **1,847**](schemes/6x22x23_m1847_Q.json.gz). These shorter blocks reduce the counts in [seven larger formats](construction/replacements/README.md#shorter-products).

[All 215 results](construction/replacements/results.csv) · [MMC index for this release](construction/replacements/matmulcatalog-index.json) · [Reconstruction and verification](construction/replacements/README.md#reproduction)

The [grid and elimination release](construction/family_349/README.md) covers 16 lower product counts, 57 sparser coefficient sets at equal counts and [⟨9,23,35⟩ in **4,167** products](schemes/9x23x35_m4167_Q.json.gz). That release’s [⟨3,4,9⟩ scheme](schemes/variants/3x4x9_m80_Q.json.gz) has **80 products**, a least common denominator of **6** and **1,226 nonzero coefficients**. [All 74 results](construction/family_349/results.csv) · [JSON index](construction/family_349/matmulcatalog-index.json) · [Reconstruction](construction/family_349/README.md#reproduction)

The [earlier grouped 2×3×4 release](construction/grouped_234/README.md) contains eleven schemes with least common denominator 4. Its [coefficient files](construction/grouped_234/README.md#schemes), [JSON index](construction/grouped_234/matmulcatalog-index.json) and [reconstruction](construction/grouped_234/README.md#reproduction) preserve that release.

The [coordinate and grid release](construction/coordinates/README.md) covered [98 additional formats](construction/coordinates/SCHEMES.md#new-formats), [21 lower product counts](construction/coordinates/SCHEMES.md#lower-counts) and [74 alternative coefficient sets at the same count](construction/coordinates/SCHEMES.md#same-count). The [release tables](construction/coordinates/SCHEMES.md) retain those files and [41 additional variants](construction/coordinates/SCHEMES.md#additional-variants). The two catalogue views above link to the current selections.

The [38 practical grid schemes](construction/grid_variants/README.md) include [13 lower counts](construction/grid_variants/README.md#lower-product-counts) and [25 equal-count alternatives](construction/grid_variants/README.md#equal-product-counts) with fewer nonzero coefficients and smaller common denominators. [Reconstruction](construction/grid_variants/rebuild.py) · [Polynomial proof](construction/grid_variants/geometry/verify_family.py)

[Five schemes from edge partitions](construction/edge_groups/README.md) cover ⟨4,8,61⟩ through [⟨4,8,64⟩ in 1,375 products](schemes/4x8x64_m1375_Q.json.gz) and [⟨4,9,81⟩ in 1,944](schemes/4x9x81_m1944_Q.json.gz). For the nine-point grid, each line of the affine plane of order three groups three edges. The twelve lines let us use three copies of ⟨3,4,9⟩. [Results](construction/edge_groups/results.csv) · [Reconstruction](construction/edge_groups/rebuild.py)

[58 derived schemes](construction/derived/README.md) add 43 formats and lower the product count for 15 others. They include [⟨13,16,32⟩ in 3,824 products](schemes/13x16x32_m3824_Q.json.gz) and [⟨8,8,31⟩ in 1,253](schemes/8x8x31_m1253_Q.json.gz). [All 58 results](construction/derived/results.csv) · [Construction plans](construction/derived/plan.json)

</details>

[Licence and attribution](NOTICE.md) · [CC BY 4.0 for coefficients](LICENSE) · [MIT for code](LICENSE-CODE) · [Cite this collection](CITATION.cff)

## How the schemes are found

Each scheme specifies three coefficient matrices per product. The first two define linear forms $U_t(A)$ and $V_t(B)$. The third, $W_t$, distributes their product across the entries of the output. A scheme with $r$ products satisfies

$$
AB = \sum_{t=1}^{r} U_t(A)\,V_t(B)\,W_t.
$$

The search is for triples of factors that make this identity hold for every A and B. The order of the two inputs is fixed, so the schemes also work on matrix blocks. Counts exclude additions and multiplication by scalar constants.

1. **Find a geometric pattern.** In [⟨4,4,6⟩](CONSTRUCTION.md), three incidence matrices encode which points and linear forms pair nontrivially. The nonzero entries pick out 48 triangles. Each triangle gives one product. The missing part splits into 12 blocks of two products each, giving 48 + 24 = 72.
2. **Solve for the missing factor.** In [⟨3,4,9⟩](GRID.md), interpolation nodes suggest pairs of input forms U and output weights W. Fixing those pairs makes the equations linear in V. Solving them exactly gives 48 node products, 24 block products and 8 mixed products.
3. **Share products across lines.** In the [three-axis grid](construction/projected_grids/README.md#latin-cube), all three lines through a node use the same pairs of U and W. Their contributions combine in V. A smaller matrix product covers the remaining directions.
4. **Project before completing the grid.** In the earlier [⟨3,8,20⟩ construction](construction/quotients/README.md#the-latin-cube), quotienting 27 columns by seven directions removes all 56 missing scalar directions. The original 192 vertex pairs and 144 line pairs suffice. Solve for V on the smaller space.
5. **Reuse a scheme in other dimensions.** Split a matrix into blocks, restrict it to a subspace or use one scheme inside another. For example, splitting 25 columns into 16 and 9 gives 182 + 104 = 286 products for ⟨4,4,25⟩. Using the same 182-product scheme inside Strassen's seven products gives 1,274 for ⟨8,8,32⟩.
6. **Adapt the inner products to the blocks.** In [⟨8,8,31⟩](construction/derived/README.md#strassen-on-blocks), split 31 columns into 16 and 15. Four products need the wider blocks and three can use the narrower ones. This gives 4 × 182 + 3 × 175 = 1,253.
7. **Look for redundant products.** When several terms share a factor, a linear dependence among their other factors can let us remove a term and adjust the surviving weights. [The resulting scheme for ⟨20,28,32⟩](BLOCKS.md#reductions-by-linear-dependence) uses 9,615 products.
8. **Choose the grid for the target product.** In the [practical 80-product grid](construction/grid_variants/README.md#why-the-grid-matters), two pairs of terms share a left factor up to scaling. When the blocks are 6 × 4 × 3, each pair costs 105 products together or 108 separately. This gives 76 × 54 + 2 × 105 = 4,314.
9. **Change coordinates before restricting a dimension.** For [⟨13,13,27⟩](construction/coordinates/README.md#projections-and-elimination), start with 2,716 terms on 28 columns. Removing one direction leaves 2,712 products. Linear relations among the remaining terms bring the count to 2,691.
10. **Align the coordinates of adjacent blocks.** In [⟨12,32,35⟩](construction/grouped_234/README.md#twelve-eliminations), four pairs of the 20 outer terms share a left factor. Expanding the grouped terms gives 7,352 products. A permutation in the twelve single blocks makes twelve signed dependencies visible.
11. **Check pairs after changing the block coordinates.** In [⟨9,23,27⟩](construction/family_349/README.md#pair-elimination), 18 independent relations among the W and U pairs remove 21 terms after simplification. The resulting scheme uses 3,147 products.
12. **Repeat the search with the updated factors.** In [⟨6,19,22⟩](construction/replacements/README.md#two-rounds-of-elimination), four relations among W and U pairs let us redistribute the V factors. The new V and W pairs then expose four more relations.
13. **Let two cycles close separately.** For [⟨4,7,31⟩](construction/two_periods/README.md#two-periods), use periods 15 and 16. The cycles advance together 15 times at 38 products each. The last step takes 28, giving 598 in total.
14. **Extend a cut to every width.** Keep 13 positions from a 16-cycle and 12 from an 18-cycle to get [⟨5,7,25⟩ in 616 products](construction/cyclic_families/README.md#how-the-cuts-work). Each additional 48 columns costs 1,104 products. A finite list of decompositions covers the other residues.
15. **Change a pair to expose a relation.** Two terms sharing a proportional factor admit opposite changes to their other factors. For [⟨3,9,20⟩](construction/pair_reductions/README.md#pair-elimination), two such changes reveal two independent relations among the U and V pairs. Removing both terms preserves ternary coefficients.
16. **Align the boundary rows.** For [⟨7,11,12⟩](construction/six_pairs/README.md#six-matching-pairs), two interpolation blocks meet on six terms whose V and W factors are identical. Adding each pair of U forms reduces 621 products to 615.
17. **Look beyond identical pairs.** At the [intersection of two interpolation blocks](construction/interpolation_pairs/README.md#seven-shared-directions), a linear combination of three pairs fits the same two planes as six individual pairs. Four matching positions in the 4×4×4 factor give four additional eliminations.
18. **Lift a cycle through four frames.** Each edge supplies four choices of paired columns and three terms per choice. [Changing coordinates and rescaling](construction/block_reductions/README.md#four-edge-cycle) keeps all 48 products and leaves 783 nonzero coefficients.
19. **Cut a square scheme along a hyperplane.** The restriction makes certain changes to the third factor invisible in the trace. Use that freedom to cancel terms, then search for [linear relations among the remaining pairs](construction/block_reductions/README.md#restrictions-and-sums).
20. **Balance the coefficients at fixed rank.** For [⟨6,21,29⟩](construction/balanced/README.md#operations), a sequence of changes of basis removes 25,759 nonzero coefficients and two scalar multiplications. The 2,155 ordered products remain unchanged.
21. **Share the odd column across two outputs.** The difference of two nested projections singles out one coordinate. Pairing the other six reduces the [correction](construction/cyclic_windows/README.md#odd-widths) to a 7 × 3 by 3 × 2 product and seven individual products.
22. **Use different window sizes.** Keep both signs up to the longer of two [cyclic windows](construction/rectangular_windows/GEOMETRY.md). For ⟨7,8,19⟩ the orientation (8,7) shares three pairs across two outputs and uses 678 products.
23. **Align the shorter edges.** Move selected coordinates to the edge of a larger block before embedding it. The resulting [pair relations](construction/window_derivatives/README.md#pair-elimination-and-aligned-blocks) let one product replace several contributions to the output.
24. **Project out one column.** Identify two column forms in a cyclic window. Their [telescoping sums](construction/odd_windows/PROOF.md) give one elimination at each of $a+b-1$ offsets. For larger widths the [shared column correction](construction/rectangular_windows/GEOMETRY.md#sharing-two-outputs) can use fewer products.

## Catalogue by construction

Choose a family to see its formats, costs and coefficients. Each format appears once, grouped by the construction of its selected scheme. A family may include sums or restrictions derived from a common starting scheme.

| Construction family | Method |
|---|---|
| [Paired diagonal corrections](catalogue/by_method.md#paired-diagonal-corrections) | Route a pair of boundary terms to one output and include it in a smaller product · [Notes](construction/diagonal/README.md) |
| [Intersecting cuts and unequal cyclic windows](catalogue/by_method.md#intersecting-cuts-and-unequal-cyclic-windows) | Cancel entire groups at intersections, or close a gap with a smaller matrix product · [Notes](construction/window_cuts/README.md) |
| [Odd windows and coefficient refinements](catalogue/by_method.md#odd-windows-and-coefficient-refinements) | Project one column, share its correction or reduce denominators by changing coordinates · [Notes](construction/odd_windows/README.md) |
| [Window projections and compositions](catalogue/by_method.md#window-projections-and-compositions) | Project a window, align block coordinates and remove dependent products · [Notes](construction/window_derivatives/README.md) |
| [Rectangular cyclic windows](catalogue/by_method.md#rectangular-cyclic-windows) | Use two window lengths, share the odd-column correction and join column blocks · [Notes](construction/rectangular_windows/README.md) |
| [Cyclic windows](catalogue/by_method.md#cyclic-windows) | Overlap seven-vector windows, correct two columns together at odd widths and join blocks · [Notes](construction/cyclic_windows/README.md) |
| [Output directions and aggregation](catalogue/by_method.md#output-directions-and-aggregation) | Match output lines across rectangular blocks or restrict a trilinear aggregation · [Notes](construction/frames/README.md) |
| [Paired blocks](catalogue/by_method.md#paired-blocks) | Group shared factors, eliminate dependent products and reuse the simplified blocks · [Notes](construction/paired_blocks/README.md) |
| [Four-edge cycle](catalogue/by_method.md#four-edge-cycle) | Lift four frames around a cycle and balance the three factors · [Notes](construction/block_reductions/README.md#four-edge-cycle) |
| [Shared directions](catalogue/by_method.md#shared-directions) | Align subspaces of two blocks and eliminate dependent pairs · [Notes](construction/block_reductions/README.md#shared-directions) |
| [LITA restrictions and sums](catalogue/by_method.md#lita-restrictions-and-sums) | Restrict a square product, eliminate terms and join rectangular blocks · [Notes](construction/block_reductions/README.md#restrictions-and-sums) |
| [Block reductions and refinements](catalogue/by_method.md#block-reductions-and-refinements) | Group shared factors and simplify coefficients by exact transformations · [Notes](construction/block_reductions/README.md#coefficient-refinements) |
| [Triangles](catalogue/by_method.md#triangles) | Match incident triples, then correct the residual in 12 blocks · [Notes](CONSTRUCTION.md) |
| [Interpolation](catalogue/by_method.md#interpolation) | Evaluate at projective points and interpolate · [Notes](INTERPOLATION.md) |
| [Interpolation and aligned blocks](catalogue/by_method.md#interpolation-and-aligned-blocks) | Align two copies of a block, eliminate dependent pairs and reuse the result · [Notes](construction/interpolation_pairs/README.md) |
| [Six shared pairs](catalogue/by_method.md#six-shared-pairs) | Align two interpolation blocks and merge six equal V and W pairs · [Notes](construction/six_pairs/README.md) |
| [Cyclic schemes](catalogue/by_method.md#cyclic-schemes) | Rotate a local construction and restrict columns · [Notes](CYCLIC.md) |
| [Two periods and paired cuts](catalogue/by_method.md#two-periods-and-paired-cuts) | Match two cyclic periods, project column pairs and join blocks · [Notes](construction/two_periods/README.md) |
| [The 80-product grid](catalogue/by_method.md#the-80-product-grid) | Solve for the missing factor in the 3×4×9 grid · [Notes](GRID.md) |
| [Pair elimination](catalogue/by_method.md#pair-elimination) | Eliminate dependent pairs of factors and reuse the reduced schemes · [Notes](construction/pair_reductions/README.md#pair-elimination) |
| [Projections and elimination](catalogue/by_method.md#projections-and-elimination) | Project a dimension and eliminate terms sharing one proportional factor · [Notes](construction/coordinates/README.md#projections-and-elimination) |
| [Sums and corner blocks](catalogue/by_method.md#sums-and-corner-blocks) | Join projected schemes along an axis or fit them to seven Strassen blocks · [Notes](construction/coordinates/README.md#sums-and-corner-blocks) |
| [Grouped 2x3x4 products](catalogue/by_method.md#grouped-2x3x4-products) | Group four pairs of outer terms and align the inner coordinates · [Notes](construction/grouped_234/README.md) |
| [Grouped grid blocks](catalogue/by_method.md#grouped-grid-blocks) | Combine products with a shared factor before expanding a block grid · [Notes](construction/pair_reductions/README.md#grouped-grids) |
| [Practical grid blocks](catalogue/by_method.md#practical-grid-blocks) | Shorten blocks and combine proportional factors of the 80-product grid · [Notes](construction/grid_variants/README.md#lower-product-counts) |
| [XOR grid and sums](catalogue/by_method.md#xor-grid-and-sums) | Use XOR labels on 20 columns, then reuse the grid in larger sums · [Notes](construction/grid_variants/README.md#equal-product-counts) |
| [Latin cube](catalogue/by_method.md#latin-cube) | Share node products across three axes in 3×8×27 · [Notes](construction/projected_grids/README.md#latin-cube) |
| [Projected grids](catalogue/by_method.md#projected-grids) | Complete the 4×4×16, 4×5×25 and 4×6×36 grids using projections · [Notes](construction/projected_grids/README.md#projected-grids) |
| [Projections by edge partitions](catalogue/by_method.md#projections-by-edge-partitions) | Pair the edges of an eight-point grid or group nine points along affine lines · [Notes](construction/edge_groups/README.md) |
| [Grid quotients and restrictions](catalogue/by_method.md#grid-quotients-and-restrictions) | Project the column space, then solve for the missing factor or restrict a symmetric grid · [Notes](construction/quotients/README.md) |
| [Sums from grid quotients](catalogue/by_method.md#sums-from-grid-quotients) | Combine a smaller grid scheme with other known products · [Notes](construction/quotients/README.md#block-sums) |
| [Strassen on blocks](catalogue/by_method.md#strassen-on-blocks) | Choose rectangular blocks and adapt the seven products to their dimensions · [Notes](construction/derived/README.md#strassen-on-blocks) |
| [Grouping and substitution](catalogue/by_method.md#grouping-and-substitution) | Combine proportional outputs or replace inner schemes within a fixed plan · [Notes](construction/derived/README.md#grouping-and-substitution) |
| [Axis splits and tensor products](catalogue/by_method.md#axis-splits-and-tensor-products) | Join two schemes along one axis or multiply their dimensions coordinatewise · [Notes](construction/derived/README.md#axis-splits-and-tensor-products) |
| [Shortened blocks](catalogue/by_method.md#shortened-blocks) | Trim the last block along an axis · [Notes](SHORTENED.md) |
| [Unequal blocks](catalogue/by_method.md#unequal-blocks) | Choose different block sizes along several axes · [Notes](BLOCKS.md#earlier-block-plans) |
| [Folded blocks and subspaces](catalogue/by_method.md#folded-blocks-and-subspaces) | Choose subspaces so that some inner products use smaller factors · [Notes](BLOCKS.md#earlier-block-plans) |
| [Grouped products](catalogue/by_method.md#grouped-products) | Combine terms sharing a factor into a rectangular product · [Notes](GROUPED.md) |
| [Block sums](catalogue/by_method.md#block-sums) | Split a dimension and add the costs of smaller products · [Notes](BLOCKS.md#propagation-through-blocks) |
| [Linear elimination](catalogue/by_method.md#linear-elimination) | Remove a dependent term and redistribute its coefficients · [Notes](BLOCKS.md#reductions-by-linear-dependence) |

## Reading the results

The **Integer** and **Fractional** columns each show the lowest product count found in that class among selected and superseded schemes for the format. The bold count, method and construction group refer to the current selection. Each count links to its own JSON, TXT and Maple files. When a fractional alternative is shown alongside the selected count, $D$ gives the common denominator for each. A blank cell means that no such variant is listed. Integer includes both ZT and Z. Fractional includes Q only.

**The coefficient ring matters.** The 182-product scheme for ⟨4,4,16⟩ and the 297-product scheme for ⟨4,4,26⟩ require 2 and 3 to be invertible. For rings where only 2 is known to be invertible, use the [187-product](schemes/4x4x16_m187_Q.json) and [302-product](schemes/4x4x26_m302_Q.json) alternatives. For ⟨3,8,27⟩, the 462 products require 2 to be invertible. The [476-product scheme](schemes/3x8x27_m476_ZT.json.gz) has ternary coefficients.

The [4×4×6 scheme](schemes/variants/4x4x6_m72_Q.json.gz) uses 72 products and 954 nonzeros with common denominator 2. The [earlier coefficients](schemes/4x4x6_m72_Q.json) remain available for the original construction.

The [balanced 3×4×9 scheme](schemes/balanced/3x4x9_m80_Q.json.gz) has 80 products, 1,225 nonzeros and common denominator 6. The [balanced 7×11×12 scheme](schemes/balanced/7x11x12_m615_Q.json.gz) uses the shared construction. Its original [addition plans](construction/six_pairs/README.md) remain with the files they implement.

The [archive](archive/README.md) keeps retired schemes at their original ranks. A format can return to the active catalogue with fewer products. Earlier releases keep their file paths so that their constructions and citations remain reproducible.

The [equal-count variants](construction/coordinates/SCHEMES.md#same-count) use fewer nonzero coefficients or a smaller common denominator. For ⟨3,17,23⟩, the [842-product scheme](schemes/balanced/3x17x23_m842_Q.json.gz) has common denominator 60. The [843-product scheme](schemes/3x17x23_m843_ZT.json.gz) uses integer coefficients.

For ⟨13,16,29⟩ the 3,549-product scheme requires 3 to be invertible in addition to 2. For ⟨17,23,32⟩ the 6,835-product scheme requires 5 in addition to 2 and 3. The [3,552-product](schemes/13x16x29_m3552_Q.json.gz) and [6,842-product](schemes/17x23x32_m6842_Q.json.gz) schemes remain available. See also the [two scalings of the earlier ⟨7,8,30⟩ and ⟨7,8,31⟩ schemes](construction/interpolation_pairs/README.md#two-scalings).

The [15 revised formats](construction/derived/README.md#earlier-coefficients) retain their earlier files. Seven used a new prime in the denominators of that release.

## Verification

Run the following from the repository root with Python 3.10 or later. The [independent verifier](verify.py) works directly from the coefficients. It checks every coefficient of every ordered product of entries, using exact arithmetic after clearing denominators.

~~~sh
# Check one file
python3 verify.py schemes/4x4x4_m48_Q.json.gz

# Check paired diagonal corrections and their integer alternatives
python3 construction/diagonal/verify.py --all --encodings --pairs --jobs 3
python3 construction/diagonal/rebuild.py --all
python3 verify.py --diagonal --jobs 3

# Check intersecting cuts and unequal cycles, then reconstruct their JSON
python3 construction/window_cuts/verify.py --all --encodings --pairs --jobs 3
python3 construction/window_cuts/rebuild.py --all
python3 verify.py --window-cuts --jobs 3

# Check odd windows and reconstruct the selected files
python3 construction/odd_windows/verify.py --all --encodings --pairs --jobs 3
python3 construction/odd_windows/rebuild.py --all
python3 verify.py --odd-windows --jobs 3

# Check the additional coefficient class in both catalogue views
python3 verify.py --ring-variants --jobs 3

# Check direct projections and block compositions with C++17 and GMP
python3 construction/window_derivatives/verify.py --encodings --pairs 4x7x15 13x14x28
python3 construction/window_derivatives/rebuild.py 4x7x15 13x14x28

# Check the finite base cases for 5x5xn, 6x6xn and 8x8xn with C++17 and GMP
python3 construction/rectangular_windows/verify.py --families

# Check the base cases of the 7x7xn bound with C++17 and GMP
python3 construction/cyclic_windows/verify.py --family

# Check cyclic windows and their block sums in all three encodings
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --window-derivatives --kernel /tmp/fmm-check --jobs 3
python3 verify.py --rectangular-windows --kernel /tmp/fmm-check --jobs 3
python3 verify.py --cyclic-windows --kernel /tmp/fmm-check --jobs 3

# Check output groups and aggregation with a standalone C++17 and GMP verifier
python3 construction/frames/verify.py 13x14x17 19x25x28 20x22x22
python3 construction/frames/verify.py --all

# Check all three encodings of the same release
python3 verify.py --frames --kernel /tmp/fmm-check --jobs 2

# Check paired blocks in all three encodings or in MMC JSON alone
python3 verify.py --paired-blocks --kernel /tmp/fmm-check --jobs 3
python3 verify.py --paired-blocks-mmc --kernel /tmp/fmm-check --jobs 3

# Check balanced coefficients and replay selected transformations
python3 verify.py --balanced --kernel /tmp/fmm-check --jobs 3
python3 verify.py --balanced-mmc --kernel /tmp/fmm-check --jobs 3
python3 construction/balanced/rebuild.py 3x4x9 6x21x29

# Check the earlier cycles and block reductions
python3 verify.py --block-reductions --kernel /tmp/fmm-check --jobs 3
python3 verify.py --block-reductions-mmc --kernel /tmp/fmm-check --jobs 3

# Check the retired formats separately
python3 verify.py --archive --kernel /tmp/fmm-check --jobs 3

# Check both 615-product variants in all encodings and expand all four addition plans
python3 verify.py --six-pairs
python3 construction/six_pairs/check_plans.py

# Check the aligned block schemes and both alternate scalings
python3 verify.py --interpolation-pairs --kernel /tmp/fmm-check --jobs 3
python3 construction/interpolation_pairs/rule.py

# Check all 64 pair reductions and block constructions in three encodings
python3 verify.py --pair-reductions --kernel /tmp/fmm-check --jobs 3

# Check the three catalogue entries and the four uniform families
python3 verify.py --cyclic-families --kernel /tmp/fmm-check --jobs 3
python3 construction/cyclic_families/check.py --jobs 3
python3 construction/cyclic_families/family.py 5x8-D2 59 --out /tmp/5x8x59.json.gz
python3 construction/cyclic_families/check.py --file /tmp/5x8x59.json.gz

# Check the original 51 cyclic schemes and sums, then the 3x12xn bound
python3 verify.py --two-periods --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-312 --kernel /tmp/fmm-check --jobs 3
python3 construction/two_periods/rebuild.py
python3 construction/two_periods/family.py 173 --out /tmp/3x12x173.json.gz
python3 verify.py --family-312-output 173 /tmp/3x12x173.json.gz

# Check the 215 rebuilt schemes in JSON or in all three encodings
python3 verify.py --rebuilt-mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --rebuilt --kernel /tmp/fmm-check --jobs 3

# Check the 74 grid, sum and elimination schemes, or just their JSON files
python3 verify.py --family-349 --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-349-mmc --kernel /tmp/fmm-check --jobs 3
python3 construction/family_349/rebuild.py

# Check the earlier eleven grouped 2x3x4 schemes in all three encodings
python3 verify.py --grouped-234 --kernel /tmp/fmm-check --jobs 3

# Check just their JSON, or check the 24 inner schemes and the three alternatives
python3 verify.py --grouped-234-mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --grouped-234-extras --kernel /tmp/fmm-check --jobs 3
python3 construction/grouped_234/rebuild.py --jobs 3

# Verify the original 193 coordinate and grid schemes, then their 41 separate variants
python3 verify.py --coordinates --kernel /tmp/fmm-check --jobs 3
python3 verify.py --alternatives --kernel /tmp/fmm-check --jobs 3

# Reproduce the 168 coordinate constructions and 68 grid constructions
python3 construction/coordinates/cuts/rebuild.py
python3 construction/coordinates/blocks/rebuild.py --jobs 2

# Verify all three encodings of the 38 practical grid schemes
python3 verify.py --grid-variants --kernel /tmp/fmm-check --jobs 3

# Recover both input grids, then all 38 schemes
python3 construction/grid_variants/geometry/build_inputs.py
python3 construction/grid_variants/rebuild.py

# Check the five edge partitions and restrictions in all three encodings
python3 verify.py --edge-groups --kernel /tmp/fmm-check --jobs 3

# Rebuild the five schemes and compare their coefficients
python3 construction/edge_groups/rebuild.py

# Check all 58 derived schemes in TXT, MMC JSON and Maple
python3 verify.py --derived --kernel /tmp/fmm-check --jobs 3
~~~

The [aligned blocks and their sums](construction/interpolation_pairs/README.md) account for **5,066,026,890** equations per encoding. The two alternate scalings add **5,836,096**. Use `--interpolation-pairs-mmc` for JSON alone.

The [64 pair reductions and block constructions](construction/pair_reductions/README.md) account for **7,002,256,326** equations per encoding. Use `--pair-reductions-mmc` for JSON alone.

The three [cyclic family entries](construction/cyclic_families/README.md) account for **7,865,186** equations per encoding. Use `--cyclic-families-mmc` for JSON alone. The separate [family verifier](construction/cyclic_families/check.py) checks 277 blocks and recomputes 739 residue cases.

The original 51 cyclic schemes and sums account for **68,428,483** equations per encoding. Use `--two-periods-mmc` for JSON alone. The 12 family blocks account for **34,933,680** equations including the shared 25-column block. The independent verifier also checks the bound for all 104 residues.

The 215 rebuilt schemes account for **9,939,320,549** equations per encoding. The 74 grid, sum and elimination schemes account for **3,314,363,850** equations per encoding. The eleven grouped 2×3×4 schemes account for **2,098,922,985** equations per encoding. The 193 coordinate and grid schemes account for **8,574,507,366** equations per encoding. Use `--coordinates-mmc` for their JSON files alone. The 38 revised schemes account for **671,547,213** equations per encoding. The five edge projections and restrictions account for **24,508,176** equations per encoding. The 58 derived schemes account for **5,968,773,377** equations per encoding. Omit `--kernel /tmp/fmm-check` for the slower Python implementation. The [release notes](construction/derived/README.md#verification) also give a JSON-only command.

<details>
<summary>Reproduce the 154 grid quotients, restrictions and sums</summary>

~~~sh
# Check the 154 results in TXT, MMC JSON and Maple
python3 verify.py --quotients --jobs 3

# Rebuild the geometric schemes and sums
python3 construction/quotients/research/rebuild.py
python3 construction/quotients/compose_all.py
~~~

</details>

<details>
<summary>Reproduce the previous 43 results</summary>

~~~sh
python3 verify.py --projected --jobs 3

# Rebuild the schemes and check the projections
python3 construction/projected_grids/build.py
python3 construction/projected_grids/structure.py
python3 construction/projected_grids/latin.py
python3 construction/projected_grids/local18.py
~~~

</details>

<details>
<summary>Verify the entire catalogue and repeat the rank surveys</summary>

The verifier checks (mkn)² coefficient equations per encoding of each ⟨m,k,n⟩ scheme. For speed, use a little-endian host and a C++17 compiler with unsigned 128-bit integer support. The [kernel](verify_kernel.cpp) uses a modulus strictly larger than the [absolute bound](GRID.md#exact-verification) for each residual. For larger bounds the driver checks disjoint blocks or uses Python integers.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --kernel /tmp/fmm-check --jobs 3 --seeds
python3 verify.py --history --kernel /tmp/fmm-check --jobs 3
FMM_TEST_KERNEL=/tmp/fmm-check python3 -m unittest discover -s tests -v
sha256sum --quiet -c SHA256SUMS
~~~

The first verifier command checks the current JSON files. The second checks all three encodings and the auxiliary inputs. The third checks earlier schemes, including variants with the same product count. The Maple check parses literal arrays without invoking Maple.

~~~sh
python3 construction/block_sums/compose.py
python3 construction/dependencies/check.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
python3 catalogue/render.py
~~~

These commands reconstruct 90 block sums, replay 25 elimination certificates, repeat both rank surveys and check the two catalogue views against the CSV and registered history. After updating the selections, run `python3 catalogue/render.py --write` to refresh both views and the construction guide above.

</details>

## Coefficient conventions

The index distinguishes ternary coefficients (**ZT**, −1, 0, 1), other integer coefficients (**Z**) and rational coefficients with nontrivial denominators (**Q**). For Q, the least common denominator in the [CSV](catalogue/results.csv) must be invertible. Scalar coefficients act centrally.

The [MMC format](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/PUBLISHING_SCHEMES.md) stores the three dimensions in `n` and the product count in `m`. Each product has one row in each of `u`, `v` and `w`. Integers are JSON numbers and fractions are strings such as `"-1/8"`.

| Factor | Shape | MMC JSON | TXT |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` | `i*n+l` |

TXT files concatenate U, V and W in row-major order on each line. Maple triads store U, V and the transpose of W. Files ending in `.gz` are compressed. The verifier reads them directly. To extract a TXT and Maple pair from JSON, run `python3 construction/encode_blocks.py 4x4x16 --out extracted`.

## History and credits

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions. [Sources and notices](SOURCES.md) credit the input schemes and their authors.

[Earlier construction tables](HISTORY.md) preserve the original coefficients and reproduction commands. The [184-product family](construction/two_factor/README.md) and [earlier node grids](NODE_GRIDS.md) remain available.
