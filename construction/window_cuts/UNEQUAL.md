# Cyclic windows of unequal lengths

[Coefficients and reconstruction](README.md) · [Generator](unequal.py) · [Dual labels](INTERSECTIONS.md)

Let $R(a,b,n)$ denote the rank of the ordered matrix multiplication tensor over $\mathbb Q$. For integers $a\ge1$ and $1\le r<b-a$,

$$
\boxed{ R(a,b,2b+1-r)\le
 (b-r)((a+1)(b+1)-2)+a(b+r^2)+R(a,r,b-r). }
$$

With three consecutive positions missing, $r=2$ and $b\ge a+3$, this gives

$$
\boxed{R(a,b,2b-1)\le(a+1)b^2-3b+2a+2+R(2,a,b-2).}
$$

The last step uses symmetry of the tensor. Permuting coefficient arrays leaves the evaluated factors in the order $A$ then $B$.

## 1. Two sets of positions

Put $k=b+1$, $d=r+1$, $L=k-d=b-r$ and $N=L+k$. Use two periodic sets on the integer line,

$$
 \mathcal X=\{t\in\mathbb Z\mid t\bmod k\in\{d,\ldots,b\}\},\qquad \mathcal Y=\mathbb Z.
$$

There are $L$ shared stages and $d$ consecutive stages belonging only to $\mathcal Y$ per period. Write $i\in\mathcal X$, $j\in\mathcal Y$ and let $i^+,i^-$ be the successor and predecessor within $\mathcal X$. For $j$ they are $j+1,j-1$. Use integer lifts for intervals and a minus sign for reversing a half-open interval.

Label the $N$ input columns by $e_i$ on $\mathcal X$ and $f_j$ on $\mathcal Y$ modulo $k$, with dual output labels denoted by $\vee$. Set $e_t=e_t^\vee=0$ outside $\mathcal X$. Define

$$
 F_{i,j}=e_i-\sum_{t=i}^{j-1}f_t,\qquad
 H_{j,i}=-f_j^\vee+\sum_{t=j+1}^{i-1}e_t^\vee .
$$

The differences

$$
 C_i=F_{i^-,j}-F_{i,j},\qquad
 D_j=H_{j-1,i}-H_{j,i}=f_j^\vee-f_{j-1}^\vee+e_j^\vee
$$

are independent of the other endpoint. Also $H_{j,i^+}=H_{j,i}+e_i^\vee$.

On $\mathcal X$ choose a periodic frame $x_s\in\mathbb Q^a$ with any $a$ of each $a+1$ consecutive vectors independent. Such a frame exists since $L>a$. For instance use $L$ distinct rational parameters on the moment curve. For $y_s$ on $\mathcal Y$ take the $b$ standard basis vectors followed by their negative sum. Let $h_0,\ldots,h_{b-1}$ be the dual basis and $h_b=0$.

## 2. A telescoping identity

Let $\alpha_{s,i}$ be dual to $x_s$ in the basis of $a$ vectors just before $i$, and zero if $s$ is absent from the basis. Define $\beta_{s,j}$ analogously for $y$. On its window $\beta_{s,j}=h_s-h_j$ with subscripts reduced modulo $k$. Put

$$
 E_{si}=x_s\alpha_{s,i}^{\mathsf T},\quad
 J_{sj}=y_s\beta_{s,j}^{\mathsf T},\qquad
 P_s(i)=\sum_{u\le s}E_{ui},\quad Q_s(j)=\sum_{u\le s}J_{uj}.
$$

Set $E_{si}=0$ if $s\notin\mathcal X$. Only finitely many summands are nonzero. For fixed $s$ the operators $P_s(i),Q_s(j)$ are identities at endpoints at or before $s$ and zero sufficiently far to the right. Form the labelled operators

$$
 A_s(j)=\sum_i (P_s(i)-P_s(i^+)) F_{i,j},\qquad
 B_s(i)=\sum_j (Q_s(j)-Q_s(j+1)) H_{j,i}.
$$

Juxtaposition of operators on different spaces and labels denotes their tensor product, ordered as the $x$ operator, the $y$ operator, the input label and the output label. A pair of operators $M,N$ acts on $A$ by $M^{\mathsf T} A N$.

We claim that summing

$$
 T_s=\sum_i E_{si} C_i B_s(i)
       +\sum_j A_s(j) J_{sj} D_j
       +\sum_{i,j} E_{si}J_{sj} C_iD_j                         \tag{1}
$$

over one period gives the matrix multiplication tensor.

Indeed $E_{si}=P_s(i)-P_{s-1}(i)$ and similarly for $J$. Taking differences in the labelled operators gives

$$
 B_s(i)-B_{s-1}(i)=-\sum_j J_{sj}D_j,\qquad
 A_s(j)-A_{s-1}(j)=-\sum_i E_{si}C_i.
$$

Change $P_s(i)$ by $R_s(i)$, supported in a strip $|s-i|\le c$ and periodic under simultaneous shifts of $s,i$ by $k$. This changes $A_s(j)$ by $-\sum_i R_s(i) C_i$. Combining the first and third terms of (1), the change of the whole stage is

$$
 \sum_i C_i\big((R_s(i)-R_{s-1}(i))B_{s-1}(i)
                 +R_s(i)(B_s(i)-B_{s-1}(i))\big).
$$

This telescopes to zero over a period. The same argument applies to $Q$. We may therefore replace $P_s(i),Q_s(j)$ by the step functions $[i\le s]I_a,[j\le s]I_b$.

Write $p(s)=\max\{i\in\mathcal X\mid i\le s\}$. With the step functions, suppressing the two identities, (1) becomes

$$
 F_{p(s),s}D_s-[s\in\mathcal X] C_s f_{s-1}^\vee
$$

since $H_{s,s}+D_s=H_{s-1,s}=-f_{s-1}^\vee$. The coefficient of $e_s^\vee$ for $s\in\mathcal X$ is $e_s$. The coefficient of $f_s^\vee$ across adjacent stages is

$$
 F_{p(s),s}-F_{p(s+1),s+1}-[s+1\in\mathcal X]C_{s+1}=f_s.
$$

This gives the identity on the column space, as claimed.

## 3. Shared stages

For $s\in\mathcal X$ take consecutive positions $i_0=s,i_1,\ldots,i_a$ in $\mathcal X$ and $j_0=s,\ldots,j_b=s+b$. For endpoint $i$ let $c_t^i$ be the circuit weights of the $a+1$ vectors ending at $i$, normalized by $c_i^i=1$. Put

$$
 X_{s,i}=\frac{\sum_{t\le s}c_t^i x_t}{c_s^i},
$$

summing only over this circuit. Define $Y_{s,j}$ similarly. For each pair of endpoints of the stage use one product with factors

$$
\begin{aligned}
 U&=X_{s,i} y_s^\mathsf T+x_s Y_{s,j}^\mathsf T-x_s y_s^\mathsf T,\\
 V&=\beta_{s,j} F_{i,j}^\mathsf T-\beta_{s,j+1} F_{i,j+1}^\mathsf T,\\
 W&=H_{j,i^+}\alpha_{s,i^+}^\mathsf T-H_{j,i}\alpha_{s,i}^\mathsf T .
\end{aligned}
$$

Here $W$ is cyclic, so the update is $\langle U,A\rangle\langle V,B\rangle W^\mathsf T$. Two corners $(i_0,j_b),(i_a,j_0)$ have $U=0$.

To check (1), use the local coordinates given by $\alpha_{s,i_1},\ldots,\alpha_{s,i_a}$. In these coordinates $X_{s,i_t}$ has $t$ leading ones and the other entries zero. For the first $t$ coordinates evaluate the prefix, and for later coordinates use the opposite tail of the circuit. The differences $\Delta X_i=X_{s,i}-X_{s,i^-}$ thus form the dual basis to the local forms. The same holds for $Y$. Moreover

$$
 P_s(i)=X_{s,i^-}\alpha_{s,i}^{\mathsf T}
              +\sum_{t\ge i}\Delta X_t\alpha_{s,t}^{\mathsf T}
 \qquad (i=i_1,\ldots,i_a),                                   \tag{2}
$$

where the sum ends at $i_a$. On the basis preceding $i$, both sides preserve $x_u$ for $u\le s$ and kill $x_u$ for $s<u<i$. Indeed, for $u<s$ the local coordinates through $i$ vanish, and for $s<u<i$ those from $i$ onward vanish. The vector $x_s$ has all coordinates one.

Summation by parts using (2) gives

$$
 A_s(j)=\sum_{i=i_1}^{i_a}\big(
  \Delta X_i\alpha_{s,i}^{\mathsf T} F_{i,j}
 -X_{s,i^-}\alpha_{s,i}^{\mathsf T} C_i\big)
$$

along $\mathcal X$, with a corresponding identity for $B_s(i)$ using $\Delta Y_j,H_{j,i},D_j$. In the product expansion, collect the four terms with fixed dual forms $\alpha_{s,i},\beta_{s,j}$. Their joint coefficient is

$$
 x_s\Delta Y_j^\mathsf T C_iH_{j,i}
 +\Delta X_i y_s^\mathsf T F_{i,j}D_j
 -(X_{s,i^-} y_s^\mathsf T+x_sY_{s,j-1}^\mathsf T-x_s y_s^\mathsf T) C_iD_j .
$$

Inserting the two summation formulas recovers (1). Each of the $L$ shared stages therefore costs $(a+1)(b+1)-2$ products.

## 4. A common form for the unpaired stages

For $s=0,\ldots,r$ we have $E_{si}=0$. Only the middle sum of (1) remains. Temporarily number the $x$ vectors on their own shorter cycle, with short index 0 at position $d$. In $A_s(j)$ the projector changes only at $m_i=d+i$ for $0\le i<a$. Set

$$
 p_i=\sum_{t=0}^i c_t^i x_t,\qquad q_i^\mathsf T p_l=[i=l],
$$

where the circuit ends at short index $i$. The coefficient of $x_i$ in $p_i$ is one, so the $p_i$ form a basis. By the circuit relation $p_i$ lies in both the span of $x_0,\ldots,x_i$ and that of $x_{i-a},\ldots,x_{-1}$. Thus $P_s(m_i)$ preserves $p_l$ for $l\ge i$ and kills $p_l$ for $l<i$. Taking differences gives

$$
 A_s(j)=\sum_{i=0}^{a-1}p_i q_i^\mathsf T F_{m_i,j}.
$$

Let $u_{is}$ be the form with matrix $p_i y_s^\mathsf T$. In stage $s$ for $s<j\le s+b$ this form is paired with the right input form $\beta_{s,j}F_{m_i,j}^\mathsf T$ and output $D_j q_i^\mathsf T$. We identify forms with their coefficient matrices.

Expand $D_j=H_{j-1,m_i}-H_{j,m_i}$ and collect terms at $-H_{n,m_i}$. For $s\le n\le s+b$ the right forms are

$$
 V_{sin}=\beta_{s,n}F_{m_i,n}^\mathsf T-\beta_{s,n+1}F_{m_i,n+1}^\mathsf T.
$$

They sum to zero because both extreme dual forms vanish. Subtract the output with $n=b$, which belongs to every such interval, from all outputs in that group. We may now use $0\le j<b$ and set $n=j+k[j<s]$.

Write $v_{ij}=V_{0ij}$, $w_{ij}=(H_{b,m_i}-H_{j,m_i})q_i^\mathsf T$ and $g_i=(\sum_t e_t^\vee)q_i^\mathsf T$. Unspecified sums in this paragraph extend over one period. Increasing the lifted column index by a period subtracts $\sum_t f_t$ from $F$ and $\sum_t e_t^\vee$ from $H$. Hence

$$
\begin{aligned}
 V_{sin}&=v_{ij}+z_{sj},\\
 z_{sj}&=(h_s-h_0) f_j^\mathsf T
      +[j<s]\,(h_j-h_{j+1})\left(\sum_t f_t\right)^\mathsf T,\\
 (H_{b,m_i}-H_{n,m_i})q_i^\mathsf T&=w_{ij}+[j<s]g_i.
\end{aligned}
$$

The useful separation is that $z_{sj}$ is independent of $i$, and $g_i$ is independent of $j$. Also $z_{0j}=0$.

## 5. A smaller multiplication with a diagonal correction

Replace the first $r$ columns of $v,z$ by their prefix sums. For each of the first $r-1$ columns of $w$ subtract the next column, using the original values. This is the inverse transpose change, preserving the contraction with $w$. The contribution from $[j<s]g_i$ now uses a single prefix of length $s$.

From now on number the columns of $v,z,w$ from 1, and retain only rows $s=1,\ldots,r$ in $z$. Set $x'_i=\sum_{s=0}^r u_{is}$ and $Y_{is}=u_{is}$ for $s>0$. The entire contribution from unpaired stages is

$$
 \sum_{i,j}\left(x'_i v_{ij}+\sum_{s=1}^r Y_{is} z_{sj}\right)w_{ij}
 +\sum_i\left(\sum_{s=1}^r Y_{is}(v_{is}+z_{ss})\right)g_i.
$$

For $j\le r$ compute

$$
 (x'_i-Y_{ij})v_{ij}\ \text{with weight }w_{ij},\qquad
 Y_{ij}(v_{ij}+z_{jj})\ \text{with weight }w_{ij}+g_i.
$$

For $j>r$ compute $x'_i v_{ij}$ with weight $w_{ij}$. This costs $a(b+r)$ products. The remainder is the product of an $a\times r$ matrix with an $r\times b$ matrix whose first $r$ diagonal entries are zero. The first $r$ columns cost at most $ar(r-1)$ products by direct multiplication. The others cost at most $R(a,r,b-r)$. Together with the shared stages this proves the bound.

For the last block we can replace the dual pair $p_i,q_i$ by the standard basis and its dual. Indeed $H_{b,m_i}-H_{j,m_i}$ is independent of $i$, so the bases enter only through $\sum_i p_i q_i^\mathsf T=I$. In the two plans with $a=7$ we also change bases inside the block by $(U,V,W)\mapsto(UM^{-1},MVN,N^{-1}W)$ in cyclic order. Each final rescaling of the three factors of a term preserves their product.

## 6. Why the denominator reaches 210

Consider only the **individual shared-stage terms of Section 3**, with the stated simplex $y$, labels $e,f$ and any admissible rational frame $x$. Rescaling the factors of a term while preserving its tensor is allowed. The following restriction does not apply to arbitrary decompositions of the matrix multiplication tensor.

For $a=7,b=11,r=2$ the shorter frame has $L=9$ points. Suppose a prime $p$ does not divide the common denominator. Work over the ring of rationals with denominator prime to $p$. Normalize each $x_s$ to have entries in this ring with at least one unit. Changing its scale scales $U$ and inversely scales $W$ at stage $s$, preserving each rank-one tensor.

For any $i=i_1,\ldots,i_a$ take $j=s+1$ in Section 3. Then $Y_{s,j}=-y_{s+1}$. The pair $y_s,y_{s+1}$ extends to a unimodular basis. Integer combinations of columns of $U$ therefore recover $x_s$ and $X_{s,i}$ separately. The coefficient of $e_i$ in $V$ is $\beta_{s,j}-\beta_{s,j+1}=h_{j+1}-h_j$, with a unit entry. We can extract $\alpha_{s,i}$ from $W$ since the two $H$ labels differ by $e_i^\vee$ and both have coefficient $-1$ at $f_j^\vee$. Applying these contractions to the entire tensor of that term gives both matrices

$$
 x_s\alpha_{s,i}^\mathsf T,\qquad X_{s,i}\alpha_{s,i}^\mathsf T
$$

over the ring. Our normalization implies that $\alpha_{s,i}$ is integral at $p$, and $\alpha_{s,i}^\mathsf T x_s=1$ implies the same for $X_{s,i}$. All consecutive bases thus retain full rank modulo $p$.

The weights of the normalized circuit ending at $i$ are integral at $p$ since the preceding basis is invertible there. The oldest weight is a unit since replacing the oldest vector by the last yields the next basis. The coordinate of $X_{s,i}$ at the oldest vector of that basis is the ratio of the oldest weight to $c_s^i$. Every weight must therefore be a unit. Any seven of eight consecutive vectors are independent modulo $p$.

On a cycle of nine positions, any seven are contained in eight consecutive positions. The $7\times9$ matrix has all its maximal minors nonzero. In a $2\times9$ matrix whose rows span its kernel, any two columns are independent. Otherwise a nonzero kernel vector would be supported on at most seven positions. We need nine distinct points on the projective line over $\mathbb F_p$, which has only $p+1$ points.

This excludes $p=2,3,5,7$. In this construction the common denominator must be a multiple of $2\cdot3\cdot5\cdot7=210$. The [1,047-product scheme](../../schemes/window_cuts/7x11x21_m1047_Q.json.gz) attains it.
