# Integer products on unequal layers

[Construction guide](README.md) · [Plans](plans.json) · [Implementation](layers.py)

## Construction

Consider a decomposition of a product with dimensions $(d_0,d_1,d_2)$. Write $F_{t,i}$ for the matrix of the $i$-th factor in term $t$. Indices of axes are cyclic modulo three. Factor $i$ has shape $d_i\times d_{i+1}$. The last factor pairs with the transpose of the output.

For a target axis of size $n_i$, split the coordinates into $\lfloor n_i/d_i\rfloor$ layers of width $d_i$ and, if needed, a final layer of width $n_i\bmod d_i$. For layer $h$ of width $r$, take two integer matrices $P_{i,h}$ and $Q_{i,h}$ of shape $r\times d_i$ satisfying

$$
P_{i,h}Q_{i,h}^{\mathsf T}=I_r.
$$

Use identity matrices for a full layer. For a shorter layer, one option is to use the same $r$ rows of the identity on both sides. Choosing different dual maps can make additional blocks vanish.

For each outer term $t$, form blocks

$$
D_{t,i,h,k}=Q_{i,h}F_{t,i}P_{i+1,k}^{\mathsf T}.
$$

Omit a layer $h$ on axis $i$ for this term if either $F_{t,i-1}P_{i,h}^{\mathsf T}=0$ or $Q_{i,h}F_{t,i}=0$. Let $s_{t,i}$ count the remaining layers on axis $i$. If any count is zero the term makes no contribution.

Choose a scheme for $\langle s_{t,0},s_{t,1},s_{t,2}\rangle$ with factors $B^{(t)}_{u,i}$. For each of its terms $u$, put the following matrix in block $(h,k)$ of factor $i$ of the combined term

$$
B^{(t)}_{u,i}[\bar h,\bar k]\,D_{t,i,h,k}.
$$

The bars give the positions in the surviving lists. Fill the omitted blocks with zeros.

## Why this computes the product

Fix the two coordinate indices of each of the three tensor factors. First sum over $u$. The inner identity enforces equality of the two layer labels on each contracted axis. If an omitted layer would have satisfied those equalities, at least one incident block is zero by the omission rule. We can thus extend the inner identity to all layer labels before summing over $t$.

Now the three layer labels are fixed, and their maps are independent of $t$. Summing over $t$ applies the outer identity. Along each matched axis the remaining contraction is $P_{i,h}Q_{i,h}^{\mathsf T}=I_r$. This enforces equality of the within-layer coordinates as well. Together the six equalities on layers and internal coordinates give the three Kronecker deltas for the full matrix product.

The argument permits a different inner scheme for every outer term. Permuting an inner coordinate on both incident factors preserves the inner identity. Such permutations can place a sparse inner factor entirely inside zero blocks. Discarding that product is then exact.

## Pair elimination

Treat the factors $U_t,V_t,W_t$ as vectors. Suppose an integer relation is known with unit coefficient at $p$,

$$
U_p\otimes V_p + \sum_{j\ne p}c_j U_j\otimes V_j = 0.
$$

Delete term $p$ and replace $W_j$ by $W_j-c_j W_p$ for the other terms. The difference is the displayed relation tensored with $W_p$, hence zero. The same argument applies to the other two pairs. Remove any terms whose remaining factor has become zero and repeat. All operations use integer coefficients and preserve the order of the two inputs.

The [reconstruction code](rebuild.py) checks each stored relation over the integers using [the elimination routine](../diagonal/project.py). The [independent verifier](verify.py) can check all three final pair ranks modulo $1\,000\,000\,007$. Full column rank modulo this prime gives a nonzero minor over the rationals. It rules out further direct pair elimination on that specific decomposition. It does not imply a lower bound for other decompositions.

## Worked example

For $\langle9,22,27\rangle$, use the 54-product outer scheme `3x4x6_54s` in order $(3,6,4)$. The three axes split as $3+3+3$, $6+6+6+4$ and $4+4+4+4+4+4+3$. Select coordinates $(0,1,2,4)$ on the last layer of the second axis and $(1,2,3)$ on the last layer of the third.

The surviving sizes yield 35 copies of $\langle3,4,7\rangle$, 13 of $\langle3,3,7\rangle$, four of $\langle3,4,6\rangle$ and two of $\langle3,3,6\rangle$, up to permutation. Their total cost is

$$
35\cdot64+13\cdot49+4\cdot54+2\cdot42=3177.
$$

The $W\otimes U$ columns admit fourteen independent relations. Eliminating their pivots yields [3,163 products](../../schemes/integer_layers/9x22x27_m3163_ZT.json.gz) with all three factors over $\{-1,0,1\}$.
