"""Independently verify all coefficient identities and residue bounds."""
import argparse
import csv
import gzip
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
from math import lcm
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT/name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


@lru_cache(None)
def number(x):
    require(type(x) in (str, int), "Invalid coefficient type")
    return Fraction(x)


def verify(s, a, b, n, m):
    """Slice the ordered product tensor at each matrix unit A = E_ij."""
    require(s['n'] == [a,b,n] and s['m'] == m and min(a,b,n,m)>0, "Invalid dimensions or product count")
    require(not s.get('z2', False), "Expected an exact scheme over Q")
    rows = []
    terms = 0
    scales = []
    ternary = True
    for key, width in zip("uvw", [a*b,b*n,a*n]):
        lines = s[key]
        require(len(lines) == m, "Wrong number of rows")
        sparse = []
        scale = 1
        for line in lines:
            require(len(line) == width, "Wrong row width")
            part = []
            for j,x in enumerate(line):
                if type(x) is int and x == 0:
                    continue
                q = number(x)
                if q:
                    part.append((j,q))
                    scale = lcm(scale, q.denominator)
                    ternary &= abs(q) == 1
            require(part, "Zero factor")
            terms += len(part)
            sparse.append(part)
        rows.append([[(j,q.numerator*(scale//q.denominator)) for j,q in line] for line in sparse])
        scales.append(scale)
    U,V,W = rows
    unit = scales[0]*scales[1]*scales[2]
    slices = [[] for _ in range(a*b)]
    for t,line in enumerate(U):
        for h,x in line:
            slices[h].append((t,x))
    # Column-major W has index l*a+i, row-major V has index j*n+l.
    # Exactly n unit coefficients must remain for this entry of A.
    for h,blocks in enumerate(slices):
        i,j = divmod(h,b)
        work = {}
        for t,x in blocks:
            for v,y in V[t]:
                pos = v*(a*n)
                xy = x*y
                for w,z in W[t]:
                    idx = pos+w
                    work[idx] = work.get(idx,0) + xy*z
        for col in range(n):
            idx = (j*n+col)*(a*n) + col*a+i
            require(work.pop(idx,0) == unit, f"Missing coefficient at {h}, {col}")
        require(not any(work.values()), f"Extra coefficient at {h}")
    den = lcm(*scales)
    return den, terms, "ZT" if ternary else ("Z" if den==1 else "Q")


def check_block(r):
    path = ROOT.parents[1]/r["json"]
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==r["sha256"], str(path))
    a,b,n,m = (int(r[k]) for k in ("a","b","width","products"))
    result = verify(json.loads(gzip.decompress(raw)), a,b,n,m)
    require(result == (int(r["denominator_lcm"]),int(r["nonzero"]),r["coefficient_class"]), str(result))
    return (a*b*n)**2


def check_bounds(files):
    cases = read("residues.csv")
    profiles = read("profiles.csv")
    expected = {
        "4x6-cycles": (70, 1155, "20", "43/2", 1),
        "4x6-ZT": (70, 1155, "20", "43/2", 1),
        "4x6-Q": (70, 1155, "20", "41/2", 480),
        "4x6-grid": (36, 592, "193/9", "197/9", 480),
        "4x7-cycles": (80, 1520, "29", "29", 1),
        "4x7-ZT": (80, 1520, "29", "29", 1),
        "4x7-Q": (80, 1520, "28", "29", 30240),
        "4x7-grid": (49, 930, "1367/49", "1446/49", 30240),
        "5x7-cycles": (48, 1104, "40", "42", 1),
        "5x7-ZT": (48, 1104, "40", "41", 1),
        "5x8-cycles": (36, 936, "54", "54", 1),
        "5x8-ZT": (36, 936, "50", "52", 1),
        "5x8-D2": (36, 936, "46", "46", 2),
    }
    require(len(profiles)==len(expected) and {p['profile'] for p in profiles}==set(expected),
            "Wrong set of profiles")
    seen = set()
    for p in profiles:
        name = p["profile"]
        a,b,t,v = (int(p[k]) for k in ("a","b","period","period_cost"))
        require(name.startswith(f"{a}x{b}-") and
                (t,v,p["even_excess"],p["odd_excess"],int(p["denominator_lcm"]))==expected[name], name)
        prices = {}
        den = 1
        for file in p["blocks"].split():
            r = files[file]
            i = int(r['width'])
            require((int(r["a"]),int(r["b"]))==(a,b) and i not in prices, file)
            require(not name.endswith(("-cycles","-ZT")) or r["coefficient_class"]=="ZT", file)
            require(not name.endswith("-cycles") or r["method"] in ("full","cut","naive"), file)
            den = lcm(den,int(r["denominator_lcm"]))
            prices[i] = int(r["products"])
        require(den==int(p["denominator_lcm"]) and prices[t]==v and 1 in prices, name)
        costs = [0]+[None]*(t-1)
        for start in range(t):
            for width,r in prices.items():
                end = start+width
                if end>=t:
                    continue
                value = costs[start]+r
                if costs[end] is None or value<costs[end]:
                    costs[end] = value
        profile_rows = [r for r in cases if r["profile"]==name]
        require(len(profile_rows)==t, "Missing residues")
        for j,r in enumerate(profile_rows):
            parts = [] if j==0 else list(map(int,r["widths"].split("+")))
            require((name,j) not in seen and int(r["residue"])==j and int(r["period"])==t
                    and int(r["period_cost"])==v and sum(parts)==j, name)
            seen.add((name,j))
            require(int(r["cost"])==sum(prices[i] for i in parts)==costs[j], r)
            require(Fraction(r["excess"])==costs[j]-Fraction(v*j,t), r)
        for parity,field in enumerate(("even_excess","odd_excess")):
            require(max(costs[j]-Fraction(v*j,t) for j in range(parity,t,2))==Fraction(p[field]), name)
        print(name, "period", t, "cost", v, "excess by residue parity", p["even_excess"], p["odd_excess"], "D", den)
    require(len(seen)==len(cases), "Unknown residues")
    print("OK",len(profiles),"profiles,",len(cases),"residues")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--file", type=Path, help="verify one .json or .json.gz file")
    args = parser.parse_args()
    if args.file:
        raw = args.file.read_bytes()
        s = json.loads(gzip.decompress(raw) if raw[:2]==b'\x1f\x8b' else raw)
        den, nnz, cls = verify(s,*s["n"],s["m"])
        print("OK",s["n"],s["m"],"products,",cls,"D",den,"nonzeros",nnz)
        return
    files = read("blocks.csv")
    byfile = {r["block"]:r for r in files}
    require(len(files)==len(byfile)==277, "Duplicate block")
    if args.jobs==1:
        equations = sum(map(check_block,files))
    else:
        with ProcessPoolExecutor(args.jobs) as pool:
            equations = sum(pool.map(check_block,files))
    print("OK",len(files),"blocks,",equations,"equations")
    check_bounds(byfile)


if __name__=="__main__":
    main()
