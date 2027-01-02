"""Finite projective census and exact tangent-space certificates."""

from pathlib import Path
import tempfile, subprocess, gzip, json
from collections import Counter
import directions as de
from secants import secants
from directions import proof as pf

ROOT = Path(__file__).resolve().parent


def projected(ts, c):
    return [
        [
            {
                (i, k, r): x * y
                for (i, k), x in U.items()
                for (r, h), y in O.items()
                if h == j
            }
            for U, V, O in ts
        ]
        for j in range(c)
    ]


def lines(ts, c):
    out = Counter()
    for _, _, W in ts:
        f = pf.factor(W)
        if len(f) == 1:
            v = f[0][1]
            from planes import ray

            out[ray(v, c)] += 1
    return out


def common(ts, c):
    H = projected(ts, c)
    n = len(ts)
    common = []
    for j in range(c):
        inds = de.kernel(
            [
                {(k, x): v for k in range(c) if k != j for x, v in H[k][i].items()}
                for i in range(n)
            ]
        )
        cols = []
        for rel in inds:
            v = {}
            for i, k in rel.items():
                de.add(v, k, H[j][i])
            cols.append(v)
        if j == 0:
            common = cols
        else:
            new = []
            for rel in de.kernel(common + cols):
                v = {}
                for i, k in rel.items():
                    if i < len(common):
                        de.add(v, k, common[i])
                if v:
                    new.append(v)
            common = new
    return common


def prove(q, block, top, prime, full, exe):
    a, b, c = block["d"]
    ts = pf.load(block)
    baseline = b
    if (a, b, c) == (8, 3, 3):
        full = True
        K = common(ts, c)
        baseline = len(K) - len(de.kernel(K))
        assert baseline == 6
    H = projected(ts, c)
    de.prime = prime
    subprocess.check_call(
        [
            "g++",
            "-O3",
            "-std=c++17",
            str(ROOT / "census.cpp"),
            "-o",
            str(exe),
            "-DSIZE=" + str(len(ts)),
            "-DDIM=" + str(c),
            "-DBASE=" + str(baseline if full else top - 1),
            "-DPRIME=" + str(prime),
        ]
    )
    data = (
        subprocess.check_output([exe], input=de.encode(H, a, b)).decode().splitlines()
    )
    rays = lines(ts, c)
    meetings = secants(list(rays))
    tops = set()
    assert data[-1].startswith("dist ")
    for row in data[:-1]:
        val, s = row.split()
        val = int(val)
        assert val <= top
        pt = tuple(int(x) if int(x) <= prime // 2 else int(x) - prime for x in s)
        stats = de.analyse(H, pt, full)
        assert stats[:3] == (val, val, c - 1), (pt, stats)
        if full:
            assert stats[3:] == (val - baseline, c - 1)
            assert (pt in rays) == (val == 7)
        if val == top:
            assert pt not in rays
            if pt not in meetings:
                assert (a, b, c) == (8, 3, 3) and pt in secants(
                    list(rays) + list(meetings)
                ), (q, pt)
            tops.add(pt)
    assert tops
    print(
        q,
        prime,
        data[-1],
        "max",
        len(tops),
        "secants",
        sorted(meetings[z] for z in tops),
        flush=True,
    )
    for pt in sorted(tops):
        print("  ", list(pt), "e", top, "first-round secants", meetings[pt])
    return tops


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    with gzip.open(ROOT / "geometry.json.gz", "rt") as f:
        dataset = json.load(f)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "finite"
        for q, (block, top, p, full) in sorted(dataset.items()):
            prove(q, block, top, p, full, exe)


if __name__ == "__main__":
    main()
