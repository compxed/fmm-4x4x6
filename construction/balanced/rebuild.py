"""Reconstruct the balanced MMC files with exact rational arithmetic."""
import argparse
import csv
from fractions import Fraction
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def check(data, expected, name):
    if sha256(data).hexdigest() != expected:
        raise ValueError(f"{name} has a different SHA-256 digest")


@lru_cache(maxsize=8192)
def scalar(token):
    return Fraction(token)


def add(row, i, change):
    value = row.get(i, 0) + change
    if value:
        row[i] = value
    else:
        row.pop(i, None)


def update(left, right, multiplier):
    for i, x in right.items():
        add(left, i, multiplier * x)


def replay(data, operations):
    n = data["n"]
    factors = []
    for label in "uvw":
        factors.append([{i: scalar(v) for i, v in enumerate(row) if v and v != "0"}
                        for row in data.pop(label)])
    for tag, *args in operations:
        if tag == "T":
            index, x, y = args
            u, v = scalar(x), scalar(y)
            for rows, factor in zip(factors, (u, v, 1 / (u * v))):
                if factor != 1:
                    rows[index] = {i: value * factor for i, value in rows[index].items()}
            continue
        axis, i, j, x, *rest = args
        a, b, c = axis, (axis + 1) % 3, (axis + 2) % 3
        t = scalar(x)
        if i == j or not 0 <= a < 3 or min(i, j) < 0:
            raise ValueError("invalid operation indices")
        if tag == "S":
            if max(i, j) >= n[a] or rest:
                raise ValueError("invalid basis change")
            for row in factors[a]:
                for k in range(n[b]):
                    v = row.get(j * n[b] + k)
                    if v:
                        add(row, i * n[b] + k, t * v)
            for row in factors[c]:
                for k in range(n[c]):
                    v = row.get(k * n[a] + i)
                    if v:
                        add(row, k * n[a] + j, -t * v)
        elif tag == "F":
            y, = rest
            s = scalar(y)
            left, right = factors[a][i], factors[a][j]
            if left.keys() != right.keys() or any(
                    t * val + s * right[h] for h, val in left.items()):
                raise ValueError("uncancelled cross term")
            update(factors[b][i], factors[b][j], t)
            update(factors[c][j], factors[c][i], s)
        else:
            raise ValueError(f"unknown transformation {tag}")
    return factors


def encode(n, rank, factors, compact):
    # Both layouts use the same coefficient order. Match original line breaks.
    line = b"" if compact else b"\n"
    buf = bytearray(json.dumps({"n": n, "m": rank}, separators=(",", ":"))[:-1].encode())
    for axis, (label, rows) in enumerate(zip("uvw", factors)):
        buf.extend(f',"{label}":['.encode() + line)
        width = n[axis] * n[(axis + 1) % 3]
        for j, row in enumerate(rows):
            if j:
                buf.extend(b",")
            tokens = [b"0"] * width
            for i, value in row.items():
                text = str(value).encode("ascii")
                tokens[i] = text if value.denominator == 1 else b'"' + text + b'"'
            buf.extend(b"[" + b",".join(tokens) + b"]" + line)
        buf.extend(b"]")
    buf.extend(b"}\n")
    return bytes(buf)


def rebuild(row, ops):
    path = ROOT / row["source"]
    b = path.read_bytes()
    check(b, row["source_sha256"], path)
    raw = gzip.decompress(b) if path.suffix == ".gz" else b
    check(raw, row["source_json_sha256"], path)
    data = json.loads(raw)
    if data["m"] != int(row["products"]) or data["n"] != list(map(int, row["format"].split("x"))):
        raise ValueError("wrong source shape or product count")
    factors = replay(data, ops)
    out = encode(data["n"], data["m"], factors, row["layout"] == "compact")
    check(out, row["json_sha256"], row["json"])
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 3x4x9 6x21x29 (default all)")
    parser.add_argument("--out", type=Path, help="write new uncompressed JSON files here")
    args = parser.parse_args()
    with (HERE / "results.csv").open(newline="", encoding="utf-8") as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    with gzip.open(HERE / "operations.json.gz", "rt", encoding="ascii") as f:
        steps = json.load(f)
    if rows.keys() != steps.keys():
        raise ValueError("recipe list differs from results")
    if set(args.formats) - rows.keys():
        parser.error("choose formats from construction/balanced/results.csv")
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    for key in args.formats or rows:
        row = rows[key]
        raw = rebuild(row, steps[key])
        if args.out:
            with (args.out / Path(row["json"]).stem).open("xb") as f:
                f.write(raw)
        print("OK", key, row["json_sha256"], flush=True)


if __name__ == "__main__":
    main()
