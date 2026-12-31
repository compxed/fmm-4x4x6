# Cycles, block reductions and coefficient refinements

[Catalogue](../../catalogue/README.md) · [Schemes](#schemes) · [Results and hashes](results.csv) · [MMC index](matmulcatalog-index.json) · [Sources](SOURCES.md) · [Earlier coefficients](predecessors.csv)

Each product multiplies a linear form in the first input by a linear form in the second. The three encodings give the same ordered bilinear identity over the rationals. Coefficients act centrally on block entries. For a particular scheme, the denominator in the table must be invertible in the coefficient ring.

## Four-edge cycle

The vertices of a four-cycle carry frames of four columns. On each edge, use the two column pairs at each end. Each of the four choices gives three products, hence 4 × 4 × 3 = 48. The [generator](cycle.py) uses parameter 2 and the [basis changes and product scalings](half.json). It checks duality of the bases and that the three scalings within each term multiply to one.

The resulting ⟨4,4,4⟩ scheme has 783 nonzero coefficients. Their magnitudes are 1 and 1/2. Reproduce the selected member from the repository root with Python 3.10 or later.

~~~sh
python3 construction/block_reductions/cycle.py --version half /tmp/4x4x4_m48_Q.json
python3 verify.py /tmp/4x4x4_m48_Q.json
~~~

## Shared directions

Two copies of a block can share an entire linear subspace of factor pairs. Aligning the two copies exposes relations among the pairs. The [certificates](pairs/) give the blocks, planes and elimination rows. For [⟨17,22,26⟩](pairs/17x22x26.json) the block layout starts with 5,500 products. Sixteen eliminations leave 5,484. The [input list](pair-inputs.csv) identifies the inner schemes.

## Restrictions and sums

For [⟨18,19,19⟩](rebuild_18x19x19.py), restrict the first matrix of an odd LITA scheme to a hyperplane. In trace coordinates the normal vector gives a direction along which we can adjust the third factor without changing the product. Choosing the adjustments to cancel particular terms gives 3,416 products. The [source notes](SOURCES.md#lita-restrictions-and-elimination) include the upstream generator and reproduction command.

The [restriction parameters](lita.json) and [pair reductions](reductions/) describe other instances. For [⟨19,22,22⟩](reductions/19x22x22.json), a linear dependence removes one of the 4,875 terms in the restricted scheme. Appending a six-column block gives 4,874 + 1,558 = **6,432** products for ⟨19,22,28⟩. The [group layouts](groups.json) and [block plans](block-plans.json) record the underlying dimensions and partitions.

## Coefficient refinements

A change of basis or a redistribution of scalar factors can reduce the denominator, the largest coefficient or the number of nonzeros while preserving the number of products. For example, the selected ⟨3,4,11⟩ scheme uses 100 products and 1,356 nonzeros. The [operations](operations.json) refer to the original [input identifiers](inputs.csv). Where the count stays fixed, the new files use the `reduced/` directories and the [preceding versions](predecessors.csv) keep their original names.

## Verification

The [independent verifier](../../verify.py) fixes the expected dimensions, product counts and common denominators separately from the generators and the MMC index. It checks all (mkn)² coefficient equations per file. The optional C++ kernel accelerates exact arithmetic. No Maple installation or external construction data are needed.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --block-reductions --kernel /tmp/fmm-check --jobs 3
~~~

Use `--block-reductions-mmc` to check only the JSON files. The [encoding guide](../../README.md#coefficient-conventions) explains how the third factor is stored.

## Schemes

| Format | Products | Class | Denominator | Coefficients |
|---|---:|---|---:|---|
| ⟨3,4,11⟩ | **100** | Q | 6 | [JSON](../../schemes/reduced/3x4x11_m100_Q.json.gz) · [TXT](../../schemes/reduced/3x4x11_100.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x11_rank100_tensor.mpl.gz) |
| ⟨3,4,15⟩ | **134** | Q | 6 | [JSON](../../schemes/reduced/3x4x15_m134_Q.json.gz) · [TXT](../../schemes/reduced/3x4x15_134.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x15_rank134_tensor.mpl.gz) |
| ⟨3,4,16⟩ | **143** | Q | 6 | [JSON](../../schemes/reduced/3x4x16_m143_Q.json.gz) · [TXT](../../schemes/reduced/3x4x16_143.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x16_rank143_tensor.mpl.gz) |
| ⟨3,4,21⟩ | **188** | Q | 6 | [JSON](../../schemes/reduced/3x4x21_m188_Q.json.gz) · [TXT](../../schemes/reduced/3x4x21_188.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x21_rank188_tensor.mpl.gz) |
| ⟨3,4,22⟩ | **197** | Q | 6 | [JSON](../../schemes/reduced/3x4x22_m197_Q.json.gz) · [TXT](../../schemes/reduced/3x4x22_197.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x22_rank197_tensor.mpl.gz) |
| ⟨3,4,23⟩ | **206** | Q | 6 | [JSON](../../schemes/reduced/3x4x23_m206_Q.json.gz) · [TXT](../../schemes/reduced/3x4x23_206.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x23_rank206_tensor.mpl.gz) |
| ⟨3,4,26⟩ | **232** | Q | 6 | [JSON](../../schemes/reduced/3x4x26_m232_Q.json.gz) · [TXT](../../schemes/reduced/3x4x26_232.txt.gz) · [Maple](../../catalogue/maple/reduced/3x4x26_rank232_tensor.mpl.gz) |
| ⟨3,6,15⟩ | **200** | ZT | 1 | [JSON](../../schemes/reduced/3x6x15_m200_ZT.json.gz) · [TXT](../../schemes/reduced/3x6x15_200.txt.gz) · [Maple](../../catalogue/maple/reduced/3x6x15_rank200_tensor.mpl.gz) |
| ⟨3,7,15⟩ | **231** | ZT | 1 | [JSON](../../schemes/reduced/3x7x15_m231_ZT.json.gz) · [TXT](../../schemes/reduced/3x7x15_231.txt.gz) · [Maple](../../catalogue/maple/reduced/3x7x15_rank231_tensor.mpl.gz) |
| ⟨3,8,9⟩ | **160** | Q | 6 | [JSON](../../schemes/reduced/3x8x9_m160_Q.json.gz) · [TXT](../../schemes/reduced/3x8x9_160.txt.gz) · [Maple](../../catalogue/maple/reduced/3x8x9_rank160_tensor.mpl.gz) |
| ⟨3,9,9⟩ | **182** | Q | 6 | [JSON](../../schemes/reduced/3x9x9_m182_Q.json.gz) · [TXT](../../schemes/reduced/3x9x9_182.txt.gz) · [Maple](../../catalogue/maple/reduced/3x9x9_rank182_tensor.mpl.gz) |
| ⟨3,9,11⟩ | **221** | Q | 6 | [JSON](../../schemes/reduced/3x9x11_m221_Q.json.gz) · [TXT](../../schemes/reduced/3x9x11_221.txt.gz) · [Maple](../../catalogue/maple/reduced/3x9x11_rank221_tensor.mpl.gz) |
| ⟨3,9,15⟩ | **299** | Q | 60 | [JSON](../../schemes/reduced/3x9x15_m299_Q.json.gz) · [TXT](../../schemes/reduced/3x9x15_299.txt.gz) · [Maple](../../catalogue/maple/reduced/3x9x15_rank299_tensor.mpl.gz) |
| ⟨3,11,16⟩ | **383** | Q | 6 | [JSON](../../schemes/reduced/3x11x16_m383_Q.json.gz) · [TXT](../../schemes/reduced/3x11x16_383.txt.gz) · [Maple](../../catalogue/maple/reduced/3x11x16_rank383_tensor.mpl.gz) |
| ⟨3,14,15⟩ | **462** | ZT | 1 | [JSON](../../schemes/reduced/3x14x15_m462_ZT.json.gz) · [TXT](../../schemes/reduced/3x14x15_462.txt.gz) · [Maple](../../catalogue/maple/reduced/3x14x15_rank462_tensor.mpl.gz) |
| ⟨3,16,18⟩ | **623** | Q | 6 | [JSON](../../schemes/reduced/3x16x18_m623_Q.json.gz) · [TXT](../../schemes/reduced/3x16x18_623.txt.gz) · [Maple](../../catalogue/maple/reduced/3x16x18_rank623_tensor.mpl.gz) |
| ⟨4,4,4⟩ | **48** | Q | 2 | [JSON](../../schemes/4x4x4_m48_Q.json.gz) · [TXT](../../schemes/4x4x4_48.txt.gz) · [Maple](../../catalogue/maple/4x4x4_rank48_tensor.mpl.gz) |
| ⟨4,7,9⟩ | **184** | Q | 120 | [JSON](../../schemes/reduced/4x7x9_m184_Q.json.gz) · [TXT](../../schemes/reduced/4x7x9_184.txt.gz) · [Maple](../../catalogue/maple/reduced/4x7x9_rank184_tensor.mpl.gz) |
| ⟨4,19,21⟩ | **1033** | Z | 1 | [JSON](../../schemes/4x19x21_m1033_Z.json.gz) · [TXT](../../schemes/4x19x21_1033.txt.gz) · [Maple](../../catalogue/maple/4x19x21_rank1033_tensor.mpl.gz) |
| ⟨5,6,13⟩ | **270** | ZT | 1 | [JSON](../../schemes/reduced/5x6x13_m270_ZT.json.gz) · [TXT](../../schemes/reduced/5x6x13_270.txt.gz) · [Maple](../../catalogue/maple/reduced/5x6x13_rank270_tensor.mpl.gz) |
| ⟨5,7,14⟩ | **346** | ZT | 1 | [JSON](../../schemes/reduced/5x7x14_m346_ZT.json.gz) · [TXT](../../schemes/reduced/5x7x14_346.txt.gz) · [Maple](../../catalogue/maple/reduced/5x7x14_rank346_tensor.mpl.gz) |
| ⟨5,8,22⟩ | **610** | Q | 468720 | [JSON](../../schemes/reduced/5x8x22_m610_Q.json.gz) · [TXT](../../schemes/reduced/5x8x22_610.txt.gz) · [Maple](../../catalogue/maple/reduced/5x8x22_rank610_tensor.mpl.gz) |
| ⟨5,13,27⟩ | **1161** | Q | 6 | [JSON](../../schemes/5x13x27_m1161_Q.json.gz) · [TXT](../../schemes/5x13x27_1161.txt.gz) · [Maple](../../catalogue/maple/5x13x27_rank1161_tensor.mpl.gz) |
| ⟨6,7,15⟩ | **420** | ZT | 1 | [JSON](../../schemes/reduced/6x7x15_m420_ZT.json.gz) · [TXT](../../schemes/reduced/6x7x15_420.txt.gz) · [Maple](../../catalogue/maple/reduced/6x7x15_rank420_tensor.mpl.gz) |
| ⟨6,7,31⟩ | **873** | Q | 72 | [JSON](../../schemes/reduced/6x7x31_m873_Q.json.gz) · [TXT](../../schemes/reduced/6x7x31_873.txt.gz) · [Maple](../../catalogue/maple/reduced/6x7x31_rank873_tensor.mpl.gz) |
| ⟨6,7,32⟩ | **899** | Q | 468720 | [JSON](../../schemes/reduced/6x7x32_m899_Q.json.gz) · [TXT](../../schemes/reduced/6x7x32_899.txt.gz) · [Maple](../../catalogue/maple/reduced/6x7x32_rank899_tensor.mpl.gz) |
| ⟨6,8,16⟩ | **504** | Q | 6 | [JSON](../../schemes/6x8x16_m504_Q.json.gz) · [TXT](../../schemes/6x8x16_504.txt.gz) · [Maple](../../catalogue/maple/6x8x16_rank504_tensor.mpl.gz) |
| ⟨6,16,33⟩ | **1892** | Q | 6 | [JSON](../../schemes/6x16x33_m1892_Q.json.gz) · [TXT](../../schemes/6x16x33_1892.txt.gz) · [Maple](../../catalogue/maple/6x16x33_rank1892_tensor.mpl.gz) |
| ⟨6,16,34⟩ | **1988** | Q | 6 | [JSON](../../schemes/6x16x34_m1988_Q.json.gz) · [TXT](../../schemes/6x16x34_1988.txt.gz) · [Maple](../../catalogue/maple/6x16x34_rank1988_tensor.mpl.gz) |
| ⟨6,16,36⟩ | **2055** | Q | 6 | [JSON](../../schemes/6x16x36_m2055_Q.json.gz) · [TXT](../../schemes/6x16x36_2055.txt.gz) · [Maple](../../catalogue/maple/6x16x36_rank2055_tensor.mpl.gz) |
| ⟨6,21,29⟩ | **2155** | Q | 8 | [JSON](../../schemes/6x21x29_m2155_Q.json.gz) · [TXT](../../schemes/6x21x29_2155.txt.gz) · [Maple](../../catalogue/maple/6x21x29_rank2155_tensor.mpl.gz) |
| ⟨6,27,29⟩ | **2788** | Q | 8 | [JSON](../../schemes/6x27x29_m2788_Q.json.gz) · [TXT](../../schemes/6x27x29_2788.txt.gz) · [Maple](../../catalogue/maple/6x27x29_rank2788_tensor.mpl.gz) |
| ⟨7,7,15⟩ | **483** | ZT | 1 | [JSON](../../schemes/reduced/7x7x15_m483_ZT.json.gz) · [TXT](../../schemes/reduced/7x7x15_483.txt.gz) · [Maple](../../catalogue/maple/reduced/7x7x15_rank483_tensor.mpl.gz) |
| ⟨7,8,12⟩ | **450** | Q | 2 | [JSON](../../schemes/reduced/7x8x12_m450_Q.json.gz) · [TXT](../../schemes/reduced/7x8x12_450.txt.gz) · [Maple](../../catalogue/maple/reduced/7x8x12_rank450_tensor.mpl.gz) |
| ⟨7,8,27⟩ | **994** | Q | 6 | [JSON](../../schemes/7x8x27_m994_Q.json.gz) · [TXT](../../schemes/7x8x27_994.txt.gz) · [Maple](../../catalogue/maple/7x8x27_rank994_tensor.mpl.gz) |
| ⟨7,8,43⟩ | **1574** | Q | 24 | [JSON](../../schemes/7x8x43_m1574_Q.json.gz) · [TXT](../../schemes/7x8x43_1574.txt.gz) · [Maple](../../catalogue/maple/7x8x43_rank1574_tensor.mpl.gz) |
| ⟨7,13,27⟩ | **1546** | Q | 120 | [JSON](../../schemes/7x13x27_m1546_Q.json.gz) · [TXT](../../schemes/7x13x27_1546.txt.gz) · [Maple](../../catalogue/maple/7x13x27_rank1546_tensor.mpl.gz) |
| ⟨7,17,40⟩ | **2950** | Q | 2 | [JSON](../../schemes/7x17x40_m2950_Q.json.gz) · [TXT](../../schemes/7x17x40_2950.txt.gz) · [Maple](../../catalogue/maple/7x17x40_rank2950_tensor.mpl.gz) |
| ⟨8,8,11⟩ | **471** | Q | 2 | [JSON](../../schemes/reduced/8x8x11_m471_Q.json.gz) · [TXT](../../schemes/reduced/8x8x11_471.txt.gz) · [Maple](../../catalogue/maple/reduced/8x8x11_rank471_tensor.mpl.gz) |
| ⟨8,8,13⟩ | **552** | Q | 8 | [JSON](../../schemes/8x8x13_m552_Q.json.gz) · [TXT](../../schemes/8x8x13_552.txt.gz) · [Maple](../../catalogue/maple/8x8x13_rank552_tensor.mpl.gz) |
| ⟨8,9,33⟩ | **1470** | Q | 39060 | [JSON](../../schemes/8x9x33_m1470_Q.json.gz) · [TXT](../../schemes/8x9x33_1470.txt.gz) · [Maple](../../catalogue/maple/8x9x33_rank1470_tensor.mpl.gz) |
| ⟨8,10,27⟩ | **1330** | Q | 120 | [JSON](../../schemes/8x10x27_m1330_Q.json.gz) · [TXT](../../schemes/8x10x27_1330.txt.gz) · [Maple](../../catalogue/maple/8x10x27_rank1330_tensor.mpl.gz) |
| ⟨8,10,31⟩ | **1549** | Q | 12960 | [JSON](../../schemes/8x10x31_m1549_Q.json.gz) · [TXT](../../schemes/8x10x31_1549.txt.gz) · [Maple](../../catalogue/maple/8x10x31_rank1549_tensor.mpl.gz) |
| ⟨8,10,33⟩ | **1648** | Q | 12960 | [JSON](../../schemes/8x10x33_m1648_Q.json.gz) · [TXT](../../schemes/8x10x33_1648.txt.gz) · [Maple](../../catalogue/maple/8x10x33_rank1648_tensor.mpl.gz) |
| ⟨8,10,35⟩ | **1747** | Q | 12960 | [JSON](../../schemes/8x10x35_m1747_Q.json.gz) · [TXT](../../schemes/8x10x35_1747.txt.gz) · [Maple](../../catalogue/maple/8x10x35_rank1747_tensor.mpl.gz) |
| ⟨8,11,18⟩ | **990** | Q | 2 | [JSON](../../schemes/8x11x18_m990_Q.json.gz) · [TXT](../../schemes/8x11x18_990.txt.gz) · [Maple](../../catalogue/maple/8x11x18_rank990_tensor.mpl.gz) |
| ⟨8,11,27⟩ | **1460** | Q | 120 | [JSON](../../schemes/8x11x27_m1460_Q.json.gz) · [TXT](../../schemes/8x11x27_1460.txt.gz) · [Maple](../../catalogue/maple/8x11x27_rank1460_tensor.mpl.gz) |
| ⟨8,12,32⟩ | **1842** | Q | 6 | [JSON](../../schemes/8x12x32_m1842_Q.json.gz) · [TXT](../../schemes/8x12x32_1842.txt.gz) · [Maple](../../catalogue/maple/8x12x32_rank1842_tensor.mpl.gz) |
| ⟨8,12,33⟩ | **1892** | Q | 6 | [JSON](../../schemes/8x12x33_m1892_Q.json.gz) · [TXT](../../schemes/8x12x33_1892.txt.gz) · [Maple](../../catalogue/maple/8x12x33_rank1892_tensor.mpl.gz) |
| ⟨8,12,36⟩ | **2070** | Q | 6 | [JSON](../../schemes/8x12x36_m2070_Q.json.gz) · [TXT](../../schemes/8x12x36_2070.txt.gz) · [Maple](../../catalogue/maple/8x12x36_rank2070_tensor.mpl.gz) |
| ⟨8,14,18⟩ | **1251** | Q | 2 | [JSON](../../schemes/8x14x18_m1251_Q.json.gz) · [TXT](../../schemes/8x14x18_1251.txt.gz) · [Maple](../../catalogue/maple/8x14x18_rank1251_tensor.mpl.gz) |
| ⟨8,15,35⟩ | **2502** | Q | 2 | [JSON](../../schemes/8x15x35_m2502_Q.json.gz) · [TXT](../../schemes/8x15x35_2502.txt.gz) · [Maple](../../catalogue/maple/8x15x35_rank2502_tensor.mpl.gz) |
| ⟨8,16,24⟩ | **1842** | Q | 2 | [JSON](../../schemes/8x16x24_m1842_Q.json.gz) · [TXT](../../schemes/8x16x24_1842.txt.gz) · [Maple](../../catalogue/maple/8x16x24_rank1842_tensor.mpl.gz) |
| ⟨8,16,33⟩ | **2480** | Q | 120 | [JSON](../../schemes/8x16x33_m2480_Q.json.gz) · [TXT](../../schemes/8x16x33_2480.txt.gz) · [Maple](../../catalogue/maple/8x16x33_rank2480_tensor.mpl.gz) |
| ⟨8,22,22⟩ | **2342** | Q | 2 | [JSON](../../schemes/8x22x22_m2342_Q.json.gz) · [TXT](../../schemes/8x22x22_2342.txt.gz) · [Maple](../../catalogue/maple/8x22x22_rank2342_tensor.mpl.gz) |
| ⟨8,25,26⟩ | **3083** | Q | 60 | [JSON](../../schemes/8x25x26_m3083_Q.json.gz) · [TXT](../../schemes/8x25x26_3083.txt.gz) · [Maple](../../catalogue/maple/8x25x26_rank3083_tensor.mpl.gz) |
| ⟨8,25,36⟩ | **4205** | Q | 2 | [JSON](../../schemes/8x25x36_m4205_Q.json.gz) · [TXT](../../schemes/8x25x36_4205.txt.gz) · [Maple](../../catalogue/maple/8x25x36_rank4205_tensor.mpl.gz) |
| ⟨8,33,33⟩ | **5003** | Q | 2 | [JSON](../../schemes/8x33x33_m5003_Q.json.gz) · [TXT](../../schemes/8x33x33_5003.txt.gz) · [Maple](../../catalogue/maple/8x33x33_rank5003_tensor.mpl.gz) |
| ⟨9,21,28⟩ | **3003** | Q | 24 | [JSON](../../schemes/9x21x28_m3003_Q.json.gz) · [TXT](../../schemes/9x21x28_3003.txt.gz) · [Maple](../../catalogue/maple/9x21x28_rank3003_tensor.mpl.gz) |
| ⟨9,24,24⟩ | **2880** | Q | 48 | [JSON](../../schemes/reduced/9x24x24_m2880_Q.json.gz) · [TXT](../../schemes/reduced/9x24x24_2880.txt.gz) · [Maple](../../catalogue/maple/reduced/9x24x24_rank2880_tensor.mpl.gz) |
| ⟨9,24,32⟩ | **3888** | Q | 6 | [JSON](../../schemes/reduced/9x24x32_m3888_Q.json.gz) · [TXT](../../schemes/reduced/9x24x32_3888.txt.gz) · [Maple](../../catalogue/maple/reduced/9x24x32_rank3888_tensor.mpl.gz) |
| ⟨9,26,32⟩ | **4292** | Q | 6 | [JSON](../../schemes/9x26x32_m4292_Q.json.gz) · [TXT](../../schemes/9x26x32_4292.txt.gz) · [Maple](../../catalogue/maple/9x26x32_rank4292_tensor.mpl.gz) |
| ⟨9,28,32⟩ | **4536** | Q | 12 | [JSON](../../schemes/reduced/9x28x32_m4536_Q.json.gz) · [TXT](../../schemes/reduced/9x28x32_4536.txt.gz) · [Maple](../../catalogue/maple/reduced/9x28x32_rank4536_tensor.mpl.gz) |
| ⟨9,32,32⟩ | **5184** | Q | 36 | [JSON](../../schemes/reduced/9x32x32_m5184_Q.json.gz) · [TXT](../../schemes/reduced/9x32x32_5184.txt.gz) · [Maple](../../catalogue/maple/reduced/9x32x32_rank5184_tensor.mpl.gz) |
| ⟨10,11,12⟩ | **838** | Q | 4 | [JSON](../../schemes/10x11x12_m838_Q.json.gz) · [TXT](../../schemes/10x11x12_838.txt.gz) · [Maple](../../catalogue/maple/10x11x12_rank838_tensor.mpl.gz) |
| ⟨10,11,35⟩ | **2339** | Q | 12960 | [JSON](../../schemes/10x11x35_m2339_Q.json.gz) · [TXT](../../schemes/10x11x35_2339.txt.gz) · [Maple](../../catalogue/maple/10x11x35_rank2339_tensor.mpl.gz) |
| ⟨10,15,33⟩ | **2917** | Z | 1 | [JSON](../../schemes/10x15x33_m2917_Z.json.gz) · [TXT](../../schemes/10x15x33_2917.txt.gz) · [Maple](../../catalogue/maple/10x15x33_rank2917_tensor.mpl.gz) |
| ⟨10,16,33⟩ | **3124** | Z | 1 | [JSON](../../schemes/10x16x33_m3124_Z.json.gz) · [TXT](../../schemes/10x16x33_3124.txt.gz) · [Maple](../../catalogue/maple/10x16x33_rank3124_tensor.mpl.gz) |
| ⟨10,16,36⟩ | **3381** | Z | 1 | [JSON](../../schemes/10x16x36_m3381_Z.json.gz) · [TXT](../../schemes/10x16x36_3381.txt.gz) · [Maple](../../catalogue/maple/10x16x36_rank3381_tensor.mpl.gz) |
| ⟨10,22,36⟩ | **4556** | Q | 4 | [JSON](../../schemes/10x22x36_m4556_Q.json.gz) · [TXT](../../schemes/10x22x36_4556.txt.gz) · [Maple](../../catalogue/maple/10x22x36_rank4556_tensor.mpl.gz) |
| ⟨11,13,14⟩ | **1263** | Q | 2 | [JSON](../../schemes/11x13x14_m1263_Q.json.gz) · [TXT](../../schemes/11x13x14_1263.txt.gz) · [Maple](../../catalogue/maple/11x13x14_rank1263_tensor.mpl.gz) |
| ⟨12,13,32⟩ | **2919** | Q | 60 | [JSON](../../schemes/12x13x32_m2919_Q.json.gz) · [TXT](../../schemes/12x13x32_2919.txt.gz) · [Maple](../../catalogue/maple/12x13x32_rank2919_tensor.mpl.gz) |
| ⟨12,16,26⟩ | **2860** | Q | 2 | [JSON](../../schemes/12x16x26_m2860_Q.json.gz) · [TXT](../../schemes/12x16x26_2860.txt.gz) · [Maple](../../catalogue/maple/12x16x26_rank2860_tensor.mpl.gz) |
| ⟨12,16,32⟩ | **3456** | Q | 12 | [JSON](../../schemes/reduced/12x16x32_m3456_Q.json.gz) · [TXT](../../schemes/reduced/12x16x32_3456.txt.gz) · [Maple](../../catalogue/maple/reduced/12x16x32_rank3456_tensor.mpl.gz) |
| ⟨12,17,32⟩ | **3720** | Q | 72 | [JSON](../../schemes/reduced/12x17x32_m3720_Q.json.gz) · [TXT](../../schemes/reduced/12x17x32_3720.txt.gz) · [Maple](../../catalogue/maple/reduced/12x17x32_rank3720_tensor.mpl.gz) |
| ⟨13,14,27⟩ | **2930** | Q | 4 | [JSON](../../schemes/13x14x27_m2930_Q.json.gz) · [TXT](../../schemes/13x14x27_2930.txt.gz) · [Maple](../../catalogue/maple/13x14x27_rank2930_tensor.mpl.gz) |
| ⟨13,14,30⟩ | **3192** | ZT | 1 | [JSON](../../schemes/reduced/13x14x30_m3192_ZT.json.gz) · [TXT](../../schemes/reduced/13x14x30_3192.txt.gz) · [Maple](../../catalogue/maple/reduced/13x14x30_rank3192_tensor.mpl.gz) |
| ⟨13,15,33⟩ | **3739** | Q | 12 | [JSON](../../schemes/13x15x33_m3739_Q.json.gz) · [TXT](../../schemes/13x15x33_3739.txt.gz) · [Maple](../../catalogue/maple/13x15x33_rank3739_tensor.mpl.gz) |
| ⟨13,16,27⟩ | **3244** | Q | 120 | [JSON](../../schemes/13x16x27_m3244_Q.json.gz) · [TXT](../../schemes/13x16x27_3244.txt.gz) · [Maple](../../catalogue/maple/13x16x27_rank3244_tensor.mpl.gz) |
| ⟨13,16,33⟩ | **3985** | Q | 60 | [JSON](../../schemes/13x16x33_m3985_Q.json.gz) · [TXT](../../schemes/13x16x33_3985.txt.gz) · [Maple](../../catalogue/maple/13x16x33_rank3985_tensor.mpl.gz) |
| ⟨13,16,37⟩ | **4462** | Q | 78120 | [JSON](../../schemes/13x16x37_m4462_Q.json.gz) · [TXT](../../schemes/13x16x37_4462.txt.gz) · [Maple](../../catalogue/maple/13x16x37_rank4462_tensor.mpl.gz) |
| ⟨13,16,39⟩ | **4709** | Q | 78120 | [JSON](../../schemes/13x16x39_m4709_Q.json.gz) · [TXT](../../schemes/13x16x39_4709.txt.gz) · [Maple](../../catalogue/maple/13x16x39_rank4709_tensor.mpl.gz) |
| ⟨14,14,20⟩ | **2352** | Q | 4200 | [JSON](../../schemes/reduced/14x14x20_m2352_Q.json.gz) · [TXT](../../schemes/reduced/14x14x20_2352.txt.gz) · [Maple](../../catalogue/maple/reduced/14x14x20_rank2352_tensor.mpl.gz) |
| ⟨14,14,21⟩ | **2475** | Q | 54400 | [JSON](../../schemes/reduced/14x14x21_m2475_Q.json.gz) · [TXT](../../schemes/reduced/14x14x21_2475.txt.gz) · [Maple](../../catalogue/maple/reduced/14x14x21_rank2475_tensor.mpl.gz) |
| ⟨14,15,33⟩ | **3974** | Q | 60 | [JSON](../../schemes/14x15x33_m3974_Q.json.gz) · [TXT](../../schemes/14x15x33_3974.txt.gz) · [Maple](../../catalogue/maple/14x15x33_rank3974_tensor.mpl.gz) |
| ⟨14,15,39⟩ | **4737** | Q | 120 | [JSON](../../schemes/14x15x39_m4737_Q.json.gz) · [TXT](../../schemes/14x15x39_4737.txt.gz) · [Maple](../../catalogue/maple/14x15x39_rank4737_tensor.mpl.gz) |
| ⟨14,22,36⟩ | **6153** | Q | 4 | [JSON](../../schemes/14x22x36_m6153_Q.json.gz) · [TXT](../../schemes/14x22x36_6153.txt.gz) · [Maple](../../catalogue/maple/14x22x36_rank6153_tensor.mpl.gz) |
| ⟨15,16,35⟩ | **4715** | Q | 78120 | [JSON](../../schemes/15x16x35_m4715_Q.json.gz) · [TXT](../../schemes/15x16x35_4715.txt.gz) · [Maple](../../catalogue/maple/15x16x35_rank4715_tensor.mpl.gz) |
| ⟨16,16,28⟩ | **4028** | Q | 1008 | [JSON](../../schemes/reduced/16x16x28_m4028_Q.json.gz) · [TXT](../../schemes/reduced/16x16x28_4028.txt.gz) · [Maple](../../catalogue/maple/reduced/16x16x28_rank4028_tensor.mpl.gz) |
| ⟨16,16,29⟩ | **4185** | Q | 50400 | [JSON](../../schemes/reduced/16x16x29_m4185_Q.json.gz) · [TXT](../../schemes/reduced/16x16x29_4185.txt.gz) · [Maple](../../catalogue/maple/reduced/16x16x29_rank4185_tensor.mpl.gz) |
| ⟨16,17,45⟩ | **6769** | Q | 12 | [JSON](../../schemes/16x17x45_m6769_Q.json.gz) · [TXT](../../schemes/16x17x45_6769.txt.gz) · [Maple](../../catalogue/maple/16x17x45_rank6769_tensor.mpl.gz) |
| ⟨16,18,24⟩ | **3840** | Q | 6 | [JSON](../../schemes/16x18x24_m3840_Q.json.gz) · [TXT](../../schemes/16x18x24_3840.txt.gz) · [Maple](../../catalogue/maple/16x18x24_rank3840_tensor.mpl.gz) |
| ⟨16,20,33⟩ | **5925** | Q | 4 | [JSON](../../schemes/16x20x33_m5925_Q.json.gz) · [TXT](../../schemes/16x20x33_5925.txt.gz) · [Maple](../../catalogue/maple/16x20x33_rank5925_tensor.mpl.gz) |
| ⟨16,26,35⟩ | **7998** | Q | 8 | [JSON](../../schemes/16x26x35_m7998_Q.json.gz) · [TXT](../../schemes/16x26x35_7998.txt.gz) · [Maple](../../catalogue/maple/16x26x35_rank7998_tensor.mpl.gz) |
| ⟨16,27,32⟩ | **7488** | Q | 77760 | [JSON](../../schemes/reduced/16x27x32_m7488_Q.json.gz) · [TXT](../../schemes/reduced/16x27x32_7488.txt.gz) · [Maple](../../catalogue/maple/reduced/16x27x32_rank7488_tensor.mpl.gz) |
| ⟨16,28,36⟩ | **8670** | Q | 4 | [JSON](../../schemes/16x28x36_m8670_Q.json.gz) · [TXT](../../schemes/16x28x36_8670.txt.gz) · [Maple](../../catalogue/maple/16x28x36_rank8670_tensor.mpl.gz) |
| ⟨16,30,34⟩ | **8856** | Q | 2 | [JSON](../../schemes/16x30x34_m8856_Q.json.gz) · [TXT](../../schemes/16x30x34_8856.txt.gz) · [Maple](../../catalogue/maple/16x30x34_rank8856_tensor.mpl.gz) |
| ⟨17,19,19⟩ | **3322** | Q | 420 | [JSON](../../schemes/17x19x19_m3322_Q.json.gz) · [TXT](../../schemes/17x19x19_3322.txt.gz) · [Maple](../../catalogue/maple/17x19x19_rank3322_tensor.mpl.gz) |
| ⟨17,20,20⟩ | **3751** | Q | 1440 | [JSON](../../schemes/17x20x20_m3751_Q.json.gz) · [TXT](../../schemes/17x20x20_3751.txt.gz) · [Maple](../../catalogue/maple/17x20x20_rank3751_tensor.mpl.gz) |
| ⟨17,22,26⟩ | **5484** | Q | 8 | [JSON](../../schemes/17x22x26_m5484_Q.json.gz) · [TXT](../../schemes/17x22x26_5484.txt.gz) · [Maple](../../catalogue/maple/17x22x26_rank5484_tensor.mpl.gz) |
| ⟨17,24,28⟩ | **6280** | Q | 8 | [JSON](../../schemes/reduced/17x24x28_m6280_Q.json.gz) · [TXT](../../schemes/reduced/17x24x28_6280.txt.gz) · [Maple](../../catalogue/maple/reduced/17x24x28_rank6280_tensor.mpl.gz) |
| ⟨18,19,19⟩ | **3416** | Q | 8400 | [JSON](../../schemes/18x19x19_m3416_Q.json.gz) · [TXT](../../schemes/18x19x19_3416.txt.gz) · [Maple](../../catalogue/maple/18x19x19_rank3416_tensor.mpl.gz) |
| ⟨18,22,22⟩ | **4766** | Q | 5940 | [JSON](../../schemes/18x22x22_m4766_Q.json.gz) · [TXT](../../schemes/18x22x22_4766.txt.gz) · [Maple](../../catalogue/maple/18x22x22_rank4766_tensor.mpl.gz) |
| ⟨18,22,28⟩ | **6048** | Q | 2 | [JSON](../../schemes/18x22x28_m6048_Q.json.gz) · [TXT](../../schemes/18x22x28_6048.txt.gz) · [Maple](../../catalogue/maple/18x22x28_rank6048_tensor.mpl.gz) |
| ⟨19,19,34⟩ | **6644** | Q | 420 | [JSON](../../schemes/19x19x34_m6644_Q.json.gz) · [TXT](../../schemes/19x19x34_6644.txt.gz) · [Maple](../../catalogue/maple/19x19x34_rank6644_tensor.mpl.gz) |
| ⟨19,19,35⟩ | **6738** | Q | 8400 | [JSON](../../schemes/19x19x35_m6738_Q.json.gz) · [TXT](../../schemes/19x19x35_6738.txt.gz) · [Maple](../../catalogue/maple/19x19x35_rank6738_tensor.mpl.gz) |
| ⟨19,21,21⟩ | **4358** | Q | 1624 | [JSON](../../schemes/19x21x21_m4358_Q.json.gz) · [TXT](../../schemes/19x21x21_4358.txt.gz) · [Maple](../../catalogue/maple/19x21x21_rank4358_tensor.mpl.gz) |
| ⟨19,21,25⟩ | **5391** | Q | 1624 | [JSON](../../schemes/19x21x25_m5391_Q.json.gz) · [TXT](../../schemes/19x21x25_5391.txt.gz) · [Maple](../../catalogue/maple/19x21x25_rank5391_tensor.mpl.gz) |
| ⟨19,22,22⟩ | **4874** | Q | 5940 | [JSON](../../schemes/19x22x22_m4874_Q.json.gz) · [TXT](../../schemes/19x22x22_4874.txt.gz) · [Maple](../../catalogue/maple/19x22x22_rank4874_tensor.mpl.gz) |
| ⟨19,22,28⟩ | **6432** | Q | 26153820 | [JSON](../../schemes/19x22x28_m6432_Q.json.gz) · [TXT](../../schemes/19x22x28_6432.txt.gz) · [Maple](../../catalogue/maple/19x22x28_rank6432_tensor.mpl.gz) |
| ⟨19,27,33⟩ | **9096** | Q | 8 | [JSON](../../schemes/19x27x33_m9096_Q.json.gz) · [TXT](../../schemes/19x27x33_9096.txt.gz) · [Maple](../../catalogue/maple/19x27x33_rank9096_tensor.mpl.gz) |
| ⟨20,24,24⟩ | **6080** | Q | 7920 | [JSON](../../schemes/20x24x24_m6080_Q.json.gz) · [TXT](../../schemes/20x24x24_6080.txt.gz) · [Maple](../../catalogue/maple/20x24x24_rank6080_tensor.mpl.gz) |
| ⟨21,23,23⟩ | **5586** | Q | 792 | [JSON](../../schemes/21x23x23_m5586_Q.json.gz) · [TXT](../../schemes/21x23x23_5586.txt.gz) · [Maple](../../catalogue/maple/21x23x23_rank5586_tensor.mpl.gz) |
| ⟨21,24,24⟩ | **6197** | Q | 7920 | [JSON](../../schemes/21x24x24_m6197_Q.json.gz) · [TXT](../../schemes/21x24x24_6197.txt.gz) · [Maple](../../catalogue/maple/21x24x24_rank6197_tensor.mpl.gz) |
| ⟨21,24,30⟩ | **7997** | Q | 7920 | [JSON](../../schemes/21x24x30_m7997_Q.json.gz) · [TXT](../../schemes/21x24x30_7997.txt.gz) · [Maple](../../catalogue/maple/21x24x30_rank7997_tensor.mpl.gz) |
| ⟨21,24,33⟩ | **8717** | Q | 7920 | [JSON](../../schemes/21x24x33_m8717_Q.json.gz) · [TXT](../../schemes/21x24x33_8717.txt.gz) · [Maple](../../catalogue/maple/21x24x33_rank8717_tensor.mpl.gz) |
| ⟨21,26,26⟩ | **7510** | Q | 3432 | [JSON](../../schemes/21x26x26_m7510_Q.json.gz) · [TXT](../../schemes/21x26x26_7510.txt.gz) · [Maple](../../catalogue/maple/21x26x26_rank7510_tensor.mpl.gz) |
| ⟨21,28,33⟩ | **10431** | Q | 8 | [JSON](../../schemes/21x28x33_m10431_Q.json.gz) · [TXT](../../schemes/21x28x33_10431.txt.gz) · [Maple](../../catalogue/maple/21x28x33_rank10431_tensor.mpl.gz) |
| ⟨21,32,32⟩ | **11340** | Q | 24 | [JSON](../../schemes/reduced/21x32x32_m11340_Q.json.gz) · [TXT](../../schemes/reduced/21x32x32_11340.txt.gz) · [Maple](../../catalogue/maple/reduced/21x32x32_rank11340_tensor.mpl.gz) |
| ⟨22,22,30⟩ | **7472** | Q | 5940 | [JSON](../../schemes/22x22x30_m7472_Q.json.gz) · [TXT](../../schemes/22x22x30_7472.txt.gz) · [Maple](../../catalogue/maple/22x22x30_rank7472_tensor.mpl.gz) |
| ⟨22,26,26⟩ | **7610** | Q | 3432 | [JSON](../../schemes/22x26x26_m7610_Q.json.gz) · [TXT](../../schemes/22x26x26_7610.txt.gz) · [Maple](../../catalogue/maple/22x26x26_rank7610_tensor.mpl.gz) |
| ⟨22,32,32⟩ | **11828** | Q | 1008 | [JSON](../../schemes/reduced/22x32x32_m11828_Q.json.gz) · [TXT](../../schemes/reduced/22x32x32_11828.txt.gz) · [Maple](../../catalogue/maple/reduced/22x32x32_rank11828_tensor.mpl.gz) |
| ⟨23,25,25⟩ | **7022** | Q | 6660 | [JSON](../../schemes/23x25x25_m7022_Q.json.gz) · [TXT](../../schemes/23x25x25_7022.txt.gz) · [Maple](../../catalogue/maple/23x25x25_rank7022_tensor.mpl.gz) |
| ⟨23,26,26⟩ | **7736** | Q | 3432 | [JSON](../../schemes/23x26x26_m7736_Q.json.gz) · [TXT](../../schemes/23x26x26_7736.txt.gz) · [Maple](../../catalogue/maple/23x26x26_rank7736_tensor.mpl.gz) |
| ⟨23,26,29⟩ | **9008** | Q | 3432 | [JSON](../../schemes/23x26x29_m9008_Q.json.gz) · [TXT](../../schemes/23x26x29_9008.txt.gz) · [Maple](../../catalogue/maple/23x26x29_rank9008_tensor.mpl.gz) |
| ⟨23,26,35⟩ | **10822** | Q | 3432 | [JSON](../../schemes/23x26x35_m10822_Q.json.gz) · [TXT](../../schemes/23x26x35_10822.txt.gz) · [Maple](../../catalogue/maple/23x26x35_rank10822_tensor.mpl.gz) |
| ⟨23,28,28⟩ | **9265** | Q | 13104 | [JSON](../../schemes/23x28x28_m9265_Q.json.gz) · [TXT](../../schemes/23x28x28_9265.txt.gz) · [Maple](../../catalogue/maple/23x28x28_rank9265_tensor.mpl.gz) |
| ⟨24,28,28⟩ | **9372** | Q | 13104 | [JSON](../../schemes/24x28x28_m9372_Q.json.gz) · [TXT](../../schemes/24x28x28_9372.txt.gz) · [Maple](../../catalogue/maple/24x28x28_rank9372_tensor.mpl.gz) |
| ⟨25,26,34⟩ | **11030** | Q | 17160 | [JSON](../../schemes/25x26x34_m11030_Q.json.gz) · [TXT](../../schemes/25x26x34_11030.txt.gz) · [Maple](../../catalogue/maple/25x26x34_rank11030_tensor.mpl.gz) |
| ⟨25,27,27⟩ | **8682** | Q | 9020 | [JSON](../../schemes/25x27x27_m8682_Q.json.gz) · [TXT](../../schemes/25x27x27_8682.txt.gz) · [Maple](../../catalogue/maple/25x27x27_rank8682_tensor.mpl.gz) |
| ⟨25,27,33⟩ | **11119** | Q | 18040 | [JSON](../../schemes/25x27x33_m11119_Q.json.gz) · [TXT](../../schemes/25x27x33_11119.txt.gz) · [Maple](../../catalogue/maple/25x27x33_rank11119_tensor.mpl.gz) |
| ⟨25,27,36⟩ | **12080** | Q | 35232120 | [JSON](../../schemes/25x27x36_m12080_Q.json.gz) · [TXT](../../schemes/25x27x36_12080.txt.gz) · [Maple](../../catalogue/maple/25x27x36_rank12080_tensor.mpl.gz) |
| ⟨25,28,28⟩ | **9507** | Q | 13104 | [JSON](../../schemes/25x28x28_m9507_Q.json.gz) · [TXT](../../schemes/25x28x28_9507.txt.gz) · [Maple](../../catalogue/maple/25x28x28_rank9507_tensor.mpl.gz) |
| ⟨25,30,30⟩ | **11268** | Q | 16380 | [JSON](../../schemes/25x30x30_m11268_Q.json.gz) · [TXT](../../schemes/25x30x30_11268.txt.gz) · [Maple](../../catalogue/maple/25x30x30_rank11268_tensor.mpl.gz) |
| ⟨25,31,36⟩ | **14289** | Q | 35232120 | [JSON](../../schemes/25x31x36_m14289_Q.json.gz) · [TXT](../../schemes/25x31x36_14289.txt.gz) · [Maple](../../catalogue/maple/25x31x36_rank14289_tensor.mpl.gz) |
| ⟨26,30,30⟩ | **11382** | Q | 16380 | [JSON](../../schemes/26x30x30_m11382_Q.json.gz) · [TXT](../../schemes/26x30x30_11382.txt.gz) · [Maple](../../catalogue/maple/26x30x30_rank11382_tensor.mpl.gz) |
| ⟨27,29,29⟩ | **10582** | Q | 1320 | [JSON](../../schemes/27x29x29_m10582_Q.json.gz) · [TXT](../../schemes/27x29x29_10582.txt.gz) · [Maple](../../catalogue/maple/27x29x29_rank10582_tensor.mpl.gz) |
| ⟨27,29,35⟩ | **13370** | Q | 1320 | [JSON](../../schemes/27x29x35_m13370_Q.json.gz) · [TXT](../../schemes/27x29x35_13370.txt.gz) · [Maple](../../catalogue/maple/27x29x35_rank13370_tensor.mpl.gz) |
| ⟨27,30,30⟩ | **11526** | Q | 16380 | [JSON](../../schemes/27x30x30_m11526_Q.json.gz) · [TXT](../../schemes/27x30x30_11526.txt.gz) · [Maple](../../catalogue/maple/27x30x30_rank11526_tensor.mpl.gz) |
| ⟨27,30,36⟩ | **14366** | Q | 32760 | [JSON](../../schemes/27x30x36_m14366_Q.json.gz) · [TXT](../../schemes/27x30x36_14366.txt.gz) · [Maple](../../catalogue/maple/27x30x36_rank14366_tensor.mpl.gz) |
| ⟨27,32,32⟩ | **13535** | Q | 6720 | [JSON](../../schemes/27x32x32_m13535_Q.json.gz) · [TXT](../../schemes/27x32x32_13535.txt.gz) · [Maple](../../catalogue/maple/27x32x32_rank13535_tensor.mpl.gz) |
| ⟨28,32,32⟩ | **13656** | Q | 6720 | [JSON](../../schemes/28x32x32_m13656_Q.json.gz) · [TXT](../../schemes/28x32x32_13656.txt.gz) · [Maple](../../catalogue/maple/28x32x32_rank13656_tensor.mpl.gz) |
| ⟨29,31,31⟩ | **12738** | Q | 2184 | [JSON](../../schemes/29x31x31_m12738_Q.json.gz) · [TXT](../../schemes/29x31x31_12738.txt.gz) · [Maple](../../catalogue/maple/29x31x31_rank12738_tensor.mpl.gz) |
| ⟨29,32,32⟩ | **13809** | Q | 6720 | [JSON](../../schemes/29x32x32_m13809_Q.json.gz) · [TXT](../../schemes/29x32x32_13809.txt.gz) · [Maple](../../catalogue/maple/29x32x32_rank13809_tensor.mpl.gz) |
| ⟨29,32,33⟩ | **14737** | Q | 6720 | [JSON](../../schemes/29x32x33_m14737_Q.json.gz) · [TXT](../../schemes/29x32x33_14737.txt.gz) · [Maple](../../catalogue/maple/29x32x33_rank14737_tensor.mpl.gz) |
