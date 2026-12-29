# Exact matrix multiplication schemes for 703 formats

Bartosz Paprzycki · **[Browse by dimension](catalogue/README.md)** · **[Browse by construction](catalogue/by_method.md)** · [CSV](catalogue/results.csv) · [MMC index](matmulcatalog-index.json) · [Verify a scheme](#verification)

A format ⟨m,k,n⟩ means multiplying an m × k matrix by a k × n matrix. Each entry gives an explicit upper bound on the number of products, with all coefficients in JSON, TXT and Maple. For example, ⟨4,4,16⟩ uses **182 products**. Computing each output entry separately takes 256.

**Latest results, 29 December 2026.** The [154 bounds](construction/quotients/results.csv) add 97 formats and lower 57 counts from the [606-format release](https://github.com/compxed/fmm-4x4x6/tree/9d60757dd4a55c0b4b15505dc378fc6de74e6bf5). There are [26 geometric constructions](catalogue/by_method.md#grid-quotients-and-restrictions) and [128 block sums](catalogue/by_method.md#sums-from-grid-quotients). A quotient of the Latin cube reduces ⟨3,8,20⟩ from 351 to **336 products**. Two further restrictions give **324** for ⟨3,8,19⟩ and **312** for ⟨3,8,18⟩.

## How the schemes are found

Each scheme specifies three coefficient matrices per product. The first two define linear forms $U_t(A)$ and $V_t(B)$. The third, $W_t$, distributes their product across the entries of the output. A scheme with $r$ products satisfies

$$
AB = \sum_{t=1}^{r} U_t(A)\,V_t(B)\,W_t.
$$

The search is for triples of factors that make this identity hold for every A and B. The order of the two inputs is fixed, so the schemes also work on matrix blocks. Counts exclude additions and multiplication by scalar constants.

1. **Find a geometric pattern.** In [⟨4,4,6⟩](CONSTRUCTION.md), three incidence matrices encode which points and linear forms pair nontrivially. The nonzero entries pick out 48 triangles. Each triangle gives one product. The missing part splits into 12 blocks of two products each, giving 48 + 24 = 72.
2. **Solve for the missing factor.** In [⟨3,4,9⟩](GRID.md), interpolation nodes suggest pairs of input forms U and output weights W. Fixing those pairs makes the equations linear in V. Solving them exactly gives 48 node products, 24 block products and 8 mixed products.
3. **Share products across lines.** In the [three-axis grid](construction/projected_grids/README.md#latin-cube), all three lines through a node use the same pairs of U and W. Their contributions combine in V. A smaller matrix product covers the remaining directions.
4. **Project before completing the grid.** For [⟨3,8,20⟩](construction/quotients/README.md#the-latin-cube), quotienting 27 columns by seven directions removes all 56 missing scalar directions. The original 192 vertex pairs and 144 line pairs suffice. Solve for V on the smaller space.
5. **Reuse a scheme in other dimensions.** Split a matrix into blocks, restrict it to a subspace or use one scheme inside another. For example, splitting 25 columns into 16 and 9 gives 182 + 104 = 286 products for ⟨4,4,25⟩. Using the same 182-product scheme inside Strassen's seven products gives 1,274 for ⟨8,8,32⟩.
6. **Look for redundant products.** When several terms share a factor, a linear dependence among their other factors can let us remove a term and adjust the surviving weights. [This reduced ⟨20,28,32⟩](BLOCKS.md#reductions-by-linear-dependence) from 9,652 to 9,615 products.

## Catalogue by construction

Choose a family to see its formats, costs and coefficients. Each format appears once, grouped by the construction of its selected scheme. A family may include sums or restrictions derived from a common starting scheme.

| Construction family | Formats | Method |
|---|---:|---|
| [Triangles](catalogue/by_method.md#triangles) | 1 | Match incident triples, then correct the residual in 12 blocks · [Notes](CONSTRUCTION.md) |
| [Interpolation](catalogue/by_method.md#interpolation) | 10 | Evaluate at projective points and interpolate · [Notes](INTERPOLATION.md) |
| [Cyclic schemes](catalogue/by_method.md#cyclic-schemes) | 30 | Rotate a local construction and restrict columns · [Notes](CYCLIC.md) |
| [The 80-product grid](catalogue/by_method.md#the-80-product-grid) | 42 | Solve for the missing factor in the 3×4×9 grid · [Notes](GRID.md) |
| [Latin cube](catalogue/by_method.md#latin-cube) | 3 | Share node products across three axes in 3×8×27 · [Notes](construction/projected_grids/README.md#latin-cube) |
| [Projected grids](catalogue/by_method.md#projected-grids) | 25 | Complete the 4×4×16, 4×5×25 and 4×6×36 grids using projections · [Notes](construction/projected_grids/README.md#projected-grids) |
| [Grid quotients and restrictions](catalogue/by_method.md#grid-quotients-and-restrictions) | 26 | Project the column space, then solve for the missing factor or restrict a symmetric grid · [Notes](construction/quotients/README.md) |
| [Sums from grid quotients](catalogue/by_method.md#sums-from-grid-quotients) | 128 | Combine a smaller grid scheme with other known products · [Notes](construction/quotients/README.md#block-sums) |
| [Shortened blocks](catalogue/by_method.md#shortened-blocks) | 12 | Trim the last block along an axis · [Notes](SHORTENED.md) |
| [Unequal blocks](catalogue/by_method.md#unequal-blocks) | 112 | Choose different block sizes along several axes · [Notes](BLOCKS.md#earlier-block-plans) |
| [Folded blocks and subspaces](catalogue/by_method.md#folded-blocks-and-subspaces) | 53 | Choose subspaces so that some inner products use smaller factors · [Notes](BLOCKS.md#earlier-block-plans) |
| [Grouped products](catalogue/by_method.md#grouped-products) | 147 | Combine terms sharing a factor into a rectangular product · [Notes](GROUPED.md) |
| [Block sums](catalogue/by_method.md#block-sums) | 92 | Split a dimension and add the costs of smaller products · [Notes](BLOCKS.md#propagation-through-blocks) |
| [Linear elimination](catalogue/by_method.md#linear-elimination) | 22 | Remove a dependent term and redistribute its coefficients · [Notes](BLOCKS.md#reductions-by-linear-dependence) |
| **[All formats](catalogue/README.md)** | **703** | [Download the full index](catalogue/results.csv) |

## Reading the results

**Here** is the number of products in the linked files. **Lille** and **MMC** use the [comparison snapshots](SOURCES.md#comparison-snapshots) described in the sources. The 679 formats with all dimensions at most 32 improve both snapshot columns. The 24 larger formats have blank comparison cells. These comparisons establish neither optimality nor priority.

The tables flag two published matches, ⟨5,6,13⟩ at 270 and ⟨6,7,15⟩ at 420. They also flag three superseded counts. Other published schemes use [462 products for ⟨3,14,15⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Z/3x14x15_m462_Z.json), [504 for ⟨6,8,16⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Q/6x8x16_m504_Q.json) and [483 for ⟨7,7,15⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json).

**The coefficient ring matters.** The 182-product scheme for ⟨4,4,16⟩ and the 297-product scheme for ⟨4,4,26⟩ require 2 and 3 to be invertible. For rings where only 2 is known to be invertible, use the [187-product](schemes/4x4x16_m187_Q.json) and [302-product](schemes/4x4x26_m302_Q.json) alternatives. For ⟨3,8,27⟩, the 462 products require 2 to be invertible. The [476-product scheme](schemes/3x8x27_m476_ZT.json.gz) has ternary coefficients.

## Verification

Run the following from the repository root with Python 3.10 or later. The [independent verifier](verify.py) works directly from the coefficients. It checks every coefficient of every ordered product of entries, using exact arithmetic after clearing denominators.

~~~sh
# Check one file
python3 verify.py schemes/3x8x20_m336_Q.json.gz

# Check the latest 154 results in TXT, MMC JSON and Maple
python3 verify.py --quotients --jobs 3

# Rebuild the geometric schemes and sums, then compare the counts
python3 construction/quotients/research/rebuild.py
python3 construction/quotients/compose_all.py
python3 construction/quotients/research/compare.py
~~~

<details>
<summary>Reproduce the previous 43 results</summary>

~~~sh
python3 verify.py --projected --jobs 3

# Rebuild the schemes, check the projections and reproduce the comparison
python3 construction/projected_grids/build.py
python3 construction/projected_grids/structure.py
python3 construction/projected_grids/latin.py
python3 construction/projected_grids/local18.py
python3 construction/projected_grids/compare.py
~~~

</details>

<details>
<summary>Verify the entire catalogue and repeat the rank surveys</summary>

There are **26,283,822,936** coefficient equations across the 703 selected schemes. For speed, use a little-endian host and a C++17 compiler with unsigned 128-bit integer support. The [kernel](verify_kernel.cpp) uses a modulus strictly larger than the [absolute bound](GRID.md#exact-verification) for each residual. For larger bounds the driver checks disjoint blocks or uses Python integers.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --kernel /tmp/fmm-check --jobs 3 --seeds
python3 verify.py --history --kernel /tmp/fmm-check --jobs 3
FMM_TEST_KERNEL=/tmp/fmm-check python3 -m unittest discover -s tests -v
sha256sum --quiet -c SHA256SUMS
~~~

The three verifier commands check, respectively, the current JSON files, all three current encodings plus 70 auxiliary inputs, and the 127 retained predecessors. The Maple check parses literal arrays without invoking Maple.

~~~sh
python3 construction/two_factor/compare.py
python3 construction/block_sums/compose.py
python3 construction/dependencies/check.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
python3 catalogue/render.py
~~~

These commands repeat the comparison up to dimension 32, reconstruct 90 block sums, replay 25 elimination certificates, repeat both rank surveys and check the two catalogue views against the CSV. After updating the CSV, run `python3 catalogue/render.py --write` to refresh both views and the family counts above.

</details>

## Coefficient conventions

The index contains 79 ternary schemes (**ZT**, coefficients −1, 0, 1), 22 other integer schemes (**Z**) and 602 rational schemes (**Q**). For Q, the least common denominator in the [CSV](catalogue/results.csv) must be invertible. Scalar coefficients act centrally.

The [MMC format](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/PUBLISHING_SCHEMES.md) stores the three dimensions in `n` and the product count in `m`. Each product has one row in each of `u`, `v` and `w`. Integers are JSON numbers and fractions are strings such as `"-1/8"`.

| Factor | Shape | MMC JSON | TXT |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` | `i*n+l` |

TXT files concatenate U, V and W in row-major order on each line. Maple triads store U, V and the transpose of W. Files ending in `.gz` are compressed. The verifier reads them directly. To extract a TXT and Maple pair from JSON, run `python3 construction/encode_blocks.py 4x4x16 --out extracted`.

## History and credits

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions. [Sources and notices](SOURCES.md) credit the input schemes and comparison data.

The [change log](catalogue/changes.csv) lists 509 additions and 63 improvements since the [194-format release](https://github.com/compxed/fmm-4x4x6/tree/bb89c263f8e9908cbdce665dfc9e29af4e238a76). The [184-product family](construction/two_factor/README.md) and [earlier node grids](NODE_GRIDS.md) remain reproducible. The [earlier construction tables](HISTORY.md) preserve their original coefficients and reproduction commands. [Proposed Lille patches](catalogue/README.md#proposed-lille-updates) are available separately.
