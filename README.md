# A 72-product algorithm for 4 × 4 by 4 × 6 matrix multiplication

The product of a 4 × 4 matrix and a 4 × 6 matrix can be computed with **72 bilinear products**. The first 48 come from triangles in three sign matrices. Twelve correction blocks contribute two products each. This repository provides all coefficients for that algorithm and two larger products, together with a standalone exact checker.

All three schemes work over any associative ring with identity in which 2 is invertible. Every product multiplies a linear form in the first input by a linear form in the second, in that order. This also works for matrix blocks. Additions and multiplication by fixed scalar coefficients are excluded from the count.

## Three upper bounds

The format ⟨m,k,n⟩ means (m × k) by (k × n). The comparison uses the [Lille digest of 16 December 2026](https://github.com/sedoglavic/fmm_digest/blob/292ac448da19ffbcaa4df8a9a425dc78834e2d5a/fmm_sota.json) and the [Matrix Multiplication Catalog (MMC) of 27 December 2026](https://github.com/solven-eu/matmulcatalog/tree/0f5e72d713636ef5458793d61a0aa17676031566/docs/catalog) over ℚ. Each file contains a complete scheme.

| Format | Lille | MMC | Products here | Construction | Equations | Coefficients |
|---|---:|---:|---:|---|---:|---|
| ⟨4,4,6⟩ | 73 | 73 | **72** | 48 + 12 × 2 | 9,216 | [MMC JSON](schemes/4x4x6_m72_Q.json) · [Text](schemes/4x4x6_72.txt) |
| ⟨4,4,16⟩ | 188 | 188 | **187** | 72 + 115 | 65,536 | [MMC JSON](schemes/4x4x16_m187_Q.json) · [Text](schemes/4x4x16_187.txt) |
| ⟨4,4,26⟩ | 303 | 303 | **302** | 72 + 115 + 115 | 173,056 | [MMC JSON](schemes/4x4x26_m302_Q.json) · [Text](schemes/4x4x26_302.txt) |

The two larger schemes append one or two copies of [Andrew Perminov's 115-product scheme](SOURCES.md) for ⟨4,4,10⟩. The bounds also apply to permutations of the three dimensions. These are exact tensor rank **upper bounds**. Neither optimality nor historical priority is asserted.

- **MMC** — [Repository index](matmulcatalog-index.json) with paths, SHA-256 hashes, coefficient class `Q`, construction and attribution.
- **Lille** — [Proposed three-row patch](catalogue/fmm_digest.patch) and [instructions for testing the patch](catalogue/README.md).

## Verify the files

Run from the repository root with Python 3.10 or later. No installation or network connection is needed.

```sh
python3 verify.py schemes/*.json
python3 verify.py
```

The first command checks all **247,808 Brent equations** across the three MMC files. The second runs the same checks separately on both encodings, for 495,616 checks in six files. [verify.py](verify.py) clears powers of two and compares every coefficient using integer arithmetic. It reads no construction code, index, or auxiliary scheme by default. A malformed file or failed identity produces a nonzero exit status.

```sh
python3 verify.py schemes/4x4x6_m72_Q.json
python3 verify.py --seeds
python3 -m unittest discover -s tests -v
sha256sum --check SHA256SUMS
```

The second command includes the auxiliary scheme, for 521,216 checks. The tests compare the two encodings coefficient by coefficient, validate the index and exercise noncommuting 2 × 2 blocks. They also check that the verifier rejects incorrect signs, output order, ranks and malformed rows.

## Read the coefficients

Each product adds the following contribution to a result initialized to zero.

$$
C_{i\ell} \mathrel{+}= W_{i\ell}
\left(\sum_{a,b} U_{ab} A_{ab}\right)
\left(\sum_{c,d} V_{cd} B_{cd}\right).
$$

**[MMC JSON](https://github.com/solven-eu/matmulcatalog/blob/0f5e72d713636ef5458793d61a0aa17676031566/PUBLISHING_SCHEMES.md)** uses the dense row layout. The key `n` holds the dimension triple and `m` holds the number of products. Each array `u`, `v`, `w` has one full row per product. Integers are JSON integers and nonintegral rationals are strings such as `"-1/4"`. For zero-based indices, use the following offsets within a row.

| Factor | Shape | MMC JSON | Text |
|---|---|---|---|
| U | m × k | `i*k+j` | `i*k+j` |
| V | k × n | `j*n+l` | `j*n+l` |
| W | m × n | `l*m+i` (column-major) | `i*n+l` (row-major) |

**Text** files have no header. Each line contains U, V and W concatenated in that order, all row-major, with whitespace-separated integers or fractions and no omitted zeroes. For example, each of the 72 rows of the base file contains 16 + 24 + 24 = 64 numbers.

## Reproduce the construction

```sh
python3 construction/build.py
```

This checks all six files byte for byte using the base text file and [Perminov's scheme](construction/seeds/4x4x10_115.txt). Add `--out DIR` to write the six files to a separate directory.

The following optional commands require SymPy (tested with 1.14.0). Run without Python's `-O` flag.

```sh
python3 construction/build.py --from-signs
python3 construction/tangent_446.py
```

The first command reconstructs the base family from its sign matrices and block weights, verifies the identity symbolically for an invertible parameter, specializes to t = 1 and compares all six files. The second certifies the tangent-space dimension at t = 1 in characteristic zero. See the [construction and proof](CONSTRUCTION.md) for details.

## Credits and scope

Bartosz Paprzycki ([@compxed](https://github.com/compxed)) publishes the base scheme and the one-parameter construction here. [Smirnov's 2023 algorithm](https://www.researchgate.net/publication/366989954_Bilinear_Algorithm_4_4_6_73_for_Matrix_Multiplication) uses 73 products for ⟨4,4,6⟩. The 48-product square algorithm studied by [Dumas, Pernet and Sedoglavic](https://arxiv.org/abs/2506.13242) motivated the construction. See [sources and notices](SOURCES.md) for the comparison data, the auxiliary scheme and its MIT licence.
