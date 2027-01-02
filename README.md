# Exact matrix multiplication schemes

Bartosz Paprzycki · **[Browse by dimension](catalogue/README.md)** · **[Browse by construction](catalogue/by_method.md)** · [CSV](catalogue/results.csv) · [JSON index](matmulcatalog-index.json) · [Addition schedules](construction/additions/README.md) · [Verify a scheme](#verification) · [Changelog](CHANGELOG.md) · [Archive](archive/README.md)

A format ⟨m,k,n⟩ means multiplying an m × k matrix by a k × n matrix. Each scheme gives an explicit upper bound on the number of ordered bilinear products. Every format has a full set of coefficients in JSON, TXT and Maple.

Both catalogue views show **integer** and **fractional** schemes side by side when available. The [main CSV](catalogue/results.csv) and [MMC index](matmulcatalog-index.json) select one scheme per format. The [additional files](catalogue/ring_variants.csv) keep the other coefficient class accessible. When several fractional versions are shown, D gives the least common denominator of each scheme. An alternative can avoid a prime required by the selected scheme even when its D is larger.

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
7. **Look for redundant products.** A dependence among pairs of factors lets us remove a term and adjust the surviving weights. In the earlier scheme for [⟨19,28,32⟩](construction/dual_blocks/README.md#unequal-blocks), seven relations among V and W pairs reduce 9,144 products to 9,137.
8. **Choose the grid for the target product.** In the [practical 80-product grid](construction/grid_variants/README.md#why-the-grid-matters), two pairs of terms share a left factor up to scaling. When the blocks are 6 × 4 × 3, each pair costs 105 products together or 108 separately. This gives 76 × 54 + 2 × 105 = 4,314.
9. **Change coordinates before restricting a dimension.** For [⟨13,13,27⟩](construction/coordinates/README.md#projections-and-elimination), start with 2,716 terms on 28 columns. Removing one direction leaves 2,712 products. Linear relations among the remaining terms bring the count to 2,691.
10. **Align the coordinates of adjacent blocks.** In [⟨12,32,35⟩](construction/grouped_234/README.md#twelve-eliminations), four pairs of the 20 outer terms share a left factor. Expanding the grouped terms gives 7,352 products. A permutation in the twelve single blocks makes twelve signed dependencies visible.
11. **Check pairs after changing the block coordinates.** In the earlier scheme for [⟨9,23,27⟩](construction/family_349/README.md#pair-elimination), 18 independent relations among the W and U pairs remove 21 terms after simplification. The resulting scheme uses 3,147 products.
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
25. **Pair boundary corrections.** [Combine two off-diagonal entries](construction/diagonal/PROOF.md) into one output of a smaller matrix product.
26. **Cut unequal cycles.** [Remove a shared prefix and one long label](construction/cyclic_cuts/PROOF.md), then use equal sums of pairs of factors to eliminate products. A third cut removes the remaining diagonal corrections.
27. **Fit products to the surviving layers.** [Split each axis into layers](construction/integer_layers/PROOF.md). For each outer term, keep only the layers that contribute on both sides and choose a smaller product for the resulting dimensions.
28. **Group unequal blocks.** In [⟨20,28,32⟩](construction/dual_blocks/README.md#unequal-blocks), 24 pairs share an output direction. Combining inner widths 4 and 3 gives 24 products of size ⟨5,7,16⟩ and leaves three smaller products, for 9,456 in total.
29. **Choose the small product that closes the window.** Four pairs of coordinates let a ⟨3,4,2⟩ product cover two outputs. This gives $R(3,9,2k+1)\le 38k+23$ for $k\ge 10$. The [family formulas and proof](construction/dual_blocks/PROOF.md) include a [generator](construction/dual_blocks/family.py) for arbitrary admissible widths.
30. **Combine relations at the boundary.** A short last column can expose dependencies in both the outer and inner schemes. In the earlier scheme for [⟨7,24,27⟩](construction/boundary_geometry/README.md#how-84-terms-disappear), six outer relations combine with 14 inner ones to save 84 products, giving 2,764. The [classification for ⟨3,4,9⟩](construction/boundary_geometry/DIRECTIONS.md) recovers the 4×4 grid by looking for directions that maximise the number of relations.
31. **Intersect lines through rank-one outputs.** [Secant intersections](construction/secants/README.md#a-choice-that-saves-four-products) in a 48-product ⟨4,4,4⟩ scheme give eight relations where individual row directions give seven. Combined with four outer relations, the extra relation saves four products in the earlier scheme for ⟨8,23,28⟩.
32. **Share left forms across groups of columns.** Projecting away a [whole subspace](construction/subspaces/GEOMETRY.md) can expose more relations than removing one direction at a time. In [⟨4,15,26⟩](construction/subspaces/PROOF.md#two-short-widths), two groups of three columns use different sets of 15 terms. Ten terms are shared. This gives $10\cdot47+10\cdot55=1020$ products with coefficients $0,\pm1$.
33. **Choose which layers overlap.** Even layers of equal width and cost can repeat different left forms. For [⟨14,16,21⟩](construction/intersections/PROOF.md#two-different-layers-of-width-three), the two short layers in an $8+3+3$ split omit disjoint triples of forms. This gives $6\cdot63+9\cdot85+11\cdot104+4\cdot123=2779$ products. The [general formula](construction/intersections/PROOF.md#the-layer-bound) allows arbitrary repetitions.

## Catalogue by construction

Choose a family to see its formats, costs and coefficients. Each format appears once, grouped by the construction of its selected scheme. A family may include sums or restrictions derived from a common starting scheme.

| Construction family | Method |
|---|---|
| [Layer intersections](catalogue/by_method.md#layer-intersections) | Match proportional left forms across layers and choose the overlaps that reduce the inner product costs · [Notes](construction/intersections/README.md) |
| [Subspace layers](catalogue/by_method.md#subspace-layers) | Keep the left forms fixed while reducing column layers, then group products by their active layers · [Notes](construction/subspaces/README.md) |
| [Boundary geometry](catalogue/by_method.md#boundary-geometry) | Project groups of terms together and combine relations across two block sizes · [Notes](construction/boundary_geometry/README.md) |
| [Unequal blocks and shared column corrections](catalogue/by_method.md#unequal-blocks-and-shared-column-corrections) | Group terms on unequal blocks or share an odd column with an existing output · [Notes](construction/dual_blocks/README.md) |
| [Shared sums for 3×5×n](catalogue/by_method.md#shared-sums-for-3×5×n) | Split the columns and reuse partial sums in the two input maps and the output map · [Notes](construction/linear_graphs/README.md) |
| [Integer layers and block sums](catalogue/by_method.md#integer-layers-and-block-sums) | Fit a smaller product to the surviving layers of each outer term, then eliminate dependent pairs · [Notes](construction/integer_layers/README.md) |
| [Cyclic cuts](catalogue/by_method.md#cyclic-cuts) | Project a shared prefix and use equal sums of pairs of factors to eliminate products · [Notes](construction/cyclic_cuts/README.md) |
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

The [equal-count variants](construction/coordinates/SCHEMES.md#same-count) use fewer nonzero coefficients or a smaller common denominator. For ⟨3,17,23⟩, the [831-product scheme](schemes/dual_blocks/3x17x23_m831_Q.json.gz) has common denominator 420. The [842-product scheme](schemes/balanced/3x17x23_m842_Q.json.gz) has common denominator 60. The [843-product scheme](schemes/3x17x23_m843_ZT.json.gz) uses only 0 and ±1.

[Rectangular windows with fewer additions](construction/rectangular_windows/README.md#fewer-additions-at-fixed-product-counts) give 1,664 products for ⟨9,12,26⟩, 2,220 for ⟨9,14,30⟩ and 2,310 for ⟨11,12,30⟩. In the first scheme, changes of basis and cancellations reduce direct additions from 86,910 to 50,719. These window schemes require 2, 3 and 5 to be invertible. For ⟨11,12,30⟩ the [2,308-product scheme](schemes/intersections/11x12x30_m2308_Q.json.gz) requires only 2 to be invertible. It uses 156,297 direct additions, compared with 127,717 for the window scheme.

[Sharing intermediate sums](construction/additions/README.md) gives **199 additions** for ⟨4,4,4⟩, **297** for ⟨4,4,6⟩ and **4,877** for ⟨12,12,12⟩ at 48, 72 and 1,038 ordered products respectively. The square programs use [alternative coefficients](construction/addition_variants/README.md). The [original catalogue coefficients](construction/additions/README.md#catalogue-coefficients) also have schedules with 220 and 6,391 additions. The [FP32 comparison](construction/addition_variants/README.md#fp32-comparison) shows how the order of the sums affects rounding error.

[Shared sums for ⟨3,5,n⟩](construction/linear_graphs/README.md) give several ways to evaluate the same product count. At width 21, one graph uses 1,193 additions and another uses 1,349 with lower measured FP32 error. A [bound on extending smaller schemes](construction/linear_graphs/BOUND.md) shows how many old forms or complete terms a larger scheme can retain.

For ⟨13,16,29⟩ the 3,549-product scheme requires 3 to be invertible in addition to 2. For ⟨17,23,32⟩ the 6,835-product scheme requires 5 in addition to 2 and 3. The [3,552-product](schemes/13x16x29_m3552_Q.json.gz) and [6,842-product](schemes/17x23x32_m6842_Q.json.gz) schemes remain available. See also the [two scalings of the earlier ⟨7,8,30⟩ and ⟨7,8,31⟩ schemes](construction/interpolation_pairs/README.md#two-scalings).

The [15 revised formats](construction/derived/README.md#earlier-coefficients) retain their earlier files. Seven used a new prime in the denominators of that release.

## Verification

Run the [independent verifier](verify.py) from the repository root with Python 3.10 or later. Replace the example path with any dense JSON, TXT or Maple coefficient file from the catalogue. The [addition schedules](construction/additions/README.md#counting-and-checking) have their own verifier.

~~~sh
python3 verify.py schemes/cyclic_cuts/4x7x13_m262_Q.json.gz
~~~

The verifier checks every coefficient of the ordered matrix product exactly. See the [verification guide](VERIFICATION.md) for batch checks and reconstruction by family.

## Coefficient conventions

The index distinguishes ternary coefficients (**ZT**, −1, 0, 1), other integer coefficients (**Z**) and rational coefficients with nontrivial denominators (**Q**). For Q, the least common denominator in the [CSV](catalogue/results.csv) must be invertible. Scalar coefficients act centrally.

The [MMC format](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/PUBLISHING_SCHEMES.md) stores the three dimensions in `n` and the product count in `m`. In the dense files each product has one row in each of `u`, `v` and `w`. Integers are JSON numbers and fractions are strings such as `"-1/8"`. The [sparse addition schedules](construction/additions/README.md#how-to-read-a-schedule) use numeric weights and one `w` row per output.

| Factor | Shape | MMC JSON | TXT |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` | `i*n+l` |

TXT files concatenate U, V and W in row-major order on each line. Maple triads store U, V and the transpose of W. Files ending in `.gz` are compressed. The verifier reads them directly. To extract a TXT and Maple pair from JSON, run `python3 construction/encode_blocks.py 4x4x16 --out extracted`.

## History and credits

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions. [Sources and notices](SOURCES.md) credit the input schemes and their authors.

[Earlier construction tables](HISTORY.md) preserve the original coefficients and reproduction commands. The [184-product family](construction/two_factor/README.md) and [earlier node grids](NODE_GRIDS.md) remain available.
