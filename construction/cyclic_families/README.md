# Four cyclic families for every positive width

[Generate a scheme](#reproduction) · [Block coefficients](blocks.csv) · [All residue decompositions](residues.csv) · [Independent verifier](check.py) · [Sources](../../SOURCES.md#four-cyclic-families)

Let $R(a,b,n)$ denote the minimum number of ordered bilinear products needed to multiply an $a\times b$ matrix by a $b\times n$ matrix over the given ring. Each bound below holds for **every integer n ≥ 1**. The first factor in each product is a linear form in A and the second is a linear form in B. Additions and multiplication by known central scalars are free.

## Three catalogue entries

| Format | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨4,7,27⟩ | **540** | Cut of periods 16 and 20 | [JSON](../../schemes/4x7x27_m540_ZT.json.gz) · [TXT](../../schemes/4x7x27_540.txt.gz) · [Maple](../../catalogue/maple/4x7x27_rank540_tensor.mpl.gz) |
| ⟨5,7,25⟩ | **616** | Cut of periods 16 and 18 | [JSON](../../schemes/5x7x25_m616_ZT.json.gz) · [TXT](../../schemes/5x7x25_616.txt.gz) · [Maple](../../catalogue/maple/5x7x25_rank616_tensor.mpl.gz) |
| ⟨5,7,73⟩ | **1,720** | [48 columns](blocks/5x7x48_m1104_ZT.json.gz) plus 25 columns, 1,104 + 616 | [JSON](../../schemes/5x7x73_m1720_ZT.json.gz) · [TXT](../../schemes/5x7x73_1720.txt.gz) · [Maple](../../catalogue/maple/5x7x73_rank1720_tensor.mpl.gz) |

All three schemes use only −1, 0 and 1. The [MMC index](matmulcatalog-index.json) and [results CSV](results.csv) cover these three entries. The other blocks supply the finite proofs below. The 73-column entry illustrates the period extension. These are upper bounds with no claim of optimality or priority.

### How the cuts work

The [two-period construction](../two_periods/README.md#two-periods) uses two cyclic sets of positions of lengths k and ℓ. For orientation x × y, k is a multiple of x + 1 and ℓ a multiple of y + 1, with k ≤ ℓ. Project onto subsets P and Q to retain |P| + |Q| columns. The [generator](../two_periods/cycles.py) combines terms that share a form after projection. Positions below start at zero.

* For **⟨4,7,27⟩**, orient the construction as 7 × 4. In the first cycle of length 16 remove positions 3 and 4. In the second cycle of length 20 keep positions 4 through 16. This gives 14 + 13 columns.
* For **⟨5,7,25⟩**, use 7 × 5. In the first cycle of length 16 remove positions 2, 3 and 4. In the second cycle of length 18 keep positions 5 through 16. This gives 13 + 12 columns.

Rounding just the number of retained positions in Q up to a multiple of y + 1 would give 15 and 12 respectively. Both fall short of k = 16. Advancing to the next multiple makes both cuts available. The [search](search.py) tries both orientations and cyclic intervals on one side. Once that interval is fixed, each position on the other side has a score equal to its contribution to the saving. For each desired size it takes the highest scores. The period limits and the filter on short intervals are heuristic.

## Uniform bounds

Add the displayed excess to $Ln$. Where a cell contains two values, the first applies to even n and the second to odd n. The cycles column uses cuts, full cycles and a width-one block. The ZT column also allows other ternary schemes. For the last column the displayed common denominator D must be invertible in the ring.

| Family | Period T | Cost V | L | Cycles | ZT | With division |
|---|---:|---:|---:|---:|---:|---|
| ⟨4,6,n⟩ | 70 | 1,155 | 33/2 | 20, 43/2 | 20, 43/2 | 20, 41/2 with D = 480 |
| ⟨4,7,n⟩ | 80 | 1,520 | 19 | 29 | 29 | 28, 29 with D = 30,240 |
| ⟨5,7,n⟩ | 48 | 1,104 | 23 | 40, 42 | **40, 41** | |
| ⟨5,8,n⟩ | 36 | 936 | 26 | 54 | **50, 52** | **46** with D = 2 |

For **5×7-ZT** the excess reaches 41 only at $n\equiv25\pmod{48}$. In all other classes the bound is $23n+40$. For **4×6-ZT** only residues 59 and 63 modulo 70 reach 43/2. For **5×8-D2** some integer coefficients have absolute value greater than one. The bound $26n+46$ holds over $\mathbb Z[1/2]$.

### Finite proof

For a full cycle, a joint step uses at most $ab+a+b-1$ products and a single step uses $ab$. The resulting cost at width $k+\ell$ is at most

$$
ab(k+\ell)-(a-1)(b-1)\min(k,\ell).
$$

Take $k=\ell=\operatorname{lcm}(a+1,b+1)$. The resulting block has width $T=2k$ and cost $V=k(ab+a+b-1)$, giving $L=V/T$. Each [profile](profiles.csv) specifies a period block and a finite list of available widths i with costs $r_i$. For smaller widths compute

$$
f(0)=0,\qquad f(j)=\min_{1\le i\le j,\ i\ \mathrm{available}}\{f(j-i)+r_i\},\qquad 1\le j<T.
$$

Width one is always available. Write $n=qT+j$ and split B into disjoint column blocks, using the same A for each. Concatenate the outputs. The cost is

$$
qV+f(j)=Ln+\bigl(f(j)-Lj\bigr).
$$

The [residue table](residues.csv) gives an explicit partition and cost for each j. Taking the maximum excess proves the bound for all widths. For even T, n and j have the same parity. The recurrence minimizes the cost of each remainder within the specified block list.

### Smaller slopes using grid blocks

The same argument permits another choice of period. The two profiles below use grid schemes for the repeated block and shorter schemes for the remainder.

* **4x6-grid** uses [36 columns in 592 products](../../schemes/variants/4x6x36_m592_Q.json.gz) with D = 480. The maximum of $36f(j)-592j$ is 788, giving $R(4,6,n)\le\lfloor(148n+197)/9\rfloor$.
* **4x7-grid** uses [49 columns in 930 products](../../schemes/variants/4x7x49_m930_Q.json.gz) with D = 30,240. The maximum of $49f(j)-930j$ is 1,446, giving $R(4,7,n)\le\lfloor(930n+1446)/49\rfloor$.

Both maxima occur at j = 25. For the odd period 49 the maximum is taken over all residues because j and n can differ in parity. The floor is valid because the number of products is an integer. At a given width one may take the smaller actual cost of the grid and cyclic profiles when both apply.

## Reproduction

Run from the repository root with Python 3.10 or later. These commands use only the standard library.

~~~sh
python3 construction/cyclic_families/check.py --jobs 3
python3 construction/cyclic_families/search.py
python3 construction/cyclic_families/rebuild.py
python3 construction/cyclic_families/family.py 5x7-ZT 73 --out /tmp/5x7x73.json.gz
python3 construction/cyclic_families/check.py --file /tmp/5x7x73.json.gz
python3 construction/cyclic_families/family.py 5x8-D2 59
python3 construction/cyclic_families/family.py 4x6-grid 1000000
~~~

The [planner](family.py) prints the count and partition. Use a profile name from [profiles.csv](profiles.csv). The optional `--out` writes dense MMC JSON or gzipped JSON. Each product has row-major U and V and column-major W. The expanded coefficient count grows quadratically with n.

The [independent verifier](check.py) reads all 277 blocks from the paths in [blocks.csv](blocks.csv). It checks SHA-256, dimensions, nonzero counts, coefficient classes, denominators and **289,423,296 coefficient equations**. For each matrix unit $A=E_{ij}$ it computes the entire linear map from B to C using arbitrary-precision integers after clearing denominators. It then recomputes all **739 residues in 13 profiles**, including the given partitions and maximum excesses. The verifier imports no construction code.

The [reconstruction](rebuild.py) recreates the 230 two-period schemes and four width-one blocks from [plans.json](plans.json), then checks the three catalogue exports coefficient by coefficient. The [source list](sources.csv) describes the 43 additional inputs.

For the optional pair-rank check and an independent check of all three catalogue encodings, use the existing C++17 kernels.

~~~sh
g++ -std=c++17 -O3 construction/replacements/pair_rank.cpp -o /tmp/fmm-pairs
python3 construction/cyclic_families/rebuild.py --pair-kernel /tmp/fmm-pairs
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --cyclic-families --kernel /tmp/fmm-check --jobs 3
~~~

For each of the 234 reconstructed blocks, the [three matrices of pairs](pair_ranks.csv) with columns $U_i\otimes V_i$, $V_i\otimes W_i$ and $W_i\otimes U_i$ have full column rank modulo 1,000,000,007. Each therefore has a nonzero maximal minor over the rationals. Direct elimination of dependent pairs cannot shorten these particular decompositions.
