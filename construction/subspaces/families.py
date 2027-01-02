"""Check the small identities and the profiles that prove the family bounds."""

from collections import Counter
import csv
from math import lcm

from recipe import HERE, audit, audit_layer, load, pattern, pf


def denominator(terms):
    return lcm(
        *(x.denominator for triple in terms for row in triple for x in row.values())
    )


def check_layers(db):
    with (HERE / "families.csv").open() as fp:
        rows = {r["layer"]: r for r in csv.DictReader(fp)}
    assert rows.keys() == db["layers"].keys()
    checked = {}
    supports = {}
    for name, layer in db["layers"].items():
        row = rows[name]
        key = layer["outer"]
        block = db["pool"][key]
        a, b, c = block["d"]
        full = pf.load(block)
        X = [x for x, y, w in full]
        if key not in checked:
            audit(X, a, b, c, {i: (y, w) for i, (_, y, w) in enumerate(full)})
            checked[key] = denominator(full)
        audit_layer(X, a, b, layer)
        forms = pattern(layer)
        short = [(X[i], y, w) for i, (y, w) in forms.items()]
        D = lcm(checked[key], denominator(short))
        s, r = layer["width"], len(short)
        assert 0 < s < c and row["outer"] == key
        assert (a, b, c, len(X), s, r, len(X) - r, D) == tuple(
            int(row[k])
            for k in ("a", "b", "c", "n", "s", "active", "inactive", "denominator_lcm")
        )
        assert name in db["recipes"][row["example"]]["layers"]
        supports[name] = set(forms)
    prefix = "i2x3x4_20:012/3"
    left, right = supports[prefix + "a"], supports[prefix + "b"]
    assert (len(left), len(right), len(left & right), len(left | right)) == (
        15,
        15,
        10,
        20,
    )
    print("Verified outer identities", len(checked), "short layers", len(supports))
    return supports


def check_profiles(db, supports):
    pool, recipes = db["pool"], db["recipes"]
    with (HERE / "profiles.csv").open() as fp:
        rows = {r["format"]: r for r in csv.DictReader(fp)}
    assert rows.keys() == recipes.keys()
    for name, item in recipes.items():
        row = rows[name]
        p = item["plan"]
        assert p["fmt"] == name
        if "components" in p:
            cost = 0
            axis, cut = p["axis"], p["cut"]
            assert (axis, cut) == (int(row["split_axis"]), int(row["split_at"]))
            dims = pf.tup(name)
            assert 0 < cut < dims[axis]
            for fmt, size in zip(p["components"], (cut, dims[axis] - cut), strict=True):
                assert pf.fmt(dims[:axis] + (size,) + dims[axis + 1 :]) == fmt
                cost += (
                    int(rows[fmt]["products"])
                    if fmt in rows
                    else len(pool[fmt]["terms"])
                )
            profile = " + ".join(p["components"])
        else:
            block = pool[p["outer"]]
            assert p["outer"] == row["outer"]
            a, b, c = block["d"]
            u, t, v = (p[k] for k in ("u", "t", "v"))
            assert (u, t, v) == tuple(int(row[k]) for k in ("u", "t", "v"))
            widths = [v] * len(block["terms"])
            total = c * v
            for key, copies in item["layers"].items():
                total += copies * db["layers"][key]["width"]
                for i in supports[key]:
                    widths[i] += copies
            assert row["layers"] == " + ".join(
                f"{n}*{key}" for key, n in item["layers"].items()
            )
            assert (a * u, b * t, total) == pf.tup(row["orientation"])
            assert pf.fmt((a * u, b * t, total)) == name
            costs = []
            for w, count in sorted(Counter(widths).items()):
                inner = pool[item["inside"][str(w)]]
                assert inner["d"] == [u, t, w]
                costs.append((count, len(inner["terms"])))
            cost = sum(n * r for n, r in costs)
            profile = " + ".join(f"{n}*{r}" for n, r in costs)
        assert row["profile"] == profile, name
        assert int(row["products"]) == cost == p["pred"], name
    print("Verified cost profiles", len(rows))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    data = load()
    check_profiles(data, check_layers(data))
