"""Reverse and replay the recorded simplifications using only published data."""
import argparse
import csv
import gzip
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from construction.rectangular_windows.replay import simplify


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inverse(moves):
    for line in reversed(moves):
        kind, a, i, j, p, q, r, s = line.split()
        yield f"{kind} {a} {i} {j} {-int(p)} {q} {-int(r)} {s}"


def replace_block(data, block):
    """Embed <6,22,30> in the first six inner coordinates after transposition."""
    obj = json.loads(data)
    child = json.loads(block)
    width = obj["n"][1]
    if obj["n"] not in ([22, 28, 30], [22, 30, 30]) or child["n"] != [6, 22, 30]:
        raise ValueError("unexpected block orientation")

    def transpose(row, m, n):
        return [row[i*n+j] for j in range(n) for i in range(m)]

    for t, (u, v, w) in enumerate(zip(child["u"], child["v"], child["w"], strict=True)):
        obj["u"][t] = [z for j in range(22) for z in u[j::22] + [0]*(width-6)]
        obj["v"][t] = transpose(w, 30, 6) + [0]*((width-6)*30)
        obj["w"][t] = transpose(v, 22, 30)
    return json.dumps(obj, separators=(",", ":")).encode()


def round_trip(name):
    row, plan = rows[name], plans["selected"][name]
    final = gzip.decompress((ROOT / row["json"]).read_bytes())
    if digest(final) != row["json_sha256"]:
        raise ValueError(f"{name} coefficient digest mismatch")
    moves = plan["moves"]
    d = int(row["denominator_lcm"])
    original = simplify(final, d, inverse(moves)) if moves else final
    if plan["reuse"]:
        old_block, new_block = round_trip(plan["reuse"])
        original = replace_block(original, old_block)
    if digest(original) != plans["outputs"][plan["input"]]["json_sha256"]:
        raise ValueError(f"{name} input digest mismatch")
    data = replace_block(original, new_block) if plan["reuse"] else original
    rebuilt = simplify(data, d, moves) if moves else data
    if rebuilt != final:
        raise ValueError(f"{name} failed to reproduce the published JSON")
    return original, rebuilt


def check(task):
    name, directory = task
    before, after = round_trip(name)
    if directory:
        file = directory / plans["selected"][name]["input"]
        with file.open("xb") as stream:
            stream.write(gzip.compress(before, compresslevel=5, mtime=0))
    return name, digest(after)


def initialize():
    global rows, plans
    with (HERE / "results.csv").open() as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    plans = json.loads(gzip.decompress((HERE / "plans.json.gz").read_bytes()))
    if rows.keys() != plans["selected"].keys():
        raise ValueError("selection differs from the plans")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O to keep the arithmetic checks enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 3x9x21, defaults to the full group")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--inputs", type=Path, help="optionally save the starting schemes")
    args = parser.parse_args()
    initialize()
    if args.inputs:
        args.inputs.mkdir(exist_ok=True, parents=True)
    names = args.formats or list(rows)
    with ProcessPoolExecutor(args.jobs, initializer=initialize) as pool:
        for name, result in pool.map(check, ((n, args.inputs) for n in names)):
            print(name, result, "OK", flush=True)
