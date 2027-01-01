# Intersections of column cuts

[Coefficients and reconstruction](README.md) · [Generator](cross.py) · [Underlying window identity](../odd_windows/PROOF.md)

Let $R(a,b,n)$ denote the rank over $\mathbb Q$ of the ordered tensor for multiplying an $a\times b$ matrix by a $b\times n$ matrix. For all integers $1\le a\le b$,

$$
\boxed{R(a,b,2b)\le (a+1)b^2+2(a-1)(b-1).}
$$

For $1\le a<b$ this also gives

$$
\boxed{R(a,2b-1,2b)\le 2(a+1)b^2+2(a-2)b-2(a-1).}
$$

We prove a bound for arbitrary sets of cuts. Each product keeps the linear form in $A$ on the left.

## Two dual bases

Start with the [even window](../odd_windows/PROOF.md) for positive $a,b$ and $k>\max(a,b)$. It uses $k c$ terms with $c=(a+1)(b+1)-2$. Keep its notation for the frames, forms, labels and integer intervals. Read the subscripts on basis vectors modulo $k$. A reversed half-open interval contributes the negative sum on the forward interval.

For the input labels change basis to

$$
 e_j=p_j-q_j,\qquad f_j=p_j-p_{j+1}-q_j-q_{j+1}.
$$

For the output labels take

$$
 e_j^\vee=(p_j+p_{j+1}-q_j+q_{j+1})/2,\qquad
 f_j^\vee=-(p_{j+1}+q_{j+1})/2.
$$

Direct pairing gives $e_i^\top e_j^\vee=f_i^\top f_j^\vee=[i=j]$ and both mixed pairings vanish. These simultaneous basis changes preserve the identity on the column dimension. Telescoping differences give the new coordinates

$$
 F_{m,n}=e_m-\sum_{j=m}^{n-1}f_j,\qquad
 H_{n,m}=G_{n,m}/2=-f_n^\vee+\sum_{j=n+1}^{m-1}e_j^\vee.
$$

In particular $H_{n,n}=-f_n^\vee-e_n^\vee$. These coordinates are integral.

Choose subsets $S,T$ of $\{0,\ldots,k-1\}$. Remove $f_n$ for $n\in S$ and $e_m$ for $m\in T$, together with their dual output labels. This restricts the identity to $N=2k-|S|-|T|>0$ columns. In the remaining coordinates the two relevant factors are

$$
 V_s=\phi^y_{s,n}F_{m,n}^\top-\phi^y_{s,n+1}F_{m,n+1}^\top,\qquad
 W_s=H_{n,m+1}(\phi^x_{s,m+1})^\top-H_{n,m}(\phi^x_{s,m})^\top .
$$

## The joint relation

Group the terms by $(n\bmod k,r)$, where $r=m-n$ is an **integer** difference. Choose a lift of $n$ and set $m=n+r$. After dropping the two zero corners of the original window, the nonempty groups have

$$
 1-b\le r\le a-1,\qquad I=[m-a,m]\cap[n-b,n],\qquad
 L_r=|I|=\min(r,0)-\max(r-a,-b)+1\ge2.
$$

Each term has unique local offsets $m-s,n-s$, and $|I|\le k$. This is a partition even if different integer offsets are congruent modulo $k$.

Write $c_s=c_s^m$, $d_s=d_s^n$ for the circuit weights of the two frames, with $c_m=d_n=1$. Put $C_s=\sum_{t=m-a}^s c_t x_t$ and $D_s=\sum_{t=n-b}^s d_t y_t$. Expanding the first factor of the original window gives

$$
 c_sd_s U_s=C_sD_s^\top-C_{s-1}D_{s-1}^\top.
$$

One prefix starts empty and one ends at a full circuit. Hence

$$
 \sum_{s\in I}c_sd_sU_s=0. \tag{1}
$$

**Removing $f_n$.** We have $F_{m,n}=F_{m,n+1}$. Let $\eta_n$ be dual to $y_n$ in the basis ending at $y_n$. The difference $\phi^y_{s,n}-\phi^y_{s,n+1}$ vanishes on the common part of the consecutive bases. Its value on $y_n$ is $-d_s$ by the circuit relation, including the endpoints where one dual is zero. Thus $V_s=-d_s\eta_n F_{m,n}^\top$. Equation (1) gives $\sum c_s U_s\otimes V_s=0$. Remove any term $h$ and change $W_s$ to $W_s-(c_s/c_h)W_h$ for the other terms.

**Removing $e_m$.** We have $H_{n,m+1}=H_{n,m}$. With $\xi_m$ dual to $x_m$ in the basis ending there, $W_s=c_s H_{n,m}\xi_m^\top$. Now $\sum d_s U_s\otimes W_s=0$. Remove $h$ and replace $V_s$ by $V_s-(d_s/d_h)V_h$.

**Removing both.** The whole group contributes

$$
 -\left(\sum_{s\in I}c_sd_sU_s\right)
 \otimes(\eta_n F_{m,n}^\top)\otimes(H_{n,m}\xi_m^\top)=0.
$$

All $L_r$ terms disappear. This saves an extra $L_r-2$ products at each intersection, even when one of the restricted factors vanishes.

## Counting the terms

Each removed coordinate touches $a+b-1$ groups. Correcting for the intersections gives

$$
\boxed{
R(a,b,N)\le kc-(|S|+|T|)(a+b-1)
-\sum_{n\in S}\ \sum_{\substack{1-b\le r\le a-1\\ (n+r)\bmod k\in T}}(L_r-2).
}
$$

Taking $S=T=\{0\}$ leaves just $r=0$ at the intersection since $|r|<k$. Here $L_0=\min(a,b)+1$. Thus

$$
 R(a,b,2k-2)\le kc-2(a+b-1)-(\min(a,b)-1).
$$

Putting $k=b+1$ for $a\le b$ proves the first displayed bound. For example, when $a=5,b=10$, the original 704 terms lose $13+13+6=32$ and leave **672**.

For the second bound split the inner dimension as $2b-1=(b-1)+b$. The first block admits the even window of period $b$ since $a<b$. The second block uses the two cuts. Their costs sum to

$$
 b((a+1)b-2)+(a+1)b^2+2(a-1)(b-1)
 =2(a+1)b^2+2(a-2)b-2(a-1).
$$

The plans [5×13×14](plans/5x13x14.json) and [5×19×20](plans/5x19x20.json) give $280+342=622$ and $580+672=1252$.

## An integral case

If both $a+1$ and $b+1$ divide $k$, use a repeating simplex consisting of the standard basis followed by its negative sum in each dimension. All consecutive bases are unimodular and the circuit weights are 1. The displayed coordinates for $F,H$ are integral, and each elimination uses subtraction alone. Equality of the resulting integer tensors over $\mathbb Q$ implies equality over $\mathbb Z$ and after any change of rings. This includes characteristic two.
