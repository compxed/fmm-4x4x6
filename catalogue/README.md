# Catalogue of exact matrix products

[By construction](by_method.md) · [All 703 schemes as CSV](results.csv) · [572 changes since bb89c26](changes.csv) · [MMC manifest](../matmulcatalog-index.json) · [Verification](../README.md#verification)

Each format has one current coefficient set in [three encodings](../README.md#coefficient-conventions). Download files ending in `.gz` with the raw download button. The verifier reads them directly. To write ordinary text and Maple files use [the exporter](../construction/encode_blocks.py). Counts measure ordered bilinear products. The comparison columns use the 29 December 2026 snapshots of the Lille index and verified exact noncommutative MMC entries over ℚ. Blank cells fall outside the comparison range. [Source details](../SOURCES.md#comparison-snapshots).

**Here** gives the product count for the linked coefficients. The [CSV](results.csv) retains earlier counts. For rings with 2 invertible, the [187-product](../schemes/4x4x16_m187_Q.json) and [302-product](../schemes/4x4x26_m302_Q.json) alternatives are still available. The two matches and three superseded schemes link to the corresponding external coefficients. No priority claim is implied for other rows.

## Proposed Lille updates

[all.patch](all.patch) covers 676 formats. It omits three superseded counts and 24 formats above 32. [quotients.patch](quotients.patch) covers the 141 [latest results](../construction/quotients/results.csv) in range. The earlier [projected_grids.patch](projected_grids.patch) covers 39 results from the [606-format release](../construction/projected_grids/results.csv). The [two_factor.patch](two_factor.patch) covers the [five schemes based on 184 products](../construction/two_factor/README.md). [blocks.patch](blocks.patch) covers the earlier 434 changes. Each patch applies independently to the [16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). The digest differs from the later web index for 68 listed formats. The CSV gives both counts. Exponents are 3 log(r) / log(mkn) rounded to six decimal places. Historical patches for individual groups correspond to earlier releases. These proposed changes are local to this repository.

From a checkout of the digest at the indicated commit use the following commands with the path to the downloaded patch.

```sh
git apply --check /path/to/quotients.patch
git apply /path/to/quotients.patch
git diff --check
git diff --stat
```

## By smallest dimension

[3 (202)](#dimension-3) · [4 (70)](#dimension-4) · [5 (43)](#dimension-5) · [6 (32)](#dimension-6) · [7 (51)](#dimension-7) · [8 (66)](#dimension-8) · [9 (31)](#dimension-9) · [10 (15)](#dimension-10) · [11 (35)](#dimension-11) · [12 (31)](#dimension-12) · [13 (26)](#dimension-13) · [14 (10)](#dimension-14) · [15 (5)](#dimension-15) · [16 (28)](#dimension-16) · [17 (8)](#dimension-17) · [18 (5)](#dimension-18) · [19 (12)](#dimension-19) · [20 (8)](#dimension-20) · [21 (5)](#dimension-21) · [22 (11)](#dimension-22) · [23 (1)](#dimension-23) · [24 (3)](#dimension-24) · [25 (3)](#dimension-25) · [26 (2)](#dimension-26)

### Dimension 3

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨3,4,9⟩ | 83 | 83 | **80** | Q | 3×4×9 grid | [JSON](../schemes/3x4x9_m80_Q.json) · [TXT](../schemes/3x4x9_80.txt) · [Maple](maple/3x4x9_rank80_tensor.mpl) |
| ⟨3,4,10⟩ | 92 | 92 | **90** | Q | interpolation | [JSON](../schemes/3x4x10_m90_Q.json) · [TXT](../schemes/3x4x10_90.txt) · [Maple](maple/3x4x10_rank90_tensor.mpl) |
| ⟨3,4,11⟩ | 101 | 101 | **100** | Q | 3×4×9 grid | [JSON](../schemes/3x4x11_m100_Q.json) · [TXT](../schemes/3x4x11_100.txt) · [Maple](maple/3x4x11_rank100_tensor.mpl) |
| ⟨3,4,15⟩ | 136 | 136 | **134** | Q | 3×4×9 grid | [JSON](../schemes/3x4x15_m134_Q.json) · [TXT](../schemes/3x4x15_134.txt) · [Maple](maple/3x4x15_rank134_tensor.mpl) |
| ⟨3,4,16⟩ | 146 | 146 | **143** | Q | 3×4×9 grid | [JSON](../schemes/3x4x16_m143_Q.json) · [TXT](../schemes/3x4x16_143.txt) · [Maple](maple/3x4x16_rank143_tensor.mpl) |
| ⟨3,4,19⟩ | 171 | 171 | **170** | Q | 3×4×9 grid | [JSON](../schemes/3x4x19_m170_Q.json) · [TXT](../schemes/3x4x19_170.txt) · [Maple](maple/3x4x19_rank170_tensor.mpl) |
| ⟨3,4,21⟩ | 189 | 189 | **188** | Q | 3×4×9 grid | [JSON](../schemes/3x4x21_m188_Q.json) · [TXT](../schemes/3x4x21_188.txt) · [Maple](maple/3x4x21_rank188_tensor.mpl) |
| ⟨3,4,22⟩ | 199 | 198 | **197** | Q | 3×4×9 grid | [JSON](../schemes/3x4x22_m197_Q.json) · [TXT](../schemes/3x4x22_197.txt) · [Maple](maple/3x4x22_rank197_tensor.mpl) |
| ⟨3,4,23⟩ | 209 | 207 | **206** | Q | 3×4×9 grid | [JSON](../schemes/3x4x23_m206_Q.json) · [TXT](../schemes/3x4x23_206.txt) · [Maple](maple/3x4x23_rank206_tensor.mpl) |
| ⟨3,5,15⟩ | 169 | 169 | **165** | Q | interpolation | [JSON](../schemes/3x5x15_m165_Q.json) · [TXT](../schemes/3x5x15_165.txt) · [Maple](maple/3x5x15_rank165_tensor.mpl) |
| ⟨3,5,24⟩ | 268 | 268 | **264** | ZT | cyclic | [JSON](../schemes/3x5x24_m264_ZT.json) · [TXT](../schemes/3x5x24_264.txt) · [Maple](maple/3x5x24_rank264_tensor.mpl) |
| ⟨3,6,20⟩ | 268 | 268 | **265** | Q | interpolation | [JSON](../schemes/3x6x20_m265_Q.json) · [TXT](../schemes/3x6x20_265.txt) · [Maple](maple/3x6x20_rank265_tensor.mpl) |
| ⟨3,6,21⟩ | 280 | 280 | **273** | Q | interpolation | [JSON](../schemes/3x6x21_m273_Q.json) · [TXT](../schemes/3x6x21_273.txt) · [Maple](maple/3x6x21_rank273_tensor.mpl) |
| ⟨3,6,56⟩ |  |  | **728** | ZT | cyclic | [JSON](../schemes/3x6x56_m728_ZT.json) · [TXT](../schemes/3x6x56_728.txt) · [Maple](maple/3x6x56_rank728_tensor.mpl) |
| ⟨3,7,16⟩ | 251 | 250 | **240** | ZT | cyclic | [JSON](../schemes/3x7x16_m240_ZT.json) · [TXT](../schemes/3x7x16_240.txt) · [Maple](maple/3x7x16_rank240_tensor.mpl) |
| ⟨3,7,25⟩ | 391 | 391 | **381** | ZT | cyclic | [JSON](../schemes/3x7x25_m381_ZT.json) · [TXT](../schemes/3x7x25_381.txt) · [Maple](maple/3x7x25_rank381_tensor.mpl) |
| ⟨3,7,26⟩ | 406 | 406 | **397** | Q | cyclic | [JSON](../schemes/3x7x26_m397_Q.json) · [TXT](../schemes/3x7x26_397.txt) · [Maple](maple/3x7x26_rank397_tensor.mpl) |
| ⟨3,7,27⟩ | 422 | 421 | **411** | Q | interpolation | [JSON](../schemes/3x7x27_m411_Q.json) · [TXT](../schemes/3x7x27_411.txt) · [Maple](maple/3x7x27_rank411_tensor.mpl) |
| ⟨3,7,28⟩ | 438 | 437 | **420** | Q | interpolation | [JSON](../schemes/3x7x28_m420_Q.json) · [TXT](../schemes/3x7x28_420.txt) · [Maple](maple/3x7x28_rank420_tensor.mpl) |
| ⟨3,8,9⟩ | 162 | 162 | **160** | Q | 3×4×9 grid | [JSON](../schemes/3x8x9_m160_Q.json) · [TXT](../schemes/3x8x9_160.txt) · [Maple](maple/3x8x9_rank160_tensor.mpl) |
| ⟨3,8,17⟩ | 304 | 303 | **296** | ZT | elimination | [JSON](../schemes/3x8x17_m296_ZT.json.gz) · [TXT](../schemes/3x8x17_296.txt.gz) · [Maple](maple/3x8x17_rank296_tensor.mpl.gz) |
| ⟨3,8,18⟩ | 322 | 320 | **312** | Q | cube quotient | [JSON](../schemes/3x8x18_m312_Q.json.gz) · [TXT](../schemes/3x8x18_312.txt.gz) · [Maple](maple/3x8x18_rank312_tensor.mpl.gz) |
| ⟨3,8,19⟩ | 340 | 340 | **324** | Q | cube quotient | [JSON](../schemes/3x8x19_m324_Q.json.gz) · [TXT](../schemes/3x8x19_324.txt.gz) · [Maple](maple/3x8x19_rank324_tensor.mpl.gz) |
| ⟨3,8,20⟩ | 359 | 357 | **336** | Q | cube quotient | [JSON](../schemes/3x8x20_m336_Q.json.gz) · [TXT](../schemes/3x8x20_336.txt.gz) · [Maple](maple/3x8x20_rank336_tensor.mpl.gz) |
| ⟨3,8,21⟩ | 376 | 374 | **356** | Q | cube quotient | [JSON](../schemes/3x8x21_m356_Q.json.gz) · [TXT](../schemes/3x8x21_356.txt.gz) · [Maple](maple/3x8x21_rank356_tensor.mpl.gz) |
| ⟨3,8,22⟩ | 394 | 393 | **374** | Q | cube quotient | [JSON](../schemes/3x8x22_m374_Q.json.gz) · [TXT](../schemes/3x8x22_374.txt.gz) · [Maple](maple/3x8x22_rank374_tensor.mpl.gz) |
| ⟨3,8,23⟩ | 411 | 410 | **390** | Q | cube quotient | [JSON](../schemes/3x8x23_m390_Q.json.gz) · [TXT](../schemes/3x8x23_390.txt.gz) · [Maple](maple/3x8x23_rank390_tensor.mpl.gz) |
| ⟨3,8,24⟩ | 428 | 428 | **408** | Q | quotient sum | [JSON](../schemes/3x8x24_m408_Q.json.gz) · [TXT](../schemes/3x8x24_408.txt.gz) · [Maple](maple/3x8x24_rank408_tensor.mpl.gz) |
| ⟨3,8,25⟩ | 447 | 446 | **426** | Q | quotient sum | [JSON](../schemes/3x8x25_m426_Q.json.gz) · [TXT](../schemes/3x8x25_426.txt.gz) · [Maple](maple/3x8x25_rank426_tensor.mpl.gz) |
| ⟨3,8,26⟩ | 466 | 463 | **444** | Q | quotient sum | [JSON](../schemes/3x8x26_m444_Q.json.gz) · [TXT](../schemes/3x8x26_444.txt.gz) · [Maple](maple/3x8x26_rank444_tensor.mpl.gz) |
| ⟨3,8,27⟩ | 483 | 480 | **462** | Q | Latin cube | [JSON](../schemes/3x8x27_m462_Q.json.gz) · [TXT](../schemes/3x8x27_462.txt.gz) · [Maple](maple/3x8x27_rank462_tensor.mpl.gz) |
| ⟨3,8,28⟩ | 501 | 500 | **480** | Q | quotient sum | [JSON](../schemes/3x8x28_m480_Q.json.gz) · [TXT](../schemes/3x8x28_480.txt.gz) · [Maple](maple/3x8x28_rank480_tensor.mpl.gz) |
| ⟨3,8,29⟩ | 518 | 517 | **496** | Q | quotient sum | [JSON](../schemes/3x8x29_m496_Q.json.gz) · [TXT](../schemes/3x8x29_496.txt.gz) · [Maple](maple/3x8x29_rank496_tensor.mpl.gz) |
| ⟨3,8,30⟩ | 536 | 534 | **516** | Q | quotient sum | [JSON](../schemes/3x8x30_m516_Q.json.gz) · [TXT](../schemes/3x8x30_516.txt.gz) · [Maple](maple/3x8x30_rank516_tensor.mpl.gz) |
| ⟨3,8,31⟩ | 554 | 553 | **533** | Q | quotient sum | [JSON](../schemes/3x8x31_m533_Q.json.gz) · [TXT](../schemes/3x8x31_533.txt.gz) · [Maple](maple/3x8x31_rank533_tensor.mpl.gz) |
| ⟨3,8,32⟩ | 573 | 570 | **550** | Q | quotient sum | [JSON](../schemes/3x8x32_m550_Q.json.gz) · [TXT](../schemes/3x8x32_550.txt.gz) · [Maple](maple/3x8x32_rank550_tensor.mpl.gz) |
| ⟨3,9,9⟩ | 183 | 183 | **182** | Q | 3×4×9 grid | [JSON](../schemes/3x9x9_m182_Q.json) · [TXT](../schemes/3x9x9_182.txt) · [Maple](maple/3x9x9_rank182_tensor.mpl) |
| ⟨3,9,11⟩ | 222 | 222 | **221** | Q | 3×4×9 grid | [JSON](../schemes/3x9x11_m221_Q.json) · [TXT](../schemes/3x9x11_221.txt) · [Maple](maple/3x9x11_rank221_tensor.mpl) |
| ⟨3,9,15⟩ | 302 | 302 | **299** | Q | 3×4×9 grid | [JSON](../schemes/3x9x15_m299_Q.json) · [TXT](../schemes/3x9x15_299.txt) · [Maple](maple/3x9x15_rank299_tensor.mpl) |
| ⟨3,9,19⟩ | 381 | 381 | **379** | Q | 3×4×9 grid | [JSON](../schemes/3x9x19_m379_Q.json) · [TXT](../schemes/3x9x19_379.txt) · [Maple](maple/3x9x19_rank379_tensor.mpl) |
| ⟨3,9,20⟩ | 400 | 400 | **396** | Q | quotient sum | [JSON](../schemes/3x9x20_m396_Q.json.gz) · [TXT](../schemes/3x9x20_396.txt.gz) · [Maple](maple/3x9x20_rank396_tensor.mpl.gz) |
| ⟨3,9,28⟩ | 560 | 560 | **553** | Q | 3×4×9 grid | [JSON](../schemes/3x9x28_m553_Q.json) · [TXT](../schemes/3x9x28_553.txt) · [Maple](maple/3x9x28_rank553_tensor.mpl) |
| ⟨3,9,32⟩ | 640 | 640 | **633** | Q | 3×4×9 grid | [JSON](../schemes/3x9x32_m633_Q.json) · [TXT](../schemes/3x9x32_633.txt) · [Maple](maple/3x9x32_rank633_tensor.mpl) |
| ⟨3,10,16⟩ | 355 | 355 | **349** | Q | block sum | [JSON](../schemes/3x10x16_m349_Q.json) · [TXT](../schemes/3x10x16_349.txt) · [Maple](maple/3x10x16_rank349_tensor.mpl) |
| ⟨3,10,20⟩ | 446 | 446 | **436** | Q | quotient sum | [JSON](../schemes/3x10x20_m436_Q.json.gz) · [TXT](../schemes/3x10x20_436.txt.gz) · [Maple](maple/3x10x20_rank436_tensor.mpl.gz) |
| ⟨3,10,21⟩ | 468 | 468 | **461** | Q | 3×4×9 grid | [JSON](../schemes/3x10x21_m461_Q.json) · [TXT](../schemes/3x10x21_461.txt) · [Maple](maple/3x10x21_rank461_tensor.mpl) |
| ⟨3,10,23⟩ | 512 | 512 | **492** | ZT | elimination | [JSON](../schemes/3x10x23_m492_ZT.json.gz) · [TXT](../schemes/3x10x23_492.txt.gz) · [Maple](maple/3x10x23_rank492_tensor.mpl.gz) |
| ⟨3,10,24⟩ | 534 | 534 | **522** | ZT | block sum | [JSON](../schemes/3x10x24_m522_ZT.json.gz) · [TXT](../schemes/3x10x24_522.txt.gz) · [Maple](maple/3x10x24_rank522_tensor.mpl.gz) |
| ⟨3,10,25⟩ | 555 | 555 | **542** | ZT | block sum | [JSON](../schemes/3x10x25_m542_ZT.json.gz) · [TXT](../schemes/3x10x25_542.txt.gz) · [Maple](maple/3x10x25_rank542_tensor.mpl.gz) |
| ⟨3,10,26⟩ | 578 | 578 | **561** | Q | block sum | [JSON](../schemes/3x10x26_m561_Q.json.gz) · [TXT](../schemes/3x10x26_561.txt.gz) · [Maple](maple/3x10x26_rank561_tensor.mpl.gz) |
| ⟨3,10,27⟩ | 600 | 600 | **582** | Q | block sum | [JSON](../schemes/3x10x27_m582_Q.json.gz) · [TXT](../schemes/3x10x27_582.txt.gz) · [Maple](maple/3x10x27_rank582_tensor.mpl.gz) |
| ⟨3,10,28⟩ | 623 | 623 | **606** | ZT | block sum | [JSON](../schemes/3x10x28_m606_ZT.json.gz) · [TXT](../schemes/3x10x28_606.txt.gz) · [Maple](maple/3x10x28_rank606_tensor.mpl.gz) |
| ⟨3,10,29⟩ | 645 | 645 | **626** | Q | block sum | [JSON](../schemes/3x10x29_m626_Q.json.gz) · [TXT](../schemes/3x10x29_626.txt.gz) · [Maple](maple/3x10x29_rank626_tensor.mpl.gz) |
| ⟨3,10,30⟩ | 667 | 667 | **649** | Q | block sum | [JSON](../schemes/3x10x30_m649_Q.json.gz) · [TXT](../schemes/3x10x30_649.txt.gz) · [Maple](maple/3x10x30_rank649_tensor.mpl.gz) |
| ⟨3,10,31⟩ | 689 | 689 | **672** | Q | block sum | [JSON](../schemes/3x10x31_m672_Q.json.gz) · [TXT](../schemes/3x10x31_672.txt.gz) · [Maple](maple/3x10x31_rank672_tensor.mpl.gz) |
| ⟨3,10,32⟩ | 710 | 710 | **692** | Q | block sum | [JSON](../schemes/3x10x32_m692_Q.json.gz) · [TXT](../schemes/3x10x32_692.txt.gz) · [Maple](maple/3x10x32_rank692_tensor.mpl.gz) |
| ⟨3,11,16⟩ | 394 | 393 | **383** | Q | 3×4×9 grid | [JSON](../schemes/3x11x16_m383_Q.json) · [TXT](../schemes/3x11x16_383.txt) · [Maple](maple/3x11x16_rank383_tensor.mpl) |
| ⟨3,11,17⟩ | 419 | 417 | **412** | Q | block sum | [JSON](../schemes/3x11x17_m412_Q.json.gz) · [TXT](../schemes/3x11x17_412.txt.gz) · [Maple](maple/3x11x17_rank412_tensor.mpl.gz) |
| ⟨3,11,18⟩ | 442 | 440 | **432** | Q | quotient sum | [JSON](../schemes/3x11x18_m432_Q.json.gz) · [TXT](../schemes/3x11x18_432.txt.gz) · [Maple](maple/3x11x18_rank432_tensor.mpl.gz) |
| ⟨3,11,19⟩ | 467 | 466 | **453** | Q | quotient sum | [JSON](../schemes/3x11x19_m453_Q.json.gz) · [TXT](../schemes/3x11x19_453.txt.gz) · [Maple](maple/3x11x19_rank453_tensor.mpl.gz) |
| ⟨3,11,20⟩ | 491 | 490 | **471** | Q | quotient sum | [JSON](../schemes/3x11x20_m471_Q.json.gz) · [TXT](../schemes/3x11x20_471.txt.gz) · [Maple](maple/3x11x20_rank471_tensor.mpl.gz) |
| ⟨3,11,21⟩ | 516 | 516 | **499** | Q | quotient sum | [JSON](../schemes/3x11x21_m499_Q.json.gz) · [TXT](../schemes/3x11x21_499.txt.gz) · [Maple](maple/3x11x21_rank499_tensor.mpl.gz) |
| ⟨3,11,22⟩ | 540 | 540 | **523** | Q | quotient sum | [JSON](../schemes/3x11x22_m523_Q.json.gz) · [TXT](../schemes/3x11x22_523.txt.gz) · [Maple](maple/3x11x22_rank523_tensor.mpl.gz) |
| ⟨3,11,23⟩ | 565 | 563 | **546** | Q | quotient sum | [JSON](../schemes/3x11x23_m546_Q.json.gz) · [TXT](../schemes/3x11x23_546.txt.gz) · [Maple](maple/3x11x23_rank546_tensor.mpl.gz) |
| ⟨3,11,24⟩ | 588 | 588 | **552** | ZT | cyclic | [JSON](../schemes/3x11x24_m552_ZT.json) · [TXT](../schemes/3x11x24_552.txt) · [Maple](maple/3x11x24_rank552_tensor.mpl) |
| ⟨3,11,25⟩ | 613 | 613 | **585** | ZT | block sum | [JSON](../schemes/3x11x25_m585_ZT.json) · [TXT](../schemes/3x11x25_585.txt) · [Maple](maple/3x11x25_rank585_tensor.mpl) |
| ⟨3,11,28⟩ | 688 | 686 | **652** | Q | 3×4×9 grid | [JSON](../schemes/3x11x28_m652_Q.json) · [TXT](../schemes/3x11x28_652.txt) · [Maple](maple/3x11x28_rank652_tensor.mpl) |
| ⟨3,12,17⟩ | 454 | 454 | **449** | Q | block sum | [JSON](../schemes/3x12x17_m449_Q.json.gz) · [TXT](../schemes/3x12x17_449.txt.gz) · [Maple](maple/3x12x17_rank449_tensor.mpl.gz) |
| ⟨3,12,18⟩ | 480 | 480 | **472** | Q | quotient sum | [JSON](../schemes/3x12x18_m472_Q.json.gz) · [TXT](../schemes/3x12x18_472.txt.gz) · [Maple](maple/3x12x18_rank472_tensor.mpl.gz) |
| ⟨3,12,19⟩ | 508 | 508 | **494** | Q | quotient sum | [JSON](../schemes/3x12x19_m494_Q.json.gz) · [TXT](../schemes/3x12x19_494.txt.gz) · [Maple](maple/3x12x19_rank494_tensor.mpl.gz) |
| ⟨3,12,20⟩ | 534 | 534 | **516** | Q | quotient sum | [JSON](../schemes/3x12x20_m516_Q.json.gz) · [TXT](../schemes/3x12x20_516.txt.gz) · [Maple](maple/3x12x20_rank516_tensor.mpl.gz) |
| ⟨3,12,21⟩ | 560 | 560 | **544** | Q | quotient sum | [JSON](../schemes/3x12x21_m544_Q.json.gz) · [TXT](../schemes/3x12x21_544.txt.gz) · [Maple](maple/3x12x21_rank544_tensor.mpl.gz) |
| ⟨3,12,22⟩ | 588 | 588 | **571** | Q | quotient sum | [JSON](../schemes/3x12x22_m571_Q.json.gz) · [TXT](../schemes/3x12x22_571.txt.gz) · [Maple](maple/3x12x22_rank571_tensor.mpl.gz) |
| ⟨3,12,23⟩ | 614 | 614 | **596** | Q | quotient sum | [JSON](../schemes/3x12x23_m596_Q.json.gz) · [TXT](../schemes/3x12x23_596.txt.gz) · [Maple](maple/3x12x23_rank596_tensor.mpl.gz) |
| ⟨3,12,24⟩ | 640 | 640 | **622** | Q | quotient sum | [JSON](../schemes/3x12x24_m622_Q.json.gz) · [TXT](../schemes/3x12x24_622.txt.gz) · [Maple](maple/3x12x24_rank622_tensor.mpl.gz) |
| ⟨3,12,25⟩ | 668 | 668 | **649** | Q | quotient sum | [JSON](../schemes/3x12x25_m649_Q.json.gz) · [TXT](../schemes/3x12x25_649.txt.gz) · [Maple](maple/3x12x25_rank649_tensor.mpl.gz) |
| ⟨3,12,26⟩ | 694 | 694 | **676** | Q | quotient sum | [JSON](../schemes/3x12x26_m676_Q.json.gz) · [TXT](../schemes/3x12x26_676.txt.gz) · [Maple](maple/3x12x26_rank676_tensor.mpl.gz) |
| ⟨3,12,27⟩ | 720 | 720 | **702** | Q | Latin cube | [JSON](../schemes/3x12x27_m702_Q.json.gz) · [TXT](../schemes/3x12x27_702.txt.gz) · [Maple](maple/3x12x27_rank702_tensor.mpl.gz) |
| ⟨3,12,28⟩ | 748 | 748 | **729** | Q | quotient sum | [JSON](../schemes/3x12x28_m729_Q.json.gz) · [TXT](../schemes/3x12x28_729.txt.gz) · [Maple](maple/3x12x28_rank729_tensor.mpl.gz) |
| ⟨3,12,29⟩ | 774 | 774 | **756** | Q | quotient sum | [JSON](../schemes/3x12x29_m756_Q.json.gz) · [TXT](../schemes/3x12x29_756.txt.gz) · [Maple](maple/3x12x29_rank756_tensor.mpl.gz) |
| ⟨3,12,30⟩ | 800 | 800 | **782** | Q | Latin cube | [JSON](../schemes/3x12x30_m782_Q.json.gz) · [TXT](../schemes/3x12x30_782.txt.gz) · [Maple](maple/3x12x30_rank782_tensor.mpl.gz) |
| ⟨3,12,31⟩ | 828 | 828 | **809** | Q | quotient sum | [JSON](../schemes/3x12x31_m809_Q.json.gz) · [TXT](../schemes/3x12x31_809.txt.gz) · [Maple](maple/3x12x31_rank809_tensor.mpl.gz) |
| ⟨3,13,17⟩ | 493 | 493 | **486** | Q | block sum | [JSON](../schemes/3x13x17_m486_Q.json.gz) · [TXT](../schemes/3x13x17_486.txt.gz) · [Maple](maple/3x13x17_rank486_tensor.mpl.gz) |
| ⟨3,13,18⟩ | 520 | 520 | **512** | Q | quotient sum | [JSON](../schemes/3x13x18_m512_Q.json.gz) · [TXT](../schemes/3x13x18_512.txt.gz) · [Maple](maple/3x13x18_rank512_tensor.mpl.gz) |
| ⟨3,13,19⟩ | 551 | 551 | **536** | Q | quotient sum | [JSON](../schemes/3x13x19_m536_Q.json.gz) · [TXT](../schemes/3x13x19_536.txt.gz) · [Maple](maple/3x13x19_rank536_tensor.mpl.gz) |
| ⟨3,13,20⟩ | 580 | 580 | **559** | Q | quotient sum | [JSON](../schemes/3x13x20_m559_Q.json.gz) · [TXT](../schemes/3x13x20_559.txt.gz) · [Maple](maple/3x13x20_rank559_tensor.mpl.gz) |
| ⟨3,13,21⟩ | 609 | 609 | **589** | Q | quotient sum | [JSON](../schemes/3x13x21_m589_Q.json.gz) · [TXT](../schemes/3x13x21_589.txt.gz) · [Maple](maple/3x13x21_rank589_tensor.mpl.gz) |
| ⟨3,13,22⟩ | 637 | 637 | **618** | Q | quotient sum | [JSON](../schemes/3x13x22_m618_Q.json.gz) · [TXT](../schemes/3x13x22_618.txt.gz) · [Maple](maple/3x13x22_rank618_tensor.mpl.gz) |
| ⟨3,13,23⟩ | 666 | 666 | **645** | Q | quotient sum | [JSON](../schemes/3x13x23_m645_Q.json.gz) · [TXT](../schemes/3x13x23_645.txt.gz) · [Maple](maple/3x13x23_rank645_tensor.mpl.gz) |
| ⟨3,13,25⟩ | 723 | 723 | **705** | Q | quotient sum | [JSON](../schemes/3x13x25_m705_Q.json.gz) · [TXT](../schemes/3x13x25_705.txt.gz) · [Maple](maple/3x13x25_rank705_tensor.mpl.gz) |
| ⟨3,13,26⟩ | 753 | 753 | **733** | Q | quotient sum | [JSON](../schemes/3x13x26_m733_Q.json.gz) · [TXT](../schemes/3x13x26_733.txt.gz) · [Maple](maple/3x13x26_rank733_tensor.mpl.gz) |
| ⟨3,14,15⟩ | 469 | 468 | ~~464~~<br>[Superseded by 462](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Z/3x14x15_m462_Z.json) | Q | 3×4×9 grid | [JSON](../schemes/3x14x15_m464_Q.json) · [TXT](../schemes/3x14x15_464.txt) · [Maple](maple/3x14x15_rank464_tensor.mpl) |
| ⟨3,14,20⟩ | 624 | 623 | **601** | Q | quotient sum | [JSON](../schemes/3x14x20_m601_Q.json.gz) · [TXT](../schemes/3x14x20_601.txt.gz) · [Maple](maple/3x14x20_rank601_tensor.mpl.gz) |
| ⟨3,14,21⟩ | 655 | 654 | **629** | Q | quotient sum | [JSON](../schemes/3x14x21_m629_Q.json.gz) · [TXT](../schemes/3x14x21_629.txt.gz) · [Maple](maple/3x14x21_rank629_tensor.mpl.gz) |
| ⟨3,14,22⟩ | 686 | 686 | **665** | Q | quotient sum | [JSON](../schemes/3x14x22_m665_Q.json.gz) · [TXT](../schemes/3x14x22_665.txt.gz) · [Maple](maple/3x14x22_rank665_tensor.mpl.gz) |
| ⟨3,14,23⟩ | 718 | 717 | **693** | Q | quotient sum | [JSON](../schemes/3x14x23_m693_Q.json.gz) · [TXT](../schemes/3x14x23_693.txt.gz) · [Maple](maple/3x14x23_rank693_tensor.mpl.gz) |
| ⟨3,14,25⟩ | 780 | 778 | **753** | Q | quotient sum | [JSON](../schemes/3x14x25_m753_Q.json.gz) · [TXT](../schemes/3x14x25_753.txt.gz) · [Maple](maple/3x14x25_rank753_tensor.mpl.gz) |
| ⟨3,14,31⟩ | 967 | 966 | **912** | ZT | elimination | [JSON](../schemes/3x14x31_m912_ZT.json.gz) · [TXT](../schemes/3x14x31_912.txt.gz) · [Maple](maple/3x14x31_rank912_tensor.mpl.gz) |
| ⟨3,14,32⟩ | 998 | 996 | **954** | ZT | block sum | [JSON](../schemes/3x14x32_m954_ZT.json.gz) · [TXT](../schemes/3x14x32_954.txt.gz) · [Maple](maple/3x14x32_rank954_tensor.mpl.gz) |
| ⟨3,15,17⟩ | 569 | 568 | **557** | ZT | block sum | [JSON](../schemes/3x15x17_m557_ZT.json.gz) · [TXT](../schemes/3x15x17_557.txt.gz) · [Maple](maple/3x15x17_rank557_tensor.mpl.gz) |
| ⟨3,15,18⟩ | 600 | 598 | **587** | Q | quotient sum | [JSON](../schemes/3x15x18_m587_Q.json.gz) · [TXT](../schemes/3x15x18_587.txt.gz) · [Maple](maple/3x15x18_rank587_tensor.mpl.gz) |
| ⟨3,15,19⟩ | 635 | 629 | **613** | Q | quotient sum | [JSON](../schemes/3x15x19_m613_Q.json.gz) · [TXT](../schemes/3x15x19_613.txt.gz) · [Maple](maple/3x15x19_rank613_tensor.mpl.gz) |
| ⟨3,15,20⟩ | 668 | 660 | **639** | Q | quotient sum | [JSON](../schemes/3x15x20_m639_Q.json.gz) · [TXT](../schemes/3x15x20_639.txt.gz) · [Maple](maple/3x15x20_rank639_tensor.mpl.gz) |
| ⟨3,15,21⟩ | 702 | 695 | **675** | Q | quotient sum | [JSON](../schemes/3x15x21_m675_Q.json.gz) · [TXT](../schemes/3x15x21_675.txt.gz) · [Maple](maple/3x15x21_rank675_tensor.mpl.gz) |
| ⟨3,15,22⟩ | 734 | 730 | **708** | Q | quotient sum | [JSON](../schemes/3x15x22_m708_Q.json.gz) · [TXT](../schemes/3x15x22_708.txt.gz) · [Maple](maple/3x15x22_rank708_tensor.mpl.gz) |
| ⟨3,15,23⟩ | 769 | 763 | **741** | Q | quotient sum | [JSON](../schemes/3x15x23_m741_Q.json.gz) · [TXT](../schemes/3x15x23_741.txt.gz) · [Maple](maple/3x15x23_rank741_tensor.mpl.gz) |
| ⟨3,15,25⟩ | 835 | 829 | **804** | Q | quotient sum | [JSON](../schemes/3x15x25_m804_Q.json.gz) · [TXT](../schemes/3x15x25_804.txt.gz) · [Maple](maple/3x15x25_rank804_tensor.mpl.gz) |
| ⟨3,15,28⟩ | 934 | 927 | **900** | Q | 3×4×9 grid | [JSON](../schemes/3x15x28_m900_Q.json) · [TXT](../schemes/3x15x28_900.txt) · [Maple](maple/3x15x28_rank900_tensor.mpl) |
| ⟨3,15,31⟩ | 1035 | 1029 | **989** | ZT | cyclic | [JSON](../schemes/3x15x31_m989_ZT.json) · [TXT](../schemes/3x15x31_989.txt) · [Maple](maple/3x15x31_rank989_tensor.mpl) |
| ⟨3,15,32⟩ | 1068 | 1053 | **992** | ZT | cyclic | [JSON](../schemes/3x15x32_m992_ZT.json) · [TXT](../schemes/3x15x32_992.txt) · [Maple](maple/3x15x32_rank992_tensor.mpl) |
| ⟨3,16,18⟩ | 640 | 639 | **623** | Q | 3×4×9 grid | [JSON](../schemes/3x16x18_m623_Q.json) · [TXT](../schemes/3x16x18_623.txt) · [Maple](maple/3x16x18_rank623_tensor.mpl) |
| ⟨3,16,19⟩ | 675 | 672 | **648** | Q | quotient sum | [JSON](../schemes/3x16x19_m648_Q.json.gz) · [TXT](../schemes/3x16x19_648.txt.gz) · [Maple](maple/3x16x19_rank648_tensor.mpl.gz) |
| ⟨3,16,20⟩ | 710 | 707 | **672** | Q | quotient sum | [JSON](../schemes/3x16x20_m672_Q.json.gz) · [TXT](../schemes/3x16x20_672.txt.gz) · [Maple](maple/3x16x20_rank672_tensor.mpl.gz) |
| ⟨3,16,21⟩ | 748 | 744 | **712** | Q | quotient sum | [JSON](../schemes/3x16x21_m712_Q.json.gz) · [TXT](../schemes/3x16x21_712.txt.gz) · [Maple](maple/3x16x21_rank712_tensor.mpl.gz) |
| ⟨3,16,22⟩ | 783 | 778 | **748** | Q | quotient sum | [JSON](../schemes/3x16x22_m748_Q.json.gz) · [TXT](../schemes/3x16x22_748.txt.gz) · [Maple](maple/3x16x22_rank748_tensor.mpl.gz) |
| ⟨3,16,23⟩ | 819 | 813 | **780** | Q | quotient sum | [JSON](../schemes/3x16x23_m780_Q.json.gz) · [TXT](../schemes/3x16x23_780.txt.gz) · [Maple](maple/3x16x23_rank780_tensor.mpl.gz) |
| ⟨3,16,24⟩ | 854 | 850 | **815** | Q | quotient sum | [JSON](../schemes/3x16x24_m815_Q.json.gz) · [TXT](../schemes/3x16x24_815.txt.gz) · [Maple](maple/3x16x24_rank815_tensor.mpl.gz) |
| ⟨3,16,25⟩ | 889 | 880 | **852** | Q | quotient sum | [JSON](../schemes/3x16x25_m852_Q.json.gz) · [TXT](../schemes/3x16x25_852.txt.gz) · [Maple](maple/3x16x25_rank852_tensor.mpl.gz) |
| ⟨3,16,26⟩ | 924 | 921 | **886** | Q | quotient sum | [JSON](../schemes/3x16x26_m886_Q.json.gz) · [TXT](../schemes/3x16x26_886.txt.gz) · [Maple](maple/3x16x26_rank886_tensor.mpl.gz) |
| ⟨3,16,27⟩ | 960 | 956 | **912** | Q | quotient sum | [JSON](../schemes/3x16x27_m912_Q.json.gz) · [TXT](../schemes/3x16x27_912.txt.gz) · [Maple](maple/3x16x27_rank912_tensor.mpl.gz) |
| ⟨3,16,28⟩ | 995 | 989 | **952** | Q | quotient sum | [JSON](../schemes/3x16x28_m952_Q.json.gz) · [TXT](../schemes/3x16x28_952.txt.gz) · [Maple](maple/3x16x28_rank952_tensor.mpl.gz) |
| ⟨3,16,29⟩ | 1030 | 1025 | **988** | Q | quotient sum | [JSON](../schemes/3x16x29_m988_Q.json.gz) · [TXT](../schemes/3x16x29_988.txt.gz) · [Maple](maple/3x16x29_rank988_tensor.mpl.gz) |
| ⟨3,16,30⟩ | 1065 | 1053 | **1020** | Q | quotient sum | [JSON](../schemes/3x16x30_m1020_Q.json.gz) · [TXT](../schemes/3x16x30_1020.txt.gz) · [Maple](maple/3x16x30_rank1020_tensor.mpl.gz) |
| ⟨3,16,31⟩ | 1103 | 1091 | **1055** | Q | quotient sum | [JSON](../schemes/3x16x31_m1055_Q.json.gz) · [TXT](../schemes/3x16x31_1055.txt.gz) · [Maple](maple/3x16x31_rank1055_tensor.mpl.gz) |
| ⟨3,17,17⟩ | 645 | 644 | **637** | Q | block sum | [JSON](../schemes/3x17x17_m637_Q.json.gz) · [TXT](../schemes/3x17x17_637.txt.gz) · [Maple](maple/3x17x17_rank637_tensor.mpl.gz) |
| ⟨3,17,19⟩ | 720 | 720 | **703** | Q | quotient sum | [JSON](../schemes/3x17x19_m703_Q.json.gz) · [TXT](../schemes/3x17x19_703.txt.gz) · [Maple](maple/3x17x19_rank703_tensor.mpl.gz) |
| ⟨3,17,20⟩ | 758 | 754 | **732** | Q | quotient sum | [JSON](../schemes/3x17x20_m732_Q.json.gz) · [TXT](../schemes/3x17x20_732.txt.gz) · [Maple](maple/3x17x20_rank732_tensor.mpl.gz) |
| ⟨3,17,21⟩ | 795 | 794 | **772** | Q | quotient sum | [JSON](../schemes/3x17x21_m772_Q.json.gz) · [TXT](../schemes/3x17x21_772.txt.gz) · [Maple](maple/3x17x21_rank772_tensor.mpl.gz) |
| ⟨3,17,22⟩ | 833 | 832 | **814** | Q | quotient sum | [JSON](../schemes/3x17x22_m814_Q.json.gz) · [TXT](../schemes/3x17x22_814.txt.gz) · [Maple](maple/3x17x22_rank814_tensor.mpl.gz) |
| ⟨3,17,23⟩ | 872 | 865 | **843** | ZT | block sum | [JSON](../schemes/3x17x23_m843_ZT.json.gz) · [TXT](../schemes/3x17x23_843.txt.gz) · [Maple](maple/3x17x23_rank843_tensor.mpl.gz) |
| ⟨3,17,31⟩ | 1174 | 1168 | **1121** | Q | block sum | [JSON](../schemes/3x17x31_m1121_Q.json.gz) · [TXT](../schemes/3x17x31_1121.txt.gz) · [Maple](maple/3x17x31_rank1121_tensor.mpl.gz) |
| ⟨3,18,18⟩ | 720 | 716 | **707** | Q | quotient sum | [JSON](../schemes/3x18x18_m707_Q.json.gz) · [TXT](../schemes/3x18x18_707.txt.gz) · [Maple](maple/3x18x18_rank707_tensor.mpl.gz) |
| ⟨3,18,19⟩ | 760 | 756 | **742** | Q | quotient sum | [JSON](../schemes/3x18x19_m742_Q.json.gz) · [TXT](../schemes/3x18x19_742.txt.gz) · [Maple](maple/3x18x19_rank742_tensor.mpl.gz) |
| ⟨3,18,20⟩ | 800 | 786 | **772** | Q | quotient sum | [JSON](../schemes/3x18x20_m772_Q.json.gz) · [TXT](../schemes/3x18x20_772.txt.gz) · [Maple](maple/3x18x20_rank772_tensor.mpl.gz) |
| ⟨3,18,21⟩ | 840 | 836 | **817** | Q | quotient sum | [JSON](../schemes/3x18x21_m817_Q.json.gz) · [TXT](../schemes/3x18x21_817.txt.gz) · [Maple](maple/3x18x21_rank817_tensor.mpl.gz) |
| ⟨3,18,22⟩ | 880 | 876 | **857** | Q | quotient sum | [JSON](../schemes/3x18x22_m857_Q.json.gz) · [TXT](../schemes/3x18x22_857.txt.gz) · [Maple](maple/3x18x22_rank857_tensor.mpl.gz) |
| ⟨3,18,23⟩ | 920 | 906 | **882** | Q | quotient sum | [JSON](../schemes/3x18x23_m882_Q.json.gz) · [TXT](../schemes/3x18x23_882.txt.gz) · [Maple](maple/3x18x23_rank882_tensor.mpl.gz) |
| ⟨3,18,26⟩ | 1040 | 1026 | **1002** | Q | quotient sum | [JSON](../schemes/3x18x26_m1002_Q.json.gz) · [TXT](../schemes/3x18x26_1002.txt.gz) · [Maple](maple/3x18x26_rank1002_tensor.mpl.gz) |
| ⟨3,18,28⟩ | 1120 | 1103 | **1072** | Q | 3×4×9 grid | [JSON](../schemes/3x18x28_m1072_Q.json) · [TXT](../schemes/3x18x28_1072.txt) · [Maple](maple/3x18x28_rank1072_tensor.mpl) |
| ⟨3,18,31⟩ | 1240 | 1223 | **1189** | Q | block sum | [JSON](../schemes/3x18x31_m1189_Q.json.gz) · [TXT](../schemes/3x18x31_1189.txt.gz) · [Maple](maple/3x18x31_rank1189_tensor.mpl.gz) |
| ⟨3,19,19⟩ | 804 | 795 | **777** | Q | quotient sum | [JSON](../schemes/3x19x19_m777_Q.json.gz) · [TXT](../schemes/3x19x19_777.txt.gz) · [Maple](maple/3x19x19_rank777_tensor.mpl.gz) |
| ⟨3,19,20⟩ | 845 | 832 | **807** | Q | quotient sum | [JSON](../schemes/3x19x20_m807_Q.json.gz) · [TXT](../schemes/3x19x20_807.txt.gz) · [Maple](maple/3x19x20_rank807_tensor.mpl.gz) |
| ⟨3,19,21⟩ | 888 | 883 | **855** | Q | quotient sum | [JSON](../schemes/3x19x21_m855_Q.json.gz) · [TXT](../schemes/3x19x21_855.txt.gz) · [Maple](maple/3x19x21_rank855_tensor.mpl.gz) |
| ⟨3,19,22⟩ | 929 | 924 | **897** | Q | quotient sum | [JSON](../schemes/3x19x22_m897_Q.json.gz) · [TXT](../schemes/3x19x22_897.txt.gz) · [Maple](maple/3x19x22_rank897_tensor.mpl.gz) |
| ⟨3,19,23⟩ | 972 | 961 | **936** | Q | quotient sum | [JSON](../schemes/3x19x23_m936_Q.json.gz) · [TXT](../schemes/3x19x23_936.txt.gz) · [Maple](maple/3x19x23_rank936_tensor.mpl.gz) |
| ⟨3,19,24⟩ | 1014 | 991 | **960** | Q | quotient sum | [JSON](../schemes/3x19x24_m960_Q.json.gz) · [TXT](../schemes/3x19x24_960.txt.gz) · [Maple](maple/3x19x24_rank960_tensor.mpl.gz) |
| ⟨3,19,25⟩ | 1056 | 1045 | **1011** | Q | quotient sum | [JSON](../schemes/3x19x25_m1011_Q.json.gz) · [TXT](../schemes/3x19x25_1011.txt.gz) · [Maple](maple/3x19x25_rank1011_tensor.mpl.gz) |
| ⟨3,19,26⟩ | 1098 | 1086 | **1051** | Q | quotient sum | [JSON](../schemes/3x19x26_m1051_Q.json.gz) · [TXT](../schemes/3x19x26_1051.txt.gz) · [Maple](maple/3x19x26_rank1051_tensor.mpl.gz) |
| ⟨3,19,27⟩ | 1141 | 1120 | **1089** | Q | quotient sum | [JSON](../schemes/3x19x27_m1089_Q.json.gz) · [TXT](../schemes/3x19x27_1089.txt.gz) · [Maple](maple/3x19x27_rank1089_tensor.mpl.gz) |
| ⟨3,19,28⟩ | 1183 | 1162 | **1130** | Q | quotient sum | [JSON](../schemes/3x19x28_m1130_Q.json.gz) · [TXT](../schemes/3x19x28_1130.txt.gz) · [Maple](maple/3x19x28_rank1130_tensor.mpl.gz) |
| ⟨3,19,29⟩ | 1226 | 1204 | **1172** | Q | quotient sum | [JSON](../schemes/3x19x29_m1172_Q.json.gz) · [TXT](../schemes/3x19x29_1172.txt.gz) · [Maple](maple/3x19x29_rank1172_tensor.mpl.gz) |
| ⟨3,19,30⟩ | 1265 | 1245 | **1214** | Q | quotient sum | [JSON](../schemes/3x19x30_m1214_Q.json.gz) · [TXT](../schemes/3x19x30_1214.txt.gz) · [Maple](maple/3x19x30_rank1214_tensor.mpl.gz) |
| ⟨3,19,31⟩ | 1310 | 1288 | **1249** | Q | quotient sum | [JSON](../schemes/3x19x31_m1249_Q.json.gz) · [TXT](../schemes/3x19x31_1249.txt.gz) · [Maple](maple/3x19x31_rank1249_tensor.mpl.gz) |
| ⟨3,20,20⟩ | 890 | 878 | **852** | Q | quotient sum | [JSON](../schemes/3x20x20_m852_Q.json.gz) · [TXT](../schemes/3x20x20_852.txt.gz) · [Maple](maple/3x20x20_rank852_tensor.mpl.gz) |
| ⟨3,20,21⟩ | 934 | 921 | **895** | Q | quotient sum | [JSON](../schemes/3x20x21_m895_Q.json.gz) · [TXT](../schemes/3x20x21_895.txt.gz) · [Maple](maple/3x20x21_rank895_tensor.mpl.gz) |
| ⟨3,20,22⟩ | 978 | 960 | **937** | Q | quotient sum | [JSON](../schemes/3x20x22_m937_Q.json.gz) · [TXT](../schemes/3x20x22_937.txt.gz) · [Maple](maple/3x20x22_rank937_tensor.mpl.gz) |
| ⟨3,20,23⟩ | 1019 | 999 | **975** | Q | quotient sum | [JSON](../schemes/3x20x23_m975_Q.json.gz) · [TXT](../schemes/3x20x23_975.txt.gz) · [Maple](maple/3x20x23_rank975_tensor.mpl.gz) |
| ⟨3,20,24⟩ | 1052 | 1038 | **1008** | Q | quotient sum | [JSON](../schemes/3x20x24_m1008_Q.json.gz) · [TXT](../schemes/3x20x24_1008.txt.gz) · [Maple](maple/3x20x24_rank1008_tensor.mpl.gz) |
| ⟨3,20,25⟩ | 1100 | 1095 | **1068** | Q | quotient sum | [JSON](../schemes/3x20x25_m1068_Q.json.gz) · [TXT](../schemes/3x20x25_1068.txt.gz) · [Maple](maple/3x20x25_rank1068_tensor.mpl.gz) |
| ⟨3,20,26⟩ | 1152 | 1132 | **1108** | Q | quotient sum | [JSON](../schemes/3x20x26_m1108_Q.json.gz) · [TXT](../schemes/3x20x26_1108.txt.gz) · [Maple](maple/3x20x26_rank1108_tensor.mpl.gz) |
| ⟨3,20,27⟩ | 1187 | 1173 | **1143** | Q | quotient sum | [JSON](../schemes/3x20x27_m1143_Q.json.gz) · [TXT](../schemes/3x20x27_1143.txt.gz) · [Maple](maple/3x20x27_rank1143_tensor.mpl.gz) |
| ⟨3,20,28⟩ | 1230 | 1218 | **1188** | Q | quotient sum | [JSON](../schemes/3x20x28_m1188_Q.json.gz) · [TXT](../schemes/3x20x28_1188.txt.gz) · [Maple](maple/3x20x28_rank1188_tensor.mpl.gz) |
| ⟨3,20,29⟩ | 1276 | 1261 | **1231** | Q | quotient sum | [JSON](../schemes/3x20x29_m1231_Q.json.gz) · [TXT](../schemes/3x20x29_1231.txt.gz) · [Maple](maple/3x20x29_rank1231_tensor.mpl.gz) |
| ⟨3,20,30⟩ | 1300 | 1300 | **1273** | Q | quotient sum | [JSON](../schemes/3x20x30_m1273_Q.json.gz) · [TXT](../schemes/3x20x30_1273.txt.gz) · [Maple](maple/3x20x30_rank1273_tensor.mpl.gz) |
| ⟨3,20,31⟩ | 1360 | 1351 | **1311** | Q | quotient sum | [JSON](../schemes/3x20x31_m1311_Q.json.gz) · [TXT](../schemes/3x20x31_1311.txt.gz) · [Maple](maple/3x20x31_rank1311_tensor.mpl.gz) |
| ⟨3,20,32⟩ | 1400 | 1391 | **1344** | Q | quotient sum | [JSON](../schemes/3x20x32_m1344_Q.json.gz) · [TXT](../schemes/3x20x32_1344.txt.gz) · [Maple](maple/3x20x32_rank1344_tensor.mpl.gz) |
| ⟨3,21,21⟩ | 969 | 969 | **945** | Q | quotient sum | [JSON](../schemes/3x21x21_m945_Q.json.gz) · [TXT](../schemes/3x21x21_945.txt.gz) · [Maple](maple/3x21x21_rank945_tensor.mpl.gz) |
| ⟨3,21,22⟩ | 1028 | 1006 | **985** | Q | quotient sum | [JSON](../schemes/3x21x22_m985_Q.json.gz) · [TXT](../schemes/3x21x22_985.txt.gz) · [Maple](maple/3x21x22_rank985_tensor.mpl.gz) |
| ⟨3,21,23⟩ | 1074 | 1049 | **1031** | Q | quotient sum | [JSON](../schemes/3x21x23_m1031_Q.json.gz) · [TXT](../schemes/3x21x23_1031.txt.gz) · [Maple](maple/3x21x23_rank1031_tensor.mpl.gz) |
| ⟨3,21,24⟩ | 1112 | 1083 | **1068** | Q | quotient sum | [JSON](../schemes/3x21x24_m1068_Q.json.gz) · [TXT](../schemes/3x21x24_1068.txt.gz) · [Maple](maple/3x21x24_rank1068_tensor.mpl.gz) |
| ⟨3,21,25⟩ | 1158 | 1145 | **1127** | ZT | block sum | [JSON](../schemes/3x21x25_m1127_ZT.json.gz) · [TXT](../schemes/3x21x25_1127.txt.gz) · [Maple](maple/3x21x25_rank1127_tensor.mpl.gz) |
| ⟨3,21,26⟩ | 1205 | 1188 | **1168** | Q | block sum | [JSON](../schemes/3x21x26_m1168_Q.json.gz) · [TXT](../schemes/3x21x26_1168.txt.gz) · [Maple](maple/3x21x26_rank1168_tensor.mpl.gz) |
| ⟨3,21,27⟩ | 1249 | 1226 | **1210** | Q | block sum | [JSON](../schemes/3x21x27_m1210_Q.json.gz) · [TXT](../schemes/3x21x27_1210.txt.gz) · [Maple](maple/3x21x27_rank1210_tensor.mpl.gz) |
| ⟨3,21,28⟩ | 1292 | 1272 | **1251** | Q | quotient sum | [JSON](../schemes/3x21x28_m1251_Q.json.gz) · [TXT](../schemes/3x21x28_1251.txt.gz) · [Maple](maple/3x21x28_rank1251_tensor.mpl.gz) |
| ⟨3,21,29⟩ | 1345 | 1319 | **1301** | Q | quotient sum | [JSON](../schemes/3x21x29_m1301_Q.json.gz) · [TXT](../schemes/3x21x29_1301.txt.gz) · [Maple](maple/3x21x29_rank1301_tensor.mpl.gz) |
| ⟨3,21,30⟩ | 1390 | 1363 | **1341** | Q | quotient sum | [JSON](../schemes/3x21x30_m1341_Q.json.gz) · [TXT](../schemes/3x21x30_1341.txt.gz) · [Maple](maple/3x21x30_rank1341_tensor.mpl.gz) |
| ⟨3,21,31⟩ | 1435 | 1412 | **1381** | Q | block sum | [JSON](../schemes/3x21x31_m1381_Q.json.gz) · [TXT](../schemes/3x21x31_1381.txt.gz) · [Maple](maple/3x21x31_rank1381_tensor.mpl.gz) |
| ⟨3,22,22⟩ | 1077 | 1049 | **1039** | Q | quotient sum | [JSON](../schemes/3x22x22_m1039_Q.json.gz) · [TXT](../schemes/3x22x22_1039.txt.gz) · [Maple](maple/3x22x22_rank1039_tensor.mpl.gz) |
| ⟨3,22,23⟩ | 1126 | 1109 | **1082** | Q | quotient sum | [JSON](../schemes/3x22x23_m1082_Q.json.gz) · [TXT](../schemes/3x22x23_1082.txt.gz) · [Maple](maple/3x22x23_rank1082_tensor.mpl.gz) |
| ⟨3,22,28⟩ | 1365 | 1331 | **1301** | Q | 3×4×9 grid | [JSON](../schemes/3x22x28_m1301_Q.json) · [TXT](../schemes/3x22x28_1301.txt) · [Maple](maple/3x22x28_rank1301_tensor.mpl) |
| ⟨3,23,23⟩ | 1174 | 1139 | **1131** | Q | quotient sum | [JSON](../schemes/3x23x23_m1131_Q.json.gz) · [TXT](../schemes/3x23x23_1131.txt.gz) · [Maple](maple/3x23x23_rank1131_tensor.mpl.gz) |
| ⟨3,23,24⟩ | 1212 | 1198 | **1168** | Q | quotient sum | [JSON](../schemes/3x23x24_m1168_Q.json.gz) · [TXT](../schemes/3x23x24_1168.txt.gz) · [Maple](maple/3x23x24_rank1168_tensor.mpl.gz) |
| ⟨3,23,25⟩ | 1269 | 1254 | **1230** | Q | quotient sum | [JSON](../schemes/3x23x25_m1230_Q.json.gz) · [TXT](../schemes/3x23x25_1230.txt.gz) · [Maple](maple/3x23x25_rank1230_tensor.mpl.gz) |
| ⟨3,23,26⟩ | 1327 | 1295 | **1272** | Q | quotient sum | [JSON](../schemes/3x23x26_m1272_Q.json.gz) · [TXT](../schemes/3x23x26_1272.txt.gz) · [Maple](maple/3x23x26_rank1272_tensor.mpl.gz) |
| ⟨3,23,27⟩ | 1368 | 1346 | **1323** | Q | quotient sum | [JSON](../schemes/3x23x27_m1323_Q.json.gz) · [TXT](../schemes/3x23x27_1323.txt.gz) · [Maple](maple/3x23x27_rank1323_tensor.mpl.gz) |
| ⟨3,23,28⟩ | 1419 | 1396 | **1365** | Q | quotient sum | [JSON](../schemes/3x23x28_m1365_Q.json.gz) · [TXT](../schemes/3x23x28_1365.txt.gz) · [Maple](maple/3x23x28_rank1365_tensor.mpl.gz) |
| ⟨3,23,29⟩ | 1471 | 1447 | **1421** | Q | quotient sum | [JSON](../schemes/3x23x29_m1421_Q.json.gz) · [TXT](../schemes/3x23x29_1421.txt.gz) · [Maple](maple/3x23x29_rank1421_tensor.mpl.gz) |
| ⟨3,23,30⟩ | 1500 | 1498 | **1467** | Q | quotient sum | [JSON](../schemes/3x23x30_m1467_Q.json.gz) · [TXT](../schemes/3x23x30_1467.txt.gz) · [Maple](maple/3x23x30_rank1467_tensor.mpl.gz) |
| ⟨3,23,31⟩ | 1569 | 1549 | **1519** | Q | quotient sum | [JSON](../schemes/3x23x31_m1519_Q.json.gz) · [TXT](../schemes/3x23x31_1519.txt.gz) · [Maple](maple/3x23x31_rank1519_tensor.mpl.gz) |
| ⟨3,23,32⟩ | 1615 | 1600 | **1542** | Q | quotient sum | [JSON](../schemes/3x23x32_m1542_Q.json.gz) · [TXT](../schemes/3x23x32_1542.txt.gz) · [Maple](maple/3x23x32_rank1542_tensor.mpl.gz) |
| ⟨3,24,24⟩ | 1256 | 1241 | **1222** | Q | quotient sum | [JSON](../schemes/3x24x24_m1222_Q.json.gz) · [TXT](../schemes/3x24x24_1222.txt.gz) · [Maple](maple/3x24x24_rank1222_tensor.mpl.gz) |
| ⟨3,24,27⟩ | 1416 | 1401 | **1367** | Q | quotient sum | [JSON](../schemes/3x24x27_m1367_Q.json.gz) · [TXT](../schemes/3x24x27_1367.txt.gz) · [Maple](maple/3x24x27_rank1367_tensor.mpl.gz) |
| ⟨3,24,28⟩ | 1472 | 1453 | **1416** | Q | quotient sum | [JSON](../schemes/3x24x28_m1416_Q.json.gz) · [TXT](../schemes/3x24x28_1416.txt.gz) · [Maple](maple/3x24x28_rank1416_tensor.mpl.gz) |
| ⟨3,24,30⟩ | 1552 | 1552 | **1512** | Q | quotient sum | [JSON](../schemes/3x24x30_m1512_Q.json.gz) · [TXT](../schemes/3x24x30_1512.txt.gz) · [Maple](maple/3x24x30_rank1512_tensor.mpl.gz) |
| ⟨3,24,31⟩ | 1624 | 1613 | **1560** | Q | quotient sum | [JSON](../schemes/3x24x31_m1560_Q.json.gz) · [TXT](../schemes/3x24x31_1560.txt.gz) · [Maple](maple/3x24x31_rank1560_tensor.mpl.gz) |
| ⟨3,24,32⟩ | 1672 | 1659 | **1620** | Q | quotient sum | [JSON](../schemes/3x24x32_m1620_Q.json.gz) · [TXT](../schemes/3x24x32_1620.txt.gz) · [Maple](maple/3x24x32_rank1620_tensor.mpl.gz) |
| ⟨3,25,25⟩ | 1375 | 1368 | **1338** | Q | quotient sum | [JSON](../schemes/3x25x25_m1338_Q.json.gz) · [TXT](../schemes/3x25x25_1338.txt.gz) · [Maple](maple/3x25x25_rank1338_tensor.mpl.gz) |
| ⟨3,25,31⟩ | 1689 | 1685 | **1637** | Q | block sum | [JSON](../schemes/3x25x31_m1637_Q.json.gz) · [TXT](../schemes/3x25x31_1637.txt.gz) · [Maple](maple/3x25x31_rank1637_tensor.mpl.gz) |
| ⟨3,25,32⟩ | 1745 | 1736 | **1684** | Q | block sum | [JSON](../schemes/3x25x32_m1684_Q.json.gz) · [TXT](../schemes/3x25x32_1684.txt.gz) · [Maple](maple/3x25x32_rank1684_tensor.mpl.gz) |
| ⟨3,27,27⟩ | 1599 | 1575 | **1540** | Q | quotient sum | [JSON](../schemes/3x27x27_m1540_Q.json.gz) · [TXT](../schemes/3x27x27_1540.txt.gz) · [Maple](maple/3x27x27_rank1540_tensor.mpl.gz) |
| ⟨3,28,31⟩ | 1879 | 1826 | **1824** | ZT | block sum | [JSON](../schemes/3x28x31_m1824_ZT.json.gz) · [TXT](../schemes/3x28x31_1824.txt.gz) · [Maple](maple/3x28x31_rank1824_tensor.mpl.gz) |
| ⟨3,29,32⟩ | 2030 | 1957 | **1946** | ZT | block sum | [JSON](../schemes/3x29x32_m1946_ZT.json.gz) · [TXT](../schemes/3x29x32_1946.txt.gz) · [Maple](maple/3x29x32_rank1946_tensor.mpl.gz) |

### Dimension 4

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨4,4,6⟩ | 73 | 73 | **72** | Q | triangle | [JSON](../schemes/4x4x6_m72_Q.json) · [TXT](../schemes/4x4x6_72.txt) · [Maple](maple/4x4x6_rank72_tensor.mpl) |
| ⟨4,4,15⟩ | 176 | 176 | **175** | Q | projected grid | [JSON](../schemes/4x4x15_m175_Q.json.gz) · [TXT](../schemes/4x4x15_175.txt.gz) · [Maple](maple/4x4x15_rank175_tensor.mpl.gz) |
| ⟨4,4,16⟩ | 188 | 188 | **182** | Q | projected grid | [JSON](../schemes/4x4x16_m182_Q.json.gz) · [TXT](../schemes/4x4x16_182.txt.gz) · [Maple](maple/4x4x16_rank182_tensor.mpl.gz) |
| ⟨4,4,17⟩ | 199 | 199 | **198** | Q | projected grid | [JSON](../schemes/4x4x17_m198_Q.json.gz) · [TXT](../schemes/4x4x17_198.txt.gz) · [Maple](maple/4x4x17_rank198_tensor.mpl.gz) |
| ⟨4,4,21⟩ | 244 | 244 | **243** | Q | projected grid | [JSON](../schemes/4x4x21_m243_Q.json.gz) · [TXT](../schemes/4x4x21_243.txt.gz) · [Maple](maple/4x4x21_rank243_tensor.mpl.gz) |
| ⟨4,4,22⟩ | 256 | 256 | **254** | Q | projected grid | [JSON](../schemes/4x4x22_m254_Q.json.gz) · [TXT](../schemes/4x4x22_254.txt.gz) · [Maple](maple/4x4x22_rank254_tensor.mpl.gz) |
| ⟨4,4,24⟩ | 278 | 278 | **277** | Q | projected grid | [JSON](../schemes/4x4x24_m277_Q.json.gz) · [TXT](../schemes/4x4x24_277.txt.gz) · [Maple](maple/4x4x24_rank277_tensor.mpl.gz) |
| ⟨4,4,25⟩ | 291 | 291 | **286** | Q | projected grid | [JSON](../schemes/4x4x25_m286_Q.json.gz) · [TXT](../schemes/4x4x25_286.txt.gz) · [Maple](maple/4x4x25_rank286_tensor.mpl.gz) |
| ⟨4,4,26⟩ | 303 | 303 | **297** | Q | projected grid | [JSON](../schemes/4x4x26_m297_Q.json.gz) · [TXT](../schemes/4x4x26_297.txt.gz) · [Maple](maple/4x4x26_rank297_tensor.mpl.gz) |
| ⟨4,4,27⟩ | 312 | 312 | **311** | Q | projected grid | [JSON](../schemes/4x4x27_m311_Q.json.gz) · [TXT](../schemes/4x4x27_311.txt.gz) · [Maple](maple/4x4x27_rank311_tensor.mpl.gz) |
| ⟨4,4,31⟩ | 359 | 359 | **357** | Q | projected grid | [JSON](../schemes/4x4x31_m357_Q.json.gz) · [TXT](../schemes/4x4x31_357.txt.gz) · [Maple](maple/4x4x31_rank357_tensor.mpl.gz) |
| ⟨4,4,32⟩ | 371 | 371 | **364** | Q | projected grid | [JSON](../schemes/4x4x32_m364_Q.json.gz) · [TXT](../schemes/4x4x32_364.txt.gz) · [Maple](maple/4x4x32_rank364_tensor.mpl.gz) |
| ⟨4,5,20⟩ | 292 | 292 | **291** | Q | grid quotient | [JSON](../schemes/4x5x20_m291_Q.json.gz) · [TXT](../schemes/4x5x20_291.txt.gz) · [Maple](maple/4x5x20_rank291_tensor.mpl.gz) |
| ⟨4,5,21⟩ | 306 | 306 | **300** | Q | grid quotient | [JSON](../schemes/4x5x21_m300_Q.json.gz) · [TXT](../schemes/4x5x21_300.txt.gz) · [Maple](maple/4x5x21_rank300_tensor.mpl.gz) |
| ⟨4,5,22⟩ | 320 | 320 | **318** | Q | grid quotient | [JSON](../schemes/4x5x22_m318_Q.json.gz) · [TXT](../schemes/4x5x22_318.txt.gz) · [Maple](maple/4x5x22_rank318_tensor.mpl.gz) |
| ⟨4,5,23⟩ | 334 | 334 | **332** | Q | grid quotient | [JSON](../schemes/4x5x23_m332_Q.json.gz) · [TXT](../schemes/4x5x23_332.txt.gz) · [Maple](maple/4x5x23_rank332_tensor.mpl.gz) |
| ⟨4,5,24⟩ | 348 | 348 | **342** | Q | projected grid | [JSON](../schemes/4x5x24_m342_Q.json.gz) · [TXT](../schemes/4x5x24_342.txt.gz) · [Maple](maple/4x5x24_rank342_tensor.mpl.gz) |
| ⟨4,5,25⟩ | 365 | 365 | **350** | Q | projected grid | [JSON](../schemes/4x5x25_m350_Q.json.gz) · [TXT](../schemes/4x5x25_350.txt.gz) · [Maple](maple/4x5x25_rank350_tensor.mpl.gz) |
| ⟨4,5,26⟩ | 380 | 380 | **370** | Q | projected grid | [JSON](../schemes/4x5x26_m370_Q.json.gz) · [TXT](../schemes/4x5x26_370.txt.gz) · [Maple](maple/4x5x26_rank370_tensor.mpl.gz) |
| ⟨4,5,27⟩ | 395 | 395 | **382** | Q | projected grid | [JSON](../schemes/4x5x27_m382_Q.json.gz) · [TXT](../schemes/4x5x27_382.txt.gz) · [Maple](maple/4x5x27_rank382_tensor.mpl.gz) |
| ⟨4,5,28⟩ | 409 | 409 | **397** | Q | projected grid | [JSON](../schemes/4x5x28_m397_Q.json.gz) · [TXT](../schemes/4x5x28_397.txt.gz) · [Maple](maple/4x5x28_rank397_tensor.mpl.gz) |
| ⟨4,5,29⟩ | 424 | 423 | **411** | Q | projected grid | [JSON](../schemes/4x5x29_m411_Q.json.gz) · [TXT](../schemes/4x5x29_411.txt.gz) · [Maple](maple/4x5x29_rank411_tensor.mpl.gz) |
| ⟨4,5,30⟩ | 438 | 437 | **426** | Q | projected grid | [JSON](../schemes/4x5x30_m426_Q.json.gz) · [TXT](../schemes/4x5x30_426.txt.gz) · [Maple](maple/4x5x30_rank426_tensor.mpl.gz) |
| ⟨4,5,31⟩ | 452 | 451 | **440** | Q | projected grid | [JSON](../schemes/4x5x31_m440_Q.json.gz) · [TXT](../schemes/4x5x31_440.txt.gz) · [Maple](maple/4x5x31_rank440_tensor.mpl.gz) |
| ⟨4,5,32⟩ | 466 | 466 | **454** | Q | projected grid | [JSON](../schemes/4x5x32_m454_Q.json.gz) · [TXT](../schemes/4x5x32_454.txt.gz) · [Maple](maple/4x5x32_rank454_tensor.mpl.gz) |
| ⟨4,5,60⟩ |  |  | **840** | ZT | cyclic | [JSON](../schemes/4x5x60_m840_ZT.json) · [TXT](../schemes/4x5x60_840.txt) · [Maple](maple/4x5x60_rank840_tensor.mpl) |
| ⟨4,6,29⟩ | 503 | 502 | **496** | Q | grid quotient | [JSON](../schemes/4x6x29_m496_Q.json.gz) · [TXT](../schemes/4x6x29_496.txt.gz) · [Maple](maple/4x6x29_rank496_tensor.mpl.gz) |
| ⟨4,6,30⟩ | 521 | 519 | **510** | Q | grid quotient | [JSON](../schemes/4x6x30_m510_Q.json.gz) · [TXT](../schemes/4x6x30_510.txt.gz) · [Maple](maple/4x6x30_rank510_tensor.mpl.gz) |
| ⟨4,6,31⟩ | 537 | 535 | **534** | Q | grid quotient | [JSON](../schemes/4x6x31_m534_Q.json.gz) · [TXT](../schemes/4x6x31_534.txt.gz) · [Maple](maple/4x6x31_rank534_tensor.mpl.gz) |
| ⟨4,6,32⟩ | 552 | 550 | **544** | Q | grid quotient | [JSON](../schemes/4x6x32_m544_Q.json.gz) · [TXT](../schemes/4x6x32_544.txt.gz) · [Maple](maple/4x6x32_rank544_tensor.mpl.gz) |
| ⟨4,6,33⟩ |  |  | **562** | Q | projected grid | [JSON](../schemes/4x6x33_m562_Q.json.gz) · [TXT](../schemes/4x6x33_562.txt.gz) · [Maple](maple/4x6x33_rank562_tensor.mpl.gz) |
| ⟨4,6,34⟩ |  |  | **573** | Q | projected grid | [JSON](../schemes/4x6x34_m573_Q.json.gz) · [TXT](../schemes/4x6x34_573.txt.gz) · [Maple](maple/4x6x34_rank573_tensor.mpl.gz) |
| ⟨4,6,35⟩ |  |  | **583** | Q | projected grid | [JSON](../schemes/4x6x35_m583_Q.json.gz) · [TXT](../schemes/4x6x35_583.txt.gz) · [Maple](maple/4x6x35_rank583_tensor.mpl.gz) |
| ⟨4,6,36⟩ |  |  | **592** | Q | projected grid | [JSON](../schemes/4x6x36_m592_Q.json.gz) · [TXT](../schemes/4x6x36_592.txt.gz) · [Maple](maple/4x6x36_rank592_tensor.mpl.gz) |
| ⟨4,6,70⟩ |  |  | **1155** | ZT | cyclic | [JSON](../schemes/4x6x70_m1155_ZT.json) · [TXT](../schemes/4x6x70_1155.txt) · [Maple](maple/4x6x70_rank1155_tensor.mpl) |
| ⟨4,7,9⟩ | 185 | 185 | **184** | Q | 3×4×9 grid | [JSON](../schemes/4x7x9_m184_Q.json) · [TXT](../schemes/4x7x9_184.txt) · [Maple](maple/4x7x9_rank184_tensor.mpl) |
| ⟨4,7,17⟩ | 346 | 346 | **345** | Q | 3×4×9 grid | [JSON](../schemes/4x7x17_m345_Q.json) · [TXT](../schemes/4x7x17_345.txt) · [Maple](maple/4x7x17_rank345_tensor.mpl) |
| ⟨4,7,37⟩ |  |  | **742** | Q | grid quotient | [JSON](../schemes/4x7x37_m742_Q.json.gz) · [TXT](../schemes/4x7x37_742.txt.gz) · [Maple](maple/4x7x37_rank742_tensor.mpl.gz) |
| ⟨4,7,38⟩ |  |  | **761** | Q | grid quotient | [JSON](../schemes/4x7x38_m761_Q.json.gz) · [TXT](../schemes/4x7x38_761.txt.gz) · [Maple](maple/4x7x38_rank761_tensor.mpl.gz) |
| ⟨4,7,39⟩ |  |  | **773** | Q | grid quotient | [JSON](../schemes/4x7x39_m773_Q.json.gz) · [TXT](../schemes/4x7x39_773.txt.gz) · [Maple](maple/4x7x39_rank773_tensor.mpl.gz) |
| ⟨4,7,40⟩ |  |  | **784** | Q | grid quotient | [JSON](../schemes/4x7x40_m784_Q.json.gz) · [TXT](../schemes/4x7x40_784.txt.gz) · [Maple](maple/4x7x40_rank784_tensor.mpl.gz) |
| ⟨4,7,41⟩ |  |  | **809** | Q | grid quotient | [JSON](../schemes/4x7x41_m809_Q.json.gz) · [TXT](../schemes/4x7x41_809.txt.gz) · [Maple](maple/4x7x41_rank809_tensor.mpl.gz) |
| ⟨4,7,42⟩ |  |  | **829** | Q | grid quotient | [JSON](../schemes/4x7x42_m829_Q.json.gz) · [TXT](../schemes/4x7x42_829.txt.gz) · [Maple](maple/4x7x42_rank829_tensor.mpl.gz) |
| ⟨4,7,43⟩ |  |  | **847** | Q | quotient sum | [JSON](../schemes/4x7x43_m847_Q.json.gz) · [TXT](../schemes/4x7x43_847.txt.gz) · [Maple](maple/4x7x43_rank847_tensor.mpl.gz) |
| ⟨4,7,44⟩ |  |  | **869** | Q | grid quotient | [JSON](../schemes/4x7x44_m869_Q.json.gz) · [TXT](../schemes/4x7x44_869.txt.gz) · [Maple](maple/4x7x44_rank869_tensor.mpl.gz) |
| ⟨4,7,45⟩ |  |  | **885** | Q | grid restriction | [JSON](../schemes/4x7x45_m885_Q.json.gz) · [TXT](../schemes/4x7x45_885.txt.gz) · [Maple](maple/4x7x45_rank885_tensor.mpl.gz) |
| ⟨4,7,46⟩ |  |  | **897** | Q | grid restriction | [JSON](../schemes/4x7x46_m897_Q.json.gz) · [TXT](../schemes/4x7x46_897.txt.gz) · [Maple](maple/4x7x46_rank897_tensor.mpl.gz) |
| ⟨4,7,47⟩ |  |  | **909** | Q | grid restriction | [JSON](../schemes/4x7x47_m909_Q.json.gz) · [TXT](../schemes/4x7x47_909.txt.gz) · [Maple](maple/4x7x47_rank909_tensor.mpl.gz) |
| ⟨4,7,48⟩ |  |  | **920** | Q | grid restriction | [JSON](../schemes/4x7x48_m920_Q.json.gz) · [TXT](../schemes/4x7x48_920.txt.gz) · [Maple](maple/4x7x48_rank920_tensor.mpl.gz) |
| ⟨4,7,49⟩ |  |  | **930** | Q | symmetric projection | [JSON](../schemes/4x7x49_m930_Q.json.gz) · [TXT](../schemes/4x7x49_930.txt.gz) · [Maple](maple/4x7x49_rank930_tensor.mpl.gz) |
| ⟨4,7,80⟩ |  |  | **1520** | ZT | cyclic | [JSON](../schemes/4x7x80_m1520_ZT.json) · [TXT](../schemes/4x7x80_1520.txt) · [Maple](maple/4x7x80_rank1520_tensor.mpl) |
| ⟨4,8,19⟩ | 430 | 430 | **419** | ZT | elimination | [JSON](../schemes/4x8x19_m419_ZT.json.gz) · [TXT](../schemes/4x8x19_419.txt.gz) · [Maple](maple/4x8x19_rank419_tensor.mpl.gz) |
| ⟨4,8,21⟩ | 472 | 472 | **470** | ZT | block sum | [JSON](../schemes/4x8x21_m470_ZT.json.gz) · [TXT](../schemes/4x8x21_470.txt.gz) · [Maple](maple/4x8x21_rank470_tensor.mpl.gz) |
| ⟨4,8,23⟩ | 518 | 516 | **514** | Q | block sum | [JSON](../schemes/4x8x23_m514_Q.json.gz) · [TXT](../schemes/4x8x23_514.txt.gz) · [Maple](maple/4x8x23_rank514_tensor.mpl.gz) |
| ⟨4,8,25⟩ | 563 | 560 | **559** | ZT | block sum | [JSON](../schemes/4x8x25_m559_ZT.json.gz) · [TXT](../schemes/4x8x25_559.txt.gz) · [Maple](maple/4x8x25_rank559_tensor.mpl.gz) |
| ⟨4,8,27⟩ | 608 | 602 | **599** | ZT | block sum | [JSON](../schemes/4x8x27_m599_ZT.json.gz) · [TXT](../schemes/4x8x27_599.txt.gz) · [Maple](maple/4x8x27_rank599_tensor.mpl.gz) |
| ⟨4,8,29⟩ | 651 | 648 | **643** | Q | block sum | [JSON](../schemes/4x8x29_m643_Q.json.gz) · [TXT](../schemes/4x8x29_643.txt.gz) · [Maple](maple/4x8x29_rank643_tensor.mpl.gz) |
| ⟨4,8,31⟩ | 696 | 693 | **691** | ZT | block sum | [JSON](../schemes/4x8x31_m691_ZT.json.gz) · [TXT](../schemes/4x8x31_691.txt.gz) · [Maple](maple/4x8x31_rank691_tensor.mpl.gz) |
| ⟨4,9,20⟩ | 500 | 494 | **480** | ZT | cyclic | [JSON](../schemes/4x9x20_m480_ZT.json) · [TXT](../schemes/4x9x20_480.txt) · [Maple](maple/4x9x20_rank480_tensor.mpl) |
| ⟨4,9,23⟩ | 575 | 569 | **560** | Q | 3×4×9 grid | [JSON](../schemes/4x9x23_m560_Q.json) · [TXT](../schemes/4x9x23_560.txt) · [Maple](maple/4x9x23_rank560_tensor.mpl) |
| ⟨4,9,27⟩ | 673 | 667 | **664** | Q | 3×4×9 grid | [JSON](../schemes/4x9x27_m664_Q.json) · [TXT](../schemes/4x9x27_664.txt) · [Maple](maple/4x9x27_rank664_tensor.mpl) |
| ⟨4,10,21⟩ | 579 | 579 | **570** | ZT | elimination | [JSON](../schemes/4x10x21_m570_ZT.json.gz) · [TXT](../schemes/4x10x21_570.txt.gz) · [Maple](maple/4x10x21_rank570_tensor.mpl.gz) |
| ⟨4,10,25⟩ | 690 | 690 | **685** | ZT | block sum | [JSON](../schemes/4x10x25_m685_ZT.json.gz) · [TXT](../schemes/4x10x25_685.txt.gz) · [Maple](maple/4x10x25_rank685_tensor.mpl.gz) |
| ⟨4,10,29⟩ | 798 | 798 | **794** | Q | block sum | [JSON](../schemes/4x10x29_m794_Q.json.gz) · [TXT](../schemes/4x10x29_794.txt.gz) · [Maple](maple/4x10x29_rank794_tensor.mpl.gz) |
| ⟨4,10,30⟩ | 826 | 822 | **820** | ZT | block sum | [JSON](../schemes/4x10x30_m820_ZT.json.gz) · [TXT](../schemes/4x10x30_820.txt.gz) · [Maple](maple/4x10x30_rank820_tensor.mpl.gz) |
| ⟨4,10,31⟩ | 852 | 850 | **848** | Q | block sum | [JSON](../schemes/4x10x31_m848_Q.json.gz) · [TXT](../schemes/4x10x31_848.txt.gz) · [Maple](maple/4x10x31_rank848_tensor.mpl.gz) |
| ⟨4,14,30⟩ | 1114 | 1102 | **1095** | ZT | cyclic | [JSON](../schemes/4x14x30_m1095_ZT.json) · [TXT](../schemes/4x14x30_1095.txt) · [Maple](maple/4x14x30_rank1095_tensor.mpl) |
| ⟨4,15,23⟩ | 912 | 904 | **902** | Q | 3×4×9 grid | [JSON](../schemes/4x15x23_m902_Q.json) · [TXT](../schemes/4x15x23_902.txt) · [Maple](maple/4x15x23_rank902_tensor.mpl) |
| ⟨4,19,27⟩ | 1353 | 1319 | **1318** | Q | 3×4×9 grid | [JSON](../schemes/4x19x27_m1318_Q.json) · [TXT](../schemes/4x19x27_1318.txt) · [Maple](maple/4x19x27_rank1318_tensor.mpl) |
| ⟨4,21,27⟩ | 1440 | 1438 | **1437** | Q | 3×4×9 grid | [JSON](../schemes/4x21x27_m1437_Q.json) · [TXT](../schemes/4x21x27_1437.txt) · [Maple](maple/4x21x27_rank1437_tensor.mpl) |

### Dimension 5

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨5,6,13⟩ | 278 | 278 | **270**<br>[Matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | ZT | elimination | [JSON](../schemes/5x6x13_m270_ZT.json.gz) · [TXT](../schemes/5x6x13_270.txt.gz) · [Maple](maple/5x6x13_rank270_tensor.mpl.gz) |
| ⟨5,6,84⟩ |  |  | **1680** | ZT | cyclic | [JSON](../schemes/5x6x84_m1680_ZT.json) · [TXT](../schemes/5x6x84_1680.txt) · [Maple](maple/5x6x84_rank1680_tensor.mpl) |
| ⟨5,7,48⟩ |  |  | **1104** | ZT | cyclic | [JSON](../schemes/5x7x48_m1104_ZT.json) · [TXT](../schemes/5x7x48_1104.txt) · [Maple](maple/5x7x48_rank1104_tensor.mpl) |
| ⟨5,8,17⟩ | 477 | 477 | **472** | Q | folded | [JSON](../schemes/5x8x17_m472_Q.json.gz) · [TXT](../schemes/5x8x17_472.txt.gz) · [Maple](maple/5x8x17_rank472_tensor.mpl.gz) |
| ⟨5,8,18⟩ | 501 | 501 | **494** | Q | folded | [JSON](../schemes/5x8x18_m494_Q.json.gz) · [TXT](../schemes/5x8x18_494.txt.gz) · [Maple](maple/5x8x18_rank494_tensor.mpl.gz) |
| ⟨5,8,19⟩ | 531 | 530 | **526** | Q | folded | [JSON](../schemes/5x8x19_m526_Q.json.gz) · [TXT](../schemes/5x8x19_526.txt.gz) · [Maple](maple/5x8x19_rank526_tensor.mpl.gz) |
| ⟨5,8,20⟩ | 557 | 557 | **552** | Q | folded | [JSON](../schemes/5x8x20_m552_Q.json.gz) · [TXT](../schemes/5x8x20_552.txt.gz) · [Maple](maple/5x8x20_rank552_tensor.mpl.gz) |
| ⟨5,8,22⟩ | 614 | 613 | **610** | Q | folded | [JSON](../schemes/5x8x22_m610_Q.json.gz) · [TXT](../schemes/5x8x22_610.txt.gz) · [Maple](maple/5x8x22_rank610_tensor.mpl.gz) |
| ⟨5,8,31⟩ | 861 | 856 | **854** | Q | folded | [JSON](../schemes/5x8x31_m854_Q.json.gz) · [TXT](../schemes/5x8x31_854.txt.gz) · [Maple](maple/5x8x31_rank854_tensor.mpl.gz) |
| ⟨5,10,23⟩ | 787 | 780 | **754** | ZT | elimination | [JSON](../schemes/5x10x23_m754_ZT.json.gz) · [TXT](../schemes/5x10x23_754.txt.gz) · [Maple](maple/5x10x23_rank754_tensor.mpl.gz) |
| ⟨5,10,25⟩ | 856 | 851 | **833** | ZT | block sum | [JSON](../schemes/5x10x25_m833_ZT.json.gz) · [TXT](../schemes/5x10x25_833.txt.gz) · [Maple](maple/5x10x25_rank833_tensor.mpl.gz) |
| ⟨5,10,26⟩ | 889 | 880 | **868** | ZT | block sum | [JSON](../schemes/5x10x26_m868_ZT.json.gz) · [TXT](../schemes/5x10x26_868.txt.gz) · [Maple](maple/5x10x26_rank868_tensor.mpl.gz) |
| ⟨5,10,27⟩ | 927 | 915 | **900** | ZT | block sum | [JSON](../schemes/5x10x27_m900_ZT.json.gz) · [TXT](../schemes/5x10x27_900.txt.gz) · [Maple](maple/5x10x27_rank900_tensor.mpl.gz) |
| ⟨5,10,28⟩ | 957 | 947 | **932** | ZT | block sum | [JSON](../schemes/5x10x28_m932_ZT.json.gz) · [TXT](../schemes/5x10x28_932.txt.gz) · [Maple](maple/5x10x28_rank932_tensor.mpl.gz) |
| ⟨5,10,29⟩ | 993 | 979 | **970** | ZT | block sum | [JSON](../schemes/5x10x29_m970_ZT.json.gz) · [TXT](../schemes/5x10x29_970.txt.gz) · [Maple](maple/5x10x29_rank970_tensor.mpl.gz) |
| ⟨5,10,30⟩ | 1015 | 1010 | **1008** | ZT | block sum | [JSON](../schemes/5x10x30_m1008_ZT.json.gz) · [TXT](../schemes/5x10x30_1008.txt.gz) · [Maple](maple/5x10x30_rank1008_tensor.mpl.gz) |
| ⟨5,10,31⟩ | 1057 | 1050 | **1038** | Q | block sum | [JSON](../schemes/5x10x31_m1038_Q.json.gz) · [TXT](../schemes/5x10x31_1038.txt.gz) · [Maple](maple/5x10x31_rank1038_tensor.mpl.gz) |
| ⟨5,10,32⟩ | 1090 | 1083 | **1076** | ZT | block sum | [JSON](../schemes/5x10x32_m1076_ZT.json.gz) · [TXT](../schemes/5x10x32_1076.txt.gz) · [Maple](maple/5x10x32_rank1076_tensor.mpl.gz) |
| ⟨5,11,23⟩ | 864 | 851 | **837** | ZT | cyclic | [JSON](../schemes/5x11x23_m837_ZT.json) · [TXT](../schemes/5x11x23_837.txt) · [Maple](maple/5x11x23_rank837_tensor.mpl) |
| ⟨5,11,24⟩ | 891 | 860 | **840** | ZT | cyclic | [JSON](../schemes/5x11x24_m840_ZT.json) · [TXT](../schemes/5x11x24_840.txt) · [Maple](maple/5x11x24_rank840_tensor.mpl) |
| ⟨5,12,17⟩ | 692 | 690 | **688** | Q | grouped blocks | [JSON](../schemes/5x12x17_m688_Q.json.gz) · [TXT](../schemes/5x12x17_688.txt.gz) · [Maple](maple/5x12x17_rank688_tensor.mpl.gz) |
| ⟨5,12,25⟩ | 996 | 989 | **972** | ZT | elimination | [JSON](../schemes/5x12x25_m972_ZT.json.gz) · [TXT](../schemes/5x12x25_972.txt.gz) · [Maple](maple/5x12x25_rank972_tensor.mpl.gz) |
| ⟨5,13,26⟩ | 1134 | 1130 | **1114** | ZT | elimination | [JSON](../schemes/5x13x26_m1114_ZT.json.gz) · [TXT](../schemes/5x13x26_1114.txt.gz) · [Maple](maple/5x13x26_rank1114_tensor.mpl.gz) |
| ⟨5,13,27⟩ | 1178 | 1174 | **1173** | Q | subspace | [JSON](../schemes/5x13x27_m1173_Q.json.gz) · [TXT](../schemes/5x13x27_1173.txt.gz) · [Maple](maple/5x13x27_rank1173_tensor.mpl.gz) |
| ⟨5,14,25⟩ | 1173 | 1170 | **1168** | ZT | block sum | [JSON](../schemes/5x14x25_m1168_ZT.json.gz) · [TXT](../schemes/5x14x25_1168.txt.gz) · [Maple](maple/5x14x25_rank1168_tensor.mpl.gz) |
| ⟨5,14,32⟩ | 1501 | 1478 | **1464** | Z | folded | [JSON](../schemes/5x14x32_m1464_Z.json.gz) · [TXT](../schemes/5x14x32_1464.txt.gz) · [Maple](maple/5x14x32_rank1464_tensor.mpl.gz) |
| ⟨5,16,18⟩ | 957 | 954 | **952** | Z | grouped blocks | [JSON](../schemes/5x16x18_m952_Z.json.gz) · [TXT](../schemes/5x16x18_952.txt.gz) · [Maple](maple/5x16x18_rank952_tensor.mpl.gz) |
| ⟨5,16,21⟩ | 1116 | 1107 | **1106** | Q | grouped blocks | [JSON](../schemes/5x16x21_m1106_Q.json.gz) · [TXT](../schemes/5x16x21_1106.txt.gz) · [Maple](maple/5x16x21_rank1106_tensor.mpl.gz) |
| ⟨5,17,25⟩ | 1413 | 1405 | **1403** | ZT | block sum | [JSON](../schemes/5x17x25_m1403_ZT.json.gz) · [TXT](../schemes/5x17x25_1403.txt.gz) · [Maple](maple/5x17x25_rank1403_tensor.mpl.gz) |
| ⟨5,18,20⟩ | 1185 | 1185 | **1184** | Q | grouped blocks | [JSON](../schemes/5x18x20_m1184_Q.json.gz) · [TXT](../schemes/5x18x20_1184.txt.gz) · [Maple](maple/5x18x20_rank1184_tensor.mpl.gz) |
| ⟨5,18,22⟩ | 1305 | 1296 | **1290** | Q | grouped blocks | [JSON](../schemes/5x18x22_m1290_Q.json.gz) · [TXT](../schemes/5x18x22_1290.txt.gz) · [Maple](maple/5x18x22_rank1290_tensor.mpl.gz) |
| ⟨5,19,22⟩ | 1388 | 1380 | **1378** | Q | grouped blocks | [JSON](../schemes/5x19x22_m1378_Q.json.gz) · [TXT](../schemes/5x19x22_1378.txt.gz) · [Maple](maple/5x19x22_rank1378_tensor.mpl.gz) |
| ⟨5,20,21⟩ | 1388 | 1386 | **1380** | Q | grouped blocks | [JSON](../schemes/5x20x21_m1380_Q.json.gz) · [TXT](../schemes/5x20x21_1380.txt.gz) · [Maple](maple/5x20x21_rank1380_tensor.mpl.gz) |
| ⟨5,20,22⟩ | 1457 | 1439 | **1437** | Q | grouped blocks | [JSON](../schemes/5x20x22_m1437_Q.json.gz) · [TXT](../schemes/5x20x22_1437.txt.gz) · [Maple](maple/5x20x22_rank1437_tensor.mpl.gz) |
| ⟨5,21,22⟩ | 1524 | 1515 | **1509** | Q | grouped blocks | [JSON](../schemes/5x21x22_m1509_Q.json.gz) · [TXT](../schemes/5x21x22_1509.txt.gz) · [Maple](maple/5x21x22_rank1509_tensor.mpl.gz) |
| ⟨5,21,30⟩ | 2060 | 2000 | **1988** | Q | grouped blocks | [JSON](../schemes/5x21x30_m1988_Q.json.gz) · [TXT](../schemes/5x21x30_1988.txt.gz) · [Maple](maple/5x21x30_rank1988_tensor.mpl.gz) |
| ⟨5,21,31⟩ | 2151 | 2098 | **2093** | Q | earlier sum | [JSON](../schemes/5x21x31_m2093_Q.json.gz) · [TXT](../schemes/5x21x31_2093.txt.gz) · [Maple](maple/5x21x31_rank2093_tensor.mpl.gz) |
| ⟨5,21,32⟩ | 2192 | 2165 | **2153** | Q | earlier sum | [JSON](../schemes/5x21x32_m2153_Q.json.gz) · [TXT](../schemes/5x21x32_2153.txt.gz) · [Maple](maple/5x21x32_rank2153_tensor.mpl.gz) |
| ⟨5,22,27⟩ | 1967 | 1932 | **1920** | Q | grouped blocks | [JSON](../schemes/5x22x27_m1920_Q.json.gz) · [TXT](../schemes/5x22x27_1920.txt.gz) · [Maple](maple/5x22x27_rank1920_tensor.mpl.gz) |
| ⟨5,22,28⟩ | 2010 | 1990 | **1978** | Q | grouped blocks | [JSON](../schemes/5x22x28_m1978_Q.json.gz) · [TXT](../schemes/5x22x28_1978.txt.gz) · [Maple](maple/5x22x28_rank1978_tensor.mpl.gz) |
| ⟨5,27,30⟩ | 2630 | 2581 | **2580** | Q | unequal blocks | [JSON](../schemes/5x27x30_m2580_Q.json.gz) · [TXT](../schemes/5x27x30_2580.txt.gz) · [Maple](maple/5x27x30_rank2580_tensor.mpl.gz) |
| ⟨5,28,29⟩ | 2638 | 2599 | **2594** | Q | elimination | [JSON](../schemes/5x28x29_m2594_Q.json.gz) · [TXT](../schemes/5x28x29_2594.txt.gz) · [Maple](maple/5x28x29_rank2594_tensor.mpl.gz) |
| ⟨5,28,30⟩ | 2721 | 2665 | **2658** | Q | grouped blocks | [JSON](../schemes/5x28x30_m2658_Q.json.gz) · [TXT](../schemes/5x28x30_2658.txt.gz) · [Maple](maple/5x28x30_rank2658_tensor.mpl.gz) |

### Dimension 6

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨6,6,6⟩ | 153 | 153 | **151** | Q | interpolation | [JSON](../schemes/6x6x6_m151_Q.json) · [TXT](../schemes/6x6x6_151.txt) · [Maple](maple/6x6x6_rank151_tensor.mpl) |
| ⟨6,6,14⟩ | 336 | 336 | **329** | ZT | cyclic | [JSON](../schemes/6x6x14_m329_ZT.json) · [TXT](../schemes/6x6x14_329.txt) · [Maple](maple/6x6x14_rank329_tensor.mpl) |
| ⟨6,7,15⟩ | 430 | 429 | **420**<br>[Matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | ZT | elimination | [JSON](../schemes/6x7x15_m420_ZT.json.gz) · [TXT](../schemes/6x7x15_420.txt.gz) · [Maple](maple/6x7x15_rank420_tensor.mpl.gz) |
| ⟨6,7,19⟩ | 548 | 545 | **541** | Q | folded | [JSON](../schemes/6x7x19_m541_Q.json.gz) · [TXT](../schemes/6x7x19_541.txt.gz) · [Maple](maple/6x7x19_rank541_tensor.mpl.gz) |
| ⟨6,7,20⟩ | 574 | 573 | **567** | Q | folded | [JSON](../schemes/6x7x20_m567_Q.json.gz) · [TXT](../schemes/6x7x20_567.txt.gz) · [Maple](maple/6x7x20_rank567_tensor.mpl.gz) |
| ⟨6,7,21⟩ | 600 | 600 | **599** | Q | folded | [JSON](../schemes/6x7x21_m599_Q.json.gz) · [TXT](../schemes/6x7x21_599.txt.gz) · [Maple](maple/6x7x21_rank599_tensor.mpl.gz) |
| ⟨6,7,22⟩ | 629 | 628 | **625** | Q | folded | [JSON](../schemes/6x7x22_m625_Q.json.gz) · [TXT](../schemes/6x7x22_625.txt.gz) · [Maple](maple/6x7x22_rank625_tensor.mpl.gz) |
| ⟨6,7,32⟩ | 909 | 908 | **899** | Q | folded | [JSON](../schemes/6x7x32_m899_Q.json.gz) · [TXT](../schemes/6x7x32_899.txt.gz) · [Maple](maple/6x7x32_rank899_tensor.mpl.gz) |
| ⟨6,7,112⟩ |  |  | **3024** | ZT | cyclic | [JSON](../schemes/6x7x112_m3024_ZT.json) · [TXT](../schemes/6x7x112_3024.txt) · [Maple](maple/6x7x112_rank3024_tensor.mpl) |
| ⟨6,8,16⟩ | 510 | 510 | ~~509~~<br>[Superseded by 504](https://github.com/dronperminov/FastMatrixMultiplication/blob/28f5876c6f31eef50c03b5f72991104df2bd1dbb/schemes/results/Q/6x8x16_m504_Q.json) | Q | folded | [JSON](../schemes/6x8x16_m509_Q.json.gz) · [TXT](../schemes/6x8x16_509.txt.gz) · [Maple](maple/6x8x16_rank509_tensor.mpl.gz) |
| ⟨6,8,17⟩ | 542 | 541 | **539** | Q | folded | [JSON](../schemes/6x8x17_m539_Q.json.gz) · [TXT](../schemes/6x8x17_539.txt.gz) · [Maple](maple/6x8x17_rank539_tensor.mpl.gz) |
| ⟨6,8,19⟩ | 606 | 603 | **600** | Q | folded | [JSON](../schemes/6x8x19_m600_Q.json.gz) · [TXT](../schemes/6x8x19_600.txt.gz) · [Maple](maple/6x8x19_rank600_tensor.mpl.gz) |
| ⟨6,10,10⟩ | 406 | 406 | **395** | Q | interpolation | [JSON](../schemes/6x10x10_m395_Q.json) · [TXT](../schemes/6x10x10_395.txt) · [Maple](maple/6x10x10_rank395_tensor.mpl) |
| ⟨6,13,28⟩ | 1379 | 1364 | **1344** | ZT | cyclic | [JSON](../schemes/6x13x28_m1344_ZT.json) · [TXT](../schemes/6x13x28_1344.txt) · [Maple](maple/6x13x28_rank1344_tensor.mpl) |
| ⟨6,15,15⟩ | 859 | 859 | **855** | Q | interpolation | [JSON](../schemes/6x15x15_m855_Q.json) · [TXT](../schemes/6x15x15_855.txt) · [Maple](maple/6x15x15_rank855_tensor.mpl) |
| ⟨6,16,19⟩ | 1164 | 1152 | **1149** | Q | grouped blocks | [JSON](../schemes/6x16x19_m1149_Q.json.gz) · [TXT](../schemes/6x16x19_1149.txt.gz) · [Maple](maple/6x16x19_rank1149_tensor.mpl.gz) |
| ⟨6,19,22⟩ | 1592 | 1567 | **1566** | Q | grouped blocks | [JSON](../schemes/6x19x22_m1566_Q.json.gz) · [TXT](../schemes/6x19x22_1566.txt.gz) · [Maple](maple/6x19x22_rank1566_tensor.mpl.gz) |
| ⟨6,21,31⟩ | 2326 | 2299 | **2290** | Q | unequal blocks | [JSON](../schemes/6x21x31_m2290_Q.json.gz) · [TXT](../schemes/6x21x31_2290.txt.gz) · [Maple](maple/6x21x31_rank2290_tensor.mpl.gz) |
| ⟨6,21,32⟩ | 2394 | 2387 | **2380** | Q | unequal blocks | [JSON](../schemes/6x21x32_m2380_Q.json.gz) · [TXT](../schemes/6x21x32_2380.txt.gz) · [Maple](maple/6x21x32_rank2380_tensor.mpl.gz) |
| ⟨6,22,23⟩ | 1895 | 1858 | **1852** | Q | grouped blocks | [JSON](../schemes/6x22x23_m1852_Q.json.gz) · [TXT](../schemes/6x22x23_1852.txt.gz) · [Maple](maple/6x22x23_rank1852_tensor.mpl.gz) |
| ⟨6,24,31⟩ | 2664 | 2628 | **2619** | Q | unequal blocks | [JSON](../schemes/6x24x31_m2619_Q.json.gz) · [TXT](../schemes/6x24x31_2619.txt.gz) · [Maple](maple/6x24x31_rank2619_tensor.mpl.gz) |
| ⟨6,24,32⟩ | 2742 | 2723 | **2718** | Q | unequal blocks | [JSON](../schemes/6x24x32_m2718_Q.json.gz) · [TXT](../schemes/6x24x32_2718.txt.gz) · [Maple](maple/6x24x32_rank2718_tensor.mpl.gz) |
| ⟨6,25,27⟩ | 2482 | 2446 | **2437** | Q | unequal blocks | [JSON](../schemes/6x25x27_m2437_Q.json.gz) · [TXT](../schemes/6x25x27_2437.txt.gz) · [Maple](maple/6x25x27_rank2437_tensor.mpl.gz) |
| ⟨6,25,30⟩ | 2700 | 2662 | **2660** | Q | unequal blocks | [JSON](../schemes/6x25x30_m2660_Q.json.gz) · [TXT](../schemes/6x25x30_2660.txt.gz) · [Maple](maple/6x25x30_rank2660_tensor.mpl.gz) |
| ⟨6,26,27⟩ | 2569 | 2553 | **2545** | Q | unequal blocks | [JSON](../schemes/6x26x27_m2545_Q.json.gz) · [TXT](../schemes/6x26x27_2545.txt.gz) · [Maple](maple/6x26x27_rank2545_tensor.mpl.gz) |
| ⟨6,27,31⟩ | 3002 | 2997 | **2948** | Q | unequal blocks | [JSON](../schemes/6x27x31_m2948_Q.json.gz) · [TXT](../schemes/6x27x31_2948.txt.gz) · [Maple](maple/6x27x31_rank2948_tensor.mpl.gz) |
| ⟨6,27,32⟩ | 3089 | 3096 | **3065** | Q | unequal blocks | [JSON](../schemes/6x27x32_m3065_Q.json.gz) · [TXT](../schemes/6x27x32_3065.txt.gz) · [Maple](maple/6x27x32_rank3065_tensor.mpl.gz) |
| ⟨6,28,31⟩ | 3138 | 3096 | **3090** | ZT | unequal blocks | [JSON](../schemes/6x28x31_m3090_ZT.json.gz) · [TXT](../schemes/6x28x31_3090.txt.gz) · [Maple](maple/6x28x31_rank3090_tensor.mpl.gz) |
| ⟨6,28,32⟩ | 3212 | 3190 | **3180** | ZT | unequal blocks | [JSON](../schemes/6x28x32_m3180_ZT.json.gz) · [TXT](../schemes/6x28x32_3180.txt.gz) · [Maple](maple/6x28x32_rank3180_tensor.mpl.gz) |
| ⟨6,30,31⟩ | 3328 | 3295 | **3277** | Q | unequal blocks | [JSON](../schemes/6x30x31_m3277_Q.json.gz) · [TXT](../schemes/6x30x31_3277.txt.gz) · [Maple](maple/6x30x31_rank3277_tensor.mpl.gz) |
| ⟨6,31,32⟩ | 3592 | 3546 | **3534** | Z | unequal blocks | [JSON](../schemes/6x31x32_m3534_Z.json.gz) · [TXT](../schemes/6x31x32_3534.txt.gz) · [Maple](maple/6x31x32_rank3534_tensor.mpl.gz) |
| ⟨6,32,32⟩ | 3648 | 3651 | **3633** | Z | unequal blocks | [JSON](../schemes/6x32x32_m3633_Z.json.gz) · [TXT](../schemes/6x32x32_3633.txt.gz) · [Maple](maple/6x32x32_rank3633_tensor.mpl.gz) |

### Dimension 7

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨7,7,10⟩ | 345 | 345 | **344** | Q | folded | [JSON](../schemes/7x7x10_m344_Q.json.gz) · [TXT](../schemes/7x7x10_344.txt.gz) · [Maple](maple/7x7x10_rank344_tensor.mpl.gz) |
| ⟨7,7,11⟩ | 376 | 376 | **375** | Q | folded | [JSON](../schemes/7x7x11_m375_Q.json.gz) · [TXT](../schemes/7x7x11_375.txt.gz) · [Maple](maple/7x7x11_rank375_tensor.mpl.gz) |
| ⟨7,7,12⟩ | 402 | 402 | **400** | Q | folded | [JSON](../schemes/7x7x12_m400_Q.json.gz) · [TXT](../schemes/7x7x12_400.txt.gz) · [Maple](maple/7x7x12_rank400_tensor.mpl.gz) |
| ⟨7,7,15⟩ | 507 | 503 | ~~493~~<br>[Superseded by 483](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json) | ZT | cyclic | [JSON](../schemes/7x7x15_m493_ZT.json) · [TXT](../schemes/7x7x15_493.txt) · [Maple](maple/7x7x15_rank493_tensor.mpl) |
| ⟨7,7,16⟩ | 537 | 535 | **496** | ZT | cyclic | [JSON](../schemes/7x7x16_m496_ZT.json) · [TXT](../schemes/7x7x16_496.txt) · [Maple](maple/7x7x16_rank496_tensor.mpl) |
| ⟨7,8,11⟩ | 422 | 422 | **421** | Q | folded | [JSON](../schemes/7x8x11_m421_Q.json.gz) · [TXT](../schemes/7x8x11_421.txt.gz) · [Maple](maple/7x8x11_rank421_tensor.mpl.gz) |
| ⟨7,8,12⟩ | 452 | 452 | **450** | Q | folded | [JSON](../schemes/7x8x12_m450_Q.json.gz) · [TXT](../schemes/7x8x12_450.txt.gz) · [Maple](maple/7x8x12_rank450_tensor.mpl.gz) |
| ⟨7,8,13⟩ | 495 | 495 | **494** | Q | folded | [JSON](../schemes/7x8x13_m494_Q.json.gz) · [TXT](../schemes/7x8x13_494.txt.gz) · [Maple](maple/7x8x13_rank494_tensor.mpl.gz) |
| ⟨7,8,17⟩ | 635 | 636 | **616** | ZT | elimination | [JSON](../schemes/7x8x17_m616_ZT.json.gz) · [TXT](../schemes/7x8x17_616.txt.gz) · [Maple](maple/7x8x17_rank616_tensor.mpl.gz) |
| ⟨7,8,18⟩ | 665 | 665 | **656** | Q | folded | [JSON](../schemes/7x8x18_m656_Q.json.gz) · [TXT](../schemes/7x8x18_656.txt.gz) · [Maple](maple/7x8x18_rank656_tensor.mpl.gz) |
| ⟨7,8,19⟩ | 705 | 705 | **698** | Q | folded | [JSON](../schemes/7x8x19_m698_Q.json.gz) · [TXT](../schemes/7x8x19_698.txt.gz) · [Maple](maple/7x8x19_rank698_tensor.mpl.gz) |
| ⟨7,8,20⟩ | 736 | 736 | **730** | Q | folded | [JSON](../schemes/7x8x20_m730_Q.json.gz) · [TXT](../schemes/7x8x20_730.txt.gz) · [Maple](maple/7x8x20_rank730_tensor.mpl.gz) |
| ⟨7,8,25⟩ | 928 | 927 | **922** | Q | block sum | [JSON](../schemes/7x8x25_m922_Q.json.gz) · [TXT](../schemes/7x8x25_922.txt.gz) · [Maple](maple/7x8x25_rank922_tensor.mpl.gz) |
| ⟨7,8,29⟩ | 1076 | 1075 | **1066** | Q | block sum | [JSON](../schemes/7x8x29_m1066_Q.json.gz) · [TXT](../schemes/7x8x29_1066.txt.gz) · [Maple](maple/7x8x29_rank1066_tensor.mpl.gz) |
| ⟨7,8,30⟩ | 1112 | 1108 | **1106** | Q | folded | [JSON](../schemes/7x8x30_m1106_Q.json.gz) · [TXT](../schemes/7x8x30_1106.txt.gz) · [Maple](maple/7x8x30_rank1106_tensor.mpl.gz) |
| ⟨7,9,22⟩ | 909 | 898 | **894** | Q | grouped blocks | [JSON](../schemes/7x9x22_m894_Q.json.gz) · [TXT](../schemes/7x9x22_894.txt.gz) · [Maple](maple/7x9x22_rank894_tensor.mpl.gz) |
| ⟨7,9,27⟩ | 1109 | 1100 | **1089** | Q | grouped blocks | [JSON](../schemes/7x9x27_m1089_Q.json.gz) · [TXT](../schemes/7x9x27_1089.txt.gz) · [Maple](maple/7x9x27_rank1089_tensor.mpl.gz) |
| ⟨7,10,22⟩ | 1018 | 1014 | **1007** | Q | grouped blocks | [JSON](../schemes/7x10x22_m1007_Q.json.gz) · [TXT](../schemes/7x10x22_1007.txt.gz) · [Maple](maple/7x10x22_rank1007_tensor.mpl.gz) |
| ⟨7,10,27⟩ | 1248 | 1229 | **1221** | Q | subspace | [JSON](../schemes/7x10x27_m1221_Q.json.gz) · [TXT](../schemes/7x10x27_1221.txt.gz) · [Maple](maple/7x10x27_rank1221_tensor.mpl.gz) |
| ⟨7,10,29⟩ | 1342 | 1324 | **1321** | Q | unequal blocks | [JSON](../schemes/7x10x29_m1321_Q.json.gz) · [TXT](../schemes/7x10x29_1321.txt.gz) · [Maple](maple/7x10x29_rank1321_tensor.mpl.gz) |
| ⟨7,11,16⟩ | 822 | 818 | **816** | Z | grouped blocks | [JSON](../schemes/7x11x16_m816_Z.json.gz) · [TXT](../schemes/7x11x16_816.txt.gz) · [Maple](maple/7x11x16_rank816_tensor.mpl.gz) |
| ⟨7,11,18⟩ | 910 | 903 | **893** | Q | grouped blocks | [JSON](../schemes/7x11x18_m893_Q.json.gz) · [TXT](../schemes/7x11x18_893.txt.gz) · [Maple](maple/7x11x18_rank893_tensor.mpl.gz) |
| ⟨7,11,19⟩ | 970 | 967 | **954** | Q | grouped blocks | [JSON](../schemes/7x11x19_m954_Q.json.gz) · [TXT](../schemes/7x11x19_954.txt.gz) · [Maple](maple/7x11x19_rank954_tensor.mpl.gz) |
| ⟨7,11,21⟩ | 1063 | 1058 | **1048** | Q | grouped blocks | [JSON](../schemes/7x11x21_m1048_Q.json.gz) · [TXT](../schemes/7x11x21_1048.txt.gz) · [Maple](maple/7x11x21_rank1048_tensor.mpl.gz) |
| ⟨7,11,27⟩ | 1351 | 1330 | **1327** | Q | folded | [JSON](../schemes/7x11x27_m1327_Q.json.gz) · [TXT](../schemes/7x11x27_1327.txt.gz) · [Maple](maple/7x11x27_rank1327_tensor.mpl.gz) |
| ⟨7,12,27⟩ | 1434 | 1427 | **1416** | Q | shortened blocks | [JSON](../schemes/7x12x27_m1416_Q.json) · [TXT](../schemes/7x12x27_1416.txt) · [Maple](maple/7x12x27_rank1416_tensor.mpl) |
| ⟨7,12,28⟩ | 1494 | 1485 | **1479** | Q | subspace | [JSON](../schemes/7x12x28_m1479_Q.json.gz) · [TXT](../schemes/7x12x28_1479.txt.gz) · [Maple](maple/7x12x28_rank1479_tensor.mpl.gz) |
| ⟨7,13,17⟩ | 1026 | 1023 | **1022** | Q | unequal blocks | [JSON](../schemes/7x13x17_m1022_Q.json.gz) · [TXT](../schemes/7x13x17_1022.txt.gz) · [Maple](maple/7x13x17_rank1022_tensor.mpl.gz) |
| ⟨7,13,20⟩ | 1199 | 1188 | **1185** | Q | unequal blocks | [JSON](../schemes/7x13x20_m1185_Q.json.gz) · [TXT](../schemes/7x13x20_1185.txt.gz) · [Maple](maple/7x13x20_rank1185_tensor.mpl.gz) |
| ⟨7,13,21⟩ | 1248 | 1244 | **1241** | Q | unequal blocks | [JSON](../schemes/7x13x21_m1241_Q.json.gz) · [TXT](../schemes/7x13x21_1241.txt.gz) · [Maple](maple/7x13x21_rank1241_tensor.mpl.gz) |
| ⟨7,13,22⟩ | 1312 | 1296 | **1293** | Q | unequal blocks | [JSON](../schemes/7x13x22_m1293_Q.json.gz) · [TXT](../schemes/7x13x22_1293.txt.gz) · [Maple](maple/7x13x22_rank1293_tensor.mpl.gz) |
| ⟨7,13,23⟩ | 1356 | 1352 | **1349** | Q | unequal blocks | [JSON](../schemes/7x13x23_m1349_Q.json.gz) · [TXT](../schemes/7x13x23_1349.txt.gz) · [Maple](maple/7x13x23_rank1349_tensor.mpl.gz) |
| ⟨7,13,27⟩ | 1575 | 1571 | **1566** | Q | subspace | [JSON](../schemes/7x13x27_m1566_Q.json.gz) · [TXT](../schemes/7x13x27_1566.txt.gz) · [Maple](maple/7x13x27_rank1566_tensor.mpl.gz) |
| ⟨7,14,31⟩ | 1958 | 1901 | **1868** | ZT | elimination | [JSON](../schemes/7x14x31_m1868_ZT.json.gz) · [TXT](../schemes/7x14x31_1868.txt.gz) · [Maple](maple/7x14x31_rank1868_tensor.mpl.gz) |
| ⟨7,15,17⟩ | 1166 | 1165 | **1161** | ZT | block sum | [JSON](../schemes/7x15x17_m1161_ZT.json.gz) · [TXT](../schemes/7x15x17_1161.txt.gz) · [Maple](maple/7x15x17_rank1161_tensor.mpl.gz) |
| ⟨7,15,32⟩ | 2110 | 2061 | **2016** | ZT | cyclic | [JSON](../schemes/7x15x32_m2016_ZT.json) · [TXT](../schemes/7x15x32_2016.txt) · [Maple](maple/7x15x32_rank2016_tensor.mpl) |
| ⟨7,16,22⟩ | 1591 | 1557 | **1546** | Q | grouped blocks | [JSON](../schemes/7x16x22_m1546_Q.json.gz) · [TXT](../schemes/7x16x22_1546.txt.gz) · [Maple](maple/7x16x22_rank1546_tensor.mpl.gz) |
| ⟨7,16,27⟩ | 1935 | 1890 | **1884** | Q | grouped blocks | [JSON](../schemes/7x16x27_m1884_Q.json.gz) · [TXT](../schemes/7x16x27_1884.txt.gz) · [Maple](maple/7x16x27_rank1884_tensor.mpl.gz) |
| ⟨7,16,28⟩ | 1990 | 1955 | **1950** | Q | grouped blocks | [JSON](../schemes/7x16x28_m1950_Q.json.gz) · [TXT](../schemes/7x16x28_1950.txt.gz) · [Maple](maple/7x16x28_rank1950_tensor.mpl.gz) |
| ⟨7,20,22⟩ | 1966 | 1940 | **1938** | Z | grouped blocks | [JSON](../schemes/7x20x22_m1938_Z.json.gz) · [TXT](../schemes/7x20x22_1938.txt.gz) · [Maple](maple/7x20x22_rank1938_tensor.mpl.gz) |
| ⟨7,20,28⟩ | 2440 | 2436 | **2430** | Q | grouped blocks | [JSON](../schemes/7x20x28_m2430_Q.json.gz) · [TXT](../schemes/7x20x28_2430.txt.gz) · [Maple](maple/7x20x28_rank2430_tensor.mpl.gz) |
| ⟨7,26,27⟩ | 3041 | 3038 | **3029** | Q | elimination | [JSON](../schemes/7x26x27_m3029_Q.json.gz) · [TXT](../schemes/7x26x27_3029.txt.gz) · [Maple](maple/7x26x27_rank3029_tensor.mpl.gz) |
| ⟨7,27,27⟩ | 3123 | 3123 | **3117** | Q | shortened blocks | [JSON](../schemes/7x27x27_m3117_Q.json) · [TXT](../schemes/7x27x27_3117.txt) · [Maple](maple/7x27x27_rank3117_tensor.mpl) |
| ⟨7,27,29⟩ | 3358 | 3358 | **3357** | Q | folded | [JSON](../schemes/7x27x29_m3357_Q.json.gz) · [TXT](../schemes/7x27x29_3357.txt.gz) · [Maple](maple/7x27x29_rank3357_tensor.mpl.gz) |
| ⟨7,27,32⟩ | 3710 | 3691 | **3672** | Q | unequal blocks | [JSON](../schemes/7x27x32_m3672_Q.json.gz) · [TXT](../schemes/7x27x32_3672.txt.gz) · [Maple](maple/7x27x32_rank3672_tensor.mpl.gz) |
| ⟨7,28,28⟩ | 3384 | 3354 | **3339** | Q | subspace | [JSON](../schemes/7x28x28_m3339_Q.json.gz) · [TXT](../schemes/7x28x28_3339.txt.gz) · [Maple](maple/7x28x28_rank3339_tensor.mpl.gz) |
| ⟨7,28,31⟩ | 3749 | 3694 | **3686** | Q | unequal blocks | [JSON](../schemes/7x28x31_m3686_Q.json.gz) · [TXT](../schemes/7x28x31_3686.txt.gz) · [Maple](maple/7x28x31_rank3686_tensor.mpl.gz) |
| ⟨7,28,32⟩ | 3836 | 3812 | **3764** | Q | unequal blocks | [JSON](../schemes/7x28x32_m3764_Q.json.gz) · [TXT](../schemes/7x28x32_3764.txt.gz) · [Maple](maple/7x28x32_rank3764_tensor.mpl.gz) |
| ⟨7,29,31⟩ | 3884 | 3840 | **3821** | Q | unequal blocks | [JSON](../schemes/7x29x31_m3821_Q.json.gz) · [TXT](../schemes/7x29x31_3821.txt.gz) · [Maple](maple/7x29x31_rank3821_tensor.mpl.gz) |
| ⟨7,30,31⟩ | 3996 | 3946 | **3945** | Q | unequal blocks | [JSON](../schemes/7x30x31_m3945_Q.json.gz) · [TXT](../schemes/7x30x31_3945.txt.gz) · [Maple](maple/7x30x31_rank3945_tensor.mpl.gz) |
| ⟨7,32,32⟩ | 4330 | 4330 | **4288** | Q | unequal blocks | [JSON](../schemes/7x32x32_m4288_Q.json.gz) · [TXT](../schemes/7x32x32_4288.txt.gz) · [Maple](maple/7x32x32_rank4288_tensor.mpl.gz) |

### Dimension 8

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨8,8,11⟩ | 474 | 474 | **471** | Q | folded | [JSON](../schemes/8x8x11_m471_Q.json.gz) · [TXT](../schemes/8x8x11_471.txt.gz) · [Maple](maple/8x8x11_rank471_tensor.mpl.gz) |
| ⟨8,8,13⟩ | 559 | 559 | **554** | Q | grouped blocks | [JSON](../schemes/8x8x13_m554_Q.json.gz) · [TXT](../schemes/8x8x13_554.txt.gz) · [Maple](maple/8x8x13_rank554_tensor.mpl.gz) |
| ⟨8,8,18⟩ | 728 | 728 | **711** | ZT | cyclic | [JSON](../schemes/8x8x18_m711_ZT.json) · [TXT](../schemes/8x8x18_711.txt) · [Maple](maple/8x8x18_rank711_tensor.mpl) |
| ⟨8,8,31⟩ | 1276 | 1275 | **1265** | Q | earlier sum | [JSON](../schemes/8x8x31_m1265_Q.json.gz) · [TXT](../schemes/8x8x31_1265.txt.gz) · [Maple](maple/8x8x31_rank1265_tensor.mpl.gz) |
| ⟨8,8,32⟩ | 1309 | 1302 | **1274** | Q | projected grid | [JSON](../schemes/8x8x32_m1274_Q.json.gz) · [TXT](../schemes/8x8x32_1274.txt.gz) · [Maple](maple/8x8x32_rank1274_tensor.mpl.gz) |
| ⟨8,9,22⟩ | 1005 | 994 | **989** | Q | grouped products | [JSON](../schemes/8x9x22_m989_Q.json) · [TXT](../schemes/8x9x22_989.txt) · [Maple](maple/8x9x22_rank989_tensor.mpl) |
| ⟨8,9,23⟩ | 1052 | 1029 | **1020** | Q | grouped products | [JSON](../schemes/8x9x23_m1020_Q.json) · [TXT](../schemes/8x9x23_1020.txt) · [Maple](maple/8x9x23_rank1020_tensor.mpl) |
| ⟨8,9,25⟩ | 1134 | 1134 | **1110** | Q | grouped products | [JSON](../schemes/8x9x25_m1110_Q.json) · [TXT](../schemes/8x9x25_1110.txt) · [Maple](maple/8x9x25_rank1110_tensor.mpl) |
| ⟨8,9,27⟩ | 1224 | 1215 | **1185** | Q | grouped blocks | [JSON](../schemes/8x9x27_m1185_Q.json.gz) · [TXT](../schemes/8x9x27_1185.txt.gz) · [Maple](maple/8x9x27_rank1185_tensor.mpl.gz) |
| ⟨8,9,29⟩ | 1320 | 1307 | **1293** | Q | earlier sum | [JSON](../schemes/8x9x29_m1293_Q.json.gz) · [TXT](../schemes/8x9x29_1293.txt.gz) · [Maple](maple/8x9x29_rank1293_tensor.mpl.gz) |
| ⟨8,10,22⟩ | 1120 | 1116 | **1114** | Q | grouped blocks | [JSON](../schemes/8x10x22_m1114_Q.json.gz) · [TXT](../schemes/8x10x22_1114.txt.gz) · [Maple](maple/8x10x22_rank1114_tensor.mpl.gz) |
| ⟨8,10,23⟩ | 1176 | 1168 | **1163** | Q | grouped products | [JSON](../schemes/8x10x23_m1163_Q.json) · [TXT](../schemes/8x10x23_1163.txt) · [Maple](maple/8x10x23_rank1163_tensor.mpl) |
| ⟨8,10,26⟩ | 1332 | 1317 | **1312** | Q | subspace | [JSON](../schemes/8x10x26_m1312_Q.json.gz) · [TXT](../schemes/8x10x26_1312.txt.gz) · [Maple](maple/8x10x26_rank1312_tensor.mpl.gz) |
| ⟨8,10,27⟩ | 1371 | 1362 | **1344** | Q | subspace | [JSON](../schemes/8x10x27_m1344_Q.json.gz) · [TXT](../schemes/8x10x27_1344.txt.gz) · [Maple](maple/8x10x27_rank1344_tensor.mpl.gz) |
| ⟨8,10,29⟩ | 1478 | 1462 | **1458** | Q | subspace | [JSON](../schemes/8x10x29_m1458_Q.json.gz) · [TXT](../schemes/8x10x29_1458.txt.gz) · [Maple](maple/8x10x29_rank1458_tensor.mpl.gz) |
| ⟨8,11,19⟩ | 1085 | 1071 | **1057** | Q | grouped blocks | [JSON](../schemes/8x11x19_m1057_Q.json.gz) · [TXT](../schemes/8x11x19_1057.txt.gz) · [Maple](maple/8x11x19_rank1057_tensor.mpl.gz) |
| ⟨8,11,22⟩ | 1247 | 1224 | **1222** | Q | grouped blocks | [JSON](../schemes/8x11x22_m1222_Q.json.gz) · [TXT](../schemes/8x11x22_1222.txt.gz) · [Maple](maple/8x11x22_rank1222_tensor.mpl.gz) |
| ⟨8,11,27⟩ | 1476 | 1471 | **1464** | Q | shortened blocks | [JSON](../schemes/8x11x27_m1464_Q.json) · [TXT](../schemes/8x11x27_1464.txt) · [Maple](maple/8x11x27_rank1464_tensor.mpl) |
| ⟨8,13,17⟩ | 1143 | 1142 | **1122** | Q | grouped products | [JSON](../schemes/8x13x17_m1122_Q.json) · [TXT](../schemes/8x13x17_1122.txt) · [Maple](maple/8x13x17_rank1122_tensor.mpl) |
| ⟨8,13,18⟩ | 1195 | 1178 | **1158** | Q | grouped products | [JSON](../schemes/8x13x18_m1158_Q.json) · [TXT](../schemes/8x13x18_1158.txt) · [Maple](maple/8x13x18_rank1158_tensor.mpl) |
| ⟨8,13,19⟩ | 1273 | 1269 | **1251** | Q | grouped products | [JSON](../schemes/8x13x19_m1251_Q.json) · [TXT](../schemes/8x13x19_1251.txt) · [Maple](maple/8x13x19_rank1251_tensor.mpl) |
| ⟨8,13,20⟩ | 1330 | 1316 | **1307** | Q | grouped products | [JSON](../schemes/8x13x20_m1307_Q.json) · [TXT](../schemes/8x13x20_1307.txt) · [Maple](maple/8x13x20_rank1307_tensor.mpl) |
| ⟨8,14,18⟩ | 1274 | 1258 | **1254** | Q | grouped products | [JSON](../schemes/8x14x18_m1254_Q.json) · [TXT](../schemes/8x14x18_1254.txt) · [Maple](maple/8x14x18_rank1254_tensor.mpl) |
| ⟨8,14,23⟩ | 1626 | 1610 | **1603** | Q | grouped products | [JSON](../schemes/8x14x23_m1603_Q.json) · [TXT](../schemes/8x14x23_1603.txt) · [Maple](maple/8x14x23_rank1603_tensor.mpl) |
| ⟨8,14,24⟩ | 1678 | 1653 | **1645** | Z | grouped products | [JSON](../schemes/8x14x24_m1645_Z.json) · [TXT](../schemes/8x14x24_1645.txt) · [Maple](maple/8x14x24_rank1645_tensor.mpl) |
| ⟨8,14,28⟩ | 1946 | 1920 | **1916** | Q | grouped products | [JSON](../schemes/8x14x28_m1916_Q.json) · [TXT](../schemes/8x14x28_1916.txt) · [Maple](maple/8x14x28_rank1916_tensor.mpl) |
| ⟨8,15,17⟩ | 1294 | 1284 | **1275** | Q | grouped products | [JSON](../schemes/8x15x17_m1275_Q.json) · [TXT](../schemes/8x15x17_1275.txt) · [Maple](maple/8x15x17_rank1275_tensor.mpl) |
| ⟨8,15,19⟩ | 1434 | 1427 | **1422** | Q | grouped products | [JSON](../schemes/8x15x19_m1422_Q.json) · [TXT](../schemes/8x15x19_1422.txt) · [Maple](maple/8x15x19_rank1422_tensor.mpl) |
| ⟨8,15,22⟩ | 1644 | 1623 | **1622** | Z | grouped products | [JSON](../schemes/8x15x22_m1622_Z.json) · [TXT](../schemes/8x15x22_1622.txt) · [Maple](maple/8x15x22_rank1622_tensor.mpl) |
| ⟨8,15,23⟩ | 1713 | 1686 | **1683** | Z | grouped products | [JSON](../schemes/8x15x23_m1683_Z.json) · [TXT](../schemes/8x15x23_1683.txt) · [Maple](maple/8x15x23_rank1683_tensor.mpl) |
| ⟨8,15,25⟩ | 1846 | 1818 | **1815** | Z | grouped products | [JSON](../schemes/8x15x25_m1815_Z.json) · [TXT](../schemes/8x15x25_1815.txt) · [Maple](maple/8x15x25_rank1815_tensor.mpl) |
| ⟨8,16,17⟩ | 1358 | 1352 | **1344** | Q | unequal blocks | [JSON](../schemes/8x16x17_m1344_Q.json.gz) · [TXT](../schemes/8x16x17_1344.txt.gz) · [Maple](maple/8x16x17_rank1344_tensor.mpl.gz) |
| ⟨8,16,23⟩ | 1823 | 1803 | **1802** | Q | grouped products | [JSON](../schemes/8x16x23_m1802_Q.json) · [TXT](../schemes/8x16x23_1802.txt) · [Maple](maple/8x16x23_rank1802_tensor.mpl) |
| ⟨8,16,27⟩ | 2072 | 2072 | **2070** | Q | grouped products | [JSON](../schemes/8x16x27_m2070_Q.json) · [TXT](../schemes/8x16x27_2070.txt) · [Maple](maple/8x16x27_rank2070_tensor.mpl) |
| ⟨8,16,29⟩ | 2260 | 2228 | **2221** | Q | grouped blocks | [JSON](../schemes/8x16x29_m2221_Q.json.gz) · [TXT](../schemes/8x16x29_2221.txt.gz) · [Maple](maple/8x16x29_rank2221_tensor.mpl.gz) |
| ⟨8,17,20⟩ | 1672 | 1666 | **1664** | Z | grouped products | [JSON](../schemes/8x17x20_m1664_Z.json) · [TXT](../schemes/8x17x20_1664.txt) · [Maple](maple/8x17x20_rank1664_tensor.mpl) |
| ⟨8,17,21⟩ | 1769 | 1757 | **1740** | Q | grouped products | [JSON](../schemes/8x17x21_m1740_Q.json) · [TXT](../schemes/8x17x21_1740.txt) · [Maple](maple/8x17x21_rank1740_tensor.mpl) |
| ⟨8,17,23⟩ | 1946 | 1923 | **1915** | Q | grouped products | [JSON](../schemes/8x17x23_m1915_Q.json) · [TXT](../schemes/8x17x23_1915.txt) · [Maple](maple/8x17x23_rank1915_tensor.mpl) |
| ⟨8,17,27⟩ | 2277 | 2241 | **2226** | Q | grouped products | [JSON](../schemes/8x17x27_m2226_Q.json) · [TXT](../schemes/8x17x27_2226.txt) · [Maple](maple/8x17x27_rank2226_tensor.mpl) |
| ⟨8,17,28⟩ | 2345 | 2311 | **2295** | Q | grouped products | [JSON](../schemes/8x17x28_m2295_Q.json) · [TXT](../schemes/8x17x28_2295.txt) · [Maple](maple/8x17x28_rank2295_tensor.mpl) |
| ⟨8,18,22⟩ | 1925 | 1924 | **1911** | Q | grouped products | [JSON](../schemes/8x18x22_m1911_Q.json) · [TXT](../schemes/8x18x22_1911.txt) · [Maple](maple/8x18x22_rank1911_tensor.mpl) |
| ⟨8,19,20⟩ | 1870 | 1850 | **1847** | Z | grouped products | [JSON](../schemes/8x19x20_m1847_Z.json) · [TXT](../schemes/8x19x20_1847.txt) · [Maple](maple/8x19x20_rank1847_tensor.mpl) |
| ⟨8,19,21⟩ | 1971 | 1948 | **1945** | Q | quotient sum | [JSON](../schemes/8x19x21_m1945_Q.json.gz) · [TXT](../schemes/8x19x21_1945.txt.gz) · [Maple](maple/8x19x21_rank1945_tensor.mpl.gz) |
| ⟨8,19,32⟩ | 2958 | 2916 | **2915** | Q | grouped products | [JSON](../schemes/8x19x32_m2915_Q.json) · [TXT](../schemes/8x19x32_2915.txt) · [Maple](maple/8x19x32_rank2915_tensor.mpl) |
| ⟨8,20,25⟩ | 2414 | 2386 | **2384** | Q | unequal blocks | [JSON](../schemes/8x20x25_m2384_Q.json.gz) · [TXT](../schemes/8x20x25_2384.txt.gz) · [Maple](maple/8x20x25_rank2384_tensor.mpl.gz) |
| ⟨8,20,29⟩ | 2800 | 2770 | **2768** | Q | unequal blocks | [JSON](../schemes/8x20x29_m2768_Q.json.gz) · [TXT](../schemes/8x20x29_2768.txt.gz) · [Maple](maple/8x20x29_rank2768_tensor.mpl.gz) |
| ⟨8,21,21⟩ | 2156 | 2142 | **2130** | Q | grouped products | [JSON](../schemes/8x21x21_m2130_Q.json) · [TXT](../schemes/8x21x21_2130.txt) · [Maple](maple/8x21x21_rank2130_tensor.mpl) |
| ⟨8,21,28⟩ | 2823 | 2793 | **2790** | Z | grouped products | [JSON](../schemes/8x21x28_m2790_Z.json) · [TXT](../schemes/8x21x28_2790.txt) · [Maple](maple/8x21x28_rank2790_tensor.mpl) |
| ⟨8,21,32⟩ | 3210 | 3179 | **3165** | Q | grouped products | [JSON](../schemes/8x21x32_m3165_Q.json) · [TXT](../schemes/8x21x32_3165.txt) · [Maple](maple/8x21x32_rank3165_tensor.mpl) |
| ⟨8,22,22⟩ | 2352 | 2355 | **2345** | Z | unequal blocks | [JSON](../schemes/8x22x22_m2345_Z.json.gz) · [TXT](../schemes/8x22x22_2345.txt.gz) · [Maple](maple/8x22x22_rank2345_tensor.mpl.gz) |
| ⟨8,23,28⟩ | 3086 | 3058 | **3050** | Q | unequal blocks | [JSON](../schemes/8x23x28_m3050_Q.json.gz) · [TXT](../schemes/8x23x28_3050.txt.gz) · [Maple](maple/8x23x28_rank3050_tensor.mpl.gz) |
| ⟨8,24,25⟩ | 2852 | 2844 | **2832** | Q | unequal blocks | [JSON](../schemes/8x24x25_m2832_Q.json.gz) · [TXT](../schemes/8x24x25_2832.txt.gz) · [Maple](maple/8x24x25_rank2832_tensor.mpl.gz) |
| ⟨8,24,27⟩ | 3074 | 3057 | **3045** | Q | grouped products | [JSON](../schemes/8x24x27_m3045_Q.json) · [TXT](../schemes/8x24x27_3045.txt) · [Maple](maple/8x24x27_rank3045_tensor.mpl) |
| ⟨8,25,26⟩ | 3107 | 3106 | **3094** | Q | unequal blocks | [JSON](../schemes/8x25x26_m3094_Q.json.gz) · [TXT](../schemes/8x25x26_3094.txt.gz) · [Maple](maple/8x25x26_rank3094_tensor.mpl.gz) |
| ⟨8,25,27⟩ | 3204 | 3204 | **3201** | Q | grouped products | [JSON](../schemes/8x25x27_m3201_Q.json) · [TXT](../schemes/8x25x27_3201.txt) · [Maple](maple/8x25x27_rank3201_tensor.mpl) |
| ⟨8,25,28⟩ | 3319 | 3302 | **3280** | Q | unequal blocks | [JSON](../schemes/8x25x28_m3280_Q.json.gz) · [TXT](../schemes/8x25x28_3280.txt.gz) · [Maple](maple/8x25x28_rank3280_tensor.mpl.gz) |
| ⟨8,25,31⟩ | 3666 | 3642 | **3635** | Q | unequal blocks | [JSON](../schemes/8x25x31_m3635_Q.json.gz) · [TXT](../schemes/8x25x31_3635.txt.gz) · [Maple](maple/8x25x31_rank3635_tensor.mpl.gz) |
| ⟨8,25,32⟩ | 3764 | 3754 | **3728** | Q | unequal blocks | [JSON](../schemes/8x25x32_m3728_Q.json.gz) · [TXT](../schemes/8x25x32_3728.txt.gz) · [Maple](maple/8x25x32_rank3728_tensor.mpl.gz) |
| ⟨8,26,31⟩ | 3799 | 3798 | **3752** | Q | unequal blocks | [JSON](../schemes/8x26x31_m3752_Q.json.gz) · [TXT](../schemes/8x26x31_3752.txt.gz) · [Maple](maple/8x26x31_rank3752_tensor.mpl.gz) |
| ⟨8,27,31⟩ | 3900 | 3895 | **3880** | Q | unequal blocks | [JSON](../schemes/8x27x31_m3880_Q.json.gz) · [TXT](../schemes/8x27x31_3880.txt.gz) · [Maple](maple/8x27x31_rank3880_tensor.mpl.gz) |
| ⟨8,27,32⟩ | 4025 | 3988 | **3968** | Q | unequal blocks | [JSON](../schemes/8x27x32_m3968_Q.json.gz) · [TXT](../schemes/8x27x32_3968.txt.gz) · [Maple](maple/8x27x32_rank3968_tensor.mpl.gz) |
| ⟨8,28,29⟩ | 3803 | 3788 | **3760** | Q | unequal blocks | [JSON](../schemes/8x28x29_m3760_Q.json.gz) · [TXT](../schemes/8x28x29_3760.txt.gz) · [Maple](maple/8x28x29_rank3760_tensor.mpl.gz) |
| ⟨8,29,29⟩ | 3945 | 3891 | **3889** | Q | unequal blocks | [JSON](../schemes/8x29x29_m3889_Q.json.gz) · [TXT](../schemes/8x29x29_3889.txt.gz) · [Maple](maple/8x29x29_rank3889_tensor.mpl.gz) |
| ⟨8,29,30⟩ | 4055 | 3985 | **3981** | Q | unequal blocks | [JSON](../schemes/8x29x30_m3981_Q.json.gz) · [TXT](../schemes/8x29x30_3981.txt.gz) · [Maple](maple/8x29x30_rank3981_tensor.mpl.gz) |
| ⟨8,30,31⟩ | 4316 | 4217 | **4214** | Z | unequal blocks | [JSON](../schemes/8x30x31_m4214_Z.json.gz) · [TXT](../schemes/8x30x31_4214.txt.gz) · [Maple](maple/8x30x31_rank4214_tensor.mpl.gz) |
| ⟨8,31,31⟩ | 4454 | 4386 | **4374** | Q | unequal blocks | [JSON](../schemes/8x31x31_m4374_Q.json.gz) · [TXT](../schemes/8x31x31_4374.txt.gz) · [Maple](maple/8x31x31_rank4374_tensor.mpl.gz) |

### Dimension 9

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨9,9,20⟩ | 1028 | 1002 | **980** | ZT | cyclic | [JSON](../schemes/9x9x20_m980_ZT.json) · [TXT](../schemes/9x9x20_980.txt) · [Maple](maple/9x9x20_rank980_tensor.mpl) |
| ⟨9,10,16⟩ | 916 | 916 | **914** | Q | grouped blocks | [JSON](../schemes/9x10x16_m914_Q.json.gz) · [TXT](../schemes/9x10x16_914.txt.gz) · [Maple](maple/9x10x16_rank914_tensor.mpl.gz) |
| ⟨9,10,21⟩ | 1184 | 1181 | **1170** | ZT | elimination | [JSON](../schemes/9x10x21_m1170_ZT.json.gz) · [TXT](../schemes/9x10x21_1170.txt.gz) · [Maple](maple/9x10x21_rank1170_tensor.mpl.gz) |
| ⟨9,10,27⟩ | 1523 | 1507 | **1467** | Q | grouped blocks | [JSON](../schemes/9x10x27_m1467_Q.json.gz) · [TXT](../schemes/9x10x27_1467.txt.gz) · [Maple](maple/9x10x27_rank1467_tensor.mpl.gz) |
| ⟨9,10,29⟩ | 1650 | 1611 | **1601** | Q | earlier sum | [JSON](../schemes/9x10x29_m1601_Q.json.gz) · [TXT](../schemes/9x10x29_1601.txt.gz) · [Maple](maple/9x10x29_rank1601_tensor.mpl.gz) |
| ⟨9,11,16⟩ | 987 | 987 | **981** | Q | grouped blocks | [JSON](../schemes/9x11x16_m981_Q.json.gz) · [TXT](../schemes/9x11x16_981.txt.gz) · [Maple](maple/9x11x16_rank981_tensor.mpl.gz) |
| ⟨9,11,22⟩ | 1374 | 1358 | **1335** | Q | grouped blocks | [JSON](../schemes/9x11x22_m1335_Q.json.gz) · [TXT](../schemes/9x11x22_1335.txt.gz) · [Maple](maple/9x11x22_rank1335_tensor.mpl.gz) |
| ⟨9,11,27⟩ | 1672 | 1646 | **1616** | Q | grouped blocks | [JSON](../schemes/9x11x27_m1616_Q.json.gz) · [TXT](../schemes/9x11x27_1616.txt.gz) · [Maple](maple/9x11x27_rank1616_tensor.mpl.gz) |
| ⟨9,13,27⟩ | 1949 | 1911 | **1908** | Z | grouped blocks | [JSON](../schemes/9x13x27_m1908_Z.json.gz) · [TXT](../schemes/9x13x27_1908.txt.gz) · [Maple](maple/9x13x27_rank1908_tensor.mpl.gz) |
| ⟨9,15,23⟩ | 1865 | 1844 | **1840** | Q | grouped blocks | [JSON](../schemes/9x15x23_m1840_Q.json.gz) · [TXT](../schemes/9x15x23_1840.txt.gz) · [Maple](maple/9x15x23_rank1840_tensor.mpl.gz) |
| ⟨9,19,27⟩ | 2747 | 2676 | **2673** | Q | unequal blocks | [JSON](../schemes/9x19x27_m2673_Q.json.gz) · [TXT](../schemes/9x19x27_2673.txt.gz) · [Maple](maple/9x19x27_rank2673_tensor.mpl.gz) |
| ⟨9,21,28⟩ | 3045 | 3017 | **3006** | Q | grouped blocks | [JSON](../schemes/9x21x28_m3006_Q.json.gz) · [TXT](../schemes/9x21x28_3006.txt.gz) · [Maple](maple/9x21x28_rank3006_tensor.mpl.gz) |
| ⟨9,21,29⟩ | 3139 | 3108 | **3093** | Q | grouped blocks | [JSON](../schemes/9x21x29_m3093_Q.json.gz) · [TXT](../schemes/9x21x29_3093.txt.gz) · [Maple](maple/9x21x29_rank3093_tensor.mpl.gz) |
| ⟨9,22,24⟩ | 2736 | 2706 | **2688** | Q | unequal blocks | [JSON](../schemes/9x22x24_m2688_Q.json.gz) · [TXT](../schemes/9x22x24_2688.txt.gz) · [Maple](maple/9x22x24_rank2688_tensor.mpl.gz) |
| ⟨9,23,26⟩ | 3147 | 3114 | **3107** | Q | grouped blocks | [JSON](../schemes/9x23x26_m3107_Q.json.gz) · [TXT](../schemes/9x23x26_3107.txt.gz) · [Maple](maple/9x23x26_rank3107_tensor.mpl.gz) |
| ⟨9,23,27⟩ | 3280 | 3231 | **3168** | Q | grouped blocks | [JSON](../schemes/9x23x27_m3168_Q.json.gz) · [TXT](../schemes/9x23x27_3168.txt.gz) · [Maple](maple/9x23x27_rank3168_tensor.mpl.gz) |
| ⟨9,24,25⟩ | 3120 | 3073 | **3068** | Q | shortened blocks | [JSON](../schemes/9x24x25_m3068_Q.json) · [TXT](../schemes/9x24x25_3068.txt) · [Maple](maple/9x24x25_rank3068_tensor.mpl) |
| ⟨9,24,26⟩ | 3236 | 3204 | **3140** | Q | shortened blocks | [JSON](../schemes/9x24x26_m3140_Q.json) · [TXT](../schemes/9x24x26_3140.txt) · [Maple](maple/9x24x26_rank3140_tensor.mpl) |
| ⟨9,24,27⟩ | 3320 | 3318 | **3200** | Q | 3×4×9 grid | [JSON](../schemes/9x24x27_m3200_Q.json) · [TXT](../schemes/9x24x27_3200.txt) · [Maple](maple/9x24x27_rank3200_tensor.mpl) |
| ⟨9,24,28⟩ | 3402 | 3402 | **3368** | Q | unequal blocks | [JSON](../schemes/9x24x28_m3368_Q.json.gz) · [TXT](../schemes/9x24x28_3368.txt.gz) · [Maple](maple/9x24x28_rank3368_tensor.mpl.gz) |
| ⟨9,24,29⟩ | 3576 | 3548 | **3520** | Q | 3×4×9 grid | [JSON](../schemes/9x24x29_m3520_Q.json) · [TXT](../schemes/9x24x29_3520.txt) · [Maple](maple/9x24x29_rank3520_tensor.mpl) |
| ⟨9,25,26⟩ | 3449 | 3387 | **3355** | Q | unequal blocks | [JSON](../schemes/9x25x26_m3355_Q.json.gz) · [TXT](../schemes/9x25x26_3355.txt.gz) · [Maple](maple/9x25x26_rank3355_tensor.mpl.gz) |
| ⟨9,25,27⟩ | 3563 | 3491 | **3398** | Q | unequal blocks | [JSON](../schemes/9x25x27_m3398_Q.json.gz) · [TXT](../schemes/9x25x27_3398.txt.gz) · [Maple](maple/9x25x27_rank3398_tensor.mpl.gz) |
| ⟨9,25,29⟩ | 3837 | 3749 | **3732** | Q | earlier sum | [JSON](../schemes/9x25x29_m3732_Q.json.gz) · [TXT](../schemes/9x25x29_3732.txt.gz) · [Maple](maple/9x25x29_rank3732_tensor.mpl.gz) |
| ⟨9,26,26⟩ | 3581 | 3522 | **3487** | Q | shortened blocks | [JSON](../schemes/9x26x26_m3487_Q.json) · [TXT](../schemes/9x26x26_3487.txt) · [Maple](maple/9x26x26_rank3487_tensor.mpl) |
| ⟨9,26,27⟩ | 3683 | 3643 | **3560** | Q | 3×4×9 grid | [JSON](../schemes/9x26x27_m3560_Q.json) · [TXT](../schemes/9x26x27_3560.txt) · [Maple](maple/9x26x27_rank3560_tensor.mpl) |
| ⟨9,26,32⟩ | 4348 | 4299 | **4298** | Q | shortened blocks | [JSON](../schemes/9x26x32_m4298_Q.json) · [TXT](../schemes/9x26x32_4298.txt) · [Maple](maple/9x26x32_rank4298_tensor.mpl) |
| ⟨9,27,27⟩ | 3861 | 3776 | **3736** | Q | 3×4×9 grid | [JSON](../schemes/9x27x27_m3736_Q.json) · [TXT](../schemes/9x27x27_3736.txt) · [Maple](maple/9x27x27_rank3736_tensor.mpl) |
| ⟨9,27,29⟩ | 4053 | 4020 | **4004** | Q | grouped blocks | [JSON](../schemes/9x27x29_m4004_Q.json.gz) · [TXT](../schemes/9x27x29_4004.txt.gz) · [Maple](maple/9x27x29_rank4004_tensor.mpl.gz) |
| ⟨9,27,31⟩ | 4323 | 4260 | **4242** | Q | unequal blocks | [JSON](../schemes/9x27x31_m4242_Q.json.gz) · [TXT](../schemes/9x27x31_4242.txt.gz) · [Maple](maple/9x27x31_rank4242_tensor.mpl.gz) |
| ⟨9,27,32⟩ | 4443 | 4420 | **4385** | Q | earlier sum | [JSON](../schemes/9x27x32_m4385_Q.json.gz) · [TXT](../schemes/9x27x32_4385.txt.gz) · [Maple](maple/9x27x32_rank4385_tensor.mpl.gz) |

### Dimension 10

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨10,10,20⟩ | 1246 | 1246 | **1220** | Q | interpolation | [JSON](../schemes/10x10x20_m1220_Q.json) · [TXT](../schemes/10x10x20_1220.txt) · [Maple](maple/10x10x20_rank1220_tensor.mpl) |
| ⟨10,10,22⟩ | 1365 | 1349 | **1309** | ZT | cyclic | [JSON](../schemes/10x10x22_m1309_ZT.json) · [TXT](../schemes/10x10x22_1309.txt) · [Maple](maple/10x10x22_rank1309_tensor.mpl) |
| ⟨10,11,12⟩ | 844 | 844 | **842** | Q | grouped blocks | [JSON](../schemes/10x11x12_m842_Q.json.gz) · [TXT](../schemes/10x11x12_842.txt.gz) · [Maple](maple/10x11x12_rank842_tensor.mpl.gz) |
| ⟨10,11,19⟩ | 1335 | 1324 | **1313** | Q | grouped blocks | [JSON](../schemes/10x11x19_m1313_Q.json.gz) · [TXT](../schemes/10x11x19_1313.txt.gz) · [Maple](maple/10x11x19_rank1313_tensor.mpl.gz) |
| ⟨10,11,23⟩ | 1575 | 1566 | **1540** | ZT | elimination | [JSON](../schemes/10x11x23_m1540_ZT.json.gz) · [TXT](../schemes/10x11x23_1540.txt.gz) · [Maple](maple/10x11x23_rank1540_tensor.mpl.gz) |
| ⟨10,11,24⟩ | 1612 | 1612 | **1601** | Q | grouped blocks | [JSON](../schemes/10x11x24_m1601_Q.json.gz) · [TXT](../schemes/10x11x24_1601.txt.gz) · [Maple](maple/10x11x24_rank1601_tensor.mpl.gz) |
| ⟨10,11,25⟩ | 1714 | 1698 | **1694** | Q | unequal blocks | [JSON](../schemes/10x11x25_m1694_Q.json.gz) · [TXT](../schemes/10x11x25_1694.txt.gz) · [Maple](maple/10x11x25_rank1694_tensor.mpl.gz) |
| ⟨10,11,28⟩ | 1919 | 1896 | **1892** | Q | grouped blocks | [JSON](../schemes/10x11x28_m1892_Q.json.gz) · [TXT](../schemes/10x11x28_1892.txt.gz) · [Maple](maple/10x11x28_rank1892_tensor.mpl.gz) |
| ⟨10,12,22⟩ | 1644 | 1622 | **1615** | Q | grouped blocks | [JSON](../schemes/10x12x22_m1615_Q.json.gz) · [TXT](../schemes/10x12x22_1615.txt.gz) · [Maple](maple/10x12x22_rank1615_tensor.mpl.gz) |
| ⟨10,13,20⟩ | 1636 | 1635 | **1628** | Z | grouped blocks | [JSON](../schemes/10x13x20_m1628_Z.json.gz) · [TXT](../schemes/10x13x20_1628.txt.gz) · [Maple](maple/10x13x20_rank1628_tensor.mpl.gz) |
| ⟨10,16,16⟩ | 1560 | 1560 | **1558** | Q | grouped blocks | [JSON](../schemes/10x16x16_m1558_Q.json.gz) · [TXT](../schemes/10x16x16_1558.txt.gz) · [Maple](maple/10x16x16_rank1558_tensor.mpl.gz) |
| ⟨10,16,24⟩ | 2316 | 2288 | **2280** | Q | grouped blocks | [JSON](../schemes/10x16x24_m2280_Q.json.gz) · [TXT](../schemes/10x16x24_2280.txt.gz) · [Maple](maple/10x16x24_rank2280_tensor.mpl.gz) |
| ⟨10,18,27⟩ | 2888 | 2865 | **2862** | Q | grouped blocks | [JSON](../schemes/10x18x27_m2862_Q.json.gz) · [TXT](../schemes/10x18x27_2862.txt.gz) · [Maple](maple/10x18x27_rank2862_tensor.mpl.gz) |
| ⟨10,19,24⟩ | 2723 | 2682 | **2680** | Q | unequal blocks | [JSON](../schemes/10x19x24_m2680_Q.json.gz) · [TXT](../schemes/10x19x24_2680.txt.gz) · [Maple](maple/10x19x24_rank2680_tensor.mpl.gz) |
| ⟨10,31,31⟩ | 5592 | 5558 | **5547** | Q | unequal blocks | [JSON](../schemes/10x31x31_m5547_Q.json.gz) · [TXT](../schemes/10x31x31_5547.txt.gz) · [Maple](maple/10x31x31_rank5547_tensor.mpl.gz) |

### Dimension 11

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨11,11,16⟩ | 1224 | 1224 | **1211** | Q | grouped blocks | [JSON](../schemes/11x11x16_m1211_Q.json.gz) · [TXT](../schemes/11x11x16_1211.txt.gz) · [Maple](maple/11x11x16_rank1211_tensor.mpl.gz) |
| ⟨11,11,17⟩ | 1313 | 1304 | **1299** | Q | grouped blocks | [JSON](../schemes/11x11x17_m1299_Q.json.gz) · [TXT](../schemes/11x11x17_1299.txt.gz) · [Maple](maple/11x11x17_rank1299_tensor.mpl.gz) |
| ⟨11,11,18⟩ | 1383 | 1350 | **1341** | Q | grouped blocks | [JSON](../schemes/11x11x18_m1341_Q.json.gz) · [TXT](../schemes/11x11x18_1341.txt.gz) · [Maple](maple/11x11x18_rank1341_tensor.mpl.gz) |
| ⟨11,11,23⟩ | 1708 | 1707 | **1683** | ZT | elimination | [JSON](../schemes/11x11x23_m1683_ZT.json.gz) · [TXT](../schemes/11x11x23_1683.txt.gz) · [Maple](maple/11x11x23_rank1683_tensor.mpl.gz) |
| ⟨11,11,24⟩ | 1748 | 1740 | **1704** | ZT | cyclic | [JSON](../schemes/11x11x24_m1704_ZT.json) · [TXT](../schemes/11x11x24_1704.txt) · [Maple](maple/11x11x24_rank1704_tensor.mpl) |
| ⟨11,12,17⟩ | 1369 | 1369 | **1360** | Q | grouped blocks | [JSON](../schemes/11x12x17_m1360_Q.json.gz) · [TXT](../schemes/11x12x17_1360.txt.gz) · [Maple](maple/11x12x17_rank1360_tensor.mpl.gz) |
| ⟨11,12,19⟩ | 1562 | 1526 | **1513** | Q | grouped blocks | [JSON](../schemes/11x12x19_m1513_Q.json.gz) · [TXT](../schemes/11x12x19_1513.txt.gz) · [Maple](maple/11x12x19_rank1513_tensor.mpl.gz) |
| ⟨11,13,14⟩ | 1268 | 1268 | **1264** | Q | grouped blocks | [JSON](../schemes/11x13x14_m1264_Q.json.gz) · [TXT](../schemes/11x13x14_1264.txt.gz) · [Maple](maple/11x13x14_rank1264_tensor.mpl.gz) |
| ⟨11,13,16⟩ | 1444 | 1444 | **1416** | Q | grouped blocks | [JSON](../schemes/11x13x16_m1416_Q.json.gz) · [TXT](../schemes/11x13x16_1416.txt.gz) · [Maple](maple/11x13x16_rank1416_tensor.mpl.gz) |
| ⟨11,13,20⟩ | 1795 | 1774 | **1769** | Z | grouped blocks | [JSON](../schemes/11x13x20_m1769_Z.json.gz) · [TXT](../schemes/11x13x20_1769.txt.gz) · [Maple](maple/11x13x20_rank1769_tensor.mpl.gz) |
| ⟨11,13,28⟩ | 2465 | 2440 | **2422** | Q | grouped blocks | [JSON](../schemes/11x13x28_m2422_Q.json.gz) · [TXT](../schemes/11x13x28_2422.txt.gz) · [Maple](maple/11x13x28_rank2422_tensor.mpl.gz) |
| ⟨11,13,32⟩ | 2811 | 2753 | **2750** | Q | grouped blocks | [JSON](../schemes/11x13x32_m2750_Q.json.gz) · [TXT](../schemes/11x13x32_2750.txt.gz) · [Maple](maple/11x13x32_rank2750_tensor.mpl.gz) |
| ⟨11,14,17⟩ | 1648 | 1644 | **1627** | Q | grouped blocks | [JSON](../schemes/11x14x17_m1627_Q.json.gz) · [TXT](../schemes/11x14x17_1627.txt.gz) · [Maple](maple/11x14x17_rank1627_tensor.mpl.gz) |
| ⟨11,14,18⟩ | 1735 | 1697 | **1682** | Q | grouped blocks | [JSON](../schemes/11x14x18_m1682_Q.json.gz) · [TXT](../schemes/11x14x18_1682.txt.gz) · [Maple](maple/11x14x18_rank1682_tensor.mpl.gz) |
| ⟨11,14,21⟩ | 2008 | 1995 | **1992** | Q | grouped blocks | [JSON](../schemes/11x14x21_m1992_Q.json.gz) · [TXT](../schemes/11x14x21_1992.txt.gz) · [Maple](maple/11x14x21_rank1992_tensor.mpl.gz) |
| ⟨11,14,27⟩ | 2559 | 2536 | **2493** | Q | grouped blocks | [JSON](../schemes/11x14x27_m2493_Q.json.gz) · [TXT](../schemes/11x14x27_2493.txt.gz) · [Maple](maple/11x14x27_rank2493_tensor.mpl.gz) |
| ⟨11,14,28⟩ | 2625 | 2604 | **2597** | Q | grouped blocks | [JSON](../schemes/11x14x28_m2597_Q.json.gz) · [TXT](../schemes/11x14x28_2597.txt.gz) · [Maple](maple/11x14x28_rank2597_tensor.mpl.gz) |
| ⟨11,14,32⟩ | 3022 | 2954 | **2950** | ZT | folded | [JSON](../schemes/11x14x32_m2950_ZT.json.gz) · [TXT](../schemes/11x14x32_2950.txt.gz) · [Maple](maple/11x14x32_rank2950_tensor.mpl.gz) |
| ⟨11,15,27⟩ | 2703 | 2646 | **2640** | Q | grouped blocks | [JSON](../schemes/11x15x27_m2640_Q.json.gz) · [TXT](../schemes/11x15x27_2640.txt.gz) · [Maple](maple/11x15x27_rank2640_tensor.mpl.gz) |
| ⟨11,16,16⟩ | 1724 | 1714 | **1698** | Q | grouped blocks | [JSON](../schemes/11x16x16_m1698_Q.json.gz) · [TXT](../schemes/11x16x16_1698.txt.gz) · [Maple](maple/11x16x16_rank1698_tensor.mpl.gz) |
| ⟨11,16,17⟩ | 1868 | 1811 | **1810** | Q | grouped blocks | [JSON](../schemes/11x16x17_m1810_Q.json.gz) · [TXT](../schemes/11x16x17_1810.txt.gz) · [Maple](maple/11x16x17_rank1810_tensor.mpl.gz) |
| ⟨11,16,19⟩ | 2074 | 2019 | **2013** | Q | grouped blocks | [JSON](../schemes/11x16x19_m2013_Q.json.gz) · [TXT](../schemes/11x16x19_2013.txt.gz) · [Maple](maple/11x16x19_rank2013_tensor.mpl.gz) |
| ⟨11,16,20⟩ | 2160 | 2136 | **2123** | Q | grouped blocks | [JSON](../schemes/11x16x20_m2123_Q.json.gz) · [TXT](../schemes/11x16x20_2123.txt.gz) · [Maple](maple/11x16x20_rank2123_tensor.mpl.gz) |
| ⟨11,16,25⟩ | 2641 | 2612 | **2601** | Q | grouped blocks | [JSON](../schemes/11x16x25_m2601_Q.json.gz) · [TXT](../schemes/11x16x25_2601.txt.gz) · [Maple](maple/11x16x25_rank2601_tensor.mpl.gz) |
| ⟨11,16,26⟩ | 2735 | 2721 | **2681** | Q | grouped blocks | [JSON](../schemes/11x16x26_m2681_Q.json.gz) · [TXT](../schemes/11x16x26_2681.txt.gz) · [Maple](maple/11x16x26_rank2681_tensor.mpl.gz) |
| ⟨11,16,29⟩ | 3067 | 3004 | **2975** | Q | grouped blocks | [JSON](../schemes/11x16x29_m2975_Q.json.gz) · [TXT](../schemes/11x16x29_2975.txt.gz) · [Maple](maple/11x16x29_rank2975_tensor.mpl.gz) |
| ⟨11,17,27⟩ | 3052 | 3027 | **3021** | Q | grouped blocks | [JSON](../schemes/11x17x27_m3021_Q.json.gz) · [TXT](../schemes/11x17x27_3021.txt.gz) · [Maple](maple/11x17x27_rank3021_tensor.mpl.gz) |
| ⟨11,17,28⟩ | 3135 | 3107 | **3105** | Q | grouped blocks | [JSON](../schemes/11x17x28_m3105_Q.json.gz) · [TXT](../schemes/11x17x28_3105.txt.gz) · [Maple](maple/11x17x28_rank3105_tensor.mpl.gz) |
| ⟨11,18,27⟩ | 3183 | 3136 | **3120** | Q | grouped blocks | [JSON](../schemes/11x18x27_m3120_Q.json.gz) · [TXT](../schemes/11x18x27_3120.txt.gz) · [Maple](maple/11x18x27_rank3120_tensor.mpl.gz) |
| ⟨11,20,22⟩ | 2932 | 2889 | **2879** | Q | grouped blocks | [JSON](../schemes/11x20x22_m2879_Q.json.gz) · [TXT](../schemes/11x20x22_2879.txt.gz) · [Maple](maple/11x20x22_rank2879_tensor.mpl.gz) |
| ⟨11,20,23⟩ | 3039 | 3011 | **3004** | Q | grouped blocks | [JSON](../schemes/11x20x23_m3004_Q.json.gz) · [TXT](../schemes/11x20x23_3004.txt.gz) · [Maple](maple/11x20x23_rank3004_tensor.mpl.gz) |
| ⟨11,20,26⟩ | 3424 | 3395 | **3387** | Z | grouped blocks | [JSON](../schemes/11x20x26_m3387_Z.json.gz) · [TXT](../schemes/11x20x26_3387.txt.gz) · [Maple](maple/11x20x26_rank3387_tensor.mpl.gz) |
| ⟨11,20,28⟩ | 3655 | 3609 | **3592** | Q | grouped blocks | [JSON](../schemes/11x20x28_m3592_Q.json.gz) · [TXT](../schemes/11x20x28_3592.txt.gz) · [Maple](maple/11x20x28_rank3592_tensor.mpl.gz) |
| ⟨11,29,32⟩ | 5953 | 5874 | **5868** | Q | grouped blocks | [JSON](../schemes/11x29x32_m5868_Q.json.gz) · [TXT](../schemes/11x29x32_5868.txt.gz) · [Maple](maple/11x29x32_rank5868_tensor.mpl.gz) |
| ⟨11,32,32⟩ | 6492 | 6474 | **6443** | Q | grouped blocks | [JSON](../schemes/11x32x32_m6443_Q.json.gz) · [TXT](../schemes/11x32x32_6443.txt.gz) · [Maple](maple/11x32x32_rank6443_tensor.mpl.gz) |

### Dimension 12

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨12,12,22⟩ | 1861 | 1854 | **1843** | Q | unequal blocks | [JSON](../schemes/12x12x22_m1843_Q.json.gz) · [TXT](../schemes/12x12x22_1843.txt.gz) · [Maple](maple/12x12x22_rank1843_tensor.mpl.gz) |
| ⟨12,12,29⟩ | 2404 | 2401 | **2400** | Q | grouped blocks | [JSON](../schemes/12x12x29_m2400_Q.json.gz) · [TXT](../schemes/12x12x29_2400.txt.gz) · [Maple](maple/12x12x29_rank2400_tensor.mpl.gz) |
| ⟨12,12,31⟩ | 2580 | 2548 | **2539** | Q | unequal blocks | [JSON](../schemes/12x12x31_m2539_Q.json.gz) · [TXT](../schemes/12x12x31_2539.txt.gz) · [Maple](maple/12x12x31_rank2539_tensor.mpl.gz) |
| ⟨12,13,22⟩ | 2065 | 2065 | **2047** | Q | unequal blocks | [JSON](../schemes/12x13x22_m2047_Q.json.gz) · [TXT](../schemes/12x13x22_2047.txt.gz) · [Maple](maple/12x13x22_rank2047_tensor.mpl.gz) |
| ⟨12,13,23⟩ | 2136 | 2112 | **2104** | Q | unequal blocks | [JSON](../schemes/12x13x23_m2104_Q.json.gz) · [TXT](../schemes/12x13x23_2104.txt.gz) · [Maple](maple/12x13x23_rank2104_tensor.mpl.gz) |
| ⟨12,13,24⟩ | 2184 | 2154 | **2144** | Q | unequal blocks | [JSON](../schemes/12x13x24_m2144_Q.json.gz) · [TXT](../schemes/12x13x24_2144.txt.gz) · [Maple](maple/12x13x24_rank2144_tensor.mpl.gz) |
| ⟨12,13,26⟩ | 2412 | 2387 | **2372** | Q | earlier sum | [JSON](../schemes/12x13x26_m2372_Q.json.gz) · [TXT](../schemes/12x13x26_2372.txt.gz) · [Maple](maple/12x13x26_rank2372_tensor.mpl.gz) |
| ⟨12,13,28⟩ | 2604 | 2571 | **2566** | Q | earlier sum | [JSON](../schemes/12x13x28_m2566_Q.json.gz) · [TXT](../schemes/12x13x28_2566.txt.gz) · [Maple](maple/12x13x28_rank2566_tensor.mpl.gz) |
| ⟨12,13,32⟩ | 2965 | 2926 | **2925** | Q | earlier sum | [JSON](../schemes/12x13x32_m2925_Q.json.gz) · [TXT](../schemes/12x13x32_2925.txt.gz) · [Maple](maple/12x13x32_rank2925_tensor.mpl.gz) |
| ⟨12,14,28⟩ | 2772 | 2760 | **2751** | Q | unequal blocks | [JSON](../schemes/12x14x28_m2751_Q.json.gz) · [TXT](../schemes/12x14x28_2751.txt.gz) · [Maple](maple/12x14x28_rank2751_tensor.mpl.gz) |
| ⟨12,16,17⟩ | 1971 | 1957 | **1941** | Q | grouped blocks | [JSON](../schemes/12x16x17_m1941_Q.json.gz) · [TXT](../schemes/12x16x17_1941.txt.gz) · [Maple](maple/12x16x17_rank1941_tensor.mpl.gz) |
| ⟨12,16,25⟩ | 2784 | 2748 | **2736** | Q | unequal blocks | [JSON](../schemes/12x16x25_m2736_Q.json.gz) · [TXT](../schemes/12x16x25_2736.txt.gz) · [Maple](maple/12x16x25_rank2736_tensor.mpl.gz) |
| ⟨12,16,26⟩ | 2879 | 2865 | **2862** | Q | unequal blocks | [JSON](../schemes/12x16x26_m2862_Q.json.gz) · [TXT](../schemes/12x16x26_2862.txt.gz) · [Maple](maple/12x16x26_rank2862_tensor.mpl.gz) |
| ⟨12,16,27⟩ | 2984 | 2964 | **2961** | Q | unequal blocks | [JSON](../schemes/12x16x27_m2961_Q.json.gz) · [TXT](../schemes/12x16x27_2961.txt.gz) · [Maple](maple/12x16x27_rank2961_tensor.mpl.gz) |
| ⟨12,17,26⟩ | 3108 | 3091 | **3080** | Q | folded | [JSON](../schemes/12x17x26_m3080_Q.json.gz) · [TXT](../schemes/12x17x26_3080.txt.gz) · [Maple](maple/12x17x26_rank3080_tensor.mpl.gz) |
| ⟨12,17,27⟩ | 3219 | 3206 | **3144** | Q | shortened blocks | [JSON](../schemes/12x17x27_m3144_Q.json) · [TXT](../schemes/12x17x27_3144.txt) · [Maple](maple/12x17x27_rank3144_tensor.mpl) |
| ⟨12,17,28⟩ | 3299 | 3290 | **3280** | Q | unequal blocks | [JSON](../schemes/12x17x28_m3280_Q.json.gz) · [TXT](../schemes/12x17x28_3280.txt.gz) · [Maple](maple/12x17x28_rank3280_tensor.mpl.gz) |
| ⟨12,18,22⟩ | 2736 | 2706 | **2688** | Q | unequal blocks | [JSON](../schemes/12x18x22_m2688_Q.json.gz) · [TXT](../schemes/12x18x22_2688.txt.gz) · [Maple](maple/12x18x22_rank2688_tensor.mpl.gz) |
| ⟨12,18,25⟩ | 3101 | 3073 | **3042** | Q | unequal blocks | [JSON](../schemes/12x18x25_m3042_Q.json.gz) · [TXT](../schemes/12x18x25_3042.txt.gz) · [Maple](maple/12x18x25_rank3042_tensor.mpl.gz) |
| ⟨12,18,26⟩ | 3228 | 3204 | **3140** | Q | shortened blocks | [JSON](../schemes/12x18x26_m3140_Q.json) · [TXT](../schemes/12x18x26_3140.txt) · [Maple](maple/12x18x26_rank3140_tensor.mpl) |
| ⟨12,18,27⟩ | 3320 | 3318 | **3200** | Q | 3×4×9 grid | [JSON](../schemes/12x18x27_m3200_Q.json) · [TXT](../schemes/12x18x27_3200.txt) · [Maple](maple/12x18x27_rank3200_tensor.mpl) |
| ⟨12,18,28⟩ | 3402 | 3402 | **3368** | Q | unequal blocks | [JSON](../schemes/12x18x28_m3368_Q.json.gz) · [TXT](../schemes/12x18x28_3368.txt.gz) · [Maple](maple/12x18x28_rank3368_tensor.mpl.gz) |
| ⟨12,18,29⟩ | 3588 | 3540 | **3515** | Q | 3×4×9 grid | [JSON](../schemes/12x18x29_m3515_Q.json) · [TXT](../schemes/12x18x29_3515.txt) · [Maple](maple/12x18x29_rank3515_tensor.mpl) |
| ⟨12,19,24⟩ | 3184 | 3110 | **3104** | Q | unequal blocks | [JSON](../schemes/12x19x24_m3104_Q.json.gz) · [TXT](../schemes/12x19x24_3104.txt.gz) · [Maple](maple/12x19x24_rank3104_tensor.mpl.gz) |
| ⟨12,19,26⟩ | 3484 | 3417 | **3382** | Q | unequal blocks | [JSON](../schemes/12x19x26_m3382_Q.json.gz) · [TXT](../schemes/12x19x26_3382.txt.gz) · [Maple](maple/12x19x26_rank3382_tensor.mpl.gz) |
| ⟨12,19,27⟩ | 3602 | 3509 | **3416** | Q | unequal blocks | [JSON](../schemes/12x19x27_m3416_Q.json.gz) · [TXT](../schemes/12x19x27_3416.txt.gz) · [Maple](maple/12x19x27_rank3416_tensor.mpl.gz) |
| ⟨12,19,28⟩ | 3694 | 3666 | **3644** | Q | earlier sum | [JSON](../schemes/12x19x28_m3644_Q.json.gz) · [TXT](../schemes/12x19x28_3644.txt.gz) · [Maple](maple/12x19x28_rank3644_tensor.mpl.gz) |
| ⟨12,19,29⟩ | 3846 | 3795 | **3746** | Q | earlier sum | [JSON](../schemes/12x19x29_m3746_Q.json.gz) · [TXT](../schemes/12x19x29_3746.txt.gz) · [Maple](maple/12x19x29_rank3746_tensor.mpl.gz) |
| ⟨12,19,30⟩ | 3960 | 3852 | **3825** | Q | unequal blocks | [JSON](../schemes/12x19x30_m3825_Q.json.gz) · [TXT](../schemes/12x19x30_3825.txt.gz) · [Maple](maple/12x19x30_rank3825_tensor.mpl.gz) |
| ⟨12,20,25⟩ | 3499 | 3452 | **3440** | Q | unequal blocks | [JSON](../schemes/12x20x25_m3440_Q.json.gz) · [TXT](../schemes/12x20x25_3440.txt.gz) · [Maple](maple/12x20x25_rank3440_tensor.mpl.gz) |
| ⟨12,20,27⟩ | 3744 | 3677 | **3668** | Q | 3×4×9 grid | [JSON](../schemes/12x20x27_m3668_Q.json) · [TXT](../schemes/12x20x27_3668.txt) · [Maple](maple/12x20x27_rank3668_tensor.mpl) |

### Dimension 13

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨13,13,27⟩ | 2782 | 2748 | **2713** | ZT | cyclic | [JSON](../schemes/13x13x27_m2713_ZT.json) · [TXT](../schemes/13x13x27_2713.txt) · [Maple](maple/13x13x27_rank2713_tensor.mpl) |
| ⟨13,13,28⟩ | 2874 | 2838 | **2716** | ZT | cyclic | [JSON](../schemes/13x13x28_m2716_ZT.json) · [TXT](../schemes/13x13x28_2716.txt) · [Maple](maple/13x13x28_rank2716_tensor.mpl) |
| ⟨13,13,31⟩ | 3203 | 3113 | **3069** | Q | elimination | [JSON](../schemes/13x13x31_m3069_Q.json.gz) · [TXT](../schemes/13x13x31_3069.txt.gz) · [Maple](maple/13x13x31_rank3069_tensor.mpl.gz) |
| ⟨13,13,32⟩ | 3287 | 3222 | **3169** | Q | elimination | [JSON](../schemes/13x13x32_m3169_Q.json.gz) · [TXT](../schemes/13x13x32_3169.txt.gz) · [Maple](maple/13x13x32_rank3169_tensor.mpl.gz) |
| ⟨13,14,27⟩ | 2987 | 2945 | **2935** | Q | folded | [JSON](../schemes/13x14x27_m2935_Q.json.gz) · [TXT](../schemes/13x14x27_2935.txt.gz) · [Maple](maple/13x14x27_rank2935_tensor.mpl.gz) |
| ⟨13,14,29⟩ | 3181 | 3149 | **3094** | ZT | elimination | [JSON](../schemes/13x14x29_m3094_ZT.json.gz) · [TXT](../schemes/13x14x29_3094.txt.gz) · [Maple](maple/13x14x29_rank3094_tensor.mpl.gz) |
| ⟨13,14,30⟩ | 3286 | 3199 | **3192** | ZT | folded | [JSON](../schemes/13x14x30_m3192_ZT.json.gz) · [TXT](../schemes/13x14x30_3192.txt.gz) · [Maple](maple/13x14x30_rank3192_tensor.mpl.gz) |
| ⟨13,14,31⟩ | 3417 | 3327 | **3267** | Q | folded | [JSON](../schemes/13x14x31_m3267_Q.json.gz) · [TXT](../schemes/13x14x31_3267.txt.gz) · [Maple](maple/13x14x31_rank3267_tensor.mpl.gz) |
| ⟨13,14,32⟩ | 3519 | 3443 | **3355** | Q | folded | [JSON](../schemes/13x14x32_m3355_Q.json.gz) · [TXT](../schemes/13x14x32_3355.txt.gz) · [Maple](maple/13x14x32_rank3355_tensor.mpl.gz) |
| ⟨13,16,16⟩ | 2022 | 2022 | **1984** | Q | unequal blocks | [JSON](../schemes/13x16x16_m1984_Q.json.gz) · [TXT](../schemes/13x16x16_1984.txt.gz) · [Maple](maple/13x16x16_rank1984_tensor.mpl.gz) |
| ⟨13,16,20⟩ | 2521 | 2512 | **2480** | Q | unequal blocks | [JSON](../schemes/13x16x20_m2480_Q.json.gz) · [TXT](../schemes/13x16x20_2480.txt.gz) · [Maple](maple/13x16x20_rank2480_tensor.mpl.gz) |
| ⟨13,16,22⟩ | 2757 | 2725 | **2722** | Q | unequal blocks | [JSON](../schemes/13x16x22_m2722_Q.json.gz) · [TXT](../schemes/13x16x22_2722.txt.gz) · [Maple](maple/13x16x22_rank2722_tensor.mpl.gz) |
| ⟨13,16,23⟩ | 2860 | 2831 | **2815** | Q | unequal blocks | [JSON](../schemes/13x16x23_m2815_Q.json.gz) · [TXT](../schemes/13x16x23_2815.txt.gz) · [Maple](maple/13x16x23_rank2815_tensor.mpl.gz) |
| ⟨13,16,24⟩ | 2942 | 2929 | **2880** | Q | unequal blocks | [JSON](../schemes/13x16x24_m2880_Q.json.gz) · [TXT](../schemes/13x16x24_2880.txt.gz) · [Maple](maple/13x16x24_rank2880_tensor.mpl.gz) |
| ⟨13,16,25⟩ | 3100 | 3100 | **3056** | Q | elimination | [JSON](../schemes/13x16x25_m3056_Q.json.gz) · [TXT](../schemes/13x16x25_3056.txt.gz) · [Maple](maple/13x16x25_rank3056_tensor.mpl.gz) |
| ⟨13,16,26⟩ | 3222 | 3194 | **3177** | Q | earlier sum | [JSON](../schemes/13x16x26_m3177_Q.json.gz) · [TXT](../schemes/13x16x26_3177.txt.gz) · [Maple](maple/13x16x26_rank3177_tensor.mpl.gz) |
| ⟨13,16,28⟩ | 3439 | 3431 | **3376** | Q | unequal blocks | [JSON](../schemes/13x16x28_m3376_Q.json.gz) · [TXT](../schemes/13x16x28_3376.txt.gz) · [Maple](maple/13x16x28_rank3376_tensor.mpl.gz) |
| ⟨13,16,29⟩ | 3562 | 3560 | **3552** | Q | unequal blocks | [JSON](../schemes/13x16x29_m3552_Q.json.gz) · [TXT](../schemes/13x16x29_3552.txt.gz) · [Maple](maple/13x16x29_rank3552_tensor.mpl.gz) |
| ⟨13,16,32⟩ | 3922 | 3882 | **3856** | Q | unequal blocks | [JSON](../schemes/13x16x32_m3856_Q.json.gz) · [TXT](../schemes/13x16x32_3856.txt.gz) · [Maple](maple/13x16x32_rank3856_tensor.mpl.gz) |
| ⟨13,18,27⟩ | 3726 | 3661 | **3653** | Q | unequal blocks | [JSON](../schemes/13x18x27_m3653_Q.json.gz) · [TXT](../schemes/13x18x27_3653.txt.gz) · [Maple](maple/13x18x27_rank3653_tensor.mpl.gz) |
| ⟨13,20,20⟩ | 3130 | 3085 | **3072** | Q | unequal blocks | [JSON](../schemes/13x20x20_m3072_Q.json.gz) · [TXT](../schemes/13x20x20_3072.txt.gz) · [Maple](maple/13x20x20_rank3072_tensor.mpl.gz) |
| ⟨13,20,22⟩ | 3428 | 3391 | **3382** | Z | grouped blocks | [JSON](../schemes/13x20x22_m3382_Z.json.gz) · [TXT](../schemes/13x20x22_3382.txt.gz) · [Maple](maple/13x20x22_rank3382_tensor.mpl.gz) |
| ⟨13,20,28⟩ | 4271 | 4271 | **4192** | Q | unequal blocks | [JSON](../schemes/13x20x28_m4192_Q.json.gz) · [TXT](../schemes/13x20x28_4192.txt.gz) · [Maple](maple/13x20x28_rank4192_tensor.mpl.gz) |
| ⟨13,20,32⟩ | 4834 | 4759 | **4742** | Q | grouped blocks | [JSON](../schemes/13x20x32_m4742_Q.json.gz) · [TXT](../schemes/13x20x32_4742.txt.gz) · [Maple](maple/13x20x32_rank4742_tensor.mpl.gz) |
| ⟨13,21,21⟩ | 3441 | 3355 | **3324** | Q | unequal blocks | [JSON](../schemes/13x21x21_m3324_Q.json.gz) · [TXT](../schemes/13x21x21_3324.txt.gz) · [Maple](maple/13x21x21_rank3324_tensor.mpl.gz) |
| ⟨13,27,28⟩ | 5750 | 5588 | **5544** | Q | unequal blocks | [JSON](../schemes/13x27x28_m5544_Q.json.gz) · [TXT](../schemes/13x27x28_5544.txt.gz) · [Maple](maple/13x27x28_rank5544_tensor.mpl.gz) |

### Dimension 14

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨14,14,26⟩ | 3035 | 3041 | **3016** | Q | folded | [JSON](../schemes/14x14x26_m3016_Q.json.gz) · [TXT](../schemes/14x14x26_3016.txt.gz) · [Maple](maple/14x14x26_rank3016_tensor.mpl.gz) |
| ⟨14,14,27⟩ | 3124 | 3131 | **3109** | Q | folded | [JSON](../schemes/14x14x27_m3109_Q.json.gz) · [TXT](../schemes/14x14x27_3109.txt.gz) · [Maple](maple/14x14x27_rank3109_tensor.mpl.gz) |
| ⟨14,14,30⟩ | 3418 | 3414 | **3345** | ZT | cyclic | [JSON](../schemes/14x14x30_m3345_ZT.json) · [TXT](../schemes/14x14x30_3345.txt) · [Maple](maple/14x14x30_rank3345_tensor.mpl) |
| ⟨14,14,31⟩ | 3575 | 3552 | **3433** | ZT | folded | [JSON](../schemes/14x14x31_m3433_ZT.json.gz) · [TXT](../schemes/14x14x31_3433.txt.gz) · [Maple](maple/14x14x31_rank3433_tensor.mpl.gz) |
| ⟨14,16,24⟩ | 3138 | 3138 | **3132** | Q | unequal blocks | [JSON](../schemes/14x16x24_m3132_Q.json.gz) · [TXT](../schemes/14x16x24_3132.txt.gz) · [Maple](maple/14x16x24_rank3132_tensor.mpl.gz) |
| ⟨14,17,21⟩ | 3027 | 2944 | **2940** | Q | grouped blocks | [JSON](../schemes/14x17x21_m2940_Q.json.gz) · [TXT](../schemes/14x17x21_2940.txt.gz) · [Maple](maple/14x17x21_rank2940_tensor.mpl.gz) |
| ⟨14,18,27⟩ | 3960 | 3906 | **3884** | Q | 3×4×9 grid | [JSON](../schemes/14x18x27_m3884_Q.json) · [TXT](../schemes/14x18x27_3884.txt) · [Maple](maple/14x18x27_rank3884_tensor.mpl) |
| ⟨14,19,27⟩ | 4258 | 4152 | **4139** | Q | earlier sum | [JSON](../schemes/14x19x27_m4139_Q.json.gz) · [TXT](../schemes/14x19x27_4139.txt.gz) · [Maple](maple/14x19x27_rank4139_tensor.mpl.gz) |
| ⟨14,20,32⟩ | 5152 | 5078 | **5022** | Q | grouped blocks | [JSON](../schemes/14x20x32_m5022_Q.json.gz) · [TXT](../schemes/14x20x32_5022.txt.gz) · [Maple](maple/14x20x32_rank5022_tensor.mpl.gz) |
| ⟨14,22,22⟩ | 4004 | 4004 | **4001** | Q | grouped blocks | [JSON](../schemes/14x22x22_m4001_Q.json.gz) · [TXT](../schemes/14x22x22_4001.txt.gz) · [Maple](maple/14x22x22_rank4001_tensor.mpl.gz) |

### Dimension 15

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨15,15,22⟩ | 2916 | 2888 | **2885** | Q | grouped blocks | [JSON](../schemes/15x15x22_m2885_Q.json.gz) · [TXT](../schemes/15x15x22_2885.txt.gz) · [Maple](maple/15x15x22_rank2885_tensor.mpl.gz) |
| ⟨15,15,23⟩ | 3025 | 2984 | **2976** | Q | grouped blocks | [JSON](../schemes/15x15x23_m2976_Q.json.gz) · [TXT](../schemes/15x15x23_2976.txt.gz) · [Maple](maple/15x15x23_rank2976_tensor.mpl.gz) |
| ⟨15,17,21⟩ | 3145 | 3136 | **3069** | Q | grouped blocks | [JSON](../schemes/15x17x21_m3069_Q.json.gz) · [TXT](../schemes/15x17x21_3069.txt.gz) · [Maple](maple/15x17x21_rank3069_tensor.mpl.gz) |
| ⟨15,27,28⟩ | 6345 | 6255 | **6241** | Q | grouped blocks | [JSON](../schemes/15x27x28_m6241_Q.json.gz) · [TXT](../schemes/15x27x28_6241.txt.gz) · [Maple](maple/15x27x28_rank6241_tensor.mpl.gz) |
| ⟨15,28,28⟩ | 6543 | 6534 | **6513** | ZT | subspace | [JSON](../schemes/15x28x28_m6513_ZT.json.gz) · [TXT](../schemes/15x28x28_6513.txt.gz) · [Maple](maple/15x28x28_rank6513_tensor.mpl.gz) |

### Dimension 16

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨16,16,27⟩ | 3946 | 3940 | **3926** | Q | earlier sum | [JSON](../schemes/16x16x27_m3926_Q.json.gz) · [TXT](../schemes/16x16x27_3926.txt.gz) · [Maple](maple/16x16x27_rank3926_tensor.mpl.gz) |
| ⟨16,17,24⟩ | 3750 | 3752 | **3711** | Q | grouped blocks | [JSON](../schemes/16x17x24_m3711_Q.json.gz) · [TXT](../schemes/16x17x24_3711.txt.gz) · [Maple](maple/16x17x24_rank3711_tensor.mpl.gz) |
| ⟨16,17,27⟩ | 4249 | 4270 | **4195** | Q | earlier sum | [JSON](../schemes/16x17x27_m4195_Q.json.gz) · [TXT](../schemes/16x17x27_4195.txt.gz) · [Maple](maple/16x17x27_rank4195_tensor.mpl.gz) |
| ⟨16,17,28⟩ | 4363 | 4401 | **4326** | Q | earlier sum | [JSON](../schemes/16x17x28_m4326_Q.json.gz) · [TXT](../schemes/16x17x28_4326.txt.gz) · [Maple](maple/16x17x28_rank4326_tensor.mpl.gz) |
| ⟨16,17,29⟩ | 4524 | 4549 | **4487** | Q | earlier sum | [JSON](../schemes/16x17x29_m4487_Q.json.gz) · [TXT](../schemes/16x17x29_4487.txt.gz) · [Maple](maple/16x17x29_rank4487_tensor.mpl.gz) |
| ⟨16,18,20⟩ | 3328 | 3300 | **3294** | Q | shortened blocks | [JSON](../schemes/16x18x20_m3294_Q.json) · [TXT](../schemes/16x18x20_3294.txt) · [Maple](maple/16x18x20_rank3294_tensor.mpl) |
| ⟨16,18,22⟩ | 3647 | 3643 | **3618** | Q | subspace | [JSON](../schemes/16x18x22_m3618_Q.json.gz) · [TXT](../schemes/16x18x22_3618.txt.gz) · [Maple](maple/16x18x22_rank3618_tensor.mpl.gz) |
| ⟨16,18,23⟩ | 3803 | 3795 | **3750** | Q | grouped blocks | [JSON](../schemes/16x18x23_m3750_Q.json.gz) · [TXT](../schemes/16x18x23_3750.txt.gz) · [Maple](maple/16x18x23_rank3750_tensor.mpl.gz) |
| ⟨16,18,26⟩ | 4305 | 4240 | **4230** | Q | shortened blocks | [JSON](../schemes/16x18x26_m4230_Q.json) · [TXT](../schemes/16x18x26_4230.txt) · [Maple](maple/16x18x26_rank4230_tensor.mpl) |
| ⟨16,18,27⟩ | 4420 | 4395 | **4320** | Q | 3×4×9 grid | [JSON](../schemes/16x18x27_m4320_Q.json) · [TXT](../schemes/16x18x27_4320.txt) · [Maple](maple/16x18x27_rank4320_tensor.mpl) |
| ⟨16,19,21⟩ | 3738 | 3708 | **3654** | Q | subspace | [JSON](../schemes/16x19x21_m3654_Q.json.gz) · [TXT](../schemes/16x19x21_3654.txt.gz) · [Maple](maple/16x19x21_rank3654_tensor.mpl.gz) |
| ⟨16,19,27⟩ | 4746 | 4695 | **4608** | Q | unequal blocks | [JSON](../schemes/16x19x27_m4608_Q.json.gz) · [TXT](../schemes/16x19x27_4608.txt.gz) · [Maple](maple/16x19x27_rank4608_tensor.mpl.gz) |
| ⟨16,20,22⟩ | 4095 | 4032 | **4028** | Q | grouped blocks | [JSON](../schemes/16x20x22_m4028_Q.json.gz) · [TXT](../schemes/16x20x22_4028.txt.gz) · [Maple](maple/16x20x22_rank4028_tensor.mpl.gz) |
| ⟨16,20,27⟩ | 4884 | 4862 | **4824** | Q | subspace | [JSON](../schemes/16x20x27_m4824_Q.json.gz) · [TXT](../schemes/16x20x27_4824.txt.gz) · [Maple](maple/16x20x27_rank4824_tensor.mpl.gz) |
| ⟨16,20,29⟩ | 5256 | 5243 | **5216** | Q | unequal blocks | [JSON](../schemes/16x20x29_m5216_Q.json.gz) · [TXT](../schemes/16x20x29_5216.txt.gz) · [Maple](maple/16x20x29_rank5216_tensor.mpl.gz) |
| ⟨16,21,27⟩ | 5205 | 5090 | **5040** | Q | 3×4×9 grid | [JSON](../schemes/16x21x27_m5040_Q.json) · [TXT](../schemes/16x21x27_5040.txt) · [Maple](maple/16x21x27_rank5040_tensor.mpl) |
| ⟨16,21,28⟩ | 5334 | 5320 | **5296** | Q | unequal blocks | [JSON](../schemes/16x21x28_m5296_Q.json.gz) · [TXT](../schemes/16x21x28_5296.txt.gz) · [Maple](maple/16x21x28_rank5296_tensor.mpl.gz) |
| ⟨16,22,22⟩ | 4480 | 4456 | **4448** | Q | grouped blocks | [JSON](../schemes/16x22x22_m4448_Q.json.gz) · [TXT](../schemes/16x22x22_4448.txt.gz) · [Maple](maple/16x22x22_rank4448_tensor.mpl.gz) |
| ⟨16,22,23⟩ | 4624 | 4624 | **4621** | Q | unequal blocks | [JSON](../schemes/16x22x23_m4621_Q.json.gz) · [TXT](../schemes/16x22x23_4621.txt.gz) · [Maple](maple/16x22x23_rank4621_tensor.mpl.gz) |
| ⟨16,22,25⟩ | 5028 | 4990 | **4976** | Q | unequal blocks | [JSON](../schemes/16x22x25_m4976_Q.json.gz) · [TXT](../schemes/16x22x25_4976.txt.gz) · [Maple](maple/16x22x25_rank4976_tensor.mpl.gz) |
| ⟨16,22,26⟩ | 5159 | 5173 | **5154** | Q | subspace | [JSON](../schemes/16x22x26_m5154_Q.json.gz) · [TXT](../schemes/16x22x26_5154.txt.gz) · [Maple](maple/16x22x26_rank5154_tensor.mpl.gz) |
| ⟨16,22,27⟩ | 5384 | 5294 | **5256** | Q | subspace | [JSON](../schemes/16x22x27_m5256_Q.json.gz) · [TXT](../schemes/16x22x27_5256.txt.gz) · [Maple](maple/16x22x27_rank5256_tensor.mpl.gz) |
| ⟨16,22,29⟩ | 5804 | 5733 | **5705** | Q | subspace | [JSON](../schemes/16x22x29_m5705_Q.json.gz) · [TXT](../schemes/16x22x29_5705.txt.gz) · [Maple](maple/16x22x29_rank5705_tensor.mpl.gz) |
| ⟨16,23,32⟩ | 6536 | 6524 | **6521** | Q | grouped blocks | [JSON](../schemes/16x23x32_m6521_Q.json.gz) · [TXT](../schemes/16x23x32_6521.txt.gz) · [Maple](maple/16x23x32_rank6521_tensor.mpl.gz) |
| ⟨16,24,29⟩ | 6145 | 6145 | **6078** | Q | shortened blocks | [JSON](../schemes/16x24x29_m6078_Q.json) · [TXT](../schemes/16x24x29_6078.txt) · [Maple](maple/16x24x29_rank6078_tensor.mpl) |
| ⟨16,25,28⟩ | 6307 | 6272 | **6228** | Q | unequal blocks | [JSON](../schemes/16x25x28_m6228_Q.json.gz) · [TXT](../schemes/16x25x28_6228.txt.gz) · [Maple](maple/16x25x28_rank6228_tensor.mpl.gz) |
| ⟨16,27,27⟩ | 6450 | 6408 | **6400** | Q | 3×4×9 grid | [JSON](../schemes/16x27x27_m6400_Q.json) · [TXT](../schemes/16x27x27_6400.txt) · [Maple](maple/16x27x27_rank6400_tensor.mpl) |
| ⟨16,30,31⟩ | 8130 | 8076 | **8070** | Q | unequal blocks | [JSON](../schemes/16x30x31_m8070_Q.json.gz) · [TXT](../schemes/16x30x31_8070.txt.gz) · [Maple](maple/16x30x31_rank8070_tensor.mpl.gz) |

### Dimension 17

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨17,20,28⟩ | 5380 | 5380 | **5360** | Q | unequal blocks | [JSON](../schemes/17x20x28_m5360_Q.json.gz) · [TXT](../schemes/17x20x28_5360.txt.gz) · [Maple](maple/17x20x28_rank5360_tensor.mpl.gz) |
| ⟨17,20,32⟩ | 6130 | 6084 | **6038** | Q | grouped blocks | [JSON](../schemes/17x20x32_m6038_Q.json.gz) · [TXT](../schemes/17x20x32_6038.txt.gz) · [Maple](maple/17x20x32_rank6038_tensor.mpl.gz) |
| ⟨17,22,32⟩ | 6636 | 6615 | **6598** | Q | grouped blocks | [JSON](../schemes/17x22x32_m6598_Q.json.gz) · [TXT](../schemes/17x22x32_6598.txt.gz) · [Maple](maple/17x22x32_rank6598_tensor.mpl.gz) |
| ⟨17,23,32⟩ | 6856 | 6848 | **6842** | Q | grouped blocks | [JSON](../schemes/17x23x32_m6842_Q.json.gz) · [TXT](../schemes/17x23x32_6842.txt.gz) · [Maple](maple/17x23x32_rank6842_tensor.mpl.gz) |
| ⟨17,27,27⟩ | 6954 | 6898 | **6897** | Z | grouped blocks | [JSON](../schemes/17x27x27_m6897_Z.json.gz) · [TXT](../schemes/17x27x27_6897.txt.gz) · [Maple](maple/17x27x27_rank6897_tensor.mpl.gz) |
| ⟨17,29,31⟩ | 8389 | 8377 | **8368** | Q | unequal blocks | [JSON](../schemes/17x29x31_m8368_Q.json.gz) · [TXT](../schemes/17x29x31_8368.txt.gz) · [Maple](maple/17x29x31_rank8368_tensor.mpl.gz) |
| ⟨17,29,32⟩ | 8604 | 8580 | **8576** | Q | unequal blocks | [JSON](../schemes/17x29x32_m8576_Q.json.gz) · [TXT](../schemes/17x29x32_8576.txt.gz) · [Maple](maple/17x29x32_rank8576_tensor.mpl.gz) |
| ⟨17,30,32⟩ | 8835 | 8808 | **8800** | Q | unequal blocks | [JSON](../schemes/17x30x32_m8800_Q.json.gz) · [TXT](../schemes/17x30x32_8800.txt.gz) · [Maple](maple/17x30x32_rank8800_tensor.mpl.gz) |

### Dimension 18

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨18,22,32⟩ | 6909 | 6888 | **6828** | Q | grouped blocks | [JSON](../schemes/18x22x32_m6828_Q.json.gz) · [TXT](../schemes/18x22x32_6828.txt.gz) · [Maple](maple/18x22x32_rank6828_tensor.mpl.gz) |
| ⟨18,23,32⟩ | 7101 | 7101 | **7047** | Q | grouped blocks | [JSON](../schemes/18x23x32_m7047_Q.json.gz) · [TXT](../schemes/18x23x32_7047.txt.gz) · [Maple](maple/18x23x32_rank7047_tensor.mpl.gz) |
| ⟨18,29,32⟩ | 9033 | 9000 | **8965** | Q | unequal blocks | [JSON](../schemes/18x29x32_m8965_Q.json.gz) · [TXT](../schemes/18x29x32_8965.txt.gz) · [Maple](maple/18x29x32_rank8965_tensor.mpl.gz) |
| ⟨18,30,31⟩ | 8988 | 8946 | **8919** | Q | unequal blocks | [JSON](../schemes/18x30x31_m8919_Q.json.gz) · [TXT](../schemes/18x30x31_8919.txt.gz) · [Maple](maple/18x30x31_rank8919_tensor.mpl.gz) |
| ⟨18,30,32⟩ | 9166 | 9162 | **9109** | Q | unequal blocks | [JSON](../schemes/18x30x32_m9109_Q.json.gz) · [TXT](../schemes/18x30x32_9109.txt.gz) · [Maple](maple/18x30x32_rank9109_tensor.mpl.gz) |

### Dimension 19

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨19,20,28⟩ | 5834 | 5855 | **5761** | Q | grouped products | [JSON](../schemes/19x20x28_m5761_Q.json) · [TXT](../schemes/19x20x28_5761.txt) · [Maple](maple/19x20x28_rank5761_tensor.mpl) |
| ⟨19,21,28⟩ | 6306 | 6306 | **6073** | Q | quotient sum | [JSON](../schemes/19x21x28_m6073_Q.json.gz) · [TXT](../schemes/19x21x28_6073.txt.gz) · [Maple](maple/19x21x28_rank6073_tensor.mpl.gz) |
| ⟨19,22,28⟩ | 6570 | 6556 | **6460** | Q | earlier sum | [JSON](../schemes/19x22x28_m6460_Q.json.gz) · [TXT](../schemes/19x22x28_6460.txt.gz) · [Maple](maple/19x22x28_rank6460_tensor.mpl.gz) |
| ⟨19,23,32⟩ | 7633 | 7633 | **7626** | Q | grouped blocks | [JSON](../schemes/19x23x32_m7626_Q.json.gz) · [TXT](../schemes/19x23x32_7626.txt.gz) · [Maple](maple/19x23x32_rank7626_tensor.mpl.gz) |
| ⟨19,24,30⟩ | 7476 | 7458 | **7360** | Q | unequal blocks | [JSON](../schemes/19x24x30_m7360_Q.json.gz) · [TXT](../schemes/19x24x30_7360.txt.gz) · [Maple](maple/19x24x30_rank7360_tensor.mpl.gz) |
| ⟨19,25,30⟩ | 7922 | 7903 | **7842** | Z | grouped blocks | [JSON](../schemes/19x25x30_m7842_Z.json.gz) · [TXT](../schemes/19x25x30_7842.txt.gz) · [Maple](maple/19x25x30_rank7842_tensor.mpl.gz) |
| ⟨19,27,27⟩ | 7722 | 7722 | **7616** | Q | earlier sum | [JSON](../schemes/19x27x27_m7616_Q.json.gz) · [TXT](../schemes/19x27x27_7616.txt.gz) · [Maple](maple/19x27x27_rank7616_tensor.mpl.gz) |
| ⟨19,27,28⟩ | 7990 | 7943 | **7904** | Q | subspace | [JSON](../schemes/19x27x28_m7904_Q.json.gz) · [TXT](../schemes/19x27x28_7904.txt.gz) · [Maple](maple/19x27x28_rank7904_tensor.mpl.gz) |
| ⟨19,27,30⟩ | 8450 | 8441 | **8350** | Q | unequal blocks | [JSON](../schemes/19x27x30_m8350_Q.json.gz) · [TXT](../schemes/19x27x30_8350.txt.gz) · [Maple](maple/19x27x30_rank8350_tensor.mpl.gz) |
| ⟨19,28,28⟩ | 8231 | 8231 | **8224** | Q | unequal blocks | [JSON](../schemes/19x28x28_m8224_Q.json.gz) · [TXT](../schemes/19x28x28_8224.txt.gz) · [Maple](maple/19x28x28_rank8224_tensor.mpl.gz) |
| ⟨19,28,32⟩ | 9345 | 9267 | **9246** | Q | grouped blocks | [JSON](../schemes/19x28x32_m9246_Q.json.gz) · [TXT](../schemes/19x28x32_9246.txt.gz) · [Maple](maple/19x28x32_rank9246_tensor.mpl.gz) |
| ⟨19,30,32⟩ | 9888 | 9882 | **9835** | Q | unequal blocks | [JSON](../schemes/19x30x32_m9835_Q.json.gz) · [TXT](../schemes/19x30x32_9835.txt.gz) · [Maple](maple/19x30x32_rank9835_tensor.mpl.gz) |

### Dimension 20

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨20,24,31⟩ | 8070 | 8070 | **8020** | Q | unequal blocks | [JSON](../schemes/20x24x31_m8020_Q.json.gz) · [TXT](../schemes/20x24x31_8020.txt.gz) · [Maple](maple/20x24x31_rank8020_tensor.mpl.gz) |
| ⟨20,25,28⟩ | 7718 | 7678 | **7616** | Q | unequal blocks | [JSON](../schemes/20x25x28_m7616_Q.json.gz) · [TXT](../schemes/20x25x28_7616.txt.gz) · [Maple](maple/20x25x28_rank7616_tensor.mpl.gz) |
| ⟨20,25,32⟩ | 8744 | 8706 | **8680** | Q | unequal blocks | [JSON](../schemes/20x25x32_m8680_Q.json.gz) · [TXT](../schemes/20x25x32_8680.txt.gz) · [Maple](maple/20x25x32_rank8680_tensor.mpl.gz) |
| ⟨20,27,31⟩ | 9198 | 9080 | **9078** | ZT | unequal blocks | [JSON](../schemes/20x27x31_m9078_ZT.json.gz) · [TXT](../schemes/20x27x31_9078.txt.gz) · [Maple](maple/20x27x31_rank9078_tensor.mpl.gz) |
| ⟨20,28,32⟩ | 9686 | 9690 | **9615** | Q | elimination | [JSON](../schemes/20x28x32_m9615_Q.json.gz) · [TXT](../schemes/20x28x32_9615.txt.gz) · [Maple](maple/20x28x32_rank9615_tensor.mpl.gz) |
| ⟨20,30,31⟩ | 10083 | 10083 | **10020** | ZT | unequal blocks | [JSON](../schemes/20x30x31_m10020_ZT.json.gz) · [TXT](../schemes/20x30x31_10020.txt.gz) · [Maple](maple/20x30x31_rank10020_tensor.mpl.gz) |
| ⟨20,31,31⟩ | 10414 | 10414 | **10410** | Q | unequal blocks | [JSON](../schemes/20x31x31_m10410_Q.json.gz) · [TXT](../schemes/20x31x31_10410.txt.gz) · [Maple](maple/20x31x31_rank10410_tensor.mpl.gz) |
| ⟨20,32,32⟩ | 10920 | 10920 | **10898** | Q | unequal blocks | [JSON](../schemes/20x32x32_m10898_Q.json.gz) · [TXT](../schemes/20x32x32_10898.txt.gz) · [Maple](maple/20x32x32_rank10898_tensor.mpl.gz) |

### Dimension 21

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨21,21,28⟩ | 6685 | 6685 | **6592** | Q | grouped products | [JSON](../schemes/21x21x28_m6592_Q.json) · [TXT](../schemes/21x21x28_6592.txt) · [Maple](maple/21x21x28_rank6592_tensor.mpl) |
| ⟨21,27,27⟩ | 8316 | 8316 | **8248** | Q | 3×4×9 grid | [JSON](../schemes/21x27x27_m8248_Q.json) · [TXT](../schemes/21x27x27_8248.txt) · [Maple](maple/21x27x27_rank8248_tensor.mpl) |
| ⟨21,28,31⟩ | 9894 | 9923 | **9732** | Q | earlier sum | [JSON](../schemes/21x28x31_m9732_Q.json.gz) · [TXT](../schemes/21x28x31_9732.txt.gz) · [Maple](maple/21x28x31_rank9732_tensor.mpl.gz) |
| ⟨21,29,31⟩ | 10288 | 10266 | **10078** | Q | earlier sum | [JSON](../schemes/21x29x31_m10078_Q.json.gz) · [TXT](../schemes/21x29x31_10078.txt.gz) · [Maple](maple/21x29x31_rank10078_tensor.mpl.gz) |
| ⟨21,29,32⟩ | 10575 | 10575 | **10441** | Q | earlier sum | [JSON](../schemes/21x29x32_m10441_Q.json.gz) · [TXT](../schemes/21x29x32_10441.txt.gz) · [Maple](maple/21x29x32_rank10441_tensor.mpl.gz) |

### Dimension 22

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨22,22,30⟩ | 7482 | 7498 | **7475** | Q | earlier sum | [JSON](../schemes/22x22x30_m7475_Q.json.gz) · [TXT](../schemes/22x22x30_7475.txt.gz) · [Maple](maple/22x22x30_rank7475_tensor.mpl.gz) |
| ⟨22,23,28⟩ | 7509 | 7514 | **7265** | Q | earlier sum | [JSON](../schemes/22x23x28_m7265_Q.json.gz) · [TXT](../schemes/22x23x28_7265.txt.gz) · [Maple](maple/22x23x28_rank7265_tensor.mpl.gz) |
| ⟨22,23,29⟩ | 7871 | 7851 | **7552** | Q | earlier sum | [JSON](../schemes/22x23x29_m7552_Q.json.gz) · [TXT](../schemes/22x23x29_7552.txt.gz) · [Maple](maple/22x23x29_rank7552_tensor.mpl.gz) |
| ⟨22,24,31⟩ | 8576 | 8608 | **8499** | Q | earlier sum | [JSON](../schemes/22x24x31_m8499_Q.json.gz) · [TXT](../schemes/22x24x31_8499.txt.gz) · [Maple](maple/22x24x31_rank8499_tensor.mpl.gz) |
| ⟨22,28,29⟩ | 9643 | 9593 | **9489** | Q | earlier sum | [JSON](../schemes/22x28x29_m9489_Q.json.gz) · [TXT](../schemes/22x28x29_9489.txt.gz) · [Maple](maple/22x28x29_rank9489_tensor.mpl.gz) |
| ⟨22,28,30⟩ | 9862 | 9890 | **9815** | Q | earlier sum | [JSON](../schemes/22x28x30_m9815_Q.json.gz) · [TXT](../schemes/22x28x30_9815.txt.gz) · [Maple](maple/22x28x30_rank9815_tensor.mpl.gz) |
| ⟨22,28,32⟩ | 10607 | 10545 | **10457** | Q | earlier sum | [JSON](../schemes/22x28x32_m10457_Q.json.gz) · [TXT](../schemes/22x28x32_10457.txt.gz) · [Maple](maple/22x28x32_rank10457_tensor.mpl.gz) |
| ⟨22,29,29⟩ | 10109 | 10102 | **9844** | Q | earlier sum | [JSON](../schemes/22x29x29_m9844_Q.json.gz) · [TXT](../schemes/22x29x29_9844.txt.gz) · [Maple](maple/22x29x29_rank9844_tensor.mpl.gz) |
| ⟨22,29,32⟩ | 10980 | 10980 | **10859** | Q | earlier sum | [JSON](../schemes/22x29x32_m10859_Q.json.gz) · [TXT](../schemes/22x29x32_10859.txt.gz) · [Maple](maple/22x29x32_rank10859_tensor.mpl.gz) |
| ⟨22,30,31⟩ | 10912 | 10940 | **10833** | Q | earlier sum | [JSON](../schemes/22x30x31_m10833_Q.json.gz) · [TXT](../schemes/22x30x31_10833.txt.gz) · [Maple](maple/22x30x31_rank10833_tensor.mpl.gz) |
| ⟨22,32,32⟩ | 11940 | 11940 | **11828** | Q | unequal blocks | [JSON](../schemes/22x32x32_m11828_Q.json.gz) · [TXT](../schemes/22x32x32_11828.txt.gz) · [Maple](maple/22x32x32_rank11828_tensor.mpl.gz) |

### Dimension 23

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨23,32,32⟩ | 12432 | 12341 | **12294** | Q | grouped blocks | [JSON](../schemes/23x32x32_m12294_Q.json.gz) · [TXT](../schemes/23x32x32_12294.txt.gz) · [Maple](maple/23x32x32_rank12294_tensor.mpl.gz) |

### Dimension 24

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨24,25,32⟩ | 9904 | 9916 | **9641** | Q | earlier sum | [JSON](../schemes/24x25x32_m9641_Q.json.gz) · [TXT](../schemes/24x25x32_9641.txt.gz) · [Maple](maple/24x25x32_rank9641_tensor.mpl.gz) |
| ⟨24,30,31⟩ | 11612 | 11624 | **11468** | Q | earlier sum | [JSON](../schemes/24x30x31_m11468_Q.json.gz) · [TXT](../schemes/24x30x31_11468.txt.gz) · [Maple](maple/24x30x31_rank11468_tensor.mpl.gz) |
| ⟨24,31,31⟩ | 12095 | 12095 | **11913** | Q | earlier sum | [JSON](../schemes/24x31x31_m11913_Q.json.gz) · [TXT](../schemes/24x31x31_11913.txt.gz) · [Maple](maple/24x31x31_rank11913_tensor.mpl.gz) |

### Dimension 25

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨25,27,32⟩ | 11170 | 11173 | **10744** | Q | earlier sum | [JSON](../schemes/25x27x32_m10744_Q.json.gz) · [TXT](../schemes/25x27x32_10744.txt.gz) · [Maple](maple/25x27x32_rank10744_tensor.mpl.gz) |
| ⟨25,30,32⟩ | 12401 | 12409 | **12222** | Q | earlier sum | [JSON](../schemes/25x30x32_m12222_Q.json.gz) · [TXT](../schemes/25x30x32_12222.txt.gz) · [Maple](maple/25x30x32_rank12222_tensor.mpl.gz) |
| ⟨25,31,32⟩ | 13011 | 12872 | **12674** | Q | earlier sum | [JSON](../schemes/25x31x32_m12674_Q.json.gz) · [TXT](../schemes/25x31x32_12674.txt.gz) · [Maple](maple/25x31x32_rank12674_tensor.mpl.gz) |

### Dimension 26

| Format | Lille | MMC | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨26,27,32⟩ | 11283 | 11287 | **10971** | Q | earlier sum | [JSON](../schemes/26x27x32_m10971_Q.json.gz) · [TXT](../schemes/26x27x32_10971.txt.gz) · [Maple](maple/26x27x32_rank10971_tensor.mpl.gz) |
| ⟨26,31,32⟩ | 13220 | 13156 | **12972** | Q | earlier sum | [JSON](../schemes/26x31x32_m12972_Q.json.gz) · [TXT](../schemes/26x31x32_12972.txt.gz) · [Maple](maple/26x31x32_rank12972_tensor.mpl.gz) |
