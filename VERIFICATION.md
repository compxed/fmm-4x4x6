# Verifying a scheme

[Catalogue](catalogue/README.md) · [Coefficient conventions](README.md#coefficient-conventions) · [Verifier](verify.py)

Run commands from the repository root with Python 3.10 or later. Pick a JSON, TXT or Maple file from the catalogue. The verifier reads gzip directly and parses Maple arrays without starting Maple.

~~~sh
python3 verify.py schemes/cyclic_cuts/4x7x13_m262_Q.json.gz
~~~

A successful check reports the file name and the number of exact equations checked. For a format ⟨m,k,n⟩, the verifier compares all $(mkn)^2$ tensor entries with the ordered matrix product after clearing denominators. This establishes an upper bound. Optimality is a separate question.

## Choose a check

| Scope | Command |
|---|---|
| Main selections in MMC JSON | `python3 verify.py --mmc` |
| Main selections in all three encodings | `python3 verify.py` |
| Additional coefficient classes | `python3 verify.py --ring-variants` |
| [Addition schedules](construction/additions/README.md) for 4×4×4, 4×4×6 and 12×12×12, including [alternative factors](construction/addition_variants/README.md) and [Flex decoders](construction/additions/flex/README.md) | `python3 construction/additions/check.py` |
| Shared sums for 3×5×n, including graphs and basis changes | `python3 construction/linear_graphs/check.py` |
| Earlier files, including alternate scalings | `python3 verify.py --history` |
| File integrity | `sha256sum --quiet -c SHA256SUMS` |
| Catalogue tables | `python3 catalogue/render.py` |

## Faster batch checks

On a little-endian host with C++17 and unsigned 128-bit integer support, compile the [optional kernel](verify_kernel.cpp) once. The modulus exceeds an [absolute bound](GRID.md#exact-verification) for each residual. For larger bounds the driver checks disjoint blocks or uses Python integers.

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --mmc --kernel /tmp/fmm-check --jobs 3
~~~

Omit `--kernel /tmp/fmm-check` to use Python alone with `verify.py`. Some family checkers use C++17 and GMP independently. Reconstruction typically uses NumPy. The [construction guide](README.md#catalogue-by-construction) links to the notes and dependencies for each method.

## Construction and reconstruction

Expand a topic to see its commands. The integer layer and cyclic cut checkers compare all three encodings and can verify the pair ranks independently. Reconstruction reproduces the JSON from the input blocks.

<details>
<summary id="layer-intersections">Layer intersections</summary>

Use `python3 verify.py --intersections --kernel /tmp/fmm-check --jobs 3` for JSON, TXT and Maple, or `python3 verify.py --intersections-mmc` for MMC JSON alone. The verifier uses the expanded files and its own list of dimensions, product counts and common denominators. It does not import the construction.

[Reconstruction](construction/intersections/rebuild.py) compares the uncompressed JSON byte for byte. Omit the format arguments to rebuild every scheme in the group. The [family checker](construction/intersections/families.py) checks the block identities, the width-14 profile, the four omission patterns and both chains of nested supports. Run with Python assertions enabled.

~~~sh
python3 construction/intersections/rebuild.py 4x12x22 9x9x29 14x16x21
python3 construction/intersections/families.py
~~~

To reproduce the [parametric formulas](construction/intersections/profiles.csv) and the [finite comparisons](construction/intersections/repeated.csv), run the following from the repository root.

~~~sh
python3 construction/intersections/profiles.py | diff - construction/intersections/profiles.csv
python3 construction/intersections/overlaps.py
python3 construction/intersections/repeated.py | diff - construction/intersections/repeated.csv
~~~

</details>

<details>
<summary id="subspace-layers">Subspace layers</summary>

Use `python3 verify.py --subspaces --kernel /tmp/fmm-check --jobs 3` for JSON, TXT and Maple, or `python3 verify.py --subspaces-mmc` for MMC JSON alone. The verifier reads the expanded coefficients independently of the layer recipes.

The [family checker](construction/subspaces/families.py) checks the full and short block identities, active sets and costs. The [projection check](construction/subspaces/edge.py) repeats the reductions for the width-four and width-five layers of ⟨3,3,6⟩. [Reconstruction](construction/subspaces/rebuild.py) compares the uncompressed JSON byte for byte. Run with Python assertions enabled. Omit the format arguments to rebuild every scheme in the family.

~~~sh
python3 construction/subspaces/families.py
python3 construction/subspaces/edge.py
python3 construction/subspaces/rebuild.py 4x15x26 12x12x22
~~~

For the [geometric classification](construction/subspaces/GEOMETRY.md), the following optional check also requires g++ with C++17.

~~~sh
python3 construction/subspaces/geometry.py | diff - construction/subspaces/geometry.txt
~~~

</details>

<details>
<summary id="secant-directions">Secant directions</summary>

Use `python3 verify.py --secants --kernel /tmp/fmm-check --jobs 3` for all three encodings or `python3 verify.py --secants-mmc` for MMC JSON alone.

[Reconstruction](construction/secants/rebuild.py) checks the boundary nullities, replays the pair eliminations and compares the dense JSON byte for byte. It uses only the Python standard library. The [maximiser certificates](construction/secants/maxima.py) and [candidate survey](construction/secants/check_scan.py) also need g++ with C++17. Run these optional checks from the repository root with Python assertions enabled.

~~~sh
python3 construction/secants/rebuild.py
python3 construction/secants/maxima.py | diff - construction/secants/maxima.txt
python3 construction/secants/check_scan.py
~~~

The survey reads the [listed inputs](construction/secants/scan.csv) from the checkout and checks their hashes. For a sparse checkout, additional paths to full checkouts can be passed as arguments. The [proof](construction/secants/PROOF.md) distinguishes exhaustive rational results from the candidate survey.

</details>

<details>
<summary id="boundary-geometry">Boundary geometry</summary>

The [independent verifier](verify.py) checks TXT, JSON and Maple. Use `--boundary-geometry-mmc` for JSON alone. The following command uses the optional kernel compiled above.

~~~sh
python3 verify.py --boundary-geometry --kernel /tmp/fmm-check --jobs 3
~~~

The [generator](construction/boundary_geometry/rebuild.py) reconstructs all the JSON files and checks their uncompressed SHA-256 digests. It needs Python 3.10 or later, the standard library and assertions enabled. Give one or more formats to select a subset. Add `--out DIR` to keep the files. The [family calculator](construction/boundary_geometry/families.py) accepts a format followed by the number of complete layers on each axis in the plan's orientation.

~~~sh
cd construction/boundary_geometry
python3 rebuild.py 7x9x13 9x24x25
python3 families.py 4x16x21 2 2 4
python3 families.py | diff - families.csv
python3 boundary.py | diff - boundary.csv
~~~

From the same directory, the [integer checker](construction/frames/exact.cpp) uses C++17 and GMP to verify all the input tensors and, optionally, all rebuilt products.

~~~sh
g++ -O3 -std=c++17 ../frames/exact.cpp -lgmpxx -lgmp -o /tmp/fmm-inputs
python3 check_inputs.py /tmp/fmm-inputs
python3 rebuild.py --check /tmp/fmm-inputs
~~~

The [direction proof](construction/boundary_geometry/DIRECTIONS.md) has a separate finite enumeration and rational lift check. These commands also test the grid and the projections through spans of its nodes.

~~~sh
g++ -O3 -std=c++17 prime.cpp -o /tmp/fmm-directions
python3 directions.py /tmp/fmm-directions | diff - directions.txt
python3 grid_cuts.py /tmp/fmm-directions | diff - grid_cuts.csv
~~~

</details>

<details>
<summary>Unequal blocks and shared column corrections</summary>

The [root verifier](verify.py) checks TXT, MMC JSON and Maple independently of the generator. Use `--dual-blocks-mmc` for the JSON files alone.

~~~sh
python3 verify.py --dual-blocks --kernel /tmp/fmm-check --jobs 3
~~~

The [family checker](construction/dual_blocks/check.py) verifies the small products and recomputes the constants in the [proof](construction/dual_blocks/PROOF.md). The following example generates an additional width and checks its entire tensor with Python integers. The generator writes to a new file.

~~~sh
python3 construction/dual_blocks/family.py 3 9 33 example-3x9x33.json
python3 construction/dual_blocks/check.py example-3x9x33.json
~~~

For the published files, `--published` also checks the digests, coefficient classes, peaks, nonzero counts and direct additions using C++17 and GMP. The optional `--pairs` checks the three pair ranks modulo 1,000,000,007. Full rank modulo this prime implies full rank over the rationals. The [replay](construction/dual_blocks/replay.py) uses NumPy and accepts an optional list of formats.

~~~sh
python3 construction/dual_blocks/check.py --published --pairs --jobs 3
python3 construction/dual_blocks/replay.py 3x9x21 20x28x32
~~~

</details>

<details>
<summary>Integer layers and block sums</summary>

~~~sh
python3 construction/integer_layers/verify.py --all --encodings --pairs --jobs 3
python3 construction/integer_layers/rebuild.py --all --jobs 3
python3 verify.py --integer-layers-mmc
python3 verify.py --integer-layers
~~~

Both construction scripts accept a format such as `9x22x27` in place of `--all`. The [recipe guide](construction/integer_layers/README.md#reading-a-recipe) explains the layer choices and elimination counts.

</details>

<details>
<summary>Cyclic cuts and smaller boundary products</summary>

~~~sh
python3 construction/cyclic_cuts/verify.py --all --encodings --pairs --jobs 3
python3 construction/cyclic_cuts/rebuild.py --all --jobs 3
python3 verify.py --cyclic-cuts-mmc
python3 verify.py --cyclic-cuts
~~~

</details>

<details>
<summary>Paired diagonal corrections</summary>

~~~sh
python3 construction/diagonal/verify.py --all --encodings --pairs --jobs 3
python3 construction/diagonal/rebuild.py --all
python3 verify.py --diagonal --jobs 3
~~~

</details>

<details>
<summary>Intersecting cuts, unequal cycles and odd windows</summary>

~~~sh
python3 construction/window_cuts/verify.py --all --encodings --pairs --jobs 3
python3 construction/window_cuts/rebuild.py --all
python3 verify.py --window-cuts --jobs 3

python3 construction/odd_windows/verify.py --all --encodings --pairs --jobs 3
python3 construction/odd_windows/rebuild.py --all
python3 verify.py --odd-windows --jobs 3
~~~

</details>

<details>
<summary>Projections, compositions and uniform window families</summary>

~~~sh
python3 construction/window_derivatives/verify.py --encodings --pairs 4x7x15 13x14x28
python3 construction/window_derivatives/rebuild.py 4x7x15 13x14x28

# Rebuild the three even windows and check all equations and pair ranks
python3 construction/rectangular_windows/rebuild.py 9x12x26 9x14x30 11x12x30
python3 construction/rectangular_windows/verify.py --pairs 9x12x26 9x14x30 11x12x30

python3 construction/rectangular_windows/verify.py --families

python3 construction/cyclic_windows/verify.py --family

python3 verify.py --window-derivatives --kernel /tmp/fmm-check --jobs 3
python3 verify.py --rectangular-windows --kernel /tmp/fmm-check --jobs 3
python3 verify.py --cyclic-windows --kernel /tmp/fmm-check --jobs 3
~~~

</details>

<details>
<summary>Output groups and aggregation</summary>

~~~sh
python3 construction/frames/verify.py 13x14x17 19x25x28 20x22x22
python3 construction/frames/verify.py --all

python3 verify.py --frames --kernel /tmp/fmm-check --jobs 2
~~~

</details>

<details>
<summary>Paired blocks, balanced coefficients, reductions and archive</summary>

~~~sh
python3 verify.py --paired-blocks --kernel /tmp/fmm-check --jobs 3
python3 verify.py --paired-blocks-mmc --kernel /tmp/fmm-check --jobs 3

python3 verify.py --balanced --kernel /tmp/fmm-check --jobs 3
python3 verify.py --balanced-mmc --kernel /tmp/fmm-check --jobs 3
python3 construction/balanced/rebuild.py 3x4x9 6x21x29

python3 verify.py --block-reductions --kernel /tmp/fmm-check --jobs 3
python3 verify.py --block-reductions-mmc --kernel /tmp/fmm-check --jobs 3

python3 verify.py --archive --kernel /tmp/fmm-check --jobs 3
~~~

</details>

<details>
<summary>Addition plans, interpolation and pair reductions</summary>

~~~sh
python3 verify.py --six-pairs
python3 construction/six_pairs/check_plans.py

python3 verify.py --interpolation-pairs --kernel /tmp/fmm-check --jobs 3
python3 construction/interpolation_pairs/rule.py

python3 verify.py --pair-reductions --kernel /tmp/fmm-check --jobs 3
~~~

</details>

<details>
<summary>Cyclic families and two periods</summary>

~~~sh
python3 verify.py --cyclic-families --kernel /tmp/fmm-check --jobs 3
python3 construction/cyclic_families/check.py --jobs 3
python3 construction/cyclic_families/family.py 5x8-D2 59 --out /tmp/5x8x59.json.gz
python3 construction/cyclic_families/check.py --file /tmp/5x8x59.json.gz

python3 verify.py --two-periods --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-312 --kernel /tmp/fmm-check --jobs 3
python3 construction/two_periods/rebuild.py
python3 construction/two_periods/family.py 173 --out /tmp/3x12x173.json.gz
python3 verify.py --family-312-output 173 /tmp/3x12x173.json.gz
~~~

</details>

<details>
<summary>Earlier substitutions, eliminations and grouped blocks</summary>

~~~sh
python3 verify.py --rebuilt-mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --rebuilt --kernel /tmp/fmm-check --jobs 3

python3 verify.py --family-349 --kernel /tmp/fmm-check --jobs 3
python3 verify.py --family-349-mmc --kernel /tmp/fmm-check --jobs 3
python3 construction/family_349/rebuild.py

python3 verify.py --grouped-234 --kernel /tmp/fmm-check --jobs 3

python3 verify.py --grouped-234-mmc --kernel /tmp/fmm-check --jobs 3
python3 verify.py --grouped-234-extras --kernel /tmp/fmm-check --jobs 3
python3 construction/grouped_234/rebuild.py --jobs 3
~~~

</details>

<details>
<summary>Coordinate changes and grid variants</summary>

~~~sh
python3 verify.py --coordinates --kernel /tmp/fmm-check --jobs 3
python3 verify.py --alternatives --kernel /tmp/fmm-check --jobs 3

python3 construction/coordinates/cuts/rebuild.py
python3 construction/coordinates/blocks/rebuild.py --jobs 2

python3 verify.py --grid-variants --kernel /tmp/fmm-check --jobs 3

python3 construction/grid_variants/geometry/build_inputs.py
python3 construction/grid_variants/rebuild.py
~~~

</details>

<details>
<summary>Edge partitions and derived schemes</summary>

~~~sh
python3 verify.py --edge-groups --kernel /tmp/fmm-check --jobs 3

python3 construction/edge_groups/rebuild.py

python3 verify.py --derived --kernel /tmp/fmm-check --jobs 3
~~~

</details>

<details>
<summary>Grid quotients, restrictions and sums</summary>

~~~sh
# Check the 154 results in TXT, MMC JSON and Maple
python3 verify.py --quotients --jobs 3

# Rebuild the geometric schemes and sums
python3 construction/quotients/research/rebuild.py
python3 construction/quotients/compose_all.py
~~~

</details>

<details>
<summary>Earlier projected grids</summary>

~~~sh
python3 verify.py --projected --jobs 3

# Rebuild the schemes and check the projections
python3 construction/projected_grids/build.py
python3 construction/projected_grids/structure.py
python3 construction/projected_grids/latin.py
python3 construction/projected_grids/local18.py
~~~

</details>

## Repository checks

These checks use the optional kernel above. The full run includes auxiliary inputs, superseded files, reconstruction of block sums, elimination certificates and rank surveys.

<details>
<summary>Full verification and tests</summary>

~~~sh
python3 verify.py --kernel /tmp/fmm-check --jobs 3 --seeds
python3 verify.py --history --kernel /tmp/fmm-check --jobs 3
FMM_TEST_KERNEL=/tmp/fmm-check python3 -m unittest discover -s tests -v
sha256sum --quiet -c SHA256SUMS
~~~

</details>

<details>
<summary>Reconstruction, rank surveys and catalogue consistency</summary>

~~~sh
python3 construction/block_sums/compose.py
python3 construction/dependencies/check.py
python3 construction/dependencies/check.py --survey original --jobs 3
python3 construction/dependencies/check.py --survey current --jobs 3
python3 catalogue/render.py
~~~

</details>

After changing the selections, run `python3 catalogue/render.py --write` to refresh both catalogue views and the construction guide in the README.
