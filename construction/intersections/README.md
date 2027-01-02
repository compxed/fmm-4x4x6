# Layer intersections

[Coefficients](results.csv) · [Family proofs](PROOF.md) · [Formulas](profiles.csv) · [Verification](../../VERIFICATION.md#layer-intersections)

Split the right input into groups of columns. A **layer** is a scheme for one group. For every left form, count how often that form or a proportional one appears in the layer. These counts form its **profile**. Two layers of the same width and cost can have different profiles.

The [subspace construction](../subspaces/README.md) shares a left form across groups. Here we also group proportional forms within each layer and align the coordinates of different schemes. All occurrences of a direction go into one smaller matrix product. Its width is the number of occurrences. Choosing which directions overlap controls the sizes of these smaller products.

## An example with three short layers

For ⟨8,16,25⟩, split 25 columns into 7 + 6 + 6 + 6. Every short layer costs 39 products before assembly. In the [finite search](PROOF.md#four-profiles-at-width-25), repeating the same short profile costs 1,922 products after assembly. Two different short profiles allow 1,921. Three allow **1,920**. They produce two inner products of width 2, twenty-five of width 4, two of width 9 and four of width 10.

[MMC JSON](../../schemes/intersections/8x16x25_m1920_Q.json.gz) · [TXT](../../schemes/intersections/8x16x25_1920.txt.gz) · [Maple](../../catalogue/maple/intersections/8x16x25_rank1920_tensor.mpl.gz)

## Which overlaps help?

* [Three or more profiles](three_or_more.csv) lists the constructions using at least three different profiles. The number of distinct widths can be smaller. The selected profiles need not be the only way to attain a count.
* [Equal-width comparisons](repeated.csv) fix the widths, individual layer costs and inner prices. The columns `one_per_width` and `mixed_allowed` give the two minima in the supplied libraries. The last column gives the fewest profiles attaining the second minimum. The [comparison program](repeated.py) checks all combinations in each library.
* [One omitted direction](PROOF.md#four-ways-to-omit-one-direction) gives a recurrence for assigning short profiles. [Nested supports](PROOF.md#two-chains-of-five-layers) give two formulas with five independently variable copy counts.

## Reproducing a construction

The [plans](plans.csv) give the widths in the working orientation, before sorting the three dimensions. In the `profile` column, `17*29` means 17 inner schemes with 29 products each. The `source` field identifies the reference coordinates or the two component formats of a sum. For sums, `axis` is zero-based and `cut` gives the first part's length. The [formula file](profiles.csv) lists layer identifiers, copy counts and multiplicities for each direct construction.

The [recipes](recipes.json.xz) include the complete small schemes after projection and changes of coordinates. The [assembler](assemble.py) aligns their left forms. The [reconstruction program](rebuild.py) reproduces the expanded JSON byte for byte. The independent [coefficient checker](../../verify.py) works directly on JSON, TXT or Maple without the recipes. The two optional libraries [overlaps](overlaps.json.xz) and [repeat](repeat.json.xz) supply additional blocks for the finite comparisons.

The [coefficient statistics](coefficients.csv) include the common denominator and direct additions before reusing partial sums. The [earlier selections](earlier.csv), [additional fractional schemes](alternatives.csv) and [other coefficient classes](../../catalogue/ring_variants.csv) are available separately. The [input list](sources.csv) pins each reused file and its SHA-256 digest. The [source notes](../../SOURCES.md) and [attribution notices](../../NOTICE.md) apply.
