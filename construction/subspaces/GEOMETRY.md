# Projecting a whole subspace

[Construction](README.md) · [Layer theorem](PROOF.md) · [Exact computation](geometry.py) · [Output](geometry.txt)

## What a projection measures

For a fixed ordered scheme $(X_i,Y_i,W_i)_{i=1}^n$ of format $\langle a,b,c\rangle$, take a subspace $K$ of dimension $k$ in $\mathbb Q^c$. Choose a full row rank matrix $T$ with kernel $K$. Its rows describe the quotient by $K$. Put

$$
H(T)=\left[\operatorname{vec}(X_i)\otimes\operatorname{vec}(W_iT^\mathsf T)\right]_{i=1}^n,\qquad
e(K)=n-\operatorname{rank}H(T).
$$

Each bracketed pair is a column. Changing the basis of the quotient preserves the rank. This nullity counts relations on the output side, including individual zero columns. The cost of the resulting short layer also depends on the right input projection and the order of the eliminations.

Suppose the original columns are independent and span $L$. After grouping the last coordinate separately, write their ambient space as $E\otimes\mathbb Q^c$. Then $e(K)=\dim(L\cap(E\otimes K))$. For disjoint subspaces $K_1,K_2$ with zero intersection the two corresponding intersections inside $L$ sum directly. Hence

$$
e(K_1+K_2)\ge e(K_1)+e(K_2).
$$

The best plane can even exceed twice the best line. In the 48-term scheme below, the two maxima are 18 and 8.

## Maximal nullities over the rationals

These maxima use the exact [coefficient lists and orientations](blocks.json.gz) supplied here. Each column $k$ is the dimension removed.

| Format | Terms | Prime | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| ⟨8,3,3⟩ | 55 | 5 | 9 | 20 | | | |
| ⟨4,4,4⟩ | 48 | 5 | 8 | 18 | 32 | | |
| ⟨4,4,6⟩ | 72 | 3 | 8 | 18 | 32 | 42 | 56 |
| ⟨3,3,6⟩ | 40 | 3 | 4 | 8 | 13 | 20 | 29 |

**Upper bound.** Take any rational $T$. Choose a nonzero maximal minor of least $p$-adic valuation. By row operations turn its columns into the identity. Cramer's rule writes each remaining entry as a ratio of maximal minors with denominator a unit after cancellation of powers of $p$. Reduction preserves the row rank. The coefficients of the block are also integral at $p$. Thus the rank of $H$ can only fall on reduction, so the maximum nullity over $\mathbb F_p$ bounds the rational maximum from above.

[grass.cpp](grass.cpp) enumerates all reduced row echelon matrices with $c-k$ independent rows over $\mathbb F_p$. The checker compares the count with the Gaussian binomial coefficient $\prod_{j=0}^{k-1}(p^c-p^j)/(p^k-p^j)$. For every entry [geometry.py](geometry.py) checks a matching rational witness by exact elimination. This proves equality for these particular projections.

## Recovering every maximiser for ⟨3,3,6⟩

All 40 matrices on each of the $Y$ and $W$ sides have rank three. Intersect the row spaces of pairs of output matrices, retaining intersections of dimension one. They give six independent lines $R$. The same procedure on the right input gives six lines $S$ in the dual space.

Each choice of five lines in $R$ spans a hyperplane. Combine their six normals with the six from $S$, then intersect the hyperplanes of every five independent normals. This gives 122 distinct lines. Exactly 16 attain $e=4$. Each lies on three hyperplanes from each group.

* Pairs of the 16 lines span all 120 maximising planes.
* Triples give 60 of the 64 maximising three-dimensional spaces. Triples from $R$ supply the other four.
* The 440 four-dimensional spans of exceptional lines reach at most 18. The maximum is 20. Retaining full subspaces therefore matters even when all best lines are known.

For each $k$ the checker also tries spans of $k$ lines from $R$ and annihilators of $6-k$ lines from $S$. Together these constructions give **16, 120, 64, 12 and 6** rational maximisers in dimensions one through five. The counts hold for both axis orders `012` and `102`.

**Completeness.** For a fixed $k$ the rational witnesses reduce to distinct points and exhaust the maximisers over $\mathbb F_3$. To prove uniqueness above each of those points, normalise an invertible column minor of $T$ to the identity. There are $k(c-k)$ free coordinates in this chart. With $H=H(T)$ the map

$$
D\longmapsto\big(x\longmapsto[(dH)_D x]\big)
\quad\text{in }\operatorname{Hom}(\ker H,\operatorname{coker}H)
$$

has rank $k(c-k)$ at each modular maximiser. The code applies the derivative in each coordinate to a basis of the kernel, reduces the results modulo the column span and checks their independence.

If two different rational maximisers reduced to the same point, their normalised coordinates would differ by $3^m D$ with $m\ge1$ and $D$ nonzero modulo three. Their ranks equal the modular rank. Fix a square minor of that rank invertible modulo three. Its Schur complement vanishes at both lifts. Subtract the equations, divide by $3^m$ and reduce modulo three. This gives the vanishing derivative of the Schur complement, equivalently $[(dH)_D x]=0$ for every $x\in\ker H$. Indeed, eliminating the pivot rows and columns identifies the remaining input coordinates with the kernel and projects the outputs to the cokernel. This contradicts full differential rank. Each point has a unique rational maximising lift.

## From relations to products

At width four in the 40-term block the two projected pair matrices each have nullity eight. Eliminating eight dependencies on the right input side also kills one output matrix, leaving 31 terms. At width five four eliminations leave 36 terms. [edge.py](edge.py) checks both projections and their exact remaining coefficients. The [family bound](PROOF.md#one-short-width) uses these active counts.

The [wider survey](iterations.csv) records a finite search for additional single directions by repeated intersections. Its modular nullities are exploratory. Only the fixed projection problems proved above have exhaustive maxima here. They impose no general lower bound on the number of multiplications.
