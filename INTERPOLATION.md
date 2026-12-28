# An interpolation identity for matrix multiplication

The [generator](construction/interpolation.py) uses the identity below to construct eight schemes directly and two further parents used only for restrictions. Section 6 explains the seven restrictions. The [independent verifier](verify.py) checks the finite coefficient identities for every published scheme.

## 1. Statement

Let $X,X'$ each have $r$ variables, $Y,Y'$ each have $s$, and $Z,Z'$ each have $t$.
Allow nonnegative sizes and write $N=r+s+t$. Over a field whose projective line has
at least $N$ points, the following inequality bounds the tensor rank of a matrix product.

$$
  \operatorname{rank}\!\left\langle \binom{r+s}{r},\binom{r+t}{r},\binom{s+t}{s}\right\rangle
  \le \sum_{j=0}^{\min(r,s,t)}
    \frac{(N-j)!}{(r-j)!(s-j)!(t-j)!(2j)!}.
$$

For finite sets $U,V$ and a set of $2j$ nodes $S$, define the following functions.

$$
  \mathcal{R}(U,V)=\prod_{u\in U,\ v\in V}(u-v),\qquad
  \Lambda_S(U,U')=\sum_{\substack{H\subseteq S\\ |H|=j}}
       \frac{\mathcal{R}(U,H)\mathcal{R}(S\setminus H,U')}{\mathcal{R}(S\setminus H,H)},\quad |S|=2j .
$$

An empty product equals one. For each $0\le j\le\min(r,s,t)$, choose a set $M_j$ of $N-j$ distinct nodes.
Sum over ordered partitions $(I,J,K,S)$ of $M_j$ with sizes $(r-j,s-j,t-j,2j)$.
For each such partition put

$$
\begin{aligned}
 F_X(X,X')&=\mathcal{R}(X,J)\Lambda_S(X,X')\mathcal{R}(K,X'),\\
 F_Y(Y,Y')&=\mathcal{R}(Y,K)\Lambda_S(Y,Y')\mathcal{R}(I,Y'),\\
 F_Z(Z,Z')&=\mathcal{R}(Z,I)\Lambda_S(Z,Z')\mathcal{R}(J,Z'),\\
 D&=\mathcal{R}(I,J)\mathcal{R}(J,K)\mathcal{R}(K,I)\mathcal{R}(I\cup J\cup K,S).
\end{aligned}
$$

The identity to prove is

$$
 \mathcal{R}(X,Y')\,\mathcal{R}(Y,Z')\,\mathcal{R}(Z,X')
 =\sum_{j=0}^{\min(r,s,t)}(-1)^{j(N+1)}
   \sum_{(I,J,K,S)}\frac{F_X F_Y F_Z}{D}. \tag{1}
$$

## 2. Why each level is independent of its nodes

First work over independent indeterminates in characteristic zero.
If $|U|=|U'|=d$, the expression $\Lambda_S(U,U')$ is a polynomial in the nodes of $S$.
Indeed, multiplying by their Vandermonde clears each denominator, and the result is alternating
because the sum is symmetric. Every pairwise difference therefore divides this polynomial.
Their product divides it as well, so the Vandermonde cancels. The same divisibility holds over
the integers, since these differences are primitive linear factors.

As any one node goes to infinity, each summand is $O(x^{d-j})$ in that node $x$.
Thus $\Lambda_S$ has degree at most $d-j$ in each node and vanishes identically if $d<j$.
Now apply the same Vandermonde argument to the inner sum of (1). Its only remaining
denominators are the $D$, each a product of distinct pairwise differences. The partition
sum is symmetric in $M_j$, hence is a polynomial in its nodes.

A node in $I$ has numerator degree $t+s$ and denominator degree
$(s-j)+(t-j)+2j=s+t$. The cases of $J,K$ follow by cyclic permutation. A node in $S$ has
numerator degree at most $N-3j$ and denominator degree $N-3j$.
Thus the polynomial is bounded at infinity in every node, so it is constant in all of them.

## 3. Removing a common variable

Induct on $N$, starting with the empty case. Specialize $X=X_0\cup\{p\}$ and
$X'=X'_0\cup\{p\}$. In each summand of $\Lambda_S$, the factors involving $p$ give

$$
  \Lambda_S(X,X')=(-1)^j\mathcal{R}(\{p\},S)\Lambda_S(X_0,X'_0).
$$

By node independence choose $p\in M_j$ at every level. A term with $p$ in $J$, $K$ or $S$
vanishes, respectively by $\mathcal{R}(X,J)$, $\mathcal{R}(K,X')$ or the displayed identity.
For the remaining terms, delete $p$ from $I$ and $M_j$. The extra denominator factors
$\mathcal{R}(\{p\},J)\mathcal{R}(K,\{p\})\mathcal{R}(\{p\},S)$ cancel. What remains is

$$
    \mathcal{R}(Z,\{p\})\mathcal{R}(\{p\},Y')
$$

times the smaller identity for $(r-1,s,t)$, since $(-1)^{j(N+1)}(-1)^j=(-1)^{jN}$.
If $j=r$, no $I$ can contain $p$, as required. The left side acquires exactly the same
two factors. The argument also applies to $Y,Y'$ and $Z,Z'$ by cyclic symmetry. We use each specialization only for a pair of positive size.

Hence the polynomial difference of the two sides of (1) is divisible by
$\mathcal{R}(X,X')\mathcal{R}(Y,Y')\mathcal{R}(Z,Z')$. The individual degree bounds in
$(X,X',Y,Y',Z,Z')$ are $(s,t,t,r,r,s)$.
If the sizes differ, some variable in a largest pair has a bound strictly below the degree of
the corresponding divisor, so the difference vanishes. If $r=s=t=k$, the quotient is a constant.
Set $X=Y=Z=T$ and choose $M_j$ containing $T$ at every level. Any term with $T$ meeting $I,J$ or $K$ vanishes. Thus $T$ must lie in $S$ in a surviving term.
For $j<k$ every $j$-subset $H$ of $S$ meets $T$, killing $\mathcal{R}(T,H)$.
For $j=k$, only $H=S\setminus T$ survives and $\Lambda_S(T,U')=\mathcal{R}(T,U')$.
Here $I,J,K$ are empty and $k(3k+1)$ is even. This gives exactly the left side.
Generic primed variables make the divisor nonzero, proving that the constant is zero.

## 4. From (1) to the Brent equations

Choose reference node sets $P,Q,T$ of sizes $r+s,r+t,s+t$. Take $i,i'\subseteq P$
of size $r$, $h,h'\subseteq Q$ of size $t$ and $\ell,\ell'\subseteq T$ of size $s$.
Write $\bar u$ for the complement in its reference set and $d(u)=\mathcal{R}(u,\bar u)$.
Use the substitutions below.

$$
 (X,X',Z,Z',Y,Y')=(i,\bar h,h',\bar\ell,\ell',\bar i')
$$

Divide both sides by $d(h)d(\ell)d(i')$. The left side becomes
$\delta_{ii'}\delta_{hh'}\delta_{\ell\ell'}$, since unequal subsets of equal size meet
the other's complement. On the right each partition gives one term $U_{ih}V_{h'\ell}W_{i'\ell'}$ with

$$
 U_{ih}=\frac{F_X(i,\bar h)}{d(h)},\qquad
 V_{h'\ell}=\frac{F_Z(h',\bar\ell)}{d(\ell)},\qquad
 W_{i'\ell'}=\frac{(-1)^{j(N+1)}F_Y(\ell',\bar i')}{D\,d(i')}.
$$

These are precisely the Brent equations for multiplying a matrix indexed by $(i,h)$ by one
indexed by $(h',\ell)$, with output $(i',\ell')$. Counting the ordered partitions gives the
bound in Section 1.

The proof gives an integer polynomial identity after clearing denominators, so it remains valid after reduction to any characteristic. Replacing
$u-v$ by the homogeneous bracket $u_0v_1-u_1v_0$ is valid by the degree balances above.
Denominators involving distinct projective points remain nonzero. The formula therefore works over any field with at least $N$ projective points, using
the same $N$ points for all needed subsets. The input factors stay in their original order.

## 5. The square case

For $r=s=t=2$ each index has $\binom{4}{2}=6$ choices and the three levels have
$90$, $60$ and $1$ terms. Thus $151$ bilinear products suffice for $6\times6$ matrices.
Six projective nodes exist over every field with at least five elements. The [supplied rational instance](schemes/6x6x6_m151_Q.json) uses $\infty,0,1,-1,2,1/2$ and has least common denominator
$216=2^3\cdot3^3$. Its coefficient identity holds over any unital associative ring
in which $2$ and $3$ are units, because the coefficients in $\mathbb{Z}[1/6]$ act centrally.

## 6. Seven exact column restrictions

Suppose a parent has output width $n$ and the desired width is $n-d$. Choose matrices $P$ of size $(n-d)\times n$ and $Q$ of size $n\times(n-d)$ satisfying $P Q=I_{n-d}$. Apply the parent to $A$ and $B P$, then postmultiply its output by $Q$. Associativity gives

$$
(A (B P))Q = A B.
$$

In row-major coefficient matrices the resulting terms are $(U,V P^{\mathsf T},W Q)$. Drop a term if its transformed input or output factor vanishes. The two maps are rational scalar matrices, so this also preserves the multiplication order for block inputs.

For these seven restrictions the following choices determine the maps without a search. Use the nodes in the order $\infty,0,1,-1,2,-2,3,-3,4,-4$, taking the first $N$ nodes. Each reference set and each level uses the required initial segment. Enumerate $I$, then $J$, then $K$ lexicographically in node order, by increasing level. Inside each term, scale U and V to primitive integer vectors with positive first nonzero coefficient. Divide W by the product of those two scales.

1. For each of the first $d$ products of the parent, take the first nonzero row of V and the first nonzero row of W. Each of these matrices has rank one. Stack the rows from V in $\Psi$ and the rows from W in $\Omega$.
2. Let the columns of $Q$ be the free-variable basis of $\ker\Omega$ obtained by reduced row echelon form with left-to-right pivots and increasing free indices.
3. Form $M=[Q\ \Psi^{\mathsf T}]$. In all seven cases it is invertible. Let $P$ be the first $n-d$ rows of $M^{-1}$. Then $P Q=I$, $P\Psi^{\mathsf T}=0$ and $\Omega Q=0$.

Thus a term vanishes if its V rows lie in the row space of $\Psi$ or its W rows lie in the row space of $\Omega$. The generator applies the maps to every term and counts the survivors in exact arithmetic.

| Type | Parent | Products | d | Vanishing terms | Target | Surviving products |
|---|---|---:|---:|---:|---|---:|
| (1,2,5) | ⟨3,6,21⟩ | 273 | 1 | 8 | ⟨3,6,20⟩ | 265 |
| (1,2,6) | ⟨3,7,28⟩ | 420 | 1 | 9 | ⟨3,7,27⟩ | 411 |
| (1,2,6) | ⟨3,7,28⟩ | 420 | 2 | 19 | ⟨3,7,26⟩ | 401 |
| (1,2,6) | ⟨3,7,28⟩ | 420 | 3 | 30 | ⟨3,7,25⟩ | 390 |
| (1,2,7) | ⟨3,8,36⟩ | 612 | 4 | 46 | ⟨3,8,32⟩ | 566 |
| (1,2,7) | ⟨3,8,36⟩ | 612 | 5 | 60 | ⟨3,8,31⟩ | 552 |
| (1,3,4) | ⟨4,5,35⟩ | 490 | 3 | 27 | ⟨4,5,32⟩ | 463 |

The [README](README.md#fifteen-schemes-from-interpolation) lists the prime denominators required for the exported coefficients. The field-size bound in Section 1 concerns the full interpolation family. The seven restrictions above are certified for the stated rational coefficients.
