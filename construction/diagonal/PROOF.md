# Pairing diagonal corrections in unequal cyclic windows

[Coefficients and reconstruction](README.md) · [Window identity](../window_cuts/UNEQUAL.md) · [Generator](assemble.py)

Let $R(a,b,n)$ denote the tensor rank over $\mathbb Q$ of the ordered product of an $a\times b$ and a $b\times n$ matrix. Throughout, $a\ge 1$. Each multiplication evaluates a form in the first input times a form in the second input, in that order. All changes of basis and permutations below act on coefficients.

## Bounds

For $b\ge a+3$, one pair gives

$$
\boxed{R(a,b,2b-1)\le (a+1)b^2-3b+2+R(a,2,b-1).}
$$

For $b\ge a+5$ and $1\le t\le b-3$, two pairs give

$$
\begin{aligned}
R(a,b,2b-3)\le {}&(b-4)((a+1)(b+1)-2)+a(b+4)\\
                 &+R(a,4,t)+2R(a,2,b-1-t).
\end{aligned}
$$

More generally let $r$ be even, $2\le r<b-a$, $1\le t\le b-r+1$, and put $R(a,2,0)=0$. Then

$$
\boxed{\begin{aligned}
R(a,b,2b+1-r)\le {}&(b-r)((a+1)(b+1)-2)+a(b+r)\\
                   &+R(a,r,t)+\tfrac r2 R(a,2,b-1-t).
\end{aligned}}
$$

For one pair take $r=2,\ t=b-1$. For two pairs take $r=4$. Any known upper bounds for the smaller products can be substituted on the right.

## The boundary tensor

Use [Sections 1 to 5 of the unequal-window proof](../window_cuts/UNEQUAL.md) through the prefix change of coordinates in Section 5. The cycles have lengths $L=b-r$ and $b+1$, so the output width is $2b+1-r$. The short frame exists since $L>a$. For example, take $L$ points with distinct rational parameters on the moment curve. For the long frame take the standard basis followed by its negative sum.

The $L$ shared stages use $L((a+1)(b+1)-2)$ products. The [shared implementation](../window_cuts/unequal.py) returns the following remaining tensor from `stages`. Here $x_i$ is $x'_i$ in Section 5.

$$
\sum_{i,j} x_i v_{ij} w_{ij}
+\sum_{i,s,j}Y_{is} z_{sj} w_{ij}
+\sum_{i,s}Y_{is}(v_{is}+z_{ss})g_i .
$$

Indices run over $1\le i\le a,\ 1\le j\le b,\ 1\le s\le r$. The $x,Y$ are left forms, the $v,z$ are right forms and the $w,g$ are output vectors. These vectors may be dependent. Any linear output map can be folded into the coefficients of a smaller multiplication.

## Giving two entries the same output

Fix $i$ and suppress it. Pair $1$ with $2$, $3$ with $4$, and so on. Write $p(s)$ for the partner of $s$ and $h_s=z_{s,p(s)}$. For each $s$ spend two products on

$$
(x-Y_s)v_s w_s
+Y_s(v_s+z_{ss}-h_s)(w_s+g).
$$

For $j>r$ spend one product on $xv_j w_j$. The total over all rows is $a(b+r)$. Expanding the first two products gives

$$
xv_s w_s+Y_s z_{ss}w_s+Y_s(v_s+z_{ss})g-Y_s h_s(w_s+g).
$$

Consequently the off-diagonal entry $Y_s h_s w_{p(s)}$ and the correction now have the common weight $w_s+w_{p(s)}+g$. The partner has exactly the same weight. With one pair the entire remainder is $Y\widetilde Z$ with

$$
\widetilde Z=
\begin{pmatrix}
 z_{12}&z_{13}&\cdots&z_{1b}\\
 z_{21}&z_{23}&\cdots&z_{2b}
\end{pmatrix}.
$$

Its first output column uses $w_1+w_2+g$ and the others use $w_3,\ldots,w_b$. This costs $R(a,2,b-1)$. Adding the first two counts and simplifying proves the first formula.

## Sharing columns across pairs

Set $d=g+\sum_{j=1}^r w_j$. For each pair write its weight as $d$ minus all first-$r$ outputs outside that pair. The remainder for row $i$ becomes

$$
\sum_{s=1}^r Y_s\left(
 h_s d+
 \sum_{\substack{1\le j\le r\\j\notin\{s,p(s)\}}}(z_{sj}-h_s)w_j+
 \sum_{j=r+1}^b z_{sj} w_j\right).
$$

All rows of the right factor now share $b-r+1$ output columns, namely $d,w_{r+1},\ldots,w_b$. Choose $t$ of these for an $a\times r$ by $r\times t$ multiplication. Each pair still needs the $r-2$ columns outside itself in the first sum and $b-r+1-t$ unused common columns. Their total is $b-1-t$. Each of the $r/2$ pairs thus requires one $a\times2$ by $2\times(b-1-t)$ multiplication. Summing the contributions proves the general bound.

The code takes $d$ first. The prefix change makes $\sum_{j=1}^r w_j$ telescope to the original first output. As in Section 5 of the window proof, the basis and its dual in the row coordinate occur in each smaller product only through $\sum_i p_i q_i^{\mathsf T}=I$. This permits the use of standard coordinates there.

For [4×7×13](plans/4x7x13.json), the count is $5\cdot38+4\cdot9+39=265$. For [5×10×19](plans/5x10x19.json) it is $8\cdot64+5\cdot12+71=643$. For [5×17×31](plans/5x17x31.json) use $r=4,\ t=12$. The two side products have width 4, giving

$$
13\cdot106+5\cdot21+168+2\cdot32=1715.
$$

## Exact rank of the isolated two-row problem

Consider multiplying an $a\times2$ matrix by a $2\times b$ matrix with $z_{11}=z_{22}=0$, all other entries independent. Over any field $F$, for $b\ge2$ its rank is exactly

$$
2a+R_F(a,2,b-2).
$$

Direct evaluation of the first two columns followed by a full multiplication proves the upper bound. The $2a$ entries of these columns are distinct monomials, hence linearly independent bilinear forms. In any decomposition the output vectors projected to these columns must span their $2a$-dimensional output space. Choose $2a$ terms whose projections are a basis and quotient the whole output space by the span of their unprojected vectors. This kills the chosen terms. The subspace supported on the remaining columns injects into the quotient, since its intersection with that span is zero. Set $z_{12}=z_{21}=0$. A full product of width $b-2$ survives in the quotient and a linear left inverse recovers it. The remaining terms therefore number at least $R_F(a,2,b-2)$.

This explains the timing of the change to $v_s+z_{ss}-h_s$. It uses the freedom still present in the boundary correction before the two-row problem is isolated.

## Integer coefficients

When $a+1$ divides $L$, take repetitions of $e_1,\ldots,e_a,-\sum_i e_i$ for the short cycle. The long cycle is one such simplex in dimension $b$. Every consecutive basis is unimodular and the circuit coefficients are units. The boundary basis $p_i$ is a unit triangular change of a consecutive basis. All dual coordinates, prefix changes and paired corrections are integral. With integer schemes for the smaller products, this proves the corresponding integer upper bounds under that sufficient divisibility condition.

The published coefficient class is checked from each final file, including any rescaling. If its least common denominator is $D$, the rational identity is an identity over $\mathbb Z[1/D]$ by injectivity into $\mathbb Q$. Its coefficients act centrally in every unital ring in which $D$ is invertible.

## Restrictions, compositions and simplification

The following operations apply to any compatible scheme. The plans record their particular instances.

* **Inner dimension.** For $(b-1)\times b$ matrices $P,Q$ with $P Q^{\mathsf T}=I_{b-1}$, substitute $A P$ and $Q^{\mathsf T}B$ for the two inputs. The transformed factors are $UP^{\mathsf T}$ and $QV$. In [the restriction code](project.py) labels start at zero. Cut 0 deletes coordinate 0 on both sides. Cut 2 deletes coordinate 2, using rows $e_0-e_2,e_1-e_2,e_3,\ldots$ for $P$ and $e_0,e_1,e_3+e_0+e_1+e_2,e_4,\ldots$ for $Q$. Pairwise dot products give the required identity. Delete terms with a zero factor.
* **Linear dependencies.** Given $\sum_j c_j U_j\otimes V_j=0$ and $c_p=1$, drop term $p$ and replace $W_j$ by $W_j-c_j W_p$ for $j\ne p$. The removed tensor is exactly the zero relation tensored with $W_p$. The same argument applies after a cyclic permutation. Each relation is checked before use.
* **Changes of basis and flips.** Operation `B` applies a shear and its inverse transpose on a contracted axis. For `F`, replace $V_i$ by $V_i+sV_j$ and $W_j$ by $W_j+tW_i$. The change equals $(sU_i+tU_j)\otimes V_j\otimes W_i$, which vanishes by the recorded condition. A common rescaling of the three factors of a term with product one also preserves the tensor.
* **Sums and seven products.** Splitting one dimension adds the two product counts. For a two-way split on all three axes pad the smaller parts with zeros, then apply one of the rank-seven identities in [compositions.json](compositions.json). For each term and each contracted axis, take the smaller of the two maximum active lengths on the incident factors. Every index beyond this length has a zero on at least one side. Thus the term uses only a product of the three truncated dimensions. Sum the seven costs, remove zero terms and apply the recorded relations. [The composition code](combine.py) implements these steps.

The bounds concern bilinear product counts. Full rank of the three pairwise families in a file rules out another elimination of the stated linear type on that file. It gives no general lower bound for a different decomposition.
