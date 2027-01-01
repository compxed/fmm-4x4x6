# Inputs and attribution

[Recipes](recipes.csv) · [Input files and SHA-256 digests](sources.csv) · [Project sources](../../SOURCES.md)

The [base revision](https://github.com/compxed/fmm-4x4x6/tree/af0efdf34cc776d6dc2f842cbe64fda9327508de) contains the unequal windows, projection and block composition routines. The plans here supply the short frame and exact smaller blocks. Filenames ending in Q allow rational entries, including integers. The class in [results.csv](results.csv) describes the final coefficients.

The source list links to the original or corresponding entries. Inputs may change the basis, axis order, scaling, storage format or term order. The plans fix the precise choice in each case, including the two 280-product versions of ⟨5,6,14⟩. The ⟨7,14,25⟩ plan uses the 339-product ⟨5,7,14⟩ block before its final simplification. The 190-product ⟨3,5,17⟩ block is an earlier cyclic window construction by Bartosz Paprzycki.

## Collections

* [Aviv Orly, explicit schemes](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f) supplies inputs including ⟨2,9,12⟩ in 160, ⟨2,11,14⟩ in 226 and ⟨4,11,16⟩ in 474. See the [CC BY 4.0 notice](seeds/LICENSE_avivorly).
* [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/0c8ebc335fdf9a01a11aa85d78f226d7652d98f2) is maintained by Andrew Perminov. Individual authors are credited in the linked collection. See the [MIT notice](seeds/LICENSE_dronperminov).
* [Wayde Lyle, ternary records](https://github.com/waydelyle/fmm-ternary-records/tree/6c40c11b583eb8cf668a392a6bb04e80383ead52) supplies additional inputs. See the [MIT notice](seeds/LICENSE_waydelyle).
* For earlier project files, including the AlphaEvolve and AlphaTensor inputs, see [project sources](../../SOURCES.md). Original licences apply to the corresponding components.

## Composite inputs

Dimensions below allow permutations of the tensor axes.

* For ⟨2,3,n⟩ with n = 13, 15, 16, combine width 6 (30) with width 7, 9 or 10 respectively. For n = 14, use two width-7 blocks (35 each).
* For ⟨3,3,n⟩ with n = 13 through 16, combine width 12 (80) with widths 1 through 4 (9, 15, 23 and 29).
* ⟨3,6,17⟩ uses 54 + 176. ⟨3,7,11⟩ uses 79 + 40 + 54. ⟨3,7,18⟩ uses 35 + 240.
* ⟨3,7,20⟩, ⟨3,7,21⟩ and ⟨3,11,28⟩ split the last axis at 4, 5 and 4 respectively.
* ⟨4,13,17⟩ uses 52 + 552, with the larger block by [DzialoC](https://github.com/dronperminov/FastMatrixMultiplication/blob/0c8ebc335fdf9a01a11aa85d78f226d7652d98f2/schemes/known/DzialoC/Z/4x13x16_m552_Z.json).
* ⟨5,6,17⟩ uses 90 + 270, ⟨5,7,18⟩ uses 104 + 339, and ⟨6,11,17⟩ uses 66 + 684.
* The integer prefix inputs ⟨3,5,17⟩ (192), ⟨5,5,17⟩ (297), ⟨5,6,18⟩ (380) and ⟨5,7,19⟩ (473) use width splits 8 + 9, 5 + 12, 5 + 13 and 5 + 14.
* ⟨7,10,17⟩ uses mask 0 at (4,5,9) in [the seven-block rules](../diagonal/compositions.json). The total is 132 + 118 + 132 + 118 + 102 + 90 + 102.
* ⟨7,14,21⟩ groups proportional forms in ⟨7,2,3⟩ (35), giving 13 copies of [Orly's ⟨2,7,7⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x7x7-r75.json) (75) and three of ⟨3,7,7⟩ (111). See the [MMC grouping](https://github.com/solven-eu/matmulcatalog_schemes/blob/ad8cdba44a7c8ea9c8c38b5b32b17e886111edd9/schemes/derived/section21/7x14x21-r1308-derived-ecdbe8a.json). For ⟨7,10,18⟩, the same grouping uses the AlphaEvolve blocks ⟨2,5,6⟩ and ⟨3,5,6⟩, giving 13 × 47 + 3 × 68 = 815.
* ⟨9,18,18⟩ is a Kronecker product of two permutations of Smirnov's ⟨3,3,6⟩ (40), for 1,600 products.
