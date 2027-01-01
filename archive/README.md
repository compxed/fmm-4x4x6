# Archived matrix multiplication schemes

[Active catalogue](../catalogue/README.md) · [Archived results](results.csv) · [Original entries and credits](entries.json) · [Previous catalogue](https://github.com/compxed/fmm-4x4x6/tree/f69b65c6597cc4c811cc0a0b88ddd76384a38643)

These schemes left the active catalogue on 31 December 2026. The files retain their original paths because earlier release indexes and block constructions use them. The active catalogue and root MMC index exclude these coefficient sets.

On 1 January 2027 three formats returned with [rectangular cyclic windows](../construction/rectangular_windows/README.md). Their current schemes use [858 products for ⟨7,9,22⟩](../schemes/rectangular_windows/7x9x22_m858_Q.json.gz), [1,261 for ⟨8,10,26⟩](../schemes/rectangular_windows/8x10x26_m1261_Q.json.gz) and [1,425 for ⟨8,10,29⟩](../schemes/rectangular_windows/8x10x29_m1425_Q.json.gz). The [composition for ⟨7,13,17⟩](../schemes/window_derivatives/7x13x17_m1006_Q.json.gz) also returned to the active catalogue with 1,006 products. The table below preserves the earlier entries.

Run the following commands from the repository root. The archive is also covered by `--history`.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --archive --kernel /tmp/fmm-check --jobs 3
~~~

For JSON only, use `--archive-mmc`. The denominator column gives the least common multiple of the coefficient denominators.

| Format | Products | Class | Denominator | Coefficients |
|---|---:|---|---:|---|
| ⟨6,8,17⟩ | **539** | Q | 468720 | [JSON](../schemes/6x8x17_m539_Q.json.gz) · [TXT](../schemes/6x8x17_539.txt.gz) · [Maple](../catalogue/maple/6x8x17_rank539_tensor.mpl.gz) |
| ⟨7,9,22⟩ | **894** | Q | 144 | [JSON](../schemes/7x9x22_m894_Q.json.gz) · [TXT](../schemes/7x9x22_894.txt.gz) · [Maple](../catalogue/maple/7x9x22_rank894_tensor.mpl.gz) |
| ⟨7,13,17⟩ | **1022** | Q | 4 | [JSON](../schemes/7x13x17_m1022_Q.json.gz) · [TXT](../schemes/7x13x17_1022.txt.gz) · [Maple](../catalogue/maple/7x13x17_rank1022_tensor.mpl.gz) |
| ⟨8,10,26⟩ | **1312** | Q | 2812320 | [JSON](../schemes/8x10x26_m1312_Q.json.gz) · [TXT](../schemes/8x10x26_1312.txt.gz) · [Maple](../catalogue/maple/8x10x26_rank1312_tensor.mpl.gz) |
| ⟨8,10,29⟩ | **1458** | Q | 2812320 | [JSON](../schemes/8x10x29_m1458_Q.json.gz) · [TXT](../schemes/8x10x29_1458.txt.gz) · [Maple](../catalogue/maple/8x10x29_rank1458_tensor.mpl.gz) |
| ⟨11,34,36⟩ | **7643** | Q | 4 | [JSON](../schemes/11x34x36_m7643_Q.json.gz) · [TXT](../schemes/11x34x36_7643.txt.gz) · [Maple](../catalogue/maple/11x34x36_rank7643_tensor.mpl.gz) |
| ⟨11,35,35⟩ | **7655** | Q | 8 | [JSON](../schemes/11x35x35_m7655_Q.json.gz) · [TXT](../schemes/11x35x35_7655.txt.gz) · [Maple](../catalogue/maple/11x35x35_rank7655_tensor.mpl.gz) |
| ⟨11,35,36⟩ | **7806** | Q | 4 | [JSON](../schemes/11x35x36_m7806_Q.json.gz) · [TXT](../schemes/11x35x36_7806.txt.gz) · [Maple](../catalogue/maple/11x35x36_rank7806_tensor.mpl.gz) |
| ⟨11,36,36⟩ | **7943** | Q | 720 | [JSON](../schemes/11x36x36_m7943_Q.json.gz) · [TXT](../schemes/11x36x36_7943.txt.gz) · [Maple](../catalogue/maple/11x36x36_rank7943_tensor.mpl.gz) |
| ⟨12,17,35⟩ | **4127** | Q | 24 | [JSON](../schemes/12x17x35_m4127_Q.json.gz) · [TXT](../schemes/12x17x35_4127.txt.gz) · [Maple](../catalogue/maple/12x17x35_rank4127_tensor.mpl.gz) |
| ⟨12,34,35⟩ | **7899** | Q | 4 | [JSON](../schemes/12x34x35_m7899_Q.json.gz) · [TXT](../schemes/12x34x35_7899.txt.gz) · [Maple](../catalogue/maple/12x34x35_rank7899_tensor.mpl.gz) |
| ⟨12,34,36⟩ | **8030** | Q | 4 | [JSON](../schemes/12x34x36_m8030_Q.json.gz) · [TXT](../schemes/12x34x36_8030.txt.gz) · [Maple](../catalogue/maple/12x34x36_rank8030_tensor.mpl.gz) |
| ⟨16,18,20⟩ | **3294** | Q | 2 | [JSON](../schemes/16x18x20_m3294_Q.json) · [TXT](../schemes/16x18x20_3294.txt) · [Maple](../catalogue/maple/16x18x20_rank3294_tensor.mpl) |
| ⟨16,18,35⟩ | **5641** | Q | 12 | [JSON](../schemes/16x18x35_m5641_Q.json.gz) · [TXT](../schemes/16x18x35_5641.txt.gz) · [Maple](../catalogue/maple/16x18x35_rank5641_tensor.mpl.gz) |
| ⟨16,29,36⟩ | **9016** | Q | 360 | [JSON](../schemes/16x29x36_m9016_Q.json.gz) · [TXT](../schemes/16x29x36_9016.txt.gz) · [Maple](../catalogue/maple/16x29x36_rank9016_tensor.mpl.gz) |
| ⟨19,22,31⟩ | **7088** | Q | 23760 | [JSON](../schemes/19x22x31_m7088_Q.json.gz) · [TXT](../schemes/19x22x31_7088.txt.gz) · [Maple](../catalogue/maple/19x22x31_rank7088_tensor.mpl.gz) |
| ⟨20,24,31⟩ | **8020** | Q | 8 | [JSON](../schemes/20x24x31_m8020_Q.json.gz) · [TXT](../schemes/20x24x31_8020.txt.gz) · [Maple](../catalogue/maple/20x24x31_rank8020_tensor.mpl.gz) |
| ⟨21,27,27⟩ | **8248** | Q | 1123402896 | [JSON](../schemes/variants/21x27x27_m8248_Q.json.gz) · [TXT](../schemes/variants/21x27x27_8248.txt.gz) · [Maple](../catalogue/maple/variants/21x27x27_rank8248_tensor.mpl.gz) |
| ⟨22,28,30⟩ | **9815** | Q | 1425600 | [JSON](../schemes/rebuilt/22x28x30_m9815_Q.json.gz) · [TXT](../schemes/rebuilt/22x28x30_9815.txt.gz) · [Maple](../catalogue/maple/rebuilt/22x28x30_rank9815_tensor.mpl.gz) |
