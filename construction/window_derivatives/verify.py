"""Verify the ordered tensors independently of all construction and replay code."""

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT))

from construction.rectangular_windows.verify import build, check  # noqa: E402
from verify import maple_rows, mmc_rows, text_rows  # noqa: E402


def records(filename, directory=HERE):
    with (directory / filename).open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    result = {(row["format"], row["products"]): row for row in rows}
    if not result or len(result) != len(rows):
        raise ValueError(f"{filename} is empty or contains duplicate format and product counts")
    return result


def compare_encodings(row):
    """Match both exports to the verified JSON, including the output transpose."""
    a, b, c = map(int, row["format"].split("x"))
    rank = int(row["products"])
    json_rows = mmc_rows(ROOT / row["json"], a, b, c, rank)
    maple = maple_rows(ROOT / row["maple"], a, b, c, rank)
    text = text_rows(ROOT / row["txt"], a * b, b * c, a * c)
    order = [j * a + i for i in range(a) for j in range(c)]
    strings = {i: str(i) for i in range(-64, 65)}
    for t, (json_row, maple_row, txt_row) in enumerate(
        zip(json_rows, maple, text, strict=True)
    ):
        for f, factor in enumerate(json_row):
            tokens = [strings[x] if x in strings else str(x) for x in factor]
            if tokens != maple_row[f]:
                raise ValueError(
                    f"{row['format']} Maple mismatch at product {t + 1}, factor {f}"
                )
            if f == 2:
                tokens = [tokens[i] for i in order]
            if tokens != txt_row[f]:
                raise ValueError(
                    f"{row['format']} TXT mismatch at product {t + 1}, factor {f}"
                )


def verify_one(item):
    row, exact, pair, encodings = item
    result = check((ROOT / row["json"], row), exact, pair)
    if encodings:
        compare_encodings(row)
    return result


def main(directory=HERE):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formats", nargs="*", help="e.g. 4x7x15 13x14x28")
    parser.add_argument("--all", action="store_true", help="check the complete release")
    parser.add_argument(
        "--pairs", action="store_true", help="verify all three pair ranks"
    )
    parser.add_argument(
        "--encodings", action="store_true", help="compare TXT and Maple with JSON"
    )
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    if args.all == bool(args.formats) or args.jobs < 1:
        parser.error("choose --all or one or more formats and a positive job count")

    rows = records("results.csv", directory)
    metrics = records("coefficients.csv", directory)
    if rows.keys() != metrics.keys():
        raise ValueError("the coefficient measures and results list different formats")
    for key, row in rows.items():
        metric = metrics[key]
        if metric["denominator"] != row["denominator_lcm"] or any(
            metric[f] != row["products"] for f in ("products", "uv", "vw", "wu")
        ):
            raise ValueError(f"{key} inconsistent counts or denominator")
        row.update(metric)
    requested = {s.replace("×", "x") for s in args.formats}
    unknown = requested - {fmt for fmt, _ in rows}
    if unknown:
        parser.error(f"unknown formats {sorted(unknown)}")
    # Verify both coefficient classes when a format has two product counts.
    names = [key for key in rows if args.all or key[0] in requested]
    with tempfile.TemporaryDirectory() as work:
        exact = build("exact", work)
        pair = build("pair_rank", work) if args.pairs else None
        tasks = [(rows[k], exact, pair, args.encodings) for k in names]
        total = 0
        with ProcessPoolExecutor(args.jobs) as pool:
            for k, rank, eq in pool.map(verify_one, tasks):
                print(k, rank, eq, "OK", flush=True)
                total += eq
        print(len(names), "schemes,", total, "equations, 0 residuals")


if __name__ == "__main__":
    main()
