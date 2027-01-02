# Unequal blocks and shared column corrections

[Results](results.csv) · [Coefficients and additions](coefficients.csv) · [Family bounds and proof](PROOF.md) · [MMC index](matmulcatalog-index.json) · [Verification](../../VERIFICATION.md#construction-and-reconstruction)

For a block product, group terms that share an output direction and fit the inner dimensions to the active coordinates. For a cyclic window, use a small matrix product to fill two outputs at once. The [recipes](recipes.csv) identify each construction, any pair eliminations and the subsequent simplifications. All coefficient paths are relative to the repository root.

## Unequal blocks

For [⟨20,28,32⟩](../../schemes/dual_blocks/20x28x32_m9456_Q.json.gz), orient the product as ⟨32,28,20⟩. The outer ⟨2,8,4⟩ scheme has 51 terms. Grouping by output direction gives 24 pairs and three single terms. Split 32 into two blocks of 16, 28 into four blocks of 4 and four of 3, and 20 into four blocks of 5. Each pair can use the combined inner width $4+3=7$. The three singles keep widths 4, 4 and 3. This gives

$$
R(20,28,32)\le 24\,R(5,7,16)+2\,R(4,5,16)+R(3,5,16)
\le 24\cdot368+2\cdot224+176=9456.
$$

In a layered product, dual coordinate maps on adjacent factors preserve the contraction. An outer term needs only the coordinates on which both adjacent maps survive. The [layer argument](../integer_layers/PROOF.md) explains how to replace that term by an inner product of the resulting size. Some recipes combine this restriction with grouping. Others are sums along a single axis.

A relation among pairs allows a further exact reduction. For example, if $V_i\otimes W_i=\sum_{j\ne i}c_j V_j\otimes W_j$, replace $U_j$ by $U_j+c_jU_i$ and remove term $i$. For [⟨19,28,32⟩](../../schemes/dual_blocks/19x28x32_m9137_Q.json.gz) seven VW eliminations leave 9,137 terms. The [plans](plans.json.gz) include the parent names, pivots and coefficients. Full UV, VW and WU ranks for the final files rule out another direct elimination of this type at the same coefficients.

## An odd column shared by two outputs

For [⟨3,9,21⟩](../../schemes/dual_blocks/3x9x21_m403_Q.json.gz), ten stages use 38 products each. Four pairs of coordinates share one ⟨3,4,2⟩ product at cost 20. The unpaired coordinate costs one product per row. This gives $380+20+3=403$. The [family table](PROOF.md) lists the full range of $k$ for each formula. The [generator](family.py) uses polynomial frames, which can give different coefficients and denominators from the selected files.

## Choosing coefficients

The [main index](../../matmulcatalog-index.json) selects one scheme per format. The [catalogue](../../catalogue/README.md) retains integer options and [fractional alternatives](alternatives.csv) with a smaller common denominator or different requirements on invertible primes. The [earlier selections](earlier.csv) retain all three file paths and the JSON digests for every replaced entry.

The direct addition count is $\mathrm{nnz}(U,V,W)-2r-ac$ for $\langle a,b,c\rangle$ with $r$ products. It excludes scalar multiplications and reuse of partial sums. The [metrics](coefficients.csv) count additions before and after the recorded operations. These counts do not measure numerical error or running time. In particular the [⟨22,30,30⟩ scheme](../../schemes/dual_blocks/22x30x30_m10520_Q.json.gz) uses a large common denominator, $96\,344\,676\,429\,990\,907\,510\,300\,262\,400$.

## Replaying a simplification

In [plans.json.gz](plans.json.gz), `selected` maps a format to its input identifier and ordered moves. `outputs` records the construction plans, parent reductions and original JSON digests. `inner` records the block library. The identifiers in these records describe the input batch. Use [results.csv](results.csv) for the published file paths.

A `B` move changes a basis and applies the inverse transpose to the adjacent factor. An `F` move changes two terms with proportional factors so their cross terms cancel. The [replay script](replay.py) inverts each operation, verifies the starting digest, then reapplies the operations and requires byte equality with the decompressed published JSON. For ⟨22,28,30⟩ and ⟨22,30,30⟩ this also replaces the first block with the simplified ⟨6,22,30⟩ scheme. Replay covers the simplifications after grouping and elimination. The independent tensor test uses the final coefficients directly.

## Inputs and attribution

The [source manifest](sources.csv) covers the input library of the original search. Rows with a commit give a repository path, URL and SHA-256 digest. The label `FMM2344` refers to intermediate encodings from the repository-based part of an earlier batch. Match their hashes to [prior files](prior_files.csv), then use the identifiers in [prior dependencies](prior_dependencies.csv) to locate the source blocks. Some small products are generated directly. These manifests describe provenance and can include unused inputs.

The 51-term outer scheme comes from the [2×4×8 file](https://github.com/dronperminov/FastMatrixMultiplication/blob/8e63d7055ba069f383fd67d16b3e4ac46bfc4828/schemes/results/ZT/2x4x8_m51_ZT.json) in the collection maintained by Andrew Perminov. See [grouped sources](../seeds/grouped_sources.csv), [frame credits](../frames/SOURCES.md), [cyclic cut inputs](../cyclic_cuts/INPUTS.md), [layer inputs](../integer_layers/INPUTS.md), [project sources](../../SOURCES.md) and [licensing](../../NOTICE.md). Permutations, grouping, changes of basis, eliminations and sums modify the source schemes. The original authors' terms continue to apply to third-party material.
