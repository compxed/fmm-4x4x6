# Projecting a cyclic window to odd width

Bartosz Paprzycki · [Construction and files](README.md) · [Generator](family.py) · [Rectangular windows](../rectangular_windows/GEOMETRY.md)

## Theorem

Let $a,b\ge 1$ and $k>\max(a,b)$ be integers, and put $c=(a+1)(b+1)-2$. Then

$$
R_{\mathbb Q}(a,b,2k)\le kc,\qquad
R_{\mathbb Q}(a,b,2k-1)\le kc-(a+b-1).
$$

The products are ordered, with the linear form in $A$ on the left. The construction below gives all the coefficients. The odd bound is especially useful at $k=\max(a,b)+1$. For larger $k$ a shorter even window and a separate column give the same count since $kc-(a+b-1)=(k-1)c+ab$. The [shared column correction](../rectangular_windows/README.md) can then cost even less.

## 1. Frames and column labels

Choose two periodic sequences $x_s\in\mathbb Q^a$ and $y_s\in\mathbb Q^b$ of period $k$. In dimension $d$ require any $d$ out of $d+1$ consecutive vectors to be independent. Evaluating $(1,t,\ldots,t^{d-1})$ at $k$ distinct integers suffices by the Vandermonde determinant. The generator uses the equivalent binomial polynomial basis.

For each endpoint $m$ let $\sum_{t=m-a}^m c^m_t x_t=0$ with $c^m_m=1$. Every coefficient is nonzero. Let $\phi^x_{s,m}$ be the column representing the dual form of $x_s$ in the basis $x_{m-a},\ldots,x_{m-1}$, or zero when $s$ is outside that interval. Define $d^n_t$ and $\phi^y_{s,n}$ analogously. For $m-a\le s\le m$ and $n-b\le s\le n$, put

$$
X_{s,m}=\frac{\sum_{t=m-a}^s c_t^m x_t}{c_s^m},
\qquad Y_{s,n}=\frac{\sum_{t=n-b}^s d_t^n y_t}{d_s^n}.
$$

Write the $2k$ coordinate vectors of the column space as $p_j,q_j$ with subscripts modulo $k$. Use integer intervals in sums and reduce indices only when looking up a vector. When $n<m$, a sum from $m+1$ to $n$ means minus the sum from $n+1$ to $m$. Define

$$
F_{m,n}=p_n-q_n+2\sum_{t=m+1}^{n}q_t,\qquad
G_{n,m}=q_m-p_m+2\sum_{t=n+1}^{m}p_t.
$$

## 2. Terms at a stage

Use one stage for each residue $s$ modulo $k$. For $s\le m\le s+a$ and $s\le n\le s+b$ take

$$
\begin{aligned}
U_{s,m,n}&=X_{s,m}y_s^\top+x_sY_{s,n}^\top-x_sy_s^\top,\\
V_{s,m,n}&=\phi^y_{s,n}F_{m,n}^\top-\phi^y_{s,n+1}F_{m,n+1}^\top,\\
W_{s,m,n}&=\tfrac12\left(G_{n,m+1}(\phi^x_{s,m+1})^\top
                           -G_{n,m}(\phi^x_{s,m})^\top\right).
\end{aligned}
$$

The output receives $\langle U,A\rangle\langle V,B\rangle W^\top$ with entrywise pairings. At offsets $(m-s,n-s)=(0,b),(a,0)$ one prefix vanishes and the other equals the current vector. Thus $U=0$ at both corners and at most $c$ products remain per stage.

## 3. The even identity

Fix a stage $s$. Let $S_x$ have rows $(\phi^x_{s,s+i})^\top$ for $1\le i\le a$. Write $\ell_i$ for the vector with its first $i$ entries one and the rest zero. Then

$$
S_x x_s=\mathbf 1,\qquad S_x X_{s,s+i}=\ell_i.
$$

For rows up to $i$, only $x_s$ in the prefix survives the dual pairing. For later rows replace the prefix by the negative of the complementary tail using the dependence. No vector in the tail survives. The vectors $\ell_1,\ldots,\ell_a$ form a basis, so $S_x$ is invertible. The same argument applies to $S_y$.

Use these local coordinates and subtract $s$ from all labels for this stage. Then $S_x U S_y^\top$ is

$$
A_{ij}=\ell_i\mathbf1^\top+\mathbf1\ell_j^\top-\mathbf1\mathbf1^\top,
\qquad i=m-s,\quad j=n-s.
$$

In $S_y^{-\top}V$ and $W S_x^{-1}$ the dual forms become coordinate vectors for indices in $1,\ldots,b$ and $1,\ldots,a$ respectively, and zero otherwise. For output row $r$ and input row $t$ of $B$, only $i\in\{r-1,r\}$ and $j\in\{t-1,t\}$ occur. With the input column label before the output label, the four terms sum to

$$
(\mathbf1 e_t^\top)\otimes q_r\otimes G_{t,r}
+(e_r\mathbf1^\top)\otimes F_{r,t}\otimes p_t
-2A_{r-1,t-1}\otimes q_r\otimes p_t .
$$

Indeed $F_{r-1,t}=F_{r,t}+2q_r$, $G_{t-1,r}=G_{t,r}+2p_t$ and the mixed difference of $A_{ij}$ vanishes.

In dimension $d$ let $P_i=\mathbf1 e_i^\top$ for $1\le i\le d$ and zero for $i>d$. Let $L_i,H_i$ retain respectively the rows strictly before and after $i$ in $I-P_i$, zeroing all others. For $i>d$ these are $I,0$. In $C\otimes D$ the first factor has dimension $a$ and the second $b$, acting on the matrix argument by $C^\top A D$.

For $p_j\to p_j$ the displayed sum gives $I\otimes P_j$, and for $q_i\to q_i$ it gives $P_i\otimes I$. The only other possible transitions are $q_i\to p_j$, with $1\le i,j\le\max(a,b)$. Put $\alpha=2[i<j]+[i=j]$ and $\beta=2[i>j]+[i=j]$ using indicator brackets. The operator for such a transition is

$$
\alpha(L_i\otimes P_j-P_i\otimes H_j)
+\beta(P_i\otimes L_j-H_i\otimes P_j).
$$

To see this, the first term at $r=i$ has multiplier $\beta-2[j\le t]$ and the second at $t=j$ has multiplier $\alpha-2[i\le r]$. At $r=i,t=j$ subtract $2A_{i-1,j-1}$. Grouping rows yields the stated parts of $I-P_i$ and $I-P_j$.

Restore the original labels and fix integer endpoints $m,n$ for a transition $q_m\to p_n$. Set $E_s=x_s(\phi^x_{s,m})^\top$ and $J_s=y_s(\phi^y_{s,n})^\top$. Each family sums to the identity over its basis interval. At stage $s$ take $i=m-s$ and $j=n-s$. Conjugating $P_i$ by $S_x^{-1}P_i S_x$ gives $E_s$. Under the same change $L_i,H_i$ become $\sum_{u>s}E_u,\sum_{u<s}E_u$ respectively. Indeed, for $s<u<m$ in the basis interval, the coordinates of $S_x x_u$ from $i$ onwards vanish. For $m-a\le u<s$ its first $i$ coordinates vanish. Both operators kill $S_x x_s$ when $x_s$ belongs to the basis. For $i>a$ the whole basis lies after $s$. The argument for $S_y$ is identical.

The $\alpha$ part cancels because

$$
\sum_s\left(\sum_{u>s}E_u\otimes J_s - E_s\otimes\sum_{u<s}J_u\right)=0.
$$

Both sums enumerate the same ordered pairs. In fact $\alpha\ne0$ requires $m\le n$. For $u>s$ with $E_u,J_s$ nonzero we have $s<u<m\le n\le s+\max(a,b)$. Both stages therefore see both labels, with the same $\alpha$. Reversing the inequalities between the stages and exchanging the two endpoints gives cancellation of the $\beta$ part. For cyclic labels fix one integer representative $m$ and sum separately over all lifts of $n$ by multiples of $k$ that can occur. Since $\max(a,b)<k$, every local pair occurs once. The diagonal operators sum to the identity, proving the even formula.

## 4. A telescoping relation for each group

Embed the $2k-1$ input columns into $2k$ by setting

$$
B_{p_0}=B_{p_1}+B_{q_0}+B_{q_1}.
$$

Discard column $p_0$ of the output. Since $F_{m,0}-F_{m,1}=p_0-p_1-q_0-q_1$, these two forms restrict to the same form $f_m$ for every $m$.

Fix $n=0$ and $1-b\le m\le a-1$. The stages in the group are $I_m=[m-a,m]\cap[-b,0]$. Each interval contains at least two integers. The two omitted corners would have given singleton intervals at $m=-b,a$.

Let $\eta$ annihilate $y_{1-b},\ldots,y_{-1}$ and satisfy $\eta^\top y_0=1$. The difference $\phi^y_{s,0}-\phi^y_{s,1}$ annihilates that same common part of the bases. Evaluating on $y_0$ using the window dependence gives $-d^0_s/d^0_0$, including at $s=-b,0$. Hence the restricted factor is

$$
V'_{s,m,0}=-(d_s^0/d_0^0)\eta f_m^\top.
$$

Put $C_s=\sum_{t=m-a}^{s}c_t^m x_t$ and $D_s=\sum_{t=-b}^{s}d_t^0 y_t$. Expanding the difference of consecutive outer products gives

$$
c_s^m d_s^0 U_{s,m,0}=C_s D_s^\top-C_{s-1}D_{s-1}^\top .
$$

At the first stage one previous prefix is empty. At the last stage one current prefix is a full dependence and vanishes. All intermediate terms cancel, so

$$
\boxed{\displaystyle\sum_{s\in I_m} c_s^m\,U_{s,m,0}\otimes V'_{s,m,0}=0.}
$$

Choose any $h\in I_m$. Delete its product and replace every remaining output factor in this group by $W'_s-(c_s^m/c_h^m)W'_h$, where primes denote restriction. All denominators here are nonzero. The groups are disjoint because stages in $[-b,0]$ are distinct modulo $k$ and different $m$ at one stage label different terms. There are $a+b-1$ groups. Eliminating one term in each proves the odd bound. Additional zero terms may be dropped.

For $a=4,b=7,k=8$ the group sizes are $2,3,4,5,5,5,5,4,3,2$. Ten eliminations turn 304 products into 294. This argument applies before changes of basis and pair operations, which can obscure the groups in the final coefficient files.
