# Matrix products with a shortened block

[Results and denominators](catalogue/shortened.csv) · [Plan](construction/shortened_plan.json) · [Generator](construction/shortened.py) · [Verifier](verify.py) · [Sources](SOURCES.md#shortened-blocks)

This group contains 18 direct constructions and three sums. Three of the direct constructions replace earlier 3200-product restrictions. The other 15 direct constructions and the three sums add 18 formats to the [previous release](https://github.com/compxed/fmm-4x4x6/tree/a275ea506180f52ed01badd5bd4354420a3bb2f1). The counts are upper bounds for exact bilinear multiplication over the rationals.

## The block count

Take an outer scheme of rank at most $r$. In one of its index spaces, of dimension $a$, choose a vector $e$ and a covector $\eta$ with $\eta(e)\ne 0$. Geometrically, the point $[e]$ lies outside the hyperplane $\ker\eta$. The index occurs in two coefficient factors. For each of these factors, fixing the other coordinate gives a vector along the chosen index. Call such a vector a fibre.

Mark an outer term if all fibres of the first factor lie in the span of $e$, or if all fibres of the second factor lie in the span of $\eta$. Count each term once, including terms that meet both conditions. Let $h$ be the number of marked terms.

Use a full inner block of size $b$ along this axis, except at the last outer coordinate where the block has size $b-k$, with $0<k<b$. The new axis has size $ab-k$. The two other dimensions are the products of the corresponding outer and inner dimensions. Let $R$ be the cost of the full inner scheme and $S$ that of the inner scheme with this one axis shortened. The cost is at most

$$
(r-h)R+hS.
$$

## Why this works

Write the tensor in trilinear form as the sum of $A_{ij} B_{j\ell} D_{i\ell}$ over the three indices, with $D$ dual to the output. The coefficient factors U, V and W are the linear forms in A, B and D. Changing one index by a matrix $P$ in one factor and by $P^{-T}$ in the other preserves the contraction. In coordinates, summing over the shared index gives $P^T P^{-T}=I$.

Choose $P$ so that $Pe$ and $P^{-T}\eta^T$ both lie on the last coordinate line. This is possible since $\eta(e)\ne 0$. In the [generator](construction/shortened.py), the first rows of $P$ form a basis for the annihilator of $e$ and the last row is $\eta/\eta(e)$. The generator checks both matrices are dual. Its axis numbers start at zero.

| Axis | First factor, acted on by P | Second factor, acted on by the inverse transpose |
|---|---|---|
| 0, rows | W, first index | U, first index |
| 1, inner | U, second index | V, first index |
| 2, columns | V, second index | W, second index |

Replace each outer coordinate by a block and set the final $k$ coordinates of the last block to zero in both affected inputs of the trilinear form. For a marked term one of the two outer factors uses only the last block on this axis. Its corresponding inner form vanishes at those $k$ coordinates. Every summand of that term's inner contraction involving one of those coordinates therefore vanishes, even if the other factor still uses full blocks. We can omit those coordinates in both factors and apply the smaller inner algorithm. The remaining terms use the full inner algorithm with zero padding.

This argument selects the inner scheme separately for each outer term. Relabelling the dimensions permutes tensor indices. On returning to the bilinear convention each product multiplies a form in A by a form in B, in that order. The coefficient identities also hold in associative rings with identity in which the corresponding denominators are invertible.

## Three revised bounds

For ⟨9,24,26⟩ use [⟨3,4,9⟩ in 80 products](schemes/3x4x9_m80_Q.json) as the outer scheme and ⟨3,6,3⟩ in 40 products as the full inner scheme. On the column axis take

$$
e=(1,0,-1)\otimes(1,0,-1),\qquad \eta=(1,0,0)\otimes(1,0,0).
$$

Here $\eta(e)=1$. Number the products starting at one. The rows of V lie in the span of $e$ for terms 3, 10, 37 and 46. The rows of W lie in the span of $\eta$ for terms 1, 2 and 3. Term 3 occurs in both lists, giving six marked terms. The smaller ⟨3,6,2⟩ block costs 30 by joining two ⟨2,3,3⟩ schemes. The total is **74 × 40 + 6 × 30 = 3140**. Removing two coordinates gives ⟨9,24,25⟩ at 74 × 40 + 6 × 18 = 3068.

For ⟨9,23,27⟩ use the same outer and inner schemes. On axis 1 take $e=(2,1,1,2)$ and $\eta=(0,0,0,1)$. Terms 20, 29, 46, 74, 76, 77 and 78 use ⟨3,5,3⟩ in 36 products. The total is **73 × 40 + 7 × 36 = 3172**.

For ⟨12,17,27⟩ use the same outer scheme with ⟨6,3,3⟩. On axis 0 take the first standard basis vector and its dual. Fourteen terms use ⟨5,3,3⟩. Before sorting the dimensions the format is ⟨17,12,27⟩. The total is **66 × 40 + 14 × 36 = 3144**.

## Three sums

The three sums reuse ⟨9,24,26⟩. Adding one or two inner coordinates gives 3140 + 234 = **3374** and 3140 + 347 = **3487**. Permuting to ⟨9,26,24⟩ and appending eight columns gives 3140 + 1158 = **4298**.

The last sum uses an auxiliary ⟨8,9,24⟩ scheme. Orient the [75-product input](construction/seeds/3x4x8_75.txt) as ⟨3,8,4⟩. Normalizing proportional W factors produces 15 groups of size two and 15 of size three. As in the [grid construction](GRID.md#derived-schemes), each group of size $s$ becomes a ⟨3,s,6⟩ product. The count is 15 × 30 + 15 × 40 = 1050. Appending a 108-product ⟨2,8,9⟩ scheme after a permutation gives 1158.

## Reproduction and verification

Run the following commands at the repository root with Python 3.10 or later. The first command compares 63 files byte for byte. Add `--out DIR` to write them elsewhere. The verifier parses each file independently and checks every coefficient of the tensor. It does not import the generator or read the plan.

~~~sh
python3 construction/shortened.py
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --shortened --kernel /tmp/fmm-check --jobs 3
~~~

The [optional kernel](GRID.md#exact-verification) requires a little-endian host and unsigned 128-bit integer support. The pure Python command is `python3 verify.py --shortened`. The 21 schemes require 689,464,091 checks per encoding and 2,068,392,273 across TXT, MMC JSON and Maple.
