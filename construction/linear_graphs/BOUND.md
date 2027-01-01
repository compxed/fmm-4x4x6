# How many terms of an embedded product can survive?

[Shared sums for 3×5×n](README.md) · [Construction guide](../../README.md#how-the-schemes-are-found)

Two restrictions on extending a smaller matrix product give different tests for candidate decompositions. The first counts occurrences of left input forms. The second keeps whole rank-one tensors, including their weights. Both concern ordinary bilinear rank. The numerical targets below are conditional examples. They do not assert the existence of the target algorithms.

## A bound on the number of old input forms

Consider an $m\times k$ matrix $A$ times a $k\times n$ matrix $B$, with $m,k\ge2$ and $n\ge1$. Among $N$ products, at most

$$
N-(m+k-1)n
$$

can have a left input form supported on the upper left $(m-1)\times(k-1)$ block of $A$. This holds over any field, with arbitrary right forms and output weights. Each occurrence of a form counts separately.

**Proof.** Set that block equal to zero. Write the remaining variables as

$$
A=\begin{pmatrix}0&u\\v^T&f\end{pmatrix},\qquad
B=\begin{pmatrix}B_0\\b\end{pmatrix},\qquad
AB=\begin{pmatrix}u b\\v^T B_0 + f b\end{pmatrix}.
$$

Here $b$ is a row of length $n$. The $(k-1)n$ slices indexed by entries of $B_0$ are independent. The entry $(j,t)$ contributes $v_j$ in output position $(m,t)$. Choose $(k-1)n$ terms whose right forms restricted to $B_0$ are a basis. For every $b$, setting those forms to zero determines $B_0$ linearly in $b$. The selected terms disappear and $b$ remains arbitrary.

Now set $v=0$. The surviving terms must produce the outer product of the column $(u,f)$ and the row $b$. Its $mn$ entries are independent monomials. Thus the restricted problem requires at least $(k-1)n+mn$ products. Direct multiplication attains this bound. Every term supported on the old left rectangle had vanished before these substitutions, proving the claim.

### Examples

Start with $r$ terms for the embedded format $\langle m-1,k-1,n-1\rangle$. At least $r+(m+k-1)n-N$ of the old left forms must be removed or changed, even when the other two factors are free to change. Apply the same argument to other faces by cyclic symmetry of the trace tensor.

| Target | Starting terms | Target products | Rank after zeroing the rectangle | Old left forms retained at most | Changes required |
|---|---:|---:|---:|---:|---:|
| ⟨4,4,14⟩ | 89 | 160 | 98 | 62 | 27 |
| ⟨7,7,19⟩ | 423 | 600 | 247 | 353 | 70 |
| ⟨7,7,19⟩ | 423 | 599 | 247 | 352 | 71 |
| ⟨4,4,4⟩ | 23 | 47 | 28 | 19 | 4 |

For the first row, the bound of 62 is independent of the chosen core. The figure of 27 assumes a starting decomposition of length 89.

## A stronger restriction for 4×4

Over $\mathbb Q$ or $\mathbb C$, any algorithm with at most 47 terms for 4×4 can retain at most 17 whole terms of any given 23-term decomposition of the embedded 3×3 product. Thus **at least six terms must change**. A retained term is the same simple tensor. Rescaling its three factors by scalars of product one is allowed.

### Two projections

Let $T_s$ denote the tensor of $\operatorname{tr}(XYZ)$ for square matrices of size $s$. Put $H=T_4-T_3$, embedding $T_3$ in the upper left corner. Write the new index as $\ast$. In each factor the old nine coordinates span $K$. Write $u_i=E_{i\ast}$, $v_i=E_{\ast i}$, $f=E_{\ast\ast}$ and let $U,V$ be the spans of the $u_i,v_i$ respectively. Use subscripts to identify the three copies. With brackets denoting the sum over three cyclic rotations,

$$
H=\sum_{i,j=1}^3 [E_{ij}\,u_j\,v_i]+\sum_{i=1}^3 [f\,v_i\,u_i]+f^{\otimes 3}.
$$

Take any decomposition of $H$ into $r$ nonzero terms $X_i\otimes Y_i\otimes Z_i$. Let $P$ index terms with all three factors in the old spaces. The block $K_X\otimes U_Y\otimes V_Z$ has nine independent slices and receives no contribution from $P$. Choose nine indices $I$ outside $P$ whose $X$ factors project to a basis of $K_X$. Project $X$ onto $U_X+V_X+\langle f_X\rangle$ along those nine factors. Write this projection as $\pi_X$.

The block $V_X\otimes K_Y\otimes U_Z$ is unchanged, since no summand in the displayed formula contains two old coordinates. Terms from $P$ still contribute nothing there because their $Z$ factors are old. Choose nine indices $J$ outside $I\cup P$ for a corresponding projection $\pi_Y$. Denote the remaining indices by $D$. They include $P$.

Restrict $\pi_X X_i$ to $A=U_X+\langle f_X\rangle$ and $\pi_Y Y_i$ to $B=V_Y+\langle f_Y\rangle$, calling the results $a_i,b_i$. Every substitution for $K_X$ is paired with $U_Y$ and every substitution for $K_Y$ with $V_X$. Both disappear upon restriction. We obtain

$$
\sum_{i\in D}a_i\otimes b_i\otimes Z_i
=\sum_{s,t\in\{1,2,3,\ast\}} E^X_{s\ast}\otimes E^Y_{\ast t}\otimes E^Z_{ts}.
$$

This is the identity pairing between $A\otimes B$ and the third factor. Hence $r\ge18+16=34$. If $r=34$, the sixteen $a_i\otimes b_i$ form a basis, and the $Z_i$ form its dual. In particular $Z_i(a_j,b_j)=\delta_{ij}$ for $i,j\in D$.

### At most three terms can be wholly old at equality

Suppose $r=34$. Group the indices of $D$ by proportionality of $a_i$. For a group $G$ meeting $P$, choose a representative $a_G$ and put $W_G=\operatorname{span}\{Z_i:i\in G\}$. The spaces $W_G$ sum directly. Evaluation $Z\mapsto Z(a_G,\cdot)$ is injective on $W_G$, since an element of its kernel would vanish on the product basis both inside and outside $G$.

We show that $E_G=W_G\cap U_Z$ is nonzero. Pick $p\in G\cap P$. Select a coordinate functional $\phi$ dual to one of the projected $Y_j$, $j\in J$, with $\phi(Y_p)\ne0$. Extend it by zero off $K_Y$. After applying only $\pi_X$, contraction with $\phi$ gives

$$
(\pi_X X_j)\otimes Z_j+\sum_{i\in D}\phi(Y_i)(\pi_X X_i)\otimes Z_i
=M\in V_X\otimes U_Z,\qquad M\ne0.
$$

Restricting the first factor to $A$ kills the right hand side. Expand $Z_j$ in the basis indexed by $D$. The coefficient of $Z_p$ forces $a_j$ to be nonzero and proportional to $a_p$. Comparing the other coefficients forces $Z_j\in W_G$ and every $i\in D$ with $\phi(Y_i)\ne0$ to belong to $G$. Consequently $M\in V_X\otimes W_G$ as well. A nonzero slice of $M$ proves the assertion.

Let $g$ count the groups meeting $P$. Since $U_Z$ has dimension three, $g\le3$. The $f_X$ component of $a_G$ is nonzero by injectivity, as $U_Z$ pairs only with $f_X\otimes V_Y$. Both $E_G$ and the old $Z_p$ with $p\in P\cap G$ vanish on $a_G\otimes f_Y$. These subspaces sum directly, so injectivity bounds $|G\cap P|$ by $3-\dim E_G\le2$. Interchanging the projections and using $I$ and $V_Z$ gives the corresponding statements for the $h\le3$ groups of proportional $b_i$ meeting $P$.

Make a bipartite graph on these two sets of groups, with one edge per index in $P$. It is simple because the product basis is independent. Write $u_p,v_p$ for the components of $a_p,b_p$ in $U_X,V_Y$. The tensors $u_p\otimes v_p$ are independent, since the old $Z_p$ are dual to them on these indices.

If a right direction occurs twice, its $V_Y$ component annihilates every $E_G$. For each $G$ one of the two occurrences lies outside $G$, where $W_G$ vanishes, and its left factor has a nonzero $f_X$ component. All such repeated right directions therefore have their $V_Y$ components in a common subspace of dimension at most $3-g$. The analogous left bound is $3-h$.

If $g=3$, no right direction can repeat, so $|P|\le h\le3$. The same holds for $h=3$. If both are at most two, four edges would form the complete two-by-two graph. All left and right directions would repeat. The corresponding products would span at most one dimension, contradicting independence. Thus $|P|\le3$ in every case.

### Applying the restriction

If an algorithm of length at most 47 retained 18 of the 23 old terms, remove those 18 and append the negatives of the five omitted old terms. The resulting decomposition of $H$ would have at most 34 terms. Equality is necessary, but at least five terms would lie wholly in the old spaces. This contradicts the preceding bound of three. The argument leaves open the existence of a 47-term algorithm with fewer retained terms.
