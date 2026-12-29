# 184 products for 4×4 by 4×16

[Five sets of coefficients](https://github.com/compxed/fmm-4x4x6/blob/766d6f2a2ea765d284d0eaa424226e7ffe74d35b/catalogue/by_method.md#the-184-product-family) · [Comparison](results.csv) · [Lille patch](../../catalogue/two_factor.patch) · [MMC index](../../matmulcatalog-index.json)

The [182-product construction](../projected_grids/README.md#projected-grids) has since lowered all five counts. This page preserves the earlier construction.

The starting point is Bartosz Paprzycki's [184-product file](../seeds/scheme_4x4x16_rank184.txt). The other four bounds follow by concatenating columns or taking a tensor product. Each multiplication uses the input forms in order, so the identities also hold for matrix blocks over the indicated rings.

## Results

The comparison uses the [586-format release](https://github.com/compxed/fmm-4x4x6/tree/8616837f882a5a307511fbe2b0f56703808bedaa), Lille and MMC. We close the upper bounds under block sums, tensor products, permutations and dimension restrictions, both before and after adding the 184 products. This compares 5,984 sorted triples with all dimensions between 1 and 32.

* 4×4×16 improves from 187 to **184**. The input labels the three groups as 100 node, 60 block and 24 mixed products.
* 4×4×25 improves from 291 to **288** by adding 104 products for 4×4×9.
* 4×4×26 improves from 302 to **299** by adding 115 products for 4×4×10.
* 4×4×32 improves from 371 to **368** by concatenating two copies.
* 8×8×32 improves from 1302 to **1288** by taking the tensor product with Strassen's seven products.

This gives two revisions and three additional formats. These comparisons establish neither priority nor minimal rank. The five schemes have 4,855,040 distinct Brent equations in total.

## Reconstruction and verification

Run from the repository root with Python 3.10 or later. No third-party packages are required.

~~~sh
python3 verify.py --two-factor --jobs 3
python3 construction/two_factor/build.py
python3 construction/two_factor/structure.py
python3 construction/two_factor/compare.py
~~~

The [verifier](../../verify.py) checks the source file and all 15 output files without importing any generator. It clears denominators and compares all coefficients using arbitrary-precision integers. To check just the original, run `python3 verify.py construction/seeds/scheme_4x4x16_rank184.txt`.

The [builder](build.py) starts from the supplied 184 terms and the two auxiliary schemes. It checks all three source hashes, applies the change of basis below, rescales the factors and constructs the four consequences. The default compares the generated JSON, TXT and Maple files with the decompressed bytes in this repository. Add `--out extracted` to write the 15 uncompressed files to a separate directory. See the [storage conventions](../../README.md#coefficient-conventions).

The [structure check](structure.py) independently verifies the change of basis, term rescalings, denominator witnesses and pair ranks. The [comparison script](compare.py) recomputes the improvements from [the input counts](comparison.csv) and checks them against both the [result list](results.csv) and the MMC index.

## A smaller common denominator

For the given 184 products the least common denominator of all entries is 266112. The change of basis and term rescalings in this package reduce it to **132**. The number of nonzero entries drops from 14667 to 7933, with 1178 in U, 4411 in V and 2344 in W. This counts coefficients only. It does not measure evaluation time or floating-point accuracy.

The 184-, 299-, 368- and 1288-product files work over rings in which 2, 3 and 11 are invertible. The 288-product file has common denominator 1320, requiring 5 as well. The earlier [187-product](../../schemes/4x4x16_m187_Q.json) and [302-product](../../schemes/4x4x26_m302_Q.json) schemes with denominator 4 remain useful when only 2 is invertible.

Here is a certificate for the denominator. Number the terms from one. The rows of a term are reshaped to matrices U, V and W of sizes 4×4, 4×16 and 4×16. With the three matrices in [basis.json](basis.json), the new factors before rescaling are

```text
U' = X U Y^(-1)
V' = Y V G
W' = X^(-T) W G^(-T)
```

This applies the scheme to Xᵀ A Y⁻ᵀ and Yᵀ B Gᵀ and converts the output back. Each term then receives three nonzero scalars whose product is one. The independent [structure check](structure.py) verifies nonsingularity and the three identities up to these scalars for all 184 terms, without taking any matrix inverse.

For any three factors set T(U,V,W) = tr(U V Wᵀ). Then

```text
I(i,j) = T(U_i,V_j,W_j) T(U_j,V_i,W_i)
I(1,29)  = 65/384
I(162,4) = 793/1056
```

Both traces are invariant under the displayed basis change by cancellation and invariance of trace under conjugation. The product also cancels all term rescalings. Permuting terms only relabels the witnesses. If every entry has denominator dividing D, then both reduced denominators divide D⁶. Since 384 = 2⁷ × 3 and 1056 = 2⁵ × 3 × 11, D must be a multiple of 4 × 3 × 11 = **132**. The supplied coefficients attain that bound. This proves minimality of the common denominator under the specified rational basis changes and rescalings. Other decompositions can have different denominators.

For comparison, rescaling terms alone has minimum common denominator 264 in the original basis. Write each factor as a primitive integral vector times its positive rational content. For each term the product of those three contents is invariant under rescaling. The least common multiple of its reduced denominators is 76032 = 2⁸ × 3³ × 11. It must divide D³. Conversely, if it divides D³, one can assign two primitive factors the multiplier 1/D and the third the product of the contents times D². This gives the claimed minimum.

## Finding the basis

The lower bound suggests a specific search. With rescaling alone the denominator needs three factors of 2. To reach 132, each of U, V and W may have at most two. We looked for a simultaneous change of coordinates that brings the power of 2 in every product of contents down to at most six.

We first tried small changes of basis on the two four-dimensional spaces. For each choice, the columns of the transformed Wᵀ and the rows of V constrain a common lattice in dimension 16. Pairing a row with a column gives an integer divisibility condition on their powers of 2. Solving these difference inequalities gives scale factors for the generators of the lattice. A basis of that lattice supplies G. Finally, integral row and column operations reduce the number of nonzero entries. The published matrices are a certificate, so repeating the search is unnecessary for verification.

## Linear dependence

The three matrices with rows Uᵢ ⊗ Vᵢ, Uᵢ ⊗ Wᵢ and Vᵢ ⊗ Wᵢ each have row rank 184. The structure check finds full rank modulo 1009 in all three cases. This provides a nonzero minor over the rationals since 1009 is prime and divides no denominator. The same test gives full row rank for the 104-, 115- and seven-product inputs.

Column concatenation keeps every family of pairs independent because each pair includes V or W, with disjoint column support between the two blocks. Tensor products preserve independence by the Kronecker product identity up to coordinate permutation. Hence none of the five decompositions admits a direct elimination from a linear dependence between such pairs. Other transformations and shorter decompositions remain possible.

## Comparison sources and credits

* [compxed/fmm-4x4x6](https://github.com/compxed/fmm-4x4x6/tree/8616837f882a5a307511fbe2b0f56703808bedaa) supplies the previous counts and the two auxiliary inputs under [construction/seeds](https://github.com/compxed/fmm-4x4x6/tree/8616837f882a5a307511fbe2b0f56703808bedaa/construction/seeds).
* [Lille](https://fmm.univ-lille.fr/) was checked on 29 December 2026. SHA-256 of the index was `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b`.
* [matmulcatalog](https://github.com/solven-eu/matmulcatalog), Benoit Chatain Lacelle and contributors, [CC BY 4.0](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/LICENSE-DATA). [Comparison data](comparison.csv) contain filtered minima from [this snapshot](https://github.com/solven-eu/matmulcatalog/tree/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog) for verified, exact, noncommutative schemes over Q or Z. Files d16, d25, d26 and d32 were unchanged in [the later revision](https://github.com/solven-eu/matmulcatalog/tree/70ffd8ecee39aff01c758bf8825612f4cbc8b0b9/docs/catalog).
* [Smirnov's 4×4×9 input](https://fmm.univ-lille.fr/4x4x9.html) comes via [matmulcatalog_schemes](https://github.com/solven-eu/matmulcatalog_schemes/tree/2bcd58c76315e0d6a55ec136bbdd531a483121e2). See [the data notice](../seeds/MMC-NOTICE.txt). Its terms are rescaled before concatenation. The [4×4×10 input](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/4x4x10_m115_ZT.json) comes from FastMatrixMultiplication. Its [comparison table](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/docs/ranks.md) lists 187 over Q for 4×4×16.
* V. Strassen, *Gaussian elimination is not optimal*, Numerische Mathematik 13 (1969), 354–356.
