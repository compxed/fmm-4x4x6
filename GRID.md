# An 80-product scheme for ⟨3,4,9⟩

The [current 80-product scheme](schemes/variants/3x4x9_m80_Q.json.gz) uses a common denominator of 6 and 1,226 nonzero entries. See the [two sets of grid weights](construction/family_349/README.md#the-two-grids) and the [selected coefficients](construction/family_349/results.csv). The derivation and reproduction commands below refer to the original 80-product scheme.

The [generator](construction/grid_349.py) constructs 48 node pairs and 24 block pairs of factors $(U,W)$. It reads [eight additional pairs](construction/mixed_349.txt) and determines all 80 factors $V$ by exact elimination over the rationals. This gives a bilinear algorithm for multiplying a 3 × 4 matrix by a 4 × 9 matrix. It takes the product of the form in A and the form in B in that order.

The [previous construction](https://github.com/compxed/fmm-4x4x6/blob/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2/GRID.md) used ten mixed products. The new scheme keeps the 72 structured pairs after conversion to monomial coordinates and a common normalization. It changes the mixed pairs and recomputes the forms in B.

## Reproduce the result

Run the following commands at the repository root with Python 3.10 or later.

~~~sh
python3 construction/grid_349.py
python3 verify.py schemes/3x4x9_m80_Q.json
python3 construction/grid.py
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --grid --kernel /tmp/fmm-check --jobs 3
~~~

The first two commands reproduce the base files and independently check the JSON. The remaining commands reproduce and verify all 189 coefficient files in this group. Use `python3 construction/grid.py --out DIR` to write a separate copy. The Python verifier can also check all three encodings without a compiler using `python3 verify.py --grid`.

## The 48 node pairs

Split the inner dimension as $4=2\cdot 2$ and the output width as $9=3\cdot 3$. The nodes are $z=(0,1,-1,2)$. Put $p_i=(1,z_i)$ and $q_i=(1,z_i,z_i^2)$. In each tensor product the last index runs fastest.

Write $e_0,e_1,e_2$ for the standard basis of the three-dimensional row space and set $e_3=0$. Define $P_{ij}=e_i-e_j$ for $i<j$ and $Q_{ijk}=P_{ij}+P_{ik}$ for $i<j<k$. Sort the subscripts before evaluating either expression.

For each ordered node pair $(i,j)$ choose a basis of three vectors. If $i=j$, take the three $P_{im}$ with $m\ne i$. Otherwise take $P_{ij}$ and both $Q_{ijm}$ with $m$ outside the pair. For each column $f$ of the basis matrix, let $g$ be the corresponding row of its inverse. Each of the $16\cdot3$ pairs is

$$
U=f\otimes p_i\otimes p_j,\qquad
W=g\otimes q_i\otimes q_j.
$$

## The 24 block pairs

Fix $i$, take an unordered pair $j<k$ among the other three labels and let $m$ be the remaining label. Write $f_j=P_{ij}$ and $g_j$ for its dual in the diagonal frame at $i$. Use $D_j=\prod_{h\ne j}(z_j-z_h)$ and define

$$
\mu=\frac{g_j Q_{ijk}}{g_k Q_{ijk}},\quad
\alpha=\frac{1}{(z_k-z_j)(z_k-z_m)},\quad
\beta=-\frac{\mu(z_i-z_k)}{D_j},\quad
\rho=\frac{1}{\beta(z_j-z_k)(z_j-z_m)}.
$$

The first twelve pairs are

$$
\begin{aligned}
U &= f_j\otimes p_i\otimes p_j+\rho f_k\otimes p_i\otimes p_k,\\
W &= \alpha g_j\otimes q_i\otimes q_k+\beta g_k\otimes q_i\otimes q_j.
\end{aligned}
$$

Exchange the two interpolation axes in both factors to obtain the other twelve.

## The eight mixed pairs and the linear system

Each line of [mixed_349.txt](construction/mixed_349.txt) gives 12 entries of U followed by 27 entries of W in row-major order. These exact rational values are inputs to the construction. The generator reconstructs the certificate from them without repeating the search that found them.

Form a matrix $M$ with 324 rows indexed by $((i,j),(h,\ell))$ and 80 columns indexed by the products $t$. Solve $MV=T$ with 36 right-hand sides, where

$$
M_{((i,j),(h,\ell)),t}=U_t[i,j]W_t[h,\ell],\qquad
T_{((i,j),(h,\ell)),(a,b)}=\delta_{ih}\delta_{ja}\delta_{\ell b}.
$$

Elimination gives 80 pivots and a consistent system. Thus the chosen pairs determine every coefficient of V uniquely. These equations match the coefficient of each ordered monomial $A_{ij}B_{ab}$ in each output $C_{h\ell}$. The [JSON](schemes/3x4x9_m80_Q.json), [text](schemes/3x4x9_80.txt) and [Maple](catalogue/maple/3x4x9_rank80_tensor.mpl) files each encode this identity. See the [storage conventions](README.md#coefficient-conventions) for the order of the W entries.

U, V and W have 488, 1,670 and 1,001 nonzero entries. The largest denominator is 117,180. Their least common denominator is $468720=2^4\cdot3^3\cdot5\cdot7\cdot31$. This certificate works over any associative ring with identity where those primes are invertible. The earlier 82-product certificate only requires 2 and 3 to be invertible. Neither count implies optimality.

## Derived schemes

The [composition code](construction/grid.py) follows the [plan](construction/grid_plan.json). Each step lists its product count, operation and inputs. It permutes tensor axes as needed. The 62 derived outputs consist of 56 sums and six tensor products, classified by their final operation. Three former restrictions now use [shortened blocks](SHORTENED.md). The [comparison file](catalogue/grid.csv) gives counts, denominators and coefficient paths. The [sources](SOURCES.md#grid-inputs) identify the auxiliary schemes.

The five revised consequences of the base scheme are as follows.

* ⟨3,9,28⟩ splits the width into 4 and 24. The 24-column block splits its inner dimension into 3 and 6. Four copies of ⟨3,3,6⟩ cost 160. Joining ⟨3,6,21⟩ to ⟨3,6,3⟩ costs 273 + 40. The total is 80 + 160 + 313 = **553**.
* ⟨4,9,23⟩ combines ⟨4,9,3⟩ and ⟨4,9,20⟩ for 80 + 480 = **560**.
* ⟨9,24,27⟩ uses ⟨3,4,9⟩ and ⟨3,6,3⟩ for 80 × 40 = **3200**.
* ⟨9,26,27⟩ splits the inner dimension into 2 and 24 for 147 + 213 + 3200 = **3560**.
* ⟨12,18,27⟩ uses ⟨4,3,9⟩ and ⟨3,6,3⟩ for 80 × 40 = **3200**.

One intermediate step constructs ⟨9,11,24⟩ from the [104-product input](construction/seeds/3x4x11_104.txt) for ⟨3,4,11⟩. Orient this input as ⟨3,11,4⟩ and group proportional output factors. Each group of size $s$ supplies the inner coordinates of a ⟨3,s,6⟩ product. There are 15 groups of size 4, 14 of size 3 and one of size 2. They cost $15\cdot54+14\cdot40+30=1400$ products. The new [100-product output](schemes/3x4x11_m100_Q.json) is a separate scheme for ⟨3,4,11⟩.

## Exact verification

[verify.py](verify.py) independently parses each file, checks dimensions, term count and denominator, then tests all $(mkn)^2$ tensor coefficients. For the base case there are 11,664 equations. The default path uses unbounded integers after clearing denominators.

The optional [C++ kernel](verify_kernel.cpp) uses unsigned arithmetic. For each term $t$, clear denominators separately in its three vectors. Let $d_t$ be the product of those three scaling factors and $h_t$ the product of the three maximum absolute entries after scaling. Put $D=\operatorname{lcm}_t d_t$. The absolute value of any residual multiplied by $D$ is at most

$$
D+\sum_t h_t(D/d_t).
$$

The verifier chooses 64 or 128 bits so that the modulus strictly exceeds this bound. A zero residue then proves that the integer residual is zero. The kernel checks every coordinate. If the bound is too large, use the Python path. Neither path depends on the construction or the MMC index.
