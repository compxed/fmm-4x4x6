# Grouped 2x3x4 products

[Full catalogue](../../catalogue/README.md) · [Results and checksums](results.csv) · [MMC index](matmulcatalog-index.json) · [Input credits](../../SOURCES.md#grouped-2x3x4-products)

## Schemes

These eleven upper bounds use ordered bilinear products. Every selected scheme has least common coefficient denominator 4, so it works over any unital ring in which 2 is invertible. This includes matrix blocks. The counts measure bilinear products only. Priority and optimality remain open.

| Format | Products | Inner product counts | Coefficients |
|:--|--:|:--|:--|
| ⟨11,32,35⟩ | **7008** | 2 × 647 + 2 × 734 + 4 × 311 + 7 × 378 + 356 | [JSON](../../schemes/11x32x35_m7008_Q.json.gz) · [TXT](../../schemes/11x32x35_7008.txt.gz) · [Maple](../../catalogue/maple/11x32x35_rank7008_tensor.mpl.gz) |
| ⟨11,32,36⟩ | **7118** | 2 × 647 + 2 × 734 + 4 × 333 + 8 × 378 | [JSON](../../schemes/11x32x36_m7118_Q.json.gz) · [TXT](../../schemes/11x32x36_7118.txt.gz) · [Maple](../../catalogue/maple/11x32x36_rank7118_tensor.mpl.gz) |
| ⟨11,34,36⟩ | **7643** | 2 × 712 + 2 × 734 + 3 × 372 + 7 × 429 + 296 + 336 | [JSON](../../schemes/11x34x36_m7643_Q.json.gz) · [TXT](../../schemes/11x34x36_7643.txt.gz) · [Maple](../../catalogue/maple/11x34x36_rank7643_tensor.mpl.gz) |
| ⟨11,35,35⟩ | **7684** | 712 + 776 + 656 + 710 + 3 × 372 + 7 × 429 + 333 + 378 | [JSON](../../schemes/11x35x35_m7684_Q.json.gz) · [TXT](../../schemes/11x35x35_7684.txt.gz) · [Maple](../../catalogue/maple/11x35x35_rank7684_tensor.mpl.gz) |
| ⟨11,35,36⟩ | **7806** | 2 × 712 + 2 × 776 + 3 × 372 + 7 × 429 + 333 + 378 | [JSON](../../schemes/11x35x36_m7806_Q.json.gz) · [TXT](../../schemes/11x35x36_7806.txt.gz) · [Maple](../../catalogue/maple/11x35x36_rank7806_tensor.mpl.gz) |
| ⟨11,36,36⟩ | **7944** | 2 × 712 + 2 × 800 + 4 × 372 + 8 × 429 | [JSON](../../schemes/11x36x36_m7944_Q.json.gz) · [TXT](../../schemes/11x36x36_7944.txt.gz) · [Maple](../../catalogue/maple/11x36x36_rank7944_tensor.mpl.gz) |
| ⟨12,32,35⟩ | **7340** | 2 × 734 + 2 × 674 + 12 × 378 − 12 | [JSON](../../schemes/12x32x35_m7340_Q.json.gz) · [TXT](../../schemes/12x32x35_7340.txt.gz) · [Maple](../../catalogue/maple/12x32x35_rank7340_tensor.mpl.gz) |
| ⟨12,34,35⟩ | **7899** | 2 × 776 + 2 × 800 + 327 + 6 × 429 + 378 + 4 × 367 | [JSON](../../schemes/12x34x35_m7899_Q.json.gz) · [TXT](../../schemes/12x34x35_7899.txt.gz) · [Maple](../../catalogue/maple/12x34x35_rank7899_tensor.mpl.gz) |
| ⟨12,34,36⟩ | **8030** | 2 × 800 + 2 × 734 + 10 × 429 + 2 × 336 | [JSON](../../schemes/12x34x36_m8030_Q.json.gz) · [TXT](../../schemes/12x34x36_8030.txt.gz) · [Maple](../../catalogue/maple/12x34x36_rank8030_tensor.mpl.gz) |
| ⟨12,35,35⟩ | **8070** | 800 + 776 + 738 + 710 + 10 × 429 + 2 × 378 | [JSON](../../schemes/12x35x35_m8070_Q.json.gz) · [TXT](../../schemes/12x35x35_8070.txt.gz) · [Maple](../../catalogue/maple/12x35x35_rank8070_tensor.mpl.gz) |
| ⟨16,26,35⟩ | **8028** | 2 × 810 + 2 × 781 + 3 × 388 + 7 × 430 + 2 × 336 | [JSON](../../schemes/16x26x35_m8028_Q.json.gz) · [TXT](../../schemes/16x26x35_8028.txt.gz) · [Maple](../../catalogue/maple/16x26x35_rank8028_tensor.mpl.gz) |

All file paths in the CSV files and MMC index are relative to the repository root. The JSON arrays use dense rows for the input forms and column-major order for the output update. The TXT files store all three factors in row-major order. Maple uses the transpose of the output matrix. The [encoding conventions](../../README.md#coefficient-conventions) give the full details. The `sha256` column hashes compressed JSON. The columns `json_sha256`, `txt_sha256` and `maple_sha256` hash uncompressed bytes.

## Construction

Each [plan](plans.json) starts with [20 terms for ⟨2,3,4⟩](../coordinates/blocks/seeds/2x3x4_20.txt). Change dual bases and shorten the relevant boundary blocks. Four pairs have proportional left input forms, so each pair can use one wider product. This leaves 16 calls, four grouped and twelve single. The [block counts](blocks.json) list the sizes and multiplicities of the [24 inner schemes](inner.csv). Each term can be rescaled by three nonzero scalars whose product is one.

The [component code](components.py) expands the ⟨5,9,12⟩ plan using a 36×36 dual basis. The cost is 8 × 15 + 4 × 23 + 4 × 40 = 372 products. Grouping proportional factors gives ⟨6,11,18⟩ in 7 × 54 + 9 × 40 = 738 and ⟨8,9,9⟩ in 26 × 15 + 40 = 430. The other blocks come from reindexed inputs, shortened Strassen products and tensor products. The [dependency list](dependencies.csv) maps each inner product to its [source files](sources.csv).

## Twelve eliminations

For ⟨12,32,35⟩, work first in the order ⟨12,35,32⟩ with block widths 6, 12, 8. The initial expansion costs 2 × 734 + 2 × 674 + 12 × 378 = 7352. A direct elimination removes four products. Swapping coordinates 0 and 11 of the length-12 axis in all twelve single ⟨6,12,8⟩ blocks before assembly exposes twelve disjoint triples. Each triple can be replaced by two terms, giving **7352 − 12 = 7340**.

[The certificate](elimination.json) numbers terms from zero after restoring the final axis order, before elimination and rescaling, with the swap already applied. Four triples have the same V up to sign and eight have the same W up to sign. Each has a signed dependency on U. For example, V₃₄₆₄ = V₃₈₄₂ = V₄₅₉₈ and U₃₄₆₄ = U₄₅₉₈ − U₃₈₄₂. Subtract W₃₄₆₄ from W₃₈₄₂, add it to W₄₅₉₈ and delete term 3464. The rebuild checks all twelve relations and verifies that replaying them gives exactly the same coefficients as the dependency search.

[Three alternatives](alternatives.csv) preserve the [initial expansion](alternatives/12x32x35_m7352_Q.json.gz), the [7348-term reduction](alternatives/12x32x35_m7348_Q_simple.json.gz) and a [second 7340-term solution](alternatives/12x32x35_m7340_Q_swap6.json.gz) swapping coordinates 6 and 11. The main catalogue counts only one solution per format.

## Reproduction

From the repository root, use Python 3.10 or later. No network access or third-party Python packages are needed.

~~~sh
python3 construction/grouped_234/rebuild.py --jobs 3
python3 construction/grouped_234/rebuild.py 12x32x35
~~~

The first command validates all 26 input digests, reconstructs the 24 inner schemes and the 14 expanded schemes, then compares them byte for byte after decompression. The second isolates the four versions of ⟨12,32,35⟩ after checking the inner schemes. Use `--out regenerated` to write fresh JSON files to a new directory. To regenerate and compare the selected TXT and Maple files, run the following command.

~~~sh
python3 construction/encode_blocks.py 11x32x35 11x32x36 11x34x36 11x35x35 11x35x36 11x36x36 12x32x35 12x34x35 12x34x36 12x35x35 16x26x35
~~~

## Independent verification

The [verifier](../../verify.py) imports no construction code. It reads the coefficients and checks every ordered tensor entry against matrix multiplication. It checks 2,098,922,985 equations per encoding, or 6,296,768,955 across the 33 selected files. The optional [C++ accelerator](../../verify_kernel.cpp) checks integer residues with a rigorous bound. Omit `--kernel /tmp/fmm-check` for the Python implementation.

~~~sh
g++ -O3 -std=c++17 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --grouped-234 --kernel /tmp/fmm-check --jobs 3
python3 verify.py --grouped-234-mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --grouped-234-extras --kernel /tmp/fmm-check --jobs 3
~~~

The commands check all three encodings, the eleven JSON files alone, and the 24 inner schemes plus all three encodings of the three alternatives, respectively.
