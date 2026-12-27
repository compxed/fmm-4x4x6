# Sources and data provenance

## Base scheme and comparison

The sign matrices, parameter locations and triangle and pair rules for ⟨4,4,6⟩ are in [check_446.py](construction/check_446.py). The 96 block weights are given there in factored form. The 72-product coefficient file is obtained by specializing the reconstructed family at t = 1. Its factors have 366, 411 and 352 nonzeros respectively.

The comparison uses [Alexandre Sedoglavic's Lille catalogue](https://fmm.univ-lille.fr/) and the [pinned table](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) dated 16 December 2026. Its entries are indexed by sorted triples. A competing bound published elsewhere, or a later update to the table, would not affect the coefficient identities.

- A. V. Smirnov, [Bilinear Algorithm ⟨4,4,6;73⟩ for Matrix Multiplication](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication), January 2023.
- M. Kauers and J. Moosbauer, [Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)](https://arxiv.org/abs/2306.00882), 2023, p. 3.
- J.-G. Dumas, C. Pernet and A. Sedoglavic, [A non-commutative algorithm for multiplying 4×4 matrices using 48 non-complex multiplications](https://arxiv.org/abs/2506.13242), 2025. The split into 32 terms of matrix ranks (1,1,1) and 16 of ranks (2,2,2) motivated the split here into 48 and 24.
- X. Li, Y. Bao and L. Zhang, [On the local dimensions of solutions of Brent equations](https://doi.org/10.1016/j.laa.2024.12.011), for background on the Jacobian and group actions.

## Auxiliary coefficients

The three auxiliary schemes are credited to their original sources below. All data needed for verification and reconstruction are included locally. No third-party program is executed to load these data.

### Andrew Perminov

Source revision [acc86862eef6](https://github.com/dronperminov/FastMatrixMultiplication/tree/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c) of *FastMatrixMultiplication*.

| Input | Upstream JSON | Local conversion |
|---|---|---|
| ⟨4,4,10⟩, 115 | [4x4x10_m115_ZT.json](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/4x4x10_m115_ZT.json) | [4x4x10_115.txt](construction/seeds/4x4x10_115.txt) |
| ⟨4,6,16⟩, 276 | [4x6x16_m276_ZT.json](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/4x6x16_m276_ZT.json) | [4x6x16_276.txt](construction/seeds/4x6x16_276.txt) |

For each product, the rows of `u` and `v` are unchanged. The row of `w`, interpreted as an n × m matrix, is transposed to m × n. These ternary data are used in column concatenations and cyclic permutations. Copyright (c) 2025 Andrew Perminov. The [MIT license and notice](construction/seeds/Perminov-LICENSE.txt) apply to the Perminov material. See also [Meta Flip Graph meets Serendipitous Product](https://arxiv.org/abs/2606.02480).

### Google DeepMind, AlphaEvolve

A. Novikov, N. Vũ, M. Eisenberger, E. Dupont, P.-S. Huang, A. Z. Wagner, S. Shirobokov, B. Kozlovskii, F. J. R. Ruiz, A. Mehrabian, M. P. Kumar, A. See, S. Chaudhuri, G. Holland, A. Davies, S. Nowozin, P. Kohli and M. Balog, [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131), 2025, Table 3.

The [⟨2,4,5⟩ data](construction/seeds/2x4x5_32.txt) come from the [mathematical results notebook](https://github.com/google-deepmind/alphaevolve_results/blob/4226acbf237ff9ad10ba7673a2af127a2d8a5971/mathematical_results.ipynb), variable `decomposition_245`. Its three factor arrays have 32 columns. Each column gives one product. The output matrix was transposed as above and exact half-integers were written as fractions. The 1,211-product file incorporates the tensor square of this scheme with zeros added for the other columns.

Copyright 2025 Google LLC. The [upstream data license](https://github.com/google-deepmind/alphaevolve_results/blob/4226acbf237ff9ad10ba7673a2af127a2d8a5971/README.md#license-and-disclaimer) is [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The original material is provided without warranties. This is an independent adaptation. No endorsement by Google is implied.
