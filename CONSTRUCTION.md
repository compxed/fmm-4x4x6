# Construction and verification

## The primary family

Work over $\mathbb Z[1/2,t,t^{-1}]$. In [check_446.py](construction/check_446.py), the three sign matrices have shapes $12\times8$, $8\times12$ and $12\times12$. Eight entries of the last matrix acquire a factor of $t$ or $t^{-1}$. The indices in the code start at zero.

For a matrix $G$ of rank $d$, take the first $d$ columns $L$ and the pivot rows $I$ selected at $t=1$. The chosen submatrices $L[I,:]$ have determinant $\pm1$. The script checks $G=L(L[I,:])^{-1}G[I,:]$ symbolically. This gives factorizations

$$
G_1[q,p]=\xi_q^T x_p,\qquad
G_2[p,r]=\eta_p^T y_r,\qquad
G_3[r,q]=\zeta_r^T z_q.
$$

Here $x_p,\xi_q,y_r,\eta_p$ are column vectors of length 4 and $z_q,\zeta_r$ are column vectors of length 6.

### The 48 triangle terms

Enumerate $(p,q,r)$ in lexicographic order and set $a=G_1[q,p]$, $b=G_2[p,r]$, $c=G_3[r,q]$. For $abc\ne0$, include the following triple of coefficient matrices, using the output convention from the [README](README.md).

$$
(U,V,W)=\left(\xi_q y_r^T,\ \eta_p z_q^T,\ \frac{x_p\zeta_r^T}{abc}\right).
$$

The 48 qualifying triples cover each supported pair exactly once. Store three tables of normalized factors for the next step.

$$
D_{pr}=\frac{\xi_q y_r^T}{ab},\qquad
E_{rp}=\frac{\eta_p z_q^T}{bc},\qquad
F_{qr}=\frac{x_p\zeta_r^T}{ca}.
$$

### The 24 correction terms

For each $r<s$, find the common nonzero row indices of columns $r,s$ of $G_2$ and the common nonzero column indices of rows $r,s$ of $G_3$. Keep the 12 pairs for which both sets have size two. In increasing order write those sets as $(p_0,p_1)$ and $(q_0,q_1)$. Put $(r_0,r_1)=(r,s)$ and form

$$
A_i=D_{p_i r}-D_{p_i s},\quad
B_j=E_{r_j p_0}-E_{r_j p_1},\quad
C_k=F_{q_k r}-F_{q_k s}.
$$

Each block has two $2\times2$ weight matrices $H_i$ indexed by $j,k$. The 12 rows of signs in the function **scheme** specify the entries of $4H_i$ at $t=1$ in lexicographic order of $(i,j,k)$. Number the blocks $0,\ldots,11$ in lexicographic order of $(r,s)$. In blocks 5 and 8 multiply column 1 by $t$. In block 6 multiply row 1 by $t$. In block 11 divide row 0 by $t$. All other entries retain their original values.

Each $H=H_i$ has zero determinant and invertible $H_{00}$. Thus one triple implements all four entries of that slice.

$$
\left(A_i,\ B_0 + \frac{H_{10}}{H_{00}}B_1,\ H_{00}C_0 + H_{01}C_1\right).
$$

There are $48+12\cdot2=72$ products. The explicit weights are sufficient to check the identity without fitting or solving a system.

## Two exact checks

**Symbolic check.** The coefficients of $U,V,4W$ have integer Laurent coefficients and powers in $\{-1,0,1\}$. The program accumulates all seven possible powers from $-3$ through $3$ in each coordinate of four times the resulting tensor. It checks that only the degree-zero part remains and equals four times the multiplication tensor. This proves the family identity. In a ring with invertible 2, the parameter can be any central unit. In particular, $t=1$ needs no further hypothesis.

**Independent check of all five distributed files.** The standalone verifier parses each row of each file without using the sign matrices, weights, or block construction. If $D$ is the largest denominator in that file, all coefficients become integers after scaling each factor by $D$. It accumulates the left side below and subtracts the right side.

$$
\sum_h (D U_{h,ij})(D V_{h,kl})(D W_{h,pq})
=D^3\delta_{jk}\delta_{ip}\delta_{lq}.
$$

It checks every residual, including all coordinates whose target is zero. This proves correctness for arbitrary inputs by bilinearity. No products of entries are commuted.

## Why the parameter is nontrivial at t = 1

The [optional tangent calculation](construction/tangent_446.py) concerns the ordered decomposition. The 9,216 equations have $72(16+24+24)=4,608$ variables. Reduction modulo 3 preserves the denominators used at $t=1$. The Jacobian has rank 4,398 modulo 3, so its rank over the rationals is at least 4,398 by the minor criterion. Its kernel therefore has dimension at most 210.

The two rescalings per term and the $16+16+36$ infinitesimal basis changes give 212 vectors in the kernel. Three scalar basis changes lie in the span of the rescalings. The computed rank modulo 3 is 209, which matches the upper bound. Adjoining the derivative of the verified family raises this rank to 210. This yields 210 independent kernel vectors over the rationals and proves the matching lower bound. After quotienting by the trivial directions, the tangent space is one-dimensional.

Over the reals or complex numbers, choose 4,398 independent equation differentials at this point. Their equations define a smooth manifold of dimension 210 locally. The family with 209 independent group directions maps into that manifold with invertible differential. By the inverse function theorem, the image covers a neighborhood of the point in the manifold. Every point in the image satisfies the full system. This is a local statement and does not classify disconnected components or global parameter identifications.

## The four derived schemes

[build.py](construction/build.py) implements the following three operations on explicit coefficient matrices.

1. **Column concatenation.** Split $B=[B_1\ B_2]$ and $C=[C_1\ C_2]$. Pad $V$ and $W$ with zeros in the other column range. Counts add.
2. **Cyclic symmetry.** In trace coordinates rotate $(U,V,W^T)$ to $(V,W^T,U)$. The stored output convention therefore takes $(U,V,W)$ to $(V,W^T,U^T)$ and $(m,k,n)$ to $(k,n,m)$. This permutes the coefficient identity and requires no trace on the input ring.
3. **Tensor square.** For every ordered pair of products, take the three corresponding Kronecker products $U_i\otimes U_j$, $V_i\otimes V_j$, $W_i\otimes W_j$. Row and column indices are paired separately. Counts multiply.

| Target | Column pieces | Ingredient counts |
|---|---|---|
| ⟨4,4,16⟩ | 6 + 10 | 72 + 115 |
| ⟨4,6,20⟩ | 4 + 16 | 72 after rotation, plus 276 |
| ⟨4,4,26⟩ | 16 + 10 | 187 + 115 |
| ⟨4,16,29⟩ | 4 + 25 | 187 after rotation, plus the square of 32 for ⟨2,4,5⟩ |

See [sources](SOURCES.md) for all auxiliary schemes.
