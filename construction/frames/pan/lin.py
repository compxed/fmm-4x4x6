from fractions import Fraction as Q


def lin(a, x, b, y):
    if len(x) != len(y):
        raise ValueError("incompatible vector sizes")
    return tuple(a * u + b * v for u, v in zip(x, y))


def echelon(rows, width):
    """Gauss-Jordan elimination in the first width columns over the rationals."""
    rows = [list(map(Q, row)) for row in rows]
    pivots = []
    for j in range(width):
        i = len(pivots)
        lead = next((h for h in range(i, len(rows)) if rows[h][j]), None)
        if lead is None:
            continue
        rows[i], rows[lead] = rows[lead], rows[i]
        rows[i] = [x / rows[i][j] for x in rows[i]]
        for h, row in enumerate(rows):
            if h != i and row[j]:
                rows[h] = list(lin(1, row, -row[j], rows[i]))
        pivots.append(j)
    return rows, pivots


def solve(rows, width):
    rows, pivots = echelon(rows, width)
    if any(row[-1] for row in rows[len(pivots) :]):
        raise ValueError("no compatible common direction")
    x = [Q(0)] * width
    for i, j in enumerate(pivots):
        x[j] = rows[i][-1]
    return x


def shorten(terms):
    """Take a 2+2+1 grouping on the first axis with X=Y+Z.

    The normalization of the three first-axis vectors is assumed.
    It is not necessary to know a preferred basis or a generator's indices.
    """
    (X, A, a), (X1, B, b), (Y, C, c), (Y1, D, d), (Z, E, r) = terms
    if X1 != X or Y1 != Y or X != lin(1, Y, 1, Z):
        raise ValueError("expected first factors X, X, Y, Y, Z with X=Y+Z")

    # Express the last right factor in the first two right directions.
    m, n = solve(zip(a, b, r), 2)
    # Choose v = s*A + t*B = u*C + w*D with m*s + n*t = 1.
    system = [(i, j, -k, -l, 0) for i, j, k, l in zip(A, B, C, D)]
    s, t, u, w = solve(system + [(m, n, 0, 0, 1)], 4)
    v = lin(s, A, t, B)

    result = [
        (X, lin(-n, A, m, B), lin(-t, a, s, b)),
        (Y, C, lin(1, c, u, r)),
        (Y, D, lin(1, d, w, r)),
        (Z, lin(1, E, 1, v), r),
    ]
    return result
