# Inputs, methods and licences

Bartosz Paprzycki constructed the schemes here by changing bases, restricting coordinates, aligning output lines, factoring the resulting groups, eliminating dependent products and assembling block sums. The [data licence](../../LICENSE), [code licence](../../LICENSE-CODE) and [repository notice](../../NOTICE.md) apply to the original contributions. Third-party inputs retain their own attribution and terms.

## Construction records

* [Grid inputs](grid/inputs.csv) identify each outer and inner tensor, its orientation and the source of the coefficients. [Plans](grid/plans.json.gz) include inputs, layer maps and elimination steps.
* [Matched bases](matched/bases.json) give the product counts, decoded SHA-256 digests and sources. [Templates](matched/templates.json) and [plans](matched/plans.json) give the projections and changes of basis. The four single-cut bases come from the local aggregation generator.
* [Block placements](sums/plans.json) refer to [primary blocks](sums/blocks.csv) and [auxiliary inputs](sums/auxiliary.csv). The [reduction](sums/reduction.json) records the pivots for ⟨8,21,23⟩.
* [Aggregation sums](pan/sums.csv) use the local generators, [partners](pan/partners.csv) and [small blocks](pan/small.csv). Permutations of a tensor's dimensions are allowed. The source digests for normalized blocks refer to the indicated local representation.
* Earlier work in this repository is pinned at [b737de4](https://github.com/compxed/fmm-4x4x6/tree/b737de4bb372f74c121c99edc162b3a1073f8aa5). See its [source records](https://github.com/compxed/fmm-4x4x6/blob/b737de4bb372f74c121c99edc162b3a1073f8aa5/SOURCES.md) for the individual earlier contributions and credits.

## Trilinear aggregation

The generator starts from V. Pan's trilinear aggregation ([1978](https://doi.org/10.1109/SFCS.1978.34), [1982](https://doi.org/10.1016/0898-1221(82)90037-2)). See also O. Schwartz and E. Zwecher, [Appendix B](https://arxiv.org/abs/2508.01748).

Kirill Khoruzhii, Luzian Serafin, Patrick Gelß and Sebastian Pokutta, [Local Improvements to Trilinear Aggregation](https://github.com/khoruzhii/lita/tree/1486ce42b393f689f509ecd79717f8bc98a9d57b), provided the public cost targets and the description of pair dependencies. The restrictions draw on the public mathematical descriptions of [axis cuts](https://github.com/Zer0codestuff/fast-matrix-multiplication/blob/668e19660c98a24996abd5e659a9b0e91c5dcc06/primary.md) and a [five-term to four-term identity](https://github.com/Zer0codestuff/fast-matrix-multiplication/blob/668e19660c98a24996abd5e659a9b0e91c5dcc06/astra-research/branches/astra-C/C-FMM-17-symbolic-boundary-bridge.md). The aggregation and restriction programs were developed independently, without using code or coefficient files from either project. Equality of product counts does not establish equivalence of decompositions.

## Coefficient sources

* Srikanth Putumbaka, [verified table of matrix multiplication rank upper bounds](https://github.com/sriputumbaka/fmm-verified-table). [CC BY 4.0](notices/put/LICENSE-DATA), [inputs](notices/put/used.csv) and [third-party notices](notices/put/THIRD-PARTY-NOTICES.md).
* Aviv Orly, [Explicit bilinear matrix multiplication schemes](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f), [CC BY 4.0](notices/orly-LICENSE.txt). See the [notice](notices/orly-NOTICE.txt), [source blocks](sums/orly.csv), [provenance](notices/orly-provenance.csv) and version-specific notices in [notices](notices/) and [notices/put/licenses/avivorly](notices/put/licenses/avivorly/).
* Benoit Chatain Lacelle and the matmulcatalog contributors, [Matrix Multiplication Catalog data](https://github.com/solven-eu/matmulcatalog_schemes/tree/6871f49fe203bc474c29032c2a3ddc8230b71445). [Notice](notices/MMC-NOTICE.txt) and [licence](notices/put/licenses/matmulcatalog_schemes-LICENSE.txt). Source records identify the original schemes where applicable.
* Andrew Perminov, [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication), [MIT](notices/Perminov-LICENSE.txt). The collection includes contributions by multiple authors. The ⟨4,5,12⟩ input is from Alexandre Sedoglavic's [collection](https://fmm.univ-lille.fr/4x5x12.html).
* Further upstream credits include Greg Sidebottom, [mat_mul](https://github.com/gsidebottom/mat_mul), [licence](notices/Sidebottom-LICENSE.txt) and [Apache 2.0](notices/sidebottom-Apache-2.0.txt), Haotian He, [MIT](notices/he-MIT.txt), and the [Cloudroom licence](notices/cloudroom-LICENSE.txt). These notices preserve the provenance of the component collections.
