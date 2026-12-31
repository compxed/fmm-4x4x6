"""Check the cyclic windows independently, including the finite family certificate."""

import argparse
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent

# Pin the integral width-16 anchor even if a future catalogue replaces it.
ANCHOR = dict(
    format="7x7x16",
    products="496",
    denominator_lcm="1",
    coefficient_class="ZT",
    equations="614656",
    json="schemes/balanced/7x7x16_m496_ZT.json.gz",
    sha256="a7aefad46940e0755b05081a5d662b74de5203fdde111c106499f72f26e1d0ce",
    json_sha256="f31a06df340dba43541aa1f03aae9e5a2152799efb22499a6a1972dcaf04921a",
)


def main():
    sys.path.insert(0, str(HERE.parents[1]))
    from construction.frames.verify import check_rows

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 7x7x19 7x14x19")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--all", action="store_true", help="check the release and the width-16 anchor"
    )
    group.add_argument("--family", action="store_true", help="check all base widths from 16 to 31")
    args = parser.parse_args()
    if bool(args.formats) == (args.all or args.family):
        parser.error("supply format names, --all or --family")
    with (HERE / "results.csv").open() as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    rows[ANCHOR["format"]] = ANCHOR
    keys = [name.replace("×", "x") for name in args.formats]
    if args.all or args.family:
        keys = [f"7x7x{n}" for n in range(16, 32)]
        if args.all:
            keys += [k for k in rows if k not in keys]
    for k in keys:
        if k not in rows:
            parser.error(f"unknown format {k}")
        m, b, n = map(int, k.split("x"))
        if (m, b) == (7, 7) and int(rows[k]["products"]) != 31 * n + 11 * (n % 2):
            raise ValueError(f"{k} violates the expected family count")
    check_rows(rows[k] for k in keys)


if __name__ == "__main__":
    main()
