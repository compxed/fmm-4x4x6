# Two periods and paired cuts

[Original 51 schemes and checksums](results.csv) · [Current selections](../../catalogue/by_method.md#two-periods-and-paired-cuts) · [MMC index](matmulcatalog-index.json) · [Plans](plans.json) · [Independent verifier](../../verify.py)

The [four cyclic families](../cyclic_families/README.md) extend the search to longer periods. The current ⟨4,7,27⟩ scheme uses [540 products](../../schemes/4x7x27_m540_ZT.json.gz). The [541-product scheme](../../schemes/4x7x27_m541_ZT.json.gz) remains part of this release for reproducibility.

This release adds 22 formats and lowers the product count for 29 others. Of the 51 schemes, 37 have coefficients in {−1, 0, 1} and 14 use rational coefficients. The common denominator in the CSV must be invertible. Every multiplication takes its left input from A and its right input from B.

**For every positive n, multiplying a 3 × 12 matrix by a 12 × n matrix takes at most 25n + 42 products over ℤ[1/2].** The [finite proof](#all-positive-widths) uses 12 explicit blocks. The [generator](family.py) gives a decomposition for any n and can export all three coefficient arrays.

In [results.csv](results.csv), `sha256` hashes the compressed JSON file. The three format-specific hashes cover the uncompressed JSON, TXT and Maple contents. [SHA256SUMS](../../SHA256SUMS) covers files as stored.

## Two periods

The [cyclic scheme](../../CYCLIC.md) uses two indices. Allow them to return to their starting labels after different numbers of advances. Choose k divisible by a + 1 and ℓ divisible by b + 1. Orient the axes so that k ≤ ℓ. For a full cycle, n = k + ℓ. Advance both indices together for k steps, then advance only the second for ℓ − k steps.

A joint step contributes at most (a + 1)(b + 1) − 2 products. On a single step, each of the a groups has a common left form and b + 1 right forms with sum zero. Subtract the last output weight from the others to use b products per group. The resulting count is bounded by

$$
k(ab+a+b-1)+(\ell-k)ab=ab(k+\ell)-(a-1)(b-1)k.
$$

* [⟨4,7,31⟩](../../schemes/4x7x31_m598_ZT.json.gz) has periods 15 and 16. The count is 15 × 38 + 28 = **598**. Adding a single column gives [⟨4,7,32⟩ in **626**](../../schemes/4x7x32_m626_ZT.json.gz).
* [⟨3,12,25⟩](../../schemes/3x12x25_m636_ZT.json.gz) has periods 12 and 13. The count is 12 × 50 + 36 = **636**.

The [plans](plans.json) specify five full cycles, 18 two-period cuts, three paired cuts and 25 block sums for the catalogue. They also specify four wider blocks used in the proof below. All positions and axes in this file are zero-based. The [reconstruction](rebuild.py) restores the orientation of each product and compares the three arrays entry by entry with the published JSON.

* **Two-period cuts.** Keep the positions in P and Q. A step with both positions active uses two columns. One active position gives one column and an inactive step gives none. Thus the width is |P| + |Q|. The [generator](cycles.py) groups the projected terms by their two endpoint labels, accounting for wraparound.
* **Paired cuts.** Start with k pairs of columns from the equal-period scheme. For a pair in X only, drop the left input column and subtract the left output weight from the right one. For a pair in Y only, add the left input coefficients to the right ones and drop the left output column. In both cases keep the right column. A pair in both sets disappears. This gives width 2k − |X| − |Y|.
* **Shortening.** When V is common and the U forms sum to zero, replace a group of d terms by at most d − 1. With $S_i=U_1+\cdots+U_i$, its contribution is $\sum_{i=1}^{d-1} S_i(A)V(B)(W_i-W_{i+1})$. A common W allows the same operation on the V forms. The code checks the zero sum before applying the identity.
* **Sums.** Each plan names the two input schemes, their oriented dimensions and the axis along which to join them. The program offsets their coordinates and concatenates the terms.

## Three sparse sums

These selections use the repository's sparser input blocks. The substitutions keep both the product counts and the least common denominators. They remove a total of 12,004 nonzero entries from U, V and W.

| Format | Products | Reused block | Common denominator | Nonzeros |
|---|---:|---|---:|---:|
| [⟨3,9,23⟩](../../schemes/3x9x23_m457_Q.json.gz) | 457 | [⟨3,4,9⟩](../../schemes/variants/3x4x9_m80_Q.json.gz) | 6 | 11,757 |
| [⟨3,23,25⟩](../../schemes/3x23x25_m1221_ZT.json.gz) | 1,221 | [⟨3,11,25⟩](../../schemes/rebuilt/3x11x25_m585_ZT.json.gz) | 1 | 35,938 |
| [⟨4,7,40⟩](../../schemes/4x7x40_m782_Q.json.gz) | 782 | [⟨4,7,9⟩](../../schemes/variants/4x7x9_m184_Q.json.gz) | 120 | 16,800 |

For each of the 51 schemes the [three pair ranks](independence.csv) equal the product count modulo 1,000,000,007. Every denominator is invertible modulo this prime. Full column rank of the matrices with columns $U_i\otimes V_i$, $V_i\otimes W_i$ and $W_i\otimes U_i$ therefore holds over ℚ as well. This rules out direct elimination by a dependence of these pairs in these particular decompositions. This test does not establish optimality.

## All positive widths

Every block in this table has a least common denominator dividing 8. The construction works in any unital ring in which 2 is invertible, including rings of matrices. Each link gives the full coefficients oriented as ⟨3,12,width⟩. The [manifest](family/bases.csv) also gives file hashes.

| Width | Products | Common denominator | Coefficients |
|---:|---:|---:|---|
| 1 | 36 | 1 | [JSON](../../construction/two_periods/family/3x12x1_m36_ZT.json.gz) |
| 3 | 80 | 8 | [JSON](../../construction/two_periods/family/3x12x3_m80_Q.json.gz) |
| 5 | 134 | 4 | [JSON](../../construction/two_periods/family/3x12x5_m134_Q.json.gz) |
| 16 | 420 | 1 | [JSON](../../construction/two_periods/family/3x12x16_m420_ZT.json.gz) |
| 19 | 495 | 4 | [JSON](../../construction/two_periods/family/3x12x19_m495_Q.json.gz) |
| 20 | 516 | 2 | [JSON](../../construction/two_periods/family/3x12x20_m516_Q.json.gz) |
| 25 | 636 | 1 | [JSON](../../schemes/3x12x25_m636_ZT.json.gz) |
| 51 | 1,297 | 1 | [JSON](../../construction/two_periods/family/3x12x51_m1297_ZT.json.gz) |
| 52 | 1,322 | 1 | [JSON](../../construction/two_periods/family/3x12x52_m1322_ZT.json.gz) |
| 54 | 1,372 | 1 | [JSON](../../construction/two_periods/family/3x12x54_m1372_ZT.json.gz) |
| 79 | 1,986 | 1 | [JSON](../../construction/two_periods/family/3x12x79_m1986_ZT.json.gz) |
| 104 | 2,600 | 1 | [JSON](../../construction/two_periods/family/3x12x104_m2600_ZT.json.gz) |

For width 19, first join ⟨3,4,12⟩ and ⟨3,4,7⟩ by columns. They take 108 + 63 = 171 products. Join this ⟨3,4,19⟩ with ⟨3,8,19⟩ along the inner dimension. The total is 171 + 324 = **495** with common denominator 4. The [separate catalogue entry](../../schemes/rebuilt/3x12x19_m494_Q.json.gz) uses **494** and has common denominator 12. The 495-product block avoids division by 3 in the family.

At width 104, the [cyclic generator](../cyclic.py) with parameters (4, 13, 52) takes 52 × (4 × 13 − 2) = 2,600 products. This gives exactly 25 products per column.

Let $r_i$ be the cost of width $i$ in the table. Set $f(0)=0$ and compute $f(j)=\min_{i\le j}(r_i+f(j-i))$ for $1\le j<104$ over the available widths. Width 1 makes every residue possible. The [104 decompositions](family/residues.csv) give

$$
\max_{0\le j<104}\bigl(f(j)-25j\bigr)=42.
$$

The maximum occurs at 66, 67, 68, 69 and 73. Write $n=104q+j$ with $0\le j<104$. Split B and the output into q blocks of 104 columns and the blocks for j. Every block uses the same A, and the column intervals are disjoint. Concatenation preserves the coefficient denominators and the multiplication order. The total cost satisfies

$$
2600q+f(j)\le 25n+42.
$$

For example, 173 = 104 + 19 + 25 + 25 uses 2,600 + 495 + 636 + 636 = **4,367** products. The construction gives a uniform bound. Individual widths may admit smaller schemes.

## Reproduction

Run these commands from the repository root with Python 3.10 or later. The first command only prints the plan. Supplying an output path writes dense MMC JSON, optionally compressed with gzip. The uncompressed arrays grow quadratically with the width.

~~~sh
python3 construction/two_periods/family.py 173
python3 construction/two_periods/family.py 173 --out /tmp/3x12x173.json.gz
python3 verify.py --family-312-output 173 /tmp/3x12x173.json.gz
python3 construction/two_periods/rebuild.py
~~~

The [independent verifier](../../verify.py) reads the coefficients directly. It imports neither the construction nor the block planner. It tests all 68,428,483 ordered coefficient equations per encoding for the 51 schemes. The family check covers 34,933,680 equations in the 12 JSON blocks, including the shared width 25, and recomputes all residue costs independently. The C++ kernel is optional. Omit the kernel argument for exact Python arithmetic.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --two-periods --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-312 --kernel /tmp/fmm-check --jobs 3
~~~

Use `--two-periods-mmc` for the 51 JSON files alone. To reproduce the separate rank calculation, run

~~~sh
g++ -std=c++17 -O3 construction/replacements/pair_rank.cpp -o /tmp/fmm-pairs
python3 construction/replacements/ranks.py --two-periods --kernel /tmp/fmm-pairs --jobs 2
~~~

[Input sources and notices](../../SOURCES.md#two-periods-and-paired-cuts) · [Coefficient layout](../../README.md#coefficient-conventions) · [Licence and attribution](../../NOTICE.md)
