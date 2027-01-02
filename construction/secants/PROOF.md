# How to choose a direction for a short layer

[Constructions](README.md) · [Reduction log](reductions.csv) · [Rational maximisers](maxima.txt)

## A lower bound from rank-one outputs

Write an ordered bilinear algorithm for $\langle a,b,c\rangle$ as

$$AB=\sum_{i=1}^{n} U_i(A)V_i(B)W_i.$$

For a direction $z$ in $\mathbb Q^c$, project each row of $W_i$ to the quotient by $\langle z\rangle$. Write $\pi_z$ for this projection and set

$$e(z)=n-\operatorname{rank}
\left[\operatorname{vec}(U_i)\otimes\operatorname{vec}(\pi_z W_i)\right]_{i=1}^n.$$

Each term gives a column. We want a large nullity because a relation among pairs allows us to eliminate a product by changing only the third factor.

**Proposition.** Suppose $a>1$ and exactly $m$ output matrices have rank one with row space $\langle z\rangle$. Then

$$e(z)\ge b+m-\lfloor m/a\rfloor.$$

**Proof.** Substitute $B=yz^{\mathsf T}$. The vectors $(V_i(yz^{\mathsf T}))_i$ span a space of dimension $b$ since $y\mapsto(A\mapsto Ayz^{\mathsf T})$ is injective. These vectors belong to the projected kernel. The $m$ coordinate vectors for the specified rank-one outputs also lie in that kernel.

If the two subspaces intersect in dimension $h$, there is an $h$-dimensional subspace of vectors $y$ for which those $m$ terms suffice to produce $Ayz^{\mathsf T}$. Read a column with a nonzero coordinate of $z$. All $a$ entries of $Ay$ then lie in the span of the same $m$ left forms. For a basis of the $h$-dimensional subspace this gives $ah$ independent forms, since different rows of $A$ use disjoint variables. Thus $ah\le m$. The sum of the subspaces has dimension $b+m-h$, proving the bound.

## Establishing the generic nullity

Put the last output coordinate in its own tensor factor. Let $S$ be the span of the unprojected pairs and put

$$F=\{T\mid T\otimes e_j\in S\text{ for every }j\}.$$

When the unprojected columns are independent, $e(z)$ is exactly the dimension of $\{T\mid T\otimes z\in S\}$. This contains $F$, and $\dim F\ge b$ by the substitution above. The [survey checker](check_scan.py) verifies independence by full column rank modulo 1,000,000,007. It also checks that all denominators used in reduction are units.

In 804 orientations a probe with modular nullity $b$ proves the minimum. In the other 90 the checker computes $F$ over the rationals by intersecting the spaces for the coordinate axes. Its dimension equals the smallest modular nullity observed. This certifies the minimum, which is the generic value because a nonzero minor remains nonzero on a Zariski open set.

When $\dim F>b$, for each rank-one direction we look for a term $W_i=x_i z^{\mathsf T}$ with $U_i\otimes x_i\notin F$. Such a term increases the dimension by at least one. The checker falls back to exact elimination if necessary. For each orientation with rank-one outputs it also certifies a rational candidate achieving the largest modular nullity in the sample, using either the proposition or exact elimination.

## Finding intersections

Take the distinct row spaces of the rank-one outputs as projective points. Each pair spans a projective line. For a fixed line the [secant algorithm](secants.py) groups the other points by their images in the quotient by its two-dimensional vector space. Two points in the same group span a line meeting the fixed one. Count each distinct line once and discard intersections already among the starting points.

### The four body diagonals

In case `add162_3x3x8_55:201` the six points for $\langle8,3,3\rangle$ are

$$e_1,\ e_2,\ e_3,\ e_1+e_3,\ e_2+e_3,\ e_1-e_2.$$

Each has $e=7$. The first intersections give $(1,1,1)$, $(1,-1,-1)$ and $(1,-1,1)$, each with $e=9$. Join $e_1$ to $(1,-1,1)$ and $e_3$ to $(1,1,1)$. Their intersection $(1,1,-1)$ is the fourth maximiser. It also lies on the line through $e_2$ and $(1,-1,-1)$. These four points are the body diagonals of a cube. All other rational directions outside the ten listed points have $e=6$.

### The inner blocks of sizes 4×4×4 and 4×4×6

In each of the six tested orientations of these blocks listed in [the certificate](maxima.txt), each rank-one direction occurs four times and has $e=7$. There are eight such directions for the 48-product block and twelve for the 72-product blocks. Two and three further points, respectively, have $e=8$. Each lies on four secants and belongs to four distinct rank-two row spaces, each occurring twice. Every other rational point has $e=4$.

For `j4x4x4_m48_Q:012` the maxima are $e_2,e_4$. For `j4x4x6_m72_Q:012` they are $e_1-e_5,e_2+e_4,e_3-e_6$. In the variant `vj4x4x6_m72_Q:012` they are $e_1,e_4,e_6$. The subscripts in these formulas start at one.

## Certifying maximisers over the rationals

The [checker](maxima.py) applies the [one-column lifting argument](../boundary_geometry/DIRECTIONS.md#proof-over-the-rationals) to the [oriented blocks](geometry.json.gz). For each output column $j$ let $H_j$ have columns $\operatorname{vec}(U_i)\otimes W_i[:,j]$. Write any rational point as a primitive integer vector. Divide by the first coordinate $z_h$ nonzero modulo the chosen prime $p$. In this chart the matrix of the projection is

$$A(z)=\operatorname{stack}_{j\ne h}(H_j-z_jH_h).$$

Use $p=3$ for the 4×10×7 and 4×8×9 cases and $p=5$ elsewhere. Rank can only decrease on reduction. The [finite enumeration](census.cpp) visits all $(p^c-1)/(p-1)$ points, giving an upper bound on the rational maximum. For each finite maximiser, exact elimination confirms a rational lift $z_0$ with the same nullity $e_0$.

Any other normalised lift of that point has the form $z=z_0+p^k y$ with $k\ge1$ and $y$ nonzero modulo $p$. Write $K,C$ for the kernel and cokernel of $A(z_0)$ modulo $p$. Define

$$T(y)u=[\operatorname{stack}_{j\ne h}(-y_j H_h)u]\in C,\qquad u\in K.$$

Choose a minor of size $n-e_0$ invertible modulo $p$. Use constant row and column operations to clear the off-diagonal blocks at $z_0$. The Schur complement there vanishes exactly by the rational rank computation. At the displaced point both off-diagonal blocks are divisible by $p^k$, so their product contributes a multiple of $p^{2k}$. Dividing the Schur complement by $p^k$ and reducing gives $T(y)$. The rational rank therefore increases by at least the rank of $T(y)$.

The [differential check](directions.py) confirms that $y\mapsto T(y)$ has rank $c-1$ at every maximiser, so no other lift is maximal. This proves completeness of the maximiser lists for the 15 cases. The numbers after `dist` in [the output](maxima.txt) count finite-field points. The following lines list the rational maximisers and count their first-round secants.

For the two 8×3×3 orientations and the six orientations of the 4×4×4 and 4×4×6 blocks the checker goes further. At each finite point above the generic level $g$ it checks equality of the rational and modular nullities and considers the maps $y\mapsto T(y)u$ as $u$ varies. Their span has dimension $e_0-g$. Every nonzero linear combination of a basis has rank $c-1$. Hence the basis maps evaluated at any fixed $y\ne0$ give $e_0-g$ independent images. Every other lift has exactly $g$ relations.

## A family bound for a short layer

Let an outer scheme of shape $(p,d,q)$ have $n$ terms. Use $u$ full left layers, $t$ middle layers, $v$ full right layers and a final right layer of width $s<q$. The input and output maps $P,Q$ on the short layer satisfy $PQ^{\mathsf T}=I_s$. Let $h$ be the number of outer terms with both projected right input and projected output nonzero on this layer. The other terms use the shorter inner product. Write $r_0,r_1$ for the costs at $(u,t,v)$ and $(u,t,v+1)$.

In the longer scheme make dual changes of input and output coordinates so that omitting the last output column kills direction $z$. Let $D$ be the nullity of the outer pairs of left input and projected output restricted to the $h$ terms. Then

$$R(pu,dt,qv+s)\le(n-h)r_0+h r_1-D e(z).$$

Indeed each inner relation kills the contributions on every full layer. On the last layer the remaining inner factor is common to the active outer terms, so an outer relation cancels it. Tensor products of bases of the two relation spaces give $D e(z)$ independent relations. Eliminating a dependent pair changes only the third factor. Additional pair relations and zero terms depend on the individual coefficients.

For ⟨20,24,31⟩ the formula gives $12\cdot38+158\cdot48-3\cdot8=8016$. The [reconstruction](rebuild.py) verifies all 32 pair eliminations and eight vanishing terms starting at 8,040, yielding 8,000. The 24 guaranteed eliminations are included in those 32.
