# An 82-product scheme for ⟨3,4,9⟩

The [base generator](construction/grid_349.py) constructs 48 node products, 24 block products and 10 mixed products. It computes the block corrections and mixed output coefficients together in one rational linear system. The [independent verifier](verify.py) checks the complete tensor identity without using that system. Both programs use the Python standard library.

## Reproduce the result

Run the following commands at the repository root with Python 3.10 or later.

```sh
python3 construction/grid_349.py
python3 verify.py schemes/3x4x9_m82_Q.json
python3 construction/grid.py
python3 verify.py --grid
```

The first two commands reproduce the three encodings of the base scheme and verify the JSON. The last two reproduce and verify all 18 coefficient files for the six formats. To write a separate copy, run `python3 construction/grid.py --out DIR`.

## Interpolation coordinates

Split the inner dimension as $4=2\cdot 2$ and the output width as $9=3\cdot 3$. The nodes are $z=(0,1,-1,2)$. Use the coordinates

$$
p(x)=(1-x,x),\qquad q(x)=(1-x^2,(x^2+x)/2,(x^2-x)/2).
$$

Thus $p(0),p(1)$ and $q(0),q(1),q(-1)$ are the standard bases in their respective spaces. A polynomial $F(s,t)$ of degree at most one in $s$ and two in $t$ is represented by its $2\times3$ array of evaluations at these basis nodes. The Kronecker product of two such arrays is a $4\times9$ coefficient matrix for B. In every pair of indices the second index runs faster.

For distinct labels $i,k$ set

$$
D_i=\prod_{m\ne i}(z_i-z_m),\qquad
L_{i,k}(s,t)=\frac{(s-z_k)\prod_{m\ne i,k}(t-z_m)}{D_i}.
$$

The value of $L_{i,k}(z_j,z_j)$ is $\delta_{ij}$. Adding a multiple of either $\theta_0=t-s$ or $\theta_1=t(t-s)$ preserves those four values.

## The 48 node products

Use $e_0,e_1,e_2$ as the standard basis of the three-dimensional row space and set $e_3=0$. Define $P_{ij}=e_i-e_j$ for $i<j$ and $Q_{ijk}=P_{ij}+P_{ik}$ for $i<j<k$. Sort the subscripts of P and Q before evaluating them.

For each ordered node pair $(i,j)$ choose a basis of three vectors. Each vector $f$ comes with two labels $(k,l)$.

- If $i=j$, take $P_{im}$ with labels $(m,m)$ for each $m\ne i$.
- If $i\ne j$, take $P_{ij}$ with labels $(j,i)$ and the two $Q_{ijm}$ with labels $(m,m)$ for $m$ outside the pair.

Let $g$ be the corresponding dual vector, obtained from the appropriate row of the inverse basis matrix. Each of the $16\cdot3$ products has coefficient factors

$$
U=f\otimes p(z_i)\otimes p(z_j),\quad
V=L_{i,k}\otimes L_{j,l},\quad
W=g\otimes q(z_i)\otimes q(z_j).
$$

## The 24 block products

Fix $i$, take an unordered pair $j<k$ among the other three labels and let $m$ be the remaining label. Write $f_j=P_{ij}$ and $g_j$ for its dual in the diagonal frame at $i$. Set $H=(t-s)(t-z_m)$ and

$$
\mu=\frac{g_j Q_{ijk}}{g_k Q_{ijk}},\quad
\alpha=\frac{1}{(z_k-z_j)(z_k-z_m)},\quad
\beta=-\frac{\mu(z_i-z_k)}{D_j},\quad
\rho=\frac{1}{\beta(z_j-z_k)(z_j-z_m)}.
$$

With $p_h=p(z_h)$ and $q_h=q(z_h)$, the first twelve products are

$$
\begin{aligned}
U &= f_j\otimes p_i\otimes p_j+\rho f_k\otimes p_i\otimes p_k,\\
V &= (L_{i,(i+1)\bmod 4}+x\theta_0+y\theta_1)\otimes H,\\
W &= \alpha g_j\otimes q_i\otimes q_k+\beta g_k\otimes q_i\otimes q_j.
\end{aligned}
$$

Exchange the two interpolation axes in U, V and W for the other twelve. Every block has its own two unknowns $x,y$.

## The 10 mixed products and the linear system

The first pair uses $V=\theta_0\otimes\theta_1$ and $V=\theta_1\otimes\theta_0$. Their U matrices are specified in `mixed_inputs`. The second swaps the two inner axes of the first. The remaining eight products use $V=h\otimes h$ with $h$ chosen from $\theta_1,\theta_0+\theta_1,\theta_0-\theta_1,\theta_0$. For each choice the generator uses two row directions tensored with $(0,1,-1,0)$.

In each mixed output, the nine columns in a row form a skew-symmetric $3\times3$ array. That leaves nine unknowns per product. The coefficients of the complete tensor identity are linear in the $24\cdot2+10\cdot9=138$ unknowns. The generator forms all $12\cdot36\cdot27=11{,}664$ equations, checks consistency and obtains 138 pivots. Uniqueness applies to this system with the chosen input factors.

Finally, each U and V is rescaled to a primitive integer vector with positive first nonzero entry, with the reciprocal scaling applied to W. The numbers of nonzero entries in the three factor lists are 348, 606 and 342. The largest denominator is 72 and the least common denominator is 144. The resulting upper bound holds over associative rings with identity in which 6 is invertible. No optimality claim is made.

## Five consequences

The [composition code](construction/grid.py) permutes tensor indices, concatenates column blocks and takes Kronecker products. Each term multiplies a linear form in A by a linear form in B, in that order. The [sources](SOURCES.md#the-82-product-grid-and-its-consequences) identify the auxiliary files and their licences.

- **⟨3,9,28⟩** splits the output width into 4 and 24. The 24-column block splits its inner dimension into 3 and 6. Four copies of ⟨3,3,6⟩ cost 160. Joining ⟨3,6,21⟩ to ⟨3,6,3⟩ costs 273 + 40. The total is 82 + 160 + 313 = **555**.
- **⟨4,9,23⟩** combines ⟨4,9,3⟩ and ⟨4,9,20⟩. The count is 82 + 480 = **562**.
- **⟨9,24,27⟩** uses the product of ⟨3,4,9⟩ with ⟨3,6,3⟩. The count is 82 × 40 = **3280**.
- **⟨9,26,27⟩** splits the inner dimension into 24 and 2. A column split of ⟨2,9,27⟩ into widths 11 and 16 costs 147 + 213. After permuting the axes this supplies the last two inner coordinates. The total is 3280 + 360 = **3640**.
- **⟨12,18,27⟩** uses the product of ⟨4,3,9⟩ with ⟨3,6,3⟩. The count is 82 × 40 = **3280**.

The least common denominator is 43,200 for ⟨3,9,28⟩, 1152 for ⟨12,18,27⟩ and 144 for each other format. Only ⟨3,9,28⟩ additionally requires 5 to be invertible.
