# Grouped products with unequal block lengths

[36 upper bounds](HISTORY.md#grouped-products-and-three-sums) · [Block lengths and counts](catalogue/grouped.csv) · [Plan](construction/grouped_plan.json) · [Generator](construction/grouped.py) · [Input sources](SOURCES.md#grouped-products)

For ⟨8,13,18⟩, divide 18 into (6,6,6) and 13 into (3,3,4,3). With the 75-product scheme for ⟨3,4,8⟩ as the outer algorithm, the resulting cost is **1158 products**. Only 12 of the 30 groups need all four local columns.

## Grouping proportional factors

Permute the [ternary outer scheme](construction/seeds/3x4x8_75_ZT.txt) to ⟨3,8,4⟩. Write each term as a pair of forms U and V in the two inputs and an output matrix W. Divide W by its first nonzero coefficient in row order and multiply V by that same coefficient. Group the terms by their normalized W. This gives 15 groups of two and 15 groups of three.

Replace the three outer rows with blocks of positive lengths P and the four outer columns with blocks of positive lengths Q. Keep the eight shared coordinates separate. Inside each block, local indices start at zero. Pad a block with zeros at its end when a longer block is present. For each of the s terms in one group, evaluating U on these blocks gives a column, and evaluating V gives a row. Placing these columns and rows into two matrices gives

$$
[U_1(A)\ \cdots\ U_s(A)]
\begin{bmatrix}V_1(B)\\ \vdots\\ V_s(B)\end{bmatrix}
=\sum_{j=1}^s U_j(A)V_j(B).
$$

Each block of the output receives the corresponding multiple of this matrix specified by W. The block keeps only its own rows and columns. The multiplication order is unchanged.

## Trimming each group

The largest row length among the nonzero positions of all U factors in the group bounds the rows that can be nonzero. The largest row length in the support of W bounds the rows that any output block will use. Take **p** to be the smaller of these two lengths. For **q**, do the same with the column lengths for V and W. A local position beyond either limit contributes zero, so the group only needs a ⟨p,s,q⟩ scheme. This applies independently along both axes.

For the example above, all p equal 6. The 15 pairs use three ⟨6,2,3⟩ products at 30 each and twelve ⟨6,2,4⟩ products at 39 each. The 15 triples use ⟨6,3,3⟩ at 40 each. Thus

$$
3\cdot30 + 12\cdot39 + 15\cdot40 = 1158.
$$

The result has dimensions ⟨18,8,13⟩ before the final permutation. The [MMC file](schemes/8x13x18_m1158_Q.json) is in sorted orientation ⟨8,13,18⟩. The plan lists rows and columns **before** the permutation. The [MMC index](matmulcatalog-index.json) lists the block sizes in the final orientation, with eight blocks of length one for the unchanged axis.

## The two roles of 3 × 4 × 8

A lower cost for a single product can be useful inside a group even when the same scheme is a poor outer choice.

* For the auxiliary ⟨8,9,24⟩ in [the earlier construction](SHORTENED.md), the 75-product bases give 15 × 30 + 15 × 40 = **1050**. The [73-product input](construction/seeds/3x4x8_73_Lille.txt) gives 60 singletons, five pairs and one triple, costing 60 × 18 + 5 × 30 + 40 = **1270** for that grouping.
* For [⟨8,16,23⟩](schemes/8x16x23_m1802_Q.json), use the ternary outer scheme with P = (8,8,7) and Q = (4,4,4,4). Eleven of the triples use [73 products](construction/seeds/3x4x8_73.txt) each. The cost is **3 × 45 + 12 × 51 + 4 × 63 + 11 × 73 = 1802**, one below the reference count of 1803. Using 75 inside those eleven triples would give 1824.

## Three sums

Permute the grouped product so the dimension of length eight is last. Append another matrix product along the same axis. The other input to each sum is listed in the [source manifest](construction/seeds/grouped_sources.csv).

* ⟨16,17,24⟩ uses ⟨8,16,17⟩ and ⟨16,16,17⟩ for 1346 + 2385 = **3731**.
* ⟨19,20,28⟩ uses ⟨8,19,20⟩ and ⟨19,20,20⟩ for 1847 + 3914 = **5761**.
* ⟨21,21,28⟩ uses ⟨8,21,21⟩ and ⟨20,21,21⟩ for 2130 + 4462 = **6592**.

## Verification

Run the following from the repository root with Python 3.10 or later. The generator compares all 108 files byte for byte. The independent verifier checks all 636,858,704 Brent equations in each of the three encodings. Its [optional C++17 kernel](GRID.md#exact-verification) keeps all checks exact.

~~~sh
python3 construction/grouped.py
python3 verify.py schemes/8x16x23_m1802_Q.json
g++ -std=c++17 -O3 verify_kernel.cpp -o /tmp/fmm-check
python3 verify.py --grouped --kernel /tmp/fmm-check --jobs 3
~~~

With only the Python standard library, use `python3 verify.py --grouped` for the same checks. This can take considerably longer. Use `python3 construction/grouped.py --out DIR` to write fresh files in a separate directory.

## Checking the comparison

The first command below recomputes the [reference costs](construction/comparisons/grouped_reference.csv) and the 36 changes. The remaining commands optionally repeat the search in the fixed ⟨3,8,4⟩ coordinates. They enumerate 4960 × 35,960 = 178,361,600 positive block splits per base with both total lengths at most 32.

~~~sh
python3 construction/grouped_counts.py
g++ -std=c++17 -O3 construction/grouped_search.cpp -o /tmp/fmm-group-search
python3 construction/grouped_counts.py --search /tmp/fmm-group-search
~~~

The ternary 75-product outer scheme improves 33 formats directly. The rational 75-product variant improves 30 of those formats. The 73-product input improves none in this search. The three sums bring the total to 36. This comparison fixes the input schemes, coordinates, grouping rule and range of dimensions. It does not establish priority or optimality.
