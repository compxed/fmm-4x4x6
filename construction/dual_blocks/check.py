"""Check the family certificates and arbitrary generated members, without the generator."""
import argparse
import csv
from functools import lru_cache
import json
from math import lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
import verify


def tensor(path, a, b, n, products):
    cyclic = verify.file_type(path) == ".json"
    rows = (verify.mmc_rows(path, a, b, n, products) if cyclic else
            verify.text_rows(path, a*b, b*n, a*n))
    terms, scales = [], [1, 1, 1]
    for factors in rows:
        term = []
        for i, row in enumerate(factors):
            entries = []
            for j, t in enumerate(row):
                if t == 0 or t == "0":
                    continue
                q = verify.coefficient(str(t))
                scales[i] = lcm(scales[i], q.denominator)
                entries.append((j, q))
            if not entries:
                raise ValueError(f"{path} empty factor")
            term.append(entries)
        terms.append(term)
    if len(terms) != products:
        raise ValueError(f"{path} product count")
    return verify.exact(terms, scales, a, b, n, cyclic)


@lru_cache(None)
def witness(filename):
    path = ROOT / filename
    if verify.file_type(path) == ".json":
        obj = json.loads(verify.read_ascii(path))
        (m, p, q), cost = obj["n"], obj["m"]
    else:
        fmt, rank = path.stem.split("_")
        m, p, q = map(int, fmt.split("x"))
        cost = int(rank)
    if m != 2:
        raise ValueError(filename)
    tensor(path, m, p, q, cost)
    return p, q, cost


def certificates():
    formulas, examples = {}, {}
    with (HERE / "families.csv").open() as f:
        for r in csv.DictReader(f):
            a, b, start, h = (int(r[k]) for k in ("a", "b", "k_min", "h"))
            if not 0 < 2*h < b or not 1 <= a <= b or start != b+1 or (a, b) in formulas:
                raise ValueError(r)
            cost = rows = 0
            for filename in r["witnesses"].split():
                p, q, rank = witness(filename)
                if h not in (p, q):
                    raise ValueError(filename)
                rows += p + q - h
                cost += rank
            block = "x".join(map(str, sorted((2, a, h))))
            if rows != a or cost != int(r["block_products"]) or r["block"] != block:
                raise ValueError(r)
            c, d = (a+1)*(b+1)-2, cost+a*(b-2*h)
            if (c, d) != (int(r["stage"]), int(r["correction"])):
                raise ValueError(r)
            formulas[a, b] = start, c, d
            for n in map(int, r["widths"].split()):
                if n % 2 == 0 or n//2 < start:
                    raise ValueError(r)
                examples[f"{a}x{b}x{n}"] = c*(n//2)+d
    with (HERE / "results.csv").open() as f:
        published = {r["format"]: int(r["products"]) for r in csv.DictReader(f)
                     if r["method"] == "shared column correction"}
    if not formulas or examples != published:
        raise ValueError("family instances disagree with the release")
    return formulas


def check_member(path, formulas):
    obj = json.loads(verify.read_ascii(path))
    a, b, n = obj["n"]
    start, c, d = formulas[a, b]
    bound = c*(n//2)+d
    if n % 2 != 1 or n//2 < start or not 0 < obj["m"] <= bound:
        raise ValueError(f"{path} outside the family or over the bound")
    eq = tensor(path, a, b, n, obj["m"])
    return f"{a}x{b}x{n} in {obj['m']} products, {eq} exact equations"


def published(pairs, jobs):
    """Use the independent integer tensor checker and optional modular rank test."""
    from concurrent.futures import ThreadPoolExecutor
    from tempfile import TemporaryDirectory
    from construction.rectangular_windows.verify import build, check

    with (HERE / "coefficients.csv").open() as f:
        metrics = {row["format"]: row for row in csv.DictReader(f)}
    tasks = []
    with (HERE / "results.csv").open() as f:
        for record in csv.DictReader(f):
            stats = metrics.pop(record["format"])
            for key in ("products", "coefficient_class", "denominator_lcm"):
                if record[key] != stats[key]:
                    raise ValueError(f"{record['format']} inconsistent {key}")
            if any(stats["rank_"+pair] != record["products"] for pair in ("uv", "vw", "wu")):
                raise ValueError("unexpected pair ranks")
            if int(stats["input_additions"]) - int(stats["direct_additions"]) != int(stats["saved"]):
                raise ValueError("incorrect saving")
            record.update(nnz=stats["nnz"], peak=stats["peak"], direct_adds=stats["direct_additions"])
            tasks.append((ROOT / record["json"], record))
    if metrics or not tasks:
        raise ValueError("inconsistent manifests")
    with TemporaryDirectory() as work:
        exact = build("exact", work)
        pair = build("pair_rank", work) if pairs else None
        with ThreadPoolExecutor(jobs) as pool:
            total = 0
            for key, rank, eq in pool.map(lambda x: check(x, exact, pair), tasks):
                print(key, rank, "OK", flush=True)
                total += eq
    print(len(tasks), "schemes,", total, "equations, 0 residuals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json", type=Path, nargs="*")
    parser.add_argument("--published", action="store_true", help="check the published JSON and metrics")
    parser.add_argument("--pairs", action="store_true", help="also check UV, VW and WU in all published files")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    formulas = certificates()
    print(len(formulas), "formulas and all small products verified")
    for path in args.json:
        print(check_member(path, formulas))
    if args.published or args.pairs:
        published(args.pairs, args.jobs)
