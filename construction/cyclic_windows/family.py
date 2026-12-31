"""Write the ordered 7x7xn scheme for any n >= 16 as dense MMC JSON."""

import argparse
import gzip
import json
from pathlib import Path

SCHEMES = Path(__file__).resolve().parents[2] / "schemes"


def block(width):
    if width == 16:
        path = SCHEMES / "balanced/7x7x16_m496_ZT.json.gz"
    else:
        rank = 31 * width + 11 * (width % 2)
        path = SCHEMES / "cyclic_windows" / f"7x7x{width}_m{rank}_Q.json.gz"
    return json.loads(gzip.decompress(path.read_bytes()))


def write_scheme(n, out):
    """Stream rows. Each V row has seven strips, each W row is transposed."""
    if n < 16:
        raise ValueError("the bound starts at width 16")
    # Keep the published 32-column scheme for that width.
    copies, rem = divmod(n - 16, 16) if n > 32 else (0, n - 16)
    last = block(16 + rem)
    base = block(16) if copies else None
    rank = (copies * base["m"] if copies else 0) + last["m"]
    if rank != 31 * n + 11 * (n % 2):
        raise ValueError("unexpected product count")
    out.write('{"n":[7,7,%d],"m":%d' % (n, rank))
    for key in "uvw":
        out.write(',"' + key + '":[')
        first = True
        for i in range(copies + 1):
            scheme = base if i < copies else last
            width = scheme["n"][2]
            left = 16 * i
            right = n - width - left
            for row in scheme[key]:
                if key == "v":
                    row = [
                        x
                        for j in range(7)
                        for x in [0] * left + row[j * width : (j + 1) * width] + [0] * right
                    ]
                elif key == "w":
                    row = [0] * (7 * left) + row + [0] * (7 * right)
                if not first:
                    out.write(",")
                first = False
                out.write(json.dumps(row, separators=(",", ":")))
        out.write("]")
    out.write("}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=int)
    parser.add_argument("--out", type=Path, required=True, help="new .json or .json.gz file")
    args = parser.parse_args()
    if args.width < 16:
        parser.error("width must be at least 16")
    writer = gzip.open if args.out.suffix == ".gz" else open
    with writer(args.out, "xt", encoding="ascii") as out:
        write_scheme(args.width, out)
    print(f"7x7x{args.width}  {31 * args.width + 11 * (args.width % 2)} products")
