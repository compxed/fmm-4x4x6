from generate import gcd, lcm, F, decomposition


def substitute(ts, trans):
    """Exact sparse right substitution per axis."""
    factors = []
    for T in trans:
        if T is None:
            factors.append(None)
            continue
        den = lcm(*(int(y.q) for y in T.todok().values()))
        data = [[] for _ in range(T.rows)]
        for (i, j), v in T.todok().items():
            data[i].append((j, int(den * v)))
        factors.append((den, data))
    out = []
    for tag, c, *r in ts:
        tr = []
        for a, L in zip(r, factors):
            if L is None:
                tr.append(a)
                continue
            den, data = L
            v = {}
            for i, z in a.items():
                for j, u in data[i]:
                    v[j] = v.get(j, 0) + u * z
            v = {i: z for i, z in v.items() if z}
            if not v:
                break
            g = gcd(*v.values())
            if v[min(v)] < 0:
                g = -g
            tr.append({i: z // g for i, z in v.items()})
            c *= F(g, den)
        if len(tr) == 3:
            out.append((tag, c, *tr))
    return out


def key(v):
    return tuple(sorted(v.items()))


def combine(rows, verbose=False):
    while True:
        before = len(rows)
        for k in range(3):
            idx = {}
            new = []
            for tag, t, *tr in rows:
                a = tuple(key(tr[i]) for i in range(3) if i != k)
                if a in idx:
                    h = idx[a]
                    label, wt, *cols = new[h]
                    if verbose:
                        print("merge", label, tag, k)
                    den = lcm(wt.denominator, t.denominator)
                    x = {i: int(wt * den) * v for i, v in cols[k].items()}
                    y = int(t * den)
                    for i, v in tr[k].items():
                        x[i] = x.get(i, 0) + v * y
                    x = {i: v for i, v in x.items() if v}
                    if not x:
                        new[h] = None
                        del idx[a]
                        continue
                    g = gcd(*x.values())
                    if x[min(x)] < 0:
                        g = -g
                    cols[k] = {i: v // g for i, v in x.items()}
                    new[h] = (label, F(g, den), *cols)
                else:
                    idx[a] = len(new)
                    new.append((tag, t, *tr))
            rows = [row for row in new if row is not None]
        if len(rows) == before:
            return rows


def indexed(f):
    from collections import Counter

    count = Counter()
    for tag, c, *v in decomposition(f):
        i = count[tag]
        count[tag] += 1
        yield (*tag, i), c, *v
