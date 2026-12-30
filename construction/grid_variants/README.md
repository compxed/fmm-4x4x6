# Two grid variants for 38 matrix products

The [current ⟨3,8,20⟩ coefficients](../../schemes/rebuilt/3x8x20_m336_Q.json.gz) use the XOR input below. The [later release](../replacements/README.md) also applies this input in 42 larger formats. The tables here describe the original 38 schemes.

[Data and checksums](results.csv) · [Block plans](plan.json) · [Inputs](inputs.csv) · [Credits](../../SOURCES.md#two-grid-variants) · [Reconstruction](rebuild.py) · [Verification](#verification)

The 38 schemes cover formats already in the [catalogue](../../catalogue/README.md). **13 use fewer ordered bilinear products.** Another **25 use the same number** with fewer nonzero coefficients and a smaller common denominator. All preserve the order of the inputs. The denominator column gives the least common multiple of the denominators of the entries in U, V and W. The indicated scalars must be central and the denominator invertible for direct use on blocks.

## Lower product counts

The [practical 3×4×9 input](inputs/3x4x9_m80_practical.json) uses 80 products. Eleven schemes place rectangular matrices in its entries, shorten some blocks or join pairs that share a factor. Two more extend ⟨9,24,26⟩ by block sums. Each row links to all coefficients.

| Format | Products | Block costs | Denominator LCM | Nonzeros | Coefficients |
|---|---:|---|---:|---:|---|
| ⟨9,23,26⟩ | **3,101** | 66 × 40 + 5 × 36 + 4 × 30 + 2 × 68 + 25 | 24 | 424,437 | [JSON](../../schemes/9x23x26_m3101_Q.json.gz) · [TXT](../../schemes/9x23x26_3101.txt.gz) · [Maple](../../catalogue/maple/9x23x26_rank3101_tensor.mpl.gz) |
| ⟨9,23,27⟩ | **3,164** | 72 × 40 + 6 × 36 + 68 | 24 | 463,404 | [JSON](../../schemes/9x23x27_m3164_Q.json.gz) · [TXT](../../schemes/9x23x27_3164.txt.gz) · [Maple](../../catalogue/maple/9x23x27_rank3164_tensor.mpl.gz) |
| ⟨9,24,25⟩ | **3,064** | 73 × 40 + 5 × 18 + 54 | 24 | 420,774 | [JSON](../../schemes/9x24x25_m3064_Q.json.gz) · [TXT](../../schemes/9x24x25_3064.txt.gz) · [Maple](../../catalogue/maple/9x24x25_rank3064_tensor.mpl.gz) |
| ⟨9,24,26⟩ | **3,138** | 73 × 40 + 5 × 30 + 68 | 24 | 431,408 | [JSON](../../schemes/9x24x26_m3138_Q.json.gz) · [TXT](../../schemes/9x24x26_3138.txt.gz) · [Maple](../../catalogue/maple/9x24x26_rank3138_tensor.mpl.gz) |
| ⟨9,26,26⟩ | **3,485** | 3138 + 347 | 24 | 450,373 | [JSON](../../schemes/9x26x26_m3485_Q.json.gz) · [TXT](../../schemes/9x26x26_3485.txt.gz) · [Maple](../../catalogue/maple/9x26x26_rank3485_tensor.mpl.gz) |
| ⟨9,26,32⟩ | **4,296** | 3138 + 1158 | 24 | 529,658 | [JSON](../../schemes/9x26x32_m4296_Q.json.gz) · [TXT](../../schemes/9x26x32_4296.txt.gz) · [Maple](../../catalogue/maple/9x26x32_rank4296_tensor.mpl.gz) |
| ⟨12,17,26⟩ | **3,077** | 59 × 40 + 14 × 36 + 4 × 30 + 68 + 25 | 48 | 357,154 | [JSON](../../schemes/12x17x26_m3077_Q.json.gz) · [TXT](../../schemes/12x17x26_3077.txt.gz) · [Maple](../../catalogue/maple/12x17x26_rank3077_tensor.mpl.gz) |
| ⟨12,17,27⟩ | **3,140** | 65 × 40 + 15 × 36 | 48 | 384,663 | [JSON](../../schemes/12x17x27_m3140_Q.json.gz) · [TXT](../../schemes/12x17x27_3140.txt.gz) · [Maple](../../catalogue/maple/12x17x27_rank3140_tensor.mpl.gz) |
| ⟨12,18,26⟩ | **3,138** | 73 × 40 + 5 × 30 + 68 | 24 | 389,522 | [JSON](../../schemes/12x18x26_m3138_Q.json.gz) · [TXT](../../schemes/12x18x26_3138.txt.gz) · [Maple](../../catalogue/maple/12x18x26_rank3138_tensor.mpl.gz) |
| ⟨16,18,26⟩ | **4,224** | 70 × 54 + 6 × 39 + 2 × 105 | 6 | 335,629 | [JSON](../../schemes/16x18x26_m4224_Q.json.gz) · [TXT](../../schemes/16x18x26_4224.txt.gz) · [Maple](../../catalogue/maple/16x18x26_rank4224_tensor.mpl.gz) |
| ⟨16,18,27⟩ | **4,314** | 76 × 54 + 2 × 105 | 6 | 361,814 | [JSON](../../schemes/16x18x27_m4314_Q.json.gz) · [TXT](../../schemes/16x18x27_4314.txt.gz) · [Maple](../../catalogue/maple/16x18x27_rank4314_tensor.mpl.gz) |
| ⟨16,21,27⟩ | **5,034** | 76 × 63 + 2 × 123 | 12 | 338,323 | [JSON](../../schemes/16x21x27_m5034_Q.json.gz) · [TXT](../../schemes/16x21x27_5034.txt.gz) · [Maple](../../catalogue/maple/16x21x27_rank5034_tensor.mpl.gz) |
| ⟨16,27,27⟩ | **6,398** | 76 × 80 + 2 × 159 | 12 | 612,172 | [JSON](../../schemes/16x27x27_m6398_Q.json.gz) · [TXT](../../schemes/16x27x27_6398.txt.gz) · [Maple](../../catalogue/maple/16x27x27_rank6398_tensor.mpl.gz) |

## Why the grid matters

In the practical input, numbered from zero, U₇₈ = U₃₁ / 3 and U₇₉ = U₇₄. Moving the first scale into V₇₈ gives two pairs of identical left factors. Each pair can be evaluated as X [Y₁ Y₂] and its two output blocks distributed separately.

For ⟨16,18,27⟩ use blocks of shape ⟨6,4,3⟩ to obtain ⟨18,16,27⟩ before permuting the axes. Each separate block costs 54. A pair has shape ⟨6,4,6⟩ and costs 7 × 15 = 105 by a tensor product of Strassen's scheme and ⟨3,2,3⟩. The resulting count is **76 × 54 + 2 × 105 = 4,314**.

Changing the grid also changes which blocks can be shortened together. For ⟨12,17,27⟩ use blocks of shape ⟨6,3,3⟩ and shorten the first axis by one. A dual change of bases places the affected coordinate last. Fifteen terms only use that last coordinate on one incident factor and allow a 5 × 3 × 3 multiplication. This gives **65 × 40 + 15 × 36 = 3,140**.

In [plan.json](plan.json), `dims` are dimensions before permutation, `base` gives the block shape and `remove` gives the reduction on each axis. `EF` stores the two dual directions used on each shortened axis and `h` counts affected terms. A group [axis, i, j] concatenates terms i and j along the axis missing from their shared factor. Axes 0, 1 and 2 correspond to V, W and U respectively. `raw` counts products before grouping, `cost` after grouping. For a sum, `join` specifies the axis, parent format and extra block.

### A one-parameter family

The [polynomial data](geometry/family.json) describe a 3×4×9 scheme over the rationals. A coefficient [a,b,c] represents a + bt + ct². All three matrices in this file are flattened by rows. Term h has factors U[h], V[h] and W[h] and weight 1/d[h]. [verify_family.py](geometry/verify_family.py) checks all 11,664 ordered coefficient identities in the integer polynomial ring after multiplication by

~~~text
D(t) = 9072 (t − 7)(t − 1)(7t + 5).
~~~

This proves the formula at every rational t except 7, 1 and −5/7. Leading coefficients give a specialization at infinity. The proof uses polynomial multiplication and exact division. No sampling or floating-point rank test is required.

Before mixing terms, twelve V matrices have rank one throughout the regular family. Six more have rank one at **t = −2** (indices 23, 32, 33, 41, 42, 47) and six at **t = 1/4** (1, 4, 6, 13, 24, 30). [exceptions.py](geometry/exceptions.py) takes the polynomial GCD of the nonzero 2×2 minors for each V and W and checks the leading terms at infinity. These are the only two regular parameters with extra rank-one V or W factors in this representation.

[build_inputs.py](geometry/build_inputs.py) specializes at −2, matches row normalizations to the [original grid](../../schemes/3x4x9_m80_Q.json), mixes terms with a shared factor and applies the [basis and scale data](geometry/practical.json). It recovers V by exact elimination from U and W. This gives the practical input used above.

## Equal product counts

The [XOR input](inputs/3x8x20_m336_xor.json) colors a vertex (i,j,k) by the bitwise XOR of its three labels. From the 27 columns indexed by triples from {0,1,2}, keep those with at most one coordinate equal to 2. The remaining 20 columns use 64 × 3 node products and 48 × 3 line products. The [geometry and scales](geometry/xor.json) determine U and W, and elimination gives V. All 336 products use coefficients in {0, ±1/2, ±1, ±2}.

These 25 sums use fewer nonzero coefficients and smaller denominator LCMs than the [original coefficient sets](../quotients/original/). The original sums remain reproducible from the [quotient plans](../quotients/README.md#reproduction). Sparsity and denominators describe the coefficients. Execution time depends on the implementation.

| Format | Products | Block costs | Denominator LCM | Nonzeros | Coefficients |
|---|---:|---|---:|---:|---|
| ⟨3,8,24⟩ | **408** | 336 + 72 | 6 | 9,305 | [JSON](../../schemes/3x8x24_m408_Q.json.gz) · [TXT](../../schemes/3x8x24_408.txt.gz) · [Maple](../../catalogue/maple/3x8x24_rank408_tensor.mpl.gz) |
| ⟨3,8,25⟩ | **426** | 336 + 90 | 2 | 7,920 | [JSON](../../schemes/3x8x25_m426_Q.json.gz) · [TXT](../../schemes/3x8x25_426.txt.gz) · [Maple](../../catalogue/maple/3x8x25_rank426_tensor.mpl.gz) |
| ⟨3,8,26⟩ | **444** | 336 + 108 | 2 | 8,656 | [JSON](../../schemes/3x8x26_m444_Q.json.gz) · [TXT](../../schemes/3x8x26_444.txt.gz) · [Maple](../../catalogue/maple/3x8x26_rank444_tensor.mpl.gz) |
| ⟨3,8,28⟩ | **480** | 336 + 72 + 72 | 6 | 11,606 | [JSON](../../schemes/3x8x28_m480_Q.json.gz) · [TXT](../../schemes/3x8x28_480.txt.gz) · [Maple](../../catalogue/maple/3x8x28_rank480_tensor.mpl.gz) |
| ⟨3,8,29⟩ | **496** | 336 + 2 × 80 | 6 | 9,834 | [JSON](../../schemes/3x8x29_m496_Q.json.gz) · [TXT](../../schemes/3x8x29_496.txt.gz) · [Maple](../../catalogue/maple/3x8x29_rank496_tensor.mpl.gz) |
| ⟨3,8,30⟩ | **516** | 336 + 90 + 90 | 2 | 8,836 | [JSON](../../schemes/3x8x30_m516_Q.json.gz) · [TXT](../../schemes/3x8x30_516.txt.gz) · [Maple](../../catalogue/maple/3x8x30_rank516_tensor.mpl.gz) |
| ⟨3,8,32⟩ | **550** | 336 + 214 | 4 | 11,982 | [JSON](../../schemes/3x8x32_m550_Q.json.gz) · [TXT](../../schemes/3x8x32_550.txt.gz) · [Maple](../../catalogue/maple/3x8x32_rank550_tensor.mpl.gz) |
| ⟨3,9,20⟩ | **396** | 336 + 60 | 2 | 7,184 | [JSON](../../schemes/3x9x20_m396_Q.json.gz) · [TXT](../../schemes/3x9x20_396.txt.gz) · [Maple](../../catalogue/maple/3x9x20_rank396_tensor.mpl.gz) |
| ⟨3,10,20⟩ | **436** | 336 + 100 | 2 | 7,668 | [JSON](../../schemes/3x10x20_m436_Q.json.gz) · [TXT](../../schemes/3x10x20_436.txt.gz) · [Maple](../../catalogue/maple/3x10x20_rank436_tensor.mpl.gz) |
| ⟨3,11,20⟩ | **471** | 336 + 135 | 4 | 9,978 | [JSON](../../schemes/3x11x20_m471_Q.json.gz) · [TXT](../../schemes/3x11x20_471.txt.gz) · [Maple](../../catalogue/maple/3x11x20_rank471_tensor.mpl.gz) |
| ⟨3,12,20⟩ | **516** | 336 + 180 | 2 | 9,300 | [JSON](../../schemes/3x12x20_m516_Q.json.gz) · [TXT](../../schemes/3x12x20_516.txt.gz) · [Maple](../../catalogue/maple/3x12x20_rank516_tensor.mpl.gz) |
| ⟨3,15,20⟩ | **639** | 336 + 303 | 2 | 13,419 | [JSON](../../schemes/3x15x20_m639_Q.json.gz) · [TXT](../../schemes/3x15x20_639.txt.gz) · [Maple](../../catalogue/maple/3x15x20_rank639_tensor.mpl.gz) |
| ⟨3,16,20⟩ | **672** | 2 × 336 | 2 | 14,008 | [JSON](../../schemes/3x16x20_m672_Q.json.gz) · [TXT](../../schemes/3x16x20_672.txt.gz) · [Maple](../../catalogue/maple/3x16x20_rank672_tensor.mpl.gz) |
| ⟨3,17,20⟩ | **732** | 2 × 336 + 60 | 2 | 14,188 | [JSON](../../schemes/3x17x20_m732_Q.json.gz) · [TXT](../../schemes/3x17x20_732.txt.gz) · [Maple](../../catalogue/maple/3x17x20_rank732_tensor.mpl.gz) |
| ⟨3,18,20⟩ | **772** | 2 × 336 + 100 | 2 | 14,672 | [JSON](../../schemes/3x18x20_m772_Q.json.gz) · [TXT](../../schemes/3x18x20_772.txt.gz) · [Maple](../../catalogue/maple/3x18x20_rank772_tensor.mpl.gz) |
| ⟨3,19,20⟩ | **807** | 2 × 336 + 135 | 4 | 16,982 | [JSON](../../schemes/3x19x20_m807_Q.json.gz) · [TXT](../../schemes/3x19x20_807.txt.gz) · [Maple](../../catalogue/maple/3x19x20_rank807_tensor.mpl.gz) |
| ⟨3,20,20⟩ | **852** | 2 × 336 + 180 | 2 | 16,304 | [JSON](../../schemes/3x20x20_m852_Q.json.gz) · [TXT](../../schemes/3x20x20_852.txt.gz) · [Maple](../../catalogue/maple/3x20x20_rank852_tensor.mpl.gz) |
| ⟨3,20,23⟩ | **975** | 2 × 336 + 303 | 2 | 20,423 | [JSON](../../schemes/3x20x23_m975_Q.json.gz) · [TXT](../../schemes/3x20x23_975.txt.gz) · [Maple](../../catalogue/maple/3x20x23_rank975_tensor.mpl.gz) |
| ⟨3,20,24⟩ | **1,008** | 3 × 336 | 2 | 21,012 | [JSON](../../schemes/3x20x24_m1008_Q.json.gz) · [TXT](../../schemes/3x20x24_1008.txt.gz) · [Maple](../../catalogue/maple/3x20x24_rank1008_tensor.mpl.gz) |
| ⟨3,20,25⟩ | **1,068** | 3 × 336 + 60 | 2 | 21,192 | [JSON](../../schemes/3x20x25_m1068_Q.json.gz) · [TXT](../../schemes/3x20x25_1068.txt.gz) · [Maple](../../catalogue/maple/3x20x25_rank1068_tensor.mpl.gz) |
| ⟨3,20,26⟩ | **1,108** | 3 × 336 + 100 | 2 | 21,676 | [JSON](../../schemes/3x20x26_m1108_Q.json.gz) · [TXT](../../schemes/3x20x26_1108.txt.gz) · [Maple](../../catalogue/maple/3x20x26_rank1108_tensor.mpl.gz) |
| ⟨3,20,27⟩ | **1,143** | 3 × 336 + 135 | 4 | 23,986 | [JSON](../../schemes/3x20x27_m1143_Q.json.gz) · [TXT](../../schemes/3x20x27_1143.txt.gz) · [Maple](../../catalogue/maple/3x20x27_rank1143_tensor.mpl.gz) |
| ⟨3,20,28⟩ | **1,188** | 3 × 336 + 180 | 2 | 23,308 | [JSON](../../schemes/3x20x28_m1188_Q.json.gz) · [TXT](../../schemes/3x20x28_1188.txt.gz) · [Maple](../../catalogue/maple/3x20x28_rank1188_tensor.mpl.gz) |
| ⟨3,20,31⟩ | **1,311** | 3 × 336 + 303 | 2 | 27,427 | [JSON](../../schemes/3x20x31_m1311_Q.json.gz) · [TXT](../../schemes/3x20x31_1311.txt.gz) · [Maple](../../catalogue/maple/3x20x31_rank1311_tensor.mpl.gz) |
| ⟨3,20,32⟩ | **1,344** | 4 × 336 | 2 | 28,016 | [JSON](../../schemes/3x20x32_m1344_Q.json.gz) · [TXT](../../schemes/3x20x32_1344.txt.gz) · [Maple](../../catalogue/maple/3x20x32_rank1344_tensor.mpl.gz) |

## Verification

Run the commands below from the repository root with Python 3.10 or newer. The first three commands require only the standard library. The rebuild compares every reconstructed MMC JSON file after decompression. The exporter checks the TXT and Maple encodings.

~~~sh
python3 construction/grid_variants/geometry/verify_family.py
python3 construction/grid_variants/geometry/build_inputs.py
python3 construction/grid_variants/rebuild.py
python3 construction/encode_blocks.py $(python3 -c "import csv; print(*(r['format'] for r in csv.DictReader(open('construction/grid_variants/results.csv'))))")
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --grid-variants --kernel /tmp/fmm-check --jobs 3
~~~

The [independent verifier](../../verify.py) reads the files directly and checks the coefficient of every ordered pair of input entries at each output. Each encoding accounts for 638,883,837 equations for the 13 lower counts and 32,663,376 for the 25 equal counts. Across three encodings the total is **2,014,641,639**. Without a compiler use `python3 verify.py --grid-variants`. The optional exceptional-parameter calculation uses SymPy and can be run with `python3 construction/grid_variants/geometry/exceptions.py`.

To export one family member in MMC order, use `python3 construction/grid_variants/geometry/verify_family.py --t 1/4 --out example.json` with a new filename. The output uses column-major W. To export the 38 reconstructed compressed files into a separate directory, add `--out directory` to the rebuild command.

In [results.csv](results.csv), `sha256` hashes the stored JSON gzip file. The three format-specific digests hash the uncompressed bytes. Paths in both CSV files are relative to the repository root. [inputs.csv](inputs.csv) lists every input file with its stored digest. The 75-product 3×4×8 input has the shared outputs required by the 8×9×24 helper, while the 72-product input appears in the XOR sums.
