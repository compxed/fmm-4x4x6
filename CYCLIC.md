# Cyclic schemes for rectangular matrix products

The [cyclic generator](construction/cyclic.py) gives 24 directly tabulated schemes, including [seven cases with 2K > 32](HISTORY.md#seven-larger-cyclic-schemes). The [verifier](verify.py) independently checks the finite coefficient identities for those triples, five single-column restrictions, [16 structured restrictions](#structured-restrictions) and three sums. The verification establishes the listed upper bounds. The scope here is finite. A general proof for arbitrary parameters is outside this release.

## Coordinates

Let N and M divide K. The target product has shape ⟨N−1,M−1,2K⟩. Label the coordinates of the last dimension, in storage order, by

$$
L_0,\ldots,L_{K-1},R_0,\ldots,R_{K-1}.
$$

Use row labels modulo N, inner labels modulo M and vertices modulo K. Extend A by appending a zero row and a zero column. Extend B by appending a row that is the negative sum of its other rows. Apply the same row extension to an auxiliary (N−1) × 2K matrix D that pairs entrywise with the output. The extended rows of B and D each sum to zero. This last convention describes how to turn a linear form on D into the coefficients of an output matrix.

## One cut

For each vertex i, use the local order

$$
L_{i+1},R_{i+1},L_{i+2},R_{i+2},\ldots,L_{i+K},R_{i+K}.
$$

For j ≥ 2 let $c_j$ be the sum of the coordinate vectors in positions 2 through j, using sign +1 for R and −1 for L. Let $d_j$ use +1 for both. Take $c_0,c_1,d_0,d_1$ to be zero. All these vectors depend on the cut i.

Write $S_q$ for the sum of extended B rows with labels $i+1,\ldots,i+q$ and $T_r$ for the corresponding sum of D rows. The empty sums and the full sums $S_M,T_N$ vanish.

For $1\le r\le N$ and $1\le q\le M$, omit $(N,1)$ and $(1,M)$, where the A form is zero. In the following expression $A_{a,b}$ refers to the extended entry with labels $i+a$ and $i+b$ modulo N and M respectively.

$$
U(A)=-A_{1,q}-A_{0,0}+A_{0,q}+A_{1,1}-A_{r,1}+A_{r,0}.
$$

$$
V(B)=\langle S_q,c_{2r-1}-c_{2q}\rangle
     -\langle S_{q-1},c_{2r-1}-c_{2q-2}\rangle.
$$

$$
W(D)=\langle T_r,d_{2r}-d_{2q-1}\rangle
     -\langle T_{r-1},d_{2r-2}-d_{2q-1}\rangle.
$$

Use the coefficient matrix of $W(D)$ in the original coordinates of D as the output weight for the product $U(A)V(B)$. Eliminating a final row whose entries sum with the other rows to zero subtracts its coefficient vector from each retained row. This is the last operation of `prefix_form` in the generator.

There are $K(NM-2)$ terms. For example, $(N,M,K)=(4,8,8)$ gives ⟨3,7,16⟩ in $8(32-2)=240$ products. With $(7,7,7)$ the same construction gives ⟨6,6,14⟩ in $7(49-2)=329$. For ⟨6,7,112⟩, the cycle has length lcm(7,8) = 56, giving 56 × (7 × 8 − 2) = 3024 products. All 24 direct cyclic schemes use only −1, 0 and 1.

The earlier [generator](https://github.com/compxed/fmm-4x4x6/blob/4d4f0a020d78651b8e0ef7459f6dda7f65521470/construction/cyclic.py) already implements the formula. The seven larger instances now have explicit coefficients and independent checks of all 41,596,480 Brent equations per encoding. Run `python3 verify.py --large` from the repository root.

## Single-column restrictions

Start with any of the five parents listed in [Column restrictions](HISTORY.md#column-restrictions). To multiply by a matrix with one fewer column, insert a zero column at the first position of B and remove the first column of the result. In coefficient form, delete the first column of each V and W. A term with a zero factor now contributes nothing. The generator checks that exactly three terms vanish for each of the five parents. No division is needed.

## Structured restrictions

The [restriction generator](construction/restrictions.py) starts from a cyclic product. Its `PLANS` give the parameters, the steps and the expected count after every step. Each step restricts a single index space of the current format ⟨a,b,c⟩. The two coefficient factors carrying that index must change together.

Let the chosen space have dimension $h$. Choose a column $e$ and a row $\eta$ with $d=\eta e=\pm1$. In the code, signed one-based positions represent nonzero entries. For example, `(1, -2)` means $(1,-1,0,\ldots,0)$. At every step the positions refer to the current coordinates. Choose $j$ as the first position with $\eta_j=1$. Let $D$ delete coordinate $j$. Let $f_i$ be the standard basis vectors of the original space. Use the columns $J_i$ for $i\ne j$ in their original order and set

$$
J_i=f_i-\eta_i f_j,\qquad P=D(dI-e\eta).
$$

Then $\eta J=0$, $Pe=0$ and $PJ=dI_{h-1}$. In the repository's row-major matrix convention apply the following maps.

| Reduced index | U | V | W |
|---|---|---|---|
| a | $J^{\mathsf T}U$ | $V$ | $PW$ |
| b | $UP^{\mathsf T}$ | $J^{\mathsf T}V$ | $W$ |
| c | $U$ | $VP^{\mathsf T}$ | $WJ$ |

The contraction on the reduced index in the Brent equations is now $PJ$. Multiplying W by $d$ restores the identity since $d^2=1$. Discard each term with a zero factor. If two terms agree up to signs in two factors, transfer both signs to the third factor and add those third factors. Drop any zero sums. The generator processes the pairs (U,V), (U,W) and (V,W) until the number of terms stops changing.

For ⟨11,11,23⟩ the cyclic formula with $N=M=K=13$ first gives ⟨12,12,26⟩ with 2171 products. The five restrictions are as follows.

| Index | Line e | Normal η | Products left |
|---|---|---|---:|
| a | (2) | (1, −2) | 2132 |
| b | (1, −2) | (1) | 1966 |
| c | (1, −14) | (1) | 1835 |
| c | (1) | (1, 14) | 1704 |
| c | (12) | (12) | 1700 |

For ⟨3,8,17⟩ and ⟨5,12,25⟩ the generator also matches the published coordinates. It uses a column addition followed by a permutation on V, the inverse transpose on W and simultaneous sign changes on U and W. These transformations preserve every coefficient identity. The two coordinate changes use only integers and have integer inverses.

Run `python3 construction/restrictions.py` to reconstruct all 16 restrictions and the 548-product sum. Run `python3 verify.py --restrictions` to check their three encodings independently.

## Three sums

Column concatenation keeps U unchanged and pads V and W with zeros outside their assigned columns. The permutation ⟨a,b,c⟩ to ⟨a,c,b⟩ sends a coefficient triple $(U,V,W)$ to $(W,V^{\mathsf T},U)$. This relabels the indices in the Brent equations. The two input forms are always multiplied in their new input order. Applying the permutation before and after concatenation implements an inner dimension split.

The [auxiliary schemes](SOURCES.md#auxiliary-schemes) give these three constructions.

- **⟨3,7,25⟩** uses 16 columns of the 240-product scheme and nine of the 141-product scheme. The result uses 381 products with ternary coefficients.
- **⟨3,7,26⟩** uses column widths 16, 6 and 4. For the middle block split the inner dimension into 3 and 4, using ⟨3,3,6⟩ and ⟨3,4,6⟩. The final block permutes ⟨3,4,7⟩. The count is 240 + (40 + 54) + 63 = 397.
- **⟨3,8,31⟩** uses column widths 17 and 14. Restricting ⟨4,9,20⟩ on a, b, c, c, c takes the count through 480 → 420 → 379 → 350 → 324 → 298. Append [Aviv Orly’s 250-product scheme](SOURCES.md#auxiliary-schemes) for ⟨3,8,14⟩. The result uses 298 + 250 = 548 products.

The last two sums require 2 to be invertible. Their least common denominators are 8 and 64 respectively. The verifier clears denominators and checks every coefficient of each identity over the integers.
