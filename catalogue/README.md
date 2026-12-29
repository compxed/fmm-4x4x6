# Catalogue of exact matrix products

[All 586 schemes as CSV](results.csv) · [434 changes](changes.csv) · [MMC manifest](../matmulcatalog-index.json) · [Verification](../README.md#verification)

Each format has one current coefficient set in three encodings. Download files ending in `.gz` with the raw download button. The verifier reads them directly. To write ordinary text and Maple files use [the exporter](../construction/encode_blocks.py). Counts measure ordered bilinear products. The comparison columns use the 29 December 2026 snapshots of the Lille index and verified exact noncommutative MMC entries over ℚ. Blank cells fall outside the comparison range. [Source details](../SOURCES.md#comparison-snapshots).

The previous column is the count in [bb89c26](https://github.com/compxed/fmm-4x4x6/tree/bb89c263f8e9908cbdce665dfc9e29af4e238a76). A crossed-out value in that column links to its original JSON. The two matches and one superseded scheme have a link to the corresponding external coefficients. No priority claim is implied for other rows.

## Proposed Lille updates

[all.patch](all.patch) covers 577 formats, excluding the superseded ⟨7,7,15⟩ and eight formats above 32. [blocks.patch](blocks.patch) covers only the 434 new or revised schemes. Each patch applies independently to the [16 December 2026 digest](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json). The digest differs from the later web index for 62 listed formats. The CSV gives both counts. Exponents are 3 log(r) / log(mkn) rounded to six decimal places. Historical patches for individual groups correspond to earlier releases. These proposed changes are local to this repository.

From a checkout of the digest at the indicated commit use the following commands with the path to the downloaded patch.

```sh
git apply --check /path/to/blocks.patch
git apply /path/to/blocks.patch
git diff --check
git diff --stat
```

## By smallest dimension

[3 (123)](#dimension-3) · [4 (35)](#dimension-4) · [5 (43)](#dimension-5) · [6 (32)](#dimension-6) · [7 (51)](#dimension-7) · [8 (64)](#dimension-8) · [9 (31)](#dimension-9) · [10 (15)](#dimension-10) · [11 (35)](#dimension-11) · [12 (31)](#dimension-12) · [13 (26)](#dimension-13) · [14 (10)](#dimension-14) · [15 (5)](#dimension-15) · [16 (28)](#dimension-16) · [17 (8)](#dimension-17) · [18 (5)](#dimension-18) · [19 (11)](#dimension-19) · [20 (8)](#dimension-20) · [21 (5)](#dimension-21) · [22 (11)](#dimension-22) · [23 (1)](#dimension-23) · [24 (3)](#dimension-24) · [25 (3)](#dimension-25) · [26 (2)](#dimension-26)

### Dimension 3

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨3,4,9⟩ | 83 | 83 | 80 | **80** | Q | earlier release | [JSON](../schemes/3x4x9_m80_Q.json) · [TXT](../schemes/3x4x9_80.txt) · [Maple](maple/3x4x9_rank80_tensor.mpl) |
| ⟨3,4,10⟩ | 92 | 92 | 90 | **90** | Q | earlier release | [JSON](../schemes/3x4x10_m90_Q.json) · [TXT](../schemes/3x4x10_90.txt) · [Maple](maple/3x4x10_rank90_tensor.mpl) |
| ⟨3,4,11⟩ | 101 | 101 | 100 | **100** | Q | earlier release | [JSON](../schemes/3x4x11_m100_Q.json) · [TXT](../schemes/3x4x11_100.txt) · [Maple](maple/3x4x11_rank100_tensor.mpl) |
| ⟨3,4,15⟩ | 136 | 136 | 134 | **134** | Q | earlier release | [JSON](../schemes/3x4x15_m134_Q.json) · [TXT](../schemes/3x4x15_134.txt) · [Maple](maple/3x4x15_rank134_tensor.mpl) |
| ⟨3,4,16⟩ | 146 | 146 | 143 | **143** | Q | earlier release | [JSON](../schemes/3x4x16_m143_Q.json) · [TXT](../schemes/3x4x16_143.txt) · [Maple](maple/3x4x16_rank143_tensor.mpl) |
| ⟨3,4,19⟩ | 171 | 171 | 170 | **170** | Q | earlier release | [JSON](../schemes/3x4x19_m170_Q.json) · [TXT](../schemes/3x4x19_170.txt) · [Maple](maple/3x4x19_rank170_tensor.mpl) |
| ⟨3,4,21⟩ | 189 | 189 | 188 | **188** | Q | earlier release | [JSON](../schemes/3x4x21_m188_Q.json) · [TXT](../schemes/3x4x21_188.txt) · [Maple](maple/3x4x21_rank188_tensor.mpl) |
| ⟨3,4,22⟩ | 199 | 198 | 197 | **197** | Q | earlier release | [JSON](../schemes/3x4x22_m197_Q.json) · [TXT](../schemes/3x4x22_197.txt) · [Maple](maple/3x4x22_rank197_tensor.mpl) |
| ⟨3,4,23⟩ | 209 | 207 | 206 | **206** | Q | earlier release | [JSON](../schemes/3x4x23_m206_Q.json) · [TXT](../schemes/3x4x23_206.txt) · [Maple](maple/3x4x23_rank206_tensor.mpl) |
| ⟨3,5,15⟩ | 169 | 169 | 165 | **165** | Q | earlier release | [JSON](../schemes/3x5x15_m165_Q.json) · [TXT](../schemes/3x5x15_165.txt) · [Maple](maple/3x5x15_rank165_tensor.mpl) |
| ⟨3,5,24⟩ | 268 | 268 | 264 | **264** | ZT | earlier release | [JSON](../schemes/3x5x24_m264_ZT.json) · [TXT](../schemes/3x5x24_264.txt) · [Maple](maple/3x5x24_rank264_tensor.mpl) |
| ⟨3,6,20⟩ | 268 | 268 | 265 | **265** | Q | earlier release | [JSON](../schemes/3x6x20_m265_Q.json) · [TXT](../schemes/3x6x20_265.txt) · [Maple](maple/3x6x20_rank265_tensor.mpl) |
| ⟨3,6,21⟩ | 280 | 280 | 273 | **273** | Q | earlier release | [JSON](../schemes/3x6x21_m273_Q.json) · [TXT](../schemes/3x6x21_273.txt) · [Maple](maple/3x6x21_rank273_tensor.mpl) |
| ⟨3,6,56⟩ |  |  | 728 | **728** | ZT | earlier release | [JSON](../schemes/3x6x56_m728_ZT.json) · [TXT](../schemes/3x6x56_728.txt) · [Maple](maple/3x6x56_rank728_tensor.mpl) |
| ⟨3,7,16⟩ | 251 | 250 | 240 | **240** | ZT | earlier release | [JSON](../schemes/3x7x16_m240_ZT.json) · [TXT](../schemes/3x7x16_240.txt) · [Maple](maple/3x7x16_rank240_tensor.mpl) |
| ⟨3,7,25⟩ | 391 | 391 | 381 | **381** | ZT | earlier release | [JSON](../schemes/3x7x25_m381_ZT.json) · [TXT](../schemes/3x7x25_381.txt) · [Maple](maple/3x7x25_rank381_tensor.mpl) |
| ⟨3,7,26⟩ | 406 | 406 | 397 | **397** | Q | earlier release | [JSON](../schemes/3x7x26_m397_Q.json) · [TXT](../schemes/3x7x26_397.txt) · [Maple](maple/3x7x26_rank397_tensor.mpl) |
| ⟨3,7,27⟩ | 422 | 421 | 411 | **411** | Q | earlier release | [JSON](../schemes/3x7x27_m411_Q.json) · [TXT](../schemes/3x7x27_411.txt) · [Maple](maple/3x7x27_rank411_tensor.mpl) |
| ⟨3,7,28⟩ | 438 | 437 | 420 | **420** | Q | earlier release | [JSON](../schemes/3x7x28_m420_Q.json) · [TXT](../schemes/3x7x28_420.txt) · [Maple](maple/3x7x28_rank420_tensor.mpl) |
| ⟨3,8,9⟩ | 162 | 162 | 160 | **160** | Q | earlier release | [JSON](../schemes/3x8x9_m160_Q.json) · [TXT](../schemes/3x8x9_160.txt) · [Maple](maple/3x8x9_rank160_tensor.mpl) |
| ⟨3,8,17⟩ | 304 | 303 | [~~298~~](../schemes/3x8x17_m298_ZT.json) | **296** | ZT | elimination | [JSON](../schemes/3x8x17_m296_ZT.json.gz) · [TXT](../schemes/3x8x17_296.txt.gz) · [Maple](maple/3x8x17_rank296_tensor.mpl.gz) |
| ⟨3,8,19⟩ | 340 | 340 |  | **336** | ZT | block sum | [JSON](../schemes/3x8x19_m336_ZT.json.gz) · [TXT](../schemes/3x8x19_336.txt.gz) · [Maple](maple/3x8x19_rank336_tensor.mpl.gz) |
| ⟨3,8,20⟩ | 359 | 357 |  | **351** | Q | block sum | [JSON](../schemes/3x8x20_m351_Q.json.gz) · [TXT](../schemes/3x8x20_351.txt.gz) · [Maple](maple/3x8x20_rank351_tensor.mpl.gz) |
| ⟨3,8,21⟩ | 376 | 374 |  | **369** | ZT | block sum | [JSON](../schemes/3x8x21_m369_ZT.json.gz) · [TXT](../schemes/3x8x21_369.txt.gz) · [Maple](maple/3x8x21_rank369_tensor.mpl.gz) |
| ⟨3,8,22⟩ | 394 | 393 |  | **386** | ZT | block sum | [JSON](../schemes/3x8x22_m386_ZT.json.gz) · [TXT](../schemes/3x8x22_386.txt.gz) · [Maple](maple/3x8x22_rank386_tensor.mpl.gz) |
| ⟨3,8,23⟩ | 411 | 410 |  | **404** | Q | block sum | [JSON](../schemes/3x8x23_m404_Q.json.gz) · [TXT](../schemes/3x8x23_404.txt.gz) · [Maple](maple/3x8x23_rank404_tensor.mpl.gz) |
| ⟨3,8,24⟩ | 428 | 428 |  | **422** | Q | block sum | [JSON](../schemes/3x8x24_m422_Q.json.gz) · [TXT](../schemes/3x8x24_422.txt.gz) · [Maple](maple/3x8x24_rank422_tensor.mpl.gz) |
| ⟨3,8,25⟩ | 447 | 446 |  | **441** | Q | block sum | [JSON](../schemes/3x8x25_m441_Q.json.gz) · [TXT](../schemes/3x8x25_441.txt.gz) · [Maple](maple/3x8x25_rank441_tensor.mpl.gz) |
| ⟨3,8,26⟩ | 466 | 463 | [~~458~~](../schemes/3x8x26_m458_Q.json) | **456** | Q | elimination | [JSON](../schemes/3x8x26_m456_Q.json.gz) · [TXT](../schemes/3x8x26_456.txt.gz) · [Maple](maple/3x8x26_rank456_tensor.mpl.gz) |
| ⟨3,8,27⟩ | 483 | 480 |  | **476** | ZT | block sum | [JSON](../schemes/3x8x27_m476_ZT.json.gz) · [TXT](../schemes/3x8x27_476.txt.gz) · [Maple](maple/3x8x27_rank476_tensor.mpl.gz) |
| ⟨3,8,28⟩ | 501 | 500 |  | **493** | Q | block sum | [JSON](../schemes/3x8x28_m493_Q.json.gz) · [TXT](../schemes/3x8x28_493.txt.gz) · [Maple](maple/3x8x28_rank493_tensor.mpl.gz) |
| ⟨3,8,29⟩ | 518 | 517 |  | **510** | Q | block sum | [JSON](../schemes/3x8x29_m510_Q.json.gz) · [TXT](../schemes/3x8x29_510.txt.gz) · [Maple](maple/3x8x29_rank510_tensor.mpl.gz) |
| ⟨3,8,30⟩ | 536 | 534 |  | **529** | Q | block sum | [JSON](../schemes/3x8x30_m529_Q.json.gz) · [TXT](../schemes/3x8x30_529.txt.gz) · [Maple](maple/3x8x30_rank529_tensor.mpl.gz) |
| ⟨3,8,31⟩ | 554 | 553 | [~~548~~](../schemes/3x8x31_m548_Q.json) | **546** | Q | elimination | [JSON](../schemes/3x8x31_m546_Q.json.gz) · [TXT](../schemes/3x8x31_546.txt.gz) · [Maple](maple/3x8x31_rank546_tensor.mpl.gz) |
| ⟨3,8,32⟩ | 573 | 570 | [~~566~~](../schemes/3x8x32_m566_Q.json) | **564** | Q | block sum | [JSON](../schemes/3x8x32_m564_Q.json.gz) · [TXT](../schemes/3x8x32_564.txt.gz) · [Maple](maple/3x8x32_rank564_tensor.mpl.gz) |
| ⟨3,9,9⟩ | 183 | 183 | 182 | **182** | Q | earlier release | [JSON](../schemes/3x9x9_m182_Q.json) · [TXT](../schemes/3x9x9_182.txt) · [Maple](maple/3x9x9_rank182_tensor.mpl) |
| ⟨3,9,11⟩ | 222 | 222 | 221 | **221** | Q | earlier release | [JSON](../schemes/3x9x11_m221_Q.json) · [TXT](../schemes/3x9x11_221.txt) · [Maple](maple/3x9x11_rank221_tensor.mpl) |
| ⟨3,9,15⟩ | 302 | 302 | 299 | **299** | Q | earlier release | [JSON](../schemes/3x9x15_m299_Q.json) · [TXT](../schemes/3x9x15_299.txt) · [Maple](maple/3x9x15_rank299_tensor.mpl) |
| ⟨3,9,19⟩ | 381 | 381 | 379 | **379** | Q | earlier release | [JSON](../schemes/3x9x19_m379_Q.json) · [TXT](../schemes/3x9x19_379.txt) · [Maple](maple/3x9x19_rank379_tensor.mpl) |
| ⟨3,9,28⟩ | 560 | 560 | 553 | **553** | Q | earlier release | [JSON](../schemes/3x9x28_m553_Q.json) · [TXT](../schemes/3x9x28_553.txt) · [Maple](maple/3x9x28_rank553_tensor.mpl) |
| ⟨3,9,32⟩ | 640 | 640 | 633 | **633** | Q | earlier release | [JSON](../schemes/3x9x32_m633_Q.json) · [TXT](../schemes/3x9x32_633.txt) · [Maple](maple/3x9x32_rank633_tensor.mpl) |
| ⟨3,10,16⟩ | 355 | 355 | 349 | **349** | Q | earlier release | [JSON](../schemes/3x10x16_m349_Q.json) · [TXT](../schemes/3x10x16_349.txt) · [Maple](maple/3x10x16_rank349_tensor.mpl) |
| ⟨3,10,21⟩ | 468 | 468 | 461 | **461** | Q | earlier release | [JSON](../schemes/3x10x21_m461_Q.json) · [TXT](../schemes/3x10x21_461.txt) · [Maple](maple/3x10x21_rank461_tensor.mpl) |
| ⟨3,10,23⟩ | 512 | 512 | [~~501~~](../schemes/3x10x23_m501_ZT.json) | **492** | ZT | elimination | [JSON](../schemes/3x10x23_m492_ZT.json.gz) · [TXT](../schemes/3x10x23_492.txt.gz) · [Maple](maple/3x10x23_rank492_tensor.mpl.gz) |
| ⟨3,10,24⟩ | 534 | 534 |  | **522** | ZT | block sum | [JSON](../schemes/3x10x24_m522_ZT.json.gz) · [TXT](../schemes/3x10x24_522.txt.gz) · [Maple](maple/3x10x24_rank522_tensor.mpl.gz) |
| ⟨3,10,25⟩ | 555 | 555 | [~~549~~](../schemes/3x10x25_m549_Q.json) | **542** | ZT | block sum | [JSON](../schemes/3x10x25_m542_ZT.json.gz) · [TXT](../schemes/3x10x25_542.txt.gz) · [Maple](maple/3x10x25_rank542_tensor.mpl.gz) |
| ⟨3,10,26⟩ | 578 | 578 |  | **561** | Q | block sum | [JSON](../schemes/3x10x26_m561_Q.json.gz) · [TXT](../schemes/3x10x26_561.txt.gz) · [Maple](maple/3x10x26_rank561_tensor.mpl.gz) |
| ⟨3,10,27⟩ | 600 | 600 |  | **582** | Q | block sum | [JSON](../schemes/3x10x27_m582_Q.json.gz) · [TXT](../schemes/3x10x27_582.txt.gz) · [Maple](maple/3x10x27_rank582_tensor.mpl.gz) |
| ⟨3,10,28⟩ | 623 | 623 |  | **606** | ZT | block sum | [JSON](../schemes/3x10x28_m606_ZT.json.gz) · [TXT](../schemes/3x10x28_606.txt.gz) · [Maple](maple/3x10x28_rank606_tensor.mpl.gz) |
| ⟨3,10,29⟩ | 645 | 645 |  | **626** | Q | block sum | [JSON](../schemes/3x10x29_m626_Q.json.gz) · [TXT](../schemes/3x10x29_626.txt.gz) · [Maple](maple/3x10x29_rank626_tensor.mpl.gz) |
| ⟨3,10,30⟩ | 667 | 667 |  | **649** | Q | block sum | [JSON](../schemes/3x10x30_m649_Q.json.gz) · [TXT](../schemes/3x10x30_649.txt.gz) · [Maple](maple/3x10x30_rank649_tensor.mpl.gz) |
| ⟨3,10,31⟩ | 689 | 689 |  | **672** | Q | block sum | [JSON](../schemes/3x10x31_m672_Q.json.gz) · [TXT](../schemes/3x10x31_672.txt.gz) · [Maple](maple/3x10x31_rank672_tensor.mpl.gz) |
| ⟨3,10,32⟩ | 710 | 710 |  | **692** | Q | block sum | [JSON](../schemes/3x10x32_m692_Q.json.gz) · [TXT](../schemes/3x10x32_692.txt.gz) · [Maple](maple/3x10x32_rank692_tensor.mpl.gz) |
| ⟨3,11,16⟩ | 394 | 393 | 383 | **383** | Q | earlier release | [JSON](../schemes/3x11x16_m383_Q.json) · [TXT](../schemes/3x11x16_383.txt) · [Maple](maple/3x11x16_rank383_tensor.mpl) |
| ⟨3,11,17⟩ | 419 | 417 |  | **412** | Q | block sum | [JSON](../schemes/3x11x17_m412_Q.json.gz) · [TXT](../schemes/3x11x17_412.txt.gz) · [Maple](maple/3x11x17_rank412_tensor.mpl.gz) |
| ⟨3,11,19⟩ | 467 | 466 | 459 | **459** | Q | earlier release | [JSON](../schemes/3x11x19_m459_Q.json) · [TXT](../schemes/3x11x19_459.txt) · [Maple](maple/3x11x19_rank459_tensor.mpl) |
| ⟨3,11,22⟩ | 540 | 540 | 531 | **531** | Q | earlier release | [JSON](../schemes/3x11x22_m531_Q.json) · [TXT](../schemes/3x11x22_531.txt) · [Maple](maple/3x11x22_rank531_tensor.mpl) |
| ⟨3,11,23⟩ | 565 | 563 | 549 | **549** | ZT | earlier release | [JSON](../schemes/3x11x23_m549_ZT.json) · [TXT](../schemes/3x11x23_549.txt) · [Maple](maple/3x11x23_rank549_tensor.mpl) |
| ⟨3,11,24⟩ | 588 | 588 | 552 | **552** | ZT | earlier release | [JSON](../schemes/3x11x24_m552_ZT.json) · [TXT](../schemes/3x11x24_552.txt) · [Maple](maple/3x11x24_rank552_tensor.mpl) |
| ⟨3,11,25⟩ | 613 | 613 | 585 | **585** | ZT | earlier release | [JSON](../schemes/3x11x25_m585_ZT.json) · [TXT](../schemes/3x11x25_585.txt) · [Maple](maple/3x11x25_rank585_tensor.mpl) |
| ⟨3,11,28⟩ | 688 | 686 | 652 | **652** | Q | earlier release | [JSON](../schemes/3x11x28_m652_Q.json) · [TXT](../schemes/3x11x28_652.txt) · [Maple](maple/3x11x28_rank652_tensor.mpl) |
| ⟨3,12,17⟩ | 454 | 454 |  | **449** | Q | block sum | [JSON](../schemes/3x12x17_m449_Q.json.gz) · [TXT](../schemes/3x12x17_449.txt.gz) · [Maple](maple/3x12x17_rank449_tensor.mpl.gz) |
| ⟨3,13,17⟩ | 493 | 493 |  | **486** | Q | block sum | [JSON](../schemes/3x13x17_m486_Q.json.gz) · [TXT](../schemes/3x13x17_486.txt.gz) · [Maple](maple/3x13x17_rank486_tensor.mpl.gz) |
| ⟨3,13,23⟩ | 666 | 666 |  | **648** | Q | block sum | [JSON](../schemes/3x13x23_m648_Q.json.gz) · [TXT](../schemes/3x13x23_648.txt.gz) · [Maple](maple/3x13x23_rank648_tensor.mpl.gz) |
| ⟨3,13,26⟩ | 753 | 753 |  | **736** | Q | block sum | [JSON](../schemes/3x13x26_m736_Q.json.gz) · [TXT](../schemes/3x13x26_736.txt.gz) · [Maple](maple/3x13x26_rank736_tensor.mpl.gz) |
| ⟨3,14,15⟩ | 469 | 468 | 464 | **464** | Q | earlier release | [JSON](../schemes/3x14x15_m464_Q.json) · [TXT](../schemes/3x14x15_464.txt) · [Maple](maple/3x14x15_rank464_tensor.mpl) |
| ⟨3,14,23⟩ | 718 | 717 |  | **698** | Q | block sum | [JSON](../schemes/3x14x23_m698_Q.json.gz) · [TXT](../schemes/3x14x23_698.txt.gz) · [Maple](maple/3x14x23_rank698_tensor.mpl.gz) |
| ⟨3,14,31⟩ | 967 | 966 | [~~925~~](../schemes/3x14x31_m925_ZT.json) | **912** | ZT | elimination | [JSON](../schemes/3x14x31_m912_ZT.json.gz) · [TXT](../schemes/3x14x31_912.txt.gz) · [Maple](maple/3x14x31_rank912_tensor.mpl.gz) |
| ⟨3,14,32⟩ | 998 | 996 |  | **954** | ZT | block sum | [JSON](../schemes/3x14x32_m954_ZT.json.gz) · [TXT](../schemes/3x14x32_954.txt.gz) · [Maple](maple/3x14x32_rank954_tensor.mpl.gz) |
| ⟨3,15,17⟩ | 569 | 568 |  | **557** | ZT | block sum | [JSON](../schemes/3x15x17_m557_ZT.json.gz) · [TXT](../schemes/3x15x17_557.txt.gz) · [Maple](maple/3x15x17_rank557_tensor.mpl.gz) |
| ⟨3,15,19⟩ | 635 | 629 |  | **625** | ZT | block sum | [JSON](../schemes/3x15x19_m625_ZT.json.gz) · [TXT](../schemes/3x15x19_625.txt.gz) · [Maple](maple/3x15x19_rank625_tensor.mpl.gz) |
| ⟨3,15,20⟩ | 668 | 660 |  | **654** | Q | block sum | [JSON](../schemes/3x15x20_m654_Q.json.gz) · [TXT](../schemes/3x15x20_654.txt.gz) · [Maple](maple/3x15x20_rank654_tensor.mpl.gz) |
| ⟨3,15,21⟩ | 702 | 695 |  | **688** | ZT | block sum | [JSON](../schemes/3x15x21_m688_ZT.json.gz) · [TXT](../schemes/3x15x21_688.txt.gz) · [Maple](maple/3x15x21_rank688_tensor.mpl.gz) |
| ⟨3,15,22⟩ | 734 | 730 |  | **720** | Q | block sum | [JSON](../schemes/3x15x22_m720_Q.json.gz) · [TXT](../schemes/3x15x22_720.txt.gz) · [Maple](maple/3x15x22_rank720_tensor.mpl.gz) |
| ⟨3,15,23⟩ | 769 | 763 | [~~755~~](../schemes/3x15x23_m755_Q.json) | **747** | Q | block sum | [JSON](../schemes/3x15x23_m747_Q.json.gz) · [TXT](../schemes/3x15x23_747.txt.gz) · [Maple](maple/3x15x23_rank747_tensor.mpl.gz) |
| ⟨3,15,28⟩ | 934 | 927 | 900 | **900** | Q | earlier release | [JSON](../schemes/3x15x28_m900_Q.json) · [TXT](../schemes/3x15x28_900.txt) · [Maple](maple/3x15x28_rank900_tensor.mpl) |
| ⟨3,15,31⟩ | 1035 | 1029 | 989 | **989** | ZT | earlier release | [JSON](../schemes/3x15x31_m989_ZT.json) · [TXT](../schemes/3x15x31_989.txt) · [Maple](maple/3x15x31_rank989_tensor.mpl) |
| ⟨3,15,32⟩ | 1068 | 1053 | 992 | **992** | ZT | earlier release | [JSON](../schemes/3x15x32_m992_ZT.json) · [TXT](../schemes/3x15x32_992.txt) · [Maple](maple/3x15x32_rank992_tensor.mpl) |
| ⟨3,16,18⟩ | 640 | 639 | 623 | **623** | Q | earlier release | [JSON](../schemes/3x16x18_m623_Q.json) · [TXT](../schemes/3x16x18_623.txt) · [Maple](maple/3x16x18_rank623_tensor.mpl) |
| ⟨3,16,23⟩ | 819 | 813 |  | **795** | Q | block sum | [JSON](../schemes/3x16x23_m795_Q.json.gz) · [TXT](../schemes/3x16x23_795.txt.gz) · [Maple](maple/3x16x23_rank795_tensor.mpl.gz) |
| ⟨3,16,25⟩ | 889 | 880 | 863 | **863** | Q | earlier release | [JSON](../schemes/3x16x25_m863_Q.json) · [TXT](../schemes/3x16x25_863.txt) · [Maple](maple/3x16x25_rank863_tensor.mpl) |
| ⟨3,16,28⟩ | 995 | 989 | 959 | **959** | Q | earlier release | [JSON](../schemes/3x16x28_m959_Q.json) · [TXT](../schemes/3x16x28_959.txt) · [Maple](maple/3x16x28_rank959_tensor.mpl) |
| ⟨3,17,17⟩ | 645 | 644 |  | **637** | Q | block sum | [JSON](../schemes/3x17x17_m637_Q.json.gz) · [TXT](../schemes/3x17x17_637.txt.gz) · [Maple](maple/3x17x17_rank637_tensor.mpl.gz) |
| ⟨3,17,23⟩ | 872 | 865 |  | **843** | ZT | block sum | [JSON](../schemes/3x17x23_m843_ZT.json.gz) · [TXT](../schemes/3x17x23_843.txt.gz) · [Maple](maple/3x17x23_rank843_tensor.mpl.gz) |
| ⟨3,17,31⟩ | 1174 | 1168 |  | **1121** | Q | block sum | [JSON](../schemes/3x17x31_m1121_Q.json.gz) · [TXT](../schemes/3x17x31_1121.txt.gz) · [Maple](maple/3x17x31_rank1121_tensor.mpl.gz) |
| ⟨3,18,19⟩ | 760 | 756 | 743 | **743** | Q | earlier release | [JSON](../schemes/3x18x19_m743_Q.json) · [TXT](../schemes/3x18x19_743.txt) · [Maple](maple/3x18x19_rank743_tensor.mpl) |
| ⟨3,18,20⟩ | 800 | 786 | 783 | **783** | Q | earlier release | [JSON](../schemes/3x18x20_m783_Q.json) · [TXT](../schemes/3x18x20_783.txt) · [Maple](maple/3x18x20_rank783_tensor.mpl) |
| ⟨3,18,22⟩ | 880 | 876 | 863 | **863** | Q | earlier release | [JSON](../schemes/3x18x22_m863_Q.json) · [TXT](../schemes/3x18x22_863.txt) · [Maple](maple/3x18x22_rank863_tensor.mpl) |
| ⟨3,18,23⟩ | 920 | 906 | [~~898~~](../schemes/3x18x23_m898_Q.json) | **896** | Q | block sum | [JSON](../schemes/3x18x23_m896_Q.json.gz) · [TXT](../schemes/3x18x23_896.txt.gz) · [Maple](maple/3x18x23_rank896_tensor.mpl.gz) |
| ⟨3,18,28⟩ | 1120 | 1103 | 1072 | **1072** | Q | earlier release | [JSON](../schemes/3x18x28_m1072_Q.json) · [TXT](../schemes/3x18x28_1072.txt) · [Maple](maple/3x18x28_rank1072_tensor.mpl) |
| ⟨3,18,31⟩ | 1240 | 1223 | [~~1192~~](../schemes/3x18x31_m1192_Q.json) | **1189** | Q | block sum | [JSON](../schemes/3x18x31_m1189_Q.json.gz) · [TXT](../schemes/3x18x31_1189.txt.gz) · [Maple](maple/3x18x31_rank1189_tensor.mpl.gz) |
| ⟨3,19,22⟩ | 929 | 924 |  | **911** | Q | block sum | [JSON](../schemes/3x19x22_m911_Q.json.gz) · [TXT](../schemes/3x19x22_911.txt.gz) · [Maple](maple/3x19x22_rank911_tensor.mpl.gz) |
| ⟨3,19,24⟩ | 1014 | 991 |  | **974** | Q | block sum | [JSON](../schemes/3x19x24_m974_Q.json.gz) · [TXT](../schemes/3x19x24_974.txt.gz) · [Maple](maple/3x19x24_rank974_tensor.mpl.gz) |
| ⟨3,19,25⟩ | 1056 | 1045 |  | **1026** | Q | block sum | [JSON](../schemes/3x19x25_m1026_Q.json.gz) · [TXT](../schemes/3x19x25_1026.txt.gz) · [Maple](maple/3x19x25_rank1026_tensor.mpl.gz) |
| ⟨3,19,26⟩ | 1098 | 1086 | [~~1065~~](../schemes/3x19x26_m1065_Q.json) | **1063** | Q | elimination | [JSON](../schemes/3x19x26_m1063_Q.json.gz) · [TXT](../schemes/3x19x26_1063.txt.gz) · [Maple](maple/3x19x26_rank1063_tensor.mpl.gz) |
| ⟨3,19,27⟩ | 1141 | 1120 |  | **1103** | Q | block sum | [JSON](../schemes/3x19x27_m1103_Q.json.gz) · [TXT](../schemes/3x19x27_1103.txt.gz) · [Maple](maple/3x19x27_rank1103_tensor.mpl.gz) |
| ⟨3,19,28⟩ | 1183 | 1162 | [~~1146~~](../schemes/3x19x28_m1146_Q.json) | **1144** | Q | block sum | [JSON](../schemes/3x19x28_m1144_Q.json.gz) · [TXT](../schemes/3x19x28_1144.txt.gz) · [Maple](maple/3x19x28_rank1144_tensor.mpl.gz) |
| ⟨3,19,29⟩ | 1226 | 1204 |  | **1186** | Q | block sum | [JSON](../schemes/3x19x29_m1186_Q.json.gz) · [TXT](../schemes/3x19x29_1186.txt.gz) · [Maple](maple/3x19x29_rank1186_tensor.mpl.gz) |
| ⟨3,19,30⟩ | 1265 | 1245 |  | **1228** | Q | block sum | [JSON](../schemes/3x19x30_m1228_Q.json.gz) · [TXT](../schemes/3x19x30_1228.txt.gz) · [Maple](maple/3x19x30_rank1228_tensor.mpl.gz) |
| ⟨3,19,31⟩ | 1310 | 1288 |  | **1255** | ZT | block sum | [JSON](../schemes/3x19x31_m1255_ZT.json.gz) · [TXT](../schemes/3x19x31_1255.txt.gz) · [Maple](maple/3x19x31_rank1255_tensor.mpl.gz) |
| ⟨3,20,21⟩ | 934 | 921 | 908 | **908** | Q | earlier release | [JSON](../schemes/3x20x21_m908_Q.json) · [TXT](../schemes/3x20x21_908.txt) · [Maple](maple/3x20x21_rank908_tensor.mpl) |
| ⟨3,20,22⟩ | 978 | 960 |  | **957** | Q | block sum | [JSON](../schemes/3x20x22_m957_Q.json.gz) · [TXT](../schemes/3x20x22_957.txt.gz) · [Maple](maple/3x20x22_rank957_tensor.mpl.gz) |
| ⟨3,20,23⟩ | 1019 | 999 |  | **984** | ZT | block sum | [JSON](../schemes/3x20x23_m984_ZT.json.gz) · [TXT](../schemes/3x20x23_984.txt.gz) · [Maple](maple/3x20x23_rank984_tensor.mpl.gz) |
| ⟨3,20,26⟩ | 1152 | 1132 |  | **1119** | Q | block sum | [JSON](../schemes/3x20x26_m1119_Q.json.gz) · [TXT](../schemes/3x20x26_1119.txt.gz) · [Maple](maple/3x20x26_rank1119_tensor.mpl.gz) |
| ⟨3,20,30⟩ | 1300 | 1300 |  | **1287** | Q | block sum | [JSON](../schemes/3x20x30_m1287_Q.json.gz) · [TXT](../schemes/3x20x30_1287.txt.gz) · [Maple](maple/3x20x30_rank1287_tensor.mpl.gz) |
| ⟨3,20,31⟩ | 1360 | 1351 |  | **1319** | Q | block sum | [JSON](../schemes/3x20x31_m1319_Q.json.gz) · [TXT](../schemes/3x20x31_1319.txt.gz) · [Maple](maple/3x20x31_rank1319_tensor.mpl.gz) |
| ⟨3,21,24⟩ | 1112 | 1083 |  | **1074** | ZT | block sum | [JSON](../schemes/3x21x24_m1074_ZT.json.gz) · [TXT](../schemes/3x21x24_1074.txt.gz) · [Maple](maple/3x21x24_rank1074_tensor.mpl.gz) |
| ⟨3,21,25⟩ | 1158 | 1145 | [~~1134~~](../schemes/3x21x25_m1134_Q.json) | **1127** | ZT | block sum | [JSON](../schemes/3x21x25_m1127_ZT.json.gz) · [TXT](../schemes/3x21x25_1127.txt.gz) · [Maple](maple/3x21x25_rank1127_tensor.mpl.gz) |
| ⟨3,21,26⟩ | 1205 | 1188 |  | **1168** | Q | block sum | [JSON](../schemes/3x21x26_m1168_Q.json.gz) · [TXT](../schemes/3x21x26_1168.txt.gz) · [Maple](maple/3x21x26_rank1168_tensor.mpl.gz) |
| ⟨3,21,27⟩ | 1249 | 1226 |  | **1210** | Q | block sum | [JSON](../schemes/3x21x27_m1210_Q.json.gz) · [TXT](../schemes/3x21x27_1210.txt.gz) · [Maple](maple/3x21x27_rank1210_tensor.mpl.gz) |
| ⟨3,21,29⟩ | 1345 | 1319 |  | **1304** | Q | block sum | [JSON](../schemes/3x21x29_m1304_Q.json.gz) · [TXT](../schemes/3x21x29_1304.txt.gz) · [Maple](maple/3x21x29_rank1304_tensor.mpl.gz) |
| ⟨3,21,30⟩ | 1390 | 1363 |  | **1347** | Q | block sum | [JSON](../schemes/3x21x30_m1347_Q.json.gz) · [TXT](../schemes/3x21x30_1347.txt.gz) · [Maple](maple/3x21x30_rank1347_tensor.mpl.gz) |
| ⟨3,21,31⟩ | 1435 | 1412 |  | **1381** | Q | block sum | [JSON](../schemes/3x21x31_m1381_Q.json.gz) · [TXT](../schemes/3x21x31_1381.txt.gz) · [Maple](maple/3x21x31_rank1381_tensor.mpl.gz) |
| ⟨3,22,28⟩ | 1365 | 1331 | 1301 | **1301** | Q | earlier release | [JSON](../schemes/3x22x28_m1301_Q.json) · [TXT](../schemes/3x22x28_1301.txt) · [Maple](maple/3x22x28_rank1301_tensor.mpl) |
| ⟨3,23,28⟩ | 1419 | 1396 | 1379 | **1379** | Q | earlier release | [JSON](../schemes/3x23x28_m1379_Q.json) · [TXT](../schemes/3x23x28_1379.txt) · [Maple](maple/3x23x28_rank1379_tensor.mpl) |
| ⟨3,23,30⟩ | 1500 | 1498 |  | **1476** | ZT | block sum | [JSON](../schemes/3x23x30_m1476_ZT.json.gz) · [TXT](../schemes/3x23x30_1476.txt.gz) · [Maple](maple/3x23x30_rank1476_tensor.mpl.gz) |
| ⟨3,23,32⟩ | 1615 | 1600 |  | **1556** | Q | block sum | [JSON](../schemes/3x23x32_m1556_Q.json.gz) · [TXT](../schemes/3x23x32_1556.txt.gz) · [Maple](maple/3x23x32_rank1556_tensor.mpl.gz) |
| ⟨3,24,30⟩ | 1552 | 1552 |  | **1526** | Q | block sum | [JSON](../schemes/3x24x30_m1526_Q.json.gz) · [TXT](../schemes/3x24x30_1526.txt.gz) · [Maple](maple/3x24x30_rank1526_tensor.mpl.gz) |
| ⟨3,24,32⟩ | 1672 | 1659 | 1625 | **1625** | Q | earlier release | [JSON](../schemes/3x24x32_m1625_Q.json) · [TXT](../schemes/3x24x32_1625.txt) · [Maple](maple/3x24x32_rank1625_tensor.mpl) |
| ⟨3,25,31⟩ | 1689 | 1685 |  | **1637** | Q | block sum | [JSON](../schemes/3x25x31_m1637_Q.json.gz) · [TXT](../schemes/3x25x31_1637.txt.gz) · [Maple](maple/3x25x31_rank1637_tensor.mpl.gz) |
| ⟨3,25,32⟩ | 1745 | 1736 |  | **1684** | Q | block sum | [JSON](../schemes/3x25x32_m1684_Q.json.gz) · [TXT](../schemes/3x25x32_1684.txt.gz) · [Maple](maple/3x25x32_rank1684_tensor.mpl.gz) |
| ⟨3,28,31⟩ | 1879 | 1826 |  | **1824** | ZT | block sum | [JSON](../schemes/3x28x31_m1824_ZT.json.gz) · [TXT](../schemes/3x28x31_1824.txt.gz) · [Maple](maple/3x28x31_rank1824_tensor.mpl.gz) |
| ⟨3,29,32⟩ | 2030 | 1957 |  | **1946** | ZT | block sum | [JSON](../schemes/3x29x32_m1946_ZT.json.gz) · [TXT](../schemes/3x29x32_1946.txt.gz) · [Maple](maple/3x29x32_rank1946_tensor.mpl.gz) |

### Dimension 4

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨4,4,6⟩ | 73 | 73 | 72 | **72** | Q | earlier release | [JSON](../schemes/4x4x6_m72_Q.json) · [TXT](../schemes/4x4x6_72.txt) · [Maple](maple/4x4x6_rank72_tensor.mpl) |
| ⟨4,4,16⟩ | 188 | 188 | 187 | **187** | Q | earlier release | [JSON](../schemes/4x4x16_m187_Q.json) · [TXT](../schemes/4x4x16_187.txt) · [Maple](maple/4x4x16_rank187_tensor.mpl) |
| ⟨4,4,26⟩ | 303 | 303 | 302 | **302** | Q | earlier release | [JSON](../schemes/4x4x26_m302_Q.json) · [TXT](../schemes/4x4x26_302.txt) · [Maple](maple/4x4x26_rank302_tensor.mpl) |
| ⟨4,5,25⟩ | 365 | 365 | 360 | **360** | Q | earlier release | [JSON](../schemes/4x5x25_m360_Q.json) · [TXT](../schemes/4x5x25_360.txt) · [Maple](maple/4x5x25_rank360_tensor.mpl) |
| ⟨4,5,27⟩ | 395 | 395 | 392 | **392** | Q | earlier release | [JSON](../schemes/4x5x27_m392_Q.json) · [TXT](../schemes/4x5x27_392.txt) · [Maple](maple/4x5x27_rank392_tensor.mpl) |
| ⟨4,5,28⟩ | 409 | 409 | 407 | **407** | Q | earlier release | [JSON](../schemes/4x5x28_m407_Q.json) · [TXT](../schemes/4x5x28_407.txt) · [Maple](maple/4x5x28_rank407_tensor.mpl) |
| ⟨4,5,29⟩ | 424 | 423 | 421 | **421** | Q | earlier release | [JSON](../schemes/4x5x29_m421_Q.json) · [TXT](../schemes/4x5x29_421.txt) · [Maple](maple/4x5x29_rank421_tensor.mpl) |
| ⟨4,5,30⟩ | 438 | 437 | 436 | **436** | Q | earlier release | [JSON](../schemes/4x5x30_m436_Q.json) · [TXT](../schemes/4x5x30_436.txt) · [Maple](maple/4x5x30_rank436_tensor.mpl) |
| ⟨4,5,31⟩ | 452 | 451 | 450 | **450** | Q | earlier release | [JSON](../schemes/4x5x31_m450_Q.json) · [TXT](../schemes/4x5x31_450.txt) · [Maple](maple/4x5x31_rank450_tensor.mpl) |
| ⟨4,5,32⟩ | 466 | 466 | 463 | **463** | Q | earlier release | [JSON](../schemes/4x5x32_m463_Q.json) · [TXT](../schemes/4x5x32_463.txt) · [Maple](maple/4x5x32_rank463_tensor.mpl) |
| ⟨4,5,60⟩ |  |  | 840 | **840** | ZT | earlier release | [JSON](../schemes/4x5x60_m840_ZT.json) · [TXT](../schemes/4x5x60_840.txt) · [Maple](maple/4x5x60_rank840_tensor.mpl) |
| ⟨4,6,36⟩ |  |  | 614 | **614** | Q | earlier release | [JSON](../schemes/4x6x36_m614_Q.json) · [TXT](../schemes/4x6x36_614.txt) · [Maple](maple/4x6x36_rank614_tensor.mpl) |
| ⟨4,6,70⟩ |  |  | 1155 | **1155** | ZT | earlier release | [JSON](../schemes/4x6x70_m1155_ZT.json) · [TXT](../schemes/4x6x70_1155.txt) · [Maple](maple/4x6x70_rank1155_tensor.mpl) |
| ⟨4,7,9⟩ | 185 | 185 | 184 | **184** | Q | earlier release | [JSON](../schemes/4x7x9_m184_Q.json) · [TXT](../schemes/4x7x9_184.txt) · [Maple](maple/4x7x9_rank184_tensor.mpl) |
| ⟨4,7,17⟩ | 346 | 346 | 345 | **345** | Q | earlier release | [JSON](../schemes/4x7x17_m345_Q.json) · [TXT](../schemes/4x7x17_345.txt) · [Maple](maple/4x7x17_rank345_tensor.mpl) |
| ⟨4,7,80⟩ |  |  | 1520 | **1520** | ZT | earlier release | [JSON](../schemes/4x7x80_m1520_ZT.json) · [TXT](../schemes/4x7x80_1520.txt) · [Maple](maple/4x7x80_rank1520_tensor.mpl) |
| ⟨4,8,19⟩ | 430 | 430 | [~~426~~](../schemes/4x8x19_m426_ZT.json) | **419** | ZT | elimination | [JSON](../schemes/4x8x19_m419_ZT.json.gz) · [TXT](../schemes/4x8x19_419.txt.gz) · [Maple](maple/4x8x19_rank419_tensor.mpl.gz) |
| ⟨4,8,21⟩ | 472 | 472 |  | **470** | ZT | block sum | [JSON](../schemes/4x8x21_m470_ZT.json.gz) · [TXT](../schemes/4x8x21_470.txt.gz) · [Maple](maple/4x8x21_rank470_tensor.mpl.gz) |
| ⟨4,8,23⟩ | 518 | 516 |  | **514** | Q | block sum | [JSON](../schemes/4x8x23_m514_Q.json.gz) · [TXT](../schemes/4x8x23_514.txt.gz) · [Maple](maple/4x8x23_rank514_tensor.mpl.gz) |
| ⟨4,8,25⟩ | 563 | 560 |  | **559** | ZT | block sum | [JSON](../schemes/4x8x25_m559_ZT.json.gz) · [TXT](../schemes/4x8x25_559.txt.gz) · [Maple](maple/4x8x25_rank559_tensor.mpl.gz) |
| ⟨4,8,27⟩ | 608 | 602 |  | **599** | ZT | block sum | [JSON](../schemes/4x8x27_m599_ZT.json.gz) · [TXT](../schemes/4x8x27_599.txt.gz) · [Maple](maple/4x8x27_rank599_tensor.mpl.gz) |
| ⟨4,8,29⟩ | 651 | 648 |  | **643** | Q | block sum | [JSON](../schemes/4x8x29_m643_Q.json.gz) · [TXT](../schemes/4x8x29_643.txt.gz) · [Maple](maple/4x8x29_rank643_tensor.mpl.gz) |
| ⟨4,8,31⟩ | 696 | 693 |  | **691** | ZT | block sum | [JSON](../schemes/4x8x31_m691_ZT.json.gz) · [TXT](../schemes/4x8x31_691.txt.gz) · [Maple](maple/4x8x31_rank691_tensor.mpl.gz) |
| ⟨4,9,20⟩ | 500 | 494 | 480 | **480** | ZT | earlier release | [JSON](../schemes/4x9x20_m480_ZT.json) · [TXT](../schemes/4x9x20_480.txt) · [Maple](maple/4x9x20_rank480_tensor.mpl) |
| ⟨4,9,23⟩ | 575 | 569 | 560 | **560** | Q | earlier release | [JSON](../schemes/4x9x23_m560_Q.json) · [TXT](../schemes/4x9x23_560.txt) · [Maple](maple/4x9x23_rank560_tensor.mpl) |
| ⟨4,9,27⟩ | 673 | 667 | 664 | **664** | Q | earlier release | [JSON](../schemes/4x9x27_m664_Q.json) · [TXT](../schemes/4x9x27_664.txt) · [Maple](maple/4x9x27_rank664_tensor.mpl) |
| ⟨4,10,21⟩ | 579 | 579 | [~~573~~](../schemes/4x10x21_m573_ZT.json) | **570** | ZT | elimination | [JSON](../schemes/4x10x21_m570_ZT.json.gz) · [TXT](../schemes/4x10x21_570.txt.gz) · [Maple](maple/4x10x21_rank570_tensor.mpl.gz) |
| ⟨4,10,25⟩ | 690 | 690 |  | **685** | ZT | block sum | [JSON](../schemes/4x10x25_m685_ZT.json.gz) · [TXT](../schemes/4x10x25_685.txt.gz) · [Maple](maple/4x10x25_rank685_tensor.mpl.gz) |
| ⟨4,10,29⟩ | 798 | 798 |  | **794** | Q | block sum | [JSON](../schemes/4x10x29_m794_Q.json.gz) · [TXT](../schemes/4x10x29_794.txt.gz) · [Maple](maple/4x10x29_rank794_tensor.mpl.gz) |
| ⟨4,10,30⟩ | 826 | 822 |  | **820** | ZT | block sum | [JSON](../schemes/4x10x30_m820_ZT.json.gz) · [TXT](../schemes/4x10x30_820.txt.gz) · [Maple](maple/4x10x30_rank820_tensor.mpl.gz) |
| ⟨4,10,31⟩ | 852 | 850 |  | **848** | Q | block sum | [JSON](../schemes/4x10x31_m848_Q.json.gz) · [TXT](../schemes/4x10x31_848.txt.gz) · [Maple](maple/4x10x31_rank848_tensor.mpl.gz) |
| ⟨4,14,30⟩ | 1114 | 1102 | 1095 | **1095** | ZT | earlier release | [JSON](../schemes/4x14x30_m1095_ZT.json) · [TXT](../schemes/4x14x30_1095.txt) · [Maple](maple/4x14x30_rank1095_tensor.mpl) |
| ⟨4,15,23⟩ | 912 | 904 | 902 | **902** | Q | earlier release | [JSON](../schemes/4x15x23_m902_Q.json) · [TXT](../schemes/4x15x23_902.txt) · [Maple](maple/4x15x23_rank902_tensor.mpl) |
| ⟨4,19,27⟩ | 1353 | 1319 | 1318 | **1318** | Q | earlier release | [JSON](../schemes/4x19x27_m1318_Q.json) · [TXT](../schemes/4x19x27_1318.txt) · [Maple](maple/4x19x27_rank1318_tensor.mpl) |
| ⟨4,21,27⟩ | 1440 | 1438 | 1437 | **1437** | Q | earlier release | [JSON](../schemes/4x21x27_m1437_Q.json) · [TXT](../schemes/4x21x27_1437.txt) · [Maple](maple/4x21x27_rank1437_tensor.mpl) |

### Dimension 5

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨5,6,13⟩ | 278 | 278 | [~~274~~](../schemes/5x6x13_m274_ZT.json) | **270**<br>[Matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/5x6x13_m270_ZT.json) | ZT | elimination | [JSON](../schemes/5x6x13_m270_ZT.json.gz) · [TXT](../schemes/5x6x13_270.txt.gz) · [Maple](maple/5x6x13_rank270_tensor.mpl.gz) |
| ⟨5,6,84⟩ |  |  | 1680 | **1680** | ZT | earlier release | [JSON](../schemes/5x6x84_m1680_ZT.json) · [TXT](../schemes/5x6x84_1680.txt) · [Maple](maple/5x6x84_rank1680_tensor.mpl) |
| ⟨5,7,48⟩ |  |  | 1104 | **1104** | ZT | earlier release | [JSON](../schemes/5x7x48_m1104_ZT.json) · [TXT](../schemes/5x7x48_1104.txt) · [Maple](maple/5x7x48_rank1104_tensor.mpl) |
| ⟨5,8,17⟩ | 477 | 477 |  | **472** | Q | folded | [JSON](../schemes/5x8x17_m472_Q.json.gz) · [TXT](../schemes/5x8x17_472.txt.gz) · [Maple](maple/5x8x17_rank472_tensor.mpl.gz) |
| ⟨5,8,18⟩ | 501 | 501 |  | **494** | Q | folded | [JSON](../schemes/5x8x18_m494_Q.json.gz) · [TXT](../schemes/5x8x18_494.txt.gz) · [Maple](maple/5x8x18_rank494_tensor.mpl.gz) |
| ⟨5,8,19⟩ | 531 | 530 |  | **526** | Q | folded | [JSON](../schemes/5x8x19_m526_Q.json.gz) · [TXT](../schemes/5x8x19_526.txt.gz) · [Maple](maple/5x8x19_rank526_tensor.mpl.gz) |
| ⟨5,8,20⟩ | 557 | 557 |  | **552** | Q | folded | [JSON](../schemes/5x8x20_m552_Q.json.gz) · [TXT](../schemes/5x8x20_552.txt.gz) · [Maple](maple/5x8x20_rank552_tensor.mpl.gz) |
| ⟨5,8,22⟩ | 614 | 613 |  | **610** | Q | folded | [JSON](../schemes/5x8x22_m610_Q.json.gz) · [TXT](../schemes/5x8x22_610.txt.gz) · [Maple](maple/5x8x22_rank610_tensor.mpl.gz) |
| ⟨5,8,31⟩ | 861 | 856 |  | **854** | Q | folded | [JSON](../schemes/5x8x31_m854_Q.json.gz) · [TXT](../schemes/5x8x31_854.txt.gz) · [Maple](maple/5x8x31_rank854_tensor.mpl.gz) |
| ⟨5,10,23⟩ | 787 | 780 | [~~763~~](../schemes/5x10x23_m763_ZT.json) | **754** | ZT | elimination | [JSON](../schemes/5x10x23_m754_ZT.json.gz) · [TXT](../schemes/5x10x23_754.txt.gz) · [Maple](maple/5x10x23_rank754_tensor.mpl.gz) |
| ⟨5,10,25⟩ | 856 | 851 |  | **833** | ZT | block sum | [JSON](../schemes/5x10x25_m833_ZT.json.gz) · [TXT](../schemes/5x10x25_833.txt.gz) · [Maple](maple/5x10x25_rank833_tensor.mpl.gz) |
| ⟨5,10,26⟩ | 889 | 880 |  | **868** | ZT | block sum | [JSON](../schemes/5x10x26_m868_ZT.json.gz) · [TXT](../schemes/5x10x26_868.txt.gz) · [Maple](maple/5x10x26_rank868_tensor.mpl.gz) |
| ⟨5,10,27⟩ | 927 | 915 |  | **900** | ZT | block sum | [JSON](../schemes/5x10x27_m900_ZT.json.gz) · [TXT](../schemes/5x10x27_900.txt.gz) · [Maple](maple/5x10x27_rank900_tensor.mpl.gz) |
| ⟨5,10,28⟩ | 957 | 947 |  | **932** | ZT | block sum | [JSON](../schemes/5x10x28_m932_ZT.json.gz) · [TXT](../schemes/5x10x28_932.txt.gz) · [Maple](maple/5x10x28_rank932_tensor.mpl.gz) |
| ⟨5,10,29⟩ | 993 | 979 |  | **970** | ZT | block sum | [JSON](../schemes/5x10x29_m970_ZT.json.gz) · [TXT](../schemes/5x10x29_970.txt.gz) · [Maple](maple/5x10x29_rank970_tensor.mpl.gz) |
| ⟨5,10,30⟩ | 1015 | 1010 |  | **1008** | ZT | block sum | [JSON](../schemes/5x10x30_m1008_ZT.json.gz) · [TXT](../schemes/5x10x30_1008.txt.gz) · [Maple](maple/5x10x30_rank1008_tensor.mpl.gz) |
| ⟨5,10,31⟩ | 1057 | 1050 |  | **1038** | Q | block sum | [JSON](../schemes/5x10x31_m1038_Q.json.gz) · [TXT](../schemes/5x10x31_1038.txt.gz) · [Maple](maple/5x10x31_rank1038_tensor.mpl.gz) |
| ⟨5,10,32⟩ | 1090 | 1083 |  | **1076** | ZT | block sum | [JSON](../schemes/5x10x32_m1076_ZT.json.gz) · [TXT](../schemes/5x10x32_1076.txt.gz) · [Maple](maple/5x10x32_rank1076_tensor.mpl.gz) |
| ⟨5,11,23⟩ | 864 | 851 | 837 | **837** | ZT | earlier release | [JSON](../schemes/5x11x23_m837_ZT.json) · [TXT](../schemes/5x11x23_837.txt) · [Maple](maple/5x11x23_rank837_tensor.mpl) |
| ⟨5,11,24⟩ | 891 | 860 | 840 | **840** | ZT | earlier release | [JSON](../schemes/5x11x24_m840_ZT.json) · [TXT](../schemes/5x11x24_840.txt) · [Maple](maple/5x11x24_rank840_tensor.mpl) |
| ⟨5,12,17⟩ | 692 | 690 |  | **688** | Q | grouped blocks | [JSON](../schemes/5x12x17_m688_Q.json.gz) · [TXT](../schemes/5x12x17_688.txt.gz) · [Maple](maple/5x12x17_rank688_tensor.mpl.gz) |
| ⟨5,12,25⟩ | 996 | 989 | [~~976~~](../schemes/5x12x25_m976_ZT.json) | **972** | ZT | elimination | [JSON](../schemes/5x12x25_m972_ZT.json.gz) · [TXT](../schemes/5x12x25_972.txt.gz) · [Maple](maple/5x12x25_rank972_tensor.mpl.gz) |
| ⟨5,13,26⟩ | 1134 | 1130 | [~~1122~~](../schemes/5x13x26_m1122_ZT.json) | **1114** | ZT | elimination | [JSON](../schemes/5x13x26_m1114_ZT.json.gz) · [TXT](../schemes/5x13x26_1114.txt.gz) · [Maple](maple/5x13x26_rank1114_tensor.mpl.gz) |
| ⟨5,13,27⟩ | 1178 | 1174 |  | **1173** | Q | subspace | [JSON](../schemes/5x13x27_m1173_Q.json.gz) · [TXT](../schemes/5x13x27_1173.txt.gz) · [Maple](maple/5x13x27_rank1173_tensor.mpl.gz) |
| ⟨5,14,25⟩ | 1173 | 1170 |  | **1168** | ZT | block sum | [JSON](../schemes/5x14x25_m1168_ZT.json.gz) · [TXT](../schemes/5x14x25_1168.txt.gz) · [Maple](maple/5x14x25_rank1168_tensor.mpl.gz) |
| ⟨5,14,32⟩ | 1501 | 1478 |  | **1464** | Z | folded | [JSON](../schemes/5x14x32_m1464_Z.json.gz) · [TXT](../schemes/5x14x32_1464.txt.gz) · [Maple](maple/5x14x32_rank1464_tensor.mpl.gz) |
| ⟨5,16,18⟩ | 957 | 954 |  | **952** | Z | grouped blocks | [JSON](../schemes/5x16x18_m952_Z.json.gz) · [TXT](../schemes/5x16x18_952.txt.gz) · [Maple](maple/5x16x18_rank952_tensor.mpl.gz) |
| ⟨5,16,21⟩ | 1116 | 1107 |  | **1106** | Q | grouped blocks | [JSON](../schemes/5x16x21_m1106_Q.json.gz) · [TXT](../schemes/5x16x21_1106.txt.gz) · [Maple](maple/5x16x21_rank1106_tensor.mpl.gz) |
| ⟨5,17,25⟩ | 1413 | 1405 |  | **1403** | ZT | block sum | [JSON](../schemes/5x17x25_m1403_ZT.json.gz) · [TXT](../schemes/5x17x25_1403.txt.gz) · [Maple](maple/5x17x25_rank1403_tensor.mpl.gz) |
| ⟨5,18,20⟩ | 1185 | 1185 |  | **1184** | Q | grouped blocks | [JSON](../schemes/5x18x20_m1184_Q.json.gz) · [TXT](../schemes/5x18x20_1184.txt.gz) · [Maple](maple/5x18x20_rank1184_tensor.mpl.gz) |
| ⟨5,18,22⟩ | 1305 | 1296 |  | **1290** | Q | grouped blocks | [JSON](../schemes/5x18x22_m1290_Q.json.gz) · [TXT](../schemes/5x18x22_1290.txt.gz) · [Maple](maple/5x18x22_rank1290_tensor.mpl.gz) |
| ⟨5,19,22⟩ | 1388 | 1380 |  | **1378** | Q | grouped blocks | [JSON](../schemes/5x19x22_m1378_Q.json.gz) · [TXT](../schemes/5x19x22_1378.txt.gz) · [Maple](maple/5x19x22_rank1378_tensor.mpl.gz) |
| ⟨5,20,21⟩ | 1388 | 1386 |  | **1380** | Q | grouped blocks | [JSON](../schemes/5x20x21_m1380_Q.json.gz) · [TXT](../schemes/5x20x21_1380.txt.gz) · [Maple](maple/5x20x21_rank1380_tensor.mpl.gz) |
| ⟨5,20,22⟩ | 1457 | 1439 |  | **1437** | Q | grouped blocks | [JSON](../schemes/5x20x22_m1437_Q.json.gz) · [TXT](../schemes/5x20x22_1437.txt.gz) · [Maple](maple/5x20x22_rank1437_tensor.mpl.gz) |
| ⟨5,21,22⟩ | 1524 | 1515 |  | **1509** | Q | grouped blocks | [JSON](../schemes/5x21x22_m1509_Q.json.gz) · [TXT](../schemes/5x21x22_1509.txt.gz) · [Maple](maple/5x21x22_rank1509_tensor.mpl.gz) |
| ⟨5,21,30⟩ | 2060 | 2000 |  | **1988** | Q | grouped blocks | [JSON](../schemes/5x21x30_m1988_Q.json.gz) · [TXT](../schemes/5x21x30_1988.txt.gz) · [Maple](maple/5x21x30_rank1988_tensor.mpl.gz) |
| ⟨5,21,31⟩ | 2151 | 2098 |  | **2093** | Q | earlier sum | [JSON](../schemes/5x21x31_m2093_Q.json.gz) · [TXT](../schemes/5x21x31_2093.txt.gz) · [Maple](maple/5x21x31_rank2093_tensor.mpl.gz) |
| ⟨5,21,32⟩ | 2192 | 2165 |  | **2153** | Q | earlier sum | [JSON](../schemes/5x21x32_m2153_Q.json.gz) · [TXT](../schemes/5x21x32_2153.txt.gz) · [Maple](maple/5x21x32_rank2153_tensor.mpl.gz) |
| ⟨5,22,27⟩ | 1967 | 1932 |  | **1920** | Q | grouped blocks | [JSON](../schemes/5x22x27_m1920_Q.json.gz) · [TXT](../schemes/5x22x27_1920.txt.gz) · [Maple](maple/5x22x27_rank1920_tensor.mpl.gz) |
| ⟨5,22,28⟩ | 2010 | 1990 |  | **1978** | Q | grouped blocks | [JSON](../schemes/5x22x28_m1978_Q.json.gz) · [TXT](../schemes/5x22x28_1978.txt.gz) · [Maple](maple/5x22x28_rank1978_tensor.mpl.gz) |
| ⟨5,27,30⟩ | 2630 | 2581 |  | **2580** | Q | unequal blocks | [JSON](../schemes/5x27x30_m2580_Q.json.gz) · [TXT](../schemes/5x27x30_2580.txt.gz) · [Maple](maple/5x27x30_rank2580_tensor.mpl.gz) |
| ⟨5,28,29⟩ | 2638 | 2599 |  | **2594** | Q | elimination | [JSON](../schemes/5x28x29_m2594_Q.json.gz) · [TXT](../schemes/5x28x29_2594.txt.gz) · [Maple](maple/5x28x29_rank2594_tensor.mpl.gz) |
| ⟨5,28,30⟩ | 2721 | 2665 | [~~2660~~](../schemes/5x28x30_m2660_Q.json) | **2658** | Q | grouped blocks | [JSON](../schemes/5x28x30_m2658_Q.json.gz) · [TXT](../schemes/5x28x30_2658.txt.gz) · [Maple](maple/5x28x30_rank2658_tensor.mpl.gz) |

### Dimension 6

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨6,6,6⟩ | 153 | 153 | 151 | **151** | Q | earlier release | [JSON](../schemes/6x6x6_m151_Q.json) · [TXT](../schemes/6x6x6_151.txt) · [Maple](maple/6x6x6_rank151_tensor.mpl) |
| ⟨6,6,14⟩ | 336 | 336 | 329 | **329** | ZT | earlier release | [JSON](../schemes/6x6x14_m329_ZT.json) · [TXT](../schemes/6x6x14_329.txt) · [Maple](maple/6x6x14_rank329_tensor.mpl) |
| ⟨6,7,15⟩ | 430 | 429 | [~~425~~](../schemes/6x7x15_m425_ZT.json) | **420**<br>[Matched](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/6x7x15_m420_ZT.json) | ZT | elimination | [JSON](../schemes/6x7x15_m420_ZT.json.gz) · [TXT](../schemes/6x7x15_420.txt.gz) · [Maple](maple/6x7x15_rank420_tensor.mpl.gz) |
| ⟨6,7,19⟩ | 548 | 545 |  | **541** | Q | folded | [JSON](../schemes/6x7x19_m541_Q.json.gz) · [TXT](../schemes/6x7x19_541.txt.gz) · [Maple](maple/6x7x19_rank541_tensor.mpl.gz) |
| ⟨6,7,20⟩ | 574 | 573 |  | **567** | Q | folded | [JSON](../schemes/6x7x20_m567_Q.json.gz) · [TXT](../schemes/6x7x20_567.txt.gz) · [Maple](maple/6x7x20_rank567_tensor.mpl.gz) |
| ⟨6,7,21⟩ | 600 | 600 |  | **599** | Q | folded | [JSON](../schemes/6x7x21_m599_Q.json.gz) · [TXT](../schemes/6x7x21_599.txt.gz) · [Maple](maple/6x7x21_rank599_tensor.mpl.gz) |
| ⟨6,7,22⟩ | 629 | 628 |  | **625** | Q | folded | [JSON](../schemes/6x7x22_m625_Q.json.gz) · [TXT](../schemes/6x7x22_625.txt.gz) · [Maple](maple/6x7x22_rank625_tensor.mpl.gz) |
| ⟨6,7,32⟩ | 909 | 908 |  | **899** | Q | folded | [JSON](../schemes/6x7x32_m899_Q.json.gz) · [TXT](../schemes/6x7x32_899.txt.gz) · [Maple](maple/6x7x32_rank899_tensor.mpl.gz) |
| ⟨6,7,112⟩ |  |  | 3024 | **3024** | ZT | earlier release | [JSON](../schemes/6x7x112_m3024_ZT.json) · [TXT](../schemes/6x7x112_3024.txt) · [Maple](maple/6x7x112_rank3024_tensor.mpl) |
| ⟨6,8,16⟩ | 510 | 510 |  | **509** | Q | folded | [JSON](../schemes/6x8x16_m509_Q.json.gz) · [TXT](../schemes/6x8x16_509.txt.gz) · [Maple](maple/6x8x16_rank509_tensor.mpl.gz) |
| ⟨6,8,17⟩ | 542 | 541 |  | **539** | Q | folded | [JSON](../schemes/6x8x17_m539_Q.json.gz) · [TXT](../schemes/6x8x17_539.txt.gz) · [Maple](maple/6x8x17_rank539_tensor.mpl.gz) |
| ⟨6,8,19⟩ | 606 | 603 |  | **600** | Q | folded | [JSON](../schemes/6x8x19_m600_Q.json.gz) · [TXT](../schemes/6x8x19_600.txt.gz) · [Maple](maple/6x8x19_rank600_tensor.mpl.gz) |
| ⟨6,10,10⟩ | 406 | 406 | 395 | **395** | Q | earlier release | [JSON](../schemes/6x10x10_m395_Q.json) · [TXT](../schemes/6x10x10_395.txt) · [Maple](maple/6x10x10_rank395_tensor.mpl) |
| ⟨6,13,28⟩ | 1379 | 1364 | 1344 | **1344** | ZT | earlier release | [JSON](../schemes/6x13x28_m1344_ZT.json) · [TXT](../schemes/6x13x28_1344.txt) · [Maple](maple/6x13x28_rank1344_tensor.mpl) |
| ⟨6,15,15⟩ | 859 | 859 | 855 | **855** | Q | earlier release | [JSON](../schemes/6x15x15_m855_Q.json) · [TXT](../schemes/6x15x15_855.txt) · [Maple](maple/6x15x15_rank855_tensor.mpl) |
| ⟨6,16,19⟩ | 1164 | 1152 |  | **1149** | Q | grouped blocks | [JSON](../schemes/6x16x19_m1149_Q.json.gz) · [TXT](../schemes/6x16x19_1149.txt.gz) · [Maple](maple/6x16x19_rank1149_tensor.mpl.gz) |
| ⟨6,19,22⟩ | 1592 | 1567 |  | **1566** | Q | grouped blocks | [JSON](../schemes/6x19x22_m1566_Q.json.gz) · [TXT](../schemes/6x19x22_1566.txt.gz) · [Maple](maple/6x19x22_rank1566_tensor.mpl.gz) |
| ⟨6,21,31⟩ | 2326 | 2299 |  | **2290** | Q | unequal blocks | [JSON](../schemes/6x21x31_m2290_Q.json.gz) · [TXT](../schemes/6x21x31_2290.txt.gz) · [Maple](maple/6x21x31_rank2290_tensor.mpl.gz) |
| ⟨6,21,32⟩ | 2394 | 2387 |  | **2380** | Q | unequal blocks | [JSON](../schemes/6x21x32_m2380_Q.json.gz) · [TXT](../schemes/6x21x32_2380.txt.gz) · [Maple](maple/6x21x32_rank2380_tensor.mpl.gz) |
| ⟨6,22,23⟩ | 1895 | 1858 |  | **1852** | Q | grouped blocks | [JSON](../schemes/6x22x23_m1852_Q.json.gz) · [TXT](../schemes/6x22x23_1852.txt.gz) · [Maple](maple/6x22x23_rank1852_tensor.mpl.gz) |
| ⟨6,24,31⟩ | 2664 | 2628 |  | **2619** | Q | unequal blocks | [JSON](../schemes/6x24x31_m2619_Q.json.gz) · [TXT](../schemes/6x24x31_2619.txt.gz) · [Maple](maple/6x24x31_rank2619_tensor.mpl.gz) |
| ⟨6,24,32⟩ | 2742 | 2723 |  | **2718** | Q | unequal blocks | [JSON](../schemes/6x24x32_m2718_Q.json.gz) · [TXT](../schemes/6x24x32_2718.txt.gz) · [Maple](maple/6x24x32_rank2718_tensor.mpl.gz) |
| ⟨6,25,27⟩ | 2482 | 2446 |  | **2437** | Q | unequal blocks | [JSON](../schemes/6x25x27_m2437_Q.json.gz) · [TXT](../schemes/6x25x27_2437.txt.gz) · [Maple](maple/6x25x27_rank2437_tensor.mpl.gz) |
| ⟨6,25,30⟩ | 2700 | 2662 |  | **2660** | Q | unequal blocks | [JSON](../schemes/6x25x30_m2660_Q.json.gz) · [TXT](../schemes/6x25x30_2660.txt.gz) · [Maple](maple/6x25x30_rank2660_tensor.mpl.gz) |
| ⟨6,26,27⟩ | 2569 | 2553 |  | **2545** | Q | unequal blocks | [JSON](../schemes/6x26x27_m2545_Q.json.gz) · [TXT](../schemes/6x26x27_2545.txt.gz) · [Maple](maple/6x26x27_rank2545_tensor.mpl.gz) |
| ⟨6,27,31⟩ | 3002 | 2997 |  | **2948** | Q | unequal blocks | [JSON](../schemes/6x27x31_m2948_Q.json.gz) · [TXT](../schemes/6x27x31_2948.txt.gz) · [Maple](maple/6x27x31_rank2948_tensor.mpl.gz) |
| ⟨6,27,32⟩ | 3089 | 3096 |  | **3065** | Q | unequal blocks | [JSON](../schemes/6x27x32_m3065_Q.json.gz) · [TXT](../schemes/6x27x32_3065.txt.gz) · [Maple](maple/6x27x32_rank3065_tensor.mpl.gz) |
| ⟨6,28,31⟩ | 3138 | 3096 |  | **3090** | ZT | unequal blocks | [JSON](../schemes/6x28x31_m3090_ZT.json.gz) · [TXT](../schemes/6x28x31_3090.txt.gz) · [Maple](maple/6x28x31_rank3090_tensor.mpl.gz) |
| ⟨6,28,32⟩ | 3212 | 3190 |  | **3180** | ZT | unequal blocks | [JSON](../schemes/6x28x32_m3180_ZT.json.gz) · [TXT](../schemes/6x28x32_3180.txt.gz) · [Maple](maple/6x28x32_rank3180_tensor.mpl.gz) |
| ⟨6,30,31⟩ | 3328 | 3295 |  | **3277** | Q | unequal blocks | [JSON](../schemes/6x30x31_m3277_Q.json.gz) · [TXT](../schemes/6x30x31_3277.txt.gz) · [Maple](maple/6x30x31_rank3277_tensor.mpl.gz) |
| ⟨6,31,32⟩ | 3592 | 3546 |  | **3534** | Z | unequal blocks | [JSON](../schemes/6x31x32_m3534_Z.json.gz) · [TXT](../schemes/6x31x32_3534.txt.gz) · [Maple](maple/6x31x32_rank3534_tensor.mpl.gz) |
| ⟨6,32,32⟩ | 3648 | 3651 |  | **3633** | Z | unequal blocks | [JSON](../schemes/6x32x32_m3633_Z.json.gz) · [TXT](../schemes/6x32x32_3633.txt.gz) · [Maple](maple/6x32x32_rank3633_tensor.mpl.gz) |

### Dimension 7

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨7,7,10⟩ | 345 | 345 |  | **344** | Q | folded | [JSON](../schemes/7x7x10_m344_Q.json.gz) · [TXT](../schemes/7x7x10_344.txt.gz) · [Maple](maple/7x7x10_rank344_tensor.mpl.gz) |
| ⟨7,7,11⟩ | 376 | 376 |  | **375** | Q | folded | [JSON](../schemes/7x7x11_m375_Q.json.gz) · [TXT](../schemes/7x7x11_375.txt.gz) · [Maple](maple/7x7x11_rank375_tensor.mpl.gz) |
| ⟨7,7,12⟩ | 402 | 402 |  | **400** | Q | folded | [JSON](../schemes/7x7x12_m400_Q.json.gz) · [TXT](../schemes/7x7x12_400.txt.gz) · [Maple](maple/7x7x12_rank400_tensor.mpl.gz) |
| ⟨7,7,15⟩ | 507 | 503 | 493 | ~~493~~<br>[Superseded by 483](https://github.com/dronperminov/FastMatrixMultiplication/blob/91f7a3312282ef0bb24837ebad02420166f21bb6/schemes/results/ZT/7x7x15_m483_ZT.json) | ZT | earlier release | [JSON](../schemes/7x7x15_m493_ZT.json) · [TXT](../schemes/7x7x15_493.txt) · [Maple](maple/7x7x15_rank493_tensor.mpl) |
| ⟨7,7,16⟩ | 537 | 535 | 496 | **496** | ZT | earlier release | [JSON](../schemes/7x7x16_m496_ZT.json) · [TXT](../schemes/7x7x16_496.txt) · [Maple](maple/7x7x16_rank496_tensor.mpl) |
| ⟨7,8,11⟩ | 422 | 422 |  | **421** | Q | folded | [JSON](../schemes/7x8x11_m421_Q.json.gz) · [TXT](../schemes/7x8x11_421.txt.gz) · [Maple](maple/7x8x11_rank421_tensor.mpl.gz) |
| ⟨7,8,12⟩ | 452 | 452 |  | **450** | Q | folded | [JSON](../schemes/7x8x12_m450_Q.json.gz) · [TXT](../schemes/7x8x12_450.txt.gz) · [Maple](maple/7x8x12_rank450_tensor.mpl.gz) |
| ⟨7,8,13⟩ | 495 | 495 |  | **494** | Q | folded | [JSON](../schemes/7x8x13_m494_Q.json.gz) · [TXT](../schemes/7x8x13_494.txt.gz) · [Maple](maple/7x8x13_rank494_tensor.mpl.gz) |
| ⟨7,8,17⟩ | 635 | 636 | [~~622~~](../schemes/7x8x17_m622_ZT.json) | **616** | ZT | elimination | [JSON](../schemes/7x8x17_m616_ZT.json.gz) · [TXT](../schemes/7x8x17_616.txt.gz) · [Maple](maple/7x8x17_rank616_tensor.mpl.gz) |
| ⟨7,8,18⟩ | 665 | 665 |  | **656** | Q | folded | [JSON](../schemes/7x8x18_m656_Q.json.gz) · [TXT](../schemes/7x8x18_656.txt.gz) · [Maple](maple/7x8x18_rank656_tensor.mpl.gz) |
| ⟨7,8,19⟩ | 705 | 705 |  | **698** | Q | folded | [JSON](../schemes/7x8x19_m698_Q.json.gz) · [TXT](../schemes/7x8x19_698.txt.gz) · [Maple](maple/7x8x19_rank698_tensor.mpl.gz) |
| ⟨7,8,20⟩ | 736 | 736 |  | **730** | Q | folded | [JSON](../schemes/7x8x20_m730_Q.json.gz) · [TXT](../schemes/7x8x20_730.txt.gz) · [Maple](maple/7x8x20_rank730_tensor.mpl.gz) |
| ⟨7,8,25⟩ | 928 | 927 |  | **922** | Q | block sum | [JSON](../schemes/7x8x25_m922_Q.json.gz) · [TXT](../schemes/7x8x25_922.txt.gz) · [Maple](maple/7x8x25_rank922_tensor.mpl.gz) |
| ⟨7,8,29⟩ | 1076 | 1075 |  | **1066** | Q | block sum | [JSON](../schemes/7x8x29_m1066_Q.json.gz) · [TXT](../schemes/7x8x29_1066.txt.gz) · [Maple](maple/7x8x29_rank1066_tensor.mpl.gz) |
| ⟨7,8,30⟩ | 1112 | 1108 |  | **1106** | Q | folded | [JSON](../schemes/7x8x30_m1106_Q.json.gz) · [TXT](../schemes/7x8x30_1106.txt.gz) · [Maple](maple/7x8x30_rank1106_tensor.mpl.gz) |
| ⟨7,9,22⟩ | 909 | 898 |  | **894** | Q | grouped blocks | [JSON](../schemes/7x9x22_m894_Q.json.gz) · [TXT](../schemes/7x9x22_894.txt.gz) · [Maple](maple/7x9x22_rank894_tensor.mpl.gz) |
| ⟨7,9,27⟩ | 1109 | 1100 | [~~1098~~](../schemes/7x9x27_m1098_Q.json) | **1089** | Q | grouped blocks | [JSON](../schemes/7x9x27_m1089_Q.json.gz) · [TXT](../schemes/7x9x27_1089.txt.gz) · [Maple](maple/7x9x27_rank1089_tensor.mpl.gz) |
| ⟨7,10,22⟩ | 1018 | 1014 |  | **1007** | Q | grouped blocks | [JSON](../schemes/7x10x22_m1007_Q.json.gz) · [TXT](../schemes/7x10x22_1007.txt.gz) · [Maple](maple/7x10x22_rank1007_tensor.mpl.gz) |
| ⟨7,10,27⟩ | 1248 | 1229 |  | **1221** | Q | subspace | [JSON](../schemes/7x10x27_m1221_Q.json.gz) · [TXT](../schemes/7x10x27_1221.txt.gz) · [Maple](maple/7x10x27_rank1221_tensor.mpl.gz) |
| ⟨7,10,29⟩ | 1342 | 1324 |  | **1321** | Q | unequal blocks | [JSON](../schemes/7x10x29_m1321_Q.json.gz) · [TXT](../schemes/7x10x29_1321.txt.gz) · [Maple](maple/7x10x29_rank1321_tensor.mpl.gz) |
| ⟨7,11,16⟩ | 822 | 818 |  | **816** | Z | grouped blocks | [JSON](../schemes/7x11x16_m816_Z.json.gz) · [TXT](../schemes/7x11x16_816.txt.gz) · [Maple](maple/7x11x16_rank816_tensor.mpl.gz) |
| ⟨7,11,18⟩ | 910 | 903 |  | **893** | Q | grouped blocks | [JSON](../schemes/7x11x18_m893_Q.json.gz) · [TXT](../schemes/7x11x18_893.txt.gz) · [Maple](maple/7x11x18_rank893_tensor.mpl.gz) |
| ⟨7,11,19⟩ | 970 | 967 |  | **954** | Q | grouped blocks | [JSON](../schemes/7x11x19_m954_Q.json.gz) · [TXT](../schemes/7x11x19_954.txt.gz) · [Maple](maple/7x11x19_rank954_tensor.mpl.gz) |
| ⟨7,11,21⟩ | 1063 | 1058 |  | **1048** | Q | grouped blocks | [JSON](../schemes/7x11x21_m1048_Q.json.gz) · [TXT](../schemes/7x11x21_1048.txt.gz) · [Maple](maple/7x11x21_rank1048_tensor.mpl.gz) |
| ⟨7,11,27⟩ | 1351 | 1330 |  | **1327** | Q | folded | [JSON](../schemes/7x11x27_m1327_Q.json.gz) · [TXT](../schemes/7x11x27_1327.txt.gz) · [Maple](maple/7x11x27_rank1327_tensor.mpl.gz) |
| ⟨7,12,27⟩ | 1434 | 1427 | 1416 | **1416** | Q | earlier release | [JSON](../schemes/7x12x27_m1416_Q.json) · [TXT](../schemes/7x12x27_1416.txt) · [Maple](maple/7x12x27_rank1416_tensor.mpl) |
| ⟨7,12,28⟩ | 1494 | 1485 |  | **1479** | Q | subspace | [JSON](../schemes/7x12x28_m1479_Q.json.gz) · [TXT](../schemes/7x12x28_1479.txt.gz) · [Maple](maple/7x12x28_rank1479_tensor.mpl.gz) |
| ⟨7,13,17⟩ | 1026 | 1023 |  | **1022** | Q | unequal blocks | [JSON](../schemes/7x13x17_m1022_Q.json.gz) · [TXT](../schemes/7x13x17_1022.txt.gz) · [Maple](maple/7x13x17_rank1022_tensor.mpl.gz) |
| ⟨7,13,20⟩ | 1199 | 1188 |  | **1185** | Q | unequal blocks | [JSON](../schemes/7x13x20_m1185_Q.json.gz) · [TXT](../schemes/7x13x20_1185.txt.gz) · [Maple](maple/7x13x20_rank1185_tensor.mpl.gz) |
| ⟨7,13,21⟩ | 1248 | 1244 |  | **1241** | Q | unequal blocks | [JSON](../schemes/7x13x21_m1241_Q.json.gz) · [TXT](../schemes/7x13x21_1241.txt.gz) · [Maple](maple/7x13x21_rank1241_tensor.mpl.gz) |
| ⟨7,13,22⟩ | 1312 | 1296 |  | **1293** | Q | unequal blocks | [JSON](../schemes/7x13x22_m1293_Q.json.gz) · [TXT](../schemes/7x13x22_1293.txt.gz) · [Maple](maple/7x13x22_rank1293_tensor.mpl.gz) |
| ⟨7,13,23⟩ | 1356 | 1352 |  | **1349** | Q | unequal blocks | [JSON](../schemes/7x13x23_m1349_Q.json.gz) · [TXT](../schemes/7x13x23_1349.txt.gz) · [Maple](maple/7x13x23_rank1349_tensor.mpl.gz) |
| ⟨7,13,27⟩ | 1575 | 1571 |  | **1566** | Q | subspace | [JSON](../schemes/7x13x27_m1566_Q.json.gz) · [TXT](../schemes/7x13x27_1566.txt.gz) · [Maple](maple/7x13x27_rank1566_tensor.mpl.gz) |
| ⟨7,14,31⟩ | 1958 | 1901 | [~~1881~~](../schemes/7x14x31_m1881_ZT.json) | **1868** | ZT | elimination | [JSON](../schemes/7x14x31_m1868_ZT.json.gz) · [TXT](../schemes/7x14x31_1868.txt.gz) · [Maple](maple/7x14x31_rank1868_tensor.mpl.gz) |
| ⟨7,15,17⟩ | 1166 | 1165 |  | **1161** | ZT | block sum | [JSON](../schemes/7x15x17_m1161_ZT.json.gz) · [TXT](../schemes/7x15x17_1161.txt.gz) · [Maple](maple/7x15x17_rank1161_tensor.mpl.gz) |
| ⟨7,15,32⟩ | 2110 | 2061 | 2016 | **2016** | ZT | earlier release | [JSON](../schemes/7x15x32_m2016_ZT.json) · [TXT](../schemes/7x15x32_2016.txt) · [Maple](maple/7x15x32_rank2016_tensor.mpl) |
| ⟨7,16,22⟩ | 1591 | 1557 |  | **1546** | Q | grouped blocks | [JSON](../schemes/7x16x22_m1546_Q.json.gz) · [TXT](../schemes/7x16x22_1546.txt.gz) · [Maple](maple/7x16x22_rank1546_tensor.mpl.gz) |
| ⟨7,16,27⟩ | 1935 | 1890 | [~~1888~~](../schemes/7x16x27_m1888_Q.json) | **1884** | Q | grouped blocks | [JSON](../schemes/7x16x27_m1884_Q.json.gz) · [TXT](../schemes/7x16x27_1884.txt.gz) · [Maple](maple/7x16x27_rank1884_tensor.mpl.gz) |
| ⟨7,16,28⟩ | 1990 | 1955 |  | **1950** | Q | grouped blocks | [JSON](../schemes/7x16x28_m1950_Q.json.gz) · [TXT](../schemes/7x16x28_1950.txt.gz) · [Maple](maple/7x16x28_rank1950_tensor.mpl.gz) |
| ⟨7,20,22⟩ | 1966 | 1940 |  | **1938** | Z | grouped blocks | [JSON](../schemes/7x20x22_m1938_Z.json.gz) · [TXT](../schemes/7x20x22_1938.txt.gz) · [Maple](maple/7x20x22_rank1938_tensor.mpl.gz) |
| ⟨7,20,28⟩ | 2440 | 2436 |  | **2430** | Q | grouped blocks | [JSON](../schemes/7x20x28_m2430_Q.json.gz) · [TXT](../schemes/7x20x28_2430.txt.gz) · [Maple](maple/7x20x28_rank2430_tensor.mpl.gz) |
| ⟨7,26,27⟩ | 3041 | 3038 |  | **3029** | Q | elimination | [JSON](../schemes/7x26x27_m3029_Q.json.gz) · [TXT](../schemes/7x26x27_3029.txt.gz) · [Maple](maple/7x26x27_rank3029_tensor.mpl.gz) |
| ⟨7,27,27⟩ | 3123 | 3123 | 3117 | **3117** | Q | earlier release | [JSON](../schemes/7x27x27_m3117_Q.json) · [TXT](../schemes/7x27x27_3117.txt) · [Maple](maple/7x27x27_rank3117_tensor.mpl) |
| ⟨7,27,29⟩ | 3358 | 3358 |  | **3357** | Q | folded | [JSON](../schemes/7x27x29_m3357_Q.json.gz) · [TXT](../schemes/7x27x29_3357.txt.gz) · [Maple](maple/7x27x29_rank3357_tensor.mpl.gz) |
| ⟨7,27,32⟩ | 3710 | 3691 |  | **3672** | Q | unequal blocks | [JSON](../schemes/7x27x32_m3672_Q.json.gz) · [TXT](../schemes/7x27x32_3672.txt.gz) · [Maple](maple/7x27x32_rank3672_tensor.mpl.gz) |
| ⟨7,28,28⟩ | 3384 | 3354 |  | **3339** | Q | subspace | [JSON](../schemes/7x28x28_m3339_Q.json.gz) · [TXT](../schemes/7x28x28_3339.txt.gz) · [Maple](maple/7x28x28_rank3339_tensor.mpl.gz) |
| ⟨7,28,31⟩ | 3749 | 3694 |  | **3686** | Q | unequal blocks | [JSON](../schemes/7x28x31_m3686_Q.json.gz) · [TXT](../schemes/7x28x31_3686.txt.gz) · [Maple](maple/7x28x31_rank3686_tensor.mpl.gz) |
| ⟨7,28,32⟩ | 3836 | 3812 |  | **3764** | Q | unequal blocks | [JSON](../schemes/7x28x32_m3764_Q.json.gz) · [TXT](../schemes/7x28x32_3764.txt.gz) · [Maple](maple/7x28x32_rank3764_tensor.mpl.gz) |
| ⟨7,29,31⟩ | 3884 | 3840 |  | **3821** | Q | unequal blocks | [JSON](../schemes/7x29x31_m3821_Q.json.gz) · [TXT](../schemes/7x29x31_3821.txt.gz) · [Maple](maple/7x29x31_rank3821_tensor.mpl.gz) |
| ⟨7,30,31⟩ | 3996 | 3946 |  | **3945** | Q | unequal blocks | [JSON](../schemes/7x30x31_m3945_Q.json.gz) · [TXT](../schemes/7x30x31_3945.txt.gz) · [Maple](maple/7x30x31_rank3945_tensor.mpl.gz) |
| ⟨7,32,32⟩ | 4330 | 4330 |  | **4288** | Q | unequal blocks | [JSON](../schemes/7x32x32_m4288_Q.json.gz) · [TXT](../schemes/7x32x32_4288.txt.gz) · [Maple](maple/7x32x32_rank4288_tensor.mpl.gz) |

### Dimension 8

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨8,8,11⟩ | 474 | 474 |  | **471** | Q | folded | [JSON](../schemes/8x8x11_m471_Q.json.gz) · [TXT](../schemes/8x8x11_471.txt.gz) · [Maple](maple/8x8x11_rank471_tensor.mpl.gz) |
| ⟨8,8,13⟩ | 559 | 559 |  | **554** | Q | grouped blocks | [JSON](../schemes/8x8x13_m554_Q.json.gz) · [TXT](../schemes/8x8x13_554.txt.gz) · [Maple](maple/8x8x13_rank554_tensor.mpl.gz) |
| ⟨8,8,18⟩ | 728 | 728 | 711 | **711** | ZT | earlier release | [JSON](../schemes/8x8x18_m711_ZT.json) · [TXT](../schemes/8x8x18_711.txt) · [Maple](maple/8x8x18_rank711_tensor.mpl) |
| ⟨8,8,31⟩ | 1276 | 1275 |  | **1265** | Q | earlier sum | [JSON](../schemes/8x8x31_m1265_Q.json.gz) · [TXT](../schemes/8x8x31_1265.txt.gz) · [Maple](maple/8x8x31_rank1265_tensor.mpl.gz) |
| ⟨8,9,22⟩ | 1005 | 994 | 989 | **989** | Q | earlier release | [JSON](../schemes/8x9x22_m989_Q.json) · [TXT](../schemes/8x9x22_989.txt) · [Maple](maple/8x9x22_rank989_tensor.mpl) |
| ⟨8,9,23⟩ | 1052 | 1029 | 1020 | **1020** | Q | earlier release | [JSON](../schemes/8x9x23_m1020_Q.json) · [TXT](../schemes/8x9x23_1020.txt) · [Maple](maple/8x9x23_rank1020_tensor.mpl) |
| ⟨8,9,25⟩ | 1134 | 1134 | 1110 | **1110** | Q | earlier release | [JSON](../schemes/8x9x25_m1110_Q.json) · [TXT](../schemes/8x9x25_1110.txt) · [Maple](maple/8x9x25_rank1110_tensor.mpl) |
| ⟨8,9,27⟩ | 1224 | 1215 | [~~1200~~](../schemes/8x9x27_m1200_Q.json) | **1185** | Q | grouped blocks | [JSON](../schemes/8x9x27_m1185_Q.json.gz) · [TXT](../schemes/8x9x27_1185.txt.gz) · [Maple](maple/8x9x27_rank1185_tensor.mpl.gz) |
| ⟨8,9,29⟩ | 1320 | 1307 |  | **1293** | Q | earlier sum | [JSON](../schemes/8x9x29_m1293_Q.json.gz) · [TXT](../schemes/8x9x29_1293.txt.gz) · [Maple](maple/8x9x29_rank1293_tensor.mpl.gz) |
| ⟨8,10,22⟩ | 1120 | 1116 |  | **1114** | Q | grouped blocks | [JSON](../schemes/8x10x22_m1114_Q.json.gz) · [TXT](../schemes/8x10x22_1114.txt.gz) · [Maple](maple/8x10x22_rank1114_tensor.mpl.gz) |
| ⟨8,10,23⟩ | 1176 | 1168 | 1163 | **1163** | Q | earlier release | [JSON](../schemes/8x10x23_m1163_Q.json) · [TXT](../schemes/8x10x23_1163.txt) · [Maple](maple/8x10x23_rank1163_tensor.mpl) |
| ⟨8,10,26⟩ | 1332 | 1317 |  | **1312** | Q | subspace | [JSON](../schemes/8x10x26_m1312_Q.json.gz) · [TXT](../schemes/8x10x26_1312.txt.gz) · [Maple](maple/8x10x26_rank1312_tensor.mpl.gz) |
| ⟨8,10,27⟩ | 1371 | 1362 |  | **1344** | Q | subspace | [JSON](../schemes/8x10x27_m1344_Q.json.gz) · [TXT](../schemes/8x10x27_1344.txt.gz) · [Maple](maple/8x10x27_rank1344_tensor.mpl.gz) |
| ⟨8,10,29⟩ | 1478 | 1462 |  | **1458** | Q | subspace | [JSON](../schemes/8x10x29_m1458_Q.json.gz) · [TXT](../schemes/8x10x29_1458.txt.gz) · [Maple](maple/8x10x29_rank1458_tensor.mpl.gz) |
| ⟨8,11,19⟩ | 1085 | 1071 |  | **1057** | Q | grouped blocks | [JSON](../schemes/8x11x19_m1057_Q.json.gz) · [TXT](../schemes/8x11x19_1057.txt.gz) · [Maple](maple/8x11x19_rank1057_tensor.mpl.gz) |
| ⟨8,11,22⟩ | 1247 | 1224 |  | **1222** | Q | grouped blocks | [JSON](../schemes/8x11x22_m1222_Q.json.gz) · [TXT](../schemes/8x11x22_1222.txt.gz) · [Maple](maple/8x11x22_rank1222_tensor.mpl.gz) |
| ⟨8,11,27⟩ | 1476 | 1471 | 1464 | **1464** | Q | earlier release | [JSON](../schemes/8x11x27_m1464_Q.json) · [TXT](../schemes/8x11x27_1464.txt) · [Maple](maple/8x11x27_rank1464_tensor.mpl) |
| ⟨8,13,17⟩ | 1143 | 1142 | 1122 | **1122** | Q | earlier release | [JSON](../schemes/8x13x17_m1122_Q.json) · [TXT](../schemes/8x13x17_1122.txt) · [Maple](maple/8x13x17_rank1122_tensor.mpl) |
| ⟨8,13,18⟩ | 1195 | 1178 | 1158 | **1158** | Q | earlier release | [JSON](../schemes/8x13x18_m1158_Q.json) · [TXT](../schemes/8x13x18_1158.txt) · [Maple](maple/8x13x18_rank1158_tensor.mpl) |
| ⟨8,13,19⟩ | 1273 | 1269 | 1251 | **1251** | Q | earlier release | [JSON](../schemes/8x13x19_m1251_Q.json) · [TXT](../schemes/8x13x19_1251.txt) · [Maple](maple/8x13x19_rank1251_tensor.mpl) |
| ⟨8,13,20⟩ | 1330 | 1316 | 1307 | **1307** | Q | earlier release | [JSON](../schemes/8x13x20_m1307_Q.json) · [TXT](../schemes/8x13x20_1307.txt) · [Maple](maple/8x13x20_rank1307_tensor.mpl) |
| ⟨8,14,18⟩ | 1274 | 1258 | 1254 | **1254** | Q | earlier release | [JSON](../schemes/8x14x18_m1254_Q.json) · [TXT](../schemes/8x14x18_1254.txt) · [Maple](maple/8x14x18_rank1254_tensor.mpl) |
| ⟨8,14,23⟩ | 1626 | 1610 | 1603 | **1603** | Q | earlier release | [JSON](../schemes/8x14x23_m1603_Q.json) · [TXT](../schemes/8x14x23_1603.txt) · [Maple](maple/8x14x23_rank1603_tensor.mpl) |
| ⟨8,14,24⟩ | 1678 | 1653 | 1645 | **1645** | Z | earlier release | [JSON](../schemes/8x14x24_m1645_Z.json) · [TXT](../schemes/8x14x24_1645.txt) · [Maple](maple/8x14x24_rank1645_tensor.mpl) |
| ⟨8,14,28⟩ | 1946 | 1920 | 1916 | **1916** | Q | earlier release | [JSON](../schemes/8x14x28_m1916_Q.json) · [TXT](../schemes/8x14x28_1916.txt) · [Maple](maple/8x14x28_rank1916_tensor.mpl) |
| ⟨8,15,17⟩ | 1294 | 1284 | 1275 | **1275** | Q | earlier release | [JSON](../schemes/8x15x17_m1275_Q.json) · [TXT](../schemes/8x15x17_1275.txt) · [Maple](maple/8x15x17_rank1275_tensor.mpl) |
| ⟨8,15,19⟩ | 1434 | 1427 | 1422 | **1422** | Q | earlier release | [JSON](../schemes/8x15x19_m1422_Q.json) · [TXT](../schemes/8x15x19_1422.txt) · [Maple](maple/8x15x19_rank1422_tensor.mpl) |
| ⟨8,15,22⟩ | 1644 | 1623 | 1622 | **1622** | Z | earlier release | [JSON](../schemes/8x15x22_m1622_Z.json) · [TXT](../schemes/8x15x22_1622.txt) · [Maple](maple/8x15x22_rank1622_tensor.mpl) |
| ⟨8,15,23⟩ | 1713 | 1686 | 1683 | **1683** | Z | earlier release | [JSON](../schemes/8x15x23_m1683_Z.json) · [TXT](../schemes/8x15x23_1683.txt) · [Maple](maple/8x15x23_rank1683_tensor.mpl) |
| ⟨8,15,25⟩ | 1846 | 1818 | 1815 | **1815** | Z | earlier release | [JSON](../schemes/8x15x25_m1815_Z.json) · [TXT](../schemes/8x15x25_1815.txt) · [Maple](maple/8x15x25_rank1815_tensor.mpl) |
| ⟨8,16,17⟩ | 1358 | 1352 | [~~1346~~](../schemes/8x16x17_m1346_Q.json) | **1344** | Q | unequal blocks | [JSON](../schemes/8x16x17_m1344_Q.json.gz) · [TXT](../schemes/8x16x17_1344.txt.gz) · [Maple](maple/8x16x17_rank1344_tensor.mpl.gz) |
| ⟨8,16,23⟩ | 1823 | 1803 | 1802 | **1802** | Q | earlier release | [JSON](../schemes/8x16x23_m1802_Q.json) · [TXT](../schemes/8x16x23_1802.txt) · [Maple](maple/8x16x23_rank1802_tensor.mpl) |
| ⟨8,16,27⟩ | 2072 | 2072 | 2070 | **2070** | Q | earlier release | [JSON](../schemes/8x16x27_m2070_Q.json) · [TXT](../schemes/8x16x27_2070.txt) · [Maple](maple/8x16x27_rank2070_tensor.mpl) |
| ⟨8,16,29⟩ | 2260 | 2228 |  | **2221** | Q | grouped blocks | [JSON](../schemes/8x16x29_m2221_Q.json.gz) · [TXT](../schemes/8x16x29_2221.txt.gz) · [Maple](maple/8x16x29_rank2221_tensor.mpl.gz) |
| ⟨8,17,20⟩ | 1672 | 1666 | 1664 | **1664** | Z | earlier release | [JSON](../schemes/8x17x20_m1664_Z.json) · [TXT](../schemes/8x17x20_1664.txt) · [Maple](maple/8x17x20_rank1664_tensor.mpl) |
| ⟨8,17,21⟩ | 1769 | 1757 | 1740 | **1740** | Q | earlier release | [JSON](../schemes/8x17x21_m1740_Q.json) · [TXT](../schemes/8x17x21_1740.txt) · [Maple](maple/8x17x21_rank1740_tensor.mpl) |
| ⟨8,17,23⟩ | 1946 | 1923 | 1915 | **1915** | Q | earlier release | [JSON](../schemes/8x17x23_m1915_Q.json) · [TXT](../schemes/8x17x23_1915.txt) · [Maple](maple/8x17x23_rank1915_tensor.mpl) |
| ⟨8,17,27⟩ | 2277 | 2241 | 2226 | **2226** | Q | earlier release | [JSON](../schemes/8x17x27_m2226_Q.json) · [TXT](../schemes/8x17x27_2226.txt) · [Maple](maple/8x17x27_rank2226_tensor.mpl) |
| ⟨8,17,28⟩ | 2345 | 2311 | 2295 | **2295** | Q | earlier release | [JSON](../schemes/8x17x28_m2295_Q.json) · [TXT](../schemes/8x17x28_2295.txt) · [Maple](maple/8x17x28_rank2295_tensor.mpl) |
| ⟨8,18,22⟩ | 1925 | 1924 | 1911 | **1911** | Q | earlier release | [JSON](../schemes/8x18x22_m1911_Q.json) · [TXT](../schemes/8x18x22_1911.txt) · [Maple](maple/8x18x22_rank1911_tensor.mpl) |
| ⟨8,19,20⟩ | 1870 | 1850 | 1847 | **1847** | Z | earlier release | [JSON](../schemes/8x19x20_m1847_Z.json) · [TXT](../schemes/8x19x20_1847.txt) · [Maple](maple/8x19x20_rank1847_tensor.mpl) |
| ⟨8,19,32⟩ | 2958 | 2916 | 2915 | **2915** | Q | earlier release | [JSON](../schemes/8x19x32_m2915_Q.json) · [TXT](../schemes/8x19x32_2915.txt) · [Maple](maple/8x19x32_rank2915_tensor.mpl) |
| ⟨8,20,25⟩ | 2414 | 2386 |  | **2384** | Q | unequal blocks | [JSON](../schemes/8x20x25_m2384_Q.json.gz) · [TXT](../schemes/8x20x25_2384.txt.gz) · [Maple](maple/8x20x25_rank2384_tensor.mpl.gz) |
| ⟨8,20,29⟩ | 2800 | 2770 |  | **2768** | Q | unequal blocks | [JSON](../schemes/8x20x29_m2768_Q.json.gz) · [TXT](../schemes/8x20x29_2768.txt.gz) · [Maple](maple/8x20x29_rank2768_tensor.mpl.gz) |
| ⟨8,21,21⟩ | 2156 | 2142 | 2130 | **2130** | Q | earlier release | [JSON](../schemes/8x21x21_m2130_Q.json) · [TXT](../schemes/8x21x21_2130.txt) · [Maple](maple/8x21x21_rank2130_tensor.mpl) |
| ⟨8,21,28⟩ | 2823 | 2793 | 2790 | **2790** | Z | earlier release | [JSON](../schemes/8x21x28_m2790_Z.json) · [TXT](../schemes/8x21x28_2790.txt) · [Maple](maple/8x21x28_rank2790_tensor.mpl) |
| ⟨8,21,32⟩ | 3210 | 3179 | 3165 | **3165** | Q | earlier release | [JSON](../schemes/8x21x32_m3165_Q.json) · [TXT](../schemes/8x21x32_3165.txt) · [Maple](maple/8x21x32_rank3165_tensor.mpl) |
| ⟨8,22,22⟩ | 2352 | 2355 |  | **2345** | Z | unequal blocks | [JSON](../schemes/8x22x22_m2345_Z.json.gz) · [TXT](../schemes/8x22x22_2345.txt.gz) · [Maple](maple/8x22x22_rank2345_tensor.mpl.gz) |
| ⟨8,23,28⟩ | 3086 | 3058 |  | **3050** | Q | unequal blocks | [JSON](../schemes/8x23x28_m3050_Q.json.gz) · [TXT](../schemes/8x23x28_3050.txt.gz) · [Maple](maple/8x23x28_rank3050_tensor.mpl.gz) |
| ⟨8,24,25⟩ | 2852 | 2844 |  | **2832** | Q | unequal blocks | [JSON](../schemes/8x24x25_m2832_Q.json.gz) · [TXT](../schemes/8x24x25_2832.txt.gz) · [Maple](maple/8x24x25_rank2832_tensor.mpl.gz) |
| ⟨8,24,27⟩ | 3074 | 3057 | 3045 | **3045** | Q | earlier release | [JSON](../schemes/8x24x27_m3045_Q.json) · [TXT](../schemes/8x24x27_3045.txt) · [Maple](maple/8x24x27_rank3045_tensor.mpl) |
| ⟨8,25,26⟩ | 3107 | 3106 |  | **3094** | Q | unequal blocks | [JSON](../schemes/8x25x26_m3094_Q.json.gz) · [TXT](../schemes/8x25x26_3094.txt.gz) · [Maple](maple/8x25x26_rank3094_tensor.mpl.gz) |
| ⟨8,25,27⟩ | 3204 | 3204 | 3201 | **3201** | Q | earlier release | [JSON](../schemes/8x25x27_m3201_Q.json) · [TXT](../schemes/8x25x27_3201.txt) · [Maple](maple/8x25x27_rank3201_tensor.mpl) |
| ⟨8,25,28⟩ | 3319 | 3302 |  | **3280** | Q | unequal blocks | [JSON](../schemes/8x25x28_m3280_Q.json.gz) · [TXT](../schemes/8x25x28_3280.txt.gz) · [Maple](maple/8x25x28_rank3280_tensor.mpl.gz) |
| ⟨8,25,31⟩ | 3666 | 3642 |  | **3635** | Q | unequal blocks | [JSON](../schemes/8x25x31_m3635_Q.json.gz) · [TXT](../schemes/8x25x31_3635.txt.gz) · [Maple](maple/8x25x31_rank3635_tensor.mpl.gz) |
| ⟨8,25,32⟩ | 3764 | 3754 |  | **3728** | Q | unequal blocks | [JSON](../schemes/8x25x32_m3728_Q.json.gz) · [TXT](../schemes/8x25x32_3728.txt.gz) · [Maple](maple/8x25x32_rank3728_tensor.mpl.gz) |
| ⟨8,26,31⟩ | 3799 | 3798 |  | **3752** | Q | unequal blocks | [JSON](../schemes/8x26x31_m3752_Q.json.gz) · [TXT](../schemes/8x26x31_3752.txt.gz) · [Maple](maple/8x26x31_rank3752_tensor.mpl.gz) |
| ⟨8,27,31⟩ | 3900 | 3895 |  | **3880** | Q | unequal blocks | [JSON](../schemes/8x27x31_m3880_Q.json.gz) · [TXT](../schemes/8x27x31_3880.txt.gz) · [Maple](maple/8x27x31_rank3880_tensor.mpl.gz) |
| ⟨8,27,32⟩ | 4025 | 3988 |  | **3968** | Q | unequal blocks | [JSON](../schemes/8x27x32_m3968_Q.json.gz) · [TXT](../schemes/8x27x32_3968.txt.gz) · [Maple](maple/8x27x32_rank3968_tensor.mpl.gz) |
| ⟨8,28,29⟩ | 3803 | 3788 |  | **3760** | Q | unequal blocks | [JSON](../schemes/8x28x29_m3760_Q.json.gz) · [TXT](../schemes/8x28x29_3760.txt.gz) · [Maple](maple/8x28x29_rank3760_tensor.mpl.gz) |
| ⟨8,29,29⟩ | 3945 | 3891 |  | **3889** | Q | unequal blocks | [JSON](../schemes/8x29x29_m3889_Q.json.gz) · [TXT](../schemes/8x29x29_3889.txt.gz) · [Maple](maple/8x29x29_rank3889_tensor.mpl.gz) |
| ⟨8,29,30⟩ | 4055 | 3985 |  | **3981** | Q | unequal blocks | [JSON](../schemes/8x29x30_m3981_Q.json.gz) · [TXT](../schemes/8x29x30_3981.txt.gz) · [Maple](maple/8x29x30_rank3981_tensor.mpl.gz) |
| ⟨8,30,31⟩ | 4316 | 4217 |  | **4214** | Z | unequal blocks | [JSON](../schemes/8x30x31_m4214_Z.json.gz) · [TXT](../schemes/8x30x31_4214.txt.gz) · [Maple](maple/8x30x31_rank4214_tensor.mpl.gz) |
| ⟨8,31,31⟩ | 4454 | 4386 |  | **4374** | Q | unequal blocks | [JSON](../schemes/8x31x31_m4374_Q.json.gz) · [TXT](../schemes/8x31x31_4374.txt.gz) · [Maple](maple/8x31x31_rank4374_tensor.mpl.gz) |

### Dimension 9

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨9,9,20⟩ | 1028 | 1002 | 980 | **980** | ZT | earlier release | [JSON](../schemes/9x9x20_m980_ZT.json) · [TXT](../schemes/9x9x20_980.txt) · [Maple](maple/9x9x20_rank980_tensor.mpl) |
| ⟨9,10,16⟩ | 916 | 916 |  | **914** | Q | grouped blocks | [JSON](../schemes/9x10x16_m914_Q.json.gz) · [TXT](../schemes/9x10x16_914.txt.gz) · [Maple](maple/9x10x16_rank914_tensor.mpl.gz) |
| ⟨9,10,21⟩ | 1184 | 1181 | [~~1178~~](../schemes/9x10x21_m1178_ZT.json) | **1170** | ZT | elimination | [JSON](../schemes/9x10x21_m1170_ZT.json.gz) · [TXT](../schemes/9x10x21_1170.txt.gz) · [Maple](maple/9x10x21_rank1170_tensor.mpl.gz) |
| ⟨9,10,27⟩ | 1523 | 1507 |  | **1467** | Q | grouped blocks | [JSON](../schemes/9x10x27_m1467_Q.json.gz) · [TXT](../schemes/9x10x27_1467.txt.gz) · [Maple](maple/9x10x27_rank1467_tensor.mpl.gz) |
| ⟨9,10,29⟩ | 1650 | 1611 |  | **1601** | Q | earlier sum | [JSON](../schemes/9x10x29_m1601_Q.json.gz) · [TXT](../schemes/9x10x29_1601.txt.gz) · [Maple](maple/9x10x29_rank1601_tensor.mpl.gz) |
| ⟨9,11,16⟩ | 987 | 987 |  | **981** | Q | grouped blocks | [JSON](../schemes/9x11x16_m981_Q.json.gz) · [TXT](../schemes/9x11x16_981.txt.gz) · [Maple](maple/9x11x16_rank981_tensor.mpl.gz) |
| ⟨9,11,22⟩ | 1374 | 1358 |  | **1335** | Q | grouped blocks | [JSON](../schemes/9x11x22_m1335_Q.json.gz) · [TXT](../schemes/9x11x22_1335.txt.gz) · [Maple](maple/9x11x22_rank1335_tensor.mpl.gz) |
| ⟨9,11,27⟩ | 1672 | 1646 | [~~1621~~](../schemes/9x11x27_m1621_Q.json) | **1616** | Q | grouped blocks | [JSON](../schemes/9x11x27_m1616_Q.json.gz) · [TXT](../schemes/9x11x27_1616.txt.gz) · [Maple](maple/9x11x27_rank1616_tensor.mpl.gz) |
| ⟨9,13,27⟩ | 1949 | 1911 |  | **1908** | Z | grouped blocks | [JSON](../schemes/9x13x27_m1908_Z.json.gz) · [TXT](../schemes/9x13x27_1908.txt.gz) · [Maple](maple/9x13x27_rank1908_tensor.mpl.gz) |
| ⟨9,15,23⟩ | 1865 | 1844 |  | **1840** | Q | grouped blocks | [JSON](../schemes/9x15x23_m1840_Q.json.gz) · [TXT](../schemes/9x15x23_1840.txt.gz) · [Maple](maple/9x15x23_rank1840_tensor.mpl.gz) |
| ⟨9,19,27⟩ | 2747 | 2676 |  | **2673** | Q | unequal blocks | [JSON](../schemes/9x19x27_m2673_Q.json.gz) · [TXT](../schemes/9x19x27_2673.txt.gz) · [Maple](maple/9x19x27_rank2673_tensor.mpl.gz) |
| ⟨9,21,28⟩ | 3045 | 3017 |  | **3006** | Q | grouped blocks | [JSON](../schemes/9x21x28_m3006_Q.json.gz) · [TXT](../schemes/9x21x28_3006.txt.gz) · [Maple](maple/9x21x28_rank3006_tensor.mpl.gz) |
| ⟨9,21,29⟩ | 3139 | 3108 |  | **3093** | Q | grouped blocks | [JSON](../schemes/9x21x29_m3093_Q.json.gz) · [TXT](../schemes/9x21x29_3093.txt.gz) · [Maple](maple/9x21x29_rank3093_tensor.mpl.gz) |
| ⟨9,22,24⟩ | 2736 | 2706 |  | **2688** | Q | unequal blocks | [JSON](../schemes/9x22x24_m2688_Q.json.gz) · [TXT](../schemes/9x22x24_2688.txt.gz) · [Maple](maple/9x22x24_rank2688_tensor.mpl.gz) |
| ⟨9,23,26⟩ | 3147 | 3114 |  | **3107** | Q | grouped blocks | [JSON](../schemes/9x23x26_m3107_Q.json.gz) · [TXT](../schemes/9x23x26_3107.txt.gz) · [Maple](maple/9x23x26_rank3107_tensor.mpl.gz) |
| ⟨9,23,27⟩ | 3280 | 3231 | [~~3172~~](../schemes/9x23x27_m3172_Q.json) | **3168** | Q | grouped blocks | [JSON](../schemes/9x23x27_m3168_Q.json.gz) · [TXT](../schemes/9x23x27_3168.txt.gz) · [Maple](maple/9x23x27_rank3168_tensor.mpl.gz) |
| ⟨9,24,25⟩ | 3120 | 3073 | 3068 | **3068** | Q | earlier release | [JSON](../schemes/9x24x25_m3068_Q.json) · [TXT](../schemes/9x24x25_3068.txt) · [Maple](maple/9x24x25_rank3068_tensor.mpl) |
| ⟨9,24,26⟩ | 3236 | 3204 | 3140 | **3140** | Q | earlier release | [JSON](../schemes/9x24x26_m3140_Q.json) · [TXT](../schemes/9x24x26_3140.txt) · [Maple](maple/9x24x26_rank3140_tensor.mpl) |
| ⟨9,24,27⟩ | 3320 | 3318 | 3200 | **3200** | Q | earlier release | [JSON](../schemes/9x24x27_m3200_Q.json) · [TXT](../schemes/9x24x27_3200.txt) · [Maple](maple/9x24x27_rank3200_tensor.mpl) |
| ⟨9,24,28⟩ | 3402 | 3402 |  | **3368** | Q | unequal blocks | [JSON](../schemes/9x24x28_m3368_Q.json.gz) · [TXT](../schemes/9x24x28_3368.txt.gz) · [Maple](maple/9x24x28_rank3368_tensor.mpl.gz) |
| ⟨9,24,29⟩ | 3576 | 3548 | 3520 | **3520** | Q | earlier release | [JSON](../schemes/9x24x29_m3520_Q.json) · [TXT](../schemes/9x24x29_3520.txt) · [Maple](maple/9x24x29_rank3520_tensor.mpl) |
| ⟨9,25,26⟩ | 3449 | 3387 | [~~3374~~](../schemes/9x25x26_m3374_Q.json) | **3355** | Q | unequal blocks | [JSON](../schemes/9x25x26_m3355_Q.json.gz) · [TXT](../schemes/9x25x26_3355.txt.gz) · [Maple](maple/9x25x26_rank3355_tensor.mpl.gz) |
| ⟨9,25,27⟩ | 3563 | 3491 | [~~3443~~](../schemes/9x25x27_m3443_Q.json) | **3398** | Q | unequal blocks | [JSON](../schemes/9x25x27_m3398_Q.json.gz) · [TXT](../schemes/9x25x27_3398.txt.gz) · [Maple](maple/9x25x27_rank3398_tensor.mpl.gz) |
| ⟨9,25,29⟩ | 3837 | 3749 |  | **3732** | Q | earlier sum | [JSON](../schemes/9x25x29_m3732_Q.json.gz) · [TXT](../schemes/9x25x29_3732.txt.gz) · [Maple](maple/9x25x29_rank3732_tensor.mpl.gz) |
| ⟨9,26,26⟩ | 3581 | 3522 | 3487 | **3487** | Q | earlier release | [JSON](../schemes/9x26x26_m3487_Q.json) · [TXT](../schemes/9x26x26_3487.txt) · [Maple](maple/9x26x26_rank3487_tensor.mpl) |
| ⟨9,26,27⟩ | 3683 | 3643 | 3560 | **3560** | Q | earlier release | [JSON](../schemes/9x26x27_m3560_Q.json) · [TXT](../schemes/9x26x27_3560.txt) · [Maple](maple/9x26x27_rank3560_tensor.mpl) |
| ⟨9,26,32⟩ | 4348 | 4299 | 4298 | **4298** | Q | earlier release | [JSON](../schemes/9x26x32_m4298_Q.json) · [TXT](../schemes/9x26x32_4298.txt) · [Maple](maple/9x26x32_rank4298_tensor.mpl) |
| ⟨9,27,27⟩ | 3861 | 3776 | 3736 | **3736** | Q | earlier release | [JSON](../schemes/9x27x27_m3736_Q.json) · [TXT](../schemes/9x27x27_3736.txt) · [Maple](maple/9x27x27_rank3736_tensor.mpl) |
| ⟨9,27,29⟩ | 4053 | 4020 | [~~4018~~](../schemes/9x27x29_m4018_Q.json) | **4004** | Q | grouped blocks | [JSON](../schemes/9x27x29_m4004_Q.json.gz) · [TXT](../schemes/9x27x29_4004.txt.gz) · [Maple](maple/9x27x29_rank4004_tensor.mpl.gz) |
| ⟨9,27,31⟩ | 4323 | 4260 |  | **4242** | Q | unequal blocks | [JSON](../schemes/9x27x31_m4242_Q.json.gz) · [TXT](../schemes/9x27x31_4242.txt.gz) · [Maple](maple/9x27x31_rank4242_tensor.mpl.gz) |
| ⟨9,27,32⟩ | 4443 | 4420 | [~~4400~~](../schemes/9x27x32_m4400_Q.json) | **4385** | Q | earlier sum | [JSON](../schemes/9x27x32_m4385_Q.json.gz) · [TXT](../schemes/9x27x32_4385.txt.gz) · [Maple](maple/9x27x32_rank4385_tensor.mpl.gz) |

### Dimension 10

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨10,10,20⟩ | 1246 | 1246 | 1220 | **1220** | Q | earlier release | [JSON](../schemes/10x10x20_m1220_Q.json) · [TXT](../schemes/10x10x20_1220.txt) · [Maple](maple/10x10x20_rank1220_tensor.mpl) |
| ⟨10,10,22⟩ | 1365 | 1349 | 1309 | **1309** | ZT | earlier release | [JSON](../schemes/10x10x22_m1309_ZT.json) · [TXT](../schemes/10x10x22_1309.txt) · [Maple](maple/10x10x22_rank1309_tensor.mpl) |
| ⟨10,11,12⟩ | 844 | 844 |  | **842** | Q | grouped blocks | [JSON](../schemes/10x11x12_m842_Q.json.gz) · [TXT](../schemes/10x11x12_842.txt.gz) · [Maple](maple/10x11x12_rank842_tensor.mpl.gz) |
| ⟨10,11,19⟩ | 1335 | 1324 |  | **1313** | Q | grouped blocks | [JSON](../schemes/10x11x19_m1313_Q.json.gz) · [TXT](../schemes/10x11x19_1313.txt.gz) · [Maple](maple/10x11x19_rank1313_tensor.mpl.gz) |
| ⟨10,11,23⟩ | 1575 | 1566 | [~~1549~~](../schemes/10x11x23_m1549_ZT.json) | **1540** | ZT | elimination | [JSON](../schemes/10x11x23_m1540_ZT.json.gz) · [TXT](../schemes/10x11x23_1540.txt.gz) · [Maple](maple/10x11x23_rank1540_tensor.mpl.gz) |
| ⟨10,11,24⟩ | 1612 | 1612 |  | **1601** | Q | grouped blocks | [JSON](../schemes/10x11x24_m1601_Q.json.gz) · [TXT](../schemes/10x11x24_1601.txt.gz) · [Maple](maple/10x11x24_rank1601_tensor.mpl.gz) |
| ⟨10,11,25⟩ | 1714 | 1698 |  | **1694** | Q | unequal blocks | [JSON](../schemes/10x11x25_m1694_Q.json.gz) · [TXT](../schemes/10x11x25_1694.txt.gz) · [Maple](maple/10x11x25_rank1694_tensor.mpl.gz) |
| ⟨10,11,28⟩ | 1919 | 1896 |  | **1892** | Q | grouped blocks | [JSON](../schemes/10x11x28_m1892_Q.json.gz) · [TXT](../schemes/10x11x28_1892.txt.gz) · [Maple](maple/10x11x28_rank1892_tensor.mpl.gz) |
| ⟨10,12,22⟩ | 1644 | 1622 |  | **1615** | Q | grouped blocks | [JSON](../schemes/10x12x22_m1615_Q.json.gz) · [TXT](../schemes/10x12x22_1615.txt.gz) · [Maple](maple/10x12x22_rank1615_tensor.mpl.gz) |
| ⟨10,13,20⟩ | 1636 | 1635 |  | **1628** | Z | grouped blocks | [JSON](../schemes/10x13x20_m1628_Z.json.gz) · [TXT](../schemes/10x13x20_1628.txt.gz) · [Maple](maple/10x13x20_rank1628_tensor.mpl.gz) |
| ⟨10,16,16⟩ | 1560 | 1560 |  | **1558** | Q | grouped blocks | [JSON](../schemes/10x16x16_m1558_Q.json.gz) · [TXT](../schemes/10x16x16_1558.txt.gz) · [Maple](maple/10x16x16_rank1558_tensor.mpl.gz) |
| ⟨10,16,24⟩ | 2316 | 2288 |  | **2280** | Q | grouped blocks | [JSON](../schemes/10x16x24_m2280_Q.json.gz) · [TXT](../schemes/10x16x24_2280.txt.gz) · [Maple](maple/10x16x24_rank2280_tensor.mpl.gz) |
| ⟨10,18,27⟩ | 2888 | 2865 |  | **2862** | Q | grouped blocks | [JSON](../schemes/10x18x27_m2862_Q.json.gz) · [TXT](../schemes/10x18x27_2862.txt.gz) · [Maple](maple/10x18x27_rank2862_tensor.mpl.gz) |
| ⟨10,19,24⟩ | 2723 | 2682 |  | **2680** | Q | unequal blocks | [JSON](../schemes/10x19x24_m2680_Q.json.gz) · [TXT](../schemes/10x19x24_2680.txt.gz) · [Maple](maple/10x19x24_rank2680_tensor.mpl.gz) |
| ⟨10,31,31⟩ | 5592 | 5558 |  | **5547** | Q | unequal blocks | [JSON](../schemes/10x31x31_m5547_Q.json.gz) · [TXT](../schemes/10x31x31_5547.txt.gz) · [Maple](maple/10x31x31_rank5547_tensor.mpl.gz) |

### Dimension 11

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨11,11,16⟩ | 1224 | 1224 |  | **1211** | Q | grouped blocks | [JSON](../schemes/11x11x16_m1211_Q.json.gz) · [TXT](../schemes/11x11x16_1211.txt.gz) · [Maple](maple/11x11x16_rank1211_tensor.mpl.gz) |
| ⟨11,11,17⟩ | 1313 | 1304 |  | **1299** | Q | grouped blocks | [JSON](../schemes/11x11x17_m1299_Q.json.gz) · [TXT](../schemes/11x11x17_1299.txt.gz) · [Maple](maple/11x11x17_rank1299_tensor.mpl.gz) |
| ⟨11,11,18⟩ | 1383 | 1350 |  | **1341** | Q | grouped blocks | [JSON](../schemes/11x11x18_m1341_Q.json.gz) · [TXT](../schemes/11x11x18_1341.txt.gz) · [Maple](maple/11x11x18_rank1341_tensor.mpl.gz) |
| ⟨11,11,23⟩ | 1708 | 1707 | [~~1700~~](../schemes/11x11x23_m1700_ZT.json) | **1683** | ZT | elimination | [JSON](../schemes/11x11x23_m1683_ZT.json.gz) · [TXT](../schemes/11x11x23_1683.txt.gz) · [Maple](maple/11x11x23_rank1683_tensor.mpl.gz) |
| ⟨11,11,24⟩ | 1748 | 1740 | 1704 | **1704** | ZT | earlier release | [JSON](../schemes/11x11x24_m1704_ZT.json) · [TXT](../schemes/11x11x24_1704.txt) · [Maple](maple/11x11x24_rank1704_tensor.mpl) |
| ⟨11,12,17⟩ | 1369 | 1369 |  | **1360** | Q | grouped blocks | [JSON](../schemes/11x12x17_m1360_Q.json.gz) · [TXT](../schemes/11x12x17_1360.txt.gz) · [Maple](maple/11x12x17_rank1360_tensor.mpl.gz) |
| ⟨11,12,19⟩ | 1562 | 1526 |  | **1513** | Q | grouped blocks | [JSON](../schemes/11x12x19_m1513_Q.json.gz) · [TXT](../schemes/11x12x19_1513.txt.gz) · [Maple](maple/11x12x19_rank1513_tensor.mpl.gz) |
| ⟨11,13,14⟩ | 1268 | 1268 |  | **1264** | Q | grouped blocks | [JSON](../schemes/11x13x14_m1264_Q.json.gz) · [TXT](../schemes/11x13x14_1264.txt.gz) · [Maple](maple/11x13x14_rank1264_tensor.mpl.gz) |
| ⟨11,13,16⟩ | 1444 | 1444 |  | **1416** | Q | grouped blocks | [JSON](../schemes/11x13x16_m1416_Q.json.gz) · [TXT](../schemes/11x13x16_1416.txt.gz) · [Maple](maple/11x13x16_rank1416_tensor.mpl.gz) |
| ⟨11,13,20⟩ | 1795 | 1774 |  | **1769** | Z | grouped blocks | [JSON](../schemes/11x13x20_m1769_Z.json.gz) · [TXT](../schemes/11x13x20_1769.txt.gz) · [Maple](maple/11x13x20_rank1769_tensor.mpl.gz) |
| ⟨11,13,28⟩ | 2465 | 2440 |  | **2422** | Q | grouped blocks | [JSON](../schemes/11x13x28_m2422_Q.json.gz) · [TXT](../schemes/11x13x28_2422.txt.gz) · [Maple](maple/11x13x28_rank2422_tensor.mpl.gz) |
| ⟨11,13,32⟩ | 2811 | 2753 |  | **2750** | Q | grouped blocks | [JSON](../schemes/11x13x32_m2750_Q.json.gz) · [TXT](../schemes/11x13x32_2750.txt.gz) · [Maple](maple/11x13x32_rank2750_tensor.mpl.gz) |
| ⟨11,14,17⟩ | 1648 | 1644 |  | **1627** | Q | grouped blocks | [JSON](../schemes/11x14x17_m1627_Q.json.gz) · [TXT](../schemes/11x14x17_1627.txt.gz) · [Maple](maple/11x14x17_rank1627_tensor.mpl.gz) |
| ⟨11,14,18⟩ | 1735 | 1697 |  | **1682** | Q | grouped blocks | [JSON](../schemes/11x14x18_m1682_Q.json.gz) · [TXT](../schemes/11x14x18_1682.txt.gz) · [Maple](maple/11x14x18_rank1682_tensor.mpl.gz) |
| ⟨11,14,21⟩ | 2008 | 1995 |  | **1992** | Q | grouped blocks | [JSON](../schemes/11x14x21_m1992_Q.json.gz) · [TXT](../schemes/11x14x21_1992.txt.gz) · [Maple](maple/11x14x21_rank1992_tensor.mpl.gz) |
| ⟨11,14,27⟩ | 2559 | 2536 |  | **2493** | Q | grouped blocks | [JSON](../schemes/11x14x27_m2493_Q.json.gz) · [TXT](../schemes/11x14x27_2493.txt.gz) · [Maple](maple/11x14x27_rank2493_tensor.mpl.gz) |
| ⟨11,14,28⟩ | 2625 | 2604 |  | **2597** | Q | grouped blocks | [JSON](../schemes/11x14x28_m2597_Q.json.gz) · [TXT](../schemes/11x14x28_2597.txt.gz) · [Maple](maple/11x14x28_rank2597_tensor.mpl.gz) |
| ⟨11,14,32⟩ | 3022 | 2954 |  | **2950** | ZT | folded | [JSON](../schemes/11x14x32_m2950_ZT.json.gz) · [TXT](../schemes/11x14x32_2950.txt.gz) · [Maple](maple/11x14x32_rank2950_tensor.mpl.gz) |
| ⟨11,15,27⟩ | 2703 | 2646 |  | **2640** | Q | grouped blocks | [JSON](../schemes/11x15x27_m2640_Q.json.gz) · [TXT](../schemes/11x15x27_2640.txt.gz) · [Maple](maple/11x15x27_rank2640_tensor.mpl.gz) |
| ⟨11,16,16⟩ | 1724 | 1714 |  | **1698** | Q | grouped blocks | [JSON](../schemes/11x16x16_m1698_Q.json.gz) · [TXT](../schemes/11x16x16_1698.txt.gz) · [Maple](maple/11x16x16_rank1698_tensor.mpl.gz) |
| ⟨11,16,17⟩ | 1868 | 1811 |  | **1810** | Q | grouped blocks | [JSON](../schemes/11x16x17_m1810_Q.json.gz) · [TXT](../schemes/11x16x17_1810.txt.gz) · [Maple](maple/11x16x17_rank1810_tensor.mpl.gz) |
| ⟨11,16,19⟩ | 2074 | 2019 |  | **2013** | Q | grouped blocks | [JSON](../schemes/11x16x19_m2013_Q.json.gz) · [TXT](../schemes/11x16x19_2013.txt.gz) · [Maple](maple/11x16x19_rank2013_tensor.mpl.gz) |
| ⟨11,16,20⟩ | 2160 | 2136 |  | **2123** | Q | grouped blocks | [JSON](../schemes/11x16x20_m2123_Q.json.gz) · [TXT](../schemes/11x16x20_2123.txt.gz) · [Maple](maple/11x16x20_rank2123_tensor.mpl.gz) |
| ⟨11,16,25⟩ | 2641 | 2612 |  | **2601** | Q | grouped blocks | [JSON](../schemes/11x16x25_m2601_Q.json.gz) · [TXT](../schemes/11x16x25_2601.txt.gz) · [Maple](maple/11x16x25_rank2601_tensor.mpl.gz) |
| ⟨11,16,26⟩ | 2735 | 2721 |  | **2681** | Q | grouped blocks | [JSON](../schemes/11x16x26_m2681_Q.json.gz) · [TXT](../schemes/11x16x26_2681.txt.gz) · [Maple](maple/11x16x26_rank2681_tensor.mpl.gz) |
| ⟨11,16,29⟩ | 3067 | 3004 |  | **2975** | Q | grouped blocks | [JSON](../schemes/11x16x29_m2975_Q.json.gz) · [TXT](../schemes/11x16x29_2975.txt.gz) · [Maple](maple/11x16x29_rank2975_tensor.mpl.gz) |
| ⟨11,17,27⟩ | 3052 | 3027 |  | **3021** | Q | grouped blocks | [JSON](../schemes/11x17x27_m3021_Q.json.gz) · [TXT](../schemes/11x17x27_3021.txt.gz) · [Maple](maple/11x17x27_rank3021_tensor.mpl.gz) |
| ⟨11,17,28⟩ | 3135 | 3107 |  | **3105** | Q | grouped blocks | [JSON](../schemes/11x17x28_m3105_Q.json.gz) · [TXT](../schemes/11x17x28_3105.txt.gz) · [Maple](maple/11x17x28_rank3105_tensor.mpl.gz) |
| ⟨11,18,27⟩ | 3183 | 3136 | [~~3130~~](../schemes/11x18x27_m3130_Q.json) | **3120** | Q | grouped blocks | [JSON](../schemes/11x18x27_m3120_Q.json.gz) · [TXT](../schemes/11x18x27_3120.txt.gz) · [Maple](maple/11x18x27_rank3120_tensor.mpl.gz) |
| ⟨11,20,22⟩ | 2932 | 2889 |  | **2879** | Q | grouped blocks | [JSON](../schemes/11x20x22_m2879_Q.json.gz) · [TXT](../schemes/11x20x22_2879.txt.gz) · [Maple](maple/11x20x22_rank2879_tensor.mpl.gz) |
| ⟨11,20,23⟩ | 3039 | 3011 |  | **3004** | Q | grouped blocks | [JSON](../schemes/11x20x23_m3004_Q.json.gz) · [TXT](../schemes/11x20x23_3004.txt.gz) · [Maple](maple/11x20x23_rank3004_tensor.mpl.gz) |
| ⟨11,20,26⟩ | 3424 | 3395 |  | **3387** | Z | grouped blocks | [JSON](../schemes/11x20x26_m3387_Z.json.gz) · [TXT](../schemes/11x20x26_3387.txt.gz) · [Maple](maple/11x20x26_rank3387_tensor.mpl.gz) |
| ⟨11,20,28⟩ | 3655 | 3609 |  | **3592** | Q | grouped blocks | [JSON](../schemes/11x20x28_m3592_Q.json.gz) · [TXT](../schemes/11x20x28_3592.txt.gz) · [Maple](maple/11x20x28_rank3592_tensor.mpl.gz) |
| ⟨11,29,32⟩ | 5953 | 5874 |  | **5868** | Q | grouped blocks | [JSON](../schemes/11x29x32_m5868_Q.json.gz) · [TXT](../schemes/11x29x32_5868.txt.gz) · [Maple](maple/11x29x32_rank5868_tensor.mpl.gz) |
| ⟨11,32,32⟩ | 6492 | 6474 |  | **6443** | Q | grouped blocks | [JSON](../schemes/11x32x32_m6443_Q.json.gz) · [TXT](../schemes/11x32x32_6443.txt.gz) · [Maple](maple/11x32x32_rank6443_tensor.mpl.gz) |

### Dimension 12

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨12,12,22⟩ | 1861 | 1854 |  | **1843** | Q | unequal blocks | [JSON](../schemes/12x12x22_m1843_Q.json.gz) · [TXT](../schemes/12x12x22_1843.txt.gz) · [Maple](maple/12x12x22_rank1843_tensor.mpl.gz) |
| ⟨12,12,29⟩ | 2404 | 2401 |  | **2400** | Q | grouped blocks | [JSON](../schemes/12x12x29_m2400_Q.json.gz) · [TXT](../schemes/12x12x29_2400.txt.gz) · [Maple](maple/12x12x29_rank2400_tensor.mpl.gz) |
| ⟨12,12,31⟩ | 2580 | 2548 |  | **2539** | Q | unequal blocks | [JSON](../schemes/12x12x31_m2539_Q.json.gz) · [TXT](../schemes/12x12x31_2539.txt.gz) · [Maple](maple/12x12x31_rank2539_tensor.mpl.gz) |
| ⟨12,13,22⟩ | 2065 | 2065 |  | **2047** | Q | unequal blocks | [JSON](../schemes/12x13x22_m2047_Q.json.gz) · [TXT](../schemes/12x13x22_2047.txt.gz) · [Maple](maple/12x13x22_rank2047_tensor.mpl.gz) |
| ⟨12,13,23⟩ | 2136 | 2112 |  | **2104** | Q | unequal blocks | [JSON](../schemes/12x13x23_m2104_Q.json.gz) · [TXT](../schemes/12x13x23_2104.txt.gz) · [Maple](maple/12x13x23_rank2104_tensor.mpl.gz) |
| ⟨12,13,24⟩ | 2184 | 2154 |  | **2144** | Q | unequal blocks | [JSON](../schemes/12x13x24_m2144_Q.json.gz) · [TXT](../schemes/12x13x24_2144.txt.gz) · [Maple](maple/12x13x24_rank2144_tensor.mpl.gz) |
| ⟨12,13,26⟩ | 2412 | 2387 |  | **2372** | Q | earlier sum | [JSON](../schemes/12x13x26_m2372_Q.json.gz) · [TXT](../schemes/12x13x26_2372.txt.gz) · [Maple](maple/12x13x26_rank2372_tensor.mpl.gz) |
| ⟨12,13,28⟩ | 2604 | 2571 |  | **2566** | Q | earlier sum | [JSON](../schemes/12x13x28_m2566_Q.json.gz) · [TXT](../schemes/12x13x28_2566.txt.gz) · [Maple](maple/12x13x28_rank2566_tensor.mpl.gz) |
| ⟨12,13,32⟩ | 2965 | 2926 |  | **2925** | Q | earlier sum | [JSON](../schemes/12x13x32_m2925_Q.json.gz) · [TXT](../schemes/12x13x32_2925.txt.gz) · [Maple](maple/12x13x32_rank2925_tensor.mpl.gz) |
| ⟨12,14,28⟩ | 2772 | 2760 |  | **2751** | Q | unequal blocks | [JSON](../schemes/12x14x28_m2751_Q.json.gz) · [TXT](../schemes/12x14x28_2751.txt.gz) · [Maple](maple/12x14x28_rank2751_tensor.mpl.gz) |
| ⟨12,16,17⟩ | 1971 | 1957 |  | **1941** | Q | grouped blocks | [JSON](../schemes/12x16x17_m1941_Q.json.gz) · [TXT](../schemes/12x16x17_1941.txt.gz) · [Maple](maple/12x16x17_rank1941_tensor.mpl.gz) |
| ⟨12,16,25⟩ | 2784 | 2748 |  | **2736** | Q | unequal blocks | [JSON](../schemes/12x16x25_m2736_Q.json.gz) · [TXT](../schemes/12x16x25_2736.txt.gz) · [Maple](maple/12x16x25_rank2736_tensor.mpl.gz) |
| ⟨12,16,26⟩ | 2879 | 2865 |  | **2862** | Q | unequal blocks | [JSON](../schemes/12x16x26_m2862_Q.json.gz) · [TXT](../schemes/12x16x26_2862.txt.gz) · [Maple](maple/12x16x26_rank2862_tensor.mpl.gz) |
| ⟨12,16,27⟩ | 2984 | 2964 |  | **2961** | Q | unequal blocks | [JSON](../schemes/12x16x27_m2961_Q.json.gz) · [TXT](../schemes/12x16x27_2961.txt.gz) · [Maple](maple/12x16x27_rank2961_tensor.mpl.gz) |
| ⟨12,17,26⟩ | 3108 | 3091 |  | **3080** | Q | folded | [JSON](../schemes/12x17x26_m3080_Q.json.gz) · [TXT](../schemes/12x17x26_3080.txt.gz) · [Maple](maple/12x17x26_rank3080_tensor.mpl.gz) |
| ⟨12,17,27⟩ | 3219 | 3206 | 3144 | **3144** | Q | earlier release | [JSON](../schemes/12x17x27_m3144_Q.json) · [TXT](../schemes/12x17x27_3144.txt) · [Maple](maple/12x17x27_rank3144_tensor.mpl) |
| ⟨12,17,28⟩ | 3299 | 3290 |  | **3280** | Q | unequal blocks | [JSON](../schemes/12x17x28_m3280_Q.json.gz) · [TXT](../schemes/12x17x28_3280.txt.gz) · [Maple](maple/12x17x28_rank3280_tensor.mpl.gz) |
| ⟨12,18,22⟩ | 2736 | 2706 |  | **2688** | Q | unequal blocks | [JSON](../schemes/12x18x22_m2688_Q.json.gz) · [TXT](../schemes/12x18x22_2688.txt.gz) · [Maple](maple/12x18x22_rank2688_tensor.mpl.gz) |
| ⟨12,18,25⟩ | 3101 | 3073 | [~~3068~~](../schemes/12x18x25_m3068_Q.json) | **3042** | Q | unequal blocks | [JSON](../schemes/12x18x25_m3042_Q.json.gz) · [TXT](../schemes/12x18x25_3042.txt.gz) · [Maple](maple/12x18x25_rank3042_tensor.mpl.gz) |
| ⟨12,18,26⟩ | 3228 | 3204 | 3140 | **3140** | Q | earlier release | [JSON](../schemes/12x18x26_m3140_Q.json) · [TXT](../schemes/12x18x26_3140.txt) · [Maple](maple/12x18x26_rank3140_tensor.mpl) |
| ⟨12,18,27⟩ | 3320 | 3318 | 3200 | **3200** | Q | earlier release | [JSON](../schemes/12x18x27_m3200_Q.json) · [TXT](../schemes/12x18x27_3200.txt) · [Maple](maple/12x18x27_rank3200_tensor.mpl) |
| ⟨12,18,28⟩ | 3402 | 3402 |  | **3368** | Q | unequal blocks | [JSON](../schemes/12x18x28_m3368_Q.json.gz) · [TXT](../schemes/12x18x28_3368.txt.gz) · [Maple](maple/12x18x28_rank3368_tensor.mpl.gz) |
| ⟨12,18,29⟩ | 3588 | 3540 | 3515 | **3515** | Q | earlier release | [JSON](../schemes/12x18x29_m3515_Q.json) · [TXT](../schemes/12x18x29_3515.txt) · [Maple](maple/12x18x29_rank3515_tensor.mpl) |
| ⟨12,19,24⟩ | 3184 | 3110 |  | **3104** | Q | unequal blocks | [JSON](../schemes/12x19x24_m3104_Q.json.gz) · [TXT](../schemes/12x19x24_3104.txt.gz) · [Maple](maple/12x19x24_rank3104_tensor.mpl.gz) |
| ⟨12,19,26⟩ | 3484 | 3417 |  | **3382** | Q | unequal blocks | [JSON](../schemes/12x19x26_m3382_Q.json.gz) · [TXT](../schemes/12x19x26_3382.txt.gz) · [Maple](maple/12x19x26_rank3382_tensor.mpl.gz) |
| ⟨12,19,27⟩ | 3602 | 3509 |  | **3416** | Q | unequal blocks | [JSON](../schemes/12x19x27_m3416_Q.json.gz) · [TXT](../schemes/12x19x27_3416.txt.gz) · [Maple](maple/12x19x27_rank3416_tensor.mpl.gz) |
| ⟨12,19,28⟩ | 3694 | 3666 |  | **3644** | Q | earlier sum | [JSON](../schemes/12x19x28_m3644_Q.json.gz) · [TXT](../schemes/12x19x28_3644.txt.gz) · [Maple](maple/12x19x28_rank3644_tensor.mpl.gz) |
| ⟨12,19,29⟩ | 3846 | 3795 |  | **3746** | Q | earlier sum | [JSON](../schemes/12x19x29_m3746_Q.json.gz) · [TXT](../schemes/12x19x29_3746.txt.gz) · [Maple](maple/12x19x29_rank3746_tensor.mpl.gz) |
| ⟨12,19,30⟩ | 3960 | 3852 |  | **3825** | Q | unequal blocks | [JSON](../schemes/12x19x30_m3825_Q.json.gz) · [TXT](../schemes/12x19x30_3825.txt.gz) · [Maple](maple/12x19x30_rank3825_tensor.mpl.gz) |
| ⟨12,20,25⟩ | 3499 | 3452 |  | **3440** | Q | unequal blocks | [JSON](../schemes/12x20x25_m3440_Q.json.gz) · [TXT](../schemes/12x20x25_3440.txt.gz) · [Maple](maple/12x20x25_rank3440_tensor.mpl.gz) |
| ⟨12,20,27⟩ | 3744 | 3677 | 3668 | **3668** | Q | earlier release | [JSON](../schemes/12x20x27_m3668_Q.json) · [TXT](../schemes/12x20x27_3668.txt) · [Maple](maple/12x20x27_rank3668_tensor.mpl) |

### Dimension 13

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨13,13,27⟩ | 2782 | 2748 | 2713 | **2713** | ZT | earlier release | [JSON](../schemes/13x13x27_m2713_ZT.json) · [TXT](../schemes/13x13x27_2713.txt) · [Maple](maple/13x13x27_rank2713_tensor.mpl) |
| ⟨13,13,28⟩ | 2874 | 2838 | 2716 | **2716** | ZT | earlier release | [JSON](../schemes/13x13x28_m2716_ZT.json) · [TXT](../schemes/13x13x28_2716.txt) · [Maple](maple/13x13x28_rank2716_tensor.mpl) |
| ⟨13,13,31⟩ | 3203 | 3113 |  | **3069** | Q | elimination | [JSON](../schemes/13x13x31_m3069_Q.json.gz) · [TXT](../schemes/13x13x31_3069.txt.gz) · [Maple](maple/13x13x31_rank3069_tensor.mpl.gz) |
| ⟨13,13,32⟩ | 3287 | 3222 |  | **3169** | Q | elimination | [JSON](../schemes/13x13x32_m3169_Q.json.gz) · [TXT](../schemes/13x13x32_3169.txt.gz) · [Maple](maple/13x13x32_rank3169_tensor.mpl.gz) |
| ⟨13,14,27⟩ | 2987 | 2945 |  | **2935** | Q | folded | [JSON](../schemes/13x14x27_m2935_Q.json.gz) · [TXT](../schemes/13x14x27_2935.txt.gz) · [Maple](maple/13x14x27_rank2935_tensor.mpl.gz) |
| ⟨13,14,29⟩ | 3181 | 3149 | [~~3106~~](../schemes/13x14x29_m3106_ZT.json) | **3094** | ZT | elimination | [JSON](../schemes/13x14x29_m3094_ZT.json.gz) · [TXT](../schemes/13x14x29_3094.txt.gz) · [Maple](maple/13x14x29_rank3094_tensor.mpl.gz) |
| ⟨13,14,30⟩ | 3286 | 3199 |  | **3192** | ZT | folded | [JSON](../schemes/13x14x30_m3192_ZT.json.gz) · [TXT](../schemes/13x14x30_3192.txt.gz) · [Maple](maple/13x14x30_rank3192_tensor.mpl.gz) |
| ⟨13,14,31⟩ | 3417 | 3327 |  | **3267** | Q | folded | [JSON](../schemes/13x14x31_m3267_Q.json.gz) · [TXT](../schemes/13x14x31_3267.txt.gz) · [Maple](maple/13x14x31_rank3267_tensor.mpl.gz) |
| ⟨13,14,32⟩ | 3519 | 3443 | [~~3403~~](../schemes/13x14x32_m3403_ZT.json) | **3355** | Q | folded | [JSON](../schemes/13x14x32_m3355_Q.json.gz) · [TXT](../schemes/13x14x32_3355.txt.gz) · [Maple](maple/13x14x32_rank3355_tensor.mpl.gz) |
| ⟨13,16,16⟩ | 2022 | 2022 |  | **1984** | Q | unequal blocks | [JSON](../schemes/13x16x16_m1984_Q.json.gz) · [TXT](../schemes/13x16x16_1984.txt.gz) · [Maple](maple/13x16x16_rank1984_tensor.mpl.gz) |
| ⟨13,16,20⟩ | 2521 | 2512 |  | **2480** | Q | unequal blocks | [JSON](../schemes/13x16x20_m2480_Q.json.gz) · [TXT](../schemes/13x16x20_2480.txt.gz) · [Maple](maple/13x16x20_rank2480_tensor.mpl.gz) |
| ⟨13,16,22⟩ | 2757 | 2725 |  | **2722** | Q | unequal blocks | [JSON](../schemes/13x16x22_m2722_Q.json.gz) · [TXT](../schemes/13x16x22_2722.txt.gz) · [Maple](maple/13x16x22_rank2722_tensor.mpl.gz) |
| ⟨13,16,23⟩ | 2860 | 2831 |  | **2815** | Q | unequal blocks | [JSON](../schemes/13x16x23_m2815_Q.json.gz) · [TXT](../schemes/13x16x23_2815.txt.gz) · [Maple](maple/13x16x23_rank2815_tensor.mpl.gz) |
| ⟨13,16,24⟩ | 2942 | 2929 |  | **2880** | Q | unequal blocks | [JSON](../schemes/13x16x24_m2880_Q.json.gz) · [TXT](../schemes/13x16x24_2880.txt.gz) · [Maple](maple/13x16x24_rank2880_tensor.mpl.gz) |
| ⟨13,16,25⟩ | 3100 | 3100 |  | **3056** | Q | elimination | [JSON](../schemes/13x16x25_m3056_Q.json.gz) · [TXT](../schemes/13x16x25_3056.txt.gz) · [Maple](maple/13x16x25_rank3056_tensor.mpl.gz) |
| ⟨13,16,26⟩ | 3222 | 3194 |  | **3177** | Q | earlier sum | [JSON](../schemes/13x16x26_m3177_Q.json.gz) · [TXT](../schemes/13x16x26_3177.txt.gz) · [Maple](maple/13x16x26_rank3177_tensor.mpl.gz) |
| ⟨13,16,28⟩ | 3439 | 3431 |  | **3376** | Q | unequal blocks | [JSON](../schemes/13x16x28_m3376_Q.json.gz) · [TXT](../schemes/13x16x28_3376.txt.gz) · [Maple](maple/13x16x28_rank3376_tensor.mpl.gz) |
| ⟨13,16,29⟩ | 3562 | 3560 |  | **3552** | Q | unequal blocks | [JSON](../schemes/13x16x29_m3552_Q.json.gz) · [TXT](../schemes/13x16x29_3552.txt.gz) · [Maple](maple/13x16x29_rank3552_tensor.mpl.gz) |
| ⟨13,16,32⟩ | 3922 | 3882 |  | **3856** | Q | unequal blocks | [JSON](../schemes/13x16x32_m3856_Q.json.gz) · [TXT](../schemes/13x16x32_3856.txt.gz) · [Maple](maple/13x16x32_rank3856_tensor.mpl.gz) |
| ⟨13,18,27⟩ | 3726 | 3661 |  | **3653** | Q | unequal blocks | [JSON](../schemes/13x18x27_m3653_Q.json.gz) · [TXT](../schemes/13x18x27_3653.txt.gz) · [Maple](maple/13x18x27_rank3653_tensor.mpl.gz) |
| ⟨13,20,20⟩ | 3130 | 3085 |  | **3072** | Q | unequal blocks | [JSON](../schemes/13x20x20_m3072_Q.json.gz) · [TXT](../schemes/13x20x20_3072.txt.gz) · [Maple](maple/13x20x20_rank3072_tensor.mpl.gz) |
| ⟨13,20,22⟩ | 3428 | 3391 |  | **3382** | Z | grouped blocks | [JSON](../schemes/13x20x22_m3382_Z.json.gz) · [TXT](../schemes/13x20x22_3382.txt.gz) · [Maple](maple/13x20x22_rank3382_tensor.mpl.gz) |
| ⟨13,20,28⟩ | 4271 | 4271 |  | **4192** | Q | unequal blocks | [JSON](../schemes/13x20x28_m4192_Q.json.gz) · [TXT](../schemes/13x20x28_4192.txt.gz) · [Maple](maple/13x20x28_rank4192_tensor.mpl.gz) |
| ⟨13,20,32⟩ | 4834 | 4759 |  | **4742** | Q | grouped blocks | [JSON](../schemes/13x20x32_m4742_Q.json.gz) · [TXT](../schemes/13x20x32_4742.txt.gz) · [Maple](maple/13x20x32_rank4742_tensor.mpl.gz) |
| ⟨13,21,21⟩ | 3441 | 3355 |  | **3324** | Q | unequal blocks | [JSON](../schemes/13x21x21_m3324_Q.json.gz) · [TXT](../schemes/13x21x21_3324.txt.gz) · [Maple](maple/13x21x21_rank3324_tensor.mpl.gz) |
| ⟨13,27,28⟩ | 5750 | 5588 |  | **5544** | Q | unequal blocks | [JSON](../schemes/13x27x28_m5544_Q.json.gz) · [TXT](../schemes/13x27x28_5544.txt.gz) · [Maple](maple/13x27x28_rank5544_tensor.mpl.gz) |

### Dimension 14

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨14,14,26⟩ | 3035 | 3041 |  | **3016** | Q | folded | [JSON](../schemes/14x14x26_m3016_Q.json.gz) · [TXT](../schemes/14x14x26_3016.txt.gz) · [Maple](maple/14x14x26_rank3016_tensor.mpl.gz) |
| ⟨14,14,27⟩ | 3124 | 3131 |  | **3109** | Q | folded | [JSON](../schemes/14x14x27_m3109_Q.json.gz) · [TXT](../schemes/14x14x27_3109.txt.gz) · [Maple](maple/14x14x27_rank3109_tensor.mpl.gz) |
| ⟨14,14,30⟩ | 3418 | 3414 | 3345 | **3345** | ZT | earlier release | [JSON](../schemes/14x14x30_m3345_ZT.json) · [TXT](../schemes/14x14x30_3345.txt) · [Maple](maple/14x14x30_rank3345_tensor.mpl) |
| ⟨14,14,31⟩ | 3575 | 3552 | [~~3463~~](../schemes/14x14x31_m3463_ZT.json) | **3433** | ZT | folded | [JSON](../schemes/14x14x31_m3433_ZT.json.gz) · [TXT](../schemes/14x14x31_3433.txt.gz) · [Maple](maple/14x14x31_rank3433_tensor.mpl.gz) |
| ⟨14,16,24⟩ | 3138 | 3138 |  | **3132** | Q | unequal blocks | [JSON](../schemes/14x16x24_m3132_Q.json.gz) · [TXT](../schemes/14x16x24_3132.txt.gz) · [Maple](maple/14x16x24_rank3132_tensor.mpl.gz) |
| ⟨14,17,21⟩ | 3027 | 2944 |  | **2940** | Q | grouped blocks | [JSON](../schemes/14x17x21_m2940_Q.json.gz) · [TXT](../schemes/14x17x21_2940.txt.gz) · [Maple](maple/14x17x21_rank2940_tensor.mpl.gz) |
| ⟨14,18,27⟩ | 3960 | 3906 | 3884 | **3884** | Q | earlier release | [JSON](../schemes/14x18x27_m3884_Q.json) · [TXT](../schemes/14x18x27_3884.txt) · [Maple](maple/14x18x27_rank3884_tensor.mpl) |
| ⟨14,19,27⟩ | 4258 | 4152 |  | **4139** | Q | earlier sum | [JSON](../schemes/14x19x27_m4139_Q.json.gz) · [TXT](../schemes/14x19x27_4139.txt.gz) · [Maple](maple/14x19x27_rank4139_tensor.mpl.gz) |
| ⟨14,20,32⟩ | 5152 | 5078 |  | **5022** | Q | grouped blocks | [JSON](../schemes/14x20x32_m5022_Q.json.gz) · [TXT](../schemes/14x20x32_5022.txt.gz) · [Maple](maple/14x20x32_rank5022_tensor.mpl.gz) |
| ⟨14,22,22⟩ | 4004 | 4004 |  | **4001** | Q | grouped blocks | [JSON](../schemes/14x22x22_m4001_Q.json.gz) · [TXT](../schemes/14x22x22_4001.txt.gz) · [Maple](maple/14x22x22_rank4001_tensor.mpl.gz) |

### Dimension 15

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨15,15,22⟩ | 2916 | 2888 |  | **2885** | Q | grouped blocks | [JSON](../schemes/15x15x22_m2885_Q.json.gz) · [TXT](../schemes/15x15x22_2885.txt.gz) · [Maple](maple/15x15x22_rank2885_tensor.mpl.gz) |
| ⟨15,15,23⟩ | 3025 | 2984 |  | **2976** | Q | grouped blocks | [JSON](../schemes/15x15x23_m2976_Q.json.gz) · [TXT](../schemes/15x15x23_2976.txt.gz) · [Maple](maple/15x15x23_rank2976_tensor.mpl.gz) |
| ⟨15,17,21⟩ | 3145 | 3136 |  | **3069** | Q | grouped blocks | [JSON](../schemes/15x17x21_m3069_Q.json.gz) · [TXT](../schemes/15x17x21_3069.txt.gz) · [Maple](maple/15x17x21_rank3069_tensor.mpl.gz) |
| ⟨15,27,28⟩ | 6345 | 6255 |  | **6241** | Q | grouped blocks | [JSON](../schemes/15x27x28_m6241_Q.json.gz) · [TXT](../schemes/15x27x28_6241.txt.gz) · [Maple](maple/15x27x28_rank6241_tensor.mpl.gz) |
| ⟨15,28,28⟩ | 6543 | 6534 |  | **6513** | ZT | subspace | [JSON](../schemes/15x28x28_m6513_ZT.json.gz) · [TXT](../schemes/15x28x28_6513.txt.gz) · [Maple](maple/15x28x28_rank6513_tensor.mpl.gz) |

### Dimension 16

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨16,16,27⟩ | 3946 | 3940 |  | **3926** | Q | earlier sum | [JSON](../schemes/16x16x27_m3926_Q.json.gz) · [TXT](../schemes/16x16x27_3926.txt.gz) · [Maple](maple/16x16x27_rank3926_tensor.mpl.gz) |
| ⟨16,17,24⟩ | 3750 | 3752 | [~~3731~~](../schemes/16x17x24_m3731_Q.json) | **3711** | Q | grouped blocks | [JSON](../schemes/16x17x24_m3711_Q.json.gz) · [TXT](../schemes/16x17x24_3711.txt.gz) · [Maple](maple/16x17x24_rank3711_tensor.mpl.gz) |
| ⟨16,17,27⟩ | 4249 | 4270 |  | **4195** | Q | earlier sum | [JSON](../schemes/16x17x27_m4195_Q.json.gz) · [TXT](../schemes/16x17x27_4195.txt.gz) · [Maple](maple/16x17x27_rank4195_tensor.mpl.gz) |
| ⟨16,17,28⟩ | 4363 | 4401 |  | **4326** | Q | earlier sum | [JSON](../schemes/16x17x28_m4326_Q.json.gz) · [TXT](../schemes/16x17x28_4326.txt.gz) · [Maple](maple/16x17x28_rank4326_tensor.mpl.gz) |
| ⟨16,17,29⟩ | 4524 | 4549 |  | **4487** | Q | earlier sum | [JSON](../schemes/16x17x29_m4487_Q.json.gz) · [TXT](../schemes/16x17x29_4487.txt.gz) · [Maple](maple/16x17x29_rank4487_tensor.mpl.gz) |
| ⟨16,18,20⟩ | 3328 | 3300 | 3294 | **3294** | Q | earlier release | [JSON](../schemes/16x18x20_m3294_Q.json) · [TXT](../schemes/16x18x20_3294.txt) · [Maple](maple/16x18x20_rank3294_tensor.mpl) |
| ⟨16,18,22⟩ | 3647 | 3643 |  | **3618** | Q | subspace | [JSON](../schemes/16x18x22_m3618_Q.json.gz) · [TXT](../schemes/16x18x22_3618.txt.gz) · [Maple](maple/16x18x22_rank3618_tensor.mpl.gz) |
| ⟨16,18,23⟩ | 3803 | 3795 |  | **3750** | Q | grouped blocks | [JSON](../schemes/16x18x23_m3750_Q.json.gz) · [TXT](../schemes/16x18x23_3750.txt.gz) · [Maple](maple/16x18x23_rank3750_tensor.mpl.gz) |
| ⟨16,18,26⟩ | 4305 | 4240 | 4230 | **4230** | Q | earlier release | [JSON](../schemes/16x18x26_m4230_Q.json) · [TXT](../schemes/16x18x26_4230.txt) · [Maple](maple/16x18x26_rank4230_tensor.mpl) |
| ⟨16,18,27⟩ | 4420 | 4395 | 4320 | **4320** | Q | earlier release | [JSON](../schemes/16x18x27_m4320_Q.json) · [TXT](../schemes/16x18x27_4320.txt) · [Maple](maple/16x18x27_rank4320_tensor.mpl) |
| ⟨16,19,21⟩ | 3738 | 3708 |  | **3654** | Q | subspace | [JSON](../schemes/16x19x21_m3654_Q.json.gz) · [TXT](../schemes/16x19x21_3654.txt.gz) · [Maple](maple/16x19x21_rank3654_tensor.mpl.gz) |
| ⟨16,19,27⟩ | 4746 | 4695 |  | **4608** | Q | unequal blocks | [JSON](../schemes/16x19x27_m4608_Q.json.gz) · [TXT](../schemes/16x19x27_4608.txt.gz) · [Maple](maple/16x19x27_rank4608_tensor.mpl.gz) |
| ⟨16,20,22⟩ | 4095 | 4032 |  | **4028** | Q | grouped blocks | [JSON](../schemes/16x20x22_m4028_Q.json.gz) · [TXT](../schemes/16x20x22_4028.txt.gz) · [Maple](maple/16x20x22_rank4028_tensor.mpl.gz) |
| ⟨16,20,27⟩ | 4884 | 4862 |  | **4824** | Q | subspace | [JSON](../schemes/16x20x27_m4824_Q.json.gz) · [TXT](../schemes/16x20x27_4824.txt.gz) · [Maple](maple/16x20x27_rank4824_tensor.mpl.gz) |
| ⟨16,20,29⟩ | 5256 | 5243 |  | **5216** | Q | unequal blocks | [JSON](../schemes/16x20x29_m5216_Q.json.gz) · [TXT](../schemes/16x20x29_5216.txt.gz) · [Maple](maple/16x20x29_rank5216_tensor.mpl.gz) |
| ⟨16,21,27⟩ | 5205 | 5090 | 5040 | **5040** | Q | earlier release | [JSON](../schemes/16x21x27_m5040_Q.json) · [TXT](../schemes/16x21x27_5040.txt) · [Maple](maple/16x21x27_rank5040_tensor.mpl) |
| ⟨16,21,28⟩ | 5334 | 5320 |  | **5296** | Q | unequal blocks | [JSON](../schemes/16x21x28_m5296_Q.json.gz) · [TXT](../schemes/16x21x28_5296.txt.gz) · [Maple](maple/16x21x28_rank5296_tensor.mpl.gz) |
| ⟨16,22,22⟩ | 4480 | 4456 |  | **4448** | Q | grouped blocks | [JSON](../schemes/16x22x22_m4448_Q.json.gz) · [TXT](../schemes/16x22x22_4448.txt.gz) · [Maple](maple/16x22x22_rank4448_tensor.mpl.gz) |
| ⟨16,22,23⟩ | 4624 | 4624 |  | **4621** | Q | unequal blocks | [JSON](../schemes/16x22x23_m4621_Q.json.gz) · [TXT](../schemes/16x22x23_4621.txt.gz) · [Maple](maple/16x22x23_rank4621_tensor.mpl.gz) |
| ⟨16,22,25⟩ | 5028 | 4990 |  | **4976** | Q | unequal blocks | [JSON](../schemes/16x22x25_m4976_Q.json.gz) · [TXT](../schemes/16x22x25_4976.txt.gz) · [Maple](maple/16x22x25_rank4976_tensor.mpl.gz) |
| ⟨16,22,26⟩ | 5159 | 5173 |  | **5154** | Q | subspace | [JSON](../schemes/16x22x26_m5154_Q.json.gz) · [TXT](../schemes/16x22x26_5154.txt.gz) · [Maple](maple/16x22x26_rank5154_tensor.mpl.gz) |
| ⟨16,22,27⟩ | 5384 | 5294 |  | **5256** | Q | subspace | [JSON](../schemes/16x22x27_m5256_Q.json.gz) · [TXT](../schemes/16x22x27_5256.txt.gz) · [Maple](maple/16x22x27_rank5256_tensor.mpl.gz) |
| ⟨16,22,29⟩ | 5804 | 5733 |  | **5705** | Q | subspace | [JSON](../schemes/16x22x29_m5705_Q.json.gz) · [TXT](../schemes/16x22x29_5705.txt.gz) · [Maple](maple/16x22x29_rank5705_tensor.mpl.gz) |
| ⟨16,23,32⟩ | 6536 | 6524 |  | **6521** | Q | grouped blocks | [JSON](../schemes/16x23x32_m6521_Q.json.gz) · [TXT](../schemes/16x23x32_6521.txt.gz) · [Maple](maple/16x23x32_rank6521_tensor.mpl.gz) |
| ⟨16,24,29⟩ | 6145 | 6145 | 6078 | **6078** | Q | earlier release | [JSON](../schemes/16x24x29_m6078_Q.json) · [TXT](../schemes/16x24x29_6078.txt) · [Maple](maple/16x24x29_rank6078_tensor.mpl) |
| ⟨16,25,28⟩ | 6307 | 6272 |  | **6228** | Q | unequal blocks | [JSON](../schemes/16x25x28_m6228_Q.json.gz) · [TXT](../schemes/16x25x28_6228.txt.gz) · [Maple](maple/16x25x28_rank6228_tensor.mpl.gz) |
| ⟨16,27,27⟩ | 6450 | 6408 | 6400 | **6400** | Q | earlier release | [JSON](../schemes/16x27x27_m6400_Q.json) · [TXT](../schemes/16x27x27_6400.txt) · [Maple](maple/16x27x27_rank6400_tensor.mpl) |
| ⟨16,30,31⟩ | 8130 | 8076 |  | **8070** | Q | unequal blocks | [JSON](../schemes/16x30x31_m8070_Q.json.gz) · [TXT](../schemes/16x30x31_8070.txt.gz) · [Maple](maple/16x30x31_rank8070_tensor.mpl.gz) |

### Dimension 17

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨17,20,28⟩ | 5380 | 5380 |  | **5360** | Q | unequal blocks | [JSON](../schemes/17x20x28_m5360_Q.json.gz) · [TXT](../schemes/17x20x28_5360.txt.gz) · [Maple](maple/17x20x28_rank5360_tensor.mpl.gz) |
| ⟨17,20,32⟩ | 6130 | 6084 |  | **6038** | Q | grouped blocks | [JSON](../schemes/17x20x32_m6038_Q.json.gz) · [TXT](../schemes/17x20x32_6038.txt.gz) · [Maple](maple/17x20x32_rank6038_tensor.mpl.gz) |
| ⟨17,22,32⟩ | 6636 | 6615 |  | **6598** | Q | grouped blocks | [JSON](../schemes/17x22x32_m6598_Q.json.gz) · [TXT](../schemes/17x22x32_6598.txt.gz) · [Maple](maple/17x22x32_rank6598_tensor.mpl.gz) |
| ⟨17,23,32⟩ | 6856 | 6848 |  | **6842** | Q | grouped blocks | [JSON](../schemes/17x23x32_m6842_Q.json.gz) · [TXT](../schemes/17x23x32_6842.txt.gz) · [Maple](maple/17x23x32_rank6842_tensor.mpl.gz) |
| ⟨17,27,27⟩ | 6954 | 6898 |  | **6897** | Z | grouped blocks | [JSON](../schemes/17x27x27_m6897_Z.json.gz) · [TXT](../schemes/17x27x27_6897.txt.gz) · [Maple](maple/17x27x27_rank6897_tensor.mpl.gz) |
| ⟨17,29,31⟩ | 8389 | 8377 |  | **8368** | Q | unequal blocks | [JSON](../schemes/17x29x31_m8368_Q.json.gz) · [TXT](../schemes/17x29x31_8368.txt.gz) · [Maple](maple/17x29x31_rank8368_tensor.mpl.gz) |
| ⟨17,29,32⟩ | 8604 | 8580 |  | **8576** | Q | unequal blocks | [JSON](../schemes/17x29x32_m8576_Q.json.gz) · [TXT](../schemes/17x29x32_8576.txt.gz) · [Maple](maple/17x29x32_rank8576_tensor.mpl.gz) |
| ⟨17,30,32⟩ | 8835 | 8808 |  | **8800** | Q | unequal blocks | [JSON](../schemes/17x30x32_m8800_Q.json.gz) · [TXT](../schemes/17x30x32_8800.txt.gz) · [Maple](maple/17x30x32_rank8800_tensor.mpl.gz) |

### Dimension 18

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨18,22,32⟩ | 6909 | 6888 |  | **6828** | Q | grouped blocks | [JSON](../schemes/18x22x32_m6828_Q.json.gz) · [TXT](../schemes/18x22x32_6828.txt.gz) · [Maple](maple/18x22x32_rank6828_tensor.mpl.gz) |
| ⟨18,23,32⟩ | 7101 | 7101 |  | **7047** | Q | grouped blocks | [JSON](../schemes/18x23x32_m7047_Q.json.gz) · [TXT](../schemes/18x23x32_7047.txt.gz) · [Maple](maple/18x23x32_rank7047_tensor.mpl.gz) |
| ⟨18,29,32⟩ | 9033 | 9000 |  | **8965** | Q | unequal blocks | [JSON](../schemes/18x29x32_m8965_Q.json.gz) · [TXT](../schemes/18x29x32_8965.txt.gz) · [Maple](maple/18x29x32_rank8965_tensor.mpl.gz) |
| ⟨18,30,31⟩ | 8988 | 8946 |  | **8919** | Q | unequal blocks | [JSON](../schemes/18x30x31_m8919_Q.json.gz) · [TXT](../schemes/18x30x31_8919.txt.gz) · [Maple](maple/18x30x31_rank8919_tensor.mpl.gz) |
| ⟨18,30,32⟩ | 9166 | 9162 |  | **9109** | Q | unequal blocks | [JSON](../schemes/18x30x32_m9109_Q.json.gz) · [TXT](../schemes/18x30x32_9109.txt.gz) · [Maple](maple/18x30x32_rank9109_tensor.mpl.gz) |

### Dimension 19

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨19,20,28⟩ | 5834 | 5855 | 5761 | **5761** | Q | earlier release | [JSON](../schemes/19x20x28_m5761_Q.json) · [TXT](../schemes/19x20x28_5761.txt) · [Maple](maple/19x20x28_rank5761_tensor.mpl) |
| ⟨19,22,28⟩ | 6570 | 6556 |  | **6460** | Q | earlier sum | [JSON](../schemes/19x22x28_m6460_Q.json.gz) · [TXT](../schemes/19x22x28_6460.txt.gz) · [Maple](maple/19x22x28_rank6460_tensor.mpl.gz) |
| ⟨19,23,32⟩ | 7633 | 7633 |  | **7626** | Q | grouped blocks | [JSON](../schemes/19x23x32_m7626_Q.json.gz) · [TXT](../schemes/19x23x32_7626.txt.gz) · [Maple](maple/19x23x32_rank7626_tensor.mpl.gz) |
| ⟨19,24,30⟩ | 7476 | 7458 |  | **7360** | Q | unequal blocks | [JSON](../schemes/19x24x30_m7360_Q.json.gz) · [TXT](../schemes/19x24x30_7360.txt.gz) · [Maple](maple/19x24x30_rank7360_tensor.mpl.gz) |
| ⟨19,25,30⟩ | 7922 | 7903 |  | **7842** | Z | grouped blocks | [JSON](../schemes/19x25x30_m7842_Z.json.gz) · [TXT](../schemes/19x25x30_7842.txt.gz) · [Maple](maple/19x25x30_rank7842_tensor.mpl.gz) |
| ⟨19,27,27⟩ | 7722 | 7722 |  | **7616** | Q | earlier sum | [JSON](../schemes/19x27x27_m7616_Q.json.gz) · [TXT](../schemes/19x27x27_7616.txt.gz) · [Maple](maple/19x27x27_rank7616_tensor.mpl.gz) |
| ⟨19,27,28⟩ | 7990 | 7943 |  | **7904** | Q | subspace | [JSON](../schemes/19x27x28_m7904_Q.json.gz) · [TXT](../schemes/19x27x28_7904.txt.gz) · [Maple](maple/19x27x28_rank7904_tensor.mpl.gz) |
| ⟨19,27,30⟩ | 8450 | 8441 |  | **8350** | Q | unequal blocks | [JSON](../schemes/19x27x30_m8350_Q.json.gz) · [TXT](../schemes/19x27x30_8350.txt.gz) · [Maple](maple/19x27x30_rank8350_tensor.mpl.gz) |
| ⟨19,28,28⟩ | 8231 | 8231 |  | **8224** | Q | unequal blocks | [JSON](../schemes/19x28x28_m8224_Q.json.gz) · [TXT](../schemes/19x28x28_8224.txt.gz) · [Maple](maple/19x28x28_rank8224_tensor.mpl.gz) |
| ⟨19,28,32⟩ | 9345 | 9267 |  | **9246** | Q | grouped blocks | [JSON](../schemes/19x28x32_m9246_Q.json.gz) · [TXT](../schemes/19x28x32_9246.txt.gz) · [Maple](maple/19x28x32_rank9246_tensor.mpl.gz) |
| ⟨19,30,32⟩ | 9888 | 9882 |  | **9835** | Q | unequal blocks | [JSON](../schemes/19x30x32_m9835_Q.json.gz) · [TXT](../schemes/19x30x32_9835.txt.gz) · [Maple](maple/19x30x32_rank9835_tensor.mpl.gz) |

### Dimension 20

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨20,24,31⟩ | 8070 | 8070 |  | **8020** | Q | unequal blocks | [JSON](../schemes/20x24x31_m8020_Q.json.gz) · [TXT](../schemes/20x24x31_8020.txt.gz) · [Maple](maple/20x24x31_rank8020_tensor.mpl.gz) |
| ⟨20,25,28⟩ | 7718 | 7678 |  | **7616** | Q | unequal blocks | [JSON](../schemes/20x25x28_m7616_Q.json.gz) · [TXT](../schemes/20x25x28_7616.txt.gz) · [Maple](maple/20x25x28_rank7616_tensor.mpl.gz) |
| ⟨20,25,32⟩ | 8744 | 8706 |  | **8680** | Q | unequal blocks | [JSON](../schemes/20x25x32_m8680_Q.json.gz) · [TXT](../schemes/20x25x32_8680.txt.gz) · [Maple](maple/20x25x32_rank8680_tensor.mpl.gz) |
| ⟨20,27,31⟩ | 9198 | 9080 |  | **9078** | ZT | unequal blocks | [JSON](../schemes/20x27x31_m9078_ZT.json.gz) · [TXT](../schemes/20x27x31_9078.txt.gz) · [Maple](maple/20x27x31_rank9078_tensor.mpl.gz) |
| ⟨20,28,32⟩ | 9686 | 9690 |  | **9615** | Q | elimination | [JSON](../schemes/20x28x32_m9615_Q.json.gz) · [TXT](../schemes/20x28x32_9615.txt.gz) · [Maple](maple/20x28x32_rank9615_tensor.mpl.gz) |
| ⟨20,30,31⟩ | 10083 | 10083 |  | **10020** | ZT | unequal blocks | [JSON](../schemes/20x30x31_m10020_ZT.json.gz) · [TXT](../schemes/20x30x31_10020.txt.gz) · [Maple](maple/20x30x31_rank10020_tensor.mpl.gz) |
| ⟨20,31,31⟩ | 10414 | 10414 |  | **10410** | Q | unequal blocks | [JSON](../schemes/20x31x31_m10410_Q.json.gz) · [TXT](../schemes/20x31x31_10410.txt.gz) · [Maple](maple/20x31x31_rank10410_tensor.mpl.gz) |
| ⟨20,32,32⟩ | 10920 | 10920 |  | **10898** | Q | unequal blocks | [JSON](../schemes/20x32x32_m10898_Q.json.gz) · [TXT](../schemes/20x32x32_10898.txt.gz) · [Maple](maple/20x32x32_rank10898_tensor.mpl.gz) |

### Dimension 21

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨21,21,28⟩ | 6685 | 6685 | 6592 | **6592** | Q | earlier release | [JSON](../schemes/21x21x28_m6592_Q.json) · [TXT](../schemes/21x21x28_6592.txt) · [Maple](maple/21x21x28_rank6592_tensor.mpl) |
| ⟨21,27,27⟩ | 8316 | 8316 | 8248 | **8248** | Q | earlier release | [JSON](../schemes/21x27x27_m8248_Q.json) · [TXT](../schemes/21x27x27_8248.txt) · [Maple](maple/21x27x27_rank8248_tensor.mpl) |
| ⟨21,28,31⟩ | 9894 | 9923 |  | **9732** | Q | earlier sum | [JSON](../schemes/21x28x31_m9732_Q.json.gz) · [TXT](../schemes/21x28x31_9732.txt.gz) · [Maple](maple/21x28x31_rank9732_tensor.mpl.gz) |
| ⟨21,29,31⟩ | 10288 | 10266 |  | **10078** | Q | earlier sum | [JSON](../schemes/21x29x31_m10078_Q.json.gz) · [TXT](../schemes/21x29x31_10078.txt.gz) · [Maple](maple/21x29x31_rank10078_tensor.mpl.gz) |
| ⟨21,29,32⟩ | 10575 | 10575 |  | **10441** | Q | earlier sum | [JSON](../schemes/21x29x32_m10441_Q.json.gz) · [TXT](../schemes/21x29x32_10441.txt.gz) · [Maple](maple/21x29x32_rank10441_tensor.mpl.gz) |

### Dimension 22

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨22,22,30⟩ | 7482 | 7498 |  | **7475** | Q | earlier sum | [JSON](../schemes/22x22x30_m7475_Q.json.gz) · [TXT](../schemes/22x22x30_7475.txt.gz) · [Maple](maple/22x22x30_rank7475_tensor.mpl.gz) |
| ⟨22,23,28⟩ | 7509 | 7514 |  | **7265** | Q | earlier sum | [JSON](../schemes/22x23x28_m7265_Q.json.gz) · [TXT](../schemes/22x23x28_7265.txt.gz) · [Maple](maple/22x23x28_rank7265_tensor.mpl.gz) |
| ⟨22,23,29⟩ | 7871 | 7851 |  | **7552** | Q | earlier sum | [JSON](../schemes/22x23x29_m7552_Q.json.gz) · [TXT](../schemes/22x23x29_7552.txt.gz) · [Maple](maple/22x23x29_rank7552_tensor.mpl.gz) |
| ⟨22,24,31⟩ | 8576 | 8608 |  | **8499** | Q | earlier sum | [JSON](../schemes/22x24x31_m8499_Q.json.gz) · [TXT](../schemes/22x24x31_8499.txt.gz) · [Maple](maple/22x24x31_rank8499_tensor.mpl.gz) |
| ⟨22,28,29⟩ | 9643 | 9593 |  | **9489** | Q | earlier sum | [JSON](../schemes/22x28x29_m9489_Q.json.gz) · [TXT](../schemes/22x28x29_9489.txt.gz) · [Maple](maple/22x28x29_rank9489_tensor.mpl.gz) |
| ⟨22,28,30⟩ | 9862 | 9890 |  | **9815** | Q | earlier sum | [JSON](../schemes/22x28x30_m9815_Q.json.gz) · [TXT](../schemes/22x28x30_9815.txt.gz) · [Maple](maple/22x28x30_rank9815_tensor.mpl.gz) |
| ⟨22,28,32⟩ | 10607 | 10545 |  | **10457** | Q | earlier sum | [JSON](../schemes/22x28x32_m10457_Q.json.gz) · [TXT](../schemes/22x28x32_10457.txt.gz) · [Maple](maple/22x28x32_rank10457_tensor.mpl.gz) |
| ⟨22,29,29⟩ | 10109 | 10102 |  | **9844** | Q | earlier sum | [JSON](../schemes/22x29x29_m9844_Q.json.gz) · [TXT](../schemes/22x29x29_9844.txt.gz) · [Maple](maple/22x29x29_rank9844_tensor.mpl.gz) |
| ⟨22,29,32⟩ | 10980 | 10980 |  | **10859** | Q | earlier sum | [JSON](../schemes/22x29x32_m10859_Q.json.gz) · [TXT](../schemes/22x29x32_10859.txt.gz) · [Maple](maple/22x29x32_rank10859_tensor.mpl.gz) |
| ⟨22,30,31⟩ | 10912 | 10940 |  | **10833** | Q | earlier sum | [JSON](../schemes/22x30x31_m10833_Q.json.gz) · [TXT](../schemes/22x30x31_10833.txt.gz) · [Maple](maple/22x30x31_rank10833_tensor.mpl.gz) |
| ⟨22,32,32⟩ | 11940 | 11940 |  | **11828** | Q | unequal blocks | [JSON](../schemes/22x32x32_m11828_Q.json.gz) · [TXT](../schemes/22x32x32_11828.txt.gz) · [Maple](maple/22x32x32_rank11828_tensor.mpl.gz) |

### Dimension 23

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨23,32,32⟩ | 12432 | 12341 |  | **12294** | Q | grouped blocks | [JSON](../schemes/23x32x32_m12294_Q.json.gz) · [TXT](../schemes/23x32x32_12294.txt.gz) · [Maple](maple/23x32x32_rank12294_tensor.mpl.gz) |

### Dimension 24

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨24,25,32⟩ | 9904 | 9916 |  | **9641** | Q | earlier sum | [JSON](../schemes/24x25x32_m9641_Q.json.gz) · [TXT](../schemes/24x25x32_9641.txt.gz) · [Maple](maple/24x25x32_rank9641_tensor.mpl.gz) |
| ⟨24,30,31⟩ | 11612 | 11624 |  | **11468** | Q | earlier sum | [JSON](../schemes/24x30x31_m11468_Q.json.gz) · [TXT](../schemes/24x30x31_11468.txt.gz) · [Maple](maple/24x30x31_rank11468_tensor.mpl.gz) |
| ⟨24,31,31⟩ | 12095 | 12095 |  | **11913** | Q | earlier sum | [JSON](../schemes/24x31x31_m11913_Q.json.gz) · [TXT](../schemes/24x31x31_11913.txt.gz) · [Maple](maple/24x31x31_rank11913_tensor.mpl.gz) |

### Dimension 25

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨25,27,32⟩ | 11170 | 11173 |  | **10744** | Q | earlier sum | [JSON](../schemes/25x27x32_m10744_Q.json.gz) · [TXT](../schemes/25x27x32_10744.txt.gz) · [Maple](maple/25x27x32_rank10744_tensor.mpl.gz) |
| ⟨25,30,32⟩ | 12401 | 12409 |  | **12222** | Q | earlier sum | [JSON](../schemes/25x30x32_m12222_Q.json.gz) · [TXT](../schemes/25x30x32_12222.txt.gz) · [Maple](maple/25x30x32_rank12222_tensor.mpl.gz) |
| ⟨25,31,32⟩ | 13011 | 12872 |  | **12674** | Q | earlier sum | [JSON](../schemes/25x31x32_m12674_Q.json.gz) · [TXT](../schemes/25x31x32_12674.txt.gz) · [Maple](maple/25x31x32_rank12674_tensor.mpl.gz) |

### Dimension 26

| Format | Lille | MMC | Previous | Here | Class | Method | Coefficients |
|---|---:|---:|---:|---:|---|---|---|
| ⟨26,27,32⟩ | 11283 | 11287 |  | **10971** | Q | earlier sum | [JSON](../schemes/26x27x32_m10971_Q.json.gz) · [TXT](../schemes/26x27x32_10971.txt.gz) · [Maple](maple/26x27x32_rank10971_tensor.mpl.gz) |
| ⟨26,31,32⟩ | 13220 | 13156 |  | **12972** | Q | earlier sum | [JSON](../schemes/26x31x32_m12972_Q.json.gz) · [TXT](../schemes/26x31x32_12972.txt.gz) · [Maple](maple/26x31x32_rank12972_tensor.mpl.gz) |
