"""Exact node grids for <4,n,n^2> with n = 5,6. See NODE_GRIDS.md.

All linear algebra uses rational numbers. The sparse solve recovers the block
corrections in interpolation coordinates, without numerical pivot selection.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

from build import Scheme
from grid_349 import add, dot, solve
from interpolation import primitive


def reduce_rows(rows):
    """Return a reduced basis and the pivot columns. Allow redundant rows."""
    basis = {}
    for row in rows:
        v = list(row)
        for j, r in basis.items():
            if v[j]:
                v = [x-v[j]*y for x, y in zip(v, r)]
        j = next((i for i, x in enumerate(v) if x), None)
        if j is None:
            continue
        v = [F(x, v[j]) for x in v]
        for k, r in basis.items():
            if r[j]:
                basis[k] = [x-r[j]*y for x, y in zip(r, v)]
        basis[j] = v
    pivots = sorted(basis)
    return [basis[j] for j in pivots], pivots


def nullspace(rows, width):
    reduced, pivots = reduce_rows(rows)
    for j in range(width):
        if j not in pivots:
            v = [0]*width
            v[j] = 1
            for i, r in zip(pivots, reduced):
                v[i] = -r[j]
            yield v


def inverse(rows):
    n = len(rows)
    matrix = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(rows)]
    reduced, pivots = reduce_rows(matrix)
    if pivots != list(range(n)):
        raise ValueError("singular basis")
    return [r[n:] for r in reduced]


def coordinates(columns, rows):
    """Express a matrix, given by rows, in the specified column basis."""
    _, pivots = reduce_rows(columns)
    basis = [[col[i] for col in columns] for i in pivots]
    samples = [rows[i] for i in pivots]
    return [[dot(weights, v) for v in zip(*samples)] for weights in inverse(basis)]


def lagrange(x, nodes):
    return tuple(prod(F(x-z, a-z) for z in nodes if z != a) for a in nodes)


def nonzero(row):
    return [(i, x) for i, x in enumerate(row) if x]


class Grid:
    def __init__(self, n):
        if n not in (5, 6):
            raise ValueError("implemented grids have n = 5 or 6")
        self.n = n
        self.labels = range(n+1)
        self.z = (0, 1, -1, 2, -2, 3, -3)[:n+1]
        self.p = [lagrange(x, self.z[3:5]) for x in self.z]
        self.q = [lagrange(x, self.z[:n]) for x in self.z]
        # The d probes have s=z_3 and t running over the other n-1 nodes.
        self.probes = [i for i in range(n) if i != 3]
        self.theta = [self.sample(lambda s, t: (t-s)*t**e) for e in range(n-1)]
        self.inv = inverse([[v[i] for v in self.theta] for i in self.probes])

    def sample(self, fn):
        return tuple(fn(s, t) for s, t in product(self.z[3:5], self.z[:self.n]))

    def lift(self, i, k):
        z = self.z
        den = prod(z[i]-x for x in z if x != z[i])
        rest = [z[j] for j in self.labels if j not in (i, k)]
        return self.sample(lambda s, t: F((s-z[k])*prod(t-x for x in rest), den))

    def edge(self, i, j):
        i, j = sorted((i, j))
        return tuple(int(h == i)-int(h == j) for h in range(self.n))

    def point(self, i, j, k):
        i, j, k = sorted((i, j, k))
        return add(self.edge(i, j), self.edge(i, k))

    @staticmethod
    def form(f, i, j, basis):
        return tuple(a*b*c for a, b, c in product(f, basis[i], basis[j]))

    def middle(self, x, y):
        n = self.n
        return tuple(x[n*s+i]*y[n*t+j] for s, t, i, j in
                     product(range(2), range(2), range(n), range(n)))

    def nodes(self):
        for i, j in product(self.labels, repeat=2):
            if i == j:
                frame = [(self.edge(i, h), h, h) for h in self.labels if h != i]
            else:
                frame = [(self.edge(i, j), j, i)]
                frame.extend((self.point(i, j, h), h, h) for h in self.labels if h not in (i, j))
            dual = inverse(list(zip(*(entry[0] for entry in frame))))
            for (f, k, h), g in zip(frame, dual):
                v = self.middle(self.lift(i, k), self.lift(j, h))
                yield self.form(f, i, j, self.p), v, self.form(g, i, j, self.q)

    def blocks(self):
        z = self.z
        for reverse in (False, True):
            for i in self.labels:
                others = [j for j in self.labels if j != i]
                f = {j: self.edge(i, j) for j in others}
                g = dict(zip(others, inverse(list(zip(*f.values())))))
                ref = self.lift(i, (i+1) % (self.n+1))

                def fixed(a, b, basis):
                    x, y = (b, i) if reverse else (i, b)
                    return self.form(a, x, y, basis)

                for j, k in combinations(others, 2):
                    rest = [z[m] for m in others if m not in (j, k)]
                    h = self.sample(lambda s, t: (t-s)*prod(t-x for x in rest))
                    h_jk = (z[k]-z[j])*prod(z[k]-x for x in rest)
                    h_kj = (z[j]-z[k])*prod(z[j]-x for x in rest)
                    point = self.point(i, j, k)
                    mu = dot(g[j], point) / dot(g[k], point)
                    beta = -mu*(z[i]-z[k])/prod(z[j]-x for x in z if x != z[j])
                    u = add(fixed(f[j], j, self.p), fixed(f[k], k, self.p), 1/(beta*h_kj))
                    w = add((x/h_jk for x in fixed(g[j], k, self.q)), fixed(g[k], j, self.q), beta)
                    yield u, ref, h, w, reverse

    def correct(self, nodes, blocks):
        """Require the residual to vanish on symmetric output column pairs."""
        n, d = self.n, self.n-1
        width = d*len(blocks)
        probes = [n*i+j for i, j in product(self.probes, repeat=2)]
        equations = defaultdict(dict)
        # Each probe is in the first of the four rows of B. Fold the two
        # output axes together, adding each diagonal entry just once.
        def folded(u, w):
            out = defaultdict(int)
            for k, z in nonzero(w):
                b, pos = divmod(k, n*n)
                i, j = sorted(divmod(pos, n))
                out[b*n*n+i*n+j] += z
            return [(a, k, x*z) for a, x in nonzero(u) for k, z in out.items() if z]

        for a, x in product(range(n), range(d*d)):
            i, j = sorted(divmod(probes[x], n))
            equations[4*a, a*n*n+i*n+j, x][width] = 1
        for u, v, w in nodes:
            factors = folded(u, w)
            for x, k in enumerate(probes):
                if v[k]:
                    for a, b, z in factors:
                        row = equations[a, b, x]
                        row[width] = row.get(width, 0) - z*v[k]
        # Solve directly for values of the corrected lifts at all probes.
        for term, (u, _, h, w, reverse) in enumerate(blocks):
            factors = folded(u, w)
            for x, y in product(range(d), repeat=2):
                k, j = (y, x) if reverse else (x, y)
                if h[self.probes[j]]:
                    for a, b, z in factors:
                        equations[a, b, d*x+y][d*term+k] = z*h[self.probes[j]]
        for row in equations.values():
            if not row.get(width):
                row.pop(width, None)
        solution = solve(sorted(equations.values(), key=len), width)
        for term, (u, ref, h, w, reverse) in enumerate(blocks):
            delta = [solution[d*term+j]-ref[k] for j, k in enumerate(self.probes)]
            lift = ref
            for row, theta in zip(self.inv, self.theta):
                lift = add(lift, theta, dot(row, delta))
            yield u, self.middle(h, lift) if reverse else self.middle(lift, h), w

    def remainder(self, terms, upper):
        """Project the remainder onto products of (t-s)t^e on the two halves."""
        n, d = self.n, self.n-1
        probes = [n*i+j for i, j in product(self.probes, repeat=2)]
        slot = {b*n*n+i*n+j: k for k, (b, i, j) in enumerate(upper)}
        samples = defaultdict(lambda: [0]*(d*d))
        for a in range(n):
            for x, p in enumerate(probes):
                k = slot.get(a*n*n+p)
                if k is not None:
                    samples[4*a, k][x] = 1
        for u, v, w in terms:
            entries = nonzero([v[p] for p in probes])
            if not entries:
                continue
            right = [(slot[k], z) for k, z in nonzero(w) if k in slot]
            for a, x in nonzero(u):
                for k, z in right:
                    src = samples[a, k]
                    xz = x*z
                    for j, y in entries:
                        src[j] -= xz*y

        result = {(e, f): [[0]*len(upper) for _ in range(4*n)]
                  for e, f in product(range(d), repeat=2)}
        for (a, k), values in samples.items():
            if not any(values):
                continue
            # Apply the inverse evaluation matrix on both probe indices.
            half = [[dot(row, values[x*d:x*d+d]) for x in range(d)] for row in self.inv]
            for e, f in result:
                result[e, f][a][k] = dot(self.inv[e], half[f])
        return result

    def directions(self, anti, upper):
        """Choose the first independent columns of the U unfolding.

        Scan W in the original monomial basis to fix the coordinate convention.
        Only the small column basis needs this change of coordinates.
        """
        n = self.n
        selected = []
        for o in range(comb(n-1, 2)):
            for b, i, j in upper:
                weights = [(o*len(upper)+k, self.z[x]**i*self.z[y]**j-self.z[x]**j*self.z[y]**i)
                           for k, (a, x, y) in enumerate(upper) if a == b]
                col = [sum(w*row[k] for k, w in weights) for row in anti]
                if len(reduce_rows(selected+[col])[1]) > len(selected):
                    selected.append(col)
                    if len(selected) == n-2:
                        return selected
        raise ValueError("insufficient independent U directions")

    def crossed(self, anti, upper):
        """Split the skew part of V by finding rank-one elements in its slice space."""
        n = self.n
        basis = self.directions(anti, upper)
        pairs = list(combinations(range(n-1), 2))
        r, s, width = len(basis), len(pairs), len(upper)
        compressed = coordinates(basis, anti)
        slices = [row[i*width:(i+1)*width] for row in compressed for i in range(s)]
        constraints = list(nullspace(zip(*slices), r*s))
        target = comb(n, 3)
        if r*s-len(constraints) != target:
            raise ValueError("unexpected dimension of the slice space")

        candidates = sorted(product((1, 0, -1), repeat=r),
                            key=lambda c: (sum(map(abs, c)), tuple(-x for x in c)))
        columns, factors = [], []
        for c in candidates:
            if next((x for x in c if x), 0) != 1:
                continue
            system = [[dot(c, row[i::s]) for i in range(s)] for row in constraints]
            for omega in nullspace(system, s):
                col = [x*y for x in c for y in omega]
                if len(reduce_rows(columns+[col])[1]) > len(columns):
                    columns.append(col)
                    factors.append((c, omega))
            if len(columns) == target:
                break
        if len(columns) != target:
            raise ValueError("insufficient rank-one directions")

        for (c, omega), w in zip(factors, coordinates(columns, slices), strict=True):
            u = tuple(dot(c, row) for row in zip(*basis))
            v = (0,)*(4*n*n)
            for coeff, (e, f) in zip(omega, pairs):
                if coeff:
                    x, y = self.theta[e], self.theta[f]
                    v = add(v, self.middle(x, y), coeff)
                    v = add(v, self.middle(y, x), -coeff)
            yield u, v, w

    def mixed(self, terms):
        n = self.n
        upper = [(b, i, j) for b in range(n) for i, j in combinations(range(n), 2)]
        residual = self.remainder(terms, upper)

        def skew(w):
            out = [0]*(n**3)
            for (b, i, j), x in zip(upper, w, strict=True):
                out[b*n*n+i*n+j] = x
                out[b*n*n+j*n+i] = -x
            return tuple(out)

        anti = [[] for _ in range(4*n)]
        for e, f in combinations_with_replacement(range(n-1), 2):
            x, y = self.theta[e], self.theta[f]
            a, b = residual[e, f], residual[f, e]
            v = self.middle(x, y)
            if e != f:
                v = add(v, self.middle(y, x))
                for row, left, right in zip(anti, a, b):
                    row.extend(F(l-r, 2) for l, r in zip(left, right))
            for h in range(n):
                u = [0]*(4*n)
                u[4*h+1], u[4*h+2] = 1, -1
                w = [F(l+r, 2) for l, r in zip(a[4*h+1], b[4*h+1])]
                yield u, v, skew(w)
        for u, v, w in self.crossed(anti, upper):
            yield u, v, skew(w)

    def scheme(self):
        n = self.n
        nodes = list(self.nodes())
        blocks = list(self.correct(nodes, list(self.blocks())))
        mixed = list(self.mixed(nodes + blocks))
        counts = n*(n+1)**2, n*(n+1)*(n-1), n*n*(n-1)//2 + comb(n, 3)
        if (len(nodes), len(blocks), len(mixed)) != counts:
            raise ValueError("wrong number of grid terms")
        # Swap the first two axes, then make both input forms primitive.
        terms = []
        for u, v, w in nodes + blocks + mixed:
            a, x = primitive(tuple(u[4*i+j] for j in range(4) for i in range(n)))
            b, y = primitive(w)
            terms.append((tuple(map(int, a)), tuple(map(int, b)), tuple(z/(x*y) for z in v)))
        return Scheme(4, n, n*n, terms)
