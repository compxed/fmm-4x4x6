# Boundary geometry

[Results](results.csv) · [Coefficients and additions](coefficients.csv) · [Family bounds](PROOF.md) · [Grid directions](DIRECTIONS.md) · [MMC index](matmulcatalog-index.json) · [Verification](../../VERIFICATION.md#boundary-geometry)

A boundary is the short layer left when a dimension is split into equal blocks. For example, split the last dimension of $\langle27,24,7\rangle$ into $3+3+1$. The last column needs fewer coordinates than either complete layer. Its contribution can be shared across several copies of a smaller product.

## How 84 terms disappear

Use the [40-product scheme](../seeds/3x3x6_40.txt) in the order $\langle3,6,3\rangle$. Of its 40 terms, 16 use only the two complete layers and 24 also use the last column. They call the smaller algorithms $\langle9,4,2\rangle$ and $\langle9,4,3\rangle$ respectively.

$$
16\cdot58+24\cdot80=2848.
$$

On the last column, the 24 outer pairs of left input and output factors have six independent relations. Within the 80-product block, deleting the designated column leaves 14 relations. Tensoring the two spaces of relations gives $6\cdot14=84$ independent eliminations. The resulting [scheme for $\langle7,24,27\rangle$](../../schemes/boundary_geometry/7x24x27_m2764_Q.json.gz) uses **2,764 products**. [The proof](PROOF.md#one-short-axis) explains when the two dimensions multiply.

## Choosing the column

For the [denominator-six version of $\langle3,4,9\rangle$](../../schemes/variants/3x4x9_m80_Q.json.gz), a short list of directions suffices. Read off the row spaces of the rank-one output matrices. The 16 directions that occur three times form a $4\times4$ grid. Each gives six relations, the maximum for this projection of this particular scheme. [The classification](DIRECTIONS.md) also covers the other rational directions and the order $\langle4,3,9\rangle$.

For $\langle9,24,25\rangle$, six outer relations combine with six inner ones to remove 36 products from 3,072. Six further terms vanish when their third factors are updated, leaving [3,030 products](../../schemes/boundary_geometry/9x24x25_m3030_Q.json.gz).

## Reading the files

* [Families](families.csv) lists the layer sizes and the grouped upper bound for each example. [The formula](PROOF.md#grouping-projected-terms) works for arbitrary numbers of full layers. [Boundary corrections](boundary.csv) records the cases covered by the stronger formulas.
* [Reductions](reductions.csv) gives the oriented shape, outer scheme and costs. Subtract `pair_pivots` and `vanished` from `before_expansion` to recover `products`. The latter subtraction includes zero factors found during expansion and after elimination.
* [Coefficient statistics](coefficients.csv) counts direct additions as $\operatorname{nnz}(U,V,W)-2r-ac$ for $\langle a,b,c\rangle$ with $r$ products. It excludes constant scalings and reuse of partial sums.
* [Earlier selections](earlier.csv) remain available. The [catalogue](../../catalogue/README.md) lists the other coefficient class where available and [fractional alternatives](alternatives.csv) with useful denominator tradeoffs.
* [Recipes](recipes.json.gz) contains all outer and inner factors as sparse triples of zero-based indices and coefficients. Each plan specifies three lists of dual maps, optional permutations, the ordered eliminations and a SHA-256 digest of the dense JSON before compression. [Rebuild](rebuild.py) uses the Python standard library. The [root verifier](../../verify.py) checks the resulting files independently.

## Inputs and attribution

The [source list](sources.csv) pins the input files in [Bartosz Paprzycki's collection](https://github.com/compxed/fmm-4x4x6/tree/45599c91824f6dd8b729fb339eac11afa5523200) and gives the hashes of the local encodings. In an outer identifier `name@i`, the three input axes are taken in order $(i,i+2,i+1)$ modulo three. [Inner sources](inner_sources.json) expands the smaller products into files, ordinary products, splits and tensor products. Transformations include changes of axis order, projections, factorisations, block substitution and elimination of dependent pairs.

The text encoding of the 130-product $\langle5,6,6\rangle$ block matches the [grouped input manifest](../blocks/grouped_sources.csv). Its source link points to the [Lille Maple file](https://fmm.univ-lille.fr/5x6x6_tensor.mpl.bz2). For the grid and other blocks see the [grid construction](../../GRID.md), [seed sources](../seeds/grid_sources.csv), [integer layer credits](../integer_layers/INPUTS.md) and [repository sources](../../SOURCES.md). The [licence and attribution notice](../../NOTICE.md) applies.
