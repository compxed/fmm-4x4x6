"""Replay the matched rectangular schemes using only the supplied small templates and bases."""

from proof import (
    load,
    nz,
    num,
    invcheck,
    trans,
    factor,
    fmt,
    tup,
    line,
    dense,
    expand,
    permute,
)
from collections import defaultdict
from pathlib import Path
from functools import lru_cache
import gzip, json, sys, hashlib
import assembly
import csv

root = Path(__file__).resolve().parent


def read(k):
    return json.loads((root / (k + ".json")).read_text())


plans, bases, templates = map(read, ["plans", "bases", "templates"])
with (root.parent / "results.csv").open() as f:
    files = {r["format"]: r for r in csv.DictReader(f)}


def mat(x):
    return [[num(z) for z in r] for r in x]


def groups(terms):
    out = defaultdict(list)
    for u, v, w in terms:
        out[line(w)].append((u, v, w[min(w)]))
    return list(out.items())


def rawouter(plan):
    # For 19x25x28 align the 16 output lines of each piece with the reference.
    align = "H" in plan["pieces"][0]
    W = [dict(k) for k, v in groups(load(templates["45"]))]
    slots = [[] for _ in W]
    direct = []
    offset = 0
    for part in plan["pieces"]:
        X, Y = map(mat, part["internal"])
        invcheck(X, Y)
        t = load(templates[part["seed"]])
        if align:
            H, A, P, Q = map(lambda k: mat(part[k]), ["H", "A", "dualH", "dualA"])
            invcheck(H, P)
            invcheck(A, Q)
            assert sorted(part["permutation"]) == list(range(len(W)))
            for j, (dir0, terms) in enumerate(groups(t)):
                D = defaultdict(int)
                for u, v, scale in terms:
                    for k, s in trans(u, 1, X).items():
                        for l, h in trans(v, 0, Y).items():
                            D[k, l] += s * h * scale
                k = part["permutation"][j]
                w = trans(trans(dict(dir0), 0, H), 1, A)
                assert line(w) == line(W[k])
                for u, v in factor(D):
                    slots[k].append(
                        (
                            {a: z * w[min(w)] for a, z in trans(u, 0, P).items()},
                            trans(v, 1, Q),
                            W[k],
                            offset,
                        )
                    )
        else:
            for u, v, w in t:
                direct.append((trans(u, 1, X), trans(v, 0, Y), w, offset))
        offset += len(X)
    if align:
        direct = [t for g in slots for t in g]
    terms = [
        (
            {(a, b + shift): x for (a, b), x in u.items()},
            {(b + shift, c): x for (b, c), x in v.items()},
            w,
        )
        for u, v, w, shift in direct
        if u and v
    ]
    sh = (2, offset, 3)
    check = defaultdict(int)
    for u, v, w in terms:
        for i, x in u.items():
            for j, y in v.items():
                for h, z in w.items():
                    check[i, j, h] += x * y * z
    for a in range(sh[0]):
        for b in range(sh[1]):
            for c in range(sh[2]):
                check[(a, b), (b, c), (a, c)] -= 1
    assert not any(check.values())
    return dict(
        d=sh,
        terms=[
            [[[i, j, z] for (i, j), z in sorted(r.items())] for r in t] for t in terms
        ],
    )


def sparse(block):
    d, M = block
    return [
        tuple(
            {
                divmod(i, d[(j + 1) % 3])[:: (-1 if j == 2 else 1)]: num(x)
                for i, x in r.items()
            }
            for j, r in enumerate(t)
        )
        for t in zip(*M, strict=True)
    ]


def fetch(d):
    src = block(fmt(d))
    return permute(sparse(src), src[0], d)


@lru_cache(None)
def block(k):
    if k in bases:
        path = root / "bases" / (k + ".json.gz")
        if not path.exists():
            path = root.parents[2] / files[k]["json"]
        b = gzip.decompress(path.read_bytes())
        assert hashlib.sha256(b).hexdigest() == bases[k][1]
        return assembly.decode(json.loads(b))
    p = plans[k]
    d = tup(k)
    if "pieces" in p:
        terms = expand(p, rawouter(p), fetch)
        return assembly.decode(json.loads(dense(d, terms)))
    a, h = p["axis"], p["part"]

    def child(length):
        dims = tuple(length if j == a else c for j, c in enumerate(d))
        return assembly.orient(block(fmt(dims)), dims)

    return assembly.add(child(h), child(d[a] - h), a)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Run python3 rebuild.py 19x25x28 > scheme.json")
    k = sys.argv[1]
    raw = assembly.dense(block(k))
    assert hashlib.sha256(raw).hexdigest() == files[k]["json_sha256"]
    sys.stdout.buffer.write(raw)
