"""Generate the catalogue views and the README construction guide from results.csv."""
import argparse
import csv
import io
import sys
from collections import defaultdict
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if not __package__:
    sys.path.insert(0, str(ROOT))

import verify

# Each row belongs to one family, including descendants filed with their parent.
# The last two fields describe the method and link to its construction notes.
FAMILIES = [
    ("Layer intersections", {"layer intersections", "grouped proportional forms", "sum with layer intersections"},
     "Match proportional left forms across layers and choose the overlaps that reduce the inner product costs",
     "construction/intersections/README.md"),
    ("Subspace layers", {"shared left forms", "two subspace layers", "sum with subspace layers"},
     "Keep the left forms fixed while reducing column layers, then group products by their active layers",
     "construction/subspaces/README.md"),
    ("Secant directions", {"secant directions"},
     "Intersect lines through rank-one output directions and eliminate dependent pairs on a short layer",
     "construction/secants/README.md"),
    ("Boundary geometry", {"boundary geometry"},
     "Project groups of terms together and combine relations across two block sizes",
     "construction/boundary_geometry/README.md"),
    ("Unequal blocks and shared column corrections",
     {"unequal block grouping", "shared column correction", "sum of blocks", "layers",
      "groups and layers", "second-pass block sum", "2x3x4 grouping", "3x4x8 grouping"},
     "Group terms on unequal blocks or share an odd column with an existing output",
     "construction/dual_blocks/README.md"),
    ("Shared sums for 3×5×n", {"linear graph"},
     "Split the columns and reuse partial sums in the two input maps and the output map",
     "construction/linear_graphs/README.md"),
    ("Integer layers and block sums",
     {"layered integer product", "seven integer blocks", "integer block sum", "integer projection"},
     "Fit a smaller product to the surviving layers of each outer term, then eliminate dependent pairs",
     "construction/integer_layers/README.md"),
    ("Cyclic cuts",
     {"two cyclic cuts", "three cyclic cuts", "sum with cyclic cuts", "cyclic prefix quotient",
      "cyclic quotient restriction", "sum with prefix quotients", "seven blocks with prefix quotients"},
     "Project a shared prefix and use equal sums of pairs of factors to eliminate products",
     "construction/cyclic_cuts/README.md"),
    ("Paired diagonal corrections",
     {"paired diagonal", "two diagonal pairs", "diagonal restriction", "diagonal direct sum",
      "diagonal block composition"},
     "Route a pair of boundary terms to one output and include it in a smaller product",
     "construction/diagonal/README.md"),
    ("Intersecting cuts and unequal cyclic windows",
     {"intersecting window cuts", "sum with intersecting cuts", "unequal cyclic windows"},
     "Cancel entire groups at intersections, or close a gap with a smaller matrix product",
     "construction/window_cuts/README.md"),
    ("Odd windows and coefficient refinements",
     {"odd window projection", "denominator reduction for a projected grid", "dyadic window frame",
      "extended rectangular window with a column correction"},
     "Project one column, share its correction or reduce denominators by changing coordinates",
     "construction/odd_windows/README.md"),
    ("Window projections and compositions",
     {"projected window", "aligned window blocks", "sum with window blocks",
      "tensor product with window blocks", "unequal window blocks", "sum with projected windows",
      "unequal blocks with projected windows", "window sum with trilinear aggregation"},
     "Project a window, align block coordinates and remove dependent products",
     "construction/window_derivatives/README.md"),
    ("Rectangular cyclic windows",
     {"rectangular windows", "rectangular windows with a column correction",
      "column sum with rectangular windows"},
     "Use two window lengths, share the odd-column correction and join column blocks",
     "construction/rectangular_windows/README.md"),
    ("Cyclic windows",
     {"cyclic windows", "cyclic windows with a column correction", "sum with cyclic windows"},
     "Overlap seven-vector windows, correct two columns together at odd widths and join blocks",
     "construction/cyclic_windows/README.md"),
    ("Output directions and aggregation",
     {"matched output directions", "aligned output groups", "even aggregation",
      "restricted aggregation", "sum with aggregated blocks", "reduced block sum",
      "sum of rectangular blocks", "sum of aligned blocks"},
     "Match output lines across rectangular blocks or restrict a trilinear aggregation",
     "construction/frames/README.md"),
    ("Paired blocks", {"balanced grouped blocks", "elimination of factor pairs",
                       "block sum after reduction", "sum of balanced blocks",
                       "shortened grouped blocks", "aligned block factors"},
     "Group shared factors, eliminate dependent products and reuse the simplified blocks",
     "construction/paired_blocks/README.md"),
    ("Four-edge cycle", {"four-edge cycle"},
     "Lift four frames around a cycle and balance the three factors",
     "construction/block_reductions/README.md#four-edge-cycle"),
    ("Shared directions", {"shared directions"},
     "Align subspaces of two blocks and eliminate dependent pairs",
     "construction/block_reductions/README.md#shared-directions"),
    ("LITA restrictions and sums", {"LITA restriction", "LITA and pair elimination", "sum of restricted blocks"},
     "Restrict a square product, eliminate terms and join rectangular blocks",
     "construction/block_reductions/README.md#restrictions-and-sums"),
    ("Block reductions and refinements", {"block simplification", "grouped block reduction", "coefficient refinement"},
     "Group shared factors and simplify coefficients by exact transformations",
     "construction/block_reductions/README.md#coefficient-refinements"),
    ("Triangles", {"triangle"},
     "Match incident triples, then correct the residual in 12 blocks", "CONSTRUCTION.md"),
    ("Interpolation", {"interpolation"},
     "Evaluate at projective points and interpolate", "INTERPOLATION.md"),
    ("Interpolation and aligned blocks",
     {"interpolation pairs", "aligned block pairs", "sum of reduced blocks", "Strassen with reduced blocks"},
     "Align two copies of a block, eliminate dependent pairs and reuse the result",
     "construction/interpolation_pairs/README.md"),
    ("Six shared pairs", {"interpolation and VW merging"},
     "Align two interpolation blocks and merge six equal V and W pairs",
     "construction/six_pairs/README.md"),
    ("Cyclic schemes", {"cyclic"},
     "Rotate a local construction and restrict columns", "CYCLIC.md"),
    ("Two periods and paired cuts", {"two periods", "two-period cut", "paired cut", "two-period sum"},
     "Match two cyclic periods, project column pairs and join blocks", "construction/two_periods/README.md"),
    ("The 80-product grid", {"3×4×9 grid"},
     "Solve for the missing factor in the 3×4×9 grid", "GRID.md"),
    ("Pair elimination", {"pair elimination", "flip and pair elimination", "pair substitution"},
     "Eliminate dependent pairs of factors and reuse the reduced schemes",
     "construction/pair_reductions/README.md#pair-elimination"),
    ("Projections and elimination", {"projection and elimination"},
     "Project a dimension and eliminate terms sharing one proportional factor",
     "construction/coordinates/README.md#projections-and-elimination"),
    ("Sums and corner blocks", {"sums of projections", "corner Strassen"},
     "Join projected schemes along an axis or fit them to seven Strassen blocks",
     "construction/coordinates/README.md#sums-and-corner-blocks"),
    ("Grouped 2x3x4 products", {"grouped 2×3×4"},
     "Group four pairs of outer terms and align the inner coordinates",
     "construction/grouped_234/README.md"),
    ("Grouped grid blocks", {"grouped grid blocks", "grouping and elimination"},
     "Combine products with a shared factor before expanding a block grid",
     "construction/pair_reductions/README.md#grouped-grids"),
    ("Practical grid blocks", {"practical grid blocks", "practical grid sum"},
     "Shorten blocks and combine proportional factors of the 80-product grid",
     "construction/grid_variants/README.md#lower-product-counts"),
    ("XOR grid and sums", {"XOR grid", "XOR grid sum"},
     "Use XOR labels on 20 columns, then reuse the grid in larger sums",
     "construction/grid_variants/README.md#equal-product-counts"),
    ("Latin cube", {"Latin cube"},
     "Share node products across three axes in 3×8×27",
     "construction/projected_grids/README.md#latin-cube"),
    ("Projected grids", {"projected grid"},
     "Complete the 4×4×16, 4×5×25 and 4×6×36 grids using projections",
     "construction/projected_grids/README.md#projected-grids"),
    ("Projections by edge partitions", {"edge partition", "edge restriction"},
     "Pair the edges of an eight-point grid or group nine points along affine lines",
     "construction/edge_groups/README.md"),
    ("Grid quotients and restrictions", {"cube quotient", "grid quotient", "grid restriction", "symmetric projection"},
     "Project the column space, then solve for the missing factor or restrict a symmetric grid",
     "construction/quotients/README.md"),
    ("Sums from grid quotients", {"quotient sum"},
     "Combine a smaller grid scheme with other known products",
     "construction/quotients/README.md#block-sums"),
    ("Strassen on blocks", {"block Strassen"},
     "Choose rectangular blocks and adapt the seven products to their dimensions",
     "construction/derived/README.md#strassen-on-blocks"),
    ("Grouping and substitution", {"shared outputs", "unequal block substitution", "subspace substitution"},
     "Combine proportional outputs or replace inner schemes within a fixed plan",
     "construction/derived/README.md#grouping-and-substitution"),
    ("Axis splits and tensor products", {"axis split", "tensor product"},
     "Join two schemes along one axis or multiply their dimensions coordinatewise",
     "construction/derived/README.md#axis-splits-and-tensor-products"),
    ("Shortened blocks", {"shortened blocks"},
     "Trim the last block along an axis", "SHORTENED.md"),
    ("Unequal blocks", {"unequal blocks"},
     "Choose different block sizes along several axes", "BLOCKS.md#earlier-block-plans"),
    ("Folded blocks and subspaces", {"folded", "subspace"},
     "Choose subspaces so that some inner products use smaller factors",
     "BLOCKS.md#earlier-block-plans"),
    ("Grouped products", {"grouped products", "grouped blocks"},
     "Combine terms sharing a factor into a rectangular product", "GROUPED.md"),
    ("Block sums", {"block sum", "earlier sum"},
     "Split a dimension and add the costs of smaller products",
     "BLOCKS.md#propagation-through-blocks"),
    ("Linear elimination", {"elimination"},
     "Remove a dependent term and redistribute its coefficients",
     "BLOCKS.md#reductions-by-linear-dependence"),
]


def anchor(title):
    return title.lower().replace(" ", "-")


def other_coefficients():
    """Use the same historical paths as the independent verifier."""
    for spec in verify.RING_VARIANTS:
        denominator, cls = verify.ring_coefficients(spec)
        yield {
            "format": "x".join(map(str, spec[:3])),
            "products": str(spec[3]),
            "coefficient_class": cls,
            "denominator_lcm": str(denominator),
            "json": "schemes/" + verify.ring_name(spec, verify.mmc_filename),
            "txt": "schemes/" + verify.ring_name(spec, verify.filename),
            "maple": "catalogue/maple/" + verify.ring_name(spec, verify.maple_filename),
        }


def cell(row, selected):
    count = row["products"]
    if selected:
        count = f"**{count}**"
    cls = row["coefficient_class"]
    label = "" if cls == "Q" else " " + cls
    return (f"{count}{label} [JSON](../{row['json']}) [TXT](../{row['txt']}) "
            f"[Maple]({row['maple'].removeprefix('catalogue/')})")


def denominator_tradeoff(current, alternative):
    """Retain a smaller D or a scheme avoiding a prime required by the faster one."""
    required = int(current["denominator_lcm"])
    other = int(alternative["denominator_lcm"])
    if min(required, other) < 1:
        raise ValueError("Invalid denominator")
    if other < required:
        return True
    while (common := gcd(required, other)) > 1:
        required //= common
    return required > 1


def table(entries, variants, alternatives):
    lines = ["| Format | Integer | Fractional | Method |", "|---|---|---|---|"]
    for row in entries:
        fmt = "⟨" + row["format"].replace("x", ",") + "⟩"
        method = row["method"]
        if row["json"] in (
            "schemes/4x4x4_m48_Q.json.gz",
            "schemes/variants/4x4x6_m72_Q.json.gz",
            "schemes/dual_blocks/12x12x12_m1038_Q.json.gz",
        ):
            method += " · [Addition schedules](../construction/additions/README.md)"
        if method == "linear graph":
            method += " · [Graphs and variants](../construction/linear_graphs/README.md)"
        if method == "interpolation and VW merging":
            method += " · [Original addition plans](../construction/six_pairs/README.md)"
        fractional = row["coefficient_class"] == "Q"
        columns = ["", ""]
        columns[fractional] = cell(row, True)
        earlier = []
        for option in alternatives.get(row["format"], []):
            if all(denominator_tradeoff(x, option) for x in [row, *earlier]):
                earlier.append(option)
        if earlier:
            columns[1] += f" (D={row['denominator_lcm']})"
        previous = row
        for alternate in earlier:
            if (not fractional or alternate["coefficient_class"] != "Q"
                    or int(alternate["products"]) <= int(previous["products"])):
                raise ValueError(f"Invalid fractional alternative for {fmt}")
            columns[1] += "<br>" + cell(alternate, False) + f" (D={alternate['denominator_lcm']})"
            previous = alternate
        if other := variants.get(row["format"]):
            if (other["coefficient_class"] == "Q") == fractional or int(other["products"]) < int(row["products"]):
                raise ValueError(f"Invalid coefficient alternative for {fmt}")
            columns[not fractional] = cell(other, False)
        lines.append(f"| {fmt} | {columns[0]} | {columns[1]} | {method} |".replace("|  |", "| |"))
    return "\n".join(lines)


GUIDE = ("**Bold** counts and the method refer to the selection in the [main CSV](results.csv) "
         "and [JSON index](../matmulcatalog-index.json). Integer schemes use ternary (ZT) or other "
         "integer (Z) coefficients. Fractional schemes (Q) require an invertible common denominator. "
         "Where several fractional counts are shown, D gives each common denominator. "
         "An empty cell means no variant is listed in that class. "
         "[Additional files and denominators](ring_variants.csv) · "
         "[Coefficient conventions](../README.md#coefficient-conventions)")


def views():
    with (HERE / "results.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
    variants = {r["format"]: r for r in other_coefficients()}
    alternatives = defaultdict(list)
    for source in ("cyclic_cuts/denominators.csv", "window_cuts/alternatives.csv", "dual_blocks/alternatives.csv",
                   "boundary_geometry/alternatives.csv", "secants/alternatives.csv", "subspaces/alternatives.csv",
                   "intersections/alternatives.csv"):
        with (ROOT / "construction" / source).open(encoding="utf-8") as src:
            for alternative in csv.DictReader(src):
                alternatives[alternative["format"]].append(alternative)
    for options in alternatives.values():
        options.sort(key=lambda r: int(r["products"]))
    stream = io.StringIO()
    fields = ("format", "products", "coefficient_class", "denominator_lcm", "json", "txt", "maple")
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(variants.values())
    yield HERE / "ring_variants.csv", None, None, stream.getvalue().removesuffix("\n")

    dimensions = defaultdict(list)
    families = defaultdict(list)
    by_method = {m: title for title, methods, _, _ in FAMILIES for m in methods}
    if len(by_method) != sum(len(m) for _, m, _, _ in FAMILIES):
        raise ValueError("A method belongs to multiple families")
    formats = [tuple(map(int, row["format"].split("x"))) for row in rows]
    if formats != sorted(set(formats)):
        raise ValueError("Expected distinct formats in numeric order")
    for row, fmt in zip(rows, formats, strict=True):
        families[by_method[row["method"]]].append(row)
        dimensions[min(fmt)].append(row)

    links = " · ".join(f"[{i}](#dimension-{i})" for i in dimensions)
    dims = ["## By smallest dimension", GUIDE, links]
    for i, entries in dimensions.items():
        dims.extend([f"### Dimension {i}", table(entries, variants, alternatives)])
    yield HERE / "README.md", "## By smallest dimension", None, "\n\n".join(dims)

    overview = ["| Construction family | Method |", "|---|---|"]
    active = [family for family in FAMILIES if family[0] in families]
    groups = ["# Schemes by construction",
              "[Browse by dimension](README.md) · [CSV](results.csv) · [Archive](../archive/README.md) · "
              "[How the schemes are found](../README.md#how-the-schemes-are-found)",
              GUIDE,
              " · ".join(f"[{t}](#{anchor(t)})" for t, *_ in active)]
    for title, _, description, notes in active:
        entries = families[title]
        overview.append(f"| [{title}](catalogue/by_method.md#{anchor(title)}) "
                        f"| {description} · [Notes]({notes}) |")
        groups.extend([f"## {title}", f"[Construction notes](../{notes})", table(entries, variants, alternatives)])
    yield HERE / "by_method.md", None, None, "\n\n".join(groups)
    yield ROOT / "README.md", "| Construction family |", "\n\n## ", "\n".join(overview)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="update the tables in place")
    args = parser.parse_args()
    for path, start, end, output in views():
        raw = path.read_text(encoding="utf-8") if path.exists() else ""
        left = raw.index(start) if start else 0
        right = raw.index(end, left) if end else len(raw)
        expected = raw[:left] + output + (raw[right:] if end else "\n")
        if args.write:
            path.write_text(expected, encoding="utf-8")
        elif raw != expected:
            raise ValueError(f"{path.name} is stale. Run python3 catalogue/render.py --write")
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
