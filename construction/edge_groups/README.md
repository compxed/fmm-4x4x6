# Projections by edge partitions

These five schemes multiply a 4 × k matrix by a k × n matrix. All products preserve the order of the inputs. The coefficients lie in ℤ[1/210], so 2, 3, 5 and 7 must be invertible for direct use of these files.

[Results and digests](results.csv) · [Reconstruction](rebuild.py) · [Input coefficients and attribution](inputs/README.md) · [Independent verifier](../../verify.py)

| Format | Products | Construction | Denominator LCM | Coefficients |
|---|---:|---|---:|---|
| ⟨4,8,61⟩ | **1,342** | 1,375 − 3 × 11 | 30,240 | [JSON](../../schemes/4x8x61_m1342_Q.json.gz) · [TXT](../../schemes/4x8x61_1342.txt.gz) · [Maple](../../catalogue/maple/4x8x61_rank1342_tensor.mpl.gz) |
| ⟨4,8,62⟩ | **1,353** | 1,375 − 2 × 11 | 30,240 | [JSON](../../schemes/4x8x62_m1353_Q.json.gz) · [TXT](../../schemes/4x8x62_1353.txt.gz) · [Maple](../../catalogue/maple/4x8x62_rank1353_tensor.mpl.gz) |
| ⟨4,8,63⟩ | **1,364** | 1,375 − 11 | 30,240 | [JSON](../../schemes/4x8x63_m1364_Q.json.gz) · [TXT](../../schemes/4x8x63_1364.txt.gz) · [Maple](../../catalogue/maple/4x8x63_rank1364_tensor.mpl.gz) |
| ⟨4,8,64⟩ | **1,375** | 648 + 504 + 56 + 167 | 30,240 | [JSON](../../schemes/4x8x64_m1375_Q.json.gz) · [TXT](../../schemes/4x8x64_1375.txt.gz) · [Maple](../../catalogue/maple/4x8x64_rank1375_tensor.mpl.gz) |
| ⟨4,9,81⟩ | **1,944** | 900 + 720 + 84 + 3 × 80 | 241,920 | [JSON](../../schemes/4x9x81_m1944_Q.json.gz) · [TXT](../../schemes/4x9x81_1944.txt.gz) · [Maple](../../catalogue/maple/4x9x81_rank1944_tensor.mpl.gz) |

## From a grid to a smaller multiplication

Start with the [node grid](../../NODE_GRIDS.md) in orientation ⟨k,4,k²⟩. Keep the k(k+1)² node products, k(k+1)(k−1) line corrections and the last binom(k,3) terms of the mixed part, which cover the alternating component. As in the [smaller projected grids](../projected_grids/README.md#projected-grids), the symmetric part has k(k−1)/2 directions. Index them by the edges of the complete graph on k vertices.

For a group of edges G, form one row of T by adding the flattened matrices eᵢ eⱼᵀ + eⱼ eᵢᵀ for all {i,j} in G. The rows of S select directions on the four-dimensional side. A small scheme with factors U and W supplies the pairs (US, WT). After joining these to the retained pairs, solve for V by [exact elimination](../projected_grids/geometry.py). The final orientation uses (Uᵀ, W, V). The independent check expands every coefficient of the bilinear map.

### Eight points

The [partition](rebuild.py) splits the 28 edges into 14 pairs. Within each pair, the two edges have distinct sums of endpoint parameters. Take S with rows (1,−1,−1,1) and (1,0,0,−1). The 2 × 14 rectangle uses the [167-product scheme](inputs/README.md) from avivorly in orientation ⟨8,2,14⟩.

For the restrictions, remove columns 63, 54 and 45 successively, counting from zero in the full 64-column format. Restrict B and the output to the same columns. Each step eliminates 11 products because a factor vanishes.

### Nine points

Label the vertices by the nine points (i,j) of the affine plane over the field with three elements. Use the twelve lines ai + bj = c, with (a,b) in {(0,1), (1,0), (1,1), (1,2)} and c in {0,1,2}. Each line contains three points. Joining them gives three edges, and each edge occurs on exactly one line. The finite field is used only to label the groups.

Take S with rows (1,0,0,0), (0,1,1,0) and (0,0,0,1). The 3 × 12 rectangle splits into three 3 × 4 rectangles. For each one, use the [sparse 80-product input](inputs/README.md) in orientation ⟨9,3,4⟩. This choice gives 171,797 nonzero coefficients in the final scheme. The absolute value of the largest coefficient is 85,503,201/4. The product counts are exact algebraic upper bounds. Floating-point performance and numerical stability require separate evaluation.

## Reproduction and verification

Run from the repository root with Python 3.10 or later. Reconstruction uses the standard library and takes several minutes. It compares all coefficients with the TXT files. Use `--size 8` or `--size 9` to rebuild one grid.

~~~sh
python3 construction/edge_groups/rebuild.py --inputs
python3 construction/edge_groups/rebuild.py
python3 construction/encode_blocks.py 4x8x61 4x8x62 4x8x63 4x8x64 4x9x81
python3 verify.py --edge-groups
~~~

There are 24,508,176 coefficient equations per encoding, or 73,524,528 checks across the three encodings. To use the optional C++ kernel, run

~~~sh
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --edge-groups --kernel /tmp/fmm-check --jobs 3
~~~
