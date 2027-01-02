# Subspace layers

[Results](results.csv) · [MMC index](matmulcatalog-index.json) · [Family proof](PROOF.md) · [Geometry](GEOMETRY.md) · [Verification](../../VERIFICATION.md#subspace-layers)

Split the right input into groups of columns. A full group and a narrower one can use the same list of left input forms. Projecting away a subspace of column directions can make some of those forms unnecessary on the narrow group. Each left form then participates in a smaller matrix product whose width is the number of groups that use it.

## Two narrow groups in ⟨4,15,26⟩

Take the 20 terms of a ⟨2,3,4⟩ scheme. Cover 26 columns with five groups of four and two groups of three. Each narrow group uses 15 of the 20 terms. Choose different sets so only ten terms appear in both. The other ten appear in exactly one.

This leaves ten products of format ⟨2,5,6⟩ and ten of format ⟨2,5,7⟩. Their costs give $10\cdot47+10\cdot55=1020$ products with coefficients $0,\pm1$. The [two-layer formula](PROOF.md#two-short-widths) applies to arbitrary repetitions of both groups.

[MMC JSON](../../schemes/subspaces/4x15x26_m1020_ZT.json.gz) · [TXT](../../schemes/subspaces/4x15x26_1020.txt.gz) · [Maple](../../catalogue/maple/subspaces/4x15x26_rank1020_tensor.mpl.gz)

## Reading the construction

* [Family parameters](families.csv) give the full width `c`, short width `s` and number of active and inactive indices for each certified layer. The suffix after `:` gives the axis order. The suffix after `/` gives the width, with `3a` and `3b` distinguishing the two different choices above.
* [Cost profiles](profiles.csv) give the working orientation, block dimensions `u` and `t`, number `v` of full groups, and multiplicities of the short groups. The final column either counts the products or names the two formats joined along the indicated axis.
* [Recipes](recipes.json.xz) contain the small coefficients, layer supports and assembly instructions. [Reconstruction](rebuild.py) expands them and compares the dense JSON byte for byte. The independent [verifier](../../verify.py) needs only the published coefficient files.
* [Input sources](sources.csv) identify each reused file and its hash. The [source notes](../../SOURCES.md) and [attribution notices](../../NOTICE.md) apply to the component schemes.

## Choosing coefficients

The [statistics](coefficients.csv) include the common denominator, nonzero count and direct addition count before sharing partial sums. The [earlier selections](earlier.csv) remain available. The [additional fractional choices](alternatives.csv) and [integer alternatives](../../catalogue/ring_variants.csv) allow different coefficient rings.

For example, ⟨9,22,27⟩ takes [3,035 products](../../schemes/subspaces/9x22x27_m3035_Q.json.gz) with common denominator 576. Choosing [3,087 products](../../schemes/boundary_geometry/9x22x27_m3087_Q.json.gz) reduces the denominator to 8. The [3,163-product version](../../schemes/integer_layers/9x22x27_m3163_ZT.json.gz) uses only $0,\pm1$.
