# Sources and data provenance

## Subspace layers

Bartosz Paprzycki's [layer construction](construction/subspaces/PROOF.md) uses small blocks from this collection. The [manifest](construction/subspaces/sources.csv) records their original paths, pinned links and SHA-256 digests. A classical block uses the individual entry products directly. The [recipes](construction/subspaces/recipes.json.xz) include the coefficients needed for reconstruction. The [geometry certificates](construction/subspaces/GEOMETRY.md) use the [boundary operations](construction/boundary_geometry/proof.py) and [secant elimination routines](construction/secants/directions.py). The [survey](construction/subspaces/iterations.csv) records the inputs for each axis order. The original source and licence notices for the component schemes below still apply.

## Secant directions

The [input manifest](construction/secants/sources.csv) pins the three source blocks for each construction to their repository paths and SHA-256 digests. The [survey](construction/secants/scan.csv) identifies the files behind each axis order. The [one-column proof](construction/boundary_geometry/DIRECTIONS.md) and [boundary layer operations](construction/boundary_geometry/proof.py) supply the lifting argument and the reconstruction primitives. The [new proof](construction/secants/PROOF.md) describes the secant construction and its scope. The original source and licence notices for the input collections below still apply.

## Boundary geometry

The [input manifest](construction/boundary_geometry/sources.csv) records the source links and SHA-256 digests of the local encodings. The [inner products](construction/boundary_geometry/inner_sources.json) and [recipes](construction/boundary_geometry/recipes.json.gz) record how these inputs were grouped, projected, composed and reduced. See [the input notes](construction/boundary_geometry/README.md#inputs-and-attribution) for the text block from Lille and the earlier grid construction.

## Unequal blocks and shared column corrections

The [input notes](construction/dual_blocks/README.md#inputs-and-attribution) link to the original collections and licences. The [source manifest](construction/dual_blocks/sources.csv) records the inputs to the search, including earlier block encodings. The [recipes](construction/dual_blocks/recipes.csv) and [plans](construction/dual_blocks/plans.json.gz) record the changes to each selected scheme. The [family witnesses](construction/dual_blocks/families.csv) use existing schemes to certify the costs of the small products.

## Shared sums for 3×5×n

The [input list and construction](construction/linear_graphs/README.md#inputs-and-changes-of-basis) identify the earlier window schemes, the small blocks from the Lille collection, the existing reference coefficients and the [basis changes](construction/linear_graphs/basis.json). The published graphs share partial sums in the two input maps and the output map.

## Integer layers and block sums

The [input notes](construction/integer_layers/INPUTS.md) and [source manifest](construction/integer_layers/sources.csv) identify each input, including two distinct 54-product schemes for ⟨3,4,6⟩. The [plans](construction/integer_layers/plans.json) specify the layer maps, coordinate permutations and exact pair relations for the published [coefficients](construction/integer_layers/results.csv).

## Cyclic cuts

The [family proof](construction/cyclic_cuts/PROOF.md) starts from unequal cyclic windows. The [input notes](construction/cyclic_cuts/INPUTS.md) credit the smaller schemes, their collections and their licences. The [recipes](construction/cyclic_cuts/recipes.csv) link each construction to its exact inputs in the [source manifest](construction/cyclic_cuts/sources.csv).

## Paired diagonal corrections

The [proof](construction/diagonal/PROOF.md) extends the unequal-window identity. The [recipes](construction/diagonal/recipes.csv) specify the smaller products, restrictions and sums. The [input list](construction/diagonal/sources.csv) records a pinned source and a SHA-256 digest for every input file. Local changes include dense conversion, axis permutations, basis changes, substitution of boundary forms, removal of zero terms and exact linear elimination. The seven-product outer schemes in [compositions.json](construction/diagonal/compositions.json) come from this project's earlier work on unequal block splits.

* The project's earlier schemes include blocks from Google DeepMind's AlphaTensor and AlphaEvolve teams. See the [seed provenance](construction/diagonal/seeds/repo-sources.csv) and the original source entries below.
* The sparse `-r` files in [seeds](construction/diagonal/seeds/) come from [Aviv Orly's r12 collection](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12). The [CC BY 4.0 licence](construction/diagonal/seeds/LICENSE) and [upstream notice](construction/diagonal/seeds/NOTICE.txt) apply to that contribution.
* Additional inputs come through [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/8e63d7055ba069f383fd67d16b3e4ac46bfc4828), maintained by Andrew Perminov. See the [MIT notice](construction/diagonal/seeds/PERMINOV-LICENSE). Individual schemes retain their own attribution, including [Kauers and Wood](https://arxiv.org/abs/2510.19787) for ⟨3,4,8⟩ in 73 products.
* The [Matrix Multiplication Catalog](https://github.com/solven-eu/matmulcatalog_schemes/tree/ad8cdba44a7c8ea9c8c38b5b32b17e886111edd9) of Benoit Chatain Lacelle and contributors supplies the ⟨5,6,8⟩ block in 170 products credited to Kauers and Wood (2025), and ⟨5,6,15⟩ and ⟨6,6,15⟩ credited there to Perminov (2023). See its [CC BY 4.0 licence](https://github.com/solven-eu/matmulcatalog_schemes/blob/ad8cdba44a7c8ea9c8c38b5b32b17e886111edd9/LICENSE).

## Intersecting cuts and unequal cyclic windows

The [two cuts](construction/window_cuts/INTERSECTIONS.md) and [unequal cycles](construction/window_cuts/UNEQUAL.md) extend the cyclic frame construction. The [recipes](construction/window_cuts/recipes.csv) specify the frames, cuts, sums and previous selections. The [alternative for ⟨7,11,21⟩](construction/window_cuts/alternatives.csv) retains the 1,048-product balanced scheme.

The four boundary products use [Aviv Orly’s r12 release](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12) under [CC BY 4.0](construction/window_cuts/seeds/LICENSE). The [input list](construction/window_cuts/seeds/inputs.csv) gives file-level attribution and digests, with the [original notice](construction/window_cuts/seeds/NOTICE.txt). The construction permutes factors in coefficient space, changes bases for the seven-row cases, substitutes the boundary forms and rescales terms.

## Odd windows and coefficient refinements

Bartosz Paprzycki derived the [telescoping identity](construction/odd_windows/PROOF.md) from the rectangular window construction. The [plans](construction/odd_windows/plans) record the frames, correction parameters and coefficient operations. Shared column corrections use the [rectangular input schemes](construction/rectangular_windows/inputs.csv). The [earlier selections and SHA-256 digests](construction/odd_windows/recipes.csv) include the balanced ⟨4,4,16⟩ input.

The search for compatible subspaces and for small denominators at individual primes was motivated by [The arithmetic tensor curve, Part I, sections 2 and 4](https://github.com/openai/math/blob/main/preprints/The-arithmetic-tensor-curve-December-30-2026/I/paper.pdf). The window proof and [trace certificates](construction/odd_windows/README.md#denominator-certificates) use elementary identities over the rationals.

## Window projections and compositions

Bartosz Paprzycki projected even-width windows, aligned the coordinates of uneven blocks, eliminated dependent products and assembled the resulting schemes. The [recipes](construction/window_derivatives/recipes.csv) and [input manifest](construction/window_derivatives/inputs.csv) identify each component, including the independent 5,415-product trilinear aggregation. See the [credits and licences](construction/window_derivatives/SOURCES.md) for additional blocks and the [coefficient changes](construction/window_derivatives/balancing.csv) for the term scalings and block substitution.

## Rectangular cyclic windows

Bartosz Paprzycki's [rectangular construction](construction/rectangular_windows/GEOMETRY.md) extends the cyclic stage to two frame dimensions. The [input list](construction/rectangular_windows/inputs.csv) records the source of each small block, including the two integer tensors from the 7 × 7 construction. The [family certificates](construction/rectangular_windows/bases.csv) also use the existing width-14 and width-18 integer schemes, and the 280-product width-12 block from pair reductions. The [saved plans](construction/rectangular_windows/plans.json.gz) record frames, changes of basis and cancellations for reproducible coefficients.

## Cyclic windows and the odd-column correction

Bartosz Paprzycki's [cyclic rectangle](CYCLIC.md) and 600-product scheme for ⟨7,7,19⟩ supply the local stage and correction. The [construction notes](construction/cyclic_windows/README.md#sources) describe the small integer tensors, selected frames, coefficient simplifications and inputs to the sums. The [family proof](construction/cyclic_windows/README.md#proof-for-all-widths) uses the existing width-16 integer scheme and explicit tensors for widths 17 through 31.

## Matching output directions and trilinear aggregation

Bartosz Paprzycki aligned small templates, eliminated dependent pairs of factors and implemented an independent generator for even trilinear aggregation and restrictions. The [construction notes](construction/frames/README.md) describe the method and the [sources](construction/frames/SOURCES.md) identify the mathematical descriptions, input coefficients, modifications and licences.

## Paired blocks, elimination and sums

Bartosz Paprzycki combined grouped products, exact elimination of dependent factor pairs and block sums. The [construction notes](construction/paired_blocks/README.md), [input records](construction/paired_blocks/inputs.csv) and [external blocks](construction/paired_blocks/sum_inputs.csv) identify the transformations and components. The [credits and licences](construction/paired_blocks/SOURCES.md) include the contributions of Srikanth Putumbaka, Aviv Orly, Andrew Perminov, Haotian He, Greg Sidebottom, the LITA authors and the Matrix Multiplication Catalog contributors.

## Coefficient balancing

The [input paths and SHA-256 digests](construction/balanced/results.csv) identify each source in [Bartosz Paprzycki’s earlier catalogue](https://github.com/compxed/fmm-4x4x6/tree/a2a2c75d87e7230f66d44634d4ad037ad9a61002). The [transformation log](construction/balanced/operations.json.gz) records the changes of basis, pair operations and term scalings from the coefficient audit and subsequent refinements. Product counts and input order are unchanged. The sources and attribution terms below continue to apply to the underlying schemes. See [reconstruction and selection criteria](construction/balanced/README.md).

## Cycles, block reductions and coefficient refinements

The [construction notes](construction/block_reductions/README.md) describe Bartosz Paprzycki’s four-edge cycle, shared directions, rectangular restrictions and exact coefficient transformations. The [input credits](construction/block_reductions/SOURCES.md) cover the component schemes, the LITA generators, the recorded transformations and the [licence notices](construction/block_reductions/notices/). The [archive](archive/README.md) preserves the earlier entries and their references.

## Interpolation and aligned blocks

Bartosz Paprzycki's [schemes and reduction certificates](construction/interpolation_pairs/README.md) combine interpolation, paired blocks, changes of basis and sums. The [input manifest](construction/interpolation_pairs/inputs.csv) records the source and SHA-256 of every local input. The [provenance notes](construction/interpolation_pairs/SOURCES.md) trace two intermediate products to Srikanth Putumbaka's recombinations, explain how to check the original hashes and document our separate builds of ⟨8,11,14⟩ and ⟨8,12,15⟩ from small seeds.

## Six shared pairs for 7×11×12

Bartosz Paprzycki's [two 615-product schemes](construction/six_pairs/README.md) use a seven-block layout adapted from a construction attributed to Aviv Orly. The last two blocks combine Strassen's scheme with a 15-product interpolation scheme. The [input credits and notices](construction/six_pairs/SOURCES.md) identify all five inputs and the changes made to them. The [manifest](construction/six_pairs/inputs.csv) records their paths and SHA-256 digests.

## Pair elimination and grouped blocks

Bartosz Paprzycki's [64 schemes](construction/pair_reductions/README.md) combine pair relations, changes of basis and unequal block products. The [reduction certificates](construction/pair_reductions/reductions.json) identify the exact earlier coefficients and operations. The [grid plans](construction/pair_reductions/grids.json) and [block decompositions](construction/pair_reductions/blocks.json) use the [71 inputs](construction/pair_reductions/inputs.csv) listed by local path, SHA-256 and source. The [scaling data](construction/pair_reductions/scaling.csv) record changes to the factors after reduction.

* The internal inputs include earlier schemes from this collection, sums and tensor products. The ⟨6,7,8⟩ block comes from the [Lille collection](https://fmm.univ-lille.fr/6x7x8.html) in [Maple format](https://fmm.univ-lille.fr/6x7x8_tensor.mpl.bz2).
* [MatMulCatalog](https://github.com/solven-eu/matmulcatalog_schemes) and [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication) collect schemes from several authors. The input file links identify the versions used. See the [MMC notice](construction/coordinates/notices/MMC-NOTICE.txt) and [FastMatrixMultiplication licence](construction/coordinates/notices/Perminov-LICENSE.txt).
* Six inputs come from Aviv Orly's [matmul-explicit-schemes](https://github.com/avivorly/matmul-explicit-schemes). See the [licence](construction/coordinates/notices/LICENSE-Orly.txt) and [attribution notice](construction/cyclic_families/notices/Orly-NOTICE.txt).

The local inputs use dense MMC rows. The reconstruction permutes dimensions, changes coordinates, restricts or groups blocks, eliminates dependent pairs and rescales factors as specified for each format.

## Four cyclic families

Bartosz Paprzycki's [four families](construction/cyclic_families/README.md) use the [two-period generator](construction/two_periods/cycles.py) with a search over interval cuts and longer periods. The [plans](construction/cyclic_families/plans.json) specify 230 cyclic blocks and four classical width-one blocks. The [manifest of 43 other inputs](construction/cyclic_families/sources.csv) links each block to its sources and records the transformation.

* Some blocks use earlier schemes in this repository or Strassen block products. Others come through [MatMulCatalog](https://github.com/solven-eu/matmulcatalog) and [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication). These collections include contributions from multiple authors. See the [MMC notice](construction/coordinates/notices/MMC-NOTICE.txt) and [FastMatrixMultiplication licence](construction/coordinates/notices/Perminov-LICENSE.txt).
* [tungsten-lang/metaflip-gf2](https://github.com/tungsten-lang/metaflip-gf2/tree/4c7404ca79fab43ea9176ea944e75ccab6023093) supplies the exact 5×7×23 and 5×7×24 schemes. Both were checked over the integers. See the [original credits and sources](construction/cyclic_families/notices/metaflip-README.txt).
* Aviv Orly's [matmul-explicit-schemes](https://github.com/avivorly/matmul-explicit-schemes) supplies the 5×8 blocks of widths 13, 25, 27, 29 and 30. See the [licence](construction/coordinates/notices/LICENSE-Orly.txt) and [attribution notice](construction/cyclic_families/notices/Orly-NOTICE.txt). The 311-product block of width 11 comes from the [grouped block inputs](construction/grouped_234/sources.csv).

The inputs are reoriented or converted to dense rows as needed. For the 5×8 blocks of widths 11, 13, 25 and 27 in the D2 profile, reducing each factor to a primitive integer vector leaves a scalar of magnitude 1, 1/2, 1/4 or 1/8. Distributing the sign to one vector and dividing d of the three vectors by 2 realizes a weight of magnitude $2^{-d}$ with common denominator at most 2. This preserves each tensor term. Relative links inside the original notices refer to the upstream repositories.

## Two periods and paired cuts

Bartosz Paprzycki's [two-period construction and projections of column pairs](construction/two_periods/README.md) extend the [cyclic scheme](CYCLIC.md). The [plans](construction/two_periods/plans.json) give the two periods, the active positions or cuts, the oriented summands and the SHA-256 digests of the input files. Several sums use the grid and coordinate variants or the [rebuilt weights](construction/replacements/README.md). Reindexing a scheme and rescaling its three factors by scalars whose product is one preserve the coefficient identity.

* The five-column block of the [3×12×n family](construction/two_periods/family/bases.csv) comes from Aviv Orly's [3×5×12 in 134 products](https://github.com/avivorly/matmul-explicit-schemes/blob/main/r18/3x5x12-r134.json), source blob `e87de234abee98df32b5147092f428a76decdd8d`. The reoriented and rescaled data have least common denominator 4. See the [licence](construction/coordinates/notices/LICENSE-Orly.txt) and [notice](construction/grouped_234/notices/Orly-NOTICE.md).
* The 16-column block joins [3×5×16 in 180 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/fc12bd2757a0b997804e3c03f2ca405115c5c188/schemes/results/ZT/3x5x16_m180_ZT.json) from the FastMatrixMultiplication collection and the [3×7×16 cyclic scheme](CYCLIC.md) in 240. The 19-column block joins 3×4×12, 3×4×7 and 3×8×19. The 20-column block is a local 516-product scheme with common denominator 2.
* The remaining small inputs include direct products, repeated column blocks and local schemes. For 4×7×10 an unequal Strassen split uses four 2×4×5 products of cost 32 and three 2×3×5 products of cost 25. The 3×6×25 block joins 3×4×6 and 3×6×21 after reorientation. The original terms of the [earlier inputs](construction/coordinates/blocks/sources.csv) and [third-party notices](construction/coordinates/notices) continue to apply.

## Substituted blocks and two rounds of elimination

The [input manifest](construction/replacements/plan.json) identifies the original schemes and every inserted block by repository path and SHA-256. The two selected bases come from the [XOR grid](construction/grid_variants/README.md#equal-product-counts) and the [coordinate alternative for ⟨8,8,13⟩](construction/coordinates/alternatives/base/8x8x13_m554_Q.json.gz). The [rational relations](construction/replacements/relations.json) act on the earlier coordinate variants for [⟨6,19,22⟩](schemes/variants/6x19x22_m1566_Q.json.gz) and [⟨6,22,23⟩](schemes/variants/6x22x23_m1852_Q.json.gz). The [reconstruction](construction/replacements/rebuild.py) checks each relation and embeds the resulting blocks. Existing third-party credits and licence notices apply to the reused data.

## Grid variants and pair elimination

The [reconstruction](construction/family_349/rebuild.py) uses the [sparse](construction/edge_groups/inputs/3x4x9_80_sparse.txt) and [practical](construction/grid_variants/inputs/3x4x9_m80_practical.json) grids already included in this repository. The [block plan](construction/family_349/blocks.json) identifies the direct inputs by path and SHA-256. The [recipes](construction/family_349/recipes.json) also use the existing [grid](construction/grid_variants/inputs.csv) and [coordinate](construction/coordinates/blocks/sources.csv) libraries and the [grouped 2×3×4 schemes](construction/grouped_234/results.csv). They record the chosen orientations, groupings, sums and rational eliminations. The attribution and licence notices for all reused inputs continue to apply.

## Grouped 2x3x4 products

The [input manifest](construction/grouped_234/sources.csv) records the source URL and SHA-256 digest of each of the 26 local inputs. The [dependency list](construction/grouped_234/dependencies.csv) links the 24 inner products to those inputs. The outer product is always `2x3x4_20.txt`. The [block plan](construction/grouped_234/blocks.json) lists the multiplicities of the inner products before the final reduction. The seven text files are [existing seeds](construction/coordinates/blocks/seeds). The other nineteen files are [local inputs](construction/grouped_234/inputs). The original source terms and notices remain in effect.

* The starting text files are the [seven small schemes](https://github.com/compxed/fmm-4x4x6/tree/b1a55f79ee51c0a7826244ce08134336e3f99662/construction/coordinates/blocks/seeds) used here from the previous release. Its [provenance](https://github.com/compxed/fmm-4x4x6/blob/b1a55f79ee51c0a7826244ce08134336e3f99662/SOURCES.md) and [input manifest](https://github.com/compxed/fmm-4x4x6/blob/b1a55f79ee51c0a7826244ce08134336e3f99662/construction/coordinates/blocks/sources.csv) document earlier contributions. They include the 48-product 4×4×4 scheme of Jean-Guillaume Dumas, Clément Pernet and Alexandre Sedoglavic and the 61-product 4×4×5 scheme from AlphaEvolve. The reconstruction reuses the [grid operations](construction/grid_variants/rebuild.py) and [projection code](construction/coordinates/cuts/rebuild.py).
* Nine files come from [Aviv Orly's explicit schemes](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f). For 5×8×11 we permute the axes of Orly's [311-product 8×11×5 scheme](https://gist.github.com/aviv-stack/1ed968cfe37e485aa0064061680318c1) from [issue 34](https://github.com/solven-eu/matmulcatalog/issues/34). The files are used in grouped block products after reindexing and rescaling. See the [CC BY 4.0 licence](construction/coordinates/notices/LICENSE-Orly.txt) and [notice](construction/grouped_234/notices/Orly-NOTICE.md).
* [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes), maintained by Andrew Perminov, supplies the 2×3×11 input, five inner schemes and the AlphaTensor 3×3×3 scheme. The collection includes work by multiple authors. See the [licence](construction/coordinates/notices/Perminov-LICENSE.txt).
* The 29-product 3×3×4 input is credited to Kauers in [matmulcatalog](https://github.com/solven-eu/matmulcatalog) (Benoit Chatain Lacelle and contributors). See the [data snapshot](https://github.com/solven-eu/matmulcatalog_schemes/tree/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes) and [notice](construction/coordinates/notices/MMC-NOTICE.txt). The catalogue's own data use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party data keep their original terms.
* [Srikanth Putumbaka's recombination plan](https://github.com/sriputumbaka/fmm-verified-table/tree/33570900be70047c40d3f1465e9032f111c2fa8f/submissions/2026-12-29-putumbaka-recombination-5) supplies the outer terms and calls for 5×9×12 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Only the 5×9×12 entry of the upstream plans file is retained, reformatted as `pu_plans.json`. Its digest covers that local extract. A separate rational implementation computes the dual basis and expands the calls with the local schemes.

All final schemes use exact permutations, restrictions, recombinations and term rescalings. For 12×32×35 the construction also removes twelve terms by linear dependence. The [eleven expansions](construction/grouped_234/README.md) preserve the order of the input factors.

## Coordinate changes and grouped grid products

The [projection and block release](construction/coordinates/README.md) includes complete ordered products, certificates and selected variants of earlier schemes. The [input manifest](construction/coordinates/cuts/inputs.csv) identifies the files used for coordinate changes. The [block manifest](construction/coordinates/blocks/sources.csv) records the source URL and checksum of each local input. Some files have been converted to dense rows or to text. A collection listed as a source may host the work of other authors.

* The starting schemes come from the [previous repository revision](https://github.com/compxed/fmm-4x4x6/tree/f573466518bf2c55ae90da1123607c32a8da64f4) and the [practical grid](construction/grid_variants/README.md). The ⟨6,7,12⟩ helper combines four 54-product and three 40-product blocks.
* The [FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/tree/fc12bd2757a0b997804e3c03f2ca405115c5c188/schemes) maintained by Andrew Perminov supplied ⟨4,7,7⟩, ⟨4,7,8⟩, ⟨4,7,12⟩ and ⟨6,7,16⟩, along with DzialoC's ⟨4,15,15⟩ and ⟨4,14,16⟩ and Aviv Orly's ⟨4,15,16⟩. The block inputs also include the AlphaEvolve scheme for ⟨4,4,7⟩.
* [Aviv Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f) supplied the source files for ⟨2,8,8⟩, ⟨2,19,20⟩, ⟨9,18,19⟩ and ⟨9,19,24⟩. The ⟨19,20,20⟩ input comes from [Yubin Kim](https://github.com/ybkim95/world1-math-records-2026/tree/0f484535c52c639a727c41d66408d54c3058c300/01_fast_matmul/schemes). The ⟨19,22,22⟩ and ⟨19,22,23⟩ files come from [Greg Sidebottom](https://github.com/gsidebottom/mat_mul/blob/a39a5b6cb900de9a6f461277a1b99b5418b37bcd/oblique/INDEX.md).
* Other block files come from [Alexandre Sedoglavic's collection](https://fmm.univ-lille.fr/) and [matmulcatalog](https://github.com/solven-eu/matmulcatalog) (Benoit Chatain Lacelle and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for their own data). The 48-product ⟨4,4,4⟩ input is due to Jean-Guillaume Dumas, Clément Pernet and Alexandre Sedoglavic. See the [original licences and notices](construction/coordinates/notices/).
* [Wayde Lyle](https://github.com/waydelyle/fmm-49-tensor-records-and-obstructions/blob/13dc82f37386299fbb5157e73528dca8877eb3e3/certificates/global_49/5x7x14_m346_ZT.json.gz) also published a 346-product scheme for ⟨5,7,14⟩. The coefficients in this release are obtained by restricting ⟨6,7,15⟩ as recorded in the [projection plans](construction/coordinates/cuts/plans.json).

## Two grid variants

Bartosz Paprzycki supplied the [practical 3×4×9 and XOR 3×8×20 schemes](construction/grid_variants/README.md), geometric parameters, block plans and coefficients for the 38 products. The [input list](construction/grid_variants/inputs.csv) pins the exact files and hashes. The 3×4×9 construction uses the [80-product grid](GRID.md) and a specialization of the [polynomial family](construction/grid_variants/geometry/family.json). The XOR construction uses the [Latin cube](construction/quotients/README.md#the-latin-cube). The 3×7×16 component comes from the [cyclic construction](CYCLIC.md). The existing text inputs retain their original source notices below.

The following files come from Andrew Perminov's FastMatrixMultiplication collection under its [MIT licence](construction/seeds/Perminov-LICENSE.txt). The collection hosts contributions by multiple authors.

* [2×3×5, 25 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/fc12bd2757a0b997804e3c03f2ca405115c5c188/schemes/results/naive_addition_reduced_ZT/2x3x5_m25_c106_ZT.json)
* [4×6×7, 123 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/fc12bd2757a0b997804e3c03f2ca405115c5c188/schemes/results/naive_addition_reduced_ZT/4x6x7_m123_c1562_ZT.json)
* [3×4×8, 72 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/dcb01b29ebd4f0c7bbf77005dd2ff9579f5f124f/schemes/results/Q/3x4x8_m72_Q.json)
* [3×8×12, 214 products, by avivorly](https://github.com/dronperminov/FastMatrixMultiplication/blob/9ba3be6133e66af6b6525135516a3768f25a1938/schemes/known/avivorly/3x8x12_m214_Q.json)

The construction code reads these files, permutes factors, assembles blocks and distributes scalar factors among U, V and W. [Earlier sums](construction/quotients/results.csv) retain their original inputs and coefficients.

## Projections by edge partitions

The [eight-point and nine-point grids](construction/edge_groups/README.md) build on the [symmetric projection](construction/quotients/research/symmetric.py). The [input notes and licence](construction/edge_groups/inputs/README.md) identify the exact 2×8×14 scheme from avivorly and the 3×4×9 variant used to reconstruct the coefficients. [File digests and formulas](construction/edge_groups/results.csv) accompany the five schemes.

## Base scheme and comparison

The sign matrices, parameter locations and triangle and pair rules for ⟨4,4,6⟩ are in [check_446.py](construction/check_446.py). The 96 block weights are given there in factored form. The 72-product coefficient file is obtained by specializing the reconstructed family at t = 1. Its factors have 366, 411 and 352 nonzeros respectively.

The comparison uses [Alexandre Sedoglavic's Lille catalogue](https://fmm.univ-lille.fr/) and the [pinned table](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) dated 16 December 2026. Its entries are indexed by sorted triples. A competing bound published elsewhere, or a later update to the table, would not affect the coefficient identities.

- A. V. Smirnov, [Bilinear Algorithm ⟨4,4,6;73⟩ for Matrix Multiplication](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication), January 2023.
- M. Kauers and J. Moosbauer, [Some New Non-Commutative Matrix Multiplication Algorithms of Size (n,m,6)](https://arxiv.org/abs/2306.00882), 2023, p. 3.
- J.-G. Dumas, C. Pernet and A. Sedoglavic, [A non-commutative algorithm for multiplying 4×4 matrices using 48 non-complex multiplications](https://arxiv.org/abs/2506.13242), 2025. The split into 32 terms of matrix ranks (1,1,1) and 16 of ranks (2,2,2) motivated the split here into 48 and 24.
- X. Li, Y. Bao and L. Zhang, [On the local dimensions of solutions of Brent equations](https://doi.org/10.1016/j.laa.2024.12.011), for background on the Jacobian and group actions.

## Comparison snapshots

The public catalogue lists the coefficients and product counts in this repository. Historical reference data and [patch instructions](construction/comparisons/patches.md) are kept separately in [construction/comparisons](construction/comparisons) for reproducibility. The archived tables join to their respective releases by the format column. The archived catalogue snapshot corresponds to the [703-format CSV](https://github.com/compxed/fmm-4x4x6/blob/b2cdf44609aa7ab0c4bf890851b5366c057e951d/catalogue/results.csv).

The [Lille index](https://fmm.univ-lille.fr/) read on 29 December 2026 had SHA-256 `9cfa357e2d950285c24540e8dce6f9f1b325156af1280ed7a41f3691dc4e297b`. The digest used to reproduce the archived patches is pinned separately.

MMC comparison data are from [matmulcatalog (Benoit Chatain Lacelle and contributors)](https://github.com/solven-eu/matmulcatalog), [CC BY 4.0](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/LICENSE-DATA). In the [pinned catalogue files](https://github.com/solven-eu/matmulcatalog/tree/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog) we selected verified noncommutative, non-border schemes with Q or Z in `fields` and took the lowest product count per format. The archived comparison uses these filtered minima.

The [index](matmulcatalog-index.json) cites the first public coefficient files as evidence of the publication date. The index declares [CC BY 4.0](LICENSE) for the coefficient data. The original code uses [MIT](LICENSE-CODE). See the [scope and attribution notice](NOTICE.md). The third-party licences and notices below continue to apply to the corresponding material.

## Derived schemes

The [58 constructions](construction/derived/README.md) use the [703-format release](https://github.com/compxed/fmm-4x4x6/tree/b2cdf44609aa7ab0c4bf890851b5366c057e951d), published component schemes and the symmetries of the matrix multiplication tensor. The [component list](construction/derived/components.csv) separates coefficient files, block plans and references for product counts. It gives the role and multiplicity of each component. A reference for a cost does not identify a unique decomposition.

- The 72-product ⟨3,4,8⟩ [input](construction/quotients/inputs/3x4x8_72.txt.gz) is described under [grid quotients and restrictions](#grid-quotients-and-restrictions). The separate [75-product scheme](construction/seeds/3x4x8_75_ZT.txt) supplies the groups of equal outputs. The two versions have different roles.
- [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/dcb01b29ebd4f0c7bbf77005dd2ff9579f5f124f) collects work by Andrew Perminov and other authors. The component links point to the source files or the table of costs. Attribution for each scheme follows its original source.
- The rectangular component ⟨9,16,18⟩ uses [Aviv Orly's 1,501-product scheme](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r15/9x16x18-r1501.json). The 48-product ⟨4,4,4⟩ scheme is by Dumas, Pernet and Sedoglavic, via [MatMulCatalog](https://github.com/solven-eu/matmulcatalog_schemes/tree/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section4).
- [Srikanth Putumbaka's recombination plans](https://github.com/sriputumbaka/fmm-verified-table/tree/33570900be70047c40d3f1465e9032f111c2fa8f/submissions) supply ⟨8,12,15⟩ and ⟨9,11,13⟩ from the first submission of 29 December, ⟨10,13,16⟩ from the third, and ⟨6,14,14⟩ and ⟨9,13,13⟩ from the fifth. The linked plans credit the underlying schemes. Replacing an inner scheme by another of the same size and cost can change the coefficients.

See also the [input licences and notices](construction/seeds), including the [MMC notice](construction/seeds/MMC-NOTICE.txt). The date in the index identifies publication of these coefficient files and makes no priority claim for the component schemes.

## Grid quotients and restrictions

The [154 results](construction/quotients/results.csv) use the [606-format release](https://github.com/compxed/fmm-4x4x6/tree/9d60757dd4a55c0b4b15505dc378fc6de74e6bf5) and the [comparison snapshots](#comparison-snapshots) above. The [composition plan](construction/quotients/plan.json) records input paths relative to this repository and the SHA-256 of each uncompressed input. Sources for earlier inputs are listed below. All sums use exact coefficients after reorienting or restricting the factors.

* The [updated MMC catalogue](https://github.com/solven-eu/matmulcatalog/tree/70ffd8ecee39aff01c758bf8825612f4cbc8b0b9/docs/catalog) uses the same main data as the pinned comparison. [Changes since 89514bc](https://github.com/solven-eu/matmulcatalog/compare/89514bcbd31d706e2e5df185ba8dbf8b131cb302...70ffd8ecee39aff01c758bf8825612f4cbc8b0b9) affect a reference file. The [additional minima](construction/quotients/research/external.json) include Q, Z and ZT entries from [perminov-catalog.json and perminov-serendipitous-catalog.json](https://github.com/solven-eu/matmulcatalog/tree/70ffd8ecee39aff01c758bf8825612f4cbc8b0b9/references/catalogs), Benoit Chatain Lacelle and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* Additional comparisons include [counts](construction/quotients/research/changelog.json) from [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/CHANGELOG.md) and [680 minima](construction/quotients/research/putum.json) for dimensions 2 through 16 from [Srikanth Putumbaka’s fmm-verified-table](https://github.com/sriputumbaka/fmm-verified-table/tree/c9990631dd191331ed487fe7aa3187f3f5719a34). These data aggregate multiple authors’ work and are used to screen candidates. The comparison does not imply that every external entry was independently verified.
* The [72 products for ⟨3,4,8⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Q/3x4x8_m72_Q.json) coincide term by term up to scaling with a restriction of the ⟨3,4,9⟩ grid. The [saved coefficients](construction/quotients/research/prior348.json) are used for that comparison. The [regenerated input](construction/quotients/inputs/3x4x8_72.txt.gz) is also used in sums. The baseline includes 72. See the [MIT notice](construction/seeds/Perminov-LICENSE.txt).
* Two more exact schemes from that collection improve earlier entries in this repository. We checked all 396,900 equations for [⟨3,14,15⟩ with 462 products](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Z/3x14x15_m462_Z.json) and 589,824 for [⟨6,8,16⟩ with 504](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Q/6x8x16_m504_Q.json). The [historical snapshot](construction/comparisons/catalogue.csv) records their provenance. These entries are outside the 154 results.
* [AlphaTensor’s 38 products for ⟨3,4,4⟩](https://github.com/dronperminov/FastMatrixMultiplication/blob/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes/known/alpha_tensor/3x4x4_m38_Z.json) supply the U and W factors for ⟨3,8,22⟩. The [row-major copy](construction/quotients/inputs/3x4x4_38.txt) matches the [earlier conversion](construction/blocks/subspace_sources.csv). [AlphaTensor data](https://github.com/google-deepmind/alphatensor#license-and-disclaimer) © 2022 DeepMind Technologies Limited, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* Aviv Orly’s [⟨3,5,18⟩ with 200](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/3x5x18-r200.json) and [⟨8,18,19⟩ with 1,621](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r15/8x18x19-r1621.json) are distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The generator expands their sparse rows and embeds them in block sums.
* [gsidebottom/mat_mul, ⟨19,20,21⟩ with 4,128](https://github.com/gsidebottom/mat_mul/blob/a39a5b6cb900de9a6f461277a1b99b5418b37bcd/oblique/19x20x21_4128_rational/19x20x21_m4128_Q.json.gz), [Apache 2.0](construction/seeds/Sidebottom-LICENSE.txt). Its metadata identifies [LITA’s square ⟨21,21,21⟩](https://github.com/khoruzhii/lita/tree/472a79f) and oblique deletions. The generator expands index/value pairs and uses column-major W. The resulting block contributes 4,128 products to ⟨19,21,28⟩.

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
* [Three earlier counts in FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/commit/91f7a3312282ef0bb24837ebad02420166f21bb6) are documented in the [archived reference data](construction/comparisons/catalogue.csv).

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

The archived sources for [node grids](NODE_GRIDS.md) include [Lille](https://fmm.univ-lille.fr/4x5x25.html), [MMC](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog/d25.json) and [Aviv Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18).

## Four block sums

The [four counts](catalogue/block_sums.csv) already appear in the `before` column of the [190-format comparison](https://github.com/compxed/fmm-4x4x6/blob/241ad0a2dfcf6585c78b1e6fa1a383149b2c1b0b/construction/comparisons/grouped_reference.csv). They improve the two catalogue snapshots above. The [generator](construction/block_sums.py) gives explicit coefficients for each sum. It reuses the [240-product](schemes/3x7x16_240.txt) and [552-product](schemes/3x11x24_552.txt) cyclic schemes and the [40-product input](construction/seeds/3x3x6_40.txt) from the FastMatrixMultiplication collection.

* [Aviv Orly, matmul-explicit-schemes, r18](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r18/3x9x10-r200.json) gives 200 products for ⟨3,9,10⟩, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [local copy](construction/seeds/3x9x10_200.txt) expands the sparse coefficients. For ⟨3,10,9⟩ the generator transforms each triple (U, V, W) into (W, Vᵀ, U) before appending 16 columns. The 200-product scheme is an auxiliary input to the 549- and 1134-product sums.
* [AlphaTensor via matmulcatalog, Benoit Chatain Lacelle and contributors](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section4/3x3x4-r29-alphatensor_Z-a5da05f.json) supplies the [29-product input](construction/seeds/3x3x4_29.txt) for ⟨3,3,4⟩. The [AlphaTensor data](https://github.com/google-deepmind/alphatensor#license-and-disclaimer) are © 2022 DeepMind Technologies Limited, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [MMC notice](construction/seeds/MMC-NOTICE.txt) and the [AlphaTensor paper](https://doi.org/10.1038/s41586-022-05172-4).

Both TXT files store W in row-major order. The original JSON files store W in column-major order. The [input manifest](construction/seeds/block_sums_sources.csv) records the source links and SHA-256 hashes before and after conversion.

## Grouped products

The [36 archived comparisons](construction/comparisons/grouped.csv) start from the [154-format release](https://github.com/compxed/fmm-4x4x6/tree/1ce33e0f60624e3b8111c04b0cba498095faa308), the Lille and MMC snapshots above and the additional sources in [Grid comparisons](#grid-comparisons). The [archived table](construction/comparisons/grouped_reference.csv) records the inputs to [grouped_counts.py](construction/grouped_counts.py). The column `previous_extra` includes observations outside the two catalogues. The column `compxed` contains the preceding release through dimension 32. The last two source columns cover the FastMatrixMultiplication and Aviv Orly collections. Values can overlap. The script starts from the lowest available count and repeats sums, tensor products, permutations and restrictions until no count decreases. This lowers six reference counts below the filtered MMC values. The comparison concerns upper bounds over ℚ and does not establish priority.

The [source manifest](construction/seeds/grouped_sources.csv) gives a URL and local SHA-256 for each of the 37 input and comparison files. This includes previously available inputs, one of our published schemes and 24 additional files. We expanded sparse input rows where necessary and store U, V and W in row-major order in TXT. The [generator](construction/grouped.py) permutes axes and combines these coefficients using the [grouped construction](GROUPED.md).

* The ternary 75-product variant for ⟨3,4,8⟩ is from the [FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/blob/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes/results/serendipitous_base/3x4x8_m75_f414ce116a1ae0b95abc65307547c2e3709b7f81_ZT.json). The method uses proportional factors as in [Perminov's serendipitous product](https://arxiv.org/abs/2606.02480). See the [MIT notice](construction/seeds/Perminov-LICENSE.txt).
* The 73-product scheme is credited to [Kauers and Wood](https://arxiv.org/abs/2510.19787). We use [the ternary version in MMC](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section8/3x4x8-r73-perminov_ZT-3335071.json) in ⟨8,16,23⟩. The [Lille version](https://fmm.univ-lille.fr/3x4x8.html) is included separately for the comparison. The other inner schemes include results of AlphaTensor, AlphaEvolve, Kauers and Moosbauer, Kauers and Wood, and other authors. [MMC notice](construction/seeds/MMC-NOTICE.txt).
* [Aviv Orly](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f) supplies the ⟨2,6,8⟩, ⟨2,6,9⟩, ⟨2,7,7⟩, ⟨2,7,8⟩ and ⟨2,7,9⟩ inputs. See [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Haotian He](https://github.com/heht24-cyber/fmm-oblique-records/tree/8822c8e8dcb56e1a53a3cdc243ba14bba4d840bd) supplies ⟨16,16,17⟩ and ⟨20,21,21⟩. [Yubin Kim](https://github.com/ybkim95/world1-math-records-2026/tree/0f484535c52c639a727c41d66408d54c3058c300) supplies ⟨19,20,20⟩. See the [He MIT notice](construction/seeds/He-LICENSE.txt) and [Kim MIT notice](construction/seeds/Kim-LICENSE.txt).

## Shortened blocks

The [comparison file](construction/comparisons/shortened.csv) starts from the [136-format release](https://github.com/compxed/fmm-4x4x6/tree/a275ea506180f52ed01badd5bd4354420a3bb2f1), the Lille and MMC snapshots and the external sources in [Grid comparisons](#grid-comparisons). We recomputed the lowest counts reachable by permutations, single-axis sums, restrictions and tensor products through dimension 32. The **Before** column gives the counts before adding the shortened blocks. Three equal our previous 3200. For ⟨11,18,27⟩ we used 738 + 2394 = 3132, for ⟨12,18,26⟩ we used 315 + 2880 = 3195 and for ⟨14,14,31⟩ we restricted a 7 × 496 product for ⟨14,14,32⟩. All other comparison values in that column match the filtered MMC counts. These figures do not establish priority or optimality.

The [plan](construction/shortened_plan.json) identifies the inputs to each [shortened block construction](SHORTENED.md). The [manifest](construction/seeds/shortened_sources.csv) records the six additional inputs, their upstream URLs and SHA-256 digests of the local text files. The conversion expands sparse rows when needed, transposes the storage order of W and stores exact rational coefficients for all three factors.

* The 36-product ⟨3,3,5⟩ scheme is from AlphaTensor via [matmulcatalog_schemes, Benoit Chatain Lacelle and contributors](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section5/3x3x5-r36-alphatensor_Z-3895b40.json). See the [MMC notice](construction/seeds/MMC-NOTICE.txt).
* The 39-product ⟨2,4,6⟩, 65-product ⟨2,6,7⟩ and 75-product ⟨3,4,8⟩ files come from the [FastMatrixMultiplication collection](https://github.com/dronperminov/FastMatrixMultiplication/tree/8e63d7055ba069f383fd67d16b3e4ac46bfc4828). See the [MIT notice](construction/seeds/Perminov-LICENSE.txt). The last one supplies the groups of size 2 and 3 in [MMC’s ⟨8,9,24⟩ construction](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/derived/section24/8x9x24-r1050-derived-8151178.json), using the serendipitous product method described in [Perminov, 2026](https://arxiv.org/abs/2606.02480).
* Aviv Orly’s [⟨2,8,9⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x8x9-r108.json) and [⟨2,9,10⟩](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12/2x9x10-r134.json) are from *matmul-explicit-schemes*, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The generator uses these after permutations and zero padding in the auxiliary sums for ⟨8,9,26⟩ and ⟨2,9,26⟩ respectively.
* The 2 × 2 inner blocks use the seven products of V. Strassen, *Gaussian elimination is not optimal*, Numerische Mathematik 13 (1969), 354–356.

## Grid comparisons

References for ⟨3,4,9⟩ include [Lille](https://fmm.univ-lille.fr/3x4x9.html), [MMC](https://github.com/solven-eu/matmulcatalog/blob/89514bcbd31d706e2e5df185ba8dbf8b131cb302/docs/catalog/d09.json) and Perminov’s papers [2511.20317](https://arxiv.org/abs/2511.20317) and [2603.02398](https://arxiv.org/abs/2603.02398). The grid construction was inspired by the layout of [Smirnov's 104-product scheme for ⟨4,4,9⟩](https://fmm.univ-lille.fr/4x4x9.html). Our [previous release](https://github.com/compxed/fmm-4x4x6/tree/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2) and the [FastMatrixMultiplication table](https://github.com/dronperminov/FastMatrixMultiplication/blob/bb85115ce90fbe1c11597a5a035ff69c70957aab/docs/ranks.md#L147) give 82. The [updated scheme](GRID.md) gives 80.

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

The [archived calculation](https://github.com/compxed/fmm-4x4x6/blob/29d1a23cdecb9449cf3bf195758393d903478c7c/SOURCES.md#explicit-comparisons) records the inputs and commands used during the search.

## Interpolation schemes

The [earlier release](https://github.com/compxed/fmm-4x4x6/tree/a5a114fffe1da04ad22b81cd571095a23bf9050e) contained 15 interpolation schemes and restrictions. Three were replaced by sums with 381, 397 and 548 products. The [12 remaining schemes](HISTORY.md#interpolation) retain their original files and [publication commit](https://github.com/compxed/fmm-4x4x6/commit/eb74a9eac0029d9fd395c8821b28e8983b54ef50). Later reductions gave 546 products for ⟨3,8,31⟩ and 564 for ⟨3,8,32⟩, leaving [11 interpolation entries](catalogue/by_method.md#interpolation) in the current index. The [derivation](INTERPOLATION.md) explains the identity, the coefficient convention and the column restrictions.
