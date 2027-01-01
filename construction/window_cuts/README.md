# Intersecting cuts and unequal cyclic windows

[Coefficients](results.csv) · [MMC release index](matmulcatalog-index.json) · [Construction plans](recipes.csv) · [Coefficient measures](coefficients.csv) · [Independent check](verify.py)

## Intersecting cuts

One cut imposes a relation on pairs of input factors. A second cut gives a relation between one input and the output weights. At their intersection the entire group of products cancels. For integers $1\le a\le b$ the [general cut formula](INTERSECTIONS.md) gives

$$
R(a,b,2b)\le (a+1)b^2+2(a-1)(b-1).
$$

For $1\le a<b$, splitting the inner dimension into $b-1$ and $b$ also gives

$$
R(a,2b-1,2b)\le 2(a+1)b^2+2(a-2)b-2(a-1).
$$

The [5×13×14](plans/5x13x14.json) and [5×19×20](plans/5x19x20.json) sums include the auxiliary even windows [5×6×14](plans/5x6x14.json) and [5×9×20](plans/5x9x20.json). The [generator](cross.py) accepts arbitrary sets of cuts.

## Unequal cycles

One cycle has $b+1$ positions and the other has $b-r$. A single gap of $r+1$ positions leaves a smaller matrix product with a partly zero diagonal. For $1\le r<b-a$ the [unequal-cycle proof](UNEQUAL.md) gives

$$
R(a,b,2b+1-r)\le(b-r)((a+1)(b+1)-2)+a(b+r^2)+R(a,r,b-r).
$$

Taking $r=2$ gives $R(a,b,2b-1)\le(a+1)b^2-3b+2a+2+R(2,a,b-2)$. In the table, three summands correspond to the shared stages, boundary terms and the smaller product. For example, 5×13×25 uses $11\cdot82=902$ shared products, 85 boundary products and a 2×5×11 block with 86 products.

## Coefficients

Each shape links to its plan. The counts are upper bounds for ordered products over $\mathbb Q$. Each file works over any unital ring in which its common denominator $D$ is invertible. Peak is the largest absolute coefficient.

| Format | Calculation | Products | D | Peak | Files |
|---|---:|---:|---:|---:|---|
| [4×7×14](plans/4x7x14.json) | 304 - 23 | **281** | 2 | 2 | [JSON](../../schemes/window_cuts/4x7x14_m281_Q.json.gz) · [TXT](../../schemes/window_cuts/4x7x14_281.txt.gz) · [Maple](../../catalogue/maple/window_cuts/4x7x14_rank281_tensor.mpl.gz) |
| [5×7×14](plans/5x7x14.json) | 368 - 26 | **342** | 6 | 2 | [JSON](../../schemes/window_cuts/5x7x14_m342_Q.json.gz) · [TXT](../../schemes/window_cuts/5x7x14_342.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x7x14_rank342_tensor.mpl.gz) |
| [5×8×16](plans/5x8x16.json) | 468 - 28 | **440** | 2 | 3 | [JSON](../../schemes/window_cuts/5x8x16_m440_Q.json.gz) · [TXT](../../schemes/window_cuts/5x8x16_440.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x8x16_rank440_tensor.mpl.gz) |
| [5×10×20](plans/5x10x20.json) | 704 - 32 | **672** | 2 | 4 | [JSON](../../schemes/window_cuts/5x10x20_m672_Q.json.gz) · [TXT](../../schemes/window_cuts/5x10x20_672.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x10x20_rank672_tensor.mpl.gz) |
| [5×11×21](plans/5x11x21.json) | 630 + 75 + 71 | **776** | 2 | 2 | [JSON](../../schemes/window_cuts/5x11x21_m776_Q.json.gz) · [TXT](../../schemes/window_cuts/5x11x21_776.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x11x21_rank776_tensor.mpl.gz) |
| [5×13×14](plans/5x13x14.json) | 280 + 342 | **622** | 30 | 3 | [JSON](../../schemes/window_cuts/5x13x14_m622_Q.json.gz) · [TXT](../../schemes/window_cuts/5x13x14_622.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x13x14_rank622_tensor.mpl.gz) |
| [5×13×25](plans/5x13x25.json) | 902 + 85 + 86 | **1073** | 2 | 2 | [JSON](../../schemes/window_cuts/5x13x25_m1073_Q.json.gz) · [TXT](../../schemes/window_cuts/5x13x25_1073.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x13x25_rank1073_tensor.mpl.gz) |
| [5×13×26](plans/5x13x26.json) | 1148 - 38 | **1110** | 6 | 3 | [JSON](../../schemes/window_cuts/5x13x26_m1110_Q.json.gz) · [TXT](../../schemes/window_cuts/5x13x26_1110.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x13x26_rank1110_tensor.mpl.gz) |
| [5×14×28](plans/5x14x28.json) | 1320 - 40 | **1280** | 6 | 4 | [JSON](../../schemes/window_cuts/5x14x28_m1280_Q.json.gz) · [TXT](../../schemes/window_cuts/5x14x28_1280.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x14x28_rank1280_tensor.mpl.gz) |
| [5×19×20](plans/5x19x20.json) | 580 + 672 | **1252** | 6 | 4 | [JSON](../../schemes/window_cuts/5x19x20_m1252_Q.json.gz) · [TXT](../../schemes/window_cuts/5x19x20_1252.txt.gz) · [Maple](../../catalogue/maple/window_cuts/5x19x20_rank1252_tensor.mpl.gz) |
| [7×10×20](plans/7x10x20.json) | 946 - 38 | **908** | 6 | 3 | [JSON](../../schemes/window_cuts/7x10x20_m908_Q.json.gz) · [TXT](../../schemes/window_cuts/7x10x20_908.txt.gz) · [Maple](../../catalogue/maple/window_cuts/7x10x20_rank908_tensor.mpl.gz) |
| [7×11×21](plans/7x11x21.json) | 846 + 105 + 96 | **1047** | 210 | 56/15 | [JSON](../../schemes/window_cuts/7x11x21_m1047_Q.json.gz) · [TXT](../../schemes/window_cuts/7x11x21_1047.txt.gz) · [Maple](../../catalogue/maple/window_cuts/7x11x21_rank1047_tensor.mpl.gz) |
| [7×11×22](plans/7x11x22.json) | 1128 - 40 | **1088** | 6 | 3 | [JSON](../../schemes/window_cuts/7x11x22_m1088_Q.json.gz) · [TXT](../../schemes/window_cuts/7x11x22_1088.txt.gz) · [Maple](../../catalogue/maple/window_cuts/7x11x22_rank1088_tensor.mpl.gz) |
| [7×13×25](plans/7x13x25.json) | 1210 + 119 + 117 | **1446** | 6 | 43/3 | [JSON](../../schemes/window_cuts/7x13x25_m1446_Q.json.gz) · [TXT](../../schemes/window_cuts/7x13x25_1446.txt.gz) · [Maple](../../catalogue/maple/window_cuts/7x13x25_rank1446_tensor.mpl.gz) |
| [7×13×26](plans/7x13x26.json) | 1540 - 44 | **1496** | 6 | 4 | [JSON](../../schemes/window_cuts/7x13x26_m1496_Q.json.gz) · [TXT](../../schemes/window_cuts/7x13x26_1496.txt.gz) · [Maple](../../catalogue/maple/window_cuts/7x13x26_rank1496_tensor.mpl.gz) |

### Two choices for 7×11×21

The table above records the 1,047-product construction. The [cyclic cuts](../cyclic_cuts/README.md) give 1,037 products with $D=420$ or 1,067 with integers. The catalogue retains the [paired correction with 1,044 products](../../schemes/diagonal/7x11x21_m1044_Q.json.gz) at the same $D=210$. The [other scheme](alternatives.csv) uses 1,048 products with $D=6$ and works in characteristics 5 and 7 as well. Its files are [JSON](../../schemes/balanced/7x11x21_m1048_Q.json.gz) · [TXT](../../schemes/balanced/7x11x21_1048.txt.gz) · [Maple](../../catalogue/maple/balanced/7x11x21_rank1048_tensor.mpl.gz). The [denominator argument](UNEQUAL.md#6-why-the-denominator-reaches-210) concerns the stated shared-stage construction only.

Earlier integer alternatives are available for [5×7×14](../../schemes/balanced/5x7x14_m346_ZT.json.gz) and [5×13×26](../../schemes/balanced/5x13x26_m1114_ZT.json.gz).

## Reconstruction and verification

Run from the repository root. Reconstruction of unequal cycles uses NumPy for arrays of exact rational numbers. The [standalone checker](check.py) requires only Python 3.10 or later. It clears denominators and checks every coefficient of the tensor using integers. It reads no plans or seeds. The release checker also compares all three encodings and checks the pair ranks with a C++17 compiler and GMP.

```sh
python3 construction/window_cuts/rebuild.py --all
python3 construction/window_cuts/check.py schemes/window_cuts/*.json.gz schemes/balanced/7x11x21_m1048_Q.json.gz
python3 construction/window_cuts/verify.py --all --encodings --pairs --jobs 3
python3 verify.py --window-cuts --jobs 3
```

The JSON checks cover 35,131,720 coefficient equations. Each of the three pair matrices has full column rank modulo 1,000,000,007 and hence over the rationals. This rules out direct elimination by a linear dependence in a single pair matrix of these coefficients. It gives no lower bound for other decompositions.

To generate an intersection with the default rational frames, run `python3 construction/window_cuts/cross.py 5 10 11 /tmp/cut.json --S 0 --T 0`. For the selected frames and balanced coefficients use `python3 construction/window_cuts/rebuild.py 5x10x20 --out /tmp/selected`. The [unequal-cycle generator](unequal.py) takes an explicit smaller block in the same convention as the seeds.

## Sources

The two constructions extend the [even and odd windows](../odd_windows/PROOF.md). The four smaller blocks are by Aviv Orly, [matmul-explicit-schemes, r12](https://github.com/avivorly/matmul-explicit-schemes/tree/5409bc96ac7af970e59cacd66c7bc1a17c6e843f/r12), under [CC BY 4.0](seeds/LICENSE). The [source list](seeds/inputs.csv) gives the original paths and checksums. The [upstream notice](seeds/NOTICE.txt) accompanies the unchanged files. We permute the tensor factors, substitute the window forms and rescale each product. The two seven-row plans also change bases within the smaller block.
