from generate import lcm, Form, F, np, normalize
from lin import shorten, solve


def bridge(rows, N, r=2, cut=2):
    # Find this constellation in the decomposition produced in pan.py.
    group = {l[-1]: (t, tr) for l, t, *tr in rows if l[:2] == ("B", r)}
    ids = [9, 11, 3, 8, 22]
    slots = [N * (N - cut), N * N, N * (N - cut)]
    vectors = [
        [(tuple(tr[i].get(j, 0) for j in range(slots[i]))) for i in [2, 0, 1]]
        for t, tr in map(group.get, ids)
    ]
    X, Y, Z = [vectors[i][0] for i in (0, 2, 4)]
    y, z = solve(zip(Y, Z, X), 2)
    for (f, v), c in zip(zip(ids, vectors), [1, 1, y, y, z]):
        v[0] = tuple(q * c for q in v[0])
        v[2] = tuple(q * group[f][0] / c for q in v[2])
    new = shorten(vectors)

    def asform(x):
        D = lcm(*(q.denominator for q in x))
        return Form(np.array([int(a * D) for a in x], dtype=object), D)

    other = [row for row in rows if not (row[0][:2] == ("B", r) and row[0][-1] in ids)]
    other.extend(
        normalize(
            [
                (("G", r, i), F(1), asform(a), asform(b), asform(c))
                for i, (c, a, b) in enumerate(new)
            ]
        )
    )
    assert len(other) == len(rows) - 1
    return other
