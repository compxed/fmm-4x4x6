# Sharing an odd column across two outputs

[Coefficients](results.csv) · [Family parameters and witnesses](families.csv) · [Generator](family.py) · [Independent check](check.py)

The last column bounds $R_{\mathbb Q}(a,b,2k+1)$ for every integer $k$ at least as large as the first $k$ in that row. The products are ordered. Each scheme also works over rings in which its denominators are invertible. A denominator for one width need not work for the whole family.

| Format | First k | Pairs h | Small product | Bound |
|---|---:|---:|---|---:|
| ⟨3,9,2k+1⟩ | 10 | 4 | ⟨3,4,2⟩ in 20 | $38k+23$ |
| ⟨3,10,2k+1⟩ | 11 | 4 | ⟨3,4,2⟩ in 20 | $42k+26$ |
| ⟨3,11,2k+1⟩ | 12 | 5 | ⟨3,5,2⟩ in 25 | $46k+28$ |
| ⟨3,12,2k+1⟩ | 13 | 5 | ⟨3,5,2⟩ in 25 | $50k+31$ |
| ⟨3,13,2k+1⟩ | 14 | 6 | ⟨3,6,2⟩ in 30 | $54k+33$ |
| ⟨3,14,2k+1⟩ | 15 | 6 | ⟨3,6,2⟩ in 30 | $58k+36$ |
| ⟨4,11,2k+1⟩ | 12 | 5 | ⟨4,5,2⟩ in 32 | $58k+36$ |
| ⟨4,12,2k+1⟩ | 13 | 5 | ⟨4,5,2⟩ in 32 | $63k+40$ |
| ⟨4,13,2k+1⟩ | 14 | 6 | ⟨4,6,2⟩ in 39 | $68k+43$ |
| ⟨5,13,2k+1⟩ | 14 | 6 | ⟨5,6,2⟩ in 47 | $82k+52$ |
| ⟨5,14,2k+1⟩ | 15 | 6 | ⟨5,6,2⟩ in 47 | $88k+57$ |
| ⟨8,13,2k+1⟩ | 14 | 6 | ⟨8,6,2⟩ in 74 | $124k+82$ |
| ⟨8,14,2k+1⟩ | 15 | 6 | ⟨8,6,2⟩ in 74 | $133k+90$ |
| ⟨9,13,2k+1⟩ | 14 | 6 | ⟨9,6,2⟩ in 83 | $138k+92$ |
| ⟨10,11,2k+1⟩ | 12 | 5 | ⟨10,5,2⟩ in 79 | $130k+89$ |
| ⟨10,13,2k+1⟩ | 14 | 6 | ⟨10,6,2⟩ in 92 | $152k+102$ |
| ⟨11,11,2k+1⟩ | 12 | 5 | ⟨11,5,2⟩ in 86 | $142k+97$ |
| ⟨11,13,2k+1⟩ | 14 | 6 | ⟨11,6,2⟩ in 103 | $166k+114$ |

For example, the first row gives $38\cdot10+23=403$ at width 21. Each additional pair of columns costs 38 products in this construction. The last row splits the 11 rows into 5 and 6. The small products cost 47 and 56, so the correction costs $47+56+11=114$.

## General bound

Let $1\le a\le b$, $k>b$, $1\le h$ and $2h<b$. Given a scheme for $\langle a,h,2\rangle$ using $r$ products, we obtain

$$
R_{\mathbb Q}(a,b,2k+1)\le k\big((a+1)(b+1)-2\big)+r+a(b-2h).
$$

The [small schemes](families.csv) establish the values of $r$ after permuting the coefficient axes of the matrix multiplication tensor. The permutation acts on scalar coefficients. Every product still has the form $U(A)V(B)$.

### Choose the frames

Use the [even cyclic identity](../odd_windows/PROOF.md#3-the-even-identity) with $k$ stages of $(a+1)(b+1)-2$ products. In dimension $d=a,b$, take the vectors $x(t)$ for $0\le t<k$ in cyclic order, with coordinates indexed by $0\le j<d$,

$$
x_j(t)=\prod_{i=0}^{j-1}(t-i)\prod_{i=k-d+1+j}^{k-1}(t-i).
$$

These polynomials have degree $d-1$. Their evaluation matrix at $0,\ldots,d-1$ is triangular with nonzero diagonal, so they form a basis for polynomials of degree less than $d$. Evaluation at any $d$ distinct points is invertible. Every required window is therefore a basis, including those that cross the cut.

The first $m$ vectors span the first $m$ coordinates and the last $d-m$ span the complementary coordinates. This follows from the indicated roots and independence. Thus the partial sums of the window projectors after a cut at stage zero are prefix projections. Write them as $P_m$ on the $a$ axis and $Q_m$ on the $b$ axis, saturated at the identity.

### Copy contributions across the cut

Use one-based row and coordinate indices here. Denote the paired input columns by $b_{+p},b_{-m}$ and the new one by $b_*$. In the [cut identity](../rectangular_windows/GEOMETRY.md#cutting-the-cycle) the mixed contribution from $-m$ to $+p$ after the cut acts on $A$ by

$$
2P_m A Q_p-\alpha_{mp}P_m A-\beta_{mp}A Q_p,
\quad \alpha_{mp}=2[m<p]+[m=p],\quad \beta_{mp}=2[m>p]+[m=p].
$$

Set $\delta_h=-1,\ \delta_{h+1}=1$ and all other $\delta_p=0$. Copy the post-cut parts of $+p$ into the extra output with weights $\delta_p$. Copy the minus outputs with weights $\sum_p\delta_p\alpha_{mp}$ to cancel the middle term. Only $-h$ and $-(h+1)$ have nonzero weight, both one. These copies reuse computed products. Since $E=Q_{h+1}-Q_h=e_{h+1}e_{h+1}^{\mathsf T}$, the outstanding contribution is

$$
Aw-2\sum_{m=1}^{b-1} P_m A E b_{-m},\qquad
w=b_*-\sum_p\delta_p Q_p b_{+p}+\sum_{m=1}^{b-1}\sum_p\delta_p\beta_{mp}Q_p b_{-m}.
$$

### Pay for both outputs once

Subtract $u$ from input $+h$ in the cyclic stages. Output $+h$ then needs $Au$ and the new column needs the displayed correction with $v=w-Q_hu$ in place of $w$.

For $1\le j\le h$, set $j'=b-h+j$ and $u_j=u_{j'}=w_j-w_{j'}$. Put every other entry of $u$ equal to zero. Now $v_j=v_{j'}=w_{j'}$. Both outputs therefore use the same $h$ columns $A_{:,j}+A_{:,j'}$, with right forms $u_j$ and $v_j$. One $\langle a,h,2\rangle$ product supplies these contributions for $r$ products.

Exactly $b-2h$ coordinates remain. They affect only the extra output. The strict inequality $2h<b$ leaves coordinate $h+1$ unpaired. In row $i$, multiply $A_{i,h+1}$ by

$$
v_{h+1}-2\sum_{m=i}^{b-1}(b_{-m})_{h+1}.
$$

This includes the entire rank-one remainder. The other unpaired coordinates use $A_{ij}v_j$, giving $a(b-2h)$ products in all. Adding the cyclic cost proves the bound for every allowed $k$. The finite samples in the catalogue use separately chosen coordinates to control coefficient sizes.
