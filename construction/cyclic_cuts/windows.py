"""Project the shared stages and close the boundary with one smaller product."""
from fractions import Fraction
import numpy as np
from construction.window_cuts.unequal import stages, linear_form, primitive, split_scale
from construction.cyclic_windows.scale import balance
from construction.diagonal.combine import permute
from construction.diagonal.project import remove
from construction.window_cuts.check import verify


def read_block(scheme, shape):
    dims = scheme['n']
    verify(scheme)
    factors = []
    for i, label in enumerate('uvw'):
        v = [[Fraction(x) if type(x) is str else x for x in line] for line in scheme[label]]
        factors.append(np.array(v, dtype=object).reshape(-1, dims[i], dims[(i+1) % 3]))
    return tuple(permute(dims, shape, factors))


def build(a, p, r, frame, seed, third=False, regular=None):
    """The one-cut plans record exact relations for the regular stages."""
    if not 1 <= r <= p-a:
        raise ValueError('1 <= r <= p-a is required')
    b, L, n = p+1, p+1-r, 2*p+2-r-int(third)
    prefix_only = regular is not None
    if prefix_only:
        if third:
            raise ValueError("the third cut requires the second")
        n += 1
    block = read_block(seed, [r, a, b if prefix_only else p])

    def project(U, V, W):
        u = U[:, 1:].copy()
        u[:, :r] -= U[:, :1]
        v = V[1:].copy()
        total = V[:r+1].sum(axis=0)
        v[r-1] -= total
        v[r] += total
        if prefix_only:
            return u, v, W
        v, w = np.delete(v, b, axis=1), np.delete(W, b, axis=0)
        if third:
            w = w.copy()
            w[:L-1] -= w[L-1]
            v, w = np.delete(v, L-1, axis=1), np.delete(w, L-1, axis=0)
        return u, v, w

    groups = [[] for _ in range(b+1)]
    rows = []
    gen = stages(a, b, r, frame)
    for h in range(L):
        for i in range(a+1):
            for j in range(b+1):
                if (i, j) in [(0, b), (a, 0)]:
                    continue
                u, v, w = project(*next(gen))
                if prefix_only:
                    if u.any() and v.any() and w.any():
                        rows.append((u, v, w))
                    continue
                label = (r+1+h+j) % (b+1)
                if label == r or (h == 0 and i == 0 and j == L-1):
                    assert not u.any() or not v.any() or not w.any()
                    continue
                groups[label].append((u, v, w))
    try:
        next(gen)
        raise ValueError('unexpected stage')
    except StopIteration as tail:
        _, Y, v, z, _, g, omega, _, y0 = tail.value

    if prefix_only:
        factors = [np.stack(side).astype(object) for side in zip(*rows)]
        for axis, relations in regular:
            factors = remove(factors, axis, relations)
        rows = list(zip(*factors, strict=True))
        assert len(rows) == L*((a+1)*(b+1)-2)-a-b
    else:
        # In each selected group t, sum(W tensor U) = sum(W tensor U) in group b.
        for t in list(range(r)) + (list(range(r+1, b)) if third else []):
            _, pivot, _ = groups[t].pop()
            for _, V, _ in groups[t]:
                V -= pivot
            for _, V, _ in groups[b]:
                V += pivot
        rows = [triple for group in groups for triple in group]
    for i in range(0 if third else a):
        for s in range(r):
            rows.append(project(Y[i, s], v[i, s]+z[s, s], g[i]))

    # The entire remaining contraction is one standard matrix product.
    E = np.eye(a, dtype=int)
    ys = np.stack([[np.outer(e, t) for t in y0[1:r+1]] for e in E])
    diff = omega.copy()
    diff[:r-1] -= omega[1:r]
    if not prefix_only:
        diff = np.delete(diff, r, axis=0)
        z = np.delete(z, r, axis=1)
    ws = np.stack([[np.outer(o, e) for o in diff] for e in E])
    for A, B, C in zip(*block, strict=True):
        rows.append(project(linear_form(A.T, ys), linear_form(C.T, z), linear_form(B, ws)))
    if not prefix_only:
        assert len(rows) == (a+1)*p*L + (a-1)*b + seed['m'] - int(third)*(a*r+L-1)
    live = [row for row in rows if all(M.any() for M in row)]
    return balance(list(primitive(live)), [a, p, n], choose=split_scale)[0]
