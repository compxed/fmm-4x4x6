# Shared sums for 3×5×n

[Main selections](results.csv) · [Graph costs and coefficient paths](variants.csv) · [MMC index](matmulcatalog-index.json) · [Bounds on extending a core](BOUND.md)

Each graph computes an exact ordered bilinear decomposition. Changing the bases and sharing intermediate sums affects the number of additions and the floating-point error while keeping the product count fixed. All three counts already appeared in the project's [earlier audit](../projected_grids/comparison.csv).

## Choosing a graph

Bold labels indicate the selection in the main index. D is the least common multiple of the denominators. Each scheme works over rings in which D is invertible, with central scalar coefficients.

| Format | Variant | Products | D | Additions | FP32 error | Files |
|---|---|---:|---:|---:|---:|---|
| ⟨3,5,17⟩ | **Smaller denominator** | 190 | 6 | 975 | 2.29e-06 | [Graph](graphs/3x5x17_190_denominator.json.gz) · [JSON](../../schemes/linear_graphs/3x5x17_m190_Q.json.gz) · [TXT](../../schemes/linear_graphs/3x5x17_190.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/3x5x17_rank190_tensor.mpl.gz) |
| ⟨3,5,17⟩ | Fewer additions | 190 | 60 | 960 | 2.71e-06 | [Graph](graphs/3x5x17_190_additions.json.gz) · [JSON](../../schemes/linear_graphs/additions/3x5x17_m190_Q.json.gz) · [TXT](../../schemes/linear_graphs/additions/3x5x17_190.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/additions/3x5x17_rank190_tensor.mpl.gz) |
| ⟨3,5,17⟩ | Lower measured error | 190 | 60 | 1,092 | 1.4e-06 | [Graph](graphs/3x5x17_190_accuracy.json.gz) · [JSON](../../schemes/linear_graphs/accuracy/3x5x17_m190_Q.json.gz) · [TXT](../../schemes/linear_graphs/accuracy/3x5x17_190.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/accuracy/3x5x17_rank190_tensor.mpl.gz) |
| ⟨3,5,21⟩ | Earlier coefficients | 233 | 60 | 1,325 | 2.95e-05 | [Graph](graphs/3x5x21_233_reference.json.gz) · [JSON](../../construction/pair_reductions/inner/3x5x21_m233_Q.json.gz) |
| ⟨3,5,21⟩ | **Fewer additions** | 233 | 60 | 1,193 | 2.49e-06 | [Graph](graphs/3x5x21_233_additions.json.gz) · [JSON](../../schemes/linear_graphs/3x5x21_m233_Q.json.gz) · [TXT](../../schemes/linear_graphs/3x5x21_233.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/3x5x21_rank233_tensor.mpl.gz) |
| ⟨3,5,21⟩ | Lower measured error | 233 | 60 | 1,349 | 1.57e-06 | [Graph](graphs/3x5x21_233_accuracy.json.gz) · [JSON](../../schemes/linear_graphs/accuracy/3x5x21_m233_Q.json.gz) · [TXT](../../schemes/linear_graphs/accuracy/3x5x21_233.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/accuracy/3x5x21_rank233_tensor.mpl.gz) |
| ⟨3,5,23⟩ | **Fewer additions** | 255 | 6 | 1,233 | 1.89e-06 | [Graph](graphs/3x5x23_255_additions.json.gz) · [JSON](../../schemes/linear_graphs/3x5x23_m255_Q.json.gz) · [TXT](../../schemes/linear_graphs/3x5x23_255.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/3x5x23_rank255_tensor.mpl.gz) |
| ⟨3,5,23⟩ | Lower measured error | 255 | 6 | 1,369 | 1.28e-06 | [Graph](graphs/3x5x23_255_accuracy.json.gz) · [JSON](../../schemes/linear_graphs/accuracy/3x5x23_m255_Q.json.gz) · [TXT](../../schemes/linear_graphs/accuracy/3x5x23_255.txt.gz) · [Maple](../../catalogue/maple/linear_graphs/accuracy/3x5x23_rank255_tensor.mpl.gz) |

At width 17 the selected coefficients have D = 6, so using them requires only 2 and 3 to be invertible. Saving another 15 additions raises D to 60 and also requires 5 to be invertible. At widths 21 and 23 the main selection minimizes additions among the graphs shown. The accuracy variants use more additions and produced smaller errors on the sample below.

For width 21, the largest absolute weight decreases from 24 to 5. There are 3,138 nonzero coefficients in the selected scheme versus 2,743 in the earlier one. Independent evaluation of every sum would take 2,609 additions versus 2,214. Sharing sums gives 1,193 versus 1,325, so the evaluation order matters.

## Inputs and changes of basis

For the additions and accuracy variants, concatenate two products sharing the same left input. Split the right input by columns, use zero padding outside each block and place each output in the corresponding columns.

| Width | Blocks | Product counts |
|---|---|---|
| 17 | [14](../../schemes/rectangular_windows/3x5x14_154.txt.gz) + [3](https://fmm.univ-lille.fr/3x3x5.html) | 154 + 36 = 190 |
| 21 | [14](../../schemes/rectangular_windows/3x5x14_154.txt.gz) + [7](https://fmm.univ-lille.fr/3x5x7.html) | 154 + 79 = 233 |
| 23 | [16](../../schemes/rectangular_windows/3x5x16_176.txt.gz) + [7](https://fmm.univ-lille.fr/3x5x7.html) | 176 + 79 = 255 |

The wider blocks come from Bartosz Paprzycki's [rectangular windows](../rectangular_windows/README.md). The smaller blocks come from the linked pages in Alexandre Sedoglavic's Lille collection, which give the original references. For width 3, exchange the ordinary left and output coefficient matrices of ⟨3,3,5⟩ and transpose the right one. Every product still multiplies the left form by the right form, in that order. The width 17 selection reuses the [earlier denominator-6 coefficients](../cyclic_cuts/seeds/3x5x17_190Q.json.gz). The comparison at width 21 uses [this existing block](../pair_reductions/inner/3x5x21_m233_Q.json.gz).

Read the three matrices of each term in cyclic order U, V, Wᵀ. A step `[i,s,t,d]` in [basis.json](basis.json) adds d times column s to column t of factor i and subtracts d times row t from row s of the following factor, modulo three. Indices start at zero. These paired shears cancel on the shared index. The checker reverses them and compares the recovered blocks across all six variants.

## How to read the graphs

Each compressed JSON graph contains three maps. The first two take row-major entries of the inputs to the left and right operands. Multiply corresponding operands in order. The third map takes these products to entries of the ordinary output in row-major order. MMC stores the output weights in column-major order.

A map contains the number of inputs, a list of intermediate sums and a list of output sums. Each sum is a list of pairs `[source, weight]`. Inputs are numbered from zero. Each intermediate result gets the next index. A sum of s terms costs s−1 additions or subtractions. Counts exclude multiplication by scalar constants and operations inside block products. There is no claim of minimum addition count.

## Verification and measurement

Run `python3 construction/linear_graphs/check.py` from the repository root. This uses the standard library, expands the maps over the rationals, checks every coefficient and addition count, compares the available encodings and verifies the matrix multiplication identities independently of the search.

The optional [FP32 measurement](measure.py) requires NumPy. Run `python3 construction/linear_graphs/measure.py` on CPU. For each width the script generates eight independent pairs of Gaussian matrices, rounded to FP32, with 64 × 64 blocks. It evaluates one level of each graph. The error is the Frobenius norm of the difference from an FP64 product of the same inputs divided by the norm of that reference, aggregated over the eight pairs. The classical FP32 result was about 3.21e-7 for each width. Results depend on the machine and BLAS implementation. This experiment measures numerical error only.
