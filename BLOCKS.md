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

The initial pass performed 286,308 tests on 504 schemes. Of those tests, 147 detected dependence. We tried all six orders of the factor roles and both directions of the product list for the affected schemes. The recorded order uses 0 for U, 1 for V and 2 for W. The current pass on 703 selected coefficient sets performed 354,268 tests and detected 0 dependent groups or factors. This is a property of the specified decompositions. Other decompositions, basis changes followed by different restrictions, or transformations that first change individual summands may offer further improvements.

~~~sh
python3 construction/dependencies/check.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
~~~

## Reductions by linear dependence

The largest reduction is **⟨20,28,32⟩ from 9652 to 9615**. Grouping proportional output factors first removes 28 products. Grouping proportional first-input factors next removes another 9. Reversing the order of the groups gives 9622. The final scheme uses only dyadic coefficients.

We first reduced four schemes in a collection of 202. The subsequent [survey of 504 distinct schemes](construction/dependencies/survey.csv) detected removable terms in 21 other formats. Eliminating them removed 141 products. Reusing the shorter schemes in [90 block sums](construction/block_sums/plan.json) improved eight more counts by a total of 37 and produced 82 additional formats. That stage produced [586 formats](https://github.com/compxed/fmm-4x4x6/tree/8616837f882a5a307511fbe2b0f56703808bedaa). The [184-product family](construction/two_factor/README.md) later added three formats and improved two others. The [Latin cube and projected grids](construction/projected_grids/README.md) added 17 formats and improved another 26. The [grid quotients and restrictions](construction/quotients/README.md) added 97 formats and improved 57 more. The older coefficients remain available for reproducing the certificates. These are upper bounds. The rank survey does not prove optimality.

[Current catalogue entries for these 25 formats](catalogue/by_method.md#linear-elimination) · [All 25 certificates](construction/dependencies/eliminations.json) · [Replay](construction/dependencies/check.py)

| Format | Input | Result | Removed | Coefficients |
|---|---:|---:|---:|---|
| ⟨3,8,17⟩ | [298](schemes/3x8x17_m298_ZT.json) | **296** | 2 | [ZT JSON](schemes/3x8x17_m296_ZT.json.gz) |
| ⟨3,8,26⟩ | [458](schemes/3x8x26_m458_Q.json) | **456** | 2 | [Q JSON](schemes/3x8x26_m456_Q.json.gz) |
| ⟨3,8,31⟩ | [548](schemes/3x8x31_m548_Q.json) | **546** | 2 | [Q JSON](schemes/3x8x31_m546_Q.json.gz) |
| ⟨3,10,23⟩ | [501](schemes/3x10x23_m501_ZT.json) | **492** | 9 | [ZT JSON](schemes/3x10x23_m492_ZT.json.gz) |
| ⟨3,14,31⟩ | [925](schemes/3x14x31_m925_ZT.json) | **912** | 13 | [ZT JSON](schemes/3x14x31_m912_ZT.json.gz) |
| ⟨3,19,26⟩ | [1065](schemes/3x19x26_m1065_Q.json) | **1063** | 2 | [Q JSON](schemes/3x19x26_m1063_Q.json.gz) |
| ⟨4,8,19⟩ | [426](schemes/4x8x19_m426_ZT.json) | **419** | 7 | [ZT JSON](schemes/4x8x19_m419_ZT.json.gz) |
| ⟨4,10,21⟩ | [573](schemes/4x10x21_m573_ZT.json) | **570** | 3 | [ZT JSON](schemes/4x10x21_m570_ZT.json.gz) |
| ⟨5,6,13⟩ | [274](schemes/5x6x13_m274_ZT.json) | **270** · [matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | 4 | [ZT JSON](schemes/5x6x13_m270_ZT.json.gz) |
| ⟨5,10,23⟩ | [763](schemes/5x10x23_m763_ZT.json) | **754** | 9 | [ZT JSON](schemes/5x10x23_m754_ZT.json.gz) |
| ⟨5,12,25⟩ | [976](schemes/5x12x25_m976_ZT.json) | **972** | 4 | [ZT JSON](schemes/5x12x25_m972_ZT.json.gz) |
| ⟨5,13,26⟩ | [1122](schemes/5x13x26_m1122_ZT.json) | **1114** | 8 | [ZT JSON](schemes/5x13x26_m1114_ZT.json.gz) |
| ⟨6,7,15⟩ | [425](schemes/6x7x15_m425_ZT.json) | **420** · [matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | 5 | [ZT JSON](schemes/6x7x15_m420_ZT.json.gz) |
| ⟨7,8,17⟩ | [622](schemes/7x8x17_m622_ZT.json) | **616** | 6 | [ZT JSON](schemes/7x8x17_m616_ZT.json.gz) |
| ⟨7,14,31⟩ | [1881](schemes/7x14x31_m1881_ZT.json) | **1868** | 13 | [ZT JSON](schemes/7x14x31_m1868_ZT.json.gz) |
| ⟨9,10,21⟩ | [1178](schemes/9x10x21_m1178_ZT.json) | **1170** | 8 | [ZT JSON](schemes/9x10x21_m1170_ZT.json.gz) |
| ⟨10,11,23⟩ | [1549](schemes/10x11x23_m1549_ZT.json) | **1540** | 9 | [ZT JSON](schemes/10x11x23_m1540_ZT.json.gz) |
| ⟨11,11,23⟩ | [1700](schemes/11x11x23_m1700_ZT.json) | **1683** | 17 | [ZT JSON](schemes/11x11x23_m1683_ZT.json.gz) |
| ⟨13,13,31⟩ | [3073](construction/dependencies/inputs/13x13x31_m3073_Q.json.gz) | **3069** | 4 | [Q JSON](schemes/13x13x31_m3069_Q.json.gz) |
| ⟨13,14,29⟩ | [3106](schemes/13x14x29_m3106_ZT.json) | **3094** | 12 | [ZT JSON](schemes/13x14x29_m3094_ZT.json.gz) |
| ⟨13,16,25⟩ | [3058](construction/dependencies/inputs/13x16x25_m3058_Q.json.gz) | **3056** | 2 | [Q JSON](schemes/13x16x25_m3056_Q.json.gz) |
| ⟨5,28,29⟩ | [2595](construction/dependencies/inputs/5x28x29_m2595_Q.json.gz) | **2594** | 1 | [Q JSON](schemes/5x28x29_m2594_Q.json.gz) |
| ⟨7,26,27⟩ | [3030](construction/dependencies/inputs/7x26x27_m3030_Q.json.gz) | **3029** | 1 | [Q JSON](schemes/7x26x27_m3029_Q.json.gz) |
| ⟨13,13,32⟩ | [3172](construction/dependencies/inputs/13x13x32_m3172_Q.json.gz) | **3169** | 3 | [Q JSON](schemes/13x13x32_m3169_Q.json.gz) |
| ⟨20,28,32⟩ | [9652](construction/dependencies/inputs/20x28x32_m9652_Q.json.gz) | **9615** | 37 | [Q JSON](schemes/20x28x32_m9615_Q.json.gz) |

The input column names the particular scheme that was reduced. For ⟨13,13,32⟩ the earlier collection also contained a 3170-product scheme. The new count of 3169 improves that bound by one.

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

The [machine-readable table](catalogue/results.csv) has one row per selected format. The previous_github field is the public cost in [bb89c26](https://github.com/compxed/fmm-4x4x6/tree/bb89c263f8e9908cbdce665dfc9e29af4e238a76). The previous_504 field is the cost just before the latest 504-file survey. The previous_reference column also accounts for known lower costs and their block consequences within the dimension limit. The older 493-product scheme for ⟨7,7,15⟩ is retained with a superseded flag. Its lower external cost of 483 is used in comparisons.
