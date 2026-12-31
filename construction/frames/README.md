# Output directions and trilinear aggregation

Bartosz Paprzycki · [Schemes](results.csv) · [Coefficient measures](coefficients.csv) · [Sources](SOURCES.md) · [MMC index](matmulcatalog-index.json)

Every row in [results.csv](results.csv) links a format to complete dense JSON, text and Maple coefficients through paths relative to the repository root. The product order is always A followed by B. The counts give upper bounds. The catalogue makes no claim of optimality or priority.

## Matching output directions

Normalize the first nonzero coordinate of each output factor to one. Within a group of terms sharing this direction, collect the weighted outer products of their two input forms. The rank of this matrix sets the inner dimension of a smaller multiplication. A useful outer scheme can have many terms yet only a few output directions.

For [⟨19,25,28⟩ in 7,375 products](../../schemes/frames/19x25x28_m7375_Q.json.gz), orient the tensor as ⟨28,19,25⟩ and split the middle dimension as 4 + 3 + 3 + 3 + 3 + 3. Start with a ⟨2,4,3⟩ template. In each remaining piece keep coordinates 0, 3 and 5 of the middle mode of a ⟨2,7,3⟩ template. Changes of basis in dimensions 2 and 3 align the outputs on 16 common lines. The inverse transposes on the inputs preserve the tensor. Grouping by line gives

$$
9\cdot441 + 4\cdot494 + 2\cdot590 + 250 = 7375.
$$

The four block formats are ⟨6,8,14⟩, ⟨6,9,14⟩, ⟨7,9,14⟩ and ⟨3,8,14⟩. The [matched plans](matched/plans.json) store the transformations and subproblems, including intermediate blocks. Intermediate nodes are only ingredients unless listed in results.csv.

For the [grid plans](grid/plans.json.gz), rectangular projections use matrices satisfying $XY^\mathsf{T}=I$. After expanding the groups, a linear relation among pairs of factors lets us absorb one product into the remaining third factors. The [sum plans](sums/plans.json) place blocks by permutation and offset. For ⟨8,21,23⟩ the [two eliminations](sums/reduction.json) give 2,303 products.

## Even aggregation and restrictions

For side $n=2d$ the [generator](pan/pan.py) uses a weighted set of $d$ ordinary vertices of weight 1 and one extra vertex of weight $2-d$. Cyclic triple terms provide the trace tensor after edge and vertex corrections. The even squares included here have

$$
R(n)=(n^3+17n)/3+3n^2+4
$$

products. Restricting one axis by two coordinates gives $R(n)-8n-2$ for the listed single cuts. For a double cut, replace conditions on internal edges of the removed vertices by triangle conditions through a common anchor. The listed double cuts give $R(n)-2(8n+2)-9$. These counts describe the files in this release. For example, ⟨20,22,22⟩ uses $5130-178=4952$ products and ⟨22,26,26⟩ uses $8038-420-9=7609$. See [restrictions](pan/many.py), [local reductions](pan/bridge.py) and [block sums](pan/sums.csv).

## Coefficient measures

ZT uses only 0 and ±1. Z allows other integers. Q requires the denominators in the file to be invertible. For instance, [⟨13,14,17⟩](../../schemes/frames/13x14x17_m1906_Z.json.gz) has 1,906 products, with just 152 coefficients of magnitude 2 and all others in {0, ±1}. Some rational schemes have large common denominators.

For ⟨a,b,c⟩ with r products, direct additions equal the total number of nonzero coefficients minus $2r+ac$. This counts additions or subtractions when evaluating each input form and output separately. It excludes scalar multiplications and reuse of partial sums. These measures give no runtime or floating-point accuracy guarantee.

## Reproduction

Run from the repository root. Each reconstruction writes uncompressed MMC JSON to standard output and checks its SHA-256 against the release manifest. The grid and matched scripts use Python's standard library. The aggregation script also needs NumPy and SymPy.

~~~sh
python3 construction/frames/grid/rebuild.py 5x11x16 > grid.json
python3 construction/frames/matched/rebuild.py 19x25x28 > matched.json
python3 construction/frames/pan/rebuild.py 22 1 > single.json
python3 construction/frames/pan/rebuild.py 26 2 > double.json
~~~

## Verification

The [independent checker](verify.py) needs Python 3, GNU C++17 and GMP development headers. It reads the stored JSON, checks both hashes and calls [exact.cpp](exact.cpp) without importing any generator. Each term is converted to primitive integer factors and a rational weight. After clearing the weights' denominators it evaluates every Brent equation in slices, choosing the integer width by a bound on the absolute sum. Large cases use GMP. The JSON arrays u and v use row-major order and w uses column-major order.

~~~sh
python3 construction/frames/verify.py 13x14x17 19x25x28 20x22x22
python3 construction/frames/verify.py --all
~~~

For all three encodings use the [repository verifier](../../verify.py) with the flag **--frames**. Use **--frames-mmc** to select only the JSON files. Full verification of large rational schemes can take substantial time.
