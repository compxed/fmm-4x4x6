"""Verify ordered tensors and optional pair ranks, independently of construction code."""

from pathlib import Path
import argparse
import csv
import gzip
import hashlib
import json
from fractions import Fraction
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def build(name, folder):
    dst = Path(folder) / name
    source_dir = HERE.parent / "frames" if name == "exact" else HERE
    subprocess.run(
        ["g++", "-std=c++17", "-O3", source_dir / (name + ".cpp"), "-lgmpxx", "-lgmp", "-o", dst],
        check=True,
    )
    return dst


def pair_data(data):
    obj = json.loads(data)
    prime = 1000000007
    a, b, n = obj["n"]
    lines = [f'{obj["m"]} {a*b} {b*n} {n*a}']
    residues = {0: 0}
    for key in "uvw":
        for row in obj[key]:
            pairs = []
            for i, x in enumerate(row):
                if not x:
                    continue
                if x not in residues:
                    t = Fraction(x)
                    residues[x] = t.numerator * pow(t.denominator, -1, prime) % prime
                if residues[x]:
                    pairs.append(f"{i} {residues[x]}")
            lines.append(f"{len(pairs)} " + " ".join(pairs))
    return ("\n".join(lines) + "\n").encode()


def check(entry, exact, pair):
    f, ref = entry
    raw = f.read_bytes()
    data = gzip.decompress(raw) if f.suffix == ".gz" else raw
    if ref:
        for buf, field in [(raw, "sha256"), (data, "json_sha256")]:
            if hashlib.sha256(buf).hexdigest() != ref[field]:
                raise ValueError(f"{f}: failed {field}")
    stats = subprocess.check_output([exact, str(len(data))], input=data).decode().split()
    if stats[9] != "0":
        raise ArithmeticError(f"{f}: {stats[9]} failed equations")
    key, m = stats[:2]
    a, b, n = map(int, key.split("x"))
    if int(stats[8]) != (a * b * n) ** 2:
        raise ArithmeticError(f)
    if ref:
        cls = "ZT" if stats[5] == "0" else "Z" if stats[2] == "1" else "Q"
        fields = {0: "format", 1: "products", 2: "denominator_lcm", 8: "equations"}
        if "nnz" in ref:
            fields.update({3: "peak", 4: "nnz"})
            if int(stats[4]) - 2 * int(m) - a * n != int(ref["direct_adds"]):
                raise ValueError(f"{f}: wrong direct addition count")
        if "nonunit" in ref and "fractional" in ref:
            fields.update({5: "nonunit", 6: "fractional"})
        for i, field in fields.items():
            if stats[i] != ref[field]:
                raise ValueError(f"{f}: wrong {field}")
        if cls != ref["coefficient_class"]:
            raise ValueError(f"{f}: wrong coefficient class")
    if pair:
        dims = subprocess.check_output([pair], input=pair_data(data)).decode().split()
        if dims != [m, m, m]:
            raise ArithmeticError(f"{f}: pair ranks modulo 1000000007 are {dims}")
    return key, m, int(stats[8])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("names", nargs="*", help="formats, e.g. 8x8x26 or file paths")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_true")
    group.add_argument(
        "--families", action="store_true", help="verify the finite certificates for all three families"
    )
    p.add_argument("--pairs", action="store_true")
    p.add_argument("--jobs", type=int, default=1)
    args = p.parse_args()
    if (args.all or args.families) == bool(args.names):
        p.error("choose --all, --families or file names")
    rows = {}
    for table in ("results.csv", "bases.csv"):
        with (HERE / table).open() as f:
            for r in csv.DictReader(f):
                if r["format"] in rows:
                    raise ValueError(f'duplicate format {r["format"]}')
                rows[r["format"]] = r
    with (HERE / "coefficients.csv").open() as f:
        metrics = {r["format"]: r for r in csv.DictReader(f)}
    if set(metrics) != {key for key, row in rows.items() if "method" in row}:
        raise ValueError("coefficient metrics differ from the release")
    for key, metric in metrics.items():
        row = rows[key]
        if (metric["denominator"] != row["denominator_lcm"]
                or any(metric[t] != row["products"] for t in ("products", "uv", "vw", "wu"))):
            raise ValueError(key)
        row.update(metric)
    names = [s.replace("×", "x") for s in args.names]
    if args.families or args.all:
        # One residue interval per family. The 6x6 case uses the width-12
        # input instead of a separate width-24 file.
        expected = {"6x6x12": 280}
        for d, start, step, cost, odd in [(5, 12, 12, 34, 23), (6, 14, 12, 47, 33),
                                           (8, 18, 18, 79, 56)]:
            for n in range(start, start + step):
                if (d, n) != (6, 24):
                    expected[f"{d}x{d}x{n}"] = cost * (n // 2) + odd * (n % 2)
        for key, count in expected.items():
            if key not in rows or int(rows[key]["products"]) != count:
                raise ValueError(f"missing family block {key} with {count} products")
        names = list(rows if args.all else expected)
    tasks = []
    for name in names:
        if name in rows:
            tasks.append((ROOT / rows[name]["json"], rows[name]))
        elif Path(name).is_file():
            tasks.append((Path(name), None))
        else:
            p.error("unknown format or missing file " + name)
    with tempfile.TemporaryDirectory() as work:
        exact = build("exact", work)
        pair = build("pair_rank", work) if args.pairs else None
        total = 0
        with ThreadPoolExecutor(args.jobs) as pool:
            for k, m, eq in pool.map(lambda x: check(x, exact, pair), tasks):
                print(k, m, eq, "OK", flush=True)
                total += eq
        print(len(tasks), "schemes,", total, "equations, 0 residuals")
