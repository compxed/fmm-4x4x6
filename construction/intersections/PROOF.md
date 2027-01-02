# Intersections of column layers

[Guide](README.md) · [Parametric formulas](profiles.csv) · [Small blocks](recipes.json.xz) · [Exact checks](../../VERIFICATION.md#layer-intersections)

Write $R(a,b,c)$ for the bilinear rank of multiplying an $a\times b$ matrix by a $b\times c$ matrix over $\mathbb Q$. For fixed positive integers $u,t$, choose any ordered schemes for the smaller products $\langle u,t,d\rangle$. Write $F(d)$ for their product counts, with $F(0)=0$. One may take $F(d)=utd$ whenever no better scheme is available.

## The layer bound

Fix $a,b$ and a finite list of schemes for $\langle a,b,s_j\rangle$. Call each scheme a layer. Normalize proportional left forms to common representatives $X_i$, moving the scalar into the right form. The identity for layer $j$ becomes

$$
AB=\sum_i \sum_{\ell=1}^{m_{ji}} X_i(A)\,Y_{ji\ell}(B)\,W_{ji\ell}.
$$

The **profile** of layer $j$ is the vector $(m_{ji})_i$. Its coordinates record multiplicities, so different terms of the same layer may use the same direction. Let $k_j$ be arbitrary nonnegative integers, not all zero. Then

$$
\boxed{R\left(au,bt,\sum_j k_js_j\right)\ \le\
\sum_i F\left(\sum_j k_jm_{ji}\right).}
$$

**Proof.** Partition the left operand into blocks $A_{ph}$ of size $a\times b$, with $1\le p\le u$, $1\le h\le t$. Divide the rows of the right operand into $t$ groups of size $b$. Partition its columns into $k_j$ groups of width $s_j$ for each $j$. Denote the block in row group $h$ and copy $c$ of layer $j$ by $B_{hjc}$.

For direction $i$ form two matrices of sizes $u\times t$ and $t\times d_i$, with $d_i=\sum_j k_jm_{ji}$. Their entries are

$$
(L_i)_{ph}=X_i(A_{ph}),\qquad
(H_i)_{h,(j,c,\ell)}=Y_{ji\ell}(B_{hjc}).
$$

Each occurrence contributes its own column, even when two occurrences come from the same layer. The product $L_i H_i$ costs $F(d_i)$. A missing direction costs zero. For each output block we now have

$$
\sum_{i,\ell} (L_i H_i)_{p,(j,c,\ell)}W_{ji\ell}
=\sum_h\sum_{i,\ell} X_i(A_{ph})Y_{ji\ell}(B_{hjc})W_{ji\ell}
=\sum_h A_{ph}B_{hjc}.
$$

The first equality uses distributivity and the second uses the layer identity. This proves the bound for all copy counts. No independence assumption on the columns of $H_i$ is needed.

A layer can be reoriented by applying the substitutions $A\mapsto PAQ^{-1}$ and $B\mapsto QB$, then multiplying the output by $P^{-1}$. These changes preserve its identity and can align its left forms with those of other layers. The [assembler](assemble.py) uses the already transformed coefficients and matches forms by dividing by their first nonzero coefficient. Sorting the final dimensions uses the symmetries of the matrix multiplication tensor. The resulting formulas always multiply an expression in the first input by one in the second.

All identities here preserve factor order. An expanded scheme with least common denominator $D$ works over any unital ring in which $D$ is invertible, since the scalar coefficients are central. The final coefficients determine this condition even when intermediate normalizations use more denominators.

## Reading the parametric formulas

For each distinct vector $z=(m_{1i},\ldots,m_{pi})$, let $h_z$ count how many directions have that vector. Grouping the bound by $z$ gives $\sum_z h_z F(z\cdot k)$. The [formula file](profiles.csv) records the dimensions $a,b$, layer keys in order, widths, copy counts, every $h_z$, and both linear width and product formulas. Its $u,t$ and `copies` give the example in the coefficient files. They can all vary. Multiple examples can share a formula.

For example, the four widths $8,7,4,3$ in the row for $\langle9,22,27\rangle$ have just two multiplicity vectors. For any nonnegative $v,x,y,z$ with positive total,

$$
R(3u,9t,8v+7x+4y+3z)
\le 17F(2v+x+y)+63F(2v+2x+y+z).
$$

The displayed format uses $u=t=3$ and one copy of each layer. It costs $17\cdot29+63\cdot40=3013$.

The [profile checker](profiles.py) derives all vectors from the exact factors. The [family checker](families.py) checks every block identity by expanding it over the rationals. Together with the layer bound this certifies the formulas for arbitrary repetitions. The [plans](plans.csv) also include ordinary sums. Splitting any axis of length $s$ at $p$ bounds the count by the sum of the two counts with lengths $p$ and $s-p$ on that axis. For the middle axis, add the two results. For an outside axis, concatenate them. Either operation is linear and costs no products.

## Why triple intersections matter

Suppose $N$ directions initially occur $v$ times each. Add three layers that use each of their active directions once, with supports $I,J,K$. Define $\Delta F(x)=F(x+1)-F(x)$. The cost is exactly

$$
\begin{aligned}
N F(v)&+(|I|+|J|+|K|)\Delta F(v)\\
&+(|I\cap J|+|I\cap K|+|J\cap K|)\Delta^2 F(v)\\
&+|I\cap J\cap K|\Delta^3 F(v).
\end{aligned}
$$

Indeed, a direction covered $q$ times contributes $F(v+q)=\sum_{r=0}^q \binom qr\Delta^r F(v)$. The binomial coefficient counts the $r$-fold intersections containing this direction. Summing proves the formula and extends it to any number of binary layers. At fixed lower-order intersection sizes, the sign of the next difference tells us whether increasing that intersection reduces the cost. The full multiplicity formula also covers nonbinary profiles.

## Two different layers of width three

Take layers `#0`, `#266` and `#270` of `3x4x8_75_ZT:012` in the [recipes](recipes.json.xz). The widths are 8, 3 and 3. Their individual counts are 75, 29 and 29. Here is their joint profile.

| Occurrences in the three layers | Number of directions |
|---|---:|
| (2,0,1) | 3 |
| (2,1,0) | 3 |
| (2,1,1) | 9 |
| (3,1,1) | 11 |
| (3,1,2) | 2 |
| (3,2,1) | 2 |

Each short layer omits three directions that occur twice in the full layer. The two omitted triples are disjoint. Each short layer also doubles two directions that occur three times in the full layer. Those pairs are disjoint as well. With one copy of each, the total multiplicities give

$$
R(3u,4t,14)\le 6F(3)+9F(4)+11F(5)+4F(6).
$$

For $u=7,t=4$, this gives $6\cdot63+9\cdot85+11\cdot104+4\cdot123=2779$. Among the ten short profiles in the [finite comparison](repeated.csv), the best repeated pair costs 2795. The different profiles save 16 products at the same widths. The same three layers give 1794 for $\langle9,14,24\rangle$, 2382 for $\langle14,16,18\rangle$ and 3407 for $\langle14,20,21\rangle$. The six rows of the table give the general cost at width $8v+3x+3y$ by taking the dot product of each row with $(v,x,y)$.

## Four profiles at width 25

Choose $a=2,b=4$ and widths $7+6+6+6$. The full layer has 45 terms. Each short layer has 39 terms. The [library](overlaps.json.xz) includes 36 distinct short profiles for this choice. Their order does not affect cost, so there are $\binom{38}{3}=8436$ triples with repetition.

For $u=t=4$, the minima using exactly one, two or three distinct short profiles are **1922, 1921 and 1920**. Short profiles 0, 8 and 23, numbered from zero in the library, attain 1920. Two directions occur twice, 25 occur four times, two occur nine times and four occur ten times. Thus

$$
R(2u,4t,25)\le 2F(2)+25F(4)+2F(9)+4F(10).
$$

At $u=t=4$ this is $2\cdot26+25\cdot48+2\cdot104+4\cdot115=1920$. The [enumeration](overlaps.py) checks each layer and each inner scheme, enumerates all triples, and checks that the actual coefficient recipe attains the stated cost.

## Four ways to omit one direction

The family `four` in [recipes.json.xz](recipes.json.xz) contains a $\langle2,3,4\rangle$ layer with 20 terms in 16 directions. Four directions occur twice and twelve occur once. Four $\langle2,3,3\rangle$ layers each use 15 of those directions exactly once, omitting a different one of the twelve singletons. For $v$ full layers and $k=x_1+x_2+x_3+x_4$ short layers this proves

$$
R(2u,3t,4v+3k)\le
4F(2v+k)+8F(v+k)+\sum_{j=1}^4 F(v+k-x_j).
$$

To allow at most $r$ distinct short profiles, set the last $4-r$ copy counts to zero. The expression is symmetric in the four counts. At fixed $v,k$ put $D_0(0)=0$ and $D_0(m)=+\infty$ for $m>0$. For $1\le l\le r$ and $0\le m\le k$ use

$$
D_l(m)=\min_{0\le x\le m}\left\{D_{l-1}(m-x)+F(v+k-x)\right\}.
$$

Inductively $D_l(m)$ minimizes the first $l$ summands when their copy counts sum to $m$. Every choice has a last count $x$, and every feasible $x$ occurs in the recurrence. Minimize $4F(2v+k)+(12-r)F(v+k)+D_r(k)$ over all nonnegative solutions of $4v+3k=s$.

| Format | $u,t$ | At most 1 | At most 2 | At most 3 | At most 4 | One minimizer $(v,x_1,x_2,x_3,x_4)$ |
|---|---|---:|---:|---:|---:|---|
| ⟨4,12,22⟩ | 2,4 | 707 | 706 | 705 | 705 | (1, 2,2,2,0) |
| ⟨18,25,28⟩ | 14,6 | 6911 | 6897 | 6883 | 6883 | (1, 2,2,3,0) |
| ⟨4,15,26⟩ | 2,5 | 1021 | 1020 | 1020 | 1020 | (5, 1,1,0,0) |
| ⟨8,9,25⟩ | 4,3 | 1124 | 1123 | 1123 | 1121 | (1, 1,2,2,2) |

For the first example, $3\cdot32+9\cdot45+4\cdot51=705$. The published coefficients for the first two rows use different partitions, $7+6+6+3$ and $7+6+6+3+3$, at those same costs. The last two rows illustrate what the restricted family can do. They do not replace any catalogue selection.

## Two chains of five layers

For $a=b=3$ take either `chain4` or `chain5` from the recipe file. The widths are $6,h,3,2,1$. Every multiplicity is zero or one and the supports are strictly nested. Their sizes in decreasing order are $40,r,24,17,9$, where $(h,r)$ is $(4,31)$ or $(5,36)$.

The width-one layer comes from nine of the 17 left forms whose dual basis consists of rank-one matrices. Indeed, if $X_i(D_j)=\delta_{ij}$ and $D_i=p_i q_i^{\mathsf T}$, then $Ab=\sum_i X_i(A)p_i(q_i^{\mathsf T}b)$ for every column $b$. These nine products use only directions already present in the width-two layer.

Taking respectively $v,k,l,m,n$ copies and subtracting adjacent support sizes gives

$$
\begin{aligned}
R(3u,3t,6v+hk+3l+2m+n)\le{}&
(40-r)F(v)+(r-24)F(v+k)\\
&+7F(v+k+l)+8F(v+k+l+m)\\
&+9F(v+k+l+m+n).
\end{aligned}
$$

For $u=t=3$ and $h=4$, counts $(4,0,1,1,0)$ give $16\cdot29+7\cdot36+17\cdot40=1396$ for $\langle9,9,29\rangle$. Counts $(4,1,1,0,0)$ give $9\cdot29+7\cdot36+24\cdot40=1473$ for $\langle9,9,31\rangle$. Each example uses part of the chain. The stored recipes realize the same costs with widths $12+9+6+2$ and $12+6+6+4+3$.

## Scope of the minima

The search used projected subspaces, elimination of linear dependencies, signed permutations and grouping of proportional forms. The minima above refer to the displayed families, the supplied finite libraries and fixed inner prices. The initial search for layers was heuristic. The upper bounds follow from exact identities, independently of how those layers were found. No claim of global optimality or priority is made.
