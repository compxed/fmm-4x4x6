# Shared sums for square matrix products

[MMC schedule index](matmulcatalog-index.json) · [Independent verifier](check.py) · [Main catalogue](../../catalogue/README.md)

An addition schedule computes a linear combination once and reuses it in several places. The two schedules below preserve every entry of the original U, V and W matrices, including product order. They work with central scalars in any ring where 2 is invertible.

| Format | Products | Direct additions | With sharing | Saved | Files |
|---|---:|---:|---:|---:|---|
| ⟨4,4,4⟩ | 48 | 671 | **225** | 446 | [Schedule](4x4x4_m48_Q_cr225_cn671_reduced.json.gz) · [Dense factors](../../schemes/4x4x4_m48_Q.json.gz) |
| ⟨12,12,12⟩ | 1,038 | 65,492 | **7,617** | 57,875 | [Schedule](12x12x12_m1038_Q_cr7617_cn65492_reduced.json.gz) · [Dense factors](../../schemes/dual_blocks/12x12x12_m1038_Q.json.gz) |

## How to read a schedule

All indices start at zero. In the 4×4×4 schedule, the first helper for B is `v_fresh[0]`. It computes $s=B_{0,0}-B_{0,3}$. The 16 entries of B occupy slots 0 through 15, so $s$ goes into slot 16. The product form `v[42]` uses $-s/2$. Two other helpers, `v_fresh[5]` and `v_fresh[21]`, also use slot 16. The subtraction is counted once.

1. For each of `u` and `v`, start with the corresponding input entries in row-major order. Compute the `_fresh` rows in sequence and append each result to that side's slots. To evaluate a row, multiply the contents of each referenced slot (`index`) by its weight (`value`) and add the terms.
2. Evaluate the `u` and `v` rows using those slots. Multiply each left form by its matching right form in that order.
3. Start the output slots with the products. Append the `w_fresh` rows and evaluate the `w` rows. Here each row gives one **output** in column-major order. The dense file instead stores one W row per **product**.

## Counting and checking

A row with $s$ terms costs $s-1$ additions or subtractions. The direct count evaluates all input and output forms separately. The shared count includes every helper once and each final row once. Scalar weights, signs and memory operations are excluded. The counts give upper bounds for these factors. Runtime and floating-point error depend on the implementation.

| Format | Left forms | Right forms | Output sums |
|---|---:|---:|---:|
| ⟨4,4,4⟩ | 69 | 61 | 95 |
| ⟨12,12,12⟩ | 3,214 | 1,527 | 2,876 |

Run `python3 construction/additions/check.py` from the repository root with Python 3.10 or later. The checker uses only the standard library. It verifies the hashes, expands the helper rows over the rationals, compares every factor with the original file and recomputes both costs. It clears denominators and checks every coefficient of the ordered matrix product with integer arithmetic.
