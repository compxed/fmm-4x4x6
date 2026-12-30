"""Generate ordered rank-one terms for the paired and two-period cuts.

Internally a factor is a sparse dictionary keyed by its two matrix indices.
Both inputs and the output are in their natural orientation here.
"""
from collections import defaultdict
from itertools import product


def add(dst, src, scale=1):
    for pos, x in src.items():
        value = dst.get(pos, 0) + scale*x
        if value:
            dst[pos] = value
        else:
            dst.pop(pos, None)
    return dst


def diff(a, b):
    return add(a.copy(), b, -1)


def outer(a, b):
    return {(i, j): x*y for i, x in a.items() for j, y in b.items()}


def shorten(group, sign=1):
    """Sum by parts when a projected group shares V or W and its U sum is zero."""
    rows = [row for _, row in sorted(group, key=lambda item: item[0])]
    fixed_v = all(v == rows[0][1] for _, v, _ in rows)
    fixed_w = all(w == rows[0][2] for _, _, w in rows)
    if not (fixed_v or fixed_w):
        yield from filter(all, rows)
        return
    prefix = {}
    for u, _, _ in rows:
        add(prefix, u)
    if prefix:
        raise ValueError('Nonzero group sum')
    if fixed_v and fixed_w:
        return
    for (u, v, w), (_, v1, w1) in zip(rows, rows[1:]):
        add(prefix, u, sign)
        if fixed_v:
            term = prefix.copy(), v, diff(w, w1) if sign == 1 else diff(w1, w)
        else:
            term = prefix.copy(), diff(v, v1) if sign == 1 else diff(v1, v), w
        if all(term):
            yield term


def paired(plan, cyclic):
    """Project the original equal-period construction and collect by (p, z-p)."""
    a, b, k = plan['a'], plan['b'], plan['k']
    x, y = set(plan['X']), set(plan['Y'])
    keep = [j for j in range(2*k) if j not in x | y and j-k not in x & y]
    pos = {j: i for i, j in enumerate(keep)}
    vin = {j: (i, 1) for j, i in pos.items()}
    wout = vin.copy()
    for j in x - y:
        wout[j] = pos[j+k], -1
    for j in y - x:
        vin[j] = pos[j+k], 1

    def project(row, mapping):
        out = {}
        for h, value in enumerate(row):
            i, j = divmod(h, 2*k)
            if value and j in mapping:
                col, scale = mapping[j]
                add(out, {(i, col): value*scale})
        return out

    groups = defaultdict(list)
    terms = iter(cyclic(a+1, b+1, k).terms)
    for i, r, q in product(range(k), range(1, a+2), range(1, b+2)):
        if (r, q) in ((a+1, 1), (1, b+1)):
            continue
        u, v, w = next(terms)
        left = {divmod(h, b): d for h, d in enumerate(u) if d}
        row = left, project(v, vin), project(w, wout)
        groups[(i+r) % k, q-r].append((r, row))
    for key in sorted(groups):
        yield from shorten(groups[key], sign=-1)


def labels(start, size):
    """Cyclic coordinate vectors with a final label equal to minus their sum."""
    family = []
    prefix = {}
    for step in range(1, size+2):
        j = (start + step) % (size+1)
        unit = {j: 1} if j < size else dict.fromkeys(range(size), -1)
        family.append((unit, prefix.copy()))
        add(prefix, unit)
    return family


def potentials(k, length, active_p, active_q):
    """Walk two turns of the path to include every window crossing the seam."""
    steps = []
    col = 0
    for j in range(length):
        p, q = j in active_p, j in active_q
        left = {col: 1} if p and q else {}
        col += len(left)
        right = {col: 1} if p or q else {}
        col += len(right)
        g = diff(left, right) if q else {}
        h = add(left.copy(), right) if p else {}
        steps.append((g, h, right))
    c, e = {}, {}
    first, second = {}, {}
    for turn in (0, 1):
        for j, (g, h, right) in enumerate(steps, 1):
            add(c, g, -1)
            add(e, h)
            if j <= k:
                first[turn*k+j] = diff(c, right), e.copy(), h
            second[turn*length+j] = c.copy(), diff(e, right), g
    return first, second


def left_form(a, b, i, j, p, z, step):
    """Change of the rectangle (p-i) by (z-j) across one step."""
    row = {}
    for x, y, value in ((i+step, j+1, 1), (i+step, z, -1), (p, j+1, -1),
                        (i, j, -1), (i, z, 1), (p, j, 1)):
        pos = x % (a+1), y % (b+1)
        if pos[0] < a and pos[1] < b:
            add(row, {pos: value})
    return row


def two_periods(plan):
    a, b, k, length = (plan[key] for key in ('a', 'b', 'k', 'l'))
    active_p, active_q = set(plan['P']), set(plan['Q'])
    full = plan['kind'] == 'full'
    if (not 0 < k <= length or k % (a+1) or length % (b+1)
            or not active_p <= set(range(k)) or not active_q <= set(range(length))
            or (full and len(active_p) + len(active_q) != k + length)):
        raise ValueError('Invalid periods or active positions')
    first, second = potentials(k, length, active_p, active_q)
    groups = defaultdict(list)
    for j in range(length):
        i, step = min(j, k), int(j < k)
        right_labels = labels(j, b)
        for p, (x, xsum) in enumerate(labels(i, a), i+1):
            cp, ep, h = first[p]
            single = []
            for z, (y, ysum) in enumerate(right_labels, j+1):
                cz, ez, g = second[z]
                if not full and not (g or h):
                    continue
                u = left_form(a, b, i, j, p, z, step)
                if not u:
                    continue
                v = add(outer(y, diff(cp, cz)), outer(ysum, g))
                w = add(outer(x, diff(ep, ez)), outer(xsum, h))
                if not full:
                    turn = (p-1) // k
                    groups[p-turn*k, z-turn*length].append((j-turn*length, (u, v, w)))
                elif step:
                    if v and w:
                        yield u, v, w
                else:
                    single.append((u, v, w))
            if single:
                # The single-axis step has common U and the V factors sum to zero.
                base_u, _, last_w = single[-1]
                total = {}
                for u, v, _ in single:
                    if u != base_u:
                        raise ValueError('Missing common factor')
                    add(total, v)
                if total:
                    raise ValueError('Nonzero sum on single-axis step')
                for u, v, w in single[:-1]:
                    delta = diff(w, last_w)
                    if v and delta:
                        yield u, v, delta
    for group in groups.values():
        yield from shorten(group)
