# Odd windows and coefficient refinements

[MMC release index](matmulcatalog-index.json) · [Proof](PROOF.md) · [Generator](family.py) · [Recipes and earlier files](recipes.csv) · [Coefficient measures](coefficients.csv) · [Results and checksums](results.csv)

## One column constraint gives many eliminations

For $a,b\ge1$ and $k>\max(a,b)$, put $c=(a+1)(b+1)-2$. Two cyclic sequences of vectors give ordered bilinear schemes over $\mathbb Q$ with

$$
R(a,b,2k)\le kc,\qquad R(a,b,2k-1)\le kc-(a+b-1).
$$

Embed the odd input into the even window by imposing $B_{p_0}=B_{p_1}+B_{q_0}+B_{q_1}$, then drop output $p_0$. This makes two column forms coincide. At each of $a+b-1$ offsets the remaining input factors satisfy a telescoping relation. The groups are disjoint, so one product can be deleted in each. The [proof](PROOF.md) includes the even identity in arbitrary dimensions and the exact weights after deletion.

At the smallest possible period, ⟨10,16,33⟩ takes $17\cdot185-25=3120$ products and ⟨13,16,33⟩ takes $17\cdot236-28=3984$. At larger widths a shorter even cycle can share work with the last column. For example, ⟨7,8,43⟩ takes $21\cdot70+48=1518$. The [rectangular construction](../rectangular_windows/GEOMETRY.md) and its [input list](../rectangular_windows/inputs.csv) describe the correction used in these sums. The two formulas give upper bounds. They make no claim of optimality.

## Coefficients

Each expression links to the frame or transformation plan. A subtraction denotes projection. A sum denotes an even window plus the shared column correction. $D$ is the least common denominator. The last column links to the previous selection with its denominator or integer class. Some shorter schemes need larger denominators. Integer alternatives work without division. A fractional scheme requires $D$ to be invertible.

| Format | Products | $D$ | Expression | Fractional files | Earlier products and JSON |
|---|---:|---:|---|---|---:|
| ⟨4,4,16⟩ | **182** | 12 | [basis change](plans/4x4x16.json) | [JSON](../../schemes/odd_windows/4x4x16_m182_Q.json.gz) · [TXT](../../schemes/odd_windows/4x4x16_182.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x4x16_rank182_tensor.mpl.gz) | [182 D=24](../../schemes/balanced/4x4x16_m182_Q.json.gz) |
| ⟨4,6,33⟩ | **550** | 12 | [16 × 33 + 22](plans/4x6x33.json) | [JSON](../../schemes/odd_windows/4x6x33_m550_Q.json.gz) · [TXT](../../schemes/odd_windows/4x6x33_550.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x6x33_rank550_tensor.mpl.gz) | [558 D=2](../../schemes/balanced/4x6x33_m558_Q.json.gz) |
| ⟨4,7,15⟩ | **294** | 2 | [8 × 38 − 10](plans/4x7x15.json) | [JSON](../../schemes/odd_windows/4x7x15_m294_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x15_294.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x15_rank294_tensor.mpl.gz) | [294 D=6](../../schemes/window_derivatives/4x7x15_m294_Q.json.gz) |
| ⟨4,7,16⟩ | **304** | 2 | [8 × 38](plans/4x7x16.json) | [JSON](../../schemes/odd_windows/4x7x16_m304_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x16_304.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x16_rank304_tensor.mpl.gz) | [304 D=6](../../schemes/rectangular_windows/4x7x16_m304_Q.json.gz) |
| ⟨4,7,37⟩ | **708** | 120 | [18 × 38 + 24](plans/4x7x37.json) | [JSON](../../schemes/odd_windows/4x7x37_m708_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x37_708.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x37_rank708_tensor.mpl.gz) | [721 ZT](../../schemes/balanced/4x7x37_m721_ZT.json.gz) |
| ⟨4,7,39⟩ | **746** | 60 | [19 × 38 + 24](plans/4x7x39.json) | [JSON](../../schemes/odd_windows/4x7x39_m746_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x39_746.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x39_rank746_tensor.mpl.gz) | [759 ZT](../../schemes/balanced/4x7x39_m759_ZT.json.gz) |
| ⟨4,7,41⟩ | **784** | 12 | [20 × 38 + 24](plans/4x7x41.json) | [JSON](../../schemes/odd_windows/4x7x41_m784_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x41_784.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x41_rank784_tensor.mpl.gz) | [801 D=2](../../schemes/balanced/4x7x41_m801_Q.json.gz) |
| ⟨4,7,43⟩ | **822** | 2520 | [21 × 38 + 24](plans/4x7x43.json) | [JSON](../../schemes/odd_windows/4x7x43_m822_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x43_822.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x43_rank822_tensor.mpl.gz) | [840 ZT](../../schemes/balanced/4x7x43_m840_ZT.json.gz) |
| ⟨4,7,45⟩ | **860** | 12 | [22 × 38 + 24](plans/4x7x45.json) | [JSON](../../schemes/odd_windows/4x7x45_m860_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x45_860.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x45_rank860_tensor.mpl.gz) | [881 ZT](../../schemes/balanced/4x7x45_m881_ZT.json.gz) |
| ⟨4,7,47⟩ | **898** | 2520 | [23 × 38 + 24](plans/4x7x47.json) | [JSON](../../schemes/odd_windows/4x7x47_m898_Q.json.gz) · [TXT](../../schemes/odd_windows/4x7x47_898.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x7x47_rank898_tensor.mpl.gz) | [909 D=30240](../../schemes/balanced/4x7x47_m909_Q.json.gz) |
| ⟨4,8,61⟩ | **1318** | 12 | [30 × 43 + 28](plans/4x8x61.json) | [JSON](../../schemes/odd_windows/4x8x61_m1318_Q.json.gz) · [TXT](../../schemes/odd_windows/4x8x61_1318.txt.gz) · [Maple](../../catalogue/maple/odd_windows/4x8x61_rank1318_tensor.mpl.gz) | [1342 D=30240](../../schemes/balanced/4x8x61_m1342_Q.json.gz) |
| ⟨5,7,73⟩ | **1686** | 6 | [36 × 46 + 30](plans/5x7x73.json) | [JSON](../../schemes/odd_windows/5x7x73_m1686_Q.json.gz) · [TXT](../../schemes/odd_windows/5x7x73_1686.txt.gz) · [Maple](../../catalogue/maple/odd_windows/5x7x73_rank1686_tensor.mpl.gz) | [1720 ZT](../../schemes/balanced/5x7x73_m1720_ZT.json.gz) |
| ⟨7,8,43⟩ | **1518** | 2520 | [21 × 70 + 48](plans/7x8x43.json) | [JSON](../../schemes/odd_windows/7x8x43_m1518_Q.json.gz) · [TXT](../../schemes/odd_windows/7x8x43_1518.txt.gz) · [Maple](../../catalogue/maple/odd_windows/7x8x43_rank1518_tensor.mpl.gz) | [1574 D=24](../../schemes/balanced/7x8x43_m1574_Q.json.gz) |
| ⟨8,10,33⟩ | **1619** | 360 | [16 × 97 + 67](plans/8x10x33.json) | [JSON](../../schemes/odd_windows/8x10x33_m1619_Q.json.gz) · [TXT](../../schemes/odd_windows/8x10x33_1619.txt.gz) · [Maple](../../catalogue/maple/odd_windows/8x10x33_rank1619_tensor.mpl.gz) | [1648 D=120](../../schemes/balanced/8x10x33_m1648_Q.json.gz) |
| ⟨8,10,35⟩ | **1716** | 360 | [17 × 97 + 67](plans/8x10x35.json) | [JSON](../../schemes/odd_windows/8x10x35_m1716_Q.json.gz) · [TXT](../../schemes/odd_windows/8x10x35_1716.txt.gz) · [Maple](../../catalogue/maple/odd_windows/8x10x35_rank1716_tensor.mpl.gz) | [1747 D=120](../../schemes/balanced/8x10x35_m1747_Q.json.gz) |
| ⟨10,11,35⟩ | **2300** | 720 | [17 × 130 + 90](plans/10x11x35.json) | [JSON](../../schemes/odd_windows/10x11x35_m2300_Q.json.gz) · [TXT](../../schemes/odd_windows/10x11x35_2300.txt.gz) · [Maple](../../catalogue/maple/odd_windows/10x11x35_rank2300_tensor.mpl.gz) | [2339 D=120](../../schemes/balanced/10x11x35_m2339_Q.json.gz) |
| ⟨10,16,33⟩ | **3120** | 120 | [17 × 185 − 25](plans/10x16x33.json) | [JSON](../../schemes/odd_windows/10x16x33_m3120_Q.json.gz) · [TXT](../../schemes/odd_windows/10x16x33_3120.txt.gz) · [Maple](../../catalogue/maple/odd_windows/10x16x33_rank3120_tensor.mpl.gz) | [3124 Z](../../schemes/10x16x33_m3124_Z.json.gz) |
| ⟨11,16,35⟩ | **3576** | 120 | [17 × 202 + 142](plans/11x16x35.json) | [JSON](../../schemes/odd_windows/11x16x35_m3576_Q.json.gz) · [TXT](../../schemes/odd_windows/11x16x35_3576.txt.gz) · [Maple](../../catalogue/maple/odd_windows/11x16x35_rank3576_tensor.mpl.gz) | [3619 D=360](../../schemes/balanced/11x16x35_m3619_Q.json.gz) |
| ⟨13,16,33⟩ | **3984** | 5040 | [17 × 236 − 28](plans/13x16x33.json) | [JSON](../../schemes/odd_windows/13x16x33_m3984_Q.json.gz) · [TXT](../../schemes/odd_windows/13x16x33_3984.txt.gz) · [Maple](../../catalogue/maple/odd_windows/13x16x33_rank3984_tensor.mpl.gz) | [3985 D=60](../../schemes/balanced/13x16x33_m3985_Q.json.gz) |
| ⟨13,16,37⟩ | **4421** | 240240 | [18 × 236 + 173](plans/13x16x37.json) | [JSON](../../schemes/odd_windows/13x16x37_m4421_Q.json.gz) · [TXT](../../schemes/odd_windows/13x16x37_4421.txt.gz) · [Maple](../../catalogue/maple/odd_windows/13x16x37_rank4421_tensor.mpl.gz) | [4462 D=78120](../../schemes/balanced/13x16x37_m4462_Q.json.gz) |
| ⟨13,16,39⟩ | **4657** | 720720 | [19 × 236 + 173](plans/13x16x39.json) | [JSON](../../schemes/odd_windows/13x16x39_m4657_Q.json.gz) · [TXT](../../schemes/odd_windows/13x16x39_4657.txt.gz) · [Maple](../../catalogue/maple/odd_windows/13x16x39_rank4657_tensor.mpl.gz) | [4709 D=78120](../../schemes/balanced/13x16x39_m4709_Q.json.gz) |
| ⟨14,15,39⟩ | **4694** | 2520 | [19 × 238 + 172](plans/14x15x39.json) | [JSON](../../schemes/odd_windows/14x15x39_m4694_Q.json.gz) · [TXT](../../schemes/odd_windows/14x15x39_4694.txt.gz) · [Maple](../../catalogue/maple/odd_windows/14x15x39_rank4694_tensor.mpl.gz) | [4737 D=120](../../schemes/balanced/14x15x39_m4737_Q.json.gz) |

## Fixed product counts

| Format | Products | Common denominator | Nonzeros | Largest magnitude |
|---|---:|---:|---:|---:|
| ⟨4,4,16⟩ | 182 | 24 → 12 | 6660 → 5736 | 24 → 24 |
| ⟨4,7,15⟩ | 294 | 6 → 2 | 6551 → 4810 | 3 → 2 |
| ⟨4,7,16⟩ | 304 | 6 → 2 | 7043 → 5220 | 3 → 2 |

The first plan starts with the [balanced grid](../../schemes/balanced/4x4x16_m182_Q.json.gz). For the other two, [frame_search.py](frame_search.py) fixes the first five vectors in dimension four to the standard basis and its sum. It normalizes the next three vectors successively in the preceding basis modulo 3. This search gives one normalized cycle. Replacing each nonzero coordinate of the last three representatives by itself or its multiple by $-2$ gives 154 lifts with all relevant minors powers of two in absolute value. The chosen cycle has 28 minors of magnitude 1 and 12 of magnitude 2, counting repetitions over all windows.

In each [plan](plans), the matrices are stored in cyclic order $U,V,W$, with $W$ the transpose of the output weights. Indices in the operation log start at zero. A diagonal change acts by $X_h\mapsto D_h X_h D_{h+1}^{-1}$ with indices modulo three. Write $X,Y,Z$ for the factors beginning at $h$.

* `B` adds $f$ times row $j$ to row $i$ of each $X$ and subtracts $f$ times column $i$ from column $j$ of each $Z$.
* `F` replaces $Y_i$ by $Y_i+fY_j$ and $Z_j$ by $Z_j+gZ_i$ when $fX_i+gX_j=0$. The two extra terms cancel.
* `T` scales a term by $p,q,1/(pq)$ in the original cyclic order.

### Denominator certificates

Consider the rational number

$$
I_{ij}=\operatorname{tr}(U_iV_jW_j)\operatorname{tr}(U_jV_iW_i).
$$

Simultaneous changes of the three bases preserve each trace by conjugation. Rescaling any term with factors whose product is one gives reciprocal scalings in the two traces. If the common denominator is $D$, then $D^6 I_{ij}$ is integral. Relabelling the terms merely relabels the pairs.

For ⟨4,4,16⟩ the pairs (52,77) and (34,66), numbered from one, give $153/256$ and $529/324$. Hence $12$ divides $D$, and the new coefficients attain 12. For the two original ⟨4,7,n⟩ files the divisibility requirement is 6. Changing the frame gives two new schemes attaining 2. These bounds concern the orbit under basis changes, term scalings and permutations. Other operations, including a change of frame or a pair replacement, need not preserve these invariants. [denominators.py](denominators.py) checks the witnesses in the original and selected files.

## Reconstruction and verification

Run from the repository root with Python 3.10 or later. The family generator uses only the standard library. The default polynomial frames exhibit the bound. The selected files use the frames and adjustments in the individual plans.

~~~sh
python3 construction/odd_windows/family.py 4 7 8 odd.json
python3 construction/odd_windows/family.py 4 7 8 even.json --even
python3 construction/rectangular_windows/verify.py odd.json even.json
python3 construction/odd_windows/frame_search.py
python3 construction/odd_windows/denominators.py
~~~

The full reconstruction also uses NumPy and SymPy for the shared column corrections. It compares each decompressed JSON file byte for byte and checks its SHA-256 digest. Add `--out DIR` to save uncompressed copies.

~~~sh
python3 construction/odd_windows/rebuild.py --all
python3 construction/odd_windows/verify.py --all --encodings --pairs --jobs 3
python3 verify.py --odd-windows-mmc
~~~

The [independent checker](verify.py) needs a C++17 compiler and GMP. It reads the published factors directly and checks all ordered Brent equations exactly. It compares TXT and Maple with JSON, accounting for the output transpose. Full column ranks of $U_i\otimes V_i$, $V_i\otimes W_i$ and $W_i\otimes U_i$ modulo 1000000007 certify independence over the rationals. This rules out a further elimination by a linear relation within one of these three sets of pairs. The [root verifier](../../verify.py) can check all three encodings with `--odd-windows` using Python alone.
