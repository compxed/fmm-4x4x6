# Two and three cuts in unequal cyclic windows

[Construction and coefficients](README.md) · [Generator](windows.py) · [Unequal window identity](../window_cuts/UNEQUAL.md)

Write $R(a,p,n)$ for the tensor rank of ordered matrix multiplication over $\mathbb Q$. Fix integers $a\ge 2$ and $1\le r\le p-a$. Put $b=p+1$, $L=b-r$ and $k=b+1$. The two bounds are

$$
\begin{aligned}
B&=(a+1)pL+(a-1)(p+1)+R(a,r,p),\\
R(a,p,2p+2-r)&\le B,\\
R(a,p,2p+1-r)&\le B-ar-L+1.
\end{aligned}
$$

The parameter $r$ counts the diagonal positions in the smaller product from [Section 5 of the unequal window identity](../window_cuts/UNEQUAL.md#5-a-smaller-multiplication-with-a-diagonal-correction). For $r=2d$ this gives $d$ pairs. Odd $r$ works as well. Any explicit upper bound on the smaller product may replace $R(a,r,p)$.

If $a+1$ divides $L$, repeat the $a$ standard vectors followed by their negative sum. Each consecutive basis is unimodular and the circuit coefficients are units. In this case an integer scheme for the smaller block gives integer schemes for both bounds. All transformations below act on coefficients and preserve the order of multiplication.

## The shared stages

Start with the decomposition in [Sections 1 to 5](../window_cuts/UNEQUAL.md), before pairing the boundary terms. The long cycle consists of the standard vectors $y_0,\ldots,y_{b-1}$ and $y_b=-\sum_{j=0}^{b-1}y_j$. Let $h_j$ denote the dual basis with $h_b=0$. The short cycle has positions $s=r+1,\ldots,b$ with vectors $x_s$ such that any $a$ of each $a+1$ consecutive vectors are independent. Since $L>a$, distinct rational points $(1,t,\ldots,t^{a-1})$ suffice.

The starting format is $\langle a,b,L+k\rangle$. Label the last axis by $e_s$ on the short cycle and $f_j$ on the long cycle. Put $e_t=0$ at the missing positions. For each shared stage $s$ take $a+1$ consecutive short endpoints $i$ starting at $s$ and $j=s,\ldots,s+b$ on the long cycle. Use integer lifts for intervals. With the prefix vectors and dual forms of [Section 3](../window_cuts/UNEQUAL.md#3-shared-stages), the three factors are

$$
\begin{aligned}
U_{sij}&=X_{s,i}y_s^T+x_s(Y_{s,j}-y_s)^T,\\
V_{sij}&=\beta_{s,j}F_{i,j}^T-\beta_{s,j+1}F_{i,j+1}^T,\\
W_{sij}&=H_{j,i^+}\alpha_{s,i^+}^T-H_{j,i}\alpha_{s,i}^T.
\end{aligned}
$$

Here $F_{i,j}-F_{i,j+1}=f_j$ and $H_{j,i}=-f_j^\vee+\sum_{t=j+1}^{i-1}e_t^\vee$, using oriented sums. In the cyclic convention the output matrix is $W^T$. Two corners per stage have $U=0$, leaving $(a+1)(b+1)-2$ products.

## Two cuts

Take $X=\sum_{s=0}^r y_s$ and $\eta=h_r-h_{r+1}$, so $\eta^T X=1$. If $J$ deletes coordinate zero, put

$$
P=J(I-Xh_0^T),\qquad Q=J(I-\eta X^T).
$$

Then $PX=Q\eta=0$ and $PQ^T=I_p$. Applying $U\mapsto UP^T$ and $V\mapsto QV$ therefore gives the ordered tensor with inner dimension $p$. Next delete $f_r$ and its dual $f_r^\vee$ on the column axis. The width becomes $L+k-1=2p+2-r$.

**Boundary.** Temporarily use one-based column numbers in the prefix formula of Section 5. The boundary is

$$
\sum_{i,j}\left(u'_i v_{ij}+\sum_{s=1}^r A_{is} z_{sj}\right)w_{ij}
+\sum_i\left(\sum_{s=1}^r A_{is}(v_{is}+z_{ss})\right)g_i.
$$

Each $u'_i$ contains $X$ and vanishes. Column $r+1$ of $z$ consists of $(h_s-h_0)f_r^T$, which vanish under the second cut. The first sum is now a single product of format $\langle a,r,b-1\rangle$ with linear substitutions. Its first axis can use the standard basis because the original basis occurs contracted with its dual. The second sum costs at most $ar$ products.

**Vanishing terms in the shared stages.** Return to zero-based indices and group products by $j\bmod k$. For label $r$, the two $F$ labels coincide after deleting $f_r$. The difference $\beta_{s,j}-\beta_{s,j+1}=h_{r+1}-h_r$ vanishes under $Q$, including at the end of the window starting at $s=r+1$. This removes $(a+1)L-1$ products since one corner was already omitted. At $s=r+1,\ i=s,\ j=b$ we also have $X_{s,i}=0$ and $Y_{s,b}-y_s=-\sum_{t=s}^b y_t=X$. This removes one more product.

## Equal sums of pairs of factors

Let $T_t$ be the sum of $W\otimes U$ over the shared stages and short endpoints with $j\bmod k=t$, using the projected factors. For now compare group $b$ with one group $0\le t<r$. We may take the lifts $j=b$ and $j=k+t$ in every shared stage. The difference $H_{k+t,i}-H_{b,i}$ is the fixed label $D=f_b^\vee-f_t^\vee$, since the intervening short positions are missing.

At fixed $s$, the part of $U$ independent of $i$ cancels in the sum because the extreme dual forms are zero. The change in the sum is therefore

$$
\sum_i \left[D(\alpha_{s,i^+}-\alpha_{s,i})^T\right]\otimes
              \left[X_{s,i}(P y_s)^T\right].
$$

Reindex the first term. Up to the common minus sign, the contraction on the short axis is
$\sum_i (X_{s,i}-X_{s,i^-})\alpha_{s,i}^T=I_a$ by Section 3. Thus the dependence on $s$ is linear through $P y_s$ alone. The total vanishes since $\sum_{s=r+1}^b P y_s=-PX=0$. This proves $T_t=T_b$.

Choose one product in group $t$ with middle factor $V_*$. Subtract $V_*$ from every middle factor of group $t$ and add it to every middle factor of group $b$. The change in the tensor is zero by $T_t=T_b$. The chosen product vanishes. Repeating for all $r$ groups preserves the pair sums because neither $U$ nor $W$ changes. The total count is at most

$$
L((a+1)(b+1)-2)-(a+1)L-r+ar+R(a,r,p)=B.
$$

## Third cut

On the column axis remove $e_b$ and the dual direction $G=\sum_{s=r+1}^b e_s^\vee$. Their pairing is one. Delete the last short coordinate in $V$. In $W$, subtract the last short coordinate from each other short coordinate and then delete it. Each $g_i$ contains $G$, so all $ar$ corrections disappear.

Shifting the lift of $j$ by one period changes $H_{j,i}$ by $-G$, now zero. Hence the difference relative to $H_{b,i}$ is independent of $s,i$ for every group $t\ne r,b$, even when the lift depends on the stage. The same telescoping calculation proves $T_t=T_b$ for all these groups. Keep any terms with zero $V$ until the group operations finish. This gives another $b-1-r=L-1$ eliminations and the upper bound $B-ar-(L-1)$.

## Examples

* For $(a,p,r)=(4,7,3)$, $L=5$. Two cuts cost $5\cdot7\cdot5+3\cdot8+63=262$. An integer block of cost 64 gives 263.
* For $(5,7,2)$, two cuts cost $6\cdot7\cdot6+4\cdot8+55=339$. A third cut subtracts $10+5$ to give 324 for $\langle5,7,13\rangle$.
* Using the 339-product block again for $(7,14,5)$ gives $8\cdot14\cdot10+6\cdot15+339=1549$.
* Four pairs with $(3,18,8)$ give $4\cdot18\cdot11+2\cdot19+306-24-10=1102$ products for $\langle3,18,29\rangle$.
