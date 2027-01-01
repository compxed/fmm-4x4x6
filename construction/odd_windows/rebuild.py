"""Reconstruct selected files from cyclic frames or the old 4x4x16 scheme."""
import argparse
import csv
from fractions import Fraction as Q
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from construction.odd_windows.family import build, encode


def adjustments(data, plan):
    """Apply diagonal bases, shears and proportional-factor identities in order."""
    d = data['n']
    factors = [[[Q(x) for x in row] for row in data[name]] for name in 'uvw']
    if 'diag' in plan:
        diag = [list(map(Q, g)) for g in plan['diag']]
        for h, mat in enumerate(factors):
            t = (h+1)%3
            for row in mat:
                for k, x in enumerate(row):
                    i, j = divmod(k, d[t])
                    row[k] = x*diag[h][i]/diag[t][j]
    for move in plan['ops']:
        kind, *s = move.split()
        if kind == 'T':
            i, a0, a1 = int(s[0]), Q(s[1]), Q(s[2])
            for t, mul in zip(factors, (a0, a1, 1/(a0*a1))):
                t[i] = [mul*x for x in t[i]]
            continue
        h, i, j, p, q, r, den = map(int, s)
        f, g = Q(p, q), Q(r, den)
        X, Y, Z = (factors[(h+t)%3] for t in range(3))
        if kind == 'B':
            assert f == -g and i != j
            k = d[(h+1)%3]
            for x, z in zip(X,Z):
                for t in range(k):
                    x[i*k+t] += f*x[j*k+t]
                for t in range(d[h-1]):
                    z[t*d[h]+j] += g*z[t*d[h]+i]
        elif kind == 'F':
            assert i != j and all(f*x+g*y == 0 for x,y in zip(X[i],X[j]))
            Y[i] = [x+f*y for x,y in zip(Y[i],Y[j])]
            Z[j] = [x+g*y for x,y in zip(Z[j],Z[i])]
        else:
            raise ValueError(kind)
    for name, matrix in zip("uvw", factors):
        data[name] = [[encode(x) for x in row] for row in matrix]
    return data


def reconstruct(fmt):
    if not __debug__:
        raise RuntimeError("run without -O so the exact checks stay enabled")
    a,b,n = map(int, fmt.split("x"))
    plan = json.loads((HERE / "plans" / (fmt + ".json")).read_bytes())
    method = plan["method"]
    if method == "odd correction":
        import numpy as np
        from construction.rectangular_windows.build import make
        left,right = plan["frames"]
        raw,_ = make(np.array(left), 1, plan["paired_columns"], np.array(right))
        return raw
    if method == "basis":
        src = (ROOT / plan["source"]).read_bytes()
        if hashlib.sha256(src).hexdigest() != plan["source_sha256"]:
            raise ValueError(f"{fmt}: source checksum mismatch")
        data = json.loads(gzip.decompress(src))
    elif method in ("projection", "dyadic frame"):
        data = build(a, b, (n+1)//2, bool(n%2), plan["frames"])
    else:
        raise ValueError(method)
    if "ops" in plan:
        data = adjustments(data, plan)
    return json.dumps(data, separators=(",",":")).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--out", type=Path, help="directory for decompressed JSON")
    args = parser.parse_args()
    if args.all == bool(args.formats):
        parser.error("select either --all or one or more formats")
    with (HERE/"results.csv").open() as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    keys = list(rows) if args.all else [s.replace("×","x") for s in args.formats]
    if set(keys) - rows.keys():
        parser.error(f"unknown formats {sorted(set(keys)-rows.keys())}")
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
    for k in keys:
        data = reconstruct(k)
        path = ROOT / rows[k]["json"]
        if data != gzip.decompress(path.read_bytes()) or hashlib.sha256(data).hexdigest() != rows[k]["json_sha256"]:
            raise ValueError(f"{k}: different coefficients")
        if args.out:
            (args.out / path.stem).write_bytes(data)
        print(k, "OK",flush=True)


if __name__ == "__main__":
    main()
