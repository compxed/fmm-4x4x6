# Recovering the grid from projected pair ranks

This result concerns the [80-product scheme with denominator 6](../../schemes/variants/3x4x9_m80_Q.json.gz) recorded in [the input manifest](sources.csv). The [original construction](../../GRID.md) starts from interpolation nodes. Here the directions of maximal rank loss recover a grid from the coefficients alone.

## Classification for one column

Write $U_i$ for the left form and $W_i$ for its output matrix. Given a nonzero direction $z$ in the nine-dimensional column space, project each row of $W_i$ to the quotient by $\langle z\rangle$. Define

$$
e(z)=80-\operatorname{rank}
\left[\operatorname{vec}(U_i)\otimes\operatorname{vec}(\pi_z W_i)\right]_{i=1}^{80}.
$$

The 80 terms inside the brackets are columns. Directions are taken up to nonzero rational scale.

* For $\langle3,4,9\rangle$, **16 directions** have $e=6$, three have $e=5$ and all others have $e=4$.
* For $\langle4,3,9\rangle$ after interchanging the first two axes, **two directions** have $e=6$, nine have $e=5$ and all others have $e=3$.

In both orders the exceptional directions are precisely the row spaces of the rank-one $W_i$. The maximum occurs when the row space appears as many times as the first dimension. [The certificate](directions.py) checks this correspondence for these two orientations. It gives a short list of candidate columns for the [boundary construction](PROOF.md#one-short-axis).

## The 16 directions

Each string represents one vector in the coordinates of the input file. The symbols `+` and `-` stand for 1 and −1.

~~~text
+00000000  +00-00-00  000+00000  000000+00
+--000000  +0-0-+-++  0+000+0+0  0000+0+0-
0+0000000  000+-00+0  0+0+000+0  0000+0000
00+000000  00+00-00-  00000+000  00000000+
~~~

Multiply each vector by its sign in this array. Every row and every column then sums to zero.

~~~text
+ - - -
- + - +
- - + -
- + + +
~~~

The upper left $3\times3$ square is a basis. Sending those nine vectors to $e_i\otimes e_j$ gives the entire array as $f_i\otimes f_j$, with $f_1,f_2,f_3$ the standard basis vectors and $f_4=-f_1-f_2-f_3$. Thus the grid is the product of two projective frames. [The grid checker](grid_cuts.py) verifies the signed sums and independence exactly.

## Proof over the rationals

For dimensions $(a,b,9)$ set the right input to $B=e_k z^{\mathsf T}$ for $k=1,\ldots,b$. The resulting maps $A\mapsto A e_k z^{\mathsf T}$ are independent and vanish in the quotient. Their coefficient vectors give $b$ independent relations, so $e(z)\ge b$.

Choose coordinates with $z_h=1$. Let $H_j$ have columns $\operatorname{vec}(U_i)\otimes W_i[:,j]$. Up to row order the matrix in the definition of $e$ is

$$
A(z)=\operatorname{stack}_{j\ne h}(H_j-z_j H_h).
$$

Represent a rational direction by a primitive integer vector. Take $h$ to be the first entry nonzero modulo five and divide by that entry. All denominators, including those in the scheme, are now units modulo five. Rank can only decrease on reduction, so the nullity over the field of five elements bounds $e(z)$ from above.

[The finite enumeration](prime.cpp) visits all $(5^9-1)/4=488281$ projective points. At each branch it reuses the echelon form of the blocks already processed. The [counts](directions.txt) are as follows.

| Order | Nullity 3 | Nullity 4 | Nullity 5 | Nullity 6 |
|---|---:|---:|---:|---:|
| 3×4×9 | 0 | 488262 | 3 | 16 |
| 4×3×9 | 488270 | 0 | 9 | 2 |

For each exceptional point the lift $z_0$ with entries $0,1,-1$ has the same nullity $e_0$ over the rationals as modulo five. This is checked by exact elimination in [directions.py](directions.py). It remains to rule out other exceptional lifts in the same residue class.

Let $K$ and $C$ be the kernel and cokernel of $A(z_0)$ modulo five. For an eight-coordinate displacement $y$ put

$$
T(y)c=[\operatorname{stack}_{j\ne h}(-y_j H_h)c]\in C,\qquad c\in K.
$$

The checker constructs a basis of the space of maps $y\mapsto T(y)c$ as $c$ varies over $K$. Its dimension in every exceptional case is $e_0-b$. Next it checks that each nonzero linear combination of these basis maps, up to scale, has rank eight. Consequently their values at any fixed $y\ne0$ are independent, and $\operatorname{rank}T(y)=e_0-b$.

Write any other normalised rational lift as $z=z_0+5^k y$ with $k\ge1$ and $y$ nonzero modulo five. Choose a minor of size $80-e_0$ in $A(z_0)$ invertible modulo five. Clear its off-diagonal blocks by constant row and column operations with denominators prime to five. The remaining block at $z_0$ is exactly zero because we know the rational rank. At $z$, both off-diagonal blocks are divisible by $5^k$, so their contribution to the Schur complement is divisible by $5^{2k}$. Dividing that complement by $5^k$ and reducing modulo five therefore gives the matrix of $T(y)$ in the induced bases. The rational rank increases by at least $e_0-b$, leaving $e(z)\le b$. Together with the lower bound this proves both classifications.

In [the certificate output](directions.txt), the five numbers following each direction are its modular and rational nullities, the rank of the full differential, the dimension of the space of maps and the minimum rank of a nonzero combination of those maps.

## Subspaces spanned by grid points

For every subset of the 16 points, [grid_cuts.py](grid_cuts.py) constructs a rational basis of the linear forms vanishing on its span. Reduced row echelon form identifies duplicates. Excluding the zero space and the whole space leaves **9,574** distinct subspaces.

When one through eight dimensions are removed, the respective maximum losses in pair rank are **6, 13, 21, 28, 38, 46, 57, 68**. For each width the program computes a lower bound on every projected rank modulo five, then exhibits a rational projection attaining the minimum by exact elimination. The number of minimisers in [the table](grid_cuts.csv) is a modular count. Witness identifiers start at zero among the 16 directions of nullity six in the first part of [directions.txt](directions.txt).

For instance, points 4 and 7 together account for 13 relations. This leaves 67 pairs for $\langle3,4,7\rangle$. These minima concern the pair ranks for the indicated projections of this one scheme. Other decompositions can have lower product counts.
