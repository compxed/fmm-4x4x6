# Rectangular cyclic windows

[Selected schemes](results.csv) · [MMC release index](matmulcatalog-index.json) · [Coefficients and operation counts](coefficients.csv) · [Window sizes and corrections](windows.csv) · [Geometric derivation](GEOMETRY.md) · [Inputs](inputs.csv)

Each product multiplies a linear form in the left matrix by a linear form in the right matrix, in that order. The bounds hold over $\mathbb Q$. A particular coefficient file also works over any ring in which its common denominator is a unit. The bounds make no claim of optimality.

## Bounds for all widths

Write $n=2k+e$ with $e\in\{0,1\}$. In the table $R(d,d,n)$ denotes the bilinear rank of multiplying a $d\times d$ matrix by a $d\times n$ matrix over $\mathbb Q$.

| Format | Widths | Upper bound | Extra products for odd widths |
|---|---|---|---|
| ⟨5,5,n⟩ | $n\ge12$ | $34k+23e$ | Two 2 × 2 Strassen blocks, a row of four products and a column of five |
| ⟨6,6,n⟩ | $n\ge14$ | $47k+33e$ | Three Strassen blocks and twelve individual products |
| ⟨8,8,n⟩ | $n\ge18$ | $79k+56e$ | Two ⟨4,3,2⟩ blocks of 20 products and sixteen individual products |

For ⟨6,6,n⟩ the [280-product block](../pair_reductions/inner/6x6x12_m280_Q.json.gz) strengthens the bound. Put $q=\lfloor(n-14)/12\rfloor$ and $r=n-12q$. Then

$$
R(6,6,n)\le 280q + 47\lfloor r/2\rfloor + 33(r\bmod 2).
$$

For $12\mid n$ use $280(n/12)$ products, also valid at $n=12$. The selected widths 28, 30, 31 and 32 use width 12 followed by widths 16, 18, 19 and 20. This gives 656, 703, 736 and 750 products respectively.

### Finite proof

Column blocks share the left input. Extend the right forms and output vectors of each block by zeros outside its columns. This adds the counts and preserves every ordered coefficient identity. The [release files](results.csv) and [supporting files](bases.csv) cover the following intervals.

* For $d=5$, remove blocks of width 12 until the final width lies in $[12,23]$. Each removed block costs $204=6\cdot34$.
* For $d=8$, remove blocks of width 18 until the final width lies in $[18,35]$. Each removed block costs $711=9\cdot79$.
* For $d=6$, the remainder $r$ lies in $[14,25]$. At $r=24$, two width-12 blocks cost 560. At all other remainders the listed files give the bound in the table. Removing 12 columns preserves parity and costs $280=6\cdot47-2$.

Thus a finite check of the coefficient tensors suffices for every stated width. The supporting files include the existing ⟨6,6,12⟩, ⟨6,6,14⟩ and ⟨8,8,18⟩ tensors and ten auxiliary cases. These inputs are separate from the selection for the release index.

## Generate any width

Run from the repository root with Python 3.10 or later. [family.py](family.py) uses the standard library. Omit `--out` to print the count and partition only. With `--out` it creates a new dense JSON or JSON.gz file, streaming one row at a time. A stored direct scheme can replace an equal-cost partition.

~~~sh
cd construction/rectangular_windows
python3 family.py 5 37
python3 family.py 6 43 --out /tmp/6x6x43.json.gz
python3 family.py 8 53 --out /tmp/8x8x53.json.gz
python3 verify.py /tmp/6x6x43.json.gz /tmp/8x8x53.json.gz
~~~

## How the schemes are built

[Two cyclic frames](GEOMETRY.md) have a common length $k$ and window sizes $a,b$. Each stage uses $(a+1)(b+1)-2$ products. At odd widths, $h$ pairs of columns share two outputs. The correction costs a scheme for $\langle a,h,2\rangle$ plus $a(b-2h)$ products, or $ab$ if $h=0$. The two possible orientations can have different costs. The columns `a` and `b` of [windows.csv](windows.csv) give the chosen order for each direct construction, including the auxiliary cases.

For ⟨5,7,17⟩ the cost is $8\cdot46+25+5=398$. For ⟨7,8,19⟩ the orientation $(8,7)$ gives $9\cdot70+40+8=678$. For [⟨8,8,19⟩](../../schemes/rectangular_windows/8x8x19_m767_Q.json.gz) nine stages and the correction use $9\cdot79+56=767$ products. Both the common denominator and the largest absolute coefficient are 2.

[plans.json.gz](plans.json.gz) maps each format to its ordered dimensions, frames `L` and `R`, pair count `h`, simplification moves and the SHA-256 digest of the uncompressed JSON. Sums specify the component widths in `parts`. The [builder](build.py) derives the factors from the frames, [balances](../cyclic_windows/scale.py) the scalar weight across the three factors and [replays](replay.py) the moves. A `B` move applies a shear and its inverse transpose on adjacent factors. An `F` move changes two terms with proportional factors so that the two cross terms cancel.

[Coefficient measures](coefficients.csv) record the number of nonzero entries and the largest absolute value before and after the moves. For sums, the initial counts use the same partition and the unchanged width-12 block. For ⟨8,8,19⟩ the count falls from 27,201 to 15,465. The direct addition count is `nnz - 2*products - a*n` in the published orientation, with no reuse of partial sums.

### Fewer additions at fixed product counts

For an even width $2k$, each of the $k$ stages uses $(a+1)(b+1)-2$ products. The choice of frames and the `B` and `F` moves above affect the number of additions. The two addition columns count direct evaluation of the same frames before and after the moves. They exclude scalar multiplications and reuse of partial sums.

| Format | Stages × products | Products | Initial additions | Final additions | D | Coefficients |
|---|---:|---:|---:|---:|---:|---|
| ⟨9,12,26⟩ | 13 × 128 | 1,664 | 86,910 | 50,719 | 30 | [JSON](../../schemes/rectangular_windows/9x12x26_m1664_Q.json.gz) · [TXT](../../schemes/rectangular_windows/9x12x26_1664.txt.gz) · [Maple](../../catalogue/maple/rectangular_windows/9x12x26_rank1664_tensor.mpl.gz) |
| ⟨9,14,30⟩ | 15 × 148 | 2,220 | 141,847 | 82,860 | 30 | [JSON](../../schemes/rectangular_windows/9x14x30_m2220_Q.json.gz) · [TXT](../../schemes/rectangular_windows/9x14x30_2220.txt.gz) · [Maple](../../catalogue/maple/rectangular_windows/9x14x30_rank2220_tensor.mpl.gz) |
| ⟨11,12,30⟩ | 15 × 154 | 2,310 | 169,510 | 127,717 | 60 | [JSON](../../schemes/rectangular_windows/11x12x30_m2310_Q.json.gz) · [TXT](../../schemes/rectangular_windows/11x12x30_2310.txt.gz) · [Maple](../../catalogue/maple/rectangular_windows/11x12x30_rank2310_tensor.mpl.gz) |

For example, the 82 basis changes and 30 two-term moves for ⟨9,12,26⟩ leave 54,281 nonzero coefficients. Direct evaluation takes $54{,}281 - 2 \cdot 1{,}664 - 9 \cdot 26 = 50{,}719$ additions. The common denominator $D$ stays fixed in each row. All three schemes require 2, 3 and 5 to be invertible.

## Verification and reconstruction

The [independent verifier](verify.py) needs Python 3.10+, g++ with C++17 and GMP development headers. It reads coefficient files without importing the construction. The [exact kernel](../frames/exact.cpp) checks all $(abn)^2$ Brent equations per tensor, including the zeros. It accepts dimensions up to 112, up to 30,000 products and up to 500 MB of uncompressed JSON. Larger widths can be checked by the finite proof.

The optional [pair check](pair_rank.cpp) computes the ranks of the columns $u_i\otimes v_i$, $v_i\otimes w_i$ and $w_i\otimes u_i$ modulo 1,000,000,007. Full column rank in each case proves independence over the rationals. This rules out deleting a product by a linear dependence in a fixed pair of factors. Other decompositions may still cost less.

Run these commands from the repository root. Reconstruction and the local identity check also need NumPy and SymPy. The three existing input tensors are read from their original paths. Every reconstructed JSON must match its recorded digest.

~~~sh
dir=construction/rectangular_windows
python3 "$dir/verify.py" --families
python3 "$dir/verify.py" --all --pairs --jobs 3
python3 "$dir/rebuild.py" 8x8x19 6x6x32 --out /tmp/windows
python3 "$dir/rebuild.py" --all --jobs 3
python3 "$dir/local_identity.py" --all
~~~

To check the selected JSON, TXT and Maple files together, run the root verifier. The selector `--rectangular-windows-mmc` checks only the selected JSON files.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --rectangular-windows --kernel /tmp/fmm-check --jobs 3
~~~

## Sources

The [cyclic rectangle](../../CYCLIC.md) and [7 × 7 construction](../cyclic_windows/README.md) by Bartosz Paprzycki supply the local stage, the paired correction and the small ⟨3,3,2⟩ and ⟨4,3,2⟩ blocks. The width-12 input combines Strassen with a 40-product ⟨3,3,6⟩ scheme. [inputs.csv](inputs.csv) lists the local paths, digests and sources of the auxiliary tensors used by the builder. [bases.csv](bases.csv) pins the two other existing schemes and the additional family files. The [source notes](../../SOURCES.md) give the provenance of the underlying schemes. Collection links identify the source of the data. Please credit the authors of the individual schemes.
