# Coordinate changes and grouped grid products

The [current ⟨8,8,13⟩ coefficients](../../schemes/rebuilt/8x8x13_m554_Q.json.gz) use the 554-product alternative of denominator 2. Two other coordinate variants were shortened by [pair elimination](../replacements/README.md#two-rounds-of-elimination). The manifests below describe the original coordinate release.

[All 193 selections](SCHEMES.md) · [Complete CSV](results.csv) · [Independent verifier](../../verify.py) · [Input credits](../../SOURCES.md#coordinate-changes-and-grouped-grid-products)

This page preserves the original 193 schemes. [Eleven grouped 2×3×4 constructions](../grouped_234/README.md#schemes) now give lower counts for eleven of these formats. The [main catalogue](../../catalogue/README.md) lists the current selections.

This release covered [98 additional formats](SCHEMES.md#new-formats), [21 lower product counts](SCHEMES.md#lower-counts) and [74 new sets of coefficients at the same product count](SCHEMES.md#same-count). The counts describe this repository. Every selected scheme gives an explicit upper bound with ordered multiplication. Priority and optimality remain open.

| Example | Products | Construction | Coefficients |
|---|---:|---|---|
| ⟨4,4,6⟩ | 72 | 954 nonzeros and common denominator 2 | [JSON](../../schemes/variants/4x4x6_m72_Q.json.gz) |
| ⟨3,7,16⟩ | 240 | 3,226 nonzeros and ternary coefficients | [JSON](../../schemes/variants/3x7x16_m240_ZT.json.gz) |
| ⟨5,7,14⟩ | 346 | Projection with 5,334 nonzeros | [JSON](../../schemes/5x7x14_m346_ZT.json.gz) |
| ⟨7,8,31⟩ | 1131 | Nine-column grid inside two inner products | [JSON](../../schemes/7x8x31_m1131_Q.json.gz) |
| ⟨13,13,27⟩ | 2691 | One projection followed by elimination | [JSON](../../schemes/13x13x27_m2691_ZT.json.gz) |
| ⟨15,16,35⟩ | 4777 | A shortened 4×5×6 grid | [JSON](../../schemes/15x16x35_m4777_Q.json.gz) |
| ⟨16,20,24⟩ | 4306 | 65 single terms, 11 pairs and one triple | [JSON](../../schemes/16x20x24_m4306_Q.json.gz) |
| ⟨16,30,36⟩ | 9185 | 85 single terms and 15 pairs | [JSON](../../schemes/16x30x36_m9185_Q.json.gz) |
| ⟨20,32,32⟩ | 10860 | 85 × 96 + 15 × 180 | [JSON](../../schemes/20x32x32_m10860_Q.json.gz) |

## Projections and elimination

A change of basis acts on the two factors meeting an axis by dual matrices. The contraction stays the same. Dropping the last coordinate of both bases then restricts the product to a smaller space. A term disappears when any of its three factors vanishes. Among the survivors, collect terms whose first factors are proportional and absorb their scales into the other factors. If one second factor is a linear combination of the others, distribute its third factor using those same coefficients and remove the term. The same operation works in all three orders of the tensor factors.

For ⟨13,13,27⟩, the selected construction starts from 2,716 products for ⟨13,13,28⟩. Projection leaves 2,712 products and elimination removes 21 more. The resulting 2,691 products have coefficients in {−1, 0, 1}. The original basis also gives 14 paired directions. For each zero-based index i from 0 to 13, use eᵢ and eᵢ + eᵢ₊₁₄ on the last axis. All 14 choices give 2,714 terms before elimination and 2,691 afterwards. The [paired-direction check](cuts/directions.py) tests all 20,820,969 coefficient identities for each choice.

The [24 projection tests](cuts/directions.csv) replay fixed cuts on the original scheme, after basis changes alone, and after the full transformation. In 23 cases the basis changes alone suffice to attain the final count. For ⟨5,10,22⟩ the additional operations reduce 742 to 740. The full construction has fewer nonzeros than the basis-only version in all 24 cases. A fixed coordinate cut can represent a different subspace after a change of basis.

## Sums and corner blocks

For a sum, permute the two child schemes to match along the uncut axes, shift the second to the unoccupied coordinates and concatenate the products. For a Strassen plan, compute the active size of each of the seven blocks after the specified restrictions. A corner plan first aligns selected directions of the inner scheme with the discarded coordinates.

In ⟨7,8,31⟩ the 15- and 16-column pieces of height three use the same nine-column grid plus six and seven columns, respectively. Their counts are 80 + 54 and 80 + 63. This keeps 1,131 products with 68,316 nonzeros and a common denominator of 24. The [earlier 1,132-product scheme](../../schemes/7x8x31_m1132_Q.json.gz) remains available.

## Grouped grid blocks

If two terms share a factor up to scaling, the other two factors can be combined into a rectangular block product along the missing axis. Groups must be disjoint. A local operation in [the outer schemes](blocks/pencils/summary.csv) takes two terms with Hⱼ = cHᵢ and replaces Kᵢ by Kᵢ + tKⱼ and Lⱼ by Lⱼ − (t/c)Lᵢ. The mixed contributions cancel. This changes which terms can be grouped.

For ⟨16,20,24⟩, a 90-product ⟨4,5,6⟩ outer scheme on 4×4×4 blocks starts at 90 × 48 = 4,320 products. Using twelve pairs gives 4,308. Five local operations create a triple with zero-based indices 19, 26 and 77. With ten pairs this gives 4,307. Three more operations allow terms 41 and 75 to share their output factor. Now **65 × 48 + 11 × 95 + 141 = 4,306**. The last three operations raise the number of nonzeros in the outer scheme from 1,219 to 1,224. Its extra pair saves a multiplication in the composed scheme.

The [first block plans](blocks/files.csv) cover 49 large grids built from ⟨3,4,9⟩ and seven grids using the small outer variants. Two [refinements](blocks/refinements.csv) use the original outer coefficients and include full certificates.

* ⟨15,16,35⟩ uses 4 × 100 + 6 × 47 + 70 × 54 + 3 × 105 = **4,777**.
* ⟨16,30,36⟩ uses 85 × 80 + 15 × 159 = **9,185**.

The [first versions](SCHEMES.md#first-block-grids) remain reproducible. Eleven other cost estimates depend on inner schemes whose coefficients were unavailable for this release. The linked results use only fully expanded and checked products.

## Choosing coefficients

At equal product count, 70 of the replacement schemes have fewer nonzeros. Four retain the same number of nonzeros with a smaller common denominator. The denominator drops in 28 cases and never increases across these 74 replacements. The earlier files are still at their original paths. The selected variants have separate paths in `schemes/variants` and `catalogue/maple/variants`. The [tables](SCHEMES.md#same-count) link to both.

The [float32 measurements](cuts/float32.csv) cover the 168 coordinate constructions and 96 earlier coefficient sets. Each format uses the same 512 pairs of independent standard normal input matrices for all its variants. We compare one level of the scheme to multiplication of the same inputs in float64 using relative Frobenius error. The growth measure is the maximum over output entries of the sum of |W| times the two input forms’ 1-norms. A nonfinite result sets both reported quantiles to infinity. Results can vary with hardware and BLAS.

* The median error decreases in 54 of the 74 equal-count selections and increases in 20. For ⟨4,4,16⟩ the nonzero count drops from 11,960 to 6,995 while the median error rises by about 1.85 times.
* For ⟨3,17,23⟩ the 842-product version requires denominator 60. The [843-product integer version](../../schemes/3x17x23_m843_ZT.json.gz) had lower median error in this experiment.
* For ⟨19,22,29⟩ we move denominators in the second input forms of the final 536 terms to the output weights. This avoids overflow in the 512 trials. The common denominator still has 55 digits.

## Reproduction

Run these commands at the repository root with Python 3.10 or later. The reconstruction scripts use the standard library and read the earlier coefficient sets by path. The verifier works directly on the published coefficients, independently of the construction scripts.

~~~sh
# Rebuild and compare with the stored files
python3 construction/coordinates/cuts/rebuild.py
python3 construction/coordinates/blocks/rebuild.py --jobs 2

# Check all 193 selected schemes in three encodings and 41 additional JSON files
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --coordinates --kernel /tmp/fmm-check --jobs 3
python3 verify.py --alternatives --kernel /tmp/fmm-check --jobs 3

# Check just the selected JSON files
python3 verify.py --coordinates-mmc --kernel /tmp/fmm-check --jobs 3

# Repeat the direction experiments
python3 construction/coordinates/cuts/directions.py
python3 construction/coordinates/cuts/directions.py --pairs

# Optional numerical experiment with NumPy
OPENBLAS_NUM_THREADS=1 python3 construction/coordinates/cuts/float32.py 4x4x16 19x22x29
~~~

Omit `--kernel /tmp/fmm-check` for the slower Python implementation. The 193 selections give 8,574,507,366 equations per encoding, or 25,723,522,098 across all three. The 41 separate variants give 699,234,314 more equations. All denominators must be invertible in the coefficient ring and scalar constants must act centrally.

The [coordinate manifest](cuts/files.csv) lists 73 transformed bases, 24 projection variants, 56 derived constructions, 13 rescalings and two revised versions. Its `indexed` field identifies the 137 selections. The other 56 selections come from the grid constructions. [Inputs](cuts/inputs.csv), [transformations](cuts/transforms.json), [projection variants](cuts/ties.json), [plans](cuts/plans.json), [scales](cuts/scales.json) and [block sources](blocks/sources.csv) specify the data needed to reproduce them. For the block recipes see [p36](blocks/p36.json), [small outer schemes](blocks/extra.json) and [refinements](blocks/refinements.json). All indices in recipes are zero-based. The [main README](../../README.md#coefficient-conventions) defines the file layouts.
