# Two node grids for rectangular products

The [projected grids](construction/projected_grids/README.md#projected-grids) have since lowered these counts. This page documents the earlier schemes.

The [generator](construction/nodes.py) builds two schemes from interpolation nodes and derives five more by splitting columns. The [independent verifier](verify.py) needs only the coefficient files. Both programs use the Python 3.10+ standard library.

```sh
python3 construction/nodes.py
python3 verify.py --nodes
```

The first command compares all 21 generated files byte for byte with this repository. Add `--out DIR` to write a separate copy. The second checks every coefficient of each tensor over the rationals. It reads TXT, MMC JSON and Maple independently and checks a total of 8,047,488 equations across the three encodings.

| Format | Nodes | Blocks | Symmetric part of V | Skew part of V | Products | Least common denominator |
|---|---:|---:|---:|---:|---:|---:|
| [⟨4,5,25⟩](schemes/4x5x25_m360_Q.json) | 180 | 120 | 50 | 10 | **360** | 230,400 |
| [⟨4,6,36⟩](schemes/4x6x36_m614_Q.json) | 294 | 210 | 90 | 20 | **614** | 11,059,200 |

The counts in these two cases are
$$
n(n+1)^2+n(n+1)(n-1)+n^2(n-1)/2+\binom{n}{3}.
$$
At $n=3$ the [earlier grid](https://github.com/compxed/fmm-4x4x6/blob/a6a3cb75a05fdd479d8e7360484fb706c9d9c8b2/GRID.md) attains 82 and the [updated grid](GRID.md) attains 80. The certificates here establish the cases $n=5,6$. They give upper bounds and leave open both optimality and the general case.

## Coordinates and nodes

The [construction](construction/node_grid.py) first works in the order $\langle n,4,n^2\rangle$. Write the middle index as two binary indices and a column as a pair of indices of size $n$. Use the first $n+1$ entries of $(0,1,-1,2,-2,3,-3)$ as distinct nodes $z_0,\ldots,z_n$. Let $p(x)$ be the vector of Lagrange basis polynomials for $(z_3,z_4)$ evaluated at $x$, and $q(x)$ the analogous vector for $(z_0,\ldots,z_{n-1})$. Thus $p_i=p(z_i)$ has two coordinates and $q_i=q(z_i)$ has $n$.

Identify a form on a $2\times n$ matrix with its polynomial of bidegree at most $(1,n-1)$ sampled on the two lists of basis nodes. Define

$$
D_i=\prod_{a\ne i}(z_i-z_a),\qquad
L_{i,k}(s,t)=\frac{(s-z_k)\prod_{a\notin\{i,k\}}(t-z_a)}{D_i}.
$$

With $e_n=0$ and $e_0,\ldots,e_{n-1}$ the coordinate vectors, put $P_{ij}=e_i-e_j$ for $i<j$. Put $Q_{ijk}=P_{ij}+P_{ik}$ for $i<j<k$. Sort the subscripts before evaluating either expression.

For each ordered node pair $(i,j)$ take a basis of $n$ vectors $f$ with labels $(k,l)$.

- For $i=j$ use $P_{ih}$ with $(h,h)$ for all $h\ne i$.
- Otherwise use $P_{ij}$ with $(j,i)$ and $Q_{ijh}$ with $(h,h)$ for each remaining $h$.

Taking $g$ from the dual basis gives the three factors
$$
U=f\otimes p_i\otimes p_j,\qquad
V=L_{i,k}\otimes L_{j,l},\qquad
W=g\otimes q_i\otimes q_j.
$$

## Block corrections

For each $i$ and unordered pair $j,k$ disjoint from $i$, form
$$
H(s,t)=(t-s)\prod_{a\notin\{i,j,k\}}(t-z_a).
$$
Use the diagonal basis $f_j=P_{ij}$ and its dual $g_j$. Define
$$
\beta=-\frac{g_j Q_{ijk}}{g_k Q_{ijk}}\frac{z_i-z_k}{D_j},\qquad
\alpha=\frac{1}{H(z_j,z_k)},\qquad
\rho=\frac{1}{\beta H(z_k,z_j)}.
$$
The first orientation uses
$$
\begin{aligned}
U &= f_j\otimes p_i\otimes p_j+\rho f_k\otimes p_i\otimes p_k,\\
V &= F\otimes H,\\
W &= \alpha g_j\otimes q_i\otimes q_k+\beta g_k\otimes q_i\otimes q_j.
\end{aligned}
$$
The second orientation exchanges the two halves in each factor and solves for its own $F$.

Each $F$ is $L_{i,(i+1)\bmod(n+1)}$ plus a combination of $\theta_e=(t-s)t^e$ for $0\le e<n-1$. The values at $s=z_3$ and $t=z_h$ for $0\le h<n$, $h\ne 3$, determine the correction uniquely by interpolation. The program treats these values as unknowns. For every pair of such samples it sets the symmetric part of the output residual to zero by adding the equations for transposed column pairs and keeping the diagonal once. Exact sparse elimination recovers all 480 or 1,050 unknowns. The independent final check covers every input and output coordinate, including those outside these samples.

## Mixed terms and orientation

Interpolate the remaining samples back into products of the $\theta_e$. Split them by symmetry under exchange of the two factors of V. In both parts the output is skew under exchange of the two column indices, so its strict upper triangle determines it.

- The symmetric part uses the squares and symmetrized products of the $\theta_e$. For each of these and each row, U has a single nonzero $2\times2$ block with entries $(0,1,-1,0)$ in row order. Read W from the corresponding residual slice.
- The skew part uses the differences $\theta_e\otimes\theta_f-\theta_f\otimes\theta_e$ for $e<f$. Compress U to its first independent columns, scanning W in monomial order. This gives respectively 3 and 4 coordinates for U. The spaces of slices indexed by W have dimensions 10 and 20. The code tries ternary directions $c$ in the compressed U space, solves the linear equations for $c\otimes\omega$ to lie in the slice space, and retains independent solutions. Expanding in the resulting basis gives the W factors.

To export $\langle4,n,n^2\rangle$, exchange the first two axes of the tensor. Before normalization the new factors are $(U^{\mathsf T},W,V)$. Multiply the two input forms by rational scalars to obtain primitive integer vectors with positive leading entries. Divide the new output factor by the product of those scalars. This leaves every term unchanged as a tensor. The two inputs are always multiplied in order. All denominators have prime factors in $\{2,3,5\}$, so the exported schemes work over associative rings in which these three integers are invertible.

## Column sums

The [five auxiliary schemes](SOURCES.md#node-grids-and-column-sums) have 32, 47, 61, 76 and 90 products. Permute their axes to give $\langle4,5,d\rangle$ for $d=2,3,4,5,6$. Use the 360-product scheme for the first 25 columns and the auxiliary scheme for the last $d$ columns. Extend V and W by zero outside each block and keep U unchanged. The five sums have 392, 407, 421, 436 and 450 products, all with least common denominator 230,400.
