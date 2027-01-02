# Projecting groups and combining boundary relations

[Examples](results.csv) · [Family parameters](families.csv) · [Boundary corrections](boundary.csv) · [Grid directions](DIRECTIONS.md)

Write $R(a,b,c)$ for the minimum number of ordered bilinear products over $\mathbb Q$ for an $a\times b$ matrix times a $b\times c$ matrix. Set the cost to zero when any dimension is zero. The inequalities below are upper bounds. The measured costs on the right use specific algorithms.

## Grouping projected terms

Orient the outer scheme as $\langle p,d,q\rangle$. Write its terms as $(U_i,V_i,W_i)$, with the output matrix in $p\times q$ order. Partition them by proportional output matrices, writing $W_i=c_i W_G$ in each group $G$.

A short middle layer of size $m$ uses two $m\times d$ matrices $P,Q$ with $PQ^{\mathsf T}=I_m$. Its group cost in inner coordinates is

$$
b_G=\operatorname{rank}
\left(\sum_{i\in G}c_i\,
\operatorname{vec}(U_iP^{\mathsf T})
\operatorname{vec}(QV_i)^{\mathsf T}\right).
$$

A rank factorisation gives $b_G$ pairs of forms. Computing the rank **after summing** accounts for dependencies between the projected terms. Write $k_G$ for the corresponding rank of the full layer, taking both maps to be identities. The factors from $t$ full layers and a short layer have disjoint middle coordinates. Concatenating the lists gives $k_G t+b_G$ pairs.

Add a short layer of size $\ell$ on the left and one of size $r$ on the right. On each of these axes apply one map to the input factor and the dual map to the output, again with product against the transpose equal to the identity. Let $x_G,z_G$ be indicators for retaining the left and right short layers. An absent layer contributes zero. A layer can also be dropped when it kills the entire group on the input side or kills its output direction.

For all nonnegative integers $u,t,v$ with positive target dimensions,

$$
R(pu+\ell,dt+m,qv+r)
\le \sum_G R(u+x_G,k_G t+b_G,v+z_G).
$$

Indeed, the smaller product chooses the left and right layers at its output and contracts matching positions of the concatenated list. Expanding each rank factorisation recovers the projected outer terms for every triple of layers. Summing the groups recovers the outer multiplication tensor on that triple because the two maps on each axis preserve its Kronecker delta. Finally sum over the middle layers. The left input always precedes the right input.

The [family file](families.csv) gives the outer dimensions, residual sizes and one example per row. Each tuple `[n,x,k,b,z]` in `groups` contributes $nR(u+x,kt+b,v+z)$. The [calculator](families.py) recomputes these ranks from the actual [dual maps](recipes.json.gz). Rows with the same parameters can yield the same formula.

For example, select positions 0, 4, 5, 6, 7 in the middle axis of the 51-term $\langle2,8,4\rangle$ scheme. Of the 24 pairs, 18 have projected rank one and six have rank two. The other three groups are singletons. This proves

$$
R(2u,8t+5,4v)\le
18R(u,2t+1,v)+6R(u,2t+2,v)+3R(u,t+1,v).
$$

At $(u,t,v)=(2,2,4)$ this gives $18\cdot32+6\cdot39+3\cdot20=870$ for $\langle4,16,21\rangle$. A separate example uses groups of five, three and two terms from the [55-term input](../seeds/2x3x11_55.txt). At $\langle7,10,13\rangle$ its four small formats cost $9\cdot32+4\cdot40+2\cdot58+47=611$.

## One short axis

Fix the 40-term $\langle3,6,3\rangle$ scheme in the [recipes](recipes.json.gz). Let $u,t,v$ be positive integers. Use an algorithm of cost $r_0$ for $\langle u,t,v\rangle$ and a fixed one of cost $r_1$ for $\langle u,t,v+1\rangle$. In the second algorithm choose one output column for the boundary and let $e$ be the nullity of the columns $U_i\otimes W_i$ after deleting that output column from every $W_i$.

Add a layer of width $s$ to the $v$ full right layers. For $s=1$, use the input row $(1,0,0)$ and output row $(1,1,1)$. For $s=2$, use input rows $(1,0,0),(0,1,0)$ and output rows $(1,0,-1),(0,1,0)$. Both pairs satisfy the duality condition.

Let $h$ be the number of outer terms using the boundary. Among these terms let $D$ be the nullity of the pairs $X_g\otimes W'_g$, where $X_g$ is the outer left form and $W'_g$ is the output direction on the short layer alone. [Exact elimination](boundary.py) gives $(h,D)=(24,6)$ at $s=1$ and $(36,5)$ at $s=2$. Then

$$
R(3u,6t,3v+1)\le16r_0+24r_1-6e,
$$

$$
R(3u,6t,3v+2)\le4r_0+36r_1-5e.
$$

Use the same coefficients and the same boundary column for all $h$ copies of the larger block. A relation in the inner kernel kills the contribution on the complete layers. On the boundary it leaves a common vector tensored with $X_g\otimes W'_g$, up to a fixed permutation of coordinates. A relation among the outer pairs kills that remainder. Products of the two bases of relations are independent in the space of coefficients indexed by $(g,i)$. This gives at least $De$ relations among the expanded pairs.

To see the cost implication, solve the relations for pivot pairs. When $U_i\otimes W_i=\sum_j c_j U_j\otimes W_j$, replace $V_j$ by $V_j+c_j V_i$ and remove term $i$. Use the same rule cyclically on the other two types of pair. If a third factor becomes zero, that product also disappears.

For $\langle7,24,27\rangle$ we have $e=14$ and $D=6$. The guaranteed saving is 84. For $\langle9,24,25\rangle$ the formula gives 3,036 and the third-factor update removes six more terms.

## Two short axes

For $\langle3u,6t+1,3v+1\rangle$ use the same right maps as for $s=1$. The short middle layer uses

$$
P=(8,0,0,1,8,1),\qquad Q=(1/16,1/2,1/2,0,1/16,0).
$$

Their pairing is one. Let $r_{ij}$ be the cost of the chosen $\langle u,t+i,v+j\rangle$ algorithm. The two algorithms with $j=1$ must use the same output position for the boundary column.

For each of those two algorithms, take the span of $U\otimes W$ and intersect it with the coordinate subspace supported on the boundary output column and the first $t$ input columns. The resulting spaces $E_0,E_1$ use the same coordinates. Write $e=\dim E_0$ and $j_*=\dim(E_0\cap E_1)$. Then

$$
R(3u,6t+1,3v+1)\le
10r_{00}+21r_{01}+6r_{10}+3r_{11}-3(e+j_*).
$$

Among the 24 groups using the output boundary there are six relations supported on disjoint sets of four groups. The first three use only $r_{01}$ blocks. Each of the remaining three also uses one $r_{11}$ block. The list `FOUR` in [the checker](boundary.py) gives the signed group indices, counted from zero. The checker verifies these relations on the full middle coordinates and the short output layer. The first three relations can use any image in $E_0$. Each of the other relations needs a common image of both block types. Lift a basis of each image space to the appropriate coefficient vectors. Their independence within each relation and the disjoint supports across relations give $3(e+j_*)$ independent eliminations.

For $\langle9,25,25\rangle$, $e=6$ and $j_*=4$. The 30 relations reduce 3,246 products to 3,216. Another six products vanish. For $\langle12,19,25\rangle$, $e=6$ and $j_*=3$ give $3282-27=3255$.

[Boundary corrections](boundary.csv) separates the guaranteed reduction from the final count. Any further cancellations are certified for those particular coefficients by [exact reconstruction](rebuild.py).
