# Projecting the column space before completing a grid

[154 results](results.csv) · [26 geometric schemes](../../catalogue/by_method.md#grid-quotients-and-restrictions) · [128 block sums](../../catalogue/by_method.md#sums-from-grid-quotients) · [Sources](../../SOURCES.md#grid-quotients-and-restrictions) · [Verification](#reproduction)

A grid for ⟨3,8,27⟩ needs 192 node products, 144 line products and 126 more to handle the remaining directions. Choosing a quotient of the column space first gives **⟨3,8,20⟩ in 336 products**. Only the nodes and lines remain. Two further restrictions give ⟨3,8,19⟩ in 324 and ⟨3,8,18⟩ in 312. The coefficient files for these three schemes have common denominator 4.

The release adds 97 formats and lowers 57 counts from the [606-format release](https://github.com/compxed/fmm-4x4x6/tree/9d60757dd4a55c0b4b15505dc378fc6de74e6bf5). All schemes multiply the form in A by the form in B, in that order. The bounds hold over ℚ and for blocks with central scalars where the stated denominators are invertible. No optimality or priority claim is implied.

## Quotient criterion

For a fixed form U and output weights W, write the pair as P[(i,j),(h,l)] = U[i,j] W[h,l]. Let H be the span of the pairs already available. For a k × n matrix X let S(X)[(i,j),(h,l)] = δᵢₕ X[j,l]. To recover all the forms V, express each S(Eⱼₗ) in a basis of H. Its coefficients give the V entries at (j,l).

Choose a subspace T of the column space ℚⁿ. It suffices that

~~~text
S(ℚᵏ ⊗ ℚⁿ) ⊆ H + S(ℚᵏ ⊗ T).
~~~

Indeed, apply the quotient map ℚⁿ → ℚⁿ/T to the last coordinate of W. The second summand on the right vanishes. The left side maps onto all required slices for n − dim T columns. We can now discard dependent pairs, solve for V and drop products whose recovered V is zero. [rebuild.py](research/rebuild.py) performs this calculation with exact arithmetic. [verify.py](../../verify.py) checks the result without using the reconstruction.

## The Latin cube

Start with the [three-axis grid](../projected_grids/README.md#latin-cube). Its 64 nodes give three products each. The 48 lines add three each. On each axis the six-dimensional space E splits as K ⊕ L, of dimensions 4 and 2. Lines cover the components with at least two K factors. The three placements of K ⊗ L ⊗ L contribute 48 remaining directions, and L ⊗ L ⊗ L contributes eight.

The seven vectors in [choice.json](research/choice.json), paired with the eight middle coordinates, give 56 columns in this residual space. Their 56 × 56 determinant is **4,096** in the dual coordinates of `det56`. This proves that they span all 56 missing directions. The quotient leaves 20 columns, and the 336 projected pairs are independent.

To restrict further, collect products for which all nonzero rows of V span the same line. Do the same for W. The selected projection gives two groups of eight on the input side and two groups of six on the output side. Let X and Y contain the selected row directions on the two sides. If XYᵀ is invertible, the input can be embedded to kill X and the output projected to kill Y so that their composition on the shorter column space is the identity. The function `cut` implements these maps. With one pair of groups, 8 + 6 − 2 = 12 products disappear. With both, 24 disappear. The [reconstruction log](research/rebuild.txt) gives the zero-based indices.

For 21, 22 and 23 columns we use six, five and four directions from the [previous projection](../projected_grids/geometry.py). Rectangles of sizes 2 × 4, 4 × 4 and 4 × 6 cover the remaining 8, 16 and 24 directions. Their auxiliary products cost 20, 38 and 54. The full parameters are in [rect21.json](research/rect21.json), [rect22.json](research/rect22.json) and [rect23.json](research/rect23.json).

| Format | Products | Baseline | Construction |
|---|---:|---:|---|
| ⟨3,8,18⟩ | **312** | 320 | 336 − 24 |
| ⟨3,8,19⟩ | **324** | 336 | 336 − 12 |
| ⟨3,8,20⟩ | **336** | 351 | 192 + 144 |
| ⟨3,8,21⟩ | **356** | 368 | 336 + 20 |
| ⟨3,8,22⟩ | **374** | 386 | 336 + 38 |
| ⟨3,8,23⟩ | **390** | 404 | 336 + 54 |

### Colourings

Fixing the first line to 0,1,2,3 leaves 2,304 Latin cubes of order four. We checked all 216 choices of two labels per axis in each cube. Of the 2,304 colourings, 648 have no two-colour subcubes, 1,620 have eight and 36 have 24. The 36 maximizers are precisely p(i) XOR q(j) XOR k for permutations p and q fixing 0.

The two selected subcubes are {0,2} × {0,2} × {1,3} and {2,3} × {2,3} × {2,3}. Only plain XOR gives two colours on both simultaneously in this labelling. [patterns.py](research/patterns.py) checks the exhaustive combinatorial enumeration. The search for compatible projections was heuristic.

## Two-axis grids

Start in orientation ⟨n,4,n²⟩. Nodes and lines supply n(n+1)² + n(n−1)(n+1) = 2n²(n+1) pairs. The missing space has dimension (n−1)². One direction in the kernel of the quotient map can absorb up to four missing dimensions. For n = 5, four directions suffice, giving ⟨4,5,21⟩ in 300 products. For n = 7, nine suffice, giving ⟨4,7,40⟩ in 784. For n = 6, six directions leave one missing dimension, and six additional products give ⟨4,6,30⟩ in 510.

The quotient can also remove grid pairs. For ⟨4,6,29⟩, 498 pairs survive and 496 are independent. In ⟨4,5,20⟩, 295 survive, 292 are independent and 291 are used. In ⟨4,7,37⟩, the counts are 753, 745 and 742. The [symmetric lift](research/symmetric.py) handles 45 through 49 columns for ⟨4,7,n⟩. It combines 448 node pairs, 336 line pairs, 35 alternating corrections and a 111-product scheme for ⟨3,7,7⟩. Restricting the lift and using [exact relations](research/rules.py) gives the shorter schemes.

## When can two parts share a pair?

Let E₀ be the space of k × n matrices spanned by the outer products of a row of U and a row of W from the same grid pair. Include every row combination, even when i ≠ h. A rectangular completion uses row spaces R and D for its U and W factors. Write C = R ⊗ D.

Every (i,h) block of an element of the grid pair span lies in E₀. Every such block from the completion lies in C. If E₀ ∩ C = {0}, each block of any common element is zero. **The two spans then have no nonzero pair in common.** More generally, their intersection has dimension at most m² dim(E₀ ∩ C). Positive intersection of the row spaces alone does not guarantee a saving.

The [12 tested completions](research/overlap.txt) all give zero intersection. They cover ⟨3,8,21–23⟩, ⟨4,5,22–23⟩, ⟨4,6,30–32⟩ and the direct versions of ⟨4,7,41–44⟩. In each case dim C equals the number of missing scalar directions and dim E₀ + dim C = kn. Any successful completion with the same grid and rectangle dimension must fill the entire block space E₀ + C, since it must contain all diagonal blocks of S(X). It must therefore have zero intersection as well.

For comparison, the [published ⟨4,4,16⟩ construction](../projected_grids/README.md#projected-grids) gives dimensions 55, 8 and 61 for E₀, C and E₀ + C. The two common directions permit [eight shared pairs](research/example.txt) in this example. The cost is 160 + (26 − 8) + 4 = 182. Rectangles with one or two surplus dimensions are candidates for further searches.

## Block sums

The [plan](plan.json) lists all 128 sums, their inputs and the SHA-256 of each input after decompression. For example, ⟨4,7,43⟩ costs 784 + 63 = **847**, beating the direct geometry at 849. Splitting the middle dimension gives ⟨3,16,20⟩ in twice 336 = **672**. The baseline after closing known bounds is 694. In ⟨19,21,28⟩ the two parts cost 1,945 and 4,128, giving 6,073.

## Comparison and limits

The [comparison](research/compare.py) closes the [previous release](research/repo606.json), [Lille and MMC snapshots](../projected_grids/comparison.csv) and [supplementary counts](../../SOURCES.md#grid-quotients-and-restrictions) under permutations, block sums, tensor products and dimension restrictions up to 52 on each axis. We report all strict improvements among the 5,984 sorted formats with maximum dimension at most 32, plus the 13 tested formats ⟨4,7,37⟩ through ⟨4,7,49⟩. For 141 formats the new counts beat both catalogue columns. The 13 larger formats have only a computed baseline. The CSV records each cost and saving against that baseline.

* A quotient of ⟨3,4,9⟩ gives ⟨3,4,8⟩ in 72 products. All terms coincide in order with the [public coefficients](research/prior348.json) after moving scales between factors. We use 72 in the baseline and exclude the tie.
* XOR, cyclic and mixed colourings give 336 at 20 columns on the earlier projection. With XOR, 24, 190 and 496 sets of directions passed the initial test for one, two and three removed dimensions. A heuristic selection gave 326, 316 and 305 products. For ⟨3,8,17⟩ the baseline is 296.
* [search.py](research/search.py) tests 11 subcube pairs and up to 2,500 sampled projections for each compatible pair. Each of the three rectangular completions uses up to 80 batches of 160 trials with early stopping. Floating point is used to prioritize candidates. The final determinants and coefficient identities are checked exactly.
* The [two-axis search](research/experiments.txt) includes 21 initial removal patterns and 170 additional attempts at partitions, of which 164 reached the product-count stage. Some trials repeat partitions. For ⟨4,6,28⟩ the cost 485 ties the baseline. For ⟨4,5,18⟩ and ⟨4,5,19⟩ the costs 266 and 281 exceed 264 and 278. For ⟨4,6,26⟩ and ⟨4,6,27⟩ the costs 458 and 474 exceed 449 and 468.

## Reproduction

From the repository root with Python 3.10 or later, the following commands check the geometric witnesses, the 128 sums, the comparison and all three coefficient formats. The independent verifier checks 376,285,230 equations per encoding, 1,128,855,690 in total. The CSV paths are relative to the repository root. Its three file checksums refer to the uncompressed data.

~~~sh
python3 construction/quotients/research/rebuild.py
python3 construction/quotients/compose_all.py
python3 construction/quotients/research/compare.py
python3 construction/quotients/research/patterns.py
python3 construction/quotients/research/overlap.py
python3 construction/quotients/research/example.py
python3 verify.py --quotients --jobs 3
~~~

Optional search commands follow. Only the second needs NumPy. The saved projections allow exact reconstruction independently of random sampling.

~~~sh
python3 construction/quotients/research/experiments.py
OPENBLAS_NUM_THREADS=1 python3 construction/quotients/research/search.py
~~~
