"""Reproduce the canonical coefficient hashes solely from the small blocks and layers."""

from pathlib import Path
import csv, gzip, hashlib, sys
import recipe
from recipe import pf

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    db = recipe.load()
    pool = db["pool"]
    plans = db["recipes"]
    with open(ROOT / "results.csv") as f:
        rows = {r["format"]: r for r in csv.DictReader(f)}
    assert set(plans) == set(rows)

    def rebuild(key):
        if key in pool:
            return pf.load(pool[key])
        item = plans[key]
        p = item["plan"]
        if "components" in p:
            a, b = p["components"]
            return recipe.join(pf.tup(key), p["axis"], p["cut"], rebuild(a), rebuild(b))
        return recipe.build(item, pool)

    for name in sys.argv[1:] or rows:
        result = rebuild(name)
        assert len(result) == int(rows[name]["products"])
        data = pf.dense(pf.tup(name), result)
        digest = hashlib.sha256(data).hexdigest()
        assert digest == rows[name]["json_sha256"], name
        published = ROOT.parents[1] / rows[name]["json"]
        assert gzip.decompress(published.read_bytes()) == data, name
        print(name, len(result), "OK", flush=True)


if __name__ == "__main__":
    main()
