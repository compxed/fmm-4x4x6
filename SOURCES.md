# Sources and data provenance

## Base scheme and comparison

The sign matrices, parameter locations and triangle and pair rules for ⟨4,4,6⟩ are in [check_446.py](construction/check_446.py). The 96 block weights are given there in factored form. The 72-product coefficient file is obtained by specializing the reconstructed family at t = 1. Its factors have 366, 411 and 352 nonzeros respectively.

The comparison uses [Alexandre Sedoglavic's Lille catalogue](https://fmm.univ-lille.fr/) and the [pinned table](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) dated 16 December 2026. Its entries are indexed by sorted triples. A competing bound published elsewhere, or a later update to the table, would not affect the coefficient identities.

- A. V. Smirnov, [Bilinear Algorithm ⟨4,4,6;73⟩ for Matrix Multiplication](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication), January 2023.
- M. Kauers and J. Moosbauer, [Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)](https://arxiv.org/abs/2306.00882), 2023, p. 3.
- J.-G. Dumas, C. Pernet and A. Sedoglavic, [A non-commutative algorithm for multiplying 4×4 matrices using 48 non-complex multiplications](https://arxiv.org/abs/2506.13242), 2025. The split into 32 terms of matrix ranks (1,1,1) and 16 of ranks (2,2,2) motivated the split here into 48 and 24.
- X. Li, Y. Bao and L. Zhang, [On the local dimensions of solutions of Brent equations](https://doi.org/10.1016/j.laa.2024.12.011), for background on the Jacobian and group actions.

## Comparison snapshots

The [Lille index](https://fmm.univ-lille.fr/) read on 29 December 2026 had SHA-256 `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b`. Its 5,426 rows include 391, 406 and 422 for ⟨3,7,25⟩, ⟨3,7,26⟩ and ⟨3,7,27⟩. The [GitHub digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) lists 392, 407 and 423 for those formats. Five other bounds differ. For ⟨3,11,25⟩ the website gives 613 and the digest gives 615. For ⟨3,11,23⟩ and ⟨13,13,27⟩ the website gives 565 and 2782, while the digest gives 567 and 2790. For ⟨8,13,17⟩ and ⟨8,21,32⟩ the website gives 1143 and 3210, while the digest gives 1144 and 3213. The README uses the website values. The [combined patch](catalogue/all.patch) uses the digest as its base.

MMC comparison data are from [matmulcatalog (Benoit Chatain Lacelle and contributors)](https://github.com/solven-eu/matmulcatalog), [CC BY 4.0](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/LICENSE-DATA). In the [pinned catalogue files](https://github.com/solven-eu/matmulcatalog/tree/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog) we selected verified noncommutative, non-border schemes with Q or Z in `fields` and took the lowest product count per format. The table shows these filtered minima.

The [index](matmulcatalog-index.json) cites the first public coefficient files as evidence of the publication date. Its `licence` value of `none` indicates that no repository-wide licence has been granted. The third-party licences and notices below continue to apply to the corresponding material.

## Latin cube and projected grids

The [43 constructions](construction/projected_grids/README.md) use the [589-format release](https://github.com/compxed/fmm-4x4x6/tree/766d6f2a2ea765d284d0eaa424226e7ffe74d35b) as the repository baseline. [sources.csv](construction/projected_grids/sources.csv) lists every input, its source, conversion and SHA-256. [comparison.csv](construction/projected_grids/comparison.csv) records the costs used to reproduce the comparison with the snapshots above.

The two small interpolation inputs [⟨2,3,3⟩](construction/seeds/2x3x3_15_interp.txt) and [⟨2,4,4⟩](construction/seeds/2x4x4_26.txt) come from `parent(1,1,2)` and `parent(1,1,3)` in [interpolation.py](construction/interpolation.py). The [129 products for ⟨4,4,11⟩](construction/seeds/4x4x11_129.txt) are a row-major conversion of [this JSON in the FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/ZT/4x4x11_m129_ZT.json). The [MIT notice](construction/seeds/Perminov-LICENSE.txt) is retained.

## The 184-product family

Bartosz Paprzycki's [original 184 products](construction/seeds/scheme_4x4x16_rank184.txt) are preserved in their supplied order. The [basis change](construction/two_factor/basis.json) and term rescalings give a smaller common denominator. The [construction notes](construction/two_factor/README.md) give the proof, comparison snapshots and source links. The four consequences use column sums with the [104-product input](construction/seeds/4x4x9_104.txt) and [115-product input](construction/seeds/4x4x10_115.txt), a doubled column block and the tensor product with Strassen's seven products.

## Block schemes and eliminations

The coefficient sets in this release combine work by Bartosz Paprzycki with identified earlier inputs. Links to collections indicate where a file was obtained. They do not assign authorship of every scheme to a collection maintainer. The date on a new index entry is the date the corresponding coefficients were published here. The initial reference was the [194-format release](https://github.com/compxed/fmm-4x4x6/tree/bb89c263f8e9908cbdce665dfc9e29af4e238a76).

* [Folded inputs](construction/blocks/folded_sources.csv), [subspace inputs](construction/blocks/subspace_sources.csv), [unequal blocks](construction/blocks/inputs.json) and [grouped inputs](construction/blocks/grouped_sources.csv) preserve source links and checksums for earlier stages. Paths in these provenance files identify the source layout at each stage. The files distributed in this release are listed in [results.csv](catalogue/results.csv). The [survey](construction/dependencies/survey.csv) and [certificates](construction/dependencies/eliminations.json) identify every actual input to elimination by path and digest.
* [MMC data](https://github.com/solven-eu/matmulcatalog_schemes/tree/2bcd58c76315e0d6a55ec136bbdd531a483121e2), Benoit Chatain Lacelle and contributors, served as a source of metadata, the ⟨5,8,10⟩ recombination and other plans. MMC's own data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [the data notice](construction/seeds/MMC-NOTICE.txt) for external input terms.
* [The latest sums](construction/block_sums/plan.json) use published factors from this repository, smaller input files, Strassen's seven products and classical multiplication. Three additional JSON inputs are from [Aviv Orly, ⟨3,8,11⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/3x8x11-r197.json), [Aviv Orly, ⟨4,10,10⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r13/4x10x10-r278.json) on [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and [FastMatrixMultiplication, ⟨3,5,10⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes/results/ZT/3x5x10_m114_ZT.json) under the [MIT licence](construction/seeds/Perminov-LICENSE.txt). Inputs are expanded into dense rows and permuted, padded, combined or restricted as described in [BLOCKS.md](BLOCKS.md).
* [Other block inputs](construction/blocks/sum_sources.json) include Haotian He's 5413- and 5700-product schemes, four schemes from Aviv Orly and the 4894-product scheme in gsidebottom/mat_mul. The source information includes versions, paths and SHA-256 hashes. The output coordinates from the He files were converted from row to column order.
* [Three earlier counts in FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/commit/91f7a3312282ef0bb24837ebad02420166f21bb6) are explicitly marked in the table. The current eliminations match ⟨5,6,13⟩ at 270 and ⟨6,7,15⟩ at 420. The external ⟨7,7,15⟩ result at 483 remains better than our 493.

## Auxiliary schemes

The two larger triangle schemes use the [115-product scheme for ⟨4,4,10⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/4x4x10_m115_ZT.json) from *FastMatrixMultiplication*. The [local text file](construction/seeds/4x4x10_115.txt) preserves the rows of `u` and `v` and converts each `w` row from column-major to row-major order. The MMC exports restore column-major output order after column concatenation.

The [sums for ⟨3,7,25⟩ and ⟨3,7,26⟩](CYCLIC.md#three-sums) use four additional schemes from the same pinned repository. The text files store the original terms in order and convert the output factor to row-major order. For the Maple sources this means transposing the third matrix. The following links identify the coefficient files used, independently of discovery claims.

- [3x3x6, 40 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/known/tensor/3x3x6_tensor.mpl) · [local text](construction/seeds/3x3x6_40.txt)
- [3x4x6, 54 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/3x4x6_m54_ZT.json) · [local text](construction/seeds/3x4x6_54.txt)
- [3x4x7, 63 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/known/tensor/3x4x7_tensor.mpl) · [local text](construction/seeds/3x4x7_63.txt)
- [3x7x9, 141 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/schemes/results/ZT/3x7x9_m141_ZT.json) · [local text](construction/seeds/3x7x9_141.txt)

Copyright (c) 2025 Andrew Perminov. The [MIT licence and notice](construction/seeds/Perminov-LICENSE.txt) apply to the Perminov material. See also [Meta Flip Graph meets Serendipitous Product](https://arxiv.org/abs/2606.02480).

The sum for ⟨3,8,31⟩ uses [Aviv Orly’s 250-product scheme for ⟨3,8,14⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/3x8x14-r250.json) from *matmul-explicit-schemes*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([source licence](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/LICENSE)). The [local copy](construction/seeds/3x8x14_250.txt) expands the sparse arrays, converts W to row-major order and preserves the order of the 250 terms. The combined scheme pads V and W with 17 leading zero columns for these terms and appends them after 298 terms for ⟨3,8,17⟩. The source JSON has SHA-256 `422acddbba348899693bbbb4d13c2370350d9a929d1ef2cd71cbdbff7ed3e0b9`.

## Node grids and column sums

The [node grids](NODE_GRIDS.md) extend the 82-product construction to ⟨4,5,25⟩ and ⟨4,6,36⟩. The grid structure was motivated by [Smirnov's ⟨4,4,9⟩ scheme](https://fmm.univ-lille.fr/4x4x9.html). The implementation reconstructs the two base schemes with exact rational arithmetic.

The five column sums use the following files from [matmulcatalog_schemes](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/README.md) maintained by Benoit Chatain Lacelle and contributors. The source labels follow the original catalogue entries. For the 32-product block we transposed the storage order of W. For the other four we expanded the signed linear forms into coefficient vectors. All five local files use row-major order. See [MMC's notice](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/NOTICE) and [Perminov's MIT notice](construction/seeds/Perminov-LICENSE.txt).

- [2x4x5, 32 products](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/2x4x5-r32-alphaevolve-6216e15.json) · AlphaEvolve · [local text](construction/seeds/2x4x5_32.txt)
- [3x4x5, 47 products](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/3x4x5-r47-perminov_ZT-81f2a2f.json) · AlphaTensor via Perminov · [local text](construction/seeds/3x4x5_47.txt)
- [4x4x5, 61 products](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/4x4x5-r61-perminov_c452_ZT-efdf6db.json) · AlphaEvolve via Perminov · [local text](construction/seeds/4x4x5_61.txt)
- [4x5x5, 76 products](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/4x5x5-r76-perminov_c528_ZT-4ad0434.json) · AlphaTensor via Perminov · [local text](construction/seeds/4x5x5_76.txt)
- [4x5x6, 90 products](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section6/4x5x6-r90-perminov_ZT-8b52e4d.json) · AlphaEvolve via Perminov · [local text](construction/seeds/4x5x6_90.txt)

[Lille](https://fmm.univ-lille.fr/4x5x25.html) gives 365 = 174 + 191 for ⟨4,5,25⟩. The [MMC file for dimension 25](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog/d25.json) also lists 365. The lower comparison counts of 423, 437 and 451 for widths 29, 30 and 31 come from [Aviv Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18). For ⟨4,6,36⟩ the comparison uses a column split into two [310-product schemes for ⟨4,6,18⟩](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/derived/section18/4x6x18-r310-derived-58bda02.json). The value 620 is a derived benchmark outside the tables.

## Four block sums

The [four counts](catalogue/block_sums.csv) already appear in the `before` column of the [190-format comparison](https://github.com/compxed/fmm-4x4x6/blob/241ad0a2dfcf6585c78b1e6fa1a383149b2c1b0b/catalogue/grouped_reference.csv). They improve the two catalogue snapshots above. The [generator](construction/block_sums.py) gives explicit coefficients for each sum. It reuses the [240-product](schemes/3x7x16_240.txt) and [552-product](schemes/3x11x24_552.txt) cyclic schemes and the [40-product input](construction/seeds/3x3x6_40.txt) from the FastMatrixMultiplication collection.

* [Aviv Orly, matmul-explicit-schemes, r18](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/3x9x10-r200.json) gives 200 products for ⟨3,9,10⟩, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [local copy](construction/seeds/3x9x10_200.txt) expands the sparse coefficients. For ⟨3,10,9⟩ the generator transforms each triple (U, V, W) into (W, Vᵀ, U) before appending 16 columns. The 200-product scheme is an auxiliary input to the 549- and 1134-product sums.
* [AlphaTensor via matmulcatalog, Benoit Chatain Lacelle and contributors](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section4/3x3x4-r29-alphatensor_Z-a5da05f.json) supplies the [29-product input](construction/seeds/3x3x4_29.txt) for ⟨3,3,4⟩. The [AlphaTensor data](https://github.com/google-deepmind/alphatensor#license-and-disclaimer) are © 2022 DeepMind Technologies Limited, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [MMC notice](construction/seeds/MMC-NOTICE.txt) and the [AlphaTensor paper](https://doi.org/10.1038/s41586-022-05172-4).

Both TXT files store W in row-major order. The original JSON files store W in column-major order. The [input manifest](construction/seeds/block_sums_sources.csv) records the source links and SHA-256 hashes before and after conversion.

## Grouped products

The [36 comparisons](catalogue/grouped.csv) start from the [154-format release](https://github.com/compxed/fmm-4x4x6/tree/1ce33e0f60624e3b8111c04b0cba498095faa308), the Lille and MMC snapshots above and the additional sources in [Grid comparisons](#grid-comparisons). The [archived table](catalogue/grouped_reference.csv) records the inputs to [grouped_counts.py](construction/grouped_counts.py). The column `previous_extra` includes observations outside the two catalogues. The column `compxed` contains the preceding release through dimension 32. The last two source columns cover the FastMatrixMultiplication and Aviv Orly collections. Values can overlap. The script starts from the lowest available count and repeats sums, tensor products, permutations and restrictions until no count decreases. This lowers six reference counts below the filtered MMC values. The comparison concerns upper bounds over ℚ and does not establish priority.

The [source manifest](construction/seeds/grouped_sources.csv) gives a URL and local SHA-256 for each of the 37 input and comparison files. This includes previously available inputs, one of our published schemes and 24 additional files. We expanded sparse input rows where necessary and store U, V and W in row-major order in TXT. The [generator](construction/grouped.py) permutes axes and combines these coefficients using the [grouped construction](GROUPED.md).

* The ternary 75-product variant for ⟨3,4,8⟩ is from the [FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/blob/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes/results/serendipitous_base/3x4x8_m75_f414ce116a1ae0b95abc65307547c2e3709b7f81_ZT.json). The method uses proportional factors as in [Perminov's serendipitous product](https://arxiv.org/abs/2606.02480). See the [MIT notice](construction/seeds/Perminov-LICENSE.txt).
* The 73-product scheme is credited to [Kauers and Wood](https://arxiv.org/abs/2510.19787). We use [the ternary version in MMC](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section8/3x4x8-r73-perminov_ZT-3335071.json) in ⟨8,16,23⟩. The [Lille version](https://fmm.univ-lille.fr/3x4x8.html) is included separately for the comparison. The other inner schemes include results of AlphaTensor, AlphaEvolve, Kauers and Moosbauer, Kauers and Wood, and other authors. [MMC notice](construction/seeds/MMC-NOTICE.txt).
* [Aviv Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f) supplies the ⟨2,6,8⟩, ⟨2,6,9⟩, ⟨2,7,7⟩, ⟨2,7,8⟩ and ⟨2,7,9⟩ inputs. See [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Haotian He](https://github.com/heht24-cyber/fmm-oblique-records/tree/8822c8e8dcb56e1a53a3cdc243ba14bba4d840bd) supplies ⟨16,16,17⟩ and ⟨20,21,21⟩. [Yubin Kim](https://github.com/ybkim95/world1-math-records-2026/tree/0f484535c52c639a727c41d66408d54c3058c300) supplies ⟨19,20,20⟩. See the [He MIT notice](construction/seeds/He-LICENSE.txt) and [Kim MIT notice](construction/seeds/Kim-LICENSE.txt).

## Shortened blocks

The [comparison file](catalogue/shortened.csv) starts from the [136-format release](https://github.com/compxed/fmm-4x4x6/tree/a275ea506180f52ed01badd5bd4354420a3bb2f1), the Lille and MMC snapshots and the external sources in [Grid comparisons](#grid-comparisons). We recomputed the lowest counts reachable by permutations, single-axis sums, restrictions and tensor products through dimension 32. The **Before** column gives the counts before adding the shortened blocks. Three equal our previous 3200. For ⟨11,18,27⟩ we used 738 + 2394 = 3132, for ⟨12,18,26⟩ we used 315 + 2880 = 3195 and for ⟨14,14,31⟩ we restricted a 7 × 496 product for ⟨14,14,32⟩. All other comparison values in that column match the filtered MMC counts. These figures do not establish priority or optimality.

The [plan](construction/shortened_plan.json) identifies the inputs to each [shortened block construction](SHORTENED.md). The [manifest](construction/seeds/shortened_sources.csv) records the six additional inputs, their upstream URLs and SHA-256 digests of the local text files. The conversion expands sparse rows when needed, transposes the storage order of W and stores exact rational coefficients for all three factors.

* The 36-product ⟨3,3,5⟩ scheme is from AlphaTensor via [matmulcatalog_schemes, Benoit Chatain Lacelle and contributors](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/3x3x5-r36-alphatensor_Z-3895b40.json). See the [MMC notice](construction/seeds/MMC-NOTICE.txt).
* The 39-product ⟨2,4,6⟩, 65-product ⟨2,6,7⟩ and 75-product ⟨3,4,8⟩ files come from the [FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/tree/8e63d7055ba069f383fd67d16b3e4ac46bfc4828). See the [MIT notice](construction/seeds/Perminov-LICENSE.txt). The last one supplies the groups of size 2 and 3 in [MMC’s ⟨8,9,24⟩ construction](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/derived/section24/8x9x24-r1050-derived-8151178.json), using the serendipitous product method described in [Perminov, 2026](https://arxiv.org/abs/2606.02480).
* Aviv Orly’s [⟨2,8,9⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x8x9-r108.json) and [⟨2,9,10⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x9x10-r134.json) are from *matmul-explicit-schemes*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The generator uses these after permutations and zero padding in the auxiliary sums for ⟨8,9,26⟩ and ⟨2,9,26⟩ respectively.
* The 2 × 2 inner blocks use the seven products of V. Strassen, *Gaussian elimination is not optimal*, Numerische Mathematik 13 (1969), 354–356.

## Grid comparisons

The [Lille page for ⟨3,4,9⟩](https://fmm.univ-lille.fr/3x4x9.html) lists 83 products from 29 + 54. The [MMC comparison](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog/d09.json) and Perminov's papers [2511.20317](https://arxiv.org/abs/2511.20317) and [2603.02398](https://arxiv.org/abs/2603.02398) also give 83 over ℚ. The grid construction was inspired by the layout of [Smirnov's 104-product scheme for ⟨4,4,9⟩](https://fmm.univ-lille.fr/4x4x9.html). Our [previous release](https://github.com/compxed/fmm-4x4x6/tree/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2) and the [FastMatrixMultiplication table](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/docs/ranks.md#L147) give 82. The [updated scheme](GRID.md) gives 80.

The [original 66 comparisons](https://github.com/compxed/fmm-4x4x6/blob/a275ea506180f52ed01badd5bd4354420a3bb2f1/catalogue/grid.csv) use the Lille and MMC snapshots described above, the previous release, [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/bb85115ce90fbe1c11597a5a035ff69c70957aab), [Aviv Orly’s collection](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f) and 602 observations outside the two catalogues, including [gsidebottom/mat_mul](https://github.com/gsidebottom/mat_mul/tree/a39a5b6cb900de9a6f461277a1b99b5418b37bcd). Some inputs overlap. We repeatedly took the least count available by permuting dimensions, splitting one dimension, taking tensor products and restricting dimensions, with every dimension at most 32. We repeated the calculation after adding the 80-product scheme. The resulting counts fall for six earlier formats and 60 further formats. The comparison uses some published counts without checking their coefficients individually. All 66 outputs and all their auxiliary inputs have been checked exactly. The comparison gives no proof of priority.

## Grid inputs

The [input manifest](construction/seeds/grid_sources.csv) records the source URL and SHA-256 of each of the 21 additional inputs. The local text files expand sparse or signed forms and put all three factors in row-major order. The [plan](construction/grid_plan.json) specifies how they are permuted, restricted or composed with existing schemes. The [MMC index](matmulcatalog-index.json) links to the coefficient files used for each result.

* [Aviv Orly, matmul-explicit-schemes](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Andrew Perminov’s collection](https://github.com/dronperminov/FastMatrixMultiplication) contains schemes by multiple authors, including AlphaTensor and AlphaEvolve. See the [MIT notice](construction/seeds/Perminov-LICENSE.txt).
* [matmulcatalog_schemes, Benoit Chatain Lacelle and contributors](https://github.com/solven-eu/matmulcatalog_schemes/tree/2bcd58c76315e0d6a55ec136bbdd531a483121e2) provides the AlphaTensor ⟨2,3,3⟩ and Smirnov ⟨4,4,9⟩ inputs and the grouping method used here for ⟨9,11,24⟩. See the [MMC notice](construction/seeds/MMC-NOTICE.txt) and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [gsidebottom/mat_mul](https://github.com/gsidebottom/mat_mul/tree/a39a5b6cb900de9a6f461277a1b99b5418b37bcd) provides the LITA-based ⟨21,23,23⟩ scheme. See the [Apache 2.0 licence](construction/seeds/Sidebottom-LICENSE.txt).

The five revised consequences use permutations of index spaces, concatenation and tensor products. They reuse the [40-product scheme from Perminov's collection](construction/seeds/3x3x6_40.txt) described above, the [273-product interpolation scheme](schemes/3x6x21_273.txt) and the [480-product cyclic scheme](schemes/4x9x20_480.txt). For ⟨9,26,27⟩ the first two inner coordinates use [MMC's 360-product construction](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/derived/section27/2x9x27-r360-derived-029cf8a.json). Its two inputs are from Aviv Orly, *matmul-explicit-schemes*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) ([licence](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/LICENSE)).

- [⟨2,9,11⟩, 147 products](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x9x11-r147.json) · [local text](construction/seeds/2x9x11_147.txt)
- [⟨2,9,16⟩, 213 products](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x9x16-r213.json) · [local text](construction/seeds/2x9x16_213.txt)

The source JSON hashes match the two SHA-256 values in MMC's construction. The local copies expand the sparse rows and convert W to row-major order. The sum pads V and W to a common width of 27. The resulting ⟨2,9,27⟩ tensor is permuted to ⟨9,2,27⟩ and joined to ⟨9,24,27⟩ along the inner dimension. This gives 147 + 213 + 3200 = 3560.

## Cyclic schemes

The [coefficient commit](https://github.com/compxed/fmm-4x4x6/commit/beedd68b838be924248d0e2b0c7611bb7b0bd9f6) contains the 17 cyclic schemes, six column restrictions and three revised sums. The [generator](construction/cyclic.py) uses the rectangular construction for the equal and unequal parameter cases. The claims here cover the listed finite instances. See [construction details](CYCLIC.md).

The construction was inspired by the common cyclic structure of Perminov's ⟨4,4,10⟩ and ⟨5,5,12⟩ schemes with 115 and 204 products. See [Perminov's table](https://github.com/dronperminov/FastMatrixMultiplication/blob/acc86862eef69fc63df4fdbf93be3dc3d5bf0b0c/docs/ranks.md) and his papers [2603.02398](https://arxiv.org/abs/2603.02398) and [2606.02480](https://arxiv.org/abs/2606.02480).

## Structured restrictions

The [generator](construction/restrictions.py) specifies the line and hyperplane at every step of the 16 restrictions. It starts with the same cyclic formula as the earlier release. For ⟨11,11,23⟩ the parent ⟨12,12,26⟩ is generated on demand with (N,M,K) = (13,13,13). The 2171-product parent is an intermediate construction. All other parents already have complete coefficient files in the [previous release](https://github.com/compxed/fmm-4x4x6/tree/5ae3458153f9d9330105cb0b271511e0b532f2b0/schemes).

Two entries replace earlier versions. The [1701-product restriction](https://github.com/compxed/fmm-4x4x6/blob/5ae3458153f9d9330105cb0b271511e0b532f2b0/schemes/11x11x23_m1701_ZT.json) removes a single column. The new sequence of five restrictions gives 1700. For ⟨3,8,31⟩ the [550-product sum](https://github.com/compxed/fmm-4x4x6/blob/5ae3458153f9d9330105cb0b271511e0b532f2b0/schemes/3x8x31_m550_Q.json) split the columns into 24 and 7. The split into 17 and 14 now gives 548 using [Orly’s scheme](#auxiliary-schemes). Both sums work over ℤ[1/2].

## Seven larger formats

The [previous generator](https://github.com/compxed/fmm-4x4x6/blob/4d4f0a020d78651b8e0ef7459f6dda7f65521470/construction/cyclic.py) already accepts all seven parameter triples. The [new coefficient files](https://github.com/compxed/fmm-4x4x6/commit/7033db4976a705979f76fdd7bc53fcfa87bd6f00) make these finite instances directly checkable. The MMC index records their discovery status as `unknown`.

The search on 28 December 2026 found no independent publication giving an equal or smaller product count for any of the seven formats in the exact, order-preserving bilinear model over ℚ. It included permutations of the dimensions. The search was limited to the public sources examined and does not establish priority. A bound for commuting inputs, a border rank or an asymptotic exponent alone does not give such a scheme.

The Lille digest and the [main MMC tables](https://github.com/solven-eu/matmulcatalog/tree/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog) stop at dimension 32. Other checks included MMC's [cited bounds](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/cited-bounds.json) and [upstream rank lists](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/references/catalogs/upstream-repo-ranks.json), [Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f), [Sidebottom](https://github.com/gsidebottom/mat_mul/tree/a39a5b6cb900de9a6f461277a1b99b5418b37bcd) and Perminov. Literature searches used titles and available abstracts from arXiv, Crossref, DataCite and Semantic Scholar. Selected full texts included the two Perminov papers, the [MMC paper](https://arxiv.org/abs/2606.13408), [Vermeylen et al. on cyclic symmetry](https://doi.org/10.3390/math13193064) and [Kauers and Moosbauer on formats with a dimension of six](https://arxiv.org/abs/2306.00882).

### Explicit comparisons

These are examples of costs calculated from other constructions. Each sum splits the last dimension into the indicated widths. The totals are calculated here and have no status as previous published records.

| Format | Comparison construction | Calculated products | Cyclic products |
|---|---|---:|---:|
| ⟨3,6,56⟩ | Twice the sum of widths [7](https://fmm.univ-lille.fr/3x6x7.html) and [21](schemes/3x6x21_273.txt) | 2 × (94 + 273) = 734 | 728 |
| ⟨4,5,60⟩ | Widths [25](https://fmm.univ-lille.fr/4x5x25.html) and 35, interpolation type (1,3,4) for the latter | 365 + 490 = 855 | 840 |
| ⟨4,6,70⟩ | Widths [14](https://fmm.univ-lille.fr/4x6x14.html) and 56, interpolation type (1,3,5) for the latter | 245 + 924 = 1169 | 1155 |
| ⟨4,7,80⟩ | Restrict interpolation type (1,3,6) from 84 to 80 columns | 1596 − 46 = 1550 | 1520 |
| ⟨5,6,84⟩ | Seven blocks of width [12](https://fmm.univ-lille.fr/5x6x12.html) | 7 × 250 = 1750 | 1680 |
| ⟨5,7,48⟩ | Two blocks of width [24](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog/d24.json) | 2 × 582 = 1164 | 1104 |
| ⟨6,7,112⟩ | Three blocks of width [24](https://github.com/gsidebottom/mat_mul/blob/a39a5b6cb900de9a6f461277a1b99b5418b37bcd/oblique/6x7x24_668_rational/6x7x24_m668_Q.json.gz), then [28](https://fmm.univ-lille.fr/6x7x28.html) and [12](https://fmm.univ-lille.fr/6x7x12.html) | 3 × 668 + 789 + 336 = 3129 | 3024 |

To reproduce the three [interpolation](INTERPOLATION.md) counts in this table, run the following from the repository root.

```sh
PYTHONPATH=construction python3 - <<'PY'
from interpolation import parent, restrict
for t in (4, 5, 6):
    s = parent(1, 3, t)
    if t == 6:
        s = restrict(s, 4)
    print((s.m, s.k, s.n), len(s.terms))
PY
```

## Interpolation schemes

The [earlier release](https://github.com/compxed/fmm-4x4x6/tree/a5a114fffe1da04ad22b81cd571095a23bf9050e) contained 15 interpolation schemes and restrictions. Three were replaced by sums with 381, 397 and 548 products. The [12 remaining schemes](HISTORY.md#interpolation) retain their original files and [publication commit](https://github.com/compxed/fmm-4x4x6/commit/eb74a9eac0029d9fd395c8821b28e8983b54ef50). Later reductions gave 546 products for ⟨3,8,31⟩ and 564 for ⟨3,8,32⟩, leaving [11 interpolation entries](catalogue/by_method.md#interpolation) in the current index. The [derivation](INTERPOLATION.md) explains the identity, the coefficient convention and the column restrictions.

The selection includes only explicit schemes that improve both comparisons. For example, the interpolation type (2,2,5) also gives 1631 products for ⟨6,21,21⟩. [Aviv Orly's earlier scheme](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/6x21x21-r1618.json) uses 1618, so that format is excluded from this release.
