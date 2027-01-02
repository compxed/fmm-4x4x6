# Column layers with shared left forms

[Construction](README.md) · [Family parameters](families.csv) · [Cost profiles](profiles.csv) · [Subspace geometry](GEOMETRY.md)

Write $R(a,b,c)$ for the minimum number of ordered bilinear products over $\mathbb Q$ for multiplying an $a\times b$ matrix by a $b\times c$ matrix. Set $R(a,b,0)=0$. Any explicit algorithms of the indicated shapes give valid costs on the right of the bounds below.

## Keeping the left forms fixed

Fix a list of linear forms $X_1,\ldots,X_n$ on $a\times b$ matrices. A layer of width $s$ consists of an index set $I$ and pairs $(Y_i,W_i)$ for $i\in I$ such that

$$
AB=\sum_{i\in I} X_i(A)Y_i(B)W_i
$$

for every $A\in\mathbb Q^{a\times b}$ and $B\in\mathbb Q^{b\times s}$. The coefficient matrices of $Y_i$ have shape $b\times s$ and the output matrices $W_i$ have shape $a\times s$. Each index labels a particular term, even if its left form is repeated.

Start from a full layer of width $c$ with all $n$ indices. Choose $P,Q\in\mathbb Q^{s\times c}$ with $PQ^\mathsf T=I_s$. Apply the full algorithm to $A,BP$ and multiply its output by $Q^\mathsf T$. Since $(ABP)Q^\mathsf T=AB$, the projected coefficients $Y'_i=Y_iP^\mathsf T$ and $W'_i=W_iQ^\mathsf T$ give a valid layer. Discard zero terms.

Suppose $\sum_i d_i X_i\otimes W'_i=0$ with $d_j=1$. Remove index $j$ and replace $Y'_i$ by $Y'_i-d_iY'_j$ for all other indices. The change in the sum is $-Y'_j(B)\sum_i d_iX_i(A)W'_i=0$ over $\mathbb Q$. In the ordered interpretation, each scalar on the left input stays to the left of the right input. Equivalently, the change in the ordered tensor is zero coefficient by coefficient. A dependence among $X_i\otimes Y'_i$ instead allows the same operation on the $W'_i$.

Both operations keep the surviving $X_i$ unchanged. Recheck for zero terms and dependencies after a reduction. The two initial nullities cannot in general be added, since an elimination on one side changes the coefficients on the other.

## The layer theorem

Take any finite nonempty stack of layers with the same $a,b$ and **the same indexed left forms**. Write $s_j,I_j$ for their widths and active sets. Let $d_i$ be the number of layers in which index $i$ is active. For all positive integers $u,t$,

$$
\boxed{R\left(au,bt,\sum_j s_j\right)\le\sum_{i=1}^{n}R(u,t,d_i).}
$$

**Proof.** Partition the left input into a $u\times t$ array of $a\times b$ blocks $A_{ph}$. Partition the right input into blocks $B_{hj}$ of size $b\times s_j$. For each index $i$ multiply the $u\times t$ matrix with entries $X_i(A_{ph})$ by the $t\times d_i$ matrix with entries $Y_{ij}(B_{hj})$, keeping only columns $j$ with $i\in I_j$. Skip a width of zero.

For every retained column, multiply entry $(p,j)$ of this small product by the output matrix $W_{ij}$ and add it to block $(p,j)$ of the result. The accumulated block equals

$$
\sum_{i\in I_j}\left(\sum_{h=1}^t X_i(A_{ph})Y_{ij}(B_{hj})\right)W_{ij}
=\sum_{h=1}^t A_{ph}B_{hj}.
$$

The equality is the layer identity separately for each $h$. Each small multiplication costs at most the corresponding summand in the bound. The construction uses only linear maps before and after the ordered products. This proves the theorem.

## One short width

Use $v$ full layers and $k$ copies of a layer of width $s$ on $r$ active indices. The theorem gives

$$
R(au,bt,cv+ks)\le(n-r)R(u,t,v)+rR(u,t,v+k).
$$

This holds for all nonnegative $v,k$ with $v+k>0$. Each row in [families.csv](families.csv) instantiates this inequality. The columns `inactive` and `active` give the two multipliers. With any fixed inner algorithms of costs $r_0,r_1$, removing one more index from the short layer saves $r_1-r_0$ expanded products.

For the 40-term $\langle3,3,6\rangle$ scheme the certified pairs $(s,r)$ are $(2,17),(3,24),(4,31),(5,36)$. In particular,

$$
\begin{aligned}
R(3u,3t,6v+4k)&\le 9R(u,t,v)+31R(u,t,v+k),\\
R(3u,3t,6v+5k)&\le 4R(u,t,v)+36R(u,t,v+k).
\end{aligned}
$$

At $u=t=4,v=3,k=1$, the inner algorithms cost 38 and 48. These two inequalities give 1,830 for $\langle12,12,22\rangle$ and 1,880 for $\langle12,12,23\rangle$. The [projection check](edge.py) recovers the two short layers from the [specified maps](projections.json).

For $\langle2,4,5\rangle$ take $n=32,s=2,r=14$. The choice $u=2,t=4,v=4,k=1$ gives $18\cdot26+14\cdot32=916$ for $\langle4,16,22\rangle$.

## Two short widths

Let two short layers of widths $s_1,s_2$ have active sets of sizes $r_1,r_2$ with intersection size $h$. Take $k_1,k_2$ copies in addition to $v$ full layers. With $F(x)=R(u,t,x)$, the four possible memberships give

$$
\begin{aligned}
R(au,bt,cv+k_1s_1+k_2s_2)\le{}&
(n-r_1-r_2+h)F(v)\\
&+(r_1-h)F(v+k_1)+(r_2-h)F(v+k_2)\\
&+hF(v+k_1+k_2).
\end{aligned}
$$

The two widths can be equal. For the integer $\langle2,3,4\rangle$ block, the two width-three layers `i2x3x4_20:012/3a` and `i2x3x4_20:012/3b` each use 15 of 20 indices. Exactly ten are shared. Their union has size 20, so for $k_1=k_2=k$ the bound becomes

$$
R(2u,3t,4v+6k)\le10R(u,t,v+k)+10R(u,t,v+2k).
$$

At $u=2,t=5,v=5,k=1$ the cost is $10\cdot47+10\cdot55=1020$ for $\langle4,15,26\rangle$. All coefficients in this example are $0,\pm1$.

## Sums, axis order and coefficient rings

A split of a row or column dimension concatenates two output blocks. A split of the contracted dimension adds their outputs. In each case the two lists of bilinear terms, embedded at the appropriate offsets, give a valid upper bound equal to the sum of the two costs. The [profiles](profiles.csv) record the zero-based split axis, the cut and both component formats.

For a permutation of the dimensions, view the ordered coefficient identity as the trilinear tensor with support $(i,j),(j,\ell),(\ell,i)$. Relabel its three index sets and transpose any reversed pair of indices. The resulting coefficient identity is that of the permuted format. In evaluating the new scheme the new left input is always multiplied by the new right input, in that order.

For every family the [certificates](recipes.json.xz) include the full outer block and the active indices, right forms and output matrices of each short layer. [families.py](families.py) tests their identities on the entire tensor basis, including zero coefficients. It checks the supports and the cost profiles using exact rational arithmetic. The theorem then applies to any allowed layer multiplicities, without an upper limit on the dimensions. The full coefficient check for each published instance is independent of these certificates.

The formulas over $\mathbb Q$ specialize to rings in which the scalar denominators are centrally invertible. The family denominator in [families.csv](families.csv) covers the outer and short layers. Include the inner algorithms' denominators too, or use the final common denominator in [results.csv](results.csv) for the expanded scheme. These are upper bounds. The extremal statements in the [geometric proof](GEOMETRY.md) concern a fixed linear projection problem.
