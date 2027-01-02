# Square products with alternative coefficients

[MMC index](matmulcatalog-index.json) · [Independent verifier](../additions/check.py) · [Schedules for the original coefficients](../additions/README.md) · [FP32 results](sample_fp32.csv)

These schedules evaluate the same ordered matrix products as the catalogue. They use different dense coefficient matrices. Each program in a section below expands exactly to the factors linked in that section. The formulas work with central scalars in any ring where 2 is invertible.

## 4×4×4

[Dense factors](4x4x4_m48_Q_factors.json.gz) · [199-addition schedule](4x4x4_m48_Q_cr199_cn596_reduced.json.gz)

Starting from the [four-edge cycle](../block_reductions/cycle.py) at t = 1, change bases along the three axes, rotate the factors and balance their scales by powers of two. The 48 ordered products take 596 additions if each form is evaluated separately. Sharing sums gives **55 + 55 + 89 = 199** additions. Choosing signs and powers of two for the intermediate sums reduces the MMC scalar count from 88 to **25** while retaining all input and output forms.

## 12×12×12

[Dense factors](12x12x12_m1038_Q_factors.json.gz) · [Source construction](../dual_blocks/README.md)

The [unequal blocks](../dual_blocks/README.md#unequal-blocks) give 24 × 40 + 2 × 30 + 18 = **1,038 ordered products**. Use the same inner multiplication for the 24 groups of size ⟨6,3,3⟩. The two output maps act on separate factors, so they commute. Applying the shared map first in the transposed circuit reduces its number of copies from 24 to eight.

The resulting dense forms take 42,424 additions when evaluated separately. Each link in the first column opens a complete program. Depth is the longest chain of binary additions on each side, reading the terms in their stored order.

| Additions | U + V + W | MMC scalar ops | Depth U, V, W | Median FP32 error |
|---:|---|---:|---|---:|
| [**4,877**](12x12x12_m1038_Q_cr4877_cn42424_reduced.json.gz) | 1,303 + 1,263 + 2,311 | 792 | 46, 23, 67 | 1.567 × 10⁻⁶ |
| [4,894](12x12x12_m1038_Q_cr4894_cn42424_reduced.json.gz) | 1,303 + 1,263 + 2,328 | 727 | 46, 23, 26 | 7.756 × 10⁻⁷ |
| [4,902](12x12x12_m1038_Q_cr4902_cn42424_reduced.json.gz) | 1,320 + 1,266 + 2,316 | 801 | 19, 18, 25 | 9.861 × 10⁻⁷ |
| [4,914](12x12x12_m1038_Q_cr4914_cn42424_reduced.json.gz) | 1,320 + 1,266 + 2,328 | **717** | 19, 18, 26 | 7.416 × 10⁻⁷ |
| [4,952](12x12x12_m1038_Q_cr4952_cn42424_reduced.json.gz) | 1,343 + 1,281 + 2,328 | 764 | 13, 13, 26 | 7.227 × 10⁻⁷ |
| [5,584](12x12x12_m1038_Q_cr5584_cn42424_reduced.json.gz) | 1,930 + 1,326 + 2,328 | 1,572 | 10, 11, 26 | 7.117 × 10⁻⁷ |

## FP32 comparison

The **4,894** program keeps both input circuits of the 4,877 program. Spending 17 additional sums on the output reduces its depth from 67 to 26. The relative error fell on 8,181 of 8,192 input pairs. The **4,914** program keeps this output circuit and shortens the input paths. It has the lowest scalar count in this table.

The [optional NumPy experiment](sample_fp32.py) uses a fixed random seed and independent standard normal inputs rounded to FP32. It sums positive unit terms, subtracts negative unit terms and adds the remaining weighted terms. The [CSV](sample_fp32.csv) reports relative Frobenius errors against the product of those same inputs in FP64. These are sample statistics. Performance and rounding error depend on the evaluation order and implementation.

## Finding and checking the circuits

Two forms that differ by a sign and a power of two can share a helper. To find new helpers, consider repeated directions of x ± y, 2x ± y and x ± 2y. If a third direction is a weighted sum of two available forms, it costs one addition. For the output map, search in the transposed direction and reverse the circuit. With all inputs used, transposing a linear circuit from 144 inputs and 1,038 outputs to 1,038 inputs and 144 outputs adds 894 sums. The number of edges stays fixed and 894 fewer vertices are inputs.

Scaling an intermediate result by a nonzero factor requires dividing every weight that reads it by the same factor. This preserves the final forms. Here the allowed scales are signed powers of two. The [checker](../additions/check.py) expands each circuit using exact arithmetic. See the [counting rules and verification command](../additions/README.md#counting-and-checking).
