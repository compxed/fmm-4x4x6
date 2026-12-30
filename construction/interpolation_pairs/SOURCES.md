# Origins of the aligned blocks

[Release notes](README.md) · [Local inputs and SHA-256 digests](inputs.csv) · [Collection credits](../../SOURCES.md) · [Licensing and attribution](../../NOTICE.md)

## Two intermediate products

The original submission used two recombinations credited to **Srikanth Putumbaka** on 29 December 2026. Both are in the [submission](https://github.com/sriputumbaka/fmm-verified-table/tree/33570900be70047c40d3f1465e9032f111c2fa8f/submissions/2026-12-29-putumbaka-recombination). The [plans](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/submissions/2026-12-29-putumbaka-recombination/plans.json) start from twenty terms on a ⟨2,3,4⟩ grid. The [component list](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/submissions/2026-12-29-putumbaka-recombination/components.json) identifies the inner schemes.

| Intermediate | Inner calls, up to permutation | Products | Where used |
|---|---|---:|---|
| ⟨8,11,14⟩ | Four ⟨4,4,6⟩, seven ⟨4,4,4⟩, four ⟨3,4,4⟩, one ⟨2,3,4⟩ | 4 × 72 + 7 × 48 + 4 × 38 + 20 = **796** | [⟨17,23,26⟩](recipes/17x23x26.json), first block, oriented as ⟨11,14,8⟩ |
| ⟨8,12,15⟩ | Two ⟨3,4,8⟩, fifteen ⟨4,4,4⟩, one ⟨3,4,4⟩ | 2 × 72 + 15 × 48 + 38 = **902** | [⟨17,23,27⟩](recipes/17x23x27.json), fifth block, oriented as ⟨12,15,8⟩ |

### Identification of the original inputs

The [rebuild manifest](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/rebuild.csv) marks both as `rebuild-only`. This describes how the table distributes files. For 796, the manifest records an earlier copy of Bartosz Paprzycki's ⟨4,4,6⟩ without a licence at the time, as well as third-party copies. For 902, the flags concern the imported ⟨3,4,4⟩ and ⟨4,4,4⟩ files. The ⟨3,4,8⟩ entry has a separate gap in the recorded source digest.

We checked the two inputs in `interpolacja-pary.zip` (SHA-256 `7a06dcb34c1431361eb7de35a42518cca12f0b5ad8c75404c9a32f5010ca18c1`). In each term we made V and W primitive integer vectors with positive leading entries and moved the remaining scalar to U. Serializing the rows in the [table's format](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/tools/mmlib.py) gave exactly the published SHA-256 digests of the **uncompressed canonical JSON**.

| Input | SHA-256 |
|---|---|
| ⟨8,11,14⟩ | `fae7188d53797da51baa1a31eefbcc2bbd34a9e17c84a37c39db4ef23d75d72e` |
| ⟨8,12,15⟩ | `99375b5b6c44c8b7ee1bc91a62df50e636da009fdaedebf26302d69c16e7934d` |

The optional [source check](origin.py) takes the original submission as its only argument. Run `python3 construction/interpolation_pairs/origin.py /path/to/interpolacja-pary.zip` from the repository root. The archive is unnecessary for reconstructing or checking the published schemes.

### Reconstruction from local seeds

This release omits the two submitted intermediate files. [blocks.py](blocks.py) reconstructs the same costs from local seeds, with new choices of bases and orientations. Its [call list](local_blocks.json) records the order of the two outer terms, the basis choice and the permutation of the three inner dimensions. The indices below start at zero.

* For 796, one flip on terms 0 and 14 keeps their common U factor. After the dual changes of basis, group the pairs (0,14), (4,15), (8,17) and (10,18) along the last axis. Each pair combines widths 4 and 2. This gives 16 calls.
* For 902, two more flips on (15,4) and (10,18) expose two pairs with proportional W factors. Group (4,18) and (14,17) along the middle axis. Each pair combines two widths of 4. This gives 18 calls.

The code checks all 1,517,824 and 2,073,600 coefficient equations of the intermediate blocks before embedding them. The final [⟨17,23,26⟩ scheme](../../schemes/17x23x26_m5704_Q.json.gz) has 532,746 nonzero coefficients and the [⟨17,23,27⟩ scheme](../../schemes/17x23x27_m5909_Q.json.gz) has 643,179. The two independent reconstructions save 3,362 and 20,590 nonzero coefficients respectively relative to the submitted final schemes.

### Sources of the small schemes

* **⟨2,3,4⟩ and ⟨3,4,4⟩.** The [20-product](../coordinates/blocks/seeds/2x3x4_20.txt) and [38-product](../coordinates/blocks/seeds/3x4x4_38.txt) seeds agree entry by entry with the corresponding arrays of [AlphaTensor](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/algorithms/factorizations_r.npz) after converting the output order. Copyright 2022 DeepMind Technologies Limited. The [source README](https://github.com/google-deepmind/alphatensor/blob/1949163da3bef7e3eb268a3ac015fd1c2dbfc767/README.md#license-and-disclaimer) specifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for non-software materials. A. Fawzi et al., [Discovering faster matrix multiplication algorithms with reinforcement learning](https://doi.org/10.1038/s41586-022-05172-4), Nature 610, 47–53 (2022). See also the [full citation](../cyclic_families/notices/Orly-NOTICE.txt).
* **⟨4,4,4⟩.** Jean-Guillaume Dumas, Clément Pernet and Alexandre Sedoglavic, [A non-commutative algorithm for multiplying 4x4 matrices using 48 non-complex multiplications](https://arxiv.org/abs/2506.13242). The [existing seed](../coordinates/blocks/seeds/4x4x4_48.txt) agrees with the [imported file](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/known/section4/4x4x4-r48-dumas_pernet_sedoglavic_2025-929db4e.json) after decoding. The [catalogue](https://github.com/solven-eu/matmulcatalog/blob/master/REFERENCES.md) identifies [Lille](https://fmm.univ-lille.fr/4x4x4.html) as the source. We found no separate licence for that imported file. See the [notice](../coordinates/notices/MMC-NOTICE.txt) of [matmulcatalog (Benoit Chatain Lacelle and contributors)](https://github.com/solven-eu/matmulcatalog).
* **⟨4,4,6⟩.** The [earlier copy](https://github.com/compxed/fmm-4x4x6/blob/a275ea506180f52ed01badd5bd4354420a3bb2f1/schemes/4x4x6_m72_Q.json) matches the digest recorded by Putumbaka. The local build uses Bartosz Paprzycki's [954-nonzero version](../../schemes/variants/4x4x6_m72_Q.json.gz) with denominator 2 under the [current data licence](../../LICENSE).
* **⟨3,4,8⟩.** The [submission notes](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/submissions/2026-12-29-putumbaka-recombination/README.md) explain why the raw file hash was missing. We checked the [file in Andrew Perminov's collection](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Q/3x4x8_m72_Q.json) and the [local restriction](../quotients/inputs/3x4x8_72.txt.gz) of the ⟨3,4,9⟩ grid. Both give the canonical component digest `83ab7fac32fade1a78dbcb58b7cf0c23838d27f737b95c094a98e1ec9cab68b7`. The build uses the local restriction. See [grid quotients and restrictions](../../SOURCES.md#grid-quotients-and-restrictions).

## Other inputs and notices

The [manifest](inputs.csv) lists repository paths, compressed file hashes where applicable, original references and component credits. The recipes specify changes of basis, permutations, cropping, grouping, pair elimination, direct sums and rescalings. Upstream repositories include work by multiple authors.

* [Srikanth Putumbaka, verified table of matrix multiplication rank upper bounds](https://github.com/sriputumbaka/fmm-verified-table/tree/33570900be70047c40d3f1465e9032f111c2fa8f). See the [data licence](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/LICENSE-DATA) (CC BY 4.0), [third-party notices](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/THIRD-PARTY-NOTICES.md) and [component-level manifest](https://github.com/sriputumbaka/fmm-verified-table/blob/33570900be70047c40d3f1465e9032f111c2fa8f/third-party-files.csv).
* [Andrew Perminov, FastMatrixMultiplication](https://github.com/dronperminov/FastMatrixMultiplication) and its [MIT notice](../coordinates/notices/Perminov-LICENSE.txt).
* [Aviv Orly, matmul-explicit-schemes](https://github.com/avivorly/matmul-explicit-schemes), including the [950-product](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r14/6x11x24-r950.json) and [1,155-product](https://github.com/avivorly/matmul-explicit-schemes/blob/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r14/7x11x24-r1155.json) components. See his [licence](../coordinates/notices/LICENSE-Orly.txt) and [attribution notice](../cyclic_families/notices/Orly-NOTICE.txt).
* Earlier local inputs are documented in the [collection's sources](../../SOURCES.md), [seed manifest](../coordinates/blocks/sources.csv) and [notices](../coordinates/notices/).

The collection licences cover the author's own contributions. Third-party material retains its applicable terms.
