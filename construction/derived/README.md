# Block constructions, sums and tensor products

[58 results and coefficients](results.csv) · [Plans](plan.json) · [Inputs](components.csv) · [Credits](../../SOURCES.md#derived-schemes) · [All formats](../../catalogue/README.md)

The 30 December 2026 release adds 43 formats and revises 15. All 58 schemes compute ordered bilinear products. The CSV gives the coefficient class, least common denominator, equation count and paths to the complete MMC JSON, row-major TXT and Maple triads. Paths are relative to the repository root.

## Strassen on blocks

[29 schemes](../../catalogue/by_method.md#strassen-on-blocks) use seven rectangular products. For ⟨8,8,31⟩, split the first two axes into 4 + 4 and the last into 16 + 15. Four calls use ⟨4,4,16⟩ and three use ⟨4,4,15⟩. The resulting [1,253 products](../../schemes/8x8x31_m1253_Q.json.gz) come from 4 × 182 + 3 × 175.

The plan gives two lengths for each axis in `split`. In 24 cases the ordinary Strassen forms suffice. Five use dual bases to make some calls fit smaller blocks. For each axis the pair `basis` is ordered as (h, e). The matrix with rows (h₂, −h₁) and e acts on the first factor and its inverse transpose on the second. In axis order the factor pairs are (W, U), (U, V) and (V, W).

A call can vanish after padding is removed. This saves one product for ⟨7,29,29⟩ and two each for ⟨13,13,32⟩ and ⟨13,14,28⟩.

## Grouping and substitution

[Eight schemes](../../catalogue/by_method.md#grouping-and-substitution) reuse existing block plans.

- **Three shared-output schemes.** Orient the 75-product scheme for ⟨3,4,8⟩ as ⟨3,8,4⟩. Normalizing the output factors gives 15 pairs and 15 triples. Each group becomes one rectangular product. For ⟨8,16,23⟩ the grouping uses 75 outer terms while 11 inner calls use the 72-product version of ⟨3,4,8⟩. The [full coefficients](../../schemes/8x16x23_m1791_Q.json.gz) implement 11 × 72 + 12 × 51 + 4 × 63 + 3 × 45 = 1,791. See [the grouping rule](../../GROUPED.md).
- **Four unequal block plans.** For ⟨13,16,32⟩, 32 inner calls use ⟨3,4,8⟩ and 16 use ⟨4,4,8⟩. The [3,824 products](../../schemes/13x16x32_m3824_Q.json.gz) are 32 × 72 + 16 × 95. For ⟨20,31,31⟩ a dual-basis Strassen plan on 12 + 8, 16 + 15 and 16 + 15 gives 2 × 1,800 + 2 × 1,176 + 2 × 1,600 + 1,230 = 10,382. This scheme is counted here once.
- **One subspace plan.** For ⟨16,22,26⟩ the inner costs sum to 5,152. Two earlier removals outside the replaced blocks still apply, giving [5,150 products](../../schemes/16x22x26_m5150_Q.json.gz).

Where present, `changed_positions_zero_based` locates the first term of each replaced 73-product block in `old_file`. The construction keeps the input and output maps of those blocks and substitutes a 72-product scheme.

## Axis splits and tensor products

[21 schemes](../../catalogue/by_method.md#axis-splits-and-tensor-products) follow from two operations.

- **15 axis splits.** Add the sizes on one axis, keeping the other two dimensions fixed. Splitting 17 columns into 8 and 9 gives 72 + 80 = 152 products for [⟨3,4,17⟩](../../schemes/3x4x17_m152_Q.json.gz).
- **Six tensor products.** Multiply the oriented dimensions coordinate by coordinate. For [⟨9,32,32⟩](../../schemes/9x32x32_m5184_Q.json.gz), combine ⟨3,4,8⟩ with ⟨3,8,4⟩ at a cost of 72² = 5,184.

In the plan, `children` lists each inner format in sorted order with its product count. The field `orientations` restores the axis order for the two operations above. A split uses zero-based `axis`. The outer scheme specifies the pattern of calls. Its cost is already accounted for by those calls. Subtract `pruned` from `pre_pruning` to obtain the published count. The plans document component sizes and costs. The three coefficient encodings specify every linear form.

## Earlier coefficients

The preceding versions for the [15 revised formats](https://github.com/compxed/fmm-4x4x6/blob/b2cdf44609aa7ab0c4bf890851b5366c057e951d/catalogue/results.csv) remain in the repository. Seven have fewer distinct prime factors in their denominators. In the following list, each link opens the earlier JSON for use over rings where the named prime factors may fail to be units.

- **3** · [⟨20,31,31⟩](../../schemes/20x31x31_m10410_Q.json.gz) · [⟨18,29,32⟩](../../schemes/18x29x32_m8965_Q.json.gz) · [⟨8,8,31⟩](../../schemes/8x8x31_m1265_Q.json.gz) · [⟨13,14,32⟩](../../schemes/13x14x32_m3355_Q.json.gz) · [⟨8,16,23⟩](../../schemes/8x16x23_m1802_Q.json) · [⟨13,14,31⟩](../../schemes/13x14x31_m3267_Q.json.gz)
- **5, 7 and 31** · [⟨3,12,17⟩](../../schemes/3x12x17_m449_Q.json.gz)

The new schemes for ⟨7,7,29⟩, ⟨7,7,30⟩ and ⟨14,14,29⟩ have coefficients in {−1, 0, 1}. These three carry the ZT tag. The other 55 use rational coefficients.

## Verification

From the repository root, use Python 3.10 or later. The optional compiled kernel accelerates exact checks on a little-endian host.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --derived --kernel /tmp/fmm-check --jobs 3
~~~

There are 5,968,773,377 Brent equations in each encoding and 17,906,320,131 across the 174 files. The [verifier](../../verify.py) has its own fixed dimension, count, class and denominator checks. It does not import the plans or generator. For each ordered input pair it checks every output coefficient. It parses the Maple arrays without running a computer algebra system.

To check only the 58 MMC JSON files, select the JSON paths from the CSV.

~~~sh
python3 -c 'import csv
with open("construction/derived/results.csv") as f:
    for row in csv.DictReader(f):
        print(row["json"])' | xargs python3 verify.py --kernel /tmp/fmm-check --jobs 3
~~~

In [results.csv](results.csv), `sha256` hashes the stored JSON gzip file. The columns `json_sha256`, `txt_sha256` and `maple_sha256` hash the decompressed bytes. In [components.csv](components.csv), `source_sha256` covers the linked file as stored. Entries marked `cost reference` cite a count only.
