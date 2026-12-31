# Balancing coefficients at fixed product count

[Results, hashes and input paths](results.csv) · [MMC index](matmulcatalog-index.json) · [Exact transformations](operations.json.gz) · [Replay](rebuild.py) · [Independent verifier](../../verify.py)

A change of basis acts on two adjacent factors at once. Fewer nonzero coefficients can make one form cheaper while introducing extra scalar multiplications elsewhere. We kept changes that improve at least one of the six measures below, with no increase in any of them. The new common denominator must divide the old one. The number of ordered bilinear products and the coefficient class stay fixed.

## Examples

| Format | Products | Nonzeros before → after | Scalings before → after | Common denominator before → after |
|---|---:|---:|---:|---:|
| [3×4×9](../../schemes/balanced/3x4x9_m80_Q.json.gz) | 80 | 1,226 → 1,225 | 343 → 333 | 6 → 6 |
| [4×4×16](../../schemes/balanced/4x4x16_m182_Q.json.gz) | 182 | 6,995 → 6,660 | 2,680 → 2,543 | 24 → 24 |
| [5×8×19](../../schemes/balanced/5x8x19_m526_Q.json.gz) | 526 | 17,693 → 16,441 | 2,921 → 2,613 | 468,720 → 84 |
| [6×11×29](../../schemes/balanced/6x11x29_m1185_Q.json.gz) | 1,185 | 77,774 → 77,057 | 3,370 → 3,370 | 4 → 4 |
| [6×21×29](../../schemes/balanced/6x21x29_m2155_Q.json.gz) | 2,155 | 200,398 → 174,639 | 2,743 → 2,741 | 8 → 8 |
| [8×8×11](../../schemes/balanced/8x8x11_m471_Q.json.gz) | 471 | 10,051 → 10,036 | 185 → 185 | 2 → 2 |
| [19×20×28](../../schemes/balanced/19x20x28_m5761_Q.json.gz) | 5,761 | 1,327,663 → 354,266 | 30,832 → 15,347 | 311,040 → 2,880 |

The input is the [earlier selection](https://github.com/compxed/fmm-4x4x6/tree/a2a2c75d87e7230f66d44634d4ad037ad9a61002). The transformation log records the selected sequence for each format, including the optimized ternary variants and the individual term scalings for 5×7×13 and 7×8×11. Each CSV row identifies the original JSON and its digest. Original construction files retain their paths.

## Operations

Use zero-based indices. View the factors as the coefficient matrices of the trilinear form, in cyclic order U, V, Wᵀ. A step refers to one of these three factors by its axis a. All arithmetic is rational.

* **S a i j t** adds t times row j to row i of factor a in every term. In the preceding factor, subtract t times column i from column j. The two changes cancel in the contraction.
* **F a i j t s** uses terms i and j with factors satisfying t Aᵢ + s Aⱼ = 0 on axis a. In cyclic order, replace Bᵢ by Bᵢ + t Bⱼ and Cⱼ by Cⱼ + s Cᵢ. The extra term is (t Aᵢ + s Aⱼ) ⊗ Bⱼ ⊗ Cᵢ, which vanishes.
* **T i x y** scales the three factors of term i by x, y and 1/(xy). Each tensor product stays unchanged.

In 6×11×29 the single step `S 0 5 2 1` saves 717 nonzeros. In 8×8×11 the step `S 2 2 5 -1` saves 15. For 6×21×29 we searched subsets of the candidate changes and then varied their order and signs. Comparing the scaling cost with the starting value lets a later step use savings from an earlier step. The selected sequence has 19 basis changes.

## Measures

* D is the least common multiple of reduced denominators. H is the largest absolute coefficient. Read both as exact values.
* NNZ counts nonzero entries. NU counts entries outside {0, ±1}. FR counts nonintegral entries.
* S counts scalar multiplications under the cheaper of two evaluation rules. First, group contributions of equal magnitude in each row of U and V and each column of the stored output weights. Each distinct nonzero magnitude other than 1 costs one scaling per group. Second, move the common absolute value of each uniform input factor to its output weights before grouping. Signs are free. The priority flag marks simultaneous decreases in D, NNZ and S.

S is a cost estimate for these rules. Measured execution time, rounding error and operation counts for separately optimized addition plans require their own tests. The [7×11×12 addition plans](../six_pairs/README.md) refer to the original coefficient files.

## Reproduction

Run from the repository root with Python 3.10 or later. The reconstruction checks each source digest and the resulting uncompressed JSON. Omit the formats for the whole release. Add `--out DIR` to save the JSON files.

~~~sh
python3 construction/balanced/rebuild.py 3x4x9 6x21x29
python3 construction/encode_blocks.py 3x4x9 6x21x29
python3 verify.py schemes/balanced/3x4x9_m80_Q.json.gz
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --balanced-mmc --kernel /tmp/fmm-check --jobs 3
~~~

Use `--balanced` in place of `--balanced-mmc` to check the JSON, TXT and Maple encodings. The verifier expands the ordered bilinear identity independently of the transformation log. Results include SHA-256 for the compressed JSON and for each uncompressed encoding. [SHA256SUMS](../../SHA256SUMS) covers the stored files.
