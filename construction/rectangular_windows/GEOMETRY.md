# Two cyclic frames and a shared correction

Take $A$ of shape $a\times b$ and $B$ of shape $b\times(2k+e)$, with $e=0$ or $1$. Write $D=\max(a,b)$ and $c=(a+1)(b+1)-2$. For the ordered pairs in [windows.csv](windows.csv) and $k\ge D+1$, the construction gives

$$
\begin{aligned}
R(a,b,2k)&\le kc,\\
R(a,b,2k+1)&\le kc+R(a,h,2)+a(b-2h),\qquad 1\le h,\quad 2h<b.
\end{aligned}
$$

The second line can use any explicit upper bound on $R(a,h,2)$. Setting $h=0$ means adding the last column directly for $ab$ products. Swapping the first two axes of the tensor sends the three coefficient matrices $(U,V,W)$ to $(U^\top,W^\top,V^\top)$ in the cyclic storage convention. Products still have the left form first.

The argument below uses a finite local identity checked for each ordered pair. The [finite family proof](README.md#finite-proof) gives a separate way to verify the three square families directly from full coefficient tensors.

The [general window proof](../odd_windows/PROOF.md) derives the even identity for any positive $a,b$ with $k>\max(a,b)$. It also projects width $2k$ down to $2k-1$, covering the boundary width $2\max(a,b)+1$.

## One stage

The [local block](build.py) takes $c$ terms from the first stage of the [cyclic formula](../../CYCLIC.md) with period $D+1$. The change of basis in `loc` forms the two signs from $R_j\pm L_{j+1}$ and gives **both** axes the full list of $2D$ labels. The stored stage has an overall factor of 2 that is divided out when assembling the terms.

For dimension $d$ and $1\le j\le D$, let $p_j=\mathbf{1}e_j^\top$ if $j\le d$ and zero otherwise. Form $U_j,V_j$ by retaining, respectively, the rows strictly before and after $j$ in $I-p_j$ and setting the other rows to zero. If $j>d$, then $U_j=I$ and $V_j=0$. In a tensor product the first dimension is $a$ and the second is $b$.

Write $L(r,t)$ for the contribution of input column $b_r$ to output column $t$, with $X\otimes Y$ acting by $X^\top A Y b_r$. The normalized local identity is

$$
\begin{aligned}
L(+j,+l)&=[j=l] I\otimes p_l,\\
L(-j,-l)&=[j=l] p_j\otimes I,\\
L(+j,-l)&=0,\\
L(-j,+l)&=(2[j<l]+[j=l])F_{jl}+(2[j>l]+[j=l])G_{jl},\\
F_{jl}&=U_j\otimes p_l-p_j\otimes V_l,\\
G_{jl}&=p_j\otimes U_l-V_j\otimes p_l .
\end{aligned}
$$

Brackets are indicator functions. [local_identity.py](local_identity.py) expands the terms over the integers and checks both sides after multiplying by 2. For $a<j<l\le b$ the mixed entry is $2I\otimes p_l$. Trimming the shorter axis would lose it.

## Cancellation around the cycle

For each dimension $d$ choose a cycle of $k$ vectors such that any $d$ of $d+1$ consecutive vectors form a basis. For existence, take vectors $(1,t,\ldots,t^{d-1})^\top$ at distinct integers. The saved plans use frames chosen to control the coefficient sizes.

For the window ending at $m$ let $X_{s,m}$ be the projector onto $x_s$ in the basis $x_{m-a},\ldots,x_{m-1}$, or zero outside the window. Define $Y_{s,p}$ analogously for the other axis. The projectors sum to the identity in each window.

Fix stage $s$. In dimension $d$ form $S_s$ whose row $j$ is the functional dual to $x_s$ in the window ending at $s+j$. Evaluating these rows on $x_{s+1},\ldots,x_{s+d-1},x_s$ gives an upper triangular matrix. For $j<d$ the diagonal is nonzero by the consecutive-basis condition, and the last diagonal entry is 1.

Conjugation by $S_s^{-1}$ and $S_s$ carries $p_j$ to $X_{s,m}$ for $m=s+j$. It carries $U_j,V_j$ to the sums of $X_{t,m}$ over $t>s$ and $t<s$ respectively. Indeed, $S_s x_s$ is all ones. For $0<q<j$ the coordinates of $S_s x_{s+q}$ after $q$ vanish, while earlier vectors in the window have the first $j$ coordinates zero. The padded values $I,0$ apply for $j>d$. The other frame behaves identically.

Fix integer endpoints $m,p$ for the minus and plus labels. Write $X_s=X_{s,m}$ and $Y_s=Y_{s,p}$. The sum from $F$ becomes

$$
\sum_s\left(\sum_{t>s}X_t\otimes Y_s-X_s\otimes\sum_{t<s}Y_t\right)=0.
$$

Both sums enumerate the same ordered pairs. Reversing the inequalities proves cancellation for $G$. When $m<p$ only $F$ occurs, when $m>p$ only $G$ occurs, and equality uses both. In each case nonzero contributions require both distances from the stage to lie between 1 and $D$. For cyclic indices, sum separately over lifts of one endpoint by multiples of $k$ that yield overlapping stages. Each lifted sum vanishes. The diagonal projectors sum to the identity, proving the even-width bound.

## Cutting the cycle

Cut just before stage zero. Set $P_m=\sum_{s\ge0}X_{s,m}$ and $Q_p=\sum_{s\ge0}Y_{s,p}$. For endpoints $1,\ldots,D-1$ these are nested prefix projections. The basis in `coord` is obtained by intersecting the span of the first $i$ vectors with the span of the last $d+1-i$ vectors at the cut. Each intersection is a line by the consecutive-basis condition. These lines give coordinates in which the projections retain the first $m$ or $p$ coordinates, saturating at the identity.

When only stages $s\ge0$ are retained, the unmatched pairs cross the cut. For $m<p$ their sum is $-2P_m\otimes(I-Q_p)$, for $m>p$ it is $-2(I-P_m)\otimes Q_p$, and for equality it is their average. Equivalently, writing $\alpha_{mp}=2[m<p]+[m=p]$ and $\beta_{mp}=2[m>p]+[m=p]$ gives

$$
2P_m\otimes Q_p-\alpha_{mp}P_m\otimes I-\beta_{mp}I\otimes Q_p .
$$

Copy the post-cut contributions of outputs $+h$ and $+(h+1)$ into the extra output with weights $\delta_h=-1$ and $\delta_{h+1}=1$. Also copy the minus outputs with weights $\sum_p\delta_p\alpha_{mp}$ to cancel the $P_m\otimes I$ terms. The difference $E=Q_{h+1}-Q_h=e_{h+1}e_{h+1}^\top$ has rank one. Write $b_*$ for the extra column and set

$$
w=b_*-\sum_p\delta_p Q_p b_{+p}+\sum_{m,p}\delta_p\beta_{mp}Q_p b_{-m}.
$$

The remaining correction is

$$
Aw-2\sum_{m=1}^{D-1} P_m A E b_{-m}.
$$

The upper limit is $D-1$ even if $a<b$. The terms with $m\ge a$ use $P_m=I$.

## Sharing two outputs

Subtract a vector of forms $u$ from input $+h$ in the existing products. The plus-input identity requires adding back $Au$ at output $+h$, and changes $w$ to $v=w-Q_hu$ in the extra output.

For $1\le j\le h$, pair $j$ with $j'=b-h+j$. Set $u_j=u_{j'}=w_j-w_{j'}$ and all unpaired entries of $u$ to zero. Then $v_j=v_{j'}=w_{j'}$. Both outputs now use the same columns $A_{:,j}+A_{:,j'}$, giving one $\langle a,h,2\rangle$ multiplication. The remaining $b-2h$ coordinates need one product per row. In row $i$ the right form for coordinate $h+1$ is

$$
v_{h+1}-2\sum_{m=i}^{D-1} b_{-m}[h+1].
$$

This absorbs the rank-one remainder without extra products and gives the claimed cost.
