# Cyclic schemes for rectangular matrix products

The [generator](construction/cyclic.py) uses one formula for 24 parameter triples, including [seven cases with 2K > 32](README.md#seven-larger-cyclic-schemes). The [verifier](verify.py) independently checks the finite coefficient identities for those triples, six restrictions and three sums. The verification establishes the listed upper bounds. The scope here is finite. A general proof for arbitrary parameters is outside this release.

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

## Six restrictions

Start with any of the six parents listed in [Column restrictions](README.md#column-restrictions). To multiply by a matrix with one fewer column, insert a zero column at the first position of B and remove the first column of the result. In coefficient form, delete the first column of each V and W. A term with a zero factor now contributes nothing. The generator checks that exactly three terms vanish for each of the six parents. No division is needed.

## Three sums

Column concatenation keeps U unchanged and pads V and W with zeros outside their assigned columns. The permutation ⟨a,b,c⟩ to ⟨a,c,b⟩ sends a coefficient triple $(U,V,W)$ to $(W,V^{\mathsf T},U)$. This relabels the indices in the Brent equations. The two input forms are always multiplied in their new input order. Applying the permutation before and after concatenation implements an inner dimension split.

The [auxiliary schemes](SOURCES.md#auxiliary-schemes) give these three constructions.

- **⟨3,7,25⟩** uses 16 columns of the 240-product scheme and nine of the 141-product scheme. The result uses 381 products with ternary coefficients.
- **⟨3,7,26⟩** uses column widths 16, 6 and 4. For the middle block split the inner dimension into 3 and 4, using ⟨3,3,6⟩ and ⟨3,4,6⟩. The final block permutes ⟨3,4,7⟩. The count is 240 + (40 + 54) + 63 = 397.
- **⟨3,8,31⟩** uses column widths 24 and 7. The first block splits the inner dimension into 3 and 5, combining four copies of ⟨3,3,6⟩ with the cyclic ⟨3,5,24⟩. The final block combines two copies of ⟨3,4,7⟩. The count is (4 × 40 + 264) + 2 × 63 = 550.

The latter two sums have least common denominator 8 and require 2 to be invertible. Every product count is checked by exact coefficient comparison over the integers after clearing denominators.
