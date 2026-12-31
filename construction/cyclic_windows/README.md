# Cyclic windows for 7 × 7 by 7 × n

For every integer $n\ge 16$, the ordered bilinear product satisfies

$$
R_{\mathbb Q}(7,7,n)\le 31n+11(n\bmod 2).
$$

For example, [⟨7,7,19⟩](../../schemes/cyclic_windows/7x7x19_m600_Q.json.gz) takes **600 products**. Nine stages supply 558 of them. A shared correction for two output columns takes the remaining 42.

[Coefficients and counts](#schemes) · [Verification](#verification) · [Generate any width](#generate-any-width) · [Coefficient measures](coefficients.csv) · [MMC index](matmulcatalog-index.json)

## Proof for all widths

The [integer scheme at width 16](../../schemes/balanced/7x7x16_m496_ZT.json.gz) uses 496 products. The explicit tensors below for widths 17 through 31 have $31n$ products at even widths and $31n+11$ at odd widths. The [independent checker](verify.py) verifies the tensor identity on every pair of input matrix units for these sixteen base cases.

Write $n=16q+r$ with $q=\lfloor(n-16)/16\rfloor$ and $16\le r\le31$. Partition the columns of $B$ into $q$ blocks of width 16 and one of width $r$. Each block uses the same $A$ and writes its own output columns. Since $r$ and $n$ have the same parity, the combined count is

$$
496q+31r+11(r\bmod 2)=31n+11(n\bmod 2).
$$

This proves the bound using finitely many frames. Every denominator in these base cases has prime factors among 2, 3, 5 and 7. The schemes also work over associative rings in which 210 is invertible, including matrices over such rings. The identity preserves the order of the two operands. Optimality is open.

## Construction

The [cyclic rectangle formula](../../CYCLIC.md) supplies a local stage of $8^2-2=62$ products. In [windows.py](windows.py), `raw` puts that stage into coordinates for seven pairs of columns. For width $2k$, take a cyclic sequence of $k$ vectors in seven dimensions from [frames.json](frames.json). Each consecutive window of seven vectors is a basis. For a point $x_s$, stack the seven dual rows for that point in the windows containing it. The resulting matrix $S_s$ and its inverse transport the local stage to the corresponding seven pairs of columns. Adding the stages costs $62k$ products.

### Odd widths

For $2k+1$ columns, adapt the coordinates at a cut of the cycle to nested projections $\Pi_p$ onto the first $p$ coordinates. The difference $\Pi_4-\Pi_3=e_4e_4^\top$ singles out only the fourth coordinate. The function `prepare` modifies the input forms and the output weights of the same $62k$ products. The remaining corrections affect one existing column and the extra column.

Let $w$ be the vector of seven linear forms assembled by `prepare` before pairing. Using one-based row indices, set $u_4=0$ and, for $j=1,2,3$,

$$
u_j=u_{j+4}=w_j-w_{j+4},\qquad v=w-\Pi_3u,\qquad v_j=v_{j+4}=w_{j+4}.
$$

Thus both corrections use the same three columns $A_{:,j}+A_{:,j+4}$. Multiply this $7\times3$ matrix by the $3\times2$ matrix with columns $(u_1,u_2,u_3)^\top$ and $(v_1,v_2,v_3)^\top$. Split the seven output rows into three and four. The [three-row scheme](mini11_3.zt) costs 15 products and the [four-row scheme](mini11_4.zt) costs 20. The fourth coordinate contributes one further product per row to the extra column. This gives

$$
62k+15+20+7=62k+42=31(2k+1)+11.
$$

The explicit tensors certify each width used in the proof. For width 32 the release also includes a direct 16-stage construction.

### Coefficient simplification

For each product, [scale.py](scale.py) extracts the scalar weight from the three primitive factors and distributes it among them. It chooses denominator splits under a common bound, then favors small coefficients. [rebuild.py](rebuild.py) replays [moves.txt](moves.txt) with exact integer arithmetic after clearing denominators. Each line contains `width kind axis i j p q r s`, with zero-based indices. A `B` move adds $p/q$ times row $j$ to row $i$ and applies the inverse transpose to the adjacent factor. An `F` move changes two terms with proportional factors. The program checks that the two cross terms cancel using the multipliers $p/q$ and $r/s$.

For ⟨7,7,19⟩ the selected frame and transformations reduce the common denominator from 254,016,000 to **420**, the largest coefficient magnitude from 1,920 to **8**, and the nonzero count from 23,830 to **15,371**. Direct additions fall from 22,497 to **14,038**. For ⟨a,b,c⟩ with $m$ products, this count is the total number of nonzero entries minus $2m+ac$. It excludes scalar multiplications and assumes no shared sums.

### Inner-dimension sums

Partition $A$ by columns and $B$ by rows to compute $A_1B_1+A_2B_2$. For ⟨7,14,n⟩ the two blocks use the same window scheme. For ⟨7,15,17⟩ use $538+616=1154$ with [⟨7,8,17⟩](../../schemes/balanced/7x8x17_m616_ZT.json.gz). For ⟨7,22,32⟩ use $992+2016=3008$ with [⟨7,15,32⟩](../../schemes/variants/7x15x32_m2016_ZT.json.gz).

## Verification

Run the following commands at the repository root. The family check includes the integral width-16 case. The local checker uses Python 3, C++17 and GMP with its C++ headers. It reads the published JSON, checks both SHA-256 digests and calls the [exact tensor checker](../frames/exact.cpp) independently of the generator.

~~~sh
python3 construction/cyclic_windows/verify.py --family
python3 construction/cyclic_windows/verify.py --all
~~~

The [repository verifier](../../verify.py) checks TXT, MMC JSON and Maple independently. The 24 schemes have 75,683,489 Brent equations per encoding. The optional compiled kernel accelerates the check.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --cyclic-windows --kernel /tmp/fmm-check --jobs 3
python3 verify.py --cyclic-windows-mmc
~~~

## Generate any width

[family.py](family.py) uses the standard Python library and the published coefficient files. It writes one dense MMC JSON file for a requested width. The example joins widths 16, 16 and 19 in 1,592 products.

~~~sh
python3 construction/cyclic_windows/family.py 51 --out /tmp/7x7x51_m1592_Q.json.gz
~~~

To reconstruct directly from the selected frames, install NumPy and SymPy for Python 3.10 or later. A width argument also rebuilds its inner-dimension sums. Omit the widths to reconstruct the whole release. Each uncompressed JSON byte stream must match its recorded digest.

~~~sh
python3 construction/cyclic_windows/rebuild.py 19
python3 construction/cyclic_windows/rebuild.py --out /tmp/cyclic-windows
~~~

## Sources

Bartosz Paprzycki's 600-product construction supplies the cyclic stage, the paired-column correction and the two small integer tensors found by tensor-preserving moves from ordinary multiplication. In the `.zt` files the signed one-based indices in each of three fields specify the nonzero entries of a row-major input, input and output factor. The generator checks both tensors before substitution. This release varies the frame and cycle length, balances the factors and records the exact simplifications. The two additional summands and the width-16 base are linked above. [CC BY 4.0](../../LICENSE) covers the coefficients and [MIT](../../LICENSE-CODE) covers the code.

## Schemes

[Machine-readable results](results.csv) include both compressed and uncompressed JSON digests. The JSON rows store $A,B,(AB)^\top$ in row-major order. TXT rows use $A,B,AB$. The table lists upper bounds over the rationals.

| Format | Products | Common denominator | Coefficients |
| --- | ---: | ---: | --- |
| ⟨7,7,17⟩ | **538** | 2 | [JSON](../../schemes/cyclic_windows/7x7x17_m538_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x17_538.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x17_rank538_tensor.mpl.gz) |
| ⟨7,7,18⟩ | **558** | 420 | [JSON](../../schemes/cyclic_windows/7x7x18_m558_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x18_558.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x18_rank558_tensor.mpl.gz) |
| ⟨7,7,19⟩ | **600** | 420 | [JSON](../../schemes/cyclic_windows/7x7x19_m600_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x19_600.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x19_rank600_tensor.mpl.gz) |
| ⟨7,7,20⟩ | **620** | 6 | [JSON](../../schemes/cyclic_windows/7x7x20_m620_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x20_620.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x20_rank620_tensor.mpl.gz) |
| ⟨7,7,21⟩ | **662** | 12 | [JSON](../../schemes/cyclic_windows/7x7x21_m662_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x21_662.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x21_rank662_tensor.mpl.gz) |
| ⟨7,7,22⟩ | **682** | 12 | [JSON](../../schemes/cyclic_windows/7x7x22_m682_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x22_682.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x22_rank682_tensor.mpl.gz) |
| ⟨7,7,23⟩ | **724** | 120 | [JSON](../../schemes/cyclic_windows/7x7x23_m724_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x23_724.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x23_rank724_tensor.mpl.gz) |
| ⟨7,7,24⟩ | **744** | 6 | [JSON](../../schemes/cyclic_windows/7x7x24_m744_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x24_744.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x24_rank744_tensor.mpl.gz) |
| ⟨7,7,25⟩ | **786** | 12 | [JSON](../../schemes/cyclic_windows/7x7x25_m786_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x25_786.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x25_rank786_tensor.mpl.gz) |
| ⟨7,7,26⟩ | **806** | 12 | [JSON](../../schemes/cyclic_windows/7x7x26_m806_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x26_806.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x26_rank806_tensor.mpl.gz) |
| ⟨7,7,27⟩ | **848** | 60 | [JSON](../../schemes/cyclic_windows/7x7x27_m848_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x27_848.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x27_rank848_tensor.mpl.gz) |
| ⟨7,7,28⟩ | **868** | 6 | [JSON](../../schemes/cyclic_windows/7x7x28_m868_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x28_868.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x28_rank868_tensor.mpl.gz) |
| ⟨7,7,29⟩ | **910** | 72 | [JSON](../../schemes/cyclic_windows/7x7x29_m910_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x29_910.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x29_rank910_tensor.mpl.gz) |
| ⟨7,7,30⟩ | **930** | 12 | [JSON](../../schemes/cyclic_windows/7x7x30_m930_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x30_930.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x30_rank930_tensor.mpl.gz) |
| ⟨7,7,31⟩ | **972** | 24 | [JSON](../../schemes/cyclic_windows/7x7x31_m972_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x31_972.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x31_rank972_tensor.mpl.gz) |
| ⟨7,7,32⟩ | **992** | 2 | [JSON](../../schemes/cyclic_windows/7x7x32_m992_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x7x32_992.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x7x32_rank992_tensor.mpl.gz) |
| ⟨7,14,17⟩ | **1076** | 2 | [JSON](../../schemes/cyclic_windows/7x14x17_m1076_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x17_1076.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x17_rank1076_tensor.mpl.gz) |
| ⟨7,14,18⟩ | **1116** | 420 | [JSON](../../schemes/cyclic_windows/7x14x18_m1116_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x18_1116.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x18_rank1116_tensor.mpl.gz) |
| ⟨7,14,19⟩ | **1200** | 420 | [JSON](../../schemes/cyclic_windows/7x14x19_m1200_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x19_1200.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x19_rank1200_tensor.mpl.gz) |
| ⟨7,14,20⟩ | **1240** | 6 | [JSON](../../schemes/cyclic_windows/7x14x20_m1240_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x20_1240.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x20_rank1240_tensor.mpl.gz) |
| ⟨7,14,22⟩ | **1364** | 12 | [JSON](../../schemes/cyclic_windows/7x14x22_m1364_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x22_1364.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x22_rank1364_tensor.mpl.gz) |
| ⟨7,14,26⟩ | **1612** | 12 | [JSON](../../schemes/cyclic_windows/7x14x26_m1612_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x14x26_1612.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x14x26_rank1612_tensor.mpl.gz) |
| ⟨7,15,17⟩ | **1154** | 2 | [JSON](../../schemes/cyclic_windows/7x15x17_m1154_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x15x17_1154.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x15x17_rank1154_tensor.mpl.gz) |
| ⟨7,22,32⟩ | **3008** | 2 | [JSON](../../schemes/cyclic_windows/7x22x32_m3008_Q.json.gz) · [TXT](../../schemes/cyclic_windows/7x22x32_3008.txt.gz) · [Maple](../../catalogue/maple/cyclic_windows/7x22x32_rank3008_tensor.mpl.gz) |
