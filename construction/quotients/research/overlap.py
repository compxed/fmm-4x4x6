"""Check whether a minimal rectangular completion can share a pair with the grid."""
from rebuild import (g, read_json, cases, original, choose, project, reduced,
                     source_pairs, it, span_maps)
from structure import rank, nz


def audit(name, m, k, n, pairs, S, V):
    cross = set()
    for u, w in pairs:
        for x, y in it.product(g.matrix(u, k), g.matrix(w, n)):
            if any(x) and any(y):
                cross.add(g.primitive(g.kron(x, y)))
    E = [dict(nz(t)) for t in sorted(cross)]
    D = [dict(nz(g.primitive(g.kron(s, v)))) for s in S for v in V]
    grid, extra, joint = rank(E), rank(D), rank(E+D)
    # Verify also that these dimensions are realized by scalar slices.
    from structure import eye, scalar
    old = source_pairs(pairs)
    r = rank(old)
    full = rank(old + [scalar(m, k, n, e) for e in eye(k*n)])
    print(name, 'U-W ranks', r, full, 'cross', grid, 'rectangle', extra, 'joint', joint,
          'intersection', grid + extra - joint, flush=True)
    if not (joint == k*n == grid + extra and full - r == extra == len(D)):
        raise ValueError(name)


def main():
    for n in (21, 22, 23):
        spec = read_json(f'rect{n}.json')
        S, V, T = [spec[k] for k in ('S','V','T')]
        pairs = reduced(g.tetra_base()[0], T)
        A = span_maps(T)
        audit(f'3x8x{n}', 3, 8, n, pairs, S, g.mul(V,A))
    for n, d, S, b, *rest in cases:
        if not b:
            continue
        groups = choose(n, d, S, b, *rest)
        flat = [[i*n+j for i,j in group] for group in groups]
        pairs = project(original(n), n*n, flat[:d])
        pivots = [t[0] for t in flat[:d]]
        V = [[int(i in group) for i in range(n*n) if i not in pivots] for group in flat[d:]]
        audit(f'4x{n}x{n*n-d}', n, 4, n*n-d, pairs, S, V)


if __name__ == '__main__':
    main()
