# Exact matrix multiplication schemes for 18 formats

This repository gives complete rational coefficients, reproducible constructions and an [independent verifier](verify.py). The format ⟨m,k,n⟩ means multiplying an m × k matrix by a k × n matrix. Each product multiplies a linear form in the first input by one in the second, in that order. The counts exclude additions and multiplication by fixed scalars.

**15 interpolation schemes and restrictions** include 151 products for ⟨6,6,6⟩, 420 for ⟨3,7,28⟩ and 1220 for ⟨10,10,20⟩. The [earlier three schemes](#three-schemes-from-the-triangle-construction) start from 72 products for ⟨4,4,6⟩. All counts are tensor rank upper bounds. The comparisons below do not establish priority or optimality.

[MMC index](matmulcatalog-index.json) · [JSON and plain text](schemes/) · [Lille tensors](catalogue/maple/) · [Lille patches](catalogue/) · [Sources](SOURCES.md)

## Verify the coefficients

Run at the repository root with Python 3.10 or later. These commands use only the standard library and require no network access.

```sh
python3 verify.py --interpolation
python3 verify.py schemes/*.json
python3 verify.py
```

| Selection | Files | Exact coefficient checks |
|---|---:|---:|
| 15 interpolation schemes and restrictions in TXT, MMC JSON and Maple | 45 | 28,081,797 |
| All 18 MMC JSON files | 18 | 9,608,407 |
| All published encodings of the 18 schemes | 51 | 28,577,413 |

The first selection checks **9,360,599 Brent equations per encoding**. For each basis matrix A = Eᵢⱼ, the verifier checks that the induced map from B to C copies row j of B into row i of C and sets all other rows to zero. It clears denominators separately in the three factors and compares every coefficient using arbitrary-precision integers. It imports no construction code and reads neither the index nor a second encoding as an oracle. A malformed file or failed identity gives a nonzero exit status.

```sh
python3 verify.py schemes/6x6x6_m151_Q.json
python3 verify.py schemes/4x4x6_72.txt
python3 verify.py --seeds
python3 -m unittest discover -s tests -v
sha256sum --check SHA256SUMS
```

The `--seeds` option includes the 115-product auxiliary scheme. The tests compare the encodings coefficient by coefficient, validate the index, exercise noncommuting 2 × 2 blocks and check rejection of corrupted inputs. Maple files are parsed as data. No Maple installation was used for these checks.

## Fifteen schemes from interpolation

Eight schemes follow directly from the [interpolation identity](INTERPOLATION.md). Seven others restrict the columns of a larger scheme. The construction column gives the type (r,s,t) or the parent format and the number of columns removed. Each row works over any associative ring with identity in which the listed primes are invertible. This includes matrix blocks over such rings.

The comparison uses the [Lille website](https://fmm.univ-lille.fr/) as read on 28 December 2026 and the [pinned MMC table](https://github.com/solven-eu/matmulcatalog/tree/73860ff57aad086463310d25fcd7cefd36b3f1ff/docs/catalog) for exact noncommutative schemes over ℚ. See [comparison details](SOURCES.md#interpolation-schemes) for the differences between the Lille website and its GitHub digest.

| Format | Lille | MMC | Products here | Construction | Invert | Coefficients |
|---|---:|---:|---:|---|---|---|
| ⟨3,4,10⟩ | 92 | 92 | **90** | (1,2,3) | 2, 3 | [JSON](schemes/3x4x10_m90_Q.json) · [TXT](schemes/3x4x10_90.txt) · [Maple](catalogue/maple/3x4x10_rank90_tensor.mpl) |
| ⟨3,5,15⟩ | 169 | 169 | **165** | (1,2,4) | 2, 3, 5 | [JSON](schemes/3x5x15_m165_Q.json) · [TXT](schemes/3x5x15_165.txt) · [Maple](catalogue/maple/3x5x15_rank165_tensor.mpl) |
| ⟨3,6,20⟩ | 268 | 268 | **265** | ⟨3,6,21⟩ − 1 col. | 2, 3, 5 | [JSON](schemes/3x6x20_m265_Q.json) · [TXT](schemes/3x6x20_265.txt) · [Maple](catalogue/maple/3x6x20_rank265_tensor.mpl) |
| ⟨3,6,21⟩ | 280 | 280 | **273** | (1,2,5) | 2, 3, 5 | [JSON](schemes/3x6x21_m273_Q.json) · [TXT](schemes/3x6x21_273.txt) · [Maple](catalogue/maple/3x6x21_rank273_tensor.mpl) |
| ⟨3,7,25⟩ | 391 | 391 | **390** | ⟨3,7,28⟩ − 3 col. | 2, 3, 5, 7 | [JSON](schemes/3x7x25_m390_Q.json) · [TXT](schemes/3x7x25_390.txt) · [Maple](catalogue/maple/3x7x25_rank390_tensor.mpl) |
| ⟨3,7,26⟩ | 406 | 406 | **401** | ⟨3,7,28⟩ − 2 col. | 2, 3, 5, 7 | [JSON](schemes/3x7x26_m401_Q.json) · [TXT](schemes/3x7x26_401.txt) · [Maple](catalogue/maple/3x7x26_rank401_tensor.mpl) |
| ⟨3,7,27⟩ | 422 | 421 | **411** | ⟨3,7,28⟩ − 1 col. | 2, 3, 5, 7 | [JSON](schemes/3x7x27_m411_Q.json) · [TXT](schemes/3x7x27_411.txt) · [Maple](catalogue/maple/3x7x27_rank411_tensor.mpl) |
| ⟨3,7,28⟩ | 438 | 437 | **420** | (1,2,6) | 2, 3, 5, 7 | [JSON](schemes/3x7x28_m420_Q.json) · [TXT](schemes/3x7x28_420.txt) · [Maple](catalogue/maple/3x7x28_rank420_tensor.mpl) |
| ⟨3,8,31⟩ | 554 | 553 | **552** | ⟨3,8,36⟩ − 5 col. | 2, 3, 5, 7 | [JSON](schemes/3x8x31_m552_Q.json) · [TXT](schemes/3x8x31_552.txt) · [Maple](catalogue/maple/3x8x31_rank552_tensor.mpl) |
| ⟨3,8,32⟩ | 573 | 570 | **566** | ⟨3,8,36⟩ − 4 col. | 2, 3, 5, 7 | [JSON](schemes/3x8x32_m566_Q.json) · [TXT](schemes/3x8x32_566.txt) · [Maple](catalogue/maple/3x8x32_rank566_tensor.mpl) |
| ⟨4,5,32⟩ | 466 | 466 | **463** | ⟨4,5,35⟩ − 3 col. | 2, 3, 5 | [JSON](schemes/4x5x32_m463_Q.json) · [TXT](schemes/4x5x32_463.txt) · [Maple](catalogue/maple/4x5x32_rank463_tensor.mpl) |
| ⟨6,6,6⟩ | 153 | 153 | **151** | (2,2,2) | 2, 3 | [JSON](schemes/6x6x6_m151_Q.json) · [TXT](schemes/6x6x6_151.txt) · [Maple](catalogue/maple/6x6x6_rank151_tensor.mpl) |
| ⟨6,10,10⟩ | 406 | 406 | **395** | (2,2,3) | 2, 3, 5 | [JSON](schemes/6x10x10_m395_Q.json) · [TXT](schemes/6x10x10_395.txt) · [Maple](catalogue/maple/6x10x10_rank395_tensor.mpl) |
| ⟨6,15,15⟩ | 859 | 859 | **855** | (2,2,4) | 2, 3, 5 | [JSON](schemes/6x15x15_m855_Q.json) · [TXT](schemes/6x15x15_855.txt) · [Maple](catalogue/maple/6x15x15_rank855_tensor.mpl) |
| ⟨10,10,20⟩ | 1246 | 1246 | **1220** | (2,3,3) | 2, 3, 5 | [JSON](schemes/10x10x20_m1220_Q.json) · [TXT](schemes/10x10x20_1220.txt) · [Maple](catalogue/maple/10x10x20_rank1220_tensor.mpl) |

For **⟨6,6,6⟩**, the three levels have 90 + 60 + 1 = **151** products. The file uses the projective nodes ∞, 0, 1, −1, 2 and 1/2. The largest individual denominator is 108. The **least common denominator is 216**. For example, the coefficient of product 94 in C[3,2] is −1/8, using one-based indices. The supplied scheme works over ℤ[1/6]. Choosing six distinct projective points in the [general construction](INTERPOLATION.md) gives the same upper bound over any field with at least five elements.

### Reproduce all 45 interpolation files

```sh
python3 construction/interpolation.py
```

The [generator](construction/interpolation.py) builds the factors from the node sets and computes the restrictions by exact elimination. It compares all 45 files byte for byte. Use `--out DIR` to write the same directory structure elsewhere. Regeneration needs only Python's standard library.

## Three schemes from the triangle construction

The ⟨4,4,6⟩ scheme uses 48 triangle products and 12 correction blocks of two products each. The two larger schemes append one or two copies of [Andrew Perminov's 115-product scheme](SOURCES.md) for ⟨4,4,10⟩. All three work over ℤ[1/2]. The comparison uses the [Lille digest of 16 December 2026](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) and the [MMC table of 27 December 2026](https://github.com/solven-eu/matmulcatalog/tree/0f5e72d713636ef5458793d61a0aa17676031566/docs/catalog) over ℚ.

| Format | Lille | MMC | Products here | Construction | Equations | Coefficients |
|---|---:|---:|---:|---|---:|---|
| ⟨4,4,6⟩ | 73 | 73 | **72** | 48 + 12 × 2 | 9,216 | [MMC JSON](schemes/4x4x6_m72_Q.json) · [Text](schemes/4x4x6_72.txt) |
| ⟨4,4,16⟩ | 188 | 188 | **187** | 72 + 115 | 65,536 | [MMC JSON](schemes/4x4x16_m187_Q.json) · [Text](schemes/4x4x16_187.txt) |
| ⟨4,4,26⟩ | 303 | 303 | **302** | 72 + 115 + 115 | 173,056 | [MMC JSON](schemes/4x4x26_m302_Q.json) · [Text](schemes/4x4x26_302.txt) |

```sh
python3 construction/build.py
```

This compares all six files byte for byte using the base text file and [Perminov's scheme](construction/seeds/4x4x10_115.txt). Add `--out DIR` to write the six files to a separate directory.

The following optional commands require SymPy (tested with 1.14.0). Run without Python's `-O` flag.

```sh
python3 construction/build.py --from-signs
python3 construction/tangent_446.py
```

The first command reconstructs the base family from its sign matrices and block weights, verifies the identity symbolically for an invertible parameter, specializes to t = 1 and compares all six files. The second certifies the tangent-space dimension at t = 1 in characteristic zero. See the [triangle construction and proof](CONSTRUCTION.md).

## Coefficient conventions

Each product adds the following contribution to a result initialized to zero.

$$
C_{i\ell} \mathrel{+}= W_{i\ell}
\left(\sum_{a,b} U_{ab} A_{ab}\right)
\left(\sum_{c,d} V_{cd} B_{cd}\right).
$$

[MMC JSON](https://github.com/solven-eu/matmulcatalog/blob/73860ff57aad086463310d25fcd7cefd36b3f1ff/PUBLISHING_SCHEMES.md) uses dense rows and class `Q`. The key `n` holds the dimension triple and `m` holds the number of products. Arrays `u`, `v` and `w` each contain one full row per product. Integers are JSON integers. Other rationals are strings such as `"-1/8"`. The offsets below start at zero.

| Factor | Shape | MMC JSON | Text |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` (column-major) | `i*n+l` (row-major) |

Text files have no header. Each line contains U, V and W concatenated in that order, all row-major, with whitespace-separated integers or fractions and no omitted zeroes. The [Lille files](catalogue/maple/) contain Maple triads with matrices U, V and the transpose of W. Each scheme also applies to permutations of the three dimensions by the symmetries of the matrix multiplication tensor.

## Credits and scope

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the coefficients and constructions here. [Smirnov's 2023 algorithm](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication) uses 73 products for ⟨4,4,6⟩. The 48-product square algorithm studied by [Dumas, Pernet and Sedoglavic](https://arxiv.org/abs/2506.13242) motivated the triangle construction. See [sources and notices](SOURCES.md) for comparison data, the auxiliary scheme and its MIT licence.
