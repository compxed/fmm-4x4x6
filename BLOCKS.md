# Linear dependence and block constructions

[Results](catalogue/README.md) · [Input survey](construction/dependencies/survey.csv) · [Elimination certificates](construction/dependencies/eliminations.json) · [Block sum plan](construction/block_sums/plan.json)

## Reducing one tensor decomposition

Write each summand in the matrix product tensor as $U_i\otimes V_i\otimes W_i$. Each factor can be considered a vector by listing its entries. A nonzero rational vector determines a projective point. Clearing its denominators, dividing by the greatest common divisor of its entries, and fixing the first nonzero entry to be positive gives a unique integer representative.

Group the terms with the same projective point in one factor. For example, suppose $U_i=c_i U$ with every $c_i\ne 0$. Within that group the tensor has the form

$$
 U\otimes \left(\sum_i c_i V_i\otimes W_i\right).
$$

If $\sum_i b_i V_i=0$ and $b_j\ne 0$, solve this equation for $V_j$. Substitution eliminates term $j$ and changes only the third factor of each remaining term in the group,

$$
 W_i \gets W_i-\frac{b_i c_j}{b_j c_i} W_j \qquad (i\ne j).
$$

The same argument works for each permutation of the three factors. It preserves the tensor exactly. The bilinear scheme continues to multiply an A-form by a B-form in that order. The proof uses central scalar coefficients and requires no commutativity of the matrix entries.

### Checking the certificates

The elementary updates in [eliminations.json](construction/dependencies/eliminations.json) use one-based product numbers in the input file. Each step names the shared factor H, the dependent factor G, the deleted term j, and multipliers for updating the remaining factor X. If the multiplier of term i is $s_i$, the replay checks $H_i=c_i H_j$ and $G_j=\sum_i s_i c_i G_i$. It then sets $X_i\gets X_i+s_i X_j$ and compares every surviving row with the distributed file.

For ⟨5,28,29⟩ the shared factor is U and the dependent factor is V. Delete term 2444, subtract half of its W from term 246 and add half of it to term 2165. For ⟨7,26,27⟩ add the U of term 2014 to the U of term 1405 and delete term 2014.

Two stages contributed 25 certificates. Four schemes in the first batch lost 42 terms. The 504-file survey began with these four already shortened. Another 21 schemes lost 141 terms. In the first batch the cost for ⟨20,28,32⟩ fell by 37 through 28 eliminations with shared W followed by 9 with shared U. The largest subsequent change was ⟨11,11,23⟩, where the 17 eliminations have shared W and dependent U.

### Scope of the search

The survey uses exact fraction-free elimination for rank tests. For each of the three choices of common projective point it checks both remaining factors separately in every group with at least two members. A single dependence can be visible in several tests. A dependence can also disappear after using another one.

The initial pass performed 286,308 tests on 504 schemes. Of those tests, 147 detected dependence. We tried all six orders of the factor roles and both directions of the product list for the affected schemes. The recorded order uses 0 for U, 1 for V and 2 for W. The final pass on all 586 selected coefficient sets performed 319,000 tests and found zero remaining dependencies of this type. This is a property of the specified decompositions. Other decompositions, basis changes followed by different restrictions, or transformations that first change individual summands may offer further improvements.

~~~sh
python3 construction/dependencies/check.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
~~~

## Propagation through blocks

For a fixed pair of axes, split the third axis into disjoint intervals. Extend all coefficients by zero outside each interval and add the two lists of terms. Splitting the shared dimension accumulates both partial products into the same output. Splitting a free dimension fills disjoint output blocks. The matrix multiplication tensor permits permuting the three axes before embedding the terms. The implementation remaps all input and output coordinates and always evaluates A first.

The comparison uses nondecreasing triples with largest dimension at most 32. For each triple it takes the least cost available from the previous reference and the new coefficients, then repeatedly applies axis splits, Kronecker products and restrictions until no count falls. The direct changes beat the previous reference in 19 cases and match it in two. The 90 further changes are sums, including eight replacements in the original 504. The other 82 are additional formats. Individual plans can use tensor products below their top-level split.

The [plan](construction/block_sums/plan.json) includes the dimensions and cost of every intermediate node. The [generator](construction/block_sums/compose.py) checks hashes of the source coefficients. A product node uses the Kronecker product after the required axis permutation. For a sum node the two children may need different permutations. The special ⟨5,8,10⟩ node uses Strassen with row blocks of lengths 3 and 2. Three products have U or W supported on the second row block and each costs 32. The other four cost 47, for a total of 284. This node follows the [MMC recombination](https://github.com/solven-eu/matmulcatalog_schemes/blob/2bcd58c76315e0d6a55ec136bbdd531a483121e2/schemes/derived/section10/5x8x10-r284-derived-0e0d759.json).

For example, the reduction from 501 to 492 in ⟨3,10,23⟩ permits ⟨3,10,25⟩ in 492 + 50 = 542 products. Adding ⟨3,11,25⟩ in 585 products gives ⟨3,21,25⟩ in 1127.

~~~sh
python3 construction/block_sums/compose.py
python3 construction/block_sums/compose.py --out extracted 3x10x25 3x21x25
~~~

## Earlier block plans

The block data describe the outer and inner schemes before eliminating individual terms. A file can therefore list a higher cost than the current table. For example ⟨13,16,25⟩ first used 3058 products, then lost two by elimination. [Source files and metadata](SOURCES.md#block-schemes-and-eliminations) identify which inputs and layouts the plans refer to.

* [Folded blocks](construction/blocks/folded.json) and [subspaces](construction/blocks/subspace.json) specify subdivisions, bases and inner costs. A pair of subspaces on an axis with nondegenerate pairing can be made the last coordinates of a pair of dual bases. If the fibres of an outer factor all lie in the designated subspace, its product can use a shorter axis.
* [Unequal blocks](construction/blocks/unequal.json) use one or several shortened axes. [The term counts](construction/blocks/unequal_costs.json) include the component sizes, their costs and any terms dropped after restriction. Every component contributes its own list of scalar products. For example, the 48 outer terms of ⟨8,16,17⟩ cost 16 × 32 + 32 × 26 = 1344.
* [Grouped blocks](construction/blocks/grouped.json) and [later plans](construction/blocks/later_blocks.json) combine outer terms with proportional factors to make a larger inner multiplication. With a shared U, concatenate the V blocks in columns, then distribute the resulting columns using the W factors. Apply cyclic permutations for a shared V or W. The outer dimensions can be in a different order from the sorted target dimensions.
* [Earlier sums](construction/blocks/sums.json) and [their sources](construction/blocks/sum_sources.json) describe earlier aggregation steps. These plans and source manifests record intermediate data. The full coefficients are provided independently of the earlier search programs, some of which rely on external inputs. The elementary certificates and the latest 90 sums can be replayed offline with the files in this repository.

## Verification and coverage

The [verifier](verify.py) has its own expected dimensions, product counts and common denominators. Each JSON gives all three dense arrays. The SHA-256 digest in the MMC index is computed on stored bytes. For the compressed files the additional json_sha256 is computed after decompression. Text uses row-major output, whereas Maple and MMC list the output by columns. The [exporter](construction/encode_blocks.py) implements the corresponding permutation.

The [machine-readable table](catalogue/results.csv) has one row per selected format. The previous_github field is the earlier public cost. The previous_504 field is the cost just before the latest 504-file survey. The previous_reference column also accounts for known lower costs and their block consequences within the dimension limit. The older 493-product scheme for ⟨7,7,15⟩ is retained with a superseded flag. Its lower external cost of 483 is used in comparisons.
