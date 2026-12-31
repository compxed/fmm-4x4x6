"""Verify published coefficient tensors independently of all construction code."""

import argparse
import csv
import gzip
import hashlib
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def verify(exe, row):
    path = ROOT / row["json"]
    data = path.read_bytes()
    raw = gzip.decompress(data)
    for block, field in ((data, "sha256"), (raw, "json_sha256")):
        if hashlib.sha256(block).hexdigest() != row[field]:
            raise ValueError(f"{path} failed {field}")
    stats = subprocess.check_output([exe, str(len(raw))], input=raw).decode().split()
    if stats[:3] != [row["format"], row["products"], row["denominator_lcm"]]:
        raise ValueError(f"{path} inconsistent dimensions, rank or denominator")
    if stats[8:10] != [row["equations"], "0"]:
        raise ArithmeticError(f"{path} failed {stats[9]} Brent equations")
    cls = "ZT" if stats[5] == "0" else "Z" if stats[2] == "1" else "Q"
    if cls != row["coefficient_class"]:
        raise ValueError(f"{path} wrong coefficient class")
    print(f'{stats[0]}  {stats[1]} products  {stats[8]} equations  OK', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 13x14x17 20x22x22")
    parser.add_argument("--all", action="store_true", help="check the whole release")
    args = parser.parse_args()
    with (HERE / "results.csv").open() as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    if bool(args.formats) == args.all:
        parser.error("supply format names or --all")
    names = [name.replace("×", "x") for name in args.formats]
    if set(names) - rows.keys():
        parser.error(f"unknown formats {sorted(set(names) - rows.keys())}")
    check_rows(rows[k] for k in (rows if args.all else names))


def check_rows(rows):
    """Compile the exact checker once for a sequence of result records."""
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work) / "check"
        subprocess.run(["g++", "-std=c++17", "-O3", HERE / "exact.cpp",
                        "-lgmpxx", "-lgmp", "-o", exe], check=True)
        for row in rows:
            verify(exe, row)


if __name__ == "__main__":
    main()
