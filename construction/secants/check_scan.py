"""Reproduce the finite candidate survey against a local checkout of the pinned repository."""

import csv, ctypes, gzip, hashlib, json, tempfile, subprocess, sys
from pathlib import Path
from functools import lru_cache
from collections import Counter
from secants import secants
from planes import planes
from directions import kernel
from maxima import lines, common
from planes import ray
from directions import proof as pf

ROOT = Path(__file__).resolve().parent
prime = 1000000007


@lru_cache(maxsize=256)
def read(src, sha):
    f = next(
        d / src
        for d in roots
        if (d / src).is_file()
        and hashlib.sha256((d / src).read_bytes()).hexdigest() == sha
    )
    buf = f.read_bytes()
    if f.name.endswith(".gz"):
        buf = gzip.decompress(buf)
    if ".json" in f.name:
        z = json.loads(buf)
        a, b, c = z["n"]
        out = []
        for xs in zip(z["u"], z["v"], z["w"], strict=True):
            out.append(
                tuple(
                    {
                        divmod(k, w): pf.num(v)
                        for k, v in enumerate(row)
                        if v and pf.num(v)
                    }
                    for row, w in zip(xs, (b, c, a))
                )
            )
    else:
        a, b, c = pf.tup(f.name.split("_")[0])
        out = []
        for s in buf.splitlines():
            if not s.strip():
                continue
            vals = [pf.num(x.decode()) for x in s.split()]
            assert len(vals) == a * b + b * c + a * c
            u, v, w = vals[: a * b], vals[a * b : a * b + b * c], vals[a * b + b * c :]
            out.append(
                (
                    {divmod(k, b): x for k, x in enumerate(u) if x},
                    {divmod(k, c): x for k, x in enumerate(v) if x},
                    {(k % c, k // c): x for k, x in enumerate(w) if x},
                )
            )
    return out


def orient(row):
    src = read(row["source"], row["sha256"])
    perm = list(map(int, row["case"].split(":")[1]))

    def swap(r):
        return {(j, i): x for (i, j), x in r.items()}

    def get(t, i, j):
        return t[i] if j == (i + 1) % 3 else swap(t[j])

    ts = []
    for t in src:
        i, j, k = perm
        ts.append((get(t, i, j), get(t, j, k), swap(get(t, k, i))))
    return ts


def mod(x):
    return x.numerator * pow(x.denominator, -1, prime) % prime


def loss(cols, z):
    p = next(i for i, v in enumerate(z) if v)
    H = []
    for U, _, W in cols:
        cut = {}
        for (i, j), v in W.items():
            if j == p:
                for h, y in enumerate(z):
                    if h != p and y:
                        cut[i, h] = cut.get((i, h), 0) - y * v
            else:
                cut[i, j] = cut.get((i, j), 0) + z[p] * v
        H.append({(k, j): x * y for k, x in U.items() for j, y in cut.items() if y})
    return len(kernel(H))


def numbers(c):
    for i in range(c):
        for j in range(i, c):
            for v in [1, -1] if i != j else [1]:
                z = [0] * c
                z[i] = 1
                z[j] = v
                yield tuple(z)


def check(row, record, lib):
    a, b, c, n = map(int, (row[k] for k in ("a", "b", "c", "terms")))
    ts = orient(row)
    assert len(ts) == n
    rays = lines(ts, c)
    meets = secants(list(rays))
    count, pl = planes(ts, c)
    probes, extra = record
    support = set(rays) | set(meets) | set(pl) | set(numbers(c))
    assert {tuple(z) for z, l in probes} == support and len(probes) == len(support)

    def vec(it):
        x = list(it)
        return (ctypes.c_int64 * len(x))(*x)

    X = vec(mod(u.get((i, j), 0)) for u, _, _ in ts for i in range(a) for j in range(b))
    W = vec(mod(w.get((i, j), 0)) for _, _, w in ts for j in range(c) for i in range(a))
    assert n - lib.check(X, W, n, a * b, a * c) == int(row["deficit"])
    tests = probes + extra
    Z = vec(x % prime for z, l in tests for x in z)
    assert all(any(v % prime for v in z) for z, l in tests)
    out = (ctypes.c_int32 * len(tests))()
    lib.ranks(X, W, n, a * b, a, c, len(tests), Z, out)
    assert list(out) == [l for z, l in tests], [
        (z, l, v) for (z, l), v in zip(tests, out) if v != l
    ][:3]
    d = {tuple(z): l for z, l in probes}
    top = max(out)
    low = min(out)
    assert top == int(row["max_sample"]) and low == int(row["min_sample"])
    assert len(rays) == int(row["rank1_directions"]) and sum(rays.values()) == int(
        row["rank1_matrices"]
    )
    assert (
        len(meets) == int(row["crossings_secants"])
        and len(pl) == int(row["crossings_planes"])
        and count == int(row["planes"])
    )
    assert all(d[z] > low for z in rays)
    assert sum(d[z] == top for z in rays) == int(row["rank1_at_max"])
    assert max([0] + [d[z] for z in meets]) == int(row["best_secant_crossing"])
    assert low >= b and int(row["deficit"]) == 0
    if low > b:
        # A map paired with every output direction gives a uniform relation.
        K = common(ts, c)
        assert len(K) == low and not kernel(K)
        pending = set(rays)
        for U, _, w in ts:
            if not pending:
                break
            factors = pf.factor(w)
            if len(factors) != 1:
                continue
            u, v = factors[0]
            z = ray(v, c)
            if z not in pending:
                continue
            extra_map = {
                (i, j, h): x * y for (i, j), x in U.items() for h, y in u.items()
            }
            if not kernel(K + [extra_map]):
                pending.remove(z)
        for z in pending:
            assert loss(ts, z) > low
    if rays:
        best = next(z for z in list(rays) + list(meets) if d[z] == top)
        lower = b + rays[best] - rays[best] // a
        assert lower <= top
        if lower != top:
            assert loss(ts, best) == top
        return "rank1" if best in rays else "crossing"
    return "none"


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    global roots
    roots = [Path(d) for d in sys.argv[1:]]
    if not roots:
        roots = [ROOT.parents[1]]
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "rank.so"
        subprocess.check_call(
            [
                "g++",
                "-fPIC",
                "-O3",
                "-std=c++17",
                "-shared",
                str(ROOT / "rank.cpp"),
                "-o",
                str(exe),
            ]
        )
        lib = ctypes.CDLL(str(exe))
        ptr = ctypes.c_void_p
        I = ctypes.c_int
        lib.check.argtypes = [ptr, ptr, I, I, I]
        lib.ranks.argtypes = [ptr, ptr, I, I, I, I, I, ptr, ptr]
        with gzip.open(ROOT / "probes.json.gz", "rt") as fp:
            data = json.load(fp)
        with gzip.open(ROOT / "geometry.json.gz", "rt") as fp:
            certificates = json.load(fp)
        results = Counter()
        for row in csv.DictReader(open(ROOT / "scan.csv")):
            q = row["case"]
            try:
                result = check(row, data.pop(q), lib)
                if result == "crossing":
                    block, top, _, _ = certificates.pop(q)
                    assert top == int(row["max_sample"])
                    assert pf.load(block) == orient(row)
                results[result] += 1
            except Exception:
                print(q)
                raise
        assert not data and not certificates
        print(results)


if __name__ == "__main__":
    main()
