# Changelog

[Current catalogue](catalogue/README.md) · [Construction guide](README.md#catalogue-by-construction) · [Earlier construction tables](HISTORY.md)

Each entry describes the schemes as published on that date. For the current choice of coefficients, follow the catalogue.

## 2 January 2027

### Shorter addition schedules

The [alternative square factorizations](construction/addition_variants/README.md) give 199 and 4,877 additions for ⟨4,4,4⟩ and ⟨12,12,12⟩. The [FP32 sample](construction/addition_variants/sample_fp32.csv) compares different orders of evaluation. The [catalogue factors](construction/additions/README.md) now have programs with 220, 297 and 6,391 additions for ⟨4,4,4⟩, ⟨4,4,6⟩ and ⟨12,12,12⟩. All product counts and earlier files are unchanged.

The [verifier](construction/additions/check.py) covers both MMC indexes and the [Flex output decoder](construction/additions/flex/README.md), which uses 96 additions in place of 120.

### Shared sums for square products

Added [addition schedules](construction/additions/README.md) for ⟨4,4,4⟩ and ⟨12,12,12⟩. They use 225 and 7,617 additions with the original 48 and 1,038 products. Both catalogue views link to the schedules. The [separate MMC index](construction/additions/matmulcatalog-index.json) and [independent verifier](construction/additions/check.py) accompany the programs.

### Layer intersections

Added 75 formats and reduced the product count in 90 others. The [results](construction/intersections/results.csv) include 160 direct constructions and five sums. Among them, [44 use at least three distinct profiles](construction/intersections/three_or_more.csv). The [proof](construction/intersections/PROOF.md) covers arbitrary repetitions, four ways to omit one direction and two nested chains of five layers. The [fixed-width comparisons](construction/intersections/repeated.csv) isolate the effect of mixing profiles.

The [earlier selections](construction/intersections/earlier.csv) remain available. The catalogue displays [additional fractional schemes](construction/intersections/alternatives.csv) and [other coefficient classes](catalogue/ring_variants.csv). The [MMC subset](construction/intersections/matmulcatalog-index.json) links to the coefficient revision. See the [verification guide](VERIFICATION.md#layer-intersections) for the independent checks and reconstruction.

### Subspace layers

Added 80 formats and lowered the product count in 75 others. The [schemes](construction/subspaces/results.csv) include 143 constructions using shared left forms and 12 sums. The [family proof](construction/subspaces/PROOF.md) covers arbitrary repetitions of the certified layers. The [geometric argument](construction/subspaces/GEOMETRY.md) classifies the maximising subspaces of the 40-term ⟨3,3,6⟩ block.

The [previous selections](construction/subspaces/earlier.csv) remain available. Both catalogue views retain [fractional alternatives](construction/subspaces/alternatives.csv) with useful denominators and [integer alternatives](catalogue/ring_variants.csv) where available. The [MMC subset](construction/subspaces/matmulcatalog-index.json) links to the exact coefficient revision.

### Secant directions

Added five formats and lowered the product count in five others. The [release](construction/secants/results.csv) includes ⟨8,23,28⟩ in 3,038 products and ⟨20,24,31⟩ in 8,000. The [earlier selections](construction/secants/earlier.csv) remain available, including [two alternatives](construction/secants/alternatives.csv) with useful denominators.

The [direction proof](construction/secants/PROOF.md) explains how to recover all four body diagonals in an ⟨8,3,3⟩ block. The [verification guide](VERIFICATION.md#secant-directions) covers the coefficients, the geometric survey and the rational maxima.

### Boundary geometry

Added [53 formats and lowered 90 existing product counts](construction/boundary_geometry/results.csv). The [earlier schemes](construction/boundary_geometry/earlier.csv) remain available. Both catalogue views retain useful integer and fractional alternatives.

The [family bounds](construction/boundary_geometry/PROOF.md) combine projected groups and relations on two levels. The [classification of rational directions](construction/boundary_geometry/DIRECTIONS.md) recovers the grid in the denominator-six variant of ⟨3,4,9⟩. The [verification guide](VERIFICATION.md#boundary-geometry) covers reconstruction, exact coefficient checks and the finite enumeration.

### Unequal blocks and shared column corrections

Added [35 new bounds, 128 reductions and 21 equal-count schemes with lower direct addition costs](construction/dual_blocks/results.csv). The [simplifications](construction/dual_blocks/coefficients.csv) save 3,895,384 direct additions across 178 files at fixed product counts. The [earlier selections](construction/dual_blocks/earlier.csv) remain available. Both catalogue views show useful integer and fractional alternatives.

The [proof and generator](construction/dual_blocks/PROOF.md) cover 18 families at all admissible odd widths. The [verification guide](VERIFICATION.md#construction-and-reconstruction) explains how to check the small products, generate further widths and replay coefficient changes.

### Rectangular windows with fewer additions

Added [⟨9,12,26⟩, ⟨9,14,30⟩ and ⟨11,12,30⟩](construction/rectangular_windows/README.md#fewer-additions-at-fixed-product-counts) at existing product counts. The simplified coefficients use 50,719, 82,860 and 127,717 direct additions, respectively. The [reconstruction plans](construction/rectangular_windows/plans.json.gz) include both frames and every change of basis and two-term cancellation.

## 1 January 2027

### Shared sums for 3×5×n

The [catalogue](construction/linear_graphs/README.md) now lists ⟨3,5,17⟩ in 190 products, ⟨3,5,21⟩ in 233 and ⟨3,5,23⟩ in 255. These counts were already known in the project. The release includes evaluation graphs, coefficient alternatives and a reproducible FP32 comparison. The [extension bound](construction/linear_graphs/BOUND.md) treats the separate questions of retaining input forms and retaining whole terms.

### Integer layers and block sums

The [integer schemes](construction/integer_layers/README.md) add 19 formats and improve the main selection for [⟨11,15,30⟩](schemes/integer_layers/11x15x30_m2952_ZT.json.gz) from 3,016 to 2,952 products and [⟨11,15,31⟩](schemes/integer_layers/11x15x31_m3087_ZT.json.gz) from 3,120 to 3,087. For 136 other formats, the catalogue shows an integer alternative alongside the lower fractional count. Eleven of these replace earlier integer alternatives.

Each outer term uses a smaller product on the layers where both adjacent factors survive. In [⟨9,22,27⟩](schemes/integer_layers/9x22x27_m3163_ZT.json.gz) this gives 3,177 products. Fourteen pair relations reduce the cost to 3,163 with coefficients in $\{-1,0,1\}$. A separate projection gives [⟨9,23,24⟩ in 2,862 products](schemes/integer_layers/9x23x24_m2862_ZT.json.gz).

[Proof and worked example](construction/integer_layers/PROOF.md) · [Recipes](construction/integer_layers/recipes.csv) · [MMC release index](construction/integer_layers/matmulcatalog-index.json)

### Cyclic cuts

The [new schemes](construction/cyclic_cuts/README.md) add 50 formats, lower the selected product counts in 119 others and supply 72 integer alternatives. The catalogue also keeps earlier fractional files with smaller denominators.

Two cuts remove a shared part of the boundary in unequal cyclic windows. A smaller matrix product completes the calculation. A third cut removes the remaining diagonal corrections when the output is one column narrower.

* ⟨4,7,13⟩ uses [262 products with halves](schemes/cyclic_cuts/4x7x13_m262_Q.json.gz) or [263 with integers](schemes/cyclic_cuts/4x7x13_m263_Z.json.gz).
* The same integer block gives [⟨5,7,14⟩ in 339 products](schemes/cyclic_cuts/5x7x14_m339_Z.json.gz) and [⟨5,7,13⟩ in 324](schemes/cyclic_cuts/5x7x13_m324_Z.json.gz).
* For ⟨7,11,21⟩, choose [1,037 products with denominator 420](schemes/cyclic_cuts/7x11x21_m1037_Q.json.gz), [1,044 with 210](schemes/diagonal/7x11x21_m1044_Q.json.gz), [1,048 with 6](schemes/balanced/7x11x21_m1048_Q.json.gz) or [1,067 with integers](schemes/cyclic_cuts/7x11x21_m1067_Z.json.gz).

[Family proof](construction/cyclic_cuts/PROOF.md) · [Coefficients and plans](construction/cyclic_cuts/README.md#schemes) · [MMC release index](construction/cyclic_cuts/matmulcatalog-index.json)

### Paired diagonal corrections

The [paired construction](construction/diagonal/README.md) changes how unequal cyclic windows handle a gap between the two cycles. It routes two boundary terms to one output so that a smaller matrix product can absorb them together.

For $b\ge a+3$, the [family proof](construction/diagonal/PROOF.md) gives

$$
R(a,b,2b-1)\le(a+1)b^2-3b+2+R(a,2,b-1).
$$

* [⟨4,7,13⟩](schemes/diagonal/4x7x13_m265_ZT.json.gz) uses **265 products** and 3,081 direct additions with coefficients in $\{0,\pm1\}$. The same alphabet gives [⟨3,10,19⟩ in 417](schemes/diagonal/3x10x19_m417_ZT.json.gz) and [⟨5,14,27⟩ in 1,238](schemes/diagonal/5x14x27_m1238_ZT.json.gz).
* A single pair gives [⟨5,13,25⟩ in 1,071](schemes/diagonal/5x13x25_m1071_Q.json.gz). Two pairs give [⟨5,17,31⟩ in 1,715](schemes/diagonal/5x17x31_m1715_Q.json.gz).
* For ⟨7,11,21⟩ choose [1,044 products with denominator 210](schemes/diagonal/7x11x21_m1044_Q.json.gz) or [1,048 with denominator 6](schemes/balanced/7x11x21_m1048_Q.json.gz). The latter also works in characteristics 5 and 7.

[All paired schemes and integer alternatives](construction/diagonal/README.md) · [Proof for any number of pairs](construction/diagonal/PROOF.md) · [Reconstruction and verification](construction/diagonal/README.md#reconstruction-and-verification) · [MMC release index](construction/diagonal/matmulcatalog-index.json)

### Unequal cyclic windows

[Intersecting cuts and unequal cyclic windows](construction/window_cuts/README.md) give two ways to shorten a cyclic construction over $\mathbb Q$.

* **Intersecting cuts.** When two cuts meet, every product in the common group cancels. For $1\le a\le b$ this gives $R(a,b,2b)\le (a+1)b^2+2(a-1)(b-1)$. For example, [⟨5,10,20⟩ takes 672 products](schemes/window_cuts/5x10x20_m672_Q.json.gz).
* **Unequal cycles.** Three unpaired positions leave a smaller matrix multiplication. For $1\le a\le b-3$ this gives $R(a,b,2b-1)\le(a+1)b^2-3b+2a+2+R(2,a,b-2)$. The [⟨5,13,25⟩ scheme](schemes/window_cuts/5x13x25_m1073_Q.json.gz) uses **1,073 products** with common denominator 2.

The [original ⟨7,11,21⟩ construction](schemes/window_cuts/7x11x21_m1047_Q.json.gz) uses 1,047 products with denominator 210.

[General cut formula and block sums](construction/window_cuts/INTERSECTIONS.md) · [Proof for unequal cycles](construction/window_cuts/UNEQUAL.md) · [All coefficients](construction/window_cuts/README.md#coefficients) · [Reconstruction and verification](construction/window_cuts/README.md#reconstruction-and-verification) · [MMC release index](construction/window_cuts/matmulcatalog-index.json)

### Odd cyclic windows

[Odd cyclic windows](construction/odd_windows/README.md) give the following bound over $\mathbb Q$ for all positive integers $a,b$ and $k>\max(a,b)$.

$$
R(a,b,2k-1)\le k\big((a+1)(b+1)-2\big)-(a+b-1).
$$

One column constraint creates $a+b-1$ disjoint groups of dependent products. This gives [⟨10,16,33⟩ in **3,120 products**](schemes/odd_windows/10x16x33_m3120_Q.json.gz) and [⟨13,16,33⟩ in **3,984**](schemes/odd_windows/13x16x33_m3984_Q.json.gz). For ⟨10,16,33⟩ the [integer scheme](schemes/10x16x33_m3124_Z.json.gz) takes 3,124 products. The common denominator is now 12 for ⟨4,4,16⟩ and 2 for ⟨4,7,15⟩ and ⟨4,7,16⟩ at unchanged product counts.

[Family proof](construction/odd_windows/PROOF.md) · [Coefficients and earlier versions](construction/odd_windows/README.md#coefficients) · [Reconstruction and verification](construction/odd_windows/README.md#reconstruction-and-verification) · [MMC release index](construction/odd_windows/matmulcatalog-index.json)

### Projections and compositions

[Window projections and compositions](construction/window_derivatives/README.md) give [⟨4,7,15⟩ in **294 products**](schemes/window_derivatives/4x7x15_m294_Q.json.gz). Projecting the width-16 window removes four terms. Six linear relations among pairs of input forms remove six more. In [⟨13,14,28⟩](schemes/window_derivatives/13x14x28_m2979_Q.json.gz), aligning the edges of unequal Strassen blocks exposes eleven relations and leaves **2,979 products**.

The [⟨22,22,23⟩ input](construction/window_derivatives/README.md#trilinear-aggregation) uses 5,415 products from an independent trilinear aggregation. It gives [⟨22,22,29⟩ in 7,189](schemes/window_derivatives/22x22x29_m7189_Q.json.gz), [⟨22,28,29⟩ in 9,481](schemes/window_derivatives/22x28x29_m9481_Q.json.gz) and [⟨22,29,31⟩ in 10,488](schemes/window_derivatives/22x29x31_m10488_Q.json.gz).

[All schemes in this release](catalogue/by_method.md#window-projections-and-compositions) · [Reconstruction and verification](construction/window_derivatives/README.md#reconstruction-and-verification) · [Coefficient changes](construction/window_derivatives/balancing.csv) · [MMC release index](construction/window_derivatives/matmulcatalog-index.json)

### Rectangular windows

[Rectangular cyclic windows](construction/rectangular_windows/README.md) give bounds for every width $n=2k+e$ with $e\in\{0,1\}$ in three families over $\mathbb Q$.

* **⟨5,5,n⟩** uses at most $34k+23e$ products for $n\ge12$.
* **⟨6,6,n⟩** uses at most $47k+33e$ products for $n\ge14$. A [width-12 block](construction/rectangular_windows/README.md#bounds-for-all-widths) saves two products per copy.
* **⟨8,8,n⟩** uses at most $79k+56e$ products for $n\ge18$.

For [⟨8,8,19⟩ in **767 products**](schemes/rectangular_windows/8x8x19_m767_Q.json.gz), simplifying the coefficients reduces the number of nonzero entries from 27,201 to 15,465. The common denominator and largest absolute coefficient are both 2.

[All schemes in this release](catalogue/by_method.md#rectangular-cyclic-windows) · [Generate any width](construction/rectangular_windows/README.md#generate-any-width) · [Coefficient measures](construction/rectangular_windows/coefficients.csv) · [MMC index for this release](construction/rectangular_windows/matmulcatalog-index.json)

## 31 December 2026

### Cyclic windows for 7×7×n

[Cyclic windows for ⟨7,7,n⟩](construction/cyclic_windows/README.md#proof-for-all-widths) give $R_{\mathbb Q}(7,7,n)\le 31n+11(n\bmod 2)$ for every $n\ge16$. For [⟨7,7,19⟩ in **600 products**](schemes/cyclic_windows/7x7x19_m600_Q.json.gz), nine stages of 62 products share a 42-product correction. The largest coefficient magnitude is 8 and the common denominator is 420.

[Construction and files](construction/cyclic_windows/README.md) · [Generate any width](construction/cyclic_windows/README.md#generate-any-width) · [Coefficient measures](construction/cyclic_windows/coefficients.csv) · [MMC index for this release](construction/cyclic_windows/matmulcatalog-index.json)

### Matching output directions

[Matching output directions](construction/frames/README.md#matching-output-directions) gives [⟨19,25,28⟩ in **7,375 products**](schemes/frames/19x25x28_m7375_Q.json.gz). A [restriction of trilinear aggregation](construction/frames/README.md#even-aggregation-and-restrictions) gives [⟨20,22,22⟩ in **4,952 products**](schemes/frames/20x22x22_m4952_Q.json.gz). The [⟨13,14,17⟩ scheme in **1,906 products**](schemes/frames/13x14x17_m1906_Z.json.gz) has integer coefficients of magnitude at most 2.

[Construction and files](construction/frames/README.md) · [Coefficient measures](construction/frames/coefficients.csv) · [Sources](construction/frames/SOURCES.md) · [MMC index for this release](construction/frames/matmulcatalog-index.json)

### Pair elimination in grouped blocks

[Pair elimination in grouped blocks](construction/paired_blocks/README.md) gives [⟨5,7,23⟩ in **567 products**](schemes/paired_blocks/5x7x23_m567_ZT.json.gz) with coefficients in {0, ±1} and [⟨10,23,32⟩ in **4,226 products**](schemes/paired_blocks/10x23x32_m4226_Z.json.gz) with integer coefficients of magnitude at most 2. For [⟨20,27,31⟩ in **9,046 products**](schemes/paired_blocks/20x27x31_m9046_Q.json.gz), balancing reduces the common denominator from 14,336 to 8.

[Construction and files](construction/paired_blocks/README.md#schemes) · [Coefficient measures](construction/paired_blocks/coefficients.csv) · [Sources](construction/paired_blocks/SOURCES.md) · [MMC index for this release](construction/paired_blocks/matmulcatalog-index.json)

### Coefficient balancing

[Balancing the coefficients](construction/balanced/README.md) keeps each product count fixed. For [⟨5,8,19⟩](schemes/balanced/5x8x19_m526_Q.json.gz) the common denominator drops from 468,720 to 84. For [⟨19,20,28⟩](schemes/balanced/19x20x28_m5761_Q.json.gz) the number of nonzero entries drops from 1,327,663 to 354,266.

[Coefficient measures and files](construction/balanced/results.csv) · [Reconstruction](construction/balanced/README.md#reproduction) · [MMC index for this release](construction/balanced/matmulcatalog-index.json)

### Four-edge cycle

A [four-edge cycle](construction/block_reductions/README.md#four-edge-cycle) gives [⟨4,4,4⟩ in **48 products**](schemes/4x4x4_m48_Q.json.gz) with coefficients in {0, ±1, ±1/2}. Restricting a square scheme gives [⟨18,19,19⟩ in **3,416**](schemes/18x19x19_m3416_Q.json.gz). A related restriction and a six-column block give [⟨19,22,28⟩ in **6,432**](schemes/19x22x28_m6432_Q.json.gz).

[Cycles, block reductions and refinements](construction/block_reductions/README.md) · [Coefficient files](construction/block_reductions/README.md#schemes) · [Sources](construction/block_reductions/SOURCES.md) · [MMC index for this release](construction/block_reductions/matmulcatalog-index.json)

## 30 December 2026

### Interpolation and aligned blocks

[Interpolation and aligned blocks](construction/interpolation_pairs/README.md) add **42 formats** and lower the product counts for **32 others**. Six matching pairs and a seventh shared direction save 28 products across two copies of a block. This gives [⟨14,22,22⟩ in **3,980** products](schemes/14x22x22_m3980_Q.json.gz) and [⟨16,22,22⟩ in **4,432**](schemes/16x22x22_m4432_Q.json.gz).

[All results and coefficients](construction/interpolation_pairs/README.md#schemes) · [Block origins](construction/interpolation_pairs/SOURCES.md) · [MMC index for this release](construction/interpolation_pairs/matmulcatalog-index.json) · [Reconstruction and verification](construction/interpolation_pairs/README.md#reproduction)

### Two schemes for 7×11×12

[Two schemes for ⟨7,11,12⟩](construction/six_pairs/README.md) each use **615 products** over ℤ[1/2]. The original addition plan uses [`shared`](schemes/7x11x12_m615_Q.json.gz) with **3,213 additions and 118 scalings**. The [`direct` variant](schemes/direct/7x11x12_m615_Q.json.gz) uses **3,209 additions and 142 scalings**. These counts include subtractions.

[Coefficients and addition plans](construction/six_pairs/README.md#files) · [How six pairs save six products](construction/six_pairs/README.md#six-matching-pairs) · [MMC index for both variants](construction/six_pairs/matmulcatalog-index.json)

### Pair elimination and grouped blocks

[Pair elimination and grouped blocks](construction/pair_reductions/README.md) add **34 formats** and reduce the product counts for **30 others**. The schemes for [⟨3,9,20⟩ in **394** products](schemes/3x9x20_m394_ZT.json.gz) and [⟨3,13,28⟩ in **778**](schemes/3x13x28_m778_ZT.json.gz) use only 0 and ±1. Grouping and elimination give [⟨19,25,32⟩ in **8,249**](schemes/19x25x32_m8249_Q.json.gz) with a common denominator of 4.

[All 64 schemes](construction/pair_reductions/README.md#schemes) · [MMC index for this release](construction/pair_reductions/matmulcatalog-index.json) · [21 coefficient simplifications](construction/pair_reductions/scaling.csv) · [Reconstruction and verification](construction/pair_reductions/README.md#reproduction)

For ⟨9,25,26⟩, the [3,319-product scheme](schemes/9x25x26_m3319_Q.json.gz) requires 11 to be invertible. The [3,354-product scheme](schemes/9x25x26_m3354_Q.json.gz) remains available in characteristic 11.

### Four cyclic families

[Four cyclic families](construction/cyclic_families/README.md) give bounds for every positive width n. Two cuts give [⟨4,7,27⟩ in **540** products](schemes/4x7x27_m540_ZT.json.gz) and [⟨5,7,25⟩ in **616**](schemes/5x7x25_m616_ZT.json.gz). Appending a full period to the latter gives [⟨5,7,73⟩ in **1,720**](schemes/5x7x73_m1720_ZT.json.gz). All three use only −1, 0 and 1.

| Family | Upper bound with ternary coefficients | Other bounds and sufficient invertible denominator |
|---|---|---|
| ⟨4,6,n⟩ | 33n/2 + 20 for even n, 33n/2 + 43/2 for odd n | ⌊(148n + 197)/9⌋ with D = 480 |
| ⟨4,7,n⟩ | 19n + 29 | ⌊(930n + 1446)/49⌋ with D = 30,240 |
| ⟨5,7,n⟩ | 23n + 40, or 23n + 41 when n ≡ 25 (mod 48) | |
| ⟨5,8,n⟩ | 26n + 50 for even n, 26n + 52 for odd n | 26n + 46 with D = 2 |

[Proofs and generator](construction/cyclic_families/README.md#uniform-bounds) · [Three schemes in JSON, TXT and Maple](construction/cyclic_families/README.md#three-catalogue-entries) · [MMC index for this release](construction/cyclic_families/matmulcatalog-index.json) · [Earlier ⟨3,12,n⟩ bound of 25n + 42 over ℤ[1/2]](construction/two_periods/README.md#all-positive-widths)

### Two periods and paired cuts

[Two periods and paired cuts](construction/two_periods/README.md) add **22 formats** and lower the product counts for **29 others**. Examples include [⟨4,7,31⟩ in **598** products](schemes/4x7x31_m598_ZT.json.gz) and [⟨3,12,25⟩ in **636**](schemes/3x12x25_m636_ZT.json.gz). Both use only 0 and ±1.

**For every positive n, ⟨3,12,n⟩ takes at most 25n + 42 products over ℤ[1/2].** The [proof and twelve blocks](construction/two_periods/README.md#all-positive-widths) use only denominators dividing 8. The [generator](construction/two_periods/family.py) writes the coefficients for a specified width.

[All 51 results](construction/two_periods/results.csv) · [MMC index for the 51 schemes](construction/two_periods/matmulcatalog-index.json) · [Reconstruction and verification](construction/two_periods/README.md#reproduction)

## Earlier releases

The earlier [block substitutions and pair eliminations](construction/replacements/README.md) cover **215 formats**. Both [⟨3,8,20⟩ in 336 products](schemes/rebuilt/3x8x20_m336_Q.json.gz) and the earlier [⟨8,8,13⟩ in 554](schemes/rebuilt/8x8x13_m554_Q.json.gz) use a common denominator of **2**. Two rounds of elimination give [⟨6,19,22⟩ in **1,558**](schemes/6x19x22_m1558_Q.json.gz) and [⟨6,22,23⟩ in **1,847**](schemes/6x22x23_m1847_Q.json.gz). These shorter blocks reduce the counts in [seven larger formats](construction/replacements/README.md#shorter-products).

[All 215 results](construction/replacements/results.csv) · [MMC index for this release](construction/replacements/matmulcatalog-index.json) · [Reconstruction and verification](construction/replacements/README.md#reproduction)

The [grid and elimination release](construction/family_349/README.md) covers 16 lower product counts, 57 sparser coefficient sets at equal counts and [⟨9,23,35⟩ in **4,167** products](schemes/9x23x35_m4167_Q.json.gz). That release’s [⟨3,4,9⟩ scheme](schemes/variants/3x4x9_m80_Q.json.gz) has **80 products**, a least common denominator of **6** and **1,226 nonzero coefficients**. [All 74 results](construction/family_349/results.csv) · [JSON index](construction/family_349/matmulcatalog-index.json) · [Reconstruction](construction/family_349/README.md#reproduction)

The [earlier grouped 2×3×4 release](construction/grouped_234/README.md) contains eleven schemes with least common denominator 4. Its [coefficient files](construction/grouped_234/README.md#schemes), [JSON index](construction/grouped_234/matmulcatalog-index.json) and [reconstruction](construction/grouped_234/README.md#reproduction) preserve that release.

The [coordinate and grid release](construction/coordinates/README.md) covered [98 additional formats](construction/coordinates/SCHEMES.md#new-formats), [21 lower product counts](construction/coordinates/SCHEMES.md#lower-counts) and [74 alternative coefficient sets at the same count](construction/coordinates/SCHEMES.md#same-count). The [release tables](construction/coordinates/SCHEMES.md) retain those files and [41 additional variants](construction/coordinates/SCHEMES.md#additional-variants). The two catalogue views above link to the current selections.

The [38 practical grid schemes](construction/grid_variants/README.md) include [13 lower counts](construction/grid_variants/README.md#lower-product-counts) and [25 equal-count alternatives](construction/grid_variants/README.md#equal-product-counts) with fewer nonzero coefficients and smaller common denominators. [Reconstruction](construction/grid_variants/rebuild.py) · [Polynomial proof](construction/grid_variants/geometry/verify_family.py)

[Five schemes from edge partitions](construction/edge_groups/README.md) cover ⟨4,8,61⟩ through [⟨4,8,64⟩ in 1,375 products](schemes/4x8x64_m1375_Q.json.gz) and [⟨4,9,81⟩ in 1,944](schemes/4x9x81_m1944_Q.json.gz). For the nine-point grid, each line of the affine plane of order three groups three edges. The twelve lines let us use three copies of ⟨3,4,9⟩. [Results](construction/edge_groups/results.csv) · [Reconstruction](construction/edge_groups/rebuild.py)

[58 derived schemes](construction/derived/README.md) add 43 formats and lower the product count for 15 others. They include [⟨13,16,32⟩ in 3,824 products](schemes/13x16x32_m3824_Q.json.gz) and [⟨8,8,31⟩ in 1,253](schemes/8x8x31_m1253_Q.json.gz). [All 58 results](construction/derived/results.csv) · [Construction plans](construction/derived/plan.json)
