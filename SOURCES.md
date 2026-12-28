# Sources and data provenance

## Base scheme and comparison

The sign matrices, parameter locations and triangle and pair rules for ⟨4,4,6⟩ are in [check_446.py](construction/check_446.py). The 96 block weights are given there in factored form. The 72-product coefficient file is obtained by specializing the reconstructed family at t = 1. Its factors have 366, 411 and 352 nonzeros respectively.

The comparison uses [Alexandre Sedoglavic's Lille catalogue](https://fmm.univ-lille.fr/) and the [pinned table](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) dated 16 December 2026. Its entries are indexed by sorted triples. A competing bound published elsewhere, or a later update to the table, would not affect the coefficient identities.

- A. V. Smirnov, [Bilinear Algorithm ⟨4,4,6;73⟩ for Matrix Multiplication](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication), January 2023.
- M. Kauers and J. Moosbauer, [Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)](https://arxiv.org/abs/2306.00882), 2023, p. 3.
- J.-G. Dumas, C. Pernet and A. Sedoglavic, [A non-commutative algorithm for multiplying 4×4 matrices using 48 non-complex multiplications](https://arxiv.org/abs/2506.13242), 2025. The split into 32 terms of matrix ranks (1,1,1) and 16 of ranks (2,2,2) motivated the split here into 48 and 24.
- X. Li, Y. Bao and L. Zhang, [On the local dimensions of solutions of Brent equations](https://doi.org/10.1016/j.laa.2024.12.011), for background on the Jacobian and group actions.

## Comparison snapshots

The [Lille index](https://fmm.univ-lille.fr/) read on 28 December 2026 had SHA-256 `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b`. Its 5,426 rows include 391, 406 and 422 for ⟨3,7,25⟩, ⟨3,7,26⟩ and ⟨3,7,27⟩. The [GitHub digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) lists 392, 407 and 423 for those formats. Two other bounds differ. For ⟨3,11,23⟩ and ⟨13,13,27⟩ the website gives 565 and 2782, while the digest gives 567 and 2790. The README uses the website values. The [combined patch](catalogue/all.patch) uses the digest as its base.

MMC comparison data are from [matmulcatalog (Benoit Chatain Lacelle and contributors)](https://github.com/solven-eu/matmulcatalog), [CC BY 4.0](https://github.com/solven-eu/matmulcatalog/blob/73860ff57aad086463310d25fcd7cefd36b3f1ff/LICENSE-DATA). In the [pinned catalogue files](https://github.com/solven-eu/matmulcatalog/tree/73860ff57aad086463310d25fcd7cefd36b3f1ff/docs/catalog) we selected verified noncommutative, non-border schemes with Q or Z in `fields` and took the lowest product count per format. The table shows these filtered minima.

The [index](matmulcatalog-index.json) cites the first public coefficient files as evidence of the publication date. Its `licence` value of `none` indicates that no repository-wide licence has been granted. The third-party licence below still applies to Perminov's material.

## Auxiliary schemes

The two larger triangle schemes use the [115-product scheme for ⟨4,4,10⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/4x4x10_m115_ZT.json) from *FastMatrixMultiplication*. The [local text file](construction/seeds/4x4x10_115.txt) preserves the rows of `u` and `v` and converts each `w` row from column-major to row-major order. The MMC exports restore column-major output order after column concatenation.

The three [revised sums](CYCLIC.md#three-sums) use four additional schemes from the same pinned repository. The text files store the original terms in order and convert the output factor to row-major order. For the Maple sources this means transposing the third matrix. The following links identify the coefficient files used, independently of discovery claims.

- [3x3x6, 40 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/known/tensor/3x3x6_tensor.mpl) · [local text](construction/seeds/3x3x6_40.txt)
- [3x4x6, 54 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/3x4x6_m54_ZT.json) · [local text](construction/seeds/3x4x6_54.txt)
- [3x4x7, 63 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/known/tensor/3x4x7_tensor.mpl) · [local text](construction/seeds/3x4x7_63.txt)
- [3x7x9, 141 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/3x7x9_m141_ZT.json) · [local text](construction/seeds/3x7x9_141.txt)

Copyright (c) 2025 Andrew Perminov. The [MIT licence and notice](construction/seeds/Perminov-LICENSE.txt) apply to the Perminov material. See also [Meta Flip Graph meets Serendipitous Product](https://arxiv.org/abs/2606.02480).

## Cyclic schemes

The [coefficient commit](https://github.com/compxed/fmm-4x4x6/commit/beedd68b838be924248d0e2b0c7611bb7b0bd9f6) contains the 17 cyclic schemes, six column restrictions and three revised sums. The [generator](construction/cyclic.py) uses the rectangular construction for the equal and unequal parameter cases. The claims here cover the listed finite instances. See [construction details](CYCLIC.md).

## Interpolation schemes

The [earlier release](https://github.com/compxed/fmm-4x4x6/tree/a5a114fffe1da04ad22b81cd571095a23bf9050e) contained 15 interpolation schemes and restrictions. Three are superseded in the active index by the sums with 381, 397 and 550 products. The other [12](README.md#interpolation) retain their original files and [publication commit](https://github.com/compxed/fmm-4x4x6/commit/eb74a9eac0029d9fd395c8821b28e8983b54ef50). The [derivation](INTERPOLATION.md) explains the identity, the coefficient convention and the column restrictions.

The selection includes only explicit schemes that improve both comparisons. For example, the interpolation type (2,2,5) also gives 1631 products for ⟨6,21,21⟩. [Aviv Orly's earlier scheme](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/6x21x21-r1618.json) uses 1618, so that format is excluded from this release.
