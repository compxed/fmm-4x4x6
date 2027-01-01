# Sources for projections and window compositions

Bartosz Paprzycki selected window directions, aligned subproblems, eliminated dependent pairs, combined the blocks and simplified coefficients. The [input manifest](inputs.csv) identifies each leaf by format, product count, repository path and SHA-256 of its uncompressed JSON. The source column points to the original input or describes its construction. The [recipes](recipes.csv) identify the leaves used by each output.

## Window and aggregation inputs

The [rectangular windows](../rectangular_windows/README.md), [square windows](../cyclic_windows/README.md) and other existing inputs come from [Bartosz Paprzycki's coefficient catalogue](https://github.com/compxed/fmm-4x4x6/tree/e9e2bb395b218fa5e729f4697a0f910bf98bbb7a). Their underlying [credits and licence notices](../../SOURCES.md) continue to apply. Where necessary the coefficients were converted to dense rows, axes were permuted and the output was stored in column order.

The 5,130-product ⟨22,22,22⟩ and 4,952-product ⟨20,22,22⟩ blocks use the [even aggregation generator](../frames/README.md#even-aggregation-and-restrictions). The separate 5,415-product [⟨22,22,23⟩ block](inputs/22x22x23_m5415.json.gz) uses Paprzycki's own odd-order aggregation and two restrictions. The mathematical starting point is V. Ya. Pan's trilinear aggregation, [1978](https://doi.org/10.1109/SFCS.1978.34) and [1982](https://doi.org/10.1016/0898-1221(82)90037-2). All three compositions with this block are detailed in the [construction notes](README.md#trilinear-aggregation).

## Additional blocks

* Aviv Orly, [Explicit bilinear matrix multiplication schemes](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f), [CC BY 4.0](../frames/notices/orly-LICENSE.txt). See the [selected upstream records](orly-inputs.json), [general notice](../frames/notices/orly-NOTICE.txt) and release notices for [r10](../frames/notices/orly-r10.txt), [r12](../frames/notices/put/licenses/avivorly/NOTICE-r12.txt), [r13](../frames/notices/put/licenses/avivorly/NOTICE-r13.txt), [r14](../frames/notices/orly-r14.txt), [r15](../frames/notices/put/licenses/avivorly/NOTICE-r15.txt), [r16](../frames/notices/orly-r16-NOTICE.txt) and [r18](../frames/notices/orly-r18.txt). These blocks were re-encoded and used in compositions. Some factors were rescaled.
* [FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication/tree/b7f1a2319637d3b8dd982dabd2b7cbf500c71a7f), maintained by Andrew Perminov, supplies the input files for ⟨3,7,14⟩, ⟨6,9,14⟩ and ⟨6,13,16⟩ and two outer schemes. See the [MIT licence](../frames/notices/Perminov-LICENSE.txt) and the original source entries for individual credits.
* Benoit Chatain Lacelle and the [Matrix Multiplication Catalog contributors](https://github.com/solven-eu/matmulcatalog_schemes/tree/8cae3b29c3fb221f7543364699246ed578ed1f02) provided the recipes below. See their [licence](../frames/notices/put/licenses/matmulcatalog_schemes-LICENSE.txt) and [attribution notice](../frames/notices/MMC-NOTICE.txt).
* V. Strassen, *Gaussian elimination is not optimal*, Numerische Mathematik 13 (1969). The [outer masks](masks.json) give seven ordered products for an uneven two-way split of each axis.

## Reconstructed grouped blocks

The [outer block references](outer.json) give the pinned sources and Git blob identifiers. The [input manifest](inputs.csv) links the corresponding MMC recipes.

* For [⟨5,9,18⟩](inputs/5x9x18_m540.json.gz), an AlphaTensor ⟨2,3,3⟩ outer scheme from the MMC collection uses nine blocks of 40 products and six of 30.
* For [⟨6,9,20⟩](inputs/6x9x20_m670.json.gz), grouping equal first factors in a ⟨2,3,10⟩ scheme gives fourteen blocks of 40 products and two of 55.
* For [⟨6,12,21⟩](inputs/6x12x21_m920.json.gz), the ⟨2,4,7⟩ scheme gives 23 groups of 40 products.

Original contributions follow the repository's [data licence](../../LICENSE), [code licence](../../LICENSE-CODE) and [notice](../../NOTICE.md). Third-party contributions retain their original terms and attribution requirements.
