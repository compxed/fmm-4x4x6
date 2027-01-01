# Paired diagonal corrections

[Family proof](PROOF.md) · [Coefficients](results.csv) · [Product counts](recipes.csv) · [Coefficient measures](coefficients.csv) · [MMC release index](matmulcatalog-index.json) · [Sources](../../SOURCES.md#paired-diagonal-corrections)

Two boundary products can be adjusted so that two off-diagonal entries feed a single output. The smaller product can then handle this output together with its remaining columns. With two pairs, one block serves both pairs and each pair gets a smaller side block. The [general bound](PROOF.md#bounds) allows any even number of corrected positions.

## Reading the files

The [main index](../../matmulcatalog-index.json) selects one scheme per format. The index here includes every construction in this release. The [catalogue](../../catalogue/README.md) shows integer and fractional choices side by side. This release used ternary coefficients for 3×10×19 and 5×14×27 at the same product counts as the preceding fractional schemes. The [cyclic cuts](../cyclic_cuts/README.md) subsequently lowered both counts. The fractional [417-product](../../schemes/window_derivatives/3x10x19_m417_Q.json.gz) and [1,238-product](../../schemes/paired_blocks/5x14x27_m1238_Q.json.gz) files remain available.

For 7×11×21 the [1,048-product alternative](../window_cuts/alternatives.csv) needs only $D=6$. The 1,044-product scheme needs $D=210$. For 3×10×22 the additional sum at 486 illustrates the construction. The selected [fractional scheme](../../schemes/rectangular_windows/3x10x22_m462_Q.json.gz) uses 462 products and the [integer scheme](../../schemes/balanced/3x10x22_m480_ZT.json.gz) uses 480.

ZT means entries in $\{0,\pm1\}$, Z allows other integers, and Q denotes fractional coefficients. $D$ is the least common denominator. Each scheme preserves multiplication order and works over any unital ring in which $D$ is invertible. Direct additions are counted as $\mathrm{nnz}(U,V,W)-2m-ac$ for $m$ products of format ⟨a,b,c⟩. This counts additions and subtractions without sharing subexpressions or charging for scalar factors. For 4×7×13 the count is $3663-530-52=3081$.

## Coefficients

A format links to its plan. For a window the first two summands count shared stages and boundary products. The remaining summands count smaller blocks. For a restriction the two subtractions remove zero terms and then dependencies. Seven-product compositions drop zero terms after padding, with two further eliminations for 11×15×31.

### Main selections

| Format | Products | Calculation | Class | D | Peak | Direct additions | Files |
|---|---:|---|---|---:|---:|---:|---|
| [3×10×19](plans/3x10x19.json) | **417** | 336 + 36 + 15 + 15 + 15 | ZT | 1 | 1 | 5518 | [JSON](../../schemes/diagonal/3x10x19_m417_ZT.json.gz) · [TXT](../../schemes/diagonal/3x10x19_417.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x10x19_rank417_tensor.mpl.gz) |
| [3×13×25](plans/3x13x25.json) | **699** | 594 + 45 + 15 + 15 + 15 + 15 | Q | 2 | 2 | 13637 | [JSON](../../schemes/diagonal/3x13x25_m699_Q.json.gz) · [TXT](../../schemes/diagonal/3x13x25_699.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x13x25_rank699_tensor.mpl.gz) |
| [3×14×27](plans/3x14x27.json) | **809** | 696 + 48 + 15 + 25 + 25 | ZT | 1 | 1 | 13228 | [JSON](../../schemes/diagonal/3x14x27_m809_ZT.json.gz) · [TXT](../../schemes/diagonal/3x14x27_809.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x14x27_rank809_tensor.mpl.gz) |
| [3×16×31](plans/3x16x31.json) | **1053** | 924 + 54 + 15 + 15 + 15 + 15 + 15 | Q | 2 | 2 | 25940 | [JSON](../../schemes/diagonal/3x16x31_m1053_Q.json.gz) · [TXT](../../schemes/diagonal/3x16x31_1053.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x16x31_rank1053_tensor.mpl.gz) |
| [4×7×13](plans/4x7x13.json) | **265** | 190 + 36 + 39 | ZT | 1 | 1 | 3081 | [JSON](../../schemes/diagonal/4x7x13_m265_ZT.json.gz) · [TXT](../../schemes/diagonal/4x7x13_265.txt.gz) · [Maple](../../catalogue/maple/diagonal/4x7x13_rank265_tensor.mpl.gz) |
| [5×10×19](plans/5x10x19.json) | **643** | 512 + 60 + 71 | Q | 6 | 2 | 13794 | [JSON](../../schemes/diagonal/5x10x19_m643_Q.json.gz) · [TXT](../../schemes/diagonal/5x10x19_643.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x10x19_rank643_tensor.mpl.gz) |
| [5×11×21](plans/5x11x21.json) | **774** | 630 + 65 + 32 + 47 | Q | 2 | 4 | 17082 | [JSON](../../schemes/diagonal/5x11x21_m774_Q.json.gz) · [TXT](../../schemes/diagonal/5x11x21_774.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x11x21_rank774_tensor.mpl.gz) |
| [5×13×25](plans/5x13x25.json) | **1071** | 902 + 75 + 47 + 47 | Q | 2 | 5/2 | 28636 | [JSON](../../schemes/diagonal/5x13x25_m1071_Q.json.gz) · [TXT](../../schemes/diagonal/5x13x25_1071.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x13x25_rank1071_tensor.mpl.gz) |
| [5×14×27](plans/5x14x27.json) | **1238** | 1056 + 80 + 47 + 55 | ZT | 1 | 1 | 24187 | [JSON](../../schemes/diagonal/5x14x27_m1238_ZT.json.gz) · [TXT](../../schemes/diagonal/5x14x27_1238.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x14x27_rank1238_tensor.mpl.gz) |
| [5×17×31](plans/5x17x31.json) | **1715** | 1378 + 105 + 168 + 32 + 32 | Q | 6 | 9/2 | 53353 | [JSON](../../schemes/diagonal/5x17x31_m1715_Q.json.gz) · [TXT](../../schemes/diagonal/5x17x31_1715.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x17x31_rank1715_tensor.mpl.gz) |
| [6×9×17](plans/6x9x17.json) | **616** | 476 + 66 + 74 | Z | 1 | 2 | 10589 | [JSON](../../schemes/diagonal/6x9x17_m616_Z.json.gz) · [TXT](../../schemes/diagonal/6x9x17_616.txt.gz) · [Maple](../../catalogue/maple/diagonal/6x9x17_rank616_tensor.mpl.gz) |
| [7×11×21](plans/7x11x21.json) | **1044** | 846 + 91 + 107 | Q | 210 | 3 | 27579 | [JSON](../../schemes/diagonal/7x11x21_m1044_Q.json.gz) · [TXT](../../schemes/diagonal/7x11x21_1044.txt.gz) · [Maple](../../catalogue/maple/diagonal/7x11x21_rank1044_tensor.mpl.gz) |
| [7×13×25](plans/7x13x25.json) | **1443** | 1210 + 105 + 128 | Q | 6 | 3 | 42959 | [JSON](../../schemes/diagonal/7x13x25_m1443_Q.json.gz) · [TXT](../../schemes/diagonal/7x13x25_1443.txt.gz) · [Maple](../../catalogue/maple/diagonal/7x13x25_rank1443_tensor.mpl.gz) |
| [8×11×21](plans/8x11x21.json) | **1178** | 954 + 104 + 120 | Z | 1 | 3 | 25649 | [JSON](../../schemes/diagonal/8x11x21_m1178_Z.json.gz) · [TXT](../../schemes/diagonal/8x11x21_1178.txt.gz) · [Maple](../../catalogue/maple/diagonal/8x11x21_rank1178_tensor.mpl.gz) |
| [9×11×23](plans/9x11x23.json) | **1442** | 1553 - 101 - 10 | Z | 1 | 23 | 35590 | [JSON](../../schemes/diagonal/9x11x23_m1442_Z.json.gz) · [TXT](../../schemes/diagonal/9x11x23_1442.txt.gz) · [Maple](../../catalogue/maple/diagonal/9x11x23_rank1442_tensor.mpl.gz) |
| [10×13×25](plans/10x13x25.json) | **1998** | 1672 + 150 + 176 | Z | 1 | 79 | 64513 | [JSON](../../schemes/diagonal/10x13x25_m1998_Z.json.gz) · [TXT](../../schemes/diagonal/10x13x25_1998.txt.gz) · [Maple](../../catalogue/maple/diagonal/10x13x25_rank1998_tensor.mpl.gz) |
| [11×15×29](compositions.json) | **2926** | 484 + 448 + 420 + 420 + 417 + 391 + 346 | Z | 1 | 4 | 109029 | [JSON](../../schemes/diagonal/11x15x29_m2926_Z.json.gz) · [TXT](../../schemes/diagonal/11x15x29_2926.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x15x29_rank2926_tensor.mpl.gz) |
| [11×15×30](compositions.json) | **3016** | 484 + 484 + 420 + 420 + 417 + 417 + 374 | Z | 1 | 4 | 108011 | [JSON](../../schemes/diagonal/11x15x30_m3016_Z.json.gz) · [TXT](../../schemes/diagonal/11x15x30_3016.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x15x30_rank3016_tensor.mpl.gz) |
| [11×15×31](compositions.json) | **3120** | 510 + 510 + 420 + 420 + 445 + 417 + 400 - 2 | Z | 1 | 4 | 136983 | [JSON](../../schemes/diagonal/11x15x31_m3120_Z.json.gz) · [TXT](../../schemes/diagonal/11x15x31_3120.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x15x31_rank3120_tensor.mpl.gz) |
| [11×17×30](compositions.json) | **3389** | 537 + 537 + 484 + 484 + 465 + 465 + 417 | Z | 1 | 4 | 139423 | [JSON](../../schemes/diagonal/11x17x30_m3389_Z.json.gz) · [TXT](../../schemes/diagonal/11x17x30_3389.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x17x30_rank3389_tensor.mpl.gz) |
| [13×16×31](plans/13x16x31.json) | **3817** | 3304 + 234 + 279 | Z | 1 | 41 | 137622 | [JSON](../../schemes/diagonal/13x16x31_m3817_Z.json.gz) · [TXT](../../schemes/diagonal/13x16x31_3817.txt.gz) · [Maple](../../catalogue/maple/diagonal/13x16x31_rank3817_tensor.mpl.gz) |

### Integer alternatives

| Format | Products | Calculation | Class | D | Peak | Direct additions | Files |
|---|---:|---|---|---:|---:|---:|---|
| [3×17×19](compositions.json) | **706** | 289 + 417 | ZT | 1 | 1 | 8667 | [JSON](../../schemes/diagonal/3x17x19_m706_ZT.json.gz) · [TXT](../../schemes/diagonal/3x17x19_706.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x17x19_rank706_tensor.mpl.gz) |
| [3×25×27](compositions.json) | **1437** | 628 + 809 | ZT | 1 | 1 | 22813 | [JSON](../../schemes/diagonal/3x25x27_m1437_ZT.json.gz) · [TXT](../../schemes/diagonal/3x25x27_1437.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x25x27_rank1437_tensor.mpl.gz) |
| [5×7×15](plans/5x7x15.json) | **374** | 417 - 37 - 6 | ZT | 1 | 1 | 4782 | [JSON](../../schemes/diagonal/5x7x15_m374_ZT.json.gz) · [TXT](../../schemes/diagonal/5x7x15_374.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x7x15_rank374_tensor.mpl.gz) |
| [5×8×15](plans/5x8x15.json) | **417** | 312 + 50 + 55 | ZT | 1 | 1 | 5953 | [JSON](../../schemes/diagonal/5x8x15_m417_ZT.json.gz) · [TXT](../../schemes/diagonal/5x8x15_417.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x8x15_rank417_tensor.mpl.gz) |
| [5×8×21](compositions.json) | **587** | 170 + 417 | ZT | 1 | 1 | 8275 | [JSON](../../schemes/diagonal/5x8x21_m587_ZT.json.gz) · [TXT](../../schemes/diagonal/5x8x21_587.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x8x21_rank587_tensor.mpl.gz) |
| [5×8×27](compositions.json) | **750** | 333 + 417 | ZT | 1 | 1 | 12145 | [JSON](../../schemes/diagonal/5x8x27_m750_ZT.json.gz) · [TXT](../../schemes/diagonal/5x8x27_750.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x8x27_rank750_tensor.mpl.gz) |
| [5×14×28](compositions.json) | **1308** | 70 + 1238 | ZT | 1 | 1 | 24252 | [JSON](../../schemes/diagonal/5x14x28_m1308_ZT.json.gz) · [TXT](../../schemes/diagonal/5x14x28_1308.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x14x28_rank1308_tensor.mpl.gz) |
| [5×14×30](compositions.json) | **1396** | 158 + 1238 | ZT | 1 | 1 | 25420 | [JSON](../../schemes/diagonal/5x14x30_m1396_ZT.json.gz) · [TXT](../../schemes/diagonal/5x14x30_1396.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x14x30_rank1396_tensor.mpl.gz) |
| [5×25×27](compositions.json) | **2204** | 966 + 1238 | ZT | 1 | 1 | 40459 | [JSON](../../schemes/diagonal/5x25x27_m2204_ZT.json.gz) · [TXT](../../schemes/diagonal/5x25x27_2204.txt.gz) · [Maple](../../catalogue/maple/diagonal/5x25x27_rank2204_tensor.mpl.gz) |
| [7×9×19](plans/7x9x19.json) | **798** | 871 - 65 - 8 | Z | 1 | 2 | 14093 | [JSON](../../schemes/diagonal/7x9x19_m798_Z.json.gz) · [TXT](../../schemes/diagonal/7x9x19_798.txt.gz) · [Maple](../../catalogue/maple/diagonal/7x9x19_rank798_tensor.mpl.gz) |
| [7×10×19](plans/7x10x19.json) | **871** | 688 + 84 + 99 | ZT | 1 | 1 | 15959 | [JSON](../../schemes/diagonal/7x10x19_m871_ZT.json.gz) · [TXT](../../schemes/diagonal/7x10x19_871.txt.gz) · [Maple](../../catalogue/maple/diagonal/7x10x19_rank871_tensor.mpl.gz) |
| [9×12×23](plans/9x12x23.json) | **1553** | 1280 + 126 + 147 | Z | 1 | 23 | 39300 | [JSON](../../schemes/diagonal/9x12x23_m1553_Z.json.gz) · [TXT](../../schemes/diagonal/9x12x23_1553.txt.gz) · [Maple](../../catalogue/maple/diagonal/9x12x23_rank1553_tensor.mpl.gz) |
| [11×13×27](plans/11x13x27.json) | **2372** | 2529 - 145 - 12 | Z | 1 | 8 | 60534 | [JSON](../../schemes/diagonal/11x13x27_m2372_Z.json.gz) · [TXT](../../schemes/diagonal/11x13x27_2372.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x13x27_rank2372_tensor.mpl.gz) |
| [11×13×29](compositions.json) | **2534** | 420 + 420 + 329 + 329 + 374 + 346 + 317 - 1 | ZT | 1 | 1 | 74141 | [JSON](../../schemes/diagonal/11x13x29_m2534_ZT.json.gz) · [TXT](../../schemes/diagonal/11x13x29_2534.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x13x29_rank2534_tensor.mpl.gz) |
| [11×13×30](compositions.json) | **2625** | 420 + 420 + 420 + 365 + 374 + 317 + 317 - 8 | ZT | 1 | 1 | 71292 | [JSON](../../schemes/diagonal/11x13x30_m2625_ZT.json.gz) · [TXT](../../schemes/diagonal/11x13x30_2625.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x13x30_rank2625_tensor.mpl.gz) |
| [11×14×27](plans/11x14x27.json) | **2529** | 2136 + 176 + 217 | Z | 1 | 8 | 68210 | [JSON](../../schemes/diagonal/11x14x27_m2529_Z.json.gz) · [TXT](../../schemes/diagonal/11x14x27_2529.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x14x27_rank2529_tensor.mpl.gz) |
| [11×14×29](compositions.json) | **2728** | 420 + 420 + 420 + 403 + 374 + 346 + 346 - 1 | ZT | 1 | 1 | 64651 | [JSON](../../schemes/diagonal/11x14x29_m2728_ZT.json.gz) · [TXT](../../schemes/diagonal/11x14x29_2728.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x14x29_rank2728_tensor.mpl.gz) |
| [11×14×30](compositions.json) | **2802** | 420 + 420 + 420 + 420 + 374 + 374 + 374 | ZT | 1 | 1 | 67918 | [JSON](../../schemes/diagonal/11x14x30_m2802_ZT.json.gz) · [TXT](../../schemes/diagonal/11x14x30_2802.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x14x30_rank2802_tensor.mpl.gz) |
| [11×16×30](compositions.json) | **3187** | 484 + 484 + 484 + 484 + 417 + 417 + 417 | Z | 1 | 4 | 144497 | [JSON](../../schemes/diagonal/11x16x30_m3187_Z.json.gz) · [TXT](../../schemes/diagonal/11x16x30_3187.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x16x30_rank3187_tensor.mpl.gz) |
| [11×16×31](compositions.json) | **3292** | 510 + 510 + 510 + 484 + 445 + 417 + 417 - 1 | Z | 1 | 4 | 138557 | [JSON](../../schemes/diagonal/11x16x31_m3292_Z.json.gz) · [TXT](../../schemes/diagonal/11x16x31_3292.txt.gz) · [Maple](../../catalogue/maple/diagonal/11x16x31_rank3292_tensor.mpl.gz) |

### Additional construction

| Format | Products | Calculation | Class | D | Peak | Direct additions | Files |
|---|---:|---|---|---:|---:|---:|---|
| [3×10×22](compositions.json) | **486** | 69 + 417 | ZT | 1 | 1 | 6159 | [JSON](../../schemes/diagonal/3x10x22_m486_ZT.json.gz) · [TXT](../../schemes/diagonal/3x10x22_486.txt.gz) · [Maple](../../catalogue/maple/diagonal/3x10x22_rank486_tensor.mpl.gz) |

## Reconstruction and verification

Run from the repository root with Python 3.10 or later. The [standalone checker](../window_cuts/check.py) needs only the Python standard library. The [release verifier](verify.py) uses a C++17 compiler and GMP. It reads the published files without importing the generator or the plans. It checks hashes, dimensions, coefficient measures and all $(abc)^2$ tensor equations per scheme. The `--encodings` option compares the literal TXT and Maple arrays with JSON, accounting for the output transpose. The `--pairs` option certifies full column rank of the three pairwise products by reduction modulo a prime. This last test only concerns linear eliminations in the given coordinates.

~~~sh
python3 construction/window_cuts/check.py schemes/diagonal/4x7x13_m265_ZT.json.gz
python3 construction/diagonal/verify.py --all --encodings --pairs --jobs 3
python3 verify.py --diagonal-mmc
python3 verify.py --diagonal --jobs 3
~~~

[Reconstruction](rebuild.py) uses NumPy. It starts with the [input blocks](sources.csv) and [plans](plans/), reconstructs dependencies recursively, and compares each dense JSON byte for byte after decompression. Use `--out` to write uncompressed copies instead.

~~~sh
python3 construction/diagonal/rebuild.py 4x7x13 5x17x31 11x15x31
python3 construction/diagonal/rebuild.py --all
python3 construction/diagonal/rebuild.py --all --out /tmp/paired-diagonal
~~~

[Assembly](assemble.py) uses the regular stages from [unequal.py](../window_cuts/unequal.py) and replaces their boundary. Each plan gives the short frame and optional basis or ordering changes. The matching `.ops` file records shears (`B`) and flips (`F`) as `code axis i j numerator_s denominator_s numerator_t denominator_t` with zero-based indices. A [restriction](project.py) starts from its parent before (`base`) or after (`final`) these operations. The [composition rules](compositions.json) describe axis splits and seven-product outer schemes for [combine.py](combine.py). The proof explains the identities used in each step.
