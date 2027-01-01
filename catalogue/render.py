"""Generate the catalogue views and the README construction guide from results.csv."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
# Each row belongs to one family, including descendants filed with their parent.
# The last two fields describe the method and link to its construction notes.
FAMILIES = [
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


def table(entries):
    lines = ["| Format | Products | Class | Method | Coefficients |",
             "|---|---:|---|---|---|"]
    for row in entries:
        fmt = "⟨" + row["format"].replace("x", ",") + "⟩"
        links = (f"[JSON](../{row['json']}) · [TXT](../{row['txt']}) · "
                 f"[Maple]({row['maple'].removeprefix('catalogue/')})")
        if row["method"] == "interpolation and VW merging":
            links += " · [Original addition plans](../construction/six_pairs/README.md)"
        lines.append(f"| {fmt} | **{row['products']}** | "
                     f"{row['coefficient_class']} | {row['method']} | {links} |")
    return "\n".join(lines)


def views():
    with (HERE / "results.csv").open(encoding="utf-8", newline="") as src:
        rows = list(csv.DictReader(src))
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
    dims = ["## By smallest dimension", links]
    for i, entries in dimensions.items():
        dims.extend([f"### Dimension {i}", table(entries)])
    yield HERE / "README.md", "## By smallest dimension", None, "\n\n".join(dims)

    overview = ["| Construction family | Method |", "|---|---|"]
    groups = ["# Schemes by construction",
              "[Browse by dimension](README.md) · [CSV](results.csv) · [Archive](../archive/README.md) · "
              "[How the schemes are found](../README.md#how-the-schemes-are-found)",
              "Each format appears once. Products count ordered bilinear multiplications. "
              "See [coefficient classes](../README.md#coefficient-conventions) and [balancing](../construction/balanced/README.md).",
              " · ".join(f"[{t}](#{anchor(t)})" for t, *_ in FAMILIES)]
    for title, _, description, notes in FAMILIES:
        entries = families[title]
        if not entries:
            raise ValueError(f"Empty family {title}")
        overview.append(f"| [{title}](catalogue/by_method.md#{anchor(title)}) "
                        f"| {description} · [Notes]({notes}) |")
        groups.extend([f"## {title}", f"[Construction notes](../{notes})", table(entries)])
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
