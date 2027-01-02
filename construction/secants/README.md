# Secant directions for a short layer

[Coefficients](results.csv) · [MMC index](matmulcatalog-index.json) · [Proof](PROOF.md) · [Reconstruction](../../VERIFICATION.md#secant-directions)

How should an inner scheme meet a shorter final layer of an outer product? A rank-one output matrix has a single row direction. Removing that direction creates linear dependencies. Joining pairs of these points by projective lines and intersecting the lines sometimes exposes more dependencies.

## A choice that saves four products

For ⟨8,23,28⟩, use a 65-product ⟨2,7,6⟩ scheme on the outside. Five terms use a 38-product inner block and 60 use a 48-product ⟨4,4,4⟩ block. This gives 3,070 products before elimination.

Four independent relations live on the outer boundary. Each of the eight rank-one directions of the inner block gives seven relations, leaving $3070-4\cdot7=3042$ products. Four secants meet at each of two additional points. Either point gives eight relations, leaving **3,038**.

In ⟨20,24,31⟩ the same two points give 8,002 and **8,000** products. The first elimination saves 24 in both cases. Later eliminations depend on the surviving coefficients. The [controlled comparisons](controls.csv) keep the outer block and boundary maps fixed within each format.

## Results

The [reduction log](reductions.csv) distinguishes the initial expansion, the bound from the two sets of relations, the actual pivot count and terms that vanish. Each row links to the compressed MMC coefficients. The [release CSV](results.csv) also gives the TXT and Maple paths and digests.

| Format | Products | Inner direction | Common denominator |
|---|---:|---|---:|
| ⟨8,23,28⟩ | [3,038](../../schemes/secants/8x23x28_m3038_Q.json.gz) | Secant intersection | 2 |
| ⟨12,16,26⟩ | [2,858](../../schemes/secants/12x16x26_m2858_Q.json.gz) | Rank-one output | 4 |
| ⟨12,17,24⟩ | [2,796](../../schemes/secants/12x17x24_m2796_Q.json.gz) | Secant intersection | 16 |
| ⟨12,18,23⟩ | [2,814](../../schemes/secants/12x18x23_m2814_Q.json.gz) | Rank-one output | 288 |
| ⟨13,18,27⟩ | [3,650](../../schemes/secants/13x18x27_m3650_Q.json.gz) | Rank-one output | 48 |
| ⟨16,21,23⟩ | [4,401](../../schemes/secants/16x21x23_m4401_Q.json.gz) | Rank-one output | 144 |
| ⟨16,21,26⟩ | [4,915](../../schemes/secants/16x21x26_m4915_Q.json.gz) | Rank-one output | 72 |
| ⟨16,23,27⟩ | [5,488](../../schemes/secants/16x23x27_m5488_Q.json.gz) | Rank-one output | 12,960 |
| ⟨18,27,29⟩ | [7,615](../../schemes/secants/18x27x29_m7615_Q.json.gz) | Coordinate sum | 504 |
| ⟨20,24,31⟩ | [8,000](../../schemes/secants/20x24x31_m8000_Q.json.gz) | Secant intersection | 4 |

The last column specifies a sufficient invertibility condition for exact arithmetic. The [earlier selections](earlier.csv) remain available. Two [coefficient alternatives](alternatives.csv) are also listed in the main catalogue. The 2,860-product scheme for ⟨12,16,26⟩ uses denominator 2. The 3,653-product scheme for ⟨13,18,27⟩ avoids division by 3.

## How often does the rule work?

The [survey](scan.csv) covers 149 sets of coefficients in 110 formats, each in six axis orders. Axis orders can be equivalent. In 882 of the 894 cases at least one output has rank one. After identifying proportional directions within a case, all 11,991 occurrences give more relations than the generic direction for that case.

* In 867 cases a rank-one direction attains the best value among the tested candidates.
* In the remaining 15 cases a secant intersection does better. The [certificates](maxima.txt) identify **all rational maximisers** for these 15 cases. The [proof](PROOF.md) also gives the entire distribution over rational directions in eight of them.
* In 12 cases there are no rank-one outputs. The ⟨18,27,29⟩ construction uses a short coordinate combination in such a block and benefits from a second round of pair elimination.

The survey includes rank-one directions, intersections of secants, intersections of rank-two row spaces, coordinate directions, pairwise sums and differences of coordinate vectors and three additional probes per case. The modular values in [the probe archive](probes.json.gz) give upper bounds on rational nullities. The checker certifies the generic value and, where rank-one outputs exist, a rational witness attaining the best value in the sample. The suffix of each case identifier gives the zero-based order of the three source axes.

These results concern one-column projections of specified coefficient arrays. The product counts are upper bounds for ordered matrix multiplication.

## Reproduction and sources

[Input blocks](sources.csv) are pinned by path, commit and SHA-256. The [recipes](recipes.json.gz) contain the three oriented blocks, the input and output maps, and the complete pair elimination steps. The [reconstruction script](rebuild.py) checks every relation over the rationals using the [shared layer operations](../boundary_geometry/proof.py). The [root verifier](../../verify.py) independently checks the tensor equations. See the [verification guide](../../VERIFICATION.md#secant-directions) for commands, [coefficient statistics](coefficients.csv) for the addition counts and [source notes](../../SOURCES.md#secant-directions) for attribution.
