"""Reconstruct selected MMC schemes, including each exact change of coordinates."""

import argparse
import sys
import gzip
import hashlib
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from construction.rectangular_windows.build import make
from construction.rectangular_windows.family import HERE, INDEX, ROOT
from construction.rectangular_windows.replay import simplify

PLANS = json.loads(gzip.decompress((HERE / "plans.json.gz").read_bytes()))
INPUT_BLOCKS = {"6x6x12", "6x6x14", "8x8x18"}
if set(PLANS) != set(INDEX) - INPUT_BLOCKS:
    raise ValueError("plans and coefficient manifest disagree")


def join(data):
    parts = [json.loads(blob) for blob in data]
    d = parts[0]["n"][0]
    width = sum(t["n"][2] for t in parts)
    whole = dict(n=[d, d, width], m=sum(t["m"] for t in parts), u=[], v=[], w=[])
    left = 0
    for t in parts:
        a, b, c = t["n"]
        assert d == a == b
        r = width - c - left
        for u, v, w in zip(t["u"], t["v"], t["w"], strict=True):
            whole["u"].append(u)
            whole["v"].append(
                [x for j in range(d) for x in ([0] * left + v[j * c : (j + 1) * c] + [0] * r)]
            )
            whole["w"].append([0] * (d * left) + w + [0] * (d * r))
        left += c
    return json.dumps(whole, separators=(",", ":")).encode()


def reconstruct(name):
    opt = PLANS.get(name)
    if name in INPUT_BLOCKS:
        data = gzip.decompress((ROOT / INDEX[name]["json"]).read_bytes())
    elif "parts" in opt:
        data = join([reconstruct(f"6x6x{n}") for n in opt["parts"]])
    else:
        L, R = [np.array(opt[q], dtype=object) for q in ("L", "R")]
        assert L.shape == (opt["n"] // 2, opt["a"]) and R.shape == (opt["n"] // 2, opt["b"])
        raw, den = make(L, opt["n"] % 2, opt["h"], R)
        data = simplify(raw, den, opt["moves"])
    digest = hashlib.sha256(data).hexdigest()
    if digest != INDEX[name]["json_sha256"] or (opt and digest != opt["sha"]):
        raise ValueError(f"{name} reconstruction failed")
    return data


def rebuild(task):
    name, folder = task
    raw = reconstruct(name)
    if folder is not None:
        p = folder / Path(INDEX[name]["json"]).name
        with p.open("xb") as f:
            f.write(gzip.compress(raw, mtime=0))
    return name


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("names", nargs="*", help="e.g. 8x8x26 or 6x6x32")
    p.add_argument("--all", action="store_true")
    p.add_argument("--out", type=Path, help="write .json.gz files to this directory")
    p.add_argument("--jobs", type=int, default=1)
    args = p.parse_args()
    if args.all == bool(args.names):
        p.error("choose names or --all")
    names = list(INDEX) if args.all else []
    for arg in args.names:
        arg = arg.replace("×", "x")
        if arg not in INDEX:
            p.error("unknown format " + arg)
        names.append(arg)
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
    jobs = [(k, args.out) for k in dict.fromkeys(names)]
    with ProcessPoolExecutor(args.jobs) as pool:
        for i, k in enumerate(pool.map(rebuild, jobs), 1):
            print(i, k, "OK", flush=True)
