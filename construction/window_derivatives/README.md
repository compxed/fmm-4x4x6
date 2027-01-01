# Projections and compositions of rectangular windows

[Results and coefficient paths](results.csv) · [MMC release index](matmulcatalog-index.json) · [Recipes](recipes.csv) · [Coefficient measures](coefficients.csv) · [Input blocks](inputs.csv) · [Sources](SOURCES.md)

The [⟨4,7,15⟩ scheme](../../schemes/window_derivatives/4x7x15_m294_Q.json.gz) uses **294 ordered products**. Projecting the width-16 window removes four products. Six exact relations among the remaining pairs of input forms eliminate another six. The [⟨10,13,27⟩ scheme](../../schemes/window_derivatives/10x13x27_m2106_Q.json.gz) uses the same idea with a different factor pair. Four products vanish and eighteen relations reduce the cost from 2,128 to **2,106**.

The files give upper bounds over the rationals. The coefficients are central and the left input always multiplies the right input. Each format has a dense MMC JSON file, a text file and a Maple triad. See the [coefficient conventions](../../README.md#coefficient-conventions) for the orientation of the output.

## Projecting a window

Let the parent have width $n+1$. Pick two vectors $v,w$ with $v^T w \ne 0$ and choose a pivot $i$ with $v_i w_i\ne0$. Let $J$ have columns $e_j-(v_j/v_i)e_i$ for $j\ne i$, and let $D_i$ delete coordinate $i$. Then

$$
Y=D_i\left(I-\frac{wv^T}{v^Tw}\right), \qquad YJ=I_n .
$$

Replace $B$ by $BJ^T$ and multiply the output on the right by $Y^T$. Both maps can be absorbed into the factors. For ⟨4,7,15⟩ the saved directions are $v=e_0$ and $w=e_0-e_8/2$ with zero-based indices.

Every direct projection listed in [recipes.csv](recipes.csv) uses $a+b-1$ fewer products than its even-width parent. For $n=2s-1$ the observed cost is

$$
s\big((a+1)(b+1)-2\big)-(a+b-1).
$$

A later [telescoping proof](../odd_windows/PROOF.md) establishes the elimination count for arbitrary positive frame dimensions and every admissible period. The [all-width bounds](../rectangular_windows/README.md#bounds-for-all-widths) use a separate construction.

## Pair elimination and aligned blocks

A relation $\sum_t \lambda_t U_t\otimes V_t=0$ with $\lambda_p=1$ allows deletion of product $p$. Replace each surviving $W_t$ by $W_t-\lambda_t W_p$. The same calculation applies cyclically to VW or WU. A modified factor that becomes zero removes another product.

In an uneven Strassen layout, permuting the internal coordinates changes which forms survive at the shorter edges. For [⟨13,14,28⟩](../../schemes/window_derivatives/13x14x28_m2979_Q.json.gz) the splits are $7+6$, $7+7$ and $16+12$. In each largest subproblem move index 6 to the end of the first axis and indices 1, 2, 3, 14 to the end of the last axis. All 2,990 products survive the embedding. Eleven independent UV relations then leave **2,979**. The [⟨11,17,32⟩ scheme](../../schemes/window_derivatives/11x17x32_m3503_Q.json.gz) eliminates two products through VW and [⟨12,13,31⟩](../../schemes/window_derivatives/12x13x31_m2810_Q.json.gz) eliminates two through WU.

The [plans](plans.json.gz) contain the block decompositions, projections, permutations, exact relations and final term scalings. The basic and optimized plans are separate so a subproblem can use its original factors when the outer construction depends on them. Rules `a`, `b` and `c` split the indicated dimension. `K` is a tensor product and `P 2` projects the width. In `S j x y z`, `j` indexes [masks.json](masks.json) from zero and the remaining integers give the three first block sizes. The relation axes 0, 1 and 2 mean UV, VW and WU. The input list in each recipe records the distinct leaf formats.

## Trilinear aggregation

The [⟨22,22,23⟩ input](inputs/22x22x23_m5415.json.gz) comes from an independent construction based on Pan's trilinear aggregation on a weighted hyperplane. Restricting two axes of the order-23 construction removes $4d^2+10d$ products at $d=11$, giving $6009-594=5415$. This input has its own digest in [inputs.csv](inputs.csv). It is a component of these schemes.

* [⟨22,22,29⟩](../../schemes/window_derivatives/22x22x29_m7189_Q.json.gz) uses $5415+825+949=7189$ products.
* [⟨22,28,29⟩](../../schemes/window_derivatives/22x28x29_m9481_Q.json.gz) uses $7189+2292=9481$ products.
* [⟨22,29,31⟩](../../schemes/window_derivatives/22x29x31_m10488_Q.json.gz) uses $7189+3299=10488$ products.

## Coefficients

For [⟨7,11,22⟩](../../schemes/window_derivatives/7x11x22_m1091_Q.json.gz), a 65-product block and a 168-product block replace a single 233-product input. The largest coefficient magnitude falls from 28,984 to 15 and the least common denominator from 21,840 to 420. The total stays at 1,091. Other changes multiply each term's three factors by scalars whose product is one. The [balancing log](balancing.csv) reports both measures before and after each change. In particular, ⟨11,14,26⟩ has peak 15 but its common denominator still has 57 digits. Use exact integers when reading these fields.

## Reconstruction and verification

Run from the repository root with Python 3.10 or later. Reconstruction uses the standard library, verifies each recorded relation over the rationals and compares the rebuilt JSON byte for byte with the decompressed file. It starts from the coefficient blocks in [inputs.csv](inputs.csv).

~~~sh
python3 construction/window_derivatives/rebuild.py 4x7x15 13x14x28 22x22x29
python3 construction/window_derivatives/rebuild.py --all --jobs 3
~~~

The [independent verifier](verify.py) needs g++ with C++17 and GMP including its C++ headers. It reads no plans or input blocks. It checks hashes and coefficient measures, evaluates every Brent equation exactly, and can compare both other encodings with JSON. The text format stores the output by rows. The Maple and MMC formats store it by columns.

~~~sh
python3 construction/window_derivatives/verify.py --pairs --encodings 4x7x15 11x17x32
python3 construction/window_derivatives/verify.py --all --pairs --encodings --jobs 3
~~~

The pair test checks column ranks modulo 1,000,000,007. All denominators are invertible modulo this prime. Full rank certifies a nonzero minor over the rationals. Every final scheme has full rank in all three pairs. This rules out another direct elimination of the same kind on the saved factors. It leaves open other decompositions and the minimum product count.

The [root verifier](../../verify.py) also supports `--window-derivatives` for all three encodings and `--window-derivatives-mmc` for JSON alone.
