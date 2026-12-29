# Sharing products on two and three axes

[43 results](results.csv) · [Latin cube coefficients](https://github.com/compxed/fmm-4x4x6/blob/9d60757dd4a55c0b4b15505dc378fc6de74e6bf5/catalogue/by_method.md#latin-cube) · [Projected grid coefficients](../../catalogue/by_method.md#projected-grids) · [Inputs](sources.csv) · [Verification](#reproduction)

The [grid quotients and restrictions](../quotients/README.md) subsequently improved 15 of these entries. The counts and commands below reproduce the earlier release.

These constructions lower 26 product counts from the [589-format release](https://github.com/compxed/fmm-4x4x6/tree/766d6f2a2ea765d284d0eaa424226e7ffe74d35b) and add 17 formats. Four starting schemes give 462 products for ⟨3,8,27⟩, 182 for ⟨4,4,16⟩, 350 for ⟨4,5,25⟩ and 592 for ⟨4,6,36⟩. The counts measure ordered bilinear products. They exclude additions and scalar multiplications.

## What can be shared

Fix the linear form U on A and the output weights W of each term. Flatten their outer product as

```text
P_t[(i,j),(h,l)] = U_t[i,j] W_t[h,l].
```

For each entry B[j,l], the target matrix is the slice I_m ⊗ E_jl, with a 1 at each ((i,j),(i,l)). The Brent equations say that this slice must be a linear combination of the pairs P_t with coefficients V_t[j,l]. Once the span contains all the slices, a linear solve gives every V.

If P₂ = c P₁ we can use V₁ + c V₂ in the first product and drop the second. This changes the form evaluated on B. In particular, we can look for a small matrix product whose projected slices span the missing directions modulo the pairs already chosen. Overlap between the pairs then reduces the cost.

## Latin cube

For ⟨3,8,27⟩ write 8 = 2³ and 27 = 3³. On each axis take

```text
p = ((1,0), (0,1), (1,1), (1,-1))
q = ((1,0,0), (0,1,0), (0,0,1), (1,1,1)).
```

Let F₀, F₁, F₂ be the coordinate vectors in three dimensions and F₃ = 0. Take the three dual vectors G₀, G₁, G₂ and G₃ = (−1,−1,−1). At (a,b,c) set h = (a+b+c) mod 4. For each j ≠ h take

```text
U = (F_j − F_h) ⊗ p_a ⊗ p_b ⊗ p_c
W = G_j         ⊗ q_a ⊗ q_b ⊗ q_c.
```

The 64 vertices give 192 pairs. Each of the 48 axis lines has all four colours. Its 12 vertex pairs already occur in a reoriented 15-product scheme for ⟨2,3,3⟩. The three extra pairs per line give 144 more. A permutation of the four colours acts linearly on the G vectors because their only relation is their sum. The dual action takes the corresponding edge vectors to one another. [latin.py](latin.py) checks all 24 permutations and rebuilds two other colourings, XOR and ((a XOR b)+c) mod 4.

Let E = ℚ² ⊗ ℚ³ and K = span{p_i ⊗ q_i}. Choose a complement L so E = K ⊕ L, with dimensions 4 and 2 for K and L. The lines cover slices with at least two K factors. The missing slices have two types. The three placements of K ⊗ L ⊗ L contribute 48 dimensions, and L ⊗ L ⊗ L contributes 8. [structure.py](structure.py) checks the rank increase from 336 to 392 after adjoining all 216 slices.

Pair the eight coordinate vectors in dimension 8 with seven vectors in dimension 27. In the following list, each signed index gives a coefficient of +1 or −1 at that position, counting from 1. Other entries are zero.

```text
-6 -18 -22
 5  12
-1  10  26
 4  11
 3  14 -20
 7  16 -23
-2  -8 -19 -25
```

The 56 projected columns have determinant **2²⁷** in the quotient coordinates checked by [latin.py](latin.py). This lets us complete the cube with a ⟨3,8,7⟩ product, using two copies of ⟨3,4,7⟩. The result is **192 + 144 + 2 × 63 = 462**. The common denominator is 4. The [earlier 476 products](../../schemes/3x8x27_m476_ZT.json.gz) also work in characteristic two.

More generally, with compatible frames on d axes, lines cover the terms with zero or one L factor. This leaves at most (dim E)ᵈ − (dim K)ᵈ − d (dim L) (dim K)ᵈ⁻¹ dimensions. A candidate rectangular projection still needs a rank check.

The [⟨2,8,8⟩ example](research/2x8x8_97.txt) on a 3³ grid costs 54 + 27 + (20 − 4) = 97 products. The comparison already gives 96, so this example is excluded from the 43 results.

## Projected grids

Start in orientation ⟨n,4,n²⟩. Each axis uses E = ℚ² ⊗ ℚⁿ with dim K = n+1 and dim L = n−1. Lines cover K ⊗ E + E ⊗ K. In the quotient L ⊗ L the symmetric and alternating parts have dimensions n(n−1)/2 and (n−1)(n−2)/2. The following counts list the vertex pairs, line corrections, symmetric completion and alternating completion in that order.

* **⟨4,4,16⟩** uses 100 + 60 + (26 − 8) + 4 = **182**. The ⟨2,4,4⟩ scheme covering the six symmetric directions shares eight pairs with the vertices. In one-based indexing the matches are 1→50, 5→26, 9→25, 10→49, 13→27, 14→51, 17→28 and 18→52.
* **⟨4,5,25⟩** uses 180 + 120 + 40 + 10 = **350**. A 2 × 5 rectangle covers the ten symmetric directions using ⟨2,5,5⟩.
* **⟨4,6,36⟩** uses 294 + 210 + 68 + 20 = **592**. A 3 × 5 rectangle covers the fifteen symmetric directions using ⟨3,5,6⟩.

For n = 5, 6, the five groups in `EDGES` in [geometry.py](geometry.py) partition the edges of a complete graph. Each edge {i,j} contributes q_i ⊗ q_j + q_j ⊗ q_i. Summing within groups gives the projection vectors. The exported orientation uses (Uᵀ,W,V). The common denominators for n = 4, 5, 6 are 24, 240 and 480 respectively.

There is also a [local modification](research/4x4x16_182_local.txt) of the [184 products](../seeds/scheme_4x4x16_rank184.txt). Replace terms 161 to 180 by 18 terms. Among the 164 retained terms only V changes, at positions 25 to 28 and 49 to 52. [local18.py](local18.py) checks this claim and all 65,536 equations. The local variant has common denominator 27,648. The [selected file](../../schemes/4x4x16_182.txt.gz) uses a simpler projection and a new solve for V across the grid. The cost of 18 is achievable. Whether a cheaper completion exists remains open.

## Restrictions and compositions

Removing one column saves 10 products for ⟨3,8,26⟩, 7 for ⟨4,4,15⟩, 8 for ⟨4,5,24⟩ and 9 for ⟨4,6,35⟩. With the [alternative projection](projection6.json) for n = 6, removing three columns leaves 562 products. Removing two leaves 574 terms with P₃₇₇ = P₂₄₉/30 − P₂₇₈/2 before rescaling, using one-based indices. Absorbing V₃₇₇ into the other forms gives **573**.

[build.py](build.py) gives the block sums and the tensor product with Strassen's scheme, which yields 7 × 182 = 1,274 for ⟨8,8,32⟩. Each row of [results.csv](results.csv) gives the construction, product count and least common denominator. Scalar coefficients must act centrally and their denominators must be units.

## Comparison

[compare.py](compare.py) takes the [input costs](comparison.csv) from the previous release, [Lille and MMC snapshots](../../SOURCES.md#comparison-snapshots) and earlier comparisons. It closes the costs under permutations, sums, tensor products and dimension restrictions, then repeats the calculation with the new constructions. Of the 5,984 sorted formats with dimensions at most 32, **39** improve. The [Lille patch](../../catalogue/projected_grids.patch) covers these 39.

The four additional improvements are ⟨4,6,k⟩ for k = 33, 34, 35, 36. They use the computed baseline and earlier repository costs where available. Their Lille and MMC cells are blank. This comparison establishes upper bounds and makes no claim of priority or optimality.

## Reproduction

Run from the repository root with Python 3.10 or later. These commands use the standard library.

```sh
python3 construction/projected_grids/build.py
python3 construction/projected_grids/structure.py
python3 construction/projected_grids/latin.py
python3 construction/projected_grids/local18.py
python3 construction/projected_grids/compare.py
python3 verify.py --projected --jobs 3
python3 verify.py construction/projected_grids/research/2x8x8_97.txt
```

The builder compares the regenerated coefficients with the committed files by default. Pass `--out rebuilt` to write fresh copies. The [independent verifier](../../verify.py) checks the coefficients directly, without calling the builder. Across the 43 schemes it checks 40,953,035 Brent equations per encoding, or 122,859,105 checks for TXT, MMC JSON and Maple together. The [MMC index](../../matmulcatalog-index.json) includes file hashes and links to the coefficient commit.
