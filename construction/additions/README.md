# Sharing intermediate sums

[Catalogue factor index](matmulcatalog-index.json) · [Alternative factor index](../addition_variants/matmulcatalog-index.json) · [Independent verifier](check.py) · [Catalogue](../../catalogue/README.md)

A schedule computes a sum once and reuses it across several linear forms. For the fewest additions here, choose the [199-addition and 4,877-addition square programs](../addition_variants/README.md) or the [297-addition rectangular program](4x4x6_m72_Q_cr297_cn786_reduced.json.gz). For a specific choice of coefficients, match the schedule to its dense file. The two indexes give the path and SHA-256 digest of every pair.

## Catalogue coefficients

Each row reproduces all U, V and W coefficients of its linked file with the same product order. The schedules work over rings with central scalars where 2 is invertible. Click an addition count to download the program.

| Format and factors | Products | Direct additions | Shared additions | U + V + W | MMC scalar ops |
|---|---:|---:|---:|---|---:|
| [⟨4,4,4⟩](../../schemes/4x4x4_m48_Q.json.gz) | 48 | 671 | [**220**](4x4x4_m48_Q_cr220_cn671_reduced.json.gz) | 66 + 60 + 94 | 62 |
| [⟨4,4,4⟩](../../schemes/4x4x4_m48_Q.json.gz) | 48 | 671 | [221](4x4x4_m48_Q_cr221_cn671_reduced.json.gz) | 67 + 60 + 94 | 66 |
| [⟨4,4,4⟩](../../schemes/4x4x4_m48_Q.json.gz) | 48 | 671 | [225](4x4x4_m48_Q_cr225_cn671_reduced.json.gz) | 69 + 61 + 95 | 100 |
| [⟨4,4,6⟩](../../schemes/variants/4x4x6_m72_Q.json.gz) | 72 | 786 | [**297**](4x4x6_m72_Q_cr297_cn786_reduced.json.gz) | 81 + 84 + 132 | 35 |
| [⟨12,12,12⟩](../../schemes/dual_blocks/12x12x12_m1038_Q.json.gz) | 1,038 | 65,492 | [**6,391**](12x12x12_m1038_Q_cr6391_cn65492_reduced.json.gz) | 2,466 + 1,439 + 2,486 | 1,578 |
| [⟨12,12,12⟩](../../schemes/dual_blocks/12x12x12_m1038_Q.json.gz) | 1,038 | 65,492 | [6,482](12x12x12_m1038_Q_cr6482_cn65492_reduced.json.gz) | 2,527 + 1,452 + 2,503 | 1,657 |
| [⟨12,12,12⟩](../../schemes/dual_blocks/12x12x12_m1038_Q.json.gz) | 1,038 | 65,492 | [7,617](12x12x12_m1038_Q_cr7617_cn65492_reduced.json.gz) | 3,214 + 1,527 + 2,876 | 3,700 |

The 221-addition program limits the longest addition chain on each side to 7, 8 and 9 respectively, compared with 13, 9 and 9 for the 220-addition program. The 6,482-addition program similarly reduces the longest chain from 104 to 39. Depth here follows the order of the stored terms.

The [Flex decoder](flex/README.md) is a separate 4×4×4 experiment. Its 96 additions cover only the output stage.

## How to read a schedule

All indices start at zero. In the [225-addition schedule](4x4x4_m48_Q_cr225_cn671_reduced.json.gz), the first helper for B is `v_fresh[0]`. It computes $s=B_{0,0}-B_{0,3}$. The 16 entries of B occupy slots 0 through 15, so $s$ goes into slot 16. The product form `v[42]` uses $-s/2$. Two other helpers, `v_fresh[5]` and `v_fresh[21]`, also use slot 16. The subtraction is counted once.

1. For each of `u` and `v`, start with the corresponding input entries in row-major order. Compute the `_fresh` rows in sequence and append each result to that side's slots. To evaluate a row, multiply the contents of each referenced slot (`index`) by its weight (`value`) and add the terms.
2. Evaluate the `u` and `v` rows using those slots. Multiply each left form by its matching right form in that order.
3. Start the output slots with the products. Append the `w_fresh` rows and evaluate the `w` rows. Here each row gives one **output** in column-major order. The dense file instead stores one W row per **product**.

## Counting and checking

A row with $s$ terms costs $s-1$ additions or subtractions. The direct count evaluates all input and output forms separately. The shared count includes each helper and each final row once. The MMC scalar count charges for every weight other than ±1 and for a separate negation when a row contains only −1 weights. These costs give upper bounds for the stated factors. They do not measure runtime.

Run `python3 construction/additions/check.py` from the repository root with Python 3.10 or later. The standard library checker verifies both indexes, expands the helper rows over the rationals, compares every factor with the linked file, recomputes the costs and checks every coefficient of the ordered product. It also checks the two Flex output maps.
