"""Regression tests. Run with python3 -m unittest discover -s tests."""
from fractions import Fraction
from math import lcm
import csv
import hashlib
import gzip
import os
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import verify
from construction.comparisons import with_reference

# Explicit opt-in for the three full-catalogue passes. Unit tests for invalid
# inputs also exercise the pure Python verifier.
KERNEL = os.environ.get("FMM_TEST_KERNEL")


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "4x4x6_72.txt"
        self.rows = (verify.ROOT / "schemes" / self.path.name).read_text().splitlines()

    def reject(self, pattern):
        self.path.write_text("\n".join(self.rows) + "\n", encoding="ascii")
        with self.assertRaisesRegex(ValueError, pattern):
            verify.check(self.path, 4, 4, 6, 72)

    def test_change_one_sign(self):
        row = self.rows[0].split()
        i = next(i for i, t in enumerate(row) if t != "0")
        row[i] = str(-Fraction(row[i]))
        self.rows[0] = " ".join(row)
        self.reject("Brent residual")

    def test_truncated(self):
        self.rows.pop()
        self.reject("expected 72 terms")

    def test_extra_value(self):
        self.rows[0] += " 0"
        self.reject("expected 64 values")

    def test_invalid_coefficient(self):
        for invalid in ("0.1", "1/0", "nan", "1/03"):
            with self.subTest(token=invalid), self.assertRaises(ValueError):
                verify.coefficient(invalid)

    def test_all_bounds(self):
        for name in (verify.filename, verify.mmc_filename):
            for spec in verify.BOUNDS:
                m, k, n, _ = spec
                file = verify.ROOT / "schemes" / verify.selected_name(spec, name)
                self.assertEqual(verify.check(file, *spec, kernel=KERNEL), (m * k * n) ** 2, file)


class MMCTests(unittest.TestCase):
    def test_index_and_coefficients(self):
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        self.assertEqual(index["spec"], "matmulcatalog-index/1")
        self.assertEqual(index["layout"], "dense-rows")
        self.assertEqual(index["c_order"], "column-major")
        self.assertTrue(index["citation"] and index["licence"])
        specs = [(*s["format"], s["rank"]) for s in index["schemes"]]
        self.assertCountEqual(specs, verify.BOUNDS)
        self.assertCountEqual([*specs, *verify.HISTORY], [*verify.ORIGINAL, *verify.COMPRESSED])
        self.assertEqual(len(verify.BLOCKS), 434)
        current = {s[:3]: s[3] for s in specs}
        archived = {s[:3]: s[3] for s in verify.ARCHIVED}
        for dims in current.keys() & archived.keys():
            self.assertLess(current[dims], archived[dims])
        for old in verify.HISTORY:
            # A reinstated format can have intermediate ranks below its archive entry.
            if old[:3] in current:
                self.assertLess(current[old[:3]], old[3])
            else:
                self.assertLessEqual(archived[old[:3]], old[3])
        self.assertEqual(len(current), len(specs))
        with (verify.ROOT / "catalogue/results.csv").open() as src:
            classes = {r["json"]: r["coefficient_class"] for r in csv.DictReader(src)}
        self.assertEqual({e["path"]: e["class"] for e in index["schemes"]}, classes)
        for folder, ext, name in (("schemes", "*.json", verify.mmc_filename),
                                  ("schemes", "*.txt", verify.filename),
                                  ("catalogue/maple", "*.mpl", verify.maple_filename)):
            actual = {f.name for pattern in (ext, ext+".gz") for f in (verify.ROOT / folder).glob(pattern)}
            self.assertEqual(actual, {name(*s) for s in specs + list(verify.HISTORY)
                                      if s not in verify.PAIRED_BLOCKS and s not in verify.FRAMES
                                      and s not in verify.CYCLIC_WINDOWS and s not in verify.RECTANGULAR_WINDOWS
                                      and s not in verify.WINDOW_DERIVATIVES and s not in verify.WINDOW_CUTS
                                      and s not in verify.DIAGONAL_PRIMARY and s not in verify.CYCLIC_CUT_PRIMARY
                                      and s not in verify.INTEGER_LAYER_PRIMARY and s not in verify.LINEAR_GRAPHS
                                      and s not in verify.DUAL_BLOCKS and s not in verify.BOUNDARY_GEOMETRY
                                      and s not in verify.SECANTS and s not in verify.SUBSPACES
                                      and s not in verify.INTERSECTIONS
                                      and (s not in verify.ODD_WINDOWS or s in verify.WINDOW_REFINEMENTS)})
            intersections = {p.name for p in (verify.ROOT / folder / "intersections").glob(ext+".gz")}
            self.assertEqual(intersections, {name(*s) for s in verify.INTERSECTIONS})
            subspaces = {p.name for p in (verify.ROOT / folder / "subspaces").glob(ext+".gz")}
            self.assertEqual(subspaces, {name(*s) for s in verify.SUBSPACES})
            secants = {p.name for p in (verify.ROOT / folder / "secants").glob(ext+".gz")}
            self.assertEqual(secants, {name(*s) for s in verify.SECANTS})
            border = {p.name for p in (verify.ROOT / folder / "boundary_geometry").glob(ext+".gz")}
            self.assertEqual(border, {name(*s) for s in verify.BOUNDARY_GEOMETRY})
            dual = {p.name for p in (verify.ROOT / folder / "dual_blocks").glob(ext+".gz")}
            self.assertEqual(dual, {name(*s) for s in verify.DUAL_BLOCKS})
            graph_files = {f.name for f in (verify.ROOT / folder / "linear_graphs").glob(ext+".gz")}
            self.assertEqual(graph_files, {name(*s) for s in verify.LINEAR_GRAPHS})
            layers = {f.name for f in (verify.ROOT / folder / "integer_layers").glob(ext+".gz")}
            self.assertEqual(layers, {Path(verify.integer_layer_name(s, name)).name for s in verify.INTEGER_LAYERS})
            cyclic = {f.name for f in (verify.ROOT / folder / "cyclic_cuts").glob(ext+".gz")}
            self.assertEqual(cyclic, {Path(verify.cyclic_cut_name(s, name)).name for s in verify.CYCLIC_CUTS})
            diagonal = {f.name for f in (verify.ROOT / folder / "diagonal").glob(ext+".gz")}
            self.assertEqual(diagonal, {Path(verify.diagonal_name(s, name)).name for s in verify.DIAGONAL})
            cuts = {f.name for f in (verify.ROOT / folder / "window_cuts").glob(ext+".gz")}
            self.assertEqual(cuts, {name(*s) for s in verify.WINDOW_CUTS})
            odd = {f.name for f in (verify.ROOT / folder / "odd_windows").glob(ext+".gz")}
            self.assertEqual(odd, {name(*s) for s in verify.ODD_WINDOWS})
            derivatives = {f.name for f in (verify.ROOT / folder / "window_derivatives").glob(ext+".gz")}
            self.assertEqual(derivatives, {name(*s) for s in verify.WINDOW_DERIVATIVES})
            rectangular = {f.name for f in (verify.ROOT / folder / "rectangular_windows").glob(ext+".gz")}
            self.assertEqual(rectangular, {name(*s) for s in verify.RECTANGULAR_WINDOWS})
            windows = {f.name for f in (verify.ROOT / folder / "cyclic_windows").glob(ext+".gz")}
            self.assertEqual(windows, {name(*s) for s in verify.CYCLIC_WINDOWS})
            frames = {f.name for f in (verify.ROOT / folder / "frames").glob(ext+".gz")}
            self.assertEqual(frames, {name(*s) for s in verify.FRAMES})
            paired = {f.name for f in (verify.ROOT / folder / "paired_blocks").glob(ext+".gz")}
            self.assertEqual(paired, {name(*s) for s in verify.PAIRED_BLOCKS})
            variants = {f.name for f in (verify.ROOT / folder / "variants").glob(ext+".gz")}
            self.assertEqual(variants, {Path(verify.variant_name(s, name)).name
                                        for s in verify.VARIANT_SPECS})
            rebuilt = {f.name for f in (verify.ROOT / folder / "rebuilt").glob(ext+".gz")}
            self.assertEqual(rebuilt, {Path(verify.previous_name(s, name)).name
                                       for s in verify.REPLACED})
            reduced = {f.name for f in (verify.ROOT / folder / "reduced").glob(ext+".gz")}
            self.assertEqual(reduced, {Path(verify.before_balancing(s, name)).name
                                       for s in verify.REFINED})
            balanced = {f.name for f in (verify.ROOT / folder / "balanced").glob(ext+".gz")}
            self.assertEqual(balanced, {Path(verify.selected_name(s, name)).name
                                        for s in verify.BALANCED})
        for entry, spec in zip(index["schemes"], specs):
            m, k, n, rank = spec
            cls = "ZT" if spec in verify.TERNARY else "Z" if verify.DENOMINATORS[spec] == 1 else "Q"
            self.assertEqual(entry["class"], cls)
            if spec in verify.GROUPED or spec in verify.BLOCK_SUMS:
                sizes = entry["blocks_per_axis"]
                self.assertEqual(list(map(sum, sizes)), entry["format"])
                if "outer_scheme" in entry:
                    outer = ",".join(str(len(axis)) for axis in sizes)
                    self.assertEqual(entry["outer_scheme"], f"<{outer}>:75")
                self.assertTrue(entry["built_from"])
            self.assertRegex(entry["contribution"]["published"], r"^\d{4}-\d{2}-\d{2}$")
            self.assertRegex(entry["contribution"]["evidence"], r"/blob/[a-f0-9]{40}/schemes/")
            self.assertEqual(entry["path"], "schemes/" + verify.selected_name(spec, verify.mmc_filename))
            raw = (verify.ROOT / entry["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"])
            if entry["path"].endswith(".gz"):
                raw = gzip.decompress(raw)
                self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["json_sha256"])
            data = json.loads(raw)
            path = verify.ROOT / "schemes" / verify.selected_name(spec, verify.filename)
            rows = verify.read_ascii(path).splitlines()
            self.assertEqual(len(rows), rank)
            for r, line in enumerate(rows):
                u, v, w = (data[key][r] for key in ("u", "v", "w"))
                output = [w[j*m+i] for i in range(m) for j in range(n)]
                values = u + v + output
                if spec in verify.TERNARY:
                    self.assertTrue(all(x in (-1, 0, 1) for x in values))
                if entry["class"] == "Z":
                    self.assertTrue(all(type(x) is int for x in values))
                self.assertEqual(list(map(str, values)), line.split())

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "4x4x6_m72_Q.json"
        self.data = json.loads((verify.ROOT / "schemes" / self.path.name).read_bytes())

    def reject(self, pattern):
        self.path.write_text(json.dumps(self.data), encoding="ascii")
        with self.assertRaisesRegex(ValueError, pattern):
            verify.check(self.path, 4, 4, 6, 72)

    def test_row_major_output(self):
        self.data["w"] = [[r[4*j+i] for i in range(4) for j in range(6)]
                          for r in self.data["w"]]
        self.reject("Brent residual")

    def test_bad_rank(self):
        self.data["m"] = 71
        self.reject("dimensions or rank")

    def test_bad_row_length(self):
        self.data["v"][0].pop()
        self.reject("expected 24 entries")

    def test_duplicate_keys_and_modular_only(self):
        self.path.write_text('{"m":72,' + json.dumps(self.data)[1:])
        with self.assertRaisesRegex(ValueError, "duplicate key"):
            verify.check(self.path, 4, 4, 6, 72)
        self.data["z2"] = True
        self.reject("unexpected MMC")

    def test_nonexact_values(self):
        for x in (True, 1.0, None, "1/3"):
            with self.subTest(value=x):
                self.data["u"][0][0] = x
                self.reject("expected integer|common denominator")


class EncodingTests(unittest.TestCase):
    def test_coordinates(self):
        from collections import Counter

        root = verify.ROOT / "construction" / "coordinates"
        with (root / "results.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(Counter(r["kind"] for r in rows),
                         {"new format": 98, "lower count": 21, "same count": 74})
        self.assertEqual(sum(int(r["equations"]) for r in rows), 8574507366)
        counts = {}
        for r in rows:
            spec = (*map(int, r["format"].split("x")), int(r["products"]))
            counts[spec] = int(r["denominator_lcm"])
            self.assertEqual(spec in verify.REPLACED_COORDINATES, r["kind"] == "same count")
            if r["kind"] == "lower count":
                self.assertTrue(any(h[:3] == spec[:3] and h[3] > spec[3] for h in verify.HISTORY))
            for key, folder, name in (("txt", "schemes", verify.filename),
                                      ("json", "schemes", verify.mmc_filename),
                                      ("maple", "catalogue/maple", verify.maple_filename)):
                path = verify.variant_name(spec, name) if spec in verify.REPLACED_COORDINATES else name(*spec)
                self.assertEqual(r[key], folder + "/" + path)
                data = (verify.ROOT / r[key]).read_bytes()
                if key == "json":
                    self.assertEqual(hashlib.sha256(data).hexdigest(), r["sha256"])
                self.assertEqual(hashlib.sha256(gzip.decompress(data)).hexdigest(), r[key+"_sha256"])
        self.assertEqual(counts, verify.COORDINATES)
        earlier = set(counts) - set(verify.BOUNDS)
        self.assertEqual(len(earlier), 86)
        self.assertTrue(earlier <= set(verify.HISTORY))
        self.assertTrue({s[:3] for s in verify.GROUPED_234} <= {s[:3] for s in earlier})
        self.assertTrue({s[:3] for s in earlier} <= {s[:3] for s in (*verify.GROUPED_234, *verify.FAMILY_349, *verify.REBUILT, *verify.TWO_PERIODS, *verify.PAIR_REDUCTIONS, *verify.INTERPOLATION_PAIRS, *verify.BLOCK_REDUCTIONS, *verify.PAIRED_BLOCKS, *verify.FRAMES, *verify.CYCLIC_WINDOWS, *verify.RECTANGULAR_WINDOWS, *verify.WINDOW_DERIVATIVES, *verify.ARCHIVED)})
        with (root / "alternatives.csv").open() as stream:
            alternatives = list(csv.DictReader(stream))
        self.assertEqual(len(alternatives), 41)
        self.assertEqual({r["json"] for r in alternatives}, set(verify.ALTERNATIVES))
        for r in alternatives:
            path = verify.ROOT / r["json"]
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), r["sha256"])
        spec = (3, 9, 20, 396)
        for name, denominator in ((verify.mmc_filename(*spec), 2),
                                  (verify.selected_name(spec, verify.mmc_filename), 1)):
            self.assertEqual(lcm(*verify.parse(verify.ROOT / "schemes" / name, *spec)[1]), denominator)

    def test_release_paths(self):
        from contextlib import redirect_stdout
        from io import StringIO
        from unittest.mock import patch

        def collect(*flags):
            paths = set()

            def record(task):
                path, spec, _ = task
                self.assertTrue(path.is_file(), path)
                self.assertNotIn(path, paths)
                paths.add(path)
                return path, 0

            with patch("sys.argv", ["verify.py", *flags]), patch.object(verify, "check_file", record):
                with redirect_stdout(StringIO()):
                    self.assertEqual(verify.main(), 0)
            return paths

        with (verify.ROOT / "catalogue/results.csv").open() as src:
            rows = list(csv.DictReader(src))
        current = collect()
        self.assertEqual(current, {verify.ROOT / r[k] for r in rows for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--mmc"), {verify.ROOT / r["json"] for r in rows})
        prior = {verify.ROOT / folder / verify.before_balancing(spec, fn)
                 for spec in verify.BEFORE_PAIRED_BLOCKS
                 for folder, fn in (("schemes", verify.filename), ("schemes", verify.mmc_filename),
                                    ("catalogue/maple", verify.maple_filename))}
        paired = collect("--paired-blocks")
        self.assertEqual(paired - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/paired_blocks/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--paired-blocks-mmc"), {p for p in paired if ".json" in p.suffixes})
        frames = collect("--frames")
        self.assertEqual(frames - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/frames/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--frames-mmc"), {p for p in frames if ".json" in p.suffixes})
        windows = collect("--cyclic-windows")
        self.assertEqual(windows - collect("--history"), {verify.ROOT / r[k] for r in rows if "/cyclic_windows/" in r["json"]
                                   for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--cyclic-windows-mmc"), {p for p in windows if ".json" in p.suffixes})
        rectangular = collect("--rectangular-windows")
        self.assertEqual(rectangular - collect("--history"), {verify.ROOT / r[k] for r in rows if "/rectangular_windows/" in r["json"]
                                       for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--rectangular-windows-mmc"), {p for p in rectangular if ".json" in p.suffixes})
        derivatives = collect("--window-derivatives")
        self.assertEqual(derivatives - collect("--history"), {verify.ROOT / r[k] for r in rows if "/window_derivatives/" in r["json"]
                                       for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--window-derivatives-mmc"), {p for p in derivatives if ".json" in p.suffixes})
        intersections = collect("--intersections")
        self.assertEqual(intersections, {verify.ROOT / r[k] for r in rows if "/intersections/" in r["json"]
                                        for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--intersections-mmc"), {p for p in intersections if ".json" in p.suffixes})
        subspaces = collect("--subspaces")
        self.assertEqual(subspaces - collect("--history"), {verify.ROOT / r[k] for r in rows if "/subspaces/" in r["json"]
                                     for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--subspaces-mmc"), {p for p in subspaces if ".json" in p.suffixes})
        secants = collect("--secants")
        self.assertEqual(secants - collect("--history"), {verify.ROOT / r[k] for r in rows if "/secants/" in r["json"]
                                   for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--secants-mmc"), {p for p in secants if ".json" in p.suffixes})
        border = collect("--boundary-geometry")
        self.assertEqual(border - collect("--history"), {verify.ROOT / r[k] for r in rows if "/boundary_geometry/" in r["json"]
                                  for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--boundary-geometry-mmc"), {p for p in border if ".json" in p.suffixes})
        dual = collect("--dual-blocks")
        self.assertEqual(dual - collect("--history"), {verify.ROOT / r[k] for r in rows if "/dual_blocks/" in r["json"]
                                for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--dual-blocks-mmc"), {p for p in dual if ".json" in p.suffixes})
        layers = collect("--integer-layers")
        self.assertEqual(layers - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/integer_layers/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--integer-layers-mmc"), {p for p in layers if ".json" in p.suffixes})
        cyclic_cuts = collect("--cyclic-cuts")
        self.assertEqual(cyclic_cuts - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/cyclic_cuts/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--cyclic-cuts-mmc"), {p for p in cyclic_cuts if ".json" in p.suffixes})
        diagonal = collect("--diagonal")
        self.assertEqual(diagonal - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/diagonal/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--diagonal-mmc"), {p for p in diagonal if ".json" in p.suffixes})
        cuts = collect("--window-cuts")
        self.assertEqual(cuts - collect("--history"), {verify.ROOT / r[k] for r in rows if "/window_cuts/" in r["json"]
                                for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--window-cuts-mmc"), {p for p in cuts if ".json" in p.suffixes})
        odd = collect("--odd-windows")
        self.assertEqual(odd, {verify.ROOT / r[k] for r in rows if "/odd_windows/" in r["json"]
                               for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--odd-windows-mmc"), {p for p in odd if ".json" in p.suffixes})
        with (verify.ROOT / "catalogue/ring_variants.csv").open() as src:
            alternatives = {verify.ROOT / r[k] for r in csv.DictReader(src) for k in ("txt", "json", "maple")}
        self.assertEqual(collect("--ring-variants"), alternatives)
        self.assertTrue(alternatives <= collect("--history"))
        balanced = collect("--balanced")
        self.assertEqual(balanced - collect("--history"),
                         {verify.ROOT / r[k] for r in rows if "/balanced/" in r["json"]
                          for k in ("txt", "json", "maple")})
        self.assertEqual(collect("--balanced-mmc"), {p for p in balanced if ".json" in p.suffixes})
        self.assertTrue(prior - current <= collect("--history"))
        for flag, manifest in (("--block-reductions", "construction/block_reductions/results.csv"),
                               ("--archive", "archive/results.csv")):
            with (verify.ROOT / manifest).open() as src:
                batch = list(csv.DictReader(src))
            expected = {verify.ROOT / r[k] for r in batch for k in ("txt", "json", "maple")}
            self.assertEqual(collect(flag), expected)
            self.assertEqual(collect(flag + "-mmc"), {verify.ROOT / r["json"] for r in batch})
            if flag == "--archive":
                self.assertTrue(expected.isdisjoint(prior))
                self.assertTrue(expected <= collect("--history"))
            else:
                self.assertTrue(expected <= prior)
        pairs = collect("--six-pairs")
        self.assertEqual(len(pairs), 6)
        self.assertEqual(len(pairs & prior), 3)
        self.assertEqual(collect("--six-pairs-mmc"), {p for p in pairs if ".json" in p.suffixes})
        release = collect("--coordinates")
        self.assertEqual(len(release), 193 * 3)
        grouped = collect("--grouped-234")
        self.assertEqual(len(grouped), 33)
        self.assertEqual(len(grouped - prior), 9 * 3)
        self.assertTrue((grouped - prior) <= collect("--history"))
        family = collect("--family-349")
        self.assertEqual(len(family), 74 * 3)
        self.assertEqual(len(family - prior), 26 * 3)
        self.assertTrue((family - prior) <= collect("--history"))
        rebuilt = collect("--rebuilt")
        self.assertEqual(len(rebuilt), 215 * 3)
        self.assertEqual(len(rebuilt - prior), 27 * 3)
        self.assertTrue((rebuilt - prior) <= collect("--history"))
        cycles = collect("--two-periods")
        self.assertEqual(len(cycles), 51 * 3)
        self.assertEqual(len(cycles - prior), 3)
        self.assertTrue((cycles - prior) <= collect("--history"))
        for flag, size in (("--cyclic-families", 3), ("--pair-reductions", 64)):
            paths = collect(flag)
            self.assertEqual(len(paths), size * 3)
            self.assertTrue((paths - prior) <= collect("--history"))
            self.assertEqual(collect(flag + "-mmc"), {p for p in paths if ".json" in p.suffixes})
        aligned = collect("--interpolation-pairs")
        prior_pairs = set(verify.INTERPOLATION_PAIRS).intersection(verify.BEFORE_PAIRED_BLOCKS)
        self.assertEqual(len(aligned & prior), 3 * len(prior_pairs))
        self.assertEqual(aligned - prior - collect("--history"),
                         {verify.ROOT / path for path in verify.EXTRA_FILES if "/denominator24/" in path})
        self.assertEqual(collect("--interpolation-pairs-mmc"), {p for p in aligned if ".json" in p.suffixes})
        self.assertEqual(collect("--two-periods-mmc"), {p for p in cycles if ".json" in p.suffixes})
        self.assertEqual(collect("--family-312"), {verify.ROOT / p for p in verify.FAMILY_312})
        self.assertEqual(collect("--rebuilt-mmc"), {p for p in rebuilt if ".json" in p.suffixes})
        self.assertEqual(collect("--family-349-mmc"), {p for p in family if ".json" in p.suffixes})
        self.assertEqual(collect("--grouped-234-mmc"), {p for p in grouped if ".json" in p.suffixes})
        self.assertEqual(collect("--grouped-234-extras"), {verify.ROOT / p for p in verify.GROUPED_234_EXTRAS})
        self.assertEqual(len(release - prior), 57 * 3)
        self.assertTrue((release - prior) <= collect("--history"))
        self.assertEqual(collect("--coordinates-mmc"), {p for p in release if ".json" in p.suffixes})
        history = collect("--history")
        groups = (verify.HISTORY, verify.VARIANT_SPECS, verify.REPLACED_QUOTIENTS, verify.REPLACED,
                  verify.REFINED, verify.BALANCED, verify.WINDOW_REFINEMENTS,
                  verify.DIAGONAL_OTHER, verify.DIAGONAL_REFINEMENTS, verify.CYCLIC_CUT_OTHER,
                  verify.INTEGER_LAYER_OTHER)
        self.assertEqual(len(history), sum(map(len, groups)) * 3)
        self.assertFalse(history & current)
        self.assertEqual(collect("--alternatives"), {verify.ROOT / r for r in verify.ALTERNATIVES})

    def assert_release_sources(self, released, current):
        """Check release identity through the recorded source of a balanced entry."""
        with (verify.ROOT / "construction/balanced/results.csv").open() as stream:
            sources = {r["json"]: r for r in csv.DictReader(stream)}
        self.assertEqual(len(released), len(current))
        for before, after in zip(released, current, strict=True):
            if after["path"] not in sources:
                self.assertEqual(before, after)
                continue
            row = sources[after["path"]]
            for key in ("format", "rank", "class"):
                self.assertEqual(before[key], after[key])
            self.assertEqual((before["path"], before["sha256"]), (row["source"], row["source_sha256"]))
            self.assertEqual((after["sha256"], after["json_sha256"]), (row["sha256"], row["json_sha256"]))

    def test_intersections(self):
        self.check_release("intersections", verify.INTERSECTIONS)
        before = {s[:3]: s for s in verify.BEFORE_INTERSECTIONS}
        with (verify.ROOT / "construction/intersections/earlier.csv").open() as stream:
            earlier = {(*map(int, r["format"].split("x")), int(r["products"])) for r in csv.DictReader(stream)}
        self.assertEqual(earlier, {before[s[:3]] for s in verify.INTERSECTIONS if s[:3] in before})
        for spec in verify.INTERSECTIONS:
            if old := before.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
                if (verify.DENOMINATORS[old] == 1) != (verify.DENOMINATORS[spec] == 1):
                    self.assertIn(old, verify.RING_VARIANTS)

    def test_subspaces(self):
        self.check_release("subspaces", verify.SUBSPACES)
        before = {s[:3]: s for s in verify.BEFORE_SUBSPACES}
        for spec in verify.SUBSPACES:
            if old := before.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
                if (verify.DENOMINATORS[old] == 1) != (verify.DENOMINATORS[spec] == 1):
                    self.assertIn(old, verify.RING_VARIANTS)

    def test_secants(self):
        self.check_release("secants", verify.SECANTS)
        earlier = {s[:3]: s for s in verify.BEFORE_SECANTS}
        with (verify.ROOT / "construction/secants/reductions.csv").open() as f:
            costs = {tuple(map(int, r["format"].split("x"))): r for r in csv.DictReader(f)}
        for spec in verify.SECANTS:
            r = costs[spec[:3]]
            n, h, r0, r1, d, e = (int(r[k]) for k in ("n", "h", "r0", "r1", "D", "e"))
            raw = (n - h) * r0 + h * r1
            self.assertEqual(raw, int(r["before_expansion"]))
            self.assertEqual(raw - d * e, int(r["bound_by_pairs"]))
            self.assertLessEqual(spec[3], raw - d * e)
            self.assertEqual(spec[3], raw - int(r["pair_pivots"]) - int(r["vanished"]))
            if old := earlier.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)

    def test_boundary_geometry(self):
        self.check_release("boundary_geometry", verify.BOUNDARY_GEOMETRY)
        earlier = {s[:3]: s for s in verify.BEFORE_BOUNDARY_GEOMETRY}
        current = {s[:3]: s for s in verify.BOUNDS}
        with (verify.ROOT / "construction/boundary_geometry/reductions.csv").open() as f:
            costs = {tuple(map(int, r["format"].split("x"))): r for r in csv.DictReader(f)}
        for spec in verify.BOUNDARY_GEOMETRY:
            r = costs[spec[:3]]
            self.assertEqual(spec[3], int(r["before_expansion"]) - int(r["pair_pivots"]) - int(r["vanished"]))
            if old := earlier.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
                if verify.DENOMINATORS[old] == 1 and verify.DENOMINATORS[spec] > 1:
                    active = current[spec[:3]]
                    if verify.DENOMINATORS[active] == 1:
                        self.assertLess(active[3], spec[3])
                        self.assertIn(spec, verify.HISTORY)
                        self.assertIn(spec, verify.RING_VARIANTS)
                    else:
                        self.assertIn(old, verify.RING_VARIANTS)

    def test_dual_blocks(self):
        self.check_release("dual_blocks", verify.DUAL_BLOCKS)
        earlier = {s[:3]: s for s in verify.BEFORE_DUAL_BLOCKS}
        current = {s[:3]: s for s in verify.BOUNDS}
        for spec in verify.DUAL_BLOCKS:
            if old := earlier.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
                if verify.DENOMINATORS[old] == 1:
                    active = current[spec[:3]]
                    if verify.DENOMINATORS[active] == 1:
                        self.assertLess(active[3], old[3])
                        self.assertIn(spec, verify.RING_VARIANTS)
                    else:
                        self.assertIn(old, verify.RING_VARIANTS)
        with (verify.ROOT / "construction/dual_blocks/alternatives.csv").open() as f:
            for row in csv.DictReader(f):
                spec = (*map(int, row["format"].split("x")), int(row["products"]))
                self.assertIn(spec, verify.HISTORY)
                self.assertEqual(int(row["denominator_lcm"]), verify.DENOMINATORS[spec])

    def test_linear_graphs(self):
        self.check_release("linear_graphs", verify.LINEAR_GRAPHS)

    def test_integer_layers(self):
        self.check_release("integer_layers", verify.INTEGER_LAYERS)
        earlier = {s[:3]: s for s in verify.BEFORE_INTEGER_LAYERS}
        selected = {s[:3]: s for s in verify.BOUNDS}
        for spec in verify.INTEGER_LAYER_PRIMARY:
            current = selected[spec[:3]]
            if (current in verify.DUAL_BLOCKS or current in verify.BOUNDARY_GEOMETRY
                    or current in verify.SECANTS or current in verify.SUBSPACES or current in verify.INTERSECTIONS):
                self.assertIn(spec, verify.HISTORY)
                self.assertLess(current[3], spec[3])
            else:
                self.assertEqual(current, spec)
            if old := earlier.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
        for spec in verify.INTEGER_LAYER_OTHER:
            main = selected[spec[:3]]
            self.assertGreater(verify.DENOMINATORS[main], 1)
            self.assertLess(main[3], spec[3])
            self.assertIn(spec, verify.RING_VARIANTS)
            self.assertEqual(verify.ring_coefficients(spec)[0], 1)
        # A previous fractional file shares this count with the new integer one.
        spec = (3, 21, 29, 1304)
        self.assertEqual(verify.DENOMINATORS[spec], 8)
        self.assertIn(spec, verify.HISTORY)
        path = verify.ROOT / "schemes" / verify.ring_name(spec, verify.mmc_filename)
        self.assertEqual(lcm(*verify.parse(path, *spec)[1]), 1)
        with (verify.ROOT / "construction/integer_layers/recipes.csv").open() as f:
            for row in csv.DictReader(f):
                self.assertEqual(int(row["initial"]), int(row["start"]) - int(row["zero_before"]))
                self.assertEqual(int(row["pair_saving"]), int(row["pivots"]) + int(row["zero_after"]))
                self.assertEqual(int(row["products"]), int(row["initial"]) - int(row["pair_saving"]))

    def test_cyclic_cuts(self):
        self.check_release("cyclic_cuts", verify.CYCLIC_CUTS)
        earlier = {s[:3]: s for s in verify.BEFORE_CYCLIC_CUTS}
        selected = {s[:3]: s for s in verify.BOUNDS}
        for spec in verify.CYCLIC_CUT_PRIMARY:
            current = selected[spec[:3]]
            if (current in verify.DUAL_BLOCKS or current in verify.BOUNDARY_GEOMETRY
                    or current in verify.SECANTS or current in verify.SUBSPACES or current in verify.INTERSECTIONS):
                self.assertIn(spec, verify.HISTORY)
                self.assertLess(current[3], spec[3])
            else:
                self.assertEqual(current, spec)
            if old := earlier.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
        for spec in verify.CYCLIC_CUT_OTHER:
            main = selected[spec[:3]]
            self.assertGreater(verify.DENOMINATORS[main], 1)
            self.assertLess(main[3], spec[3])
            self.assertIn(spec, verify.RING_VARIANTS)
            self.assertEqual(verify.ring_coefficients(spec)[0], 1)
        # One rank has a historical fractional scheme and a new integer one.
        spec = (5, 13, 25, 1073)
        for name, den in ((verify.selected_name, 2), (verify.ring_name, 1)):
            path = verify.ROOT / "schemes" / name(spec, verify.mmc_filename)
            self.assertEqual(lcm(*verify.parse(path, *spec)[1]), den)

    def test_diagonal(self):
        self.check_release("diagonal", verify.DIAGONAL)
        previous = {s[:3]: s for s in verify.BEFORE_DIAGONAL}
        main = {s[:3]: s for s in verify.BEFORE_CYCLIC_CUTS}
        current = {s[:3]: s for s in verify.BOUNDS}
        alternatives = {s[:3]: s for s in verify.RING_VARIANTS}
        for spec in verify.DIAGONAL:
            dims = spec[:3]
            if dims in previous:
                self.assertLessEqual(main[dims][3], previous[dims][3])
            if spec in verify.DIAGONAL_OTHER:
                self.assertEqual(main[dims], previous[dims])
                best = current[dims]
                if verify.DENOMINATORS[best] != 1:
                    best = alternatives[dims]
                    self.assertEqual(verify.ring_coefficients(best)[0], 1)
                self.assertLessEqual(best[3], spec[3])
            if spec in verify.DIAGONAL_REFINEMENTS:
                old_path = verify.ROOT / "schemes" / verify.ring_name(spec, verify.mmc_filename)
                new_path = verify.ROOT / "schemes" / verify.selected_name(spec, verify.mmc_filename)
                self.assertEqual(lcm(*verify.parse(old_path, *spec)[1]), verify.DIAGONAL_REFINEMENTS[spec])
                self.assertEqual(lcm(*verify.parse(new_path, *spec)[1]), 1)
        self.assertEqual((main[3, 10, 22][3], alternatives[3, 10, 22][3]), (462, 480))
        self.assertEqual(verify.DIAGONAL_FILES[4, 7, 13, 265], (1, "ZT"))

    def test_window_cuts(self):
        from construction.window_cuts import cross

        self.check_release("window_cuts", verify.WINDOW_CUTS)
        prior = {s[:3]: s for s in verify.BEFORE_WINDOW_CUTS}
        for spec in verify.WINDOW_CUTS:
            if old := prior.get(spec[:3]):
                self.assertLess(spec[3], old[3])
                self.assertIn(old, verify.HISTORY)
        self.assertEqual(cross.bound(5, 10, 11, {0}, {0}), 672)
        self.assertEqual(verify.WINDOW_CUTS[7, 11, 21, 1047], 210)
        self.assertEqual(verify.DENOMINATORS[7, 11, 21, 1048], 6)
        with (verify.ROOT / "construction/window_cuts/alternatives.csv").open() as f:
            alternate, = csv.DictReader(f)
        self.assertEqual((alternate["format"], alternate["products"]), ("7x11x21", "1048"))
        for name in ("README.md", "by_method.md"):
            lines = (verify.ROOT / "catalogue" / name).read_text().splitlines()
            row, = (line for line in lines if line.startswith("| ⟨7,11,21⟩"))
            for key in ("json", "txt", "maple"):
                self.assertIn(alternate[key].removeprefix("catalogue/"), row)
            self.assertIn("(D=420)", row)
            self.assertIn("(D=210)", row)
            self.assertIn("(D=6)", row)

    def test_odd_windows(self):
        from construction.odd_windows import rebuild

        self.check_release("odd_windows", verify.ODD_WINDOWS)
        prior = {s[:3]: s for s in verify.BEFORE_ODD_WINDOWS}
        for spec, d in verify.ODD_WINDOWS.items():
            previous = prior[spec[:3]]
            if spec == previous:
                self.assertLess(d, verify.WINDOW_REFINEMENTS[spec])
            else:
                self.assertLess(spec[3], previous[3])
                self.assertIn(previous, verify.HISTORY)
        for spec in verify.WINDOW_REFINEMENTS:
            key = "x".join(map(str, spec[:3]))
            current = verify.ROOT / "schemes" / verify.selected_name(spec, verify.mmc_filename)
            earlier = verify.ROOT / "schemes" / verify.before_odd_windows(spec, verify.mmc_filename)
            self.assertEqual(rebuild.reconstruct(key), gzip.decompress(current.read_bytes()))
            self.assertEqual(lcm(*verify.parse(current, *spec)[1]), verify.ODD_WINDOWS[spec])
            self.assertEqual(lcm(*verify.parse(earlier, *spec)[1]), verify.WINDOW_REFINEMENTS[spec])

    def test_window_derivatives(self):
        from construction.window_derivatives import rebuild

        self.check_release("window_derivatives", verify.WINDOW_DERIVATIVES)
        prior = {s[:3]: s[3] for s in verify.BEFORE_WINDOW_DERIVATIVES}
        for a, b, c, products in verify.WINDOW_DERIVATIVES:
            if (a, b, c) in prior:
                self.assertLess(products, prior[a, b, c])
                self.assertIn((a, b, c, prior[a, b, c]), verify.HISTORY)
        self.assertEqual(rebuild.INPUTS["22x22x23"]["products"], "5415")
        for spec in ((22, 22, 29, 7189), (22, 28, 29, 9481), (22, 29, 31, 10488)):
            self.assertIn(spec, verify.WINDOW_DERIVATIVES)
        for key in ("4x7x15", "13x14x28", "7x11x22"):
            self.assertEqual(rebuild.reconstruct(key), rebuild.read(verify.ROOT / rebuild.RESULTS[key]["json"]))

    def test_rectangular_windows(self):
        from construction.rectangular_windows import family

        self.check_release("rectangular_windows", verify.RECTANGULAR_WINDOWS)
        for d, start, step, cost, odd in [(5, 12, 12, 34, 23), (6, 14, 12, 47, 33),
                                           (8, 18, 18, 79, 56)]:
            for n in range(start, start + 3 * step):
                unit, q, last, total = family.layout(d, n)
                self.assertEqual(unit * q + last, n)
                blocks = [int(family.INDEX[f"{d}x{d}x{x}"]["products"]) for x in (unit, last)]
                self.assertEqual(total, q * blocks[0] + blocks[1])
                expected = cost * (n // 2) + odd * (n % 2)
                if d == 6:
                    expected -= 2 * ((n - 14) // 12)
                    if n % 12 == 0:
                        expected = 280 * (n // 12)
                self.assertEqual(total, expected)
        for width, count in [(28, 656), (30, 703), (31, 736), (32, 750)]:
            self.assertIn((6, 6, width, count), verify.RECTANGULAR_WINDOWS)

    def test_cyclic_windows(self):
        self.check_release("cyclic_windows", verify.CYCLIC_WINDOWS)
        for n in range(16, 33):
            self.assertIn((7, 7, n, 31*n + 11*(n % 2)), (*verify.BOUNDS, *verify.HISTORY))

    def test_frames(self):
        self.check_release("frames", verify.FRAMES)

    def check_release(self, name, expected):
        root = verify.ROOT
        release = root / "construction" / name
        index = json.loads((root / "matmulcatalog-index.json").read_bytes())["schemes"]
        part = json.loads((release / "matmulcatalog-index.json").read_bytes())["schemes"]
        selected = set(verify.BOUNDS)
        if name != "odd_windows":
            selected.difference_update(verify.WINDOW_REFINEMENTS)
        if name != "diagonal":
            selected.difference_update(verify.DIAGONAL_REFINEMENTS)
        selected.intersection_update(expected)
        self.assertEqual([e for e in part if (*e["format"], e["rank"]) in selected],
                         [e for e in index if (*e["format"], e["rank"]) in selected])
        with (release / "results.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([(*e["format"], e["rank"]) for e in part], list(expected))
        for row, entry in zip(rows, part, strict=True):
            spec = (*entry["format"], entry["rank"])
            self.assertEqual(int(row["denominator_lcm"]), expected[spec])
            self.assertEqual(row["json"], entry["path"])
            self.assertEqual(row["sha256"], entry["sha256"])
            self.assertEqual(row["json_sha256"], entry["json_sha256"])

    def test_paired_blocks(self):
        root = verify.ROOT
        release = root / "construction" / "paired_blocks"
        index = json.loads((root / "matmulcatalog-index.json").read_bytes())["schemes"]
        part = json.loads((release / "matmulcatalog-index.json").read_bytes())["schemes"]
        selected = set(verify.BOUNDS).intersection(verify.PAIRED_BLOCKS) - verify.DIAGONAL_REFINEMENTS.keys()
        self.assertEqual([e for e in part if (*e["format"], e["rank"]) in selected],
                         [e for e in index if (*e["format"], e["rank"]) in selected])
        with (release / "results.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([(*map(int, r["format"].split("x")), int(r["products"])) for r in rows],
                         list(verify.PAIRED_BLOCKS))
        old = {s[:3]: s[3] for s in verify.BEFORE_PAIRED_BLOCKS}
        for entry, row in zip(part, rows, strict=True):
            spec = (*entry["format"], entry["rank"])
            self.assertEqual((row["json"], row["sha256"]), (entry["path"], entry["sha256"]))
            self.assertEqual(int(row["denominator_lcm"]), verify.PAIRED_BLOCKS[spec])
            if spec[:3] in old:
                self.assertLess(spec[3], old[spec[:3]])
                self.assertIn((*spec[:3], old[spec[:3]]), verify.HISTORY)

    def test_balanced(self):
        from construction.balanced import rebuild
        root = verify.ROOT
        index = json.loads((root / "matmulcatalog-index.json").read_bytes())["schemes"]
        release = root / "construction/balanced"
        part = json.loads((release / "matmulcatalog-index.json").read_bytes())["schemes"]
        selected = set(verify.BOUNDS) - verify.WINDOW_REFINEMENTS.keys()
        selected.intersection_update(verify.BALANCED)
        self.assertEqual([e for e in part if (*e["format"], e["rank"]) in selected],
                         [e for e in index if (*e["format"], e["rank"]) in selected])
        with (release / "results.csv").open() as f:
            rows = list(csv.DictReader(f))
        ops = json.loads(gzip.decompress((release / "operations.json.gz").read_bytes()))
        self.assertEqual([r["format"] for r in rows], list(ops))
        self.assertEqual(len(rows), len(verify.BALANCED))
        for row, entry in zip(rows, part, strict=True):
            key = row["format"]
            spec = (*entry["format"], entry["rank"])
            self.assertEqual(key, "x".join(map(str, entry["format"])))
            self.assertEqual(int(row["D_after"]), verify.BALANCED[spec])
            self.assertEqual(int(row["D_before"]), verify.BEFORE_BALANCING[spec])
            self.assertEqual(int(row["D_before"]) % int(row["D_after"]), 0)
            changes = [Fraction(row[m+"_before"]) - Fraction(row[m+"_after"])
                       for m in ("D", "H", "NNZ", "S", "NU", "FR")]
            self.assertGreaterEqual(min(changes), 0)
            self.assertGreater(max(changes), 0)
            self.assertEqual(row["json"], entry["path"])
            self.assertEqual(row["sha256"], entry["sha256"])
            self.assertEqual(row["json_sha256"], entry["json_sha256"])
            self.assertEqual(row["source"], "schemes/" + verify.before_balancing(spec, verify.mmc_filename))
            if key in {"3x4x9", "8x8x11", "3x10x23", "7x8x11"}:
                self.assertEqual(rebuild.rebuild(row, ops[key]), gzip.decompress((root / row["json"]).read_bytes()))

    def test_block_reductions_and_archive(self):
        root = verify.ROOT
        release = root / "construction/block_reductions"
        index = json.loads((root / "matmulcatalog-index.json").read_bytes())["schemes"]
        part = json.loads((release / "matmulcatalog-index.json").read_bytes())["schemes"]
        self.assert_release_sources([e for e in part if (*e["format"], e["rank"]) in verify.BOUNDS],
                                    [e for e in index if (*e["format"], e["rank"]) in verify.BLOCK_REDUCTIONS])
        archive = json.loads((root / "archive/entries.json").read_bytes())["schemes"]
        self.assertEqual([(*e["format"], e["rank"]) for e in archive], list(verify.ARCHIVED))
        self.assertTrue({e["path"] for e in archive}.isdisjoint(e["path"] for e in index))
        active = {tuple(e["format"]): e["rank"] for e in index}
        for e in archive:
            dims = tuple(e["format"])
            if dims in active:
                self.assertLess(active[dims], e["rank"])
        for folder, entries in [(release, part), (root / "archive", archive)]:
            with (folder / "results.csv").open() as src:
                for r, entry in zip(csv.DictReader(src), entries, strict=True):
                    self.assertEqual((r["json"], r["sha256"]), (entry["path"], entry["sha256"]))
                    self.assertEqual(hashlib.sha256((root / r["json"]).read_bytes()).hexdigest(), r["sha256"])
                    spec = (*entry["format"], entry["rank"])
                    self.assertEqual(int(r["denominator_lcm"]), verify.BEFORE_BALANCING[spec])

    def test_interpolation_pairs(self):
        from construction.interpolation_pairs.rule import verify_rule

        self.assertEqual(verify_rule(), 1412)
        root = verify.ROOT / "construction/interpolation_pairs"
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((root / "matmulcatalog-index.json").read_bytes())["schemes"]
        with (root / "results.csv").open() as src:
            rows = list(csv.DictReader(src))
        self.assertEqual({(*map(int, row["format"].split("x")), int(row["products"])):
                          int(row["denominator_lcm"]) for row in rows}, verify.INTERPOLATION_PAIRS)
        self.assert_release_sources([e for e in part if "/denominator24/" not in e["path"]
                          and (*e["format"], e["rank"]) in verify.BOUNDS],
                         [e for e in index["schemes"] if (*e["format"], e["rank"]) in verify.INTERPOLATION_PAIRS])
        with (root / "alternatives.csv").open() as src:
            rows.extend(csv.DictReader(src))
        for row, entry in zip(rows, part, strict=True):
            self.assertEqual((row["json"], row["sha256"]), (entry["path"], entry["sha256"]))
            self.assertEqual(int(row["before"]) - int(row["removed"]), entry["rank"])

    def test_pair_reductions(self):
        from construction.pair_reductions import rebuild

        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((rebuild.HERE / "matmulcatalog-index.json").read_bytes())
        active = [e for e in part["schemes"] if (*e["format"], e["rank"]) in verify.BOUNDS]
        self.assert_release_sources(active, [e for e in index["schemes"]
                                  if (*e["format"], e["rank"]) in verify.PAIR_REDUCTIONS])
        rows = rebuild.RESULTS
        self.assertEqual(sum(int(r["equations"]) for r in rows.values()), 7002256326)
        for entry in part["schemes"]:
            name = "x".join(map(str, entry["format"]))
            row = rows[name]
            spec = (*entry["format"], entry["rank"])
            self.assertEqual(int(row["denominator_lcm"]), verify.PAIR_REDUCTIONS[spec])
            self.assertEqual((row["json"], row["sha256"]), (entry["path"], entry["sha256"]))
        self.assertEqual(rebuild.rebuild("3x9x20"), ("3x9x20", 394))

    def test_cyclic_families(self):
        from construction.cyclic_families import family

        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((family.HERE / "matmulcatalog-index.json").read_bytes())
        active = [e for e in part["schemes"] if (*e["format"], e["rank"]) in verify.BOUNDS]
        self.assert_release_sources(active, [e for e in index["schemes"]
                                  if (*e["format"], e["rank"]) in verify.CYCLIC_FAMILIES])
        for a, b, n, m in verify.CYCLIC_FAMILIES:
            self.assertEqual(family.plan(f"{a}x{b}-ZT", n)[5], m)

    def test_two_periods(self):
        from collections import Counter
        from construction.two_periods import family

        root = verify.ROOT / "construction" / "two_periods"
        with (root / "results.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual({(*map(int, r["format"].split("x")), int(r["products"])):
                          int(r["denominator_lcm"]) for r in rows}, verify.TWO_PERIODS)
        self.assertEqual(Counter(r["method"] for r in rows),
                         {"two periods": 5, "two-period cut": 18, "paired cut": 3, "two-period sum": 25})
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((root / "matmulcatalog-index.json").read_bytes())
        active = [e for e in part["schemes"] if (*e["format"], e["rank"]) in verify.BOUNDS]
        self.assertEqual(len(active), 5)
        self.assert_release_sources(active, [e for e in index["schemes"]
                                  if (*e["format"], e["rank"]) in verify.TWO_PERIODS])
        self.assertEqual(verify.check_family_312_bound(), 42)
        with (root / "family/residues.csv").open() as stream:
            for j, r in enumerate(csv.DictReader(stream)):
                cost, periods, blocks = family.plan(104 + j)
                self.assertEqual((periods, sum(blocks), cost), (1, j, 2600 + int(r["products"])))
                self.assertEqual(cost - 25 * (104 + j), int(r["overhead"]))
        self.assertEqual(j, 103)

    def test_rebuilt(self):
        from collections import Counter
        from construction.replacements import rebuild

        root = verify.ROOT / "construction" / "replacements"
        with (root / "results.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual({(*map(int, r["format"].split("x")), int(r["products"])):
                          int(r["denominator_lcm"]) for r in rows}, verify.REBUILT)
        self.assertEqual(Counter(r["status"] for r in rows),
                         {"lower_count": 9, "lower_lcm": 80, "sparser": 126})
        self.assertEqual(sum(int(r["blocks"]) for r in rows), 380)
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((root / "matmulcatalog-index.json").read_bytes())
        selected = set(verify.BOUNDS) - set(verify.REFINED)
        active = [e for e in part["schemes"] if (*e["format"], e["rank"]) in selected]
        self.assert_release_sources(active, [e for e in index["schemes"]
                                  if (*e["format"], e["rank"]) in verify.REBUILT.keys() & selected])
        with (root / "independence.csv").open() as stream:
            ranks = list(csv.DictReader(stream))
        for r, entry, cert in zip(rows, part["schemes"], ranks, strict=True):
            self.assertEqual(entry["path"], r["json"])
            self.assertEqual(entry["sha256"], r["sha256"])
            self.assertEqual((cert["format"], cert["sha256"]), (r["format"], r["sha256"]))
            self.assertEqual([cert[k] for k in ("UV", "VW", "WU")], [r["products"]] * 3)
            if r["role"] == "base":
                raw = rebuild.encode(rebuild.initial(r["format"]))
                self.assertEqual(hashlib.sha256(raw).hexdigest(), r["json_sha256"])

    def test_family_349(self):
        from collections import Counter

        root = verify.ROOT / "construction" / "family_349"
        with (root / "results.csv").open() as f:
            rows = list(csv.DictReader(f))
        specs = {(*map(int, r["format"].split("x")), int(r["products"])): int(r["denominator_lcm"])
                 for r in rows}
        self.assertEqual(specs, verify.FAMILY_349)
        self.assertEqual(len(specs.keys() - set(verify.BOUNDS)), 26)
        self.assertTrue(specs.keys() <= set(verify.BOUNDS + verify.HISTORY))
        self.assertEqual(Counter(r["status"] for r in rows),
                         {"lower_count": 16, "extra": 1, "lower_lcm": 38, "sparser": 19})
        self.assertEqual(sum(int(r["equations"]) for r in rows), 3314363850)
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((root / "matmulcatalog-index.json").read_bytes())
        grouped = json.loads((root.parent / "grouped_234/matmulcatalog-index.json").read_bytes())
        for data in (index, part, grouped):
            self.assertEqual(data["licence"], "CC-BY-4.0")
        selected = set(verify.BOUNDS) - set(verify.REPLACED) - set(verify.REFINED)
        active = [e for e in part["schemes"] if (*e["format"], e["rank"]) in selected]
        self.assertEqual(len(active), 36)
        self.assert_release_sources(active, [e for e in index["schemes"]
                                  if (*e["format"], e["rank"]) in specs.keys() & selected])
        with (root / "independence.csv").open() as f:
            ranks = {r["format"]: r for r in csv.DictReader(f)}
        self.assertEqual(set(ranks), set(json.loads((root / "recipes.json").read_bytes())))
        for r, entry in zip(rows, part["schemes"], strict=True):
            self.assertEqual(entry["path"], r["json"])
            self.assertEqual(entry["sha256"], r["sha256"])
            cert = ranks[r["format"]]
            self.assertEqual(cert["sha256"], r["sha256"])
            self.assertEqual([cert[k] for k in ("UV", "VW", "WU")], [r["products"]] * 3)
            for key in ("txt", "json", "maple"):
                data = (verify.ROOT / r[key]).read_bytes()
                if key == "json":
                    self.assertEqual(hashlib.sha256(data).hexdigest(), r["sha256"])
                self.assertEqual(hashlib.sha256(gzip.decompress(data)).hexdigest(), r[key+"_sha256"])
        spec = (3, 4, 9, 80)
        for file, scale, nnz in [(verify.selected_name(spec, verify.mmc_filename), 6, 1225),
                                 (verify.before_balancing(spec, verify.mmc_filename), 6, 1226),
                                 (verify.mmc_filename(*spec), 468720, 3159)]:
            path = verify.ROOT / "schemes" / file
            self.assertEqual(lcm(*verify.parse(path, *spec)[1]), scale)
            terms = verify.mmc_rows(path, *spec)
            self.assertEqual(sum(bool(x) for t in terms for v in t for x in v), nnz)

    def test_grouped_234(self):
        root = verify.ROOT / "construction" / "grouped_234"
        with (root / "results.csv").open() as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 11)
        self.assertEqual(sum(int(r["equations"]) for r in rows), 2098922985)
        specs = {(*map(int, r["format"].split("x")), int(r["products"])): int(r["denominator_lcm"])
                 for r in rows}
        self.assertEqual(specs, verify.GROUPED_234)
        self.assertEqual(len(specs.keys() - set(verify.BOUNDS)), 9)
        self.assertTrue(specs.keys() <= set(verify.BOUNDS + verify.HISTORY))
        old = {s[:3]: s[3] for s in verify.COORDINATES}
        self.assertEqual(sum(old[s[:3]] - s[3] for s in specs), 521)
        self.assertTrue(all(old[s[:3]] > s[3] and d == 4 for s, d in specs.items()))
        index = json.loads((verify.ROOT / "matmulcatalog-index.json").read_bytes())
        part = json.loads((root / "matmulcatalog-index.json").read_bytes())
        active = [s for s in part["schemes"] if (*s["format"], s["rank"]) in verify.BOUNDS]
        self.assert_release_sources(active, [s for s in index["schemes"] if (*s["format"], s["rank"]) in specs])
        self.assertEqual([s["path"] for s in part["schemes"]], [r["json"] for r in rows])
        for r in rows:
            for field in ("json", "txt", "maple"):
                raw = (verify.ROOT / r[field]).read_bytes()
                if field == "json":
                    self.assertEqual(hashlib.sha256(raw).hexdigest(), r["sha256"])
                self.assertEqual(hashlib.sha256(gzip.decompress(raw)).hexdigest(), r[field + "_sha256"])
        with (root / "inner.csv").open() as stream:
            inner = list(csv.DictReader(stream))
        with (root / "alternatives.csv").open() as stream:
            alternatives = list(csv.DictReader(stream))
        self.assertEqual(len(inner), 24)
        self.assertCountEqual([int(a["products"]) for a in alternatives], [7352, 7348, 7340])
        extra = {r[k] for r in inner + alternatives for k in ("json", "txt", "maple") if k in r}
        self.assertEqual(extra, set(verify.GROUPED_234_EXTRAS))
        for r in inner + alternatives:
            self.assertEqual(hashlib.sha256((verify.ROOT / r["json"]).read_bytes()).hexdigest(), r["sha256"])

    def test_grid_variants(self):
        directory = verify.ROOT / "construction" / "grid_variants"
        with (directory / "results.csv").open(encoding="utf-8") as src:
            results = list(csv.DictReader(src))
        with (directory / "inputs.csv").open(encoding="utf-8") as src:
            inputs = list(csv.DictReader(src))
        self.assertEqual(len(inputs), 19)
        for row in inputs:
            data = (verify.ROOT / row["path"]).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), row["sha256"])
        self.assertEqual(len(results), 38)
        self.assertEqual(sum(int(r["equations"]) for r in results), 671547213)
        plans = json.loads((directory / "plan.json").read_bytes())
        self.assertEqual(len(plans), 13)
        self.assertEqual(len(verify.REPLACED_QUOTIENTS), 25)
        specs = {}
        for r in results:
            fmt = r["format"]
            spec = (*map(int, fmt.split("x")), int(r["products"]))
            specs[spec] = int(r["denominator_lcm"])
            self.assertEqual(int(r["equations"]), (spec[0]*spec[1]*spec[2])**2)
            if fmt in plans:
                self.assertEqual(r["kind"], "lower count")
                self.assertEqual(plans[fmt]["cost"], spec[-1])
                self.assertTrue(any(s[:3] == spec[:3] and s[-1] > spec[-1] for s in verify.HISTORY))
            else:
                self.assertEqual(r["kind"], "same count")
                self.assertIn(spec, verify.REPLACED_QUOTIENTS)
                self.assertLess(specs[spec], verify.QUOTIENTS[spec])
            for label, fn in (("txt",verify.filename), ("json",verify.mmc_filename),
                              ("maple",verify.maple_filename)):
                self.assertEqual(Path(r[label]).name, fn(*spec))
                data = (verify.ROOT / r[label]).read_bytes()
                if label == "json":
                    self.assertEqual(hashlib.sha256(data).hexdigest(), r["sha256"])
                digest = hashlib.sha256(gzip.decompress(data)).hexdigest()
                self.assertEqual(digest, r[label + "_sha256"])
        self.assertEqual(specs, verify.GRID_VARIANTS)
        self.assertEqual(len(set(specs) - set(verify.BOUNDS)), 22)
        self.assertTrue(set(specs) <= set(verify.BOUNDS + verify.HISTORY))

    def test_original_and_current_quotient(self):
        spec = (3, 8, 24, 408)
        name = verify.mmc_filename(*spec)
        current = verify.ROOT / "schemes" / name
        prior = verify.ORIGINAL_QUOTIENTS / "schemes" / name
        for path, denominator in ((current, 6), (prior, 12)):
            self.assertEqual(lcm(*verify.parse(path, *spec)[1]), denominator)
        with TemporaryDirectory() as d:
            wrong = Path(d) / name
            wrong.write_bytes(prior.read_bytes())
            with self.assertRaisesRegex(ValueError, "common denominator"):
                verify.parse(wrong, *spec)

    def test_edge_groups(self):
        directory = verify.ROOT / "construction" / "edge_groups"
        with (directory / "results.csv").open(encoding="utf-8") as src:
            results = list(csv.DictReader(src))
        self.assertEqual(len(results), 5)
        self.assertEqual(sum(int(r["equations"]) for r in results), 24508176)
        specs = {}
        for r in results:
            spec = (*map(int, r["format"].split("x")), int(r["products"]))
            m,k,n,rank = spec
            self.assertEqual(int(r["equations"]), (m*k*n)**2)
            self.assertEqual(rank, 1944 if k == 9 else 1375-11*(64-n))
            specs[spec] = int(r["denominator_lcm"])
            for key, name, folder in (("txt",verify.filename,"schemes"),
                                      ("json",verify.mmc_filename,"schemes"),
                                      ("maple",verify.maple_filename,"catalogue/maple")):
                self.assertEqual(r[key], folder + "/" + name(*spec))
                data = (verify.ROOT / r[key]).read_bytes()
                if key == "json":
                    self.assertEqual(hashlib.sha256(data).hexdigest(), r["sha256"])
                digest = hashlib.sha256(gzip.decompress(data)).hexdigest()
                self.assertEqual(digest, r[key + "_sha256"])
        self.assertEqual(specs, verify.EDGE_GROUPS)
        self.assertTrue(set(specs) <= set(verify.BOUNDS + verify.HISTORY))

    def test_maple_order_and_equations(self):
        for spec in verify.BOUNDS:
            m, k, n, rank = spec
            maple = verify.ROOT / "catalogue" / "maple" / verify.selected_name(spec, verify.maple_filename)
            mmc = verify.ROOT / "schemes" / verify.selected_name(spec, verify.mmc_filename)
            with self.subTest(format=spec):
                self.assertEqual(verify.check(maple, *spec, kernel=KERNEL), (m * k * n) ** 2)
                lines = verify.maple_rows(maple, *spec)
                rows = verify.mmc_rows(mmc, *spec)
                for factors, values in zip(lines, rows, strict=True):
                    for factor, row in zip(factors, values, strict=True):
                        self.assertEqual(factor, list(map(str, row)))

    def test_node_grids(self):
        self.assertEqual(len(verify.NODES), 7)
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.NODES), 2682496)
        for k, rank, den, nonzero in [(5, 360, 230400, (2144, 2730, 6098)),
                                      (6, 614, 11059200, (4078, 6820, 14610))]:
            spec = (4, k, k*k, rank)
            self.assertIn(spec, verify.NODES)
            path = verify.ROOT / "schemes" / verify.filename(*spec)
            terms, scales = verify.parse(path, *spec)
            self.assertEqual(scales, [1, 1, den])
            self.assertEqual(tuple(sum(map(len, rows)) for rows in zip(*terms)), nonzero)

    def test_node_sums(self):
        base = verify.ROOT / "schemes" / "4x5x25_360.txt"
        first = list(verify.text_rows(base, 20, 125, 100))
        for width, extra in [(2, 32), (3, 47), (4, 61), (5, 76), (6, 90)]:
            n = 25 + width
            spec = (4, 5, n, 360 + extra)
            self.assertIn(spec, verify.NODES)
            path = verify.ROOT / "schemes" / verify.filename(*spec)
            rows = verify.text_rows(path, 20, 5*n, 4*n)
            for u, v, w in first:
                a, b, c = next(rows)
                self.assertEqual(u, a)
                for small, big in ((v, b), (w, c)):
                    for i in range(len(small) // 25):
                        self.assertEqual(big[i*n:(i+1)*n],
                                         small[25*i:25*(i+1)] + ["0"]*width)
            tail = list(rows)
            self.assertEqual(len(tail), extra)
            for _, v, w in tail:
                self.assertTrue(all(i % n >= 25 for vec in (v, w)
                                    for i, x in enumerate(vec) if x != "0"))

    def test_grid_specifications(self):
        self.assertEqual(len(verify.GRID), 63)
        self.assertTrue(set(verify.GRID) <= set(verify.ORIGINAL))
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.GRID), 1043300827)
        spec = (3, 4, 9, 80)
        path = verify.ROOT / "schemes" / verify.filename(*spec)
        terms, scales = verify.parse(path, *spec)
        self.assertEqual(scales, [24, 468720, 7560])
        self.assertEqual([sum(map(len, rows)) for rows in zip(*terms)], [488, 1670, 1001])
        self.assertEqual(max(x.denominator for t in terms for row in t for _, x in row), 117180)
        self.assertEqual(verify.GRID[3, 9, 28, 553], 9374400)

    def test_3560_inner_split(self):
        # The first two blocks use inner coordinates 0 and 1, with a split
        # after column 11. The final product occupies coordinates 2..25.
        path = verify.ROOT / "schemes" / "9x26x27_3560.txt"
        counts = [0, 0, 0]
        for i, (u, v, w) in enumerate(verify.text_rows(path, 9*26, 26*27, 9*27)):
            block = 0 if i < 147 else 1 if i < 360 else 2
            counts[block] += 1
            inner = range(2) if block < 2 else range(2, 26)
            cols = (range(11), range(11, 27), range(27))[block]
            self.assertTrue(all(j % 26 in inner for j, x in enumerate(u) if x != "0"))
            self.assertTrue(all(j // 27 in inner and j % 27 in cols
                                for j, x in enumerate(v) if x != "0"))
            self.assertTrue(all(j % 27 in cols for j, x in enumerate(w) if x != "0"))
        self.assertEqual(counts, [147, 213, 3200])

    def test_grid_corruption(self):
        spec = (3, 4, 9, 80)
        name = verify.mmc_filename(*spec)
        data = json.loads((verify.ROOT / "schemes" / name).read_bytes())
        with TemporaryDirectory() as folder:
            path = Path(folder) / name
            data["u"][0][0] += 1
            path.write_text(json.dumps(data))
            for kernel in {None, KERNEL}:
                with self.assertRaisesRegex(ValueError, "Brent residual"):
                    verify.check(path, *spec, kernel=kernel)

    def test_grid_closure(self):
        plan = json.loads((verify.ROOT / "construction" / "grid_plan.json").read_bytes())
        grid = {f"{m}x{k}x{n}": r for m, k, n, r in verify.GRID}
        self.assertCountEqual(plan["outputs"], grid.keys())
        self.assertEqual(len(grid), 63)
        for label, rank in grid.items():
            value, op, *parts = plan["steps"][label]
            self.assertEqual(value, rank)
            counts = [plan["steps"][p][0] for p in parts]
            if op == "base":
                self.assertEqual((label, value), ("3x4x9", 80))
            elif op == "sum":
                self.assertEqual(rank, sum(counts))
            elif op == "product":
                self.assertEqual(rank, counts[0]*counts[1])
            else:
                self.assertEqual(op, "restrict")
                self.assertEqual(counts, [rank])

    def test_block_sums(self):
        expected = {(3, 10, 16, 240 + 29 + 2*40): 8,
                    (3, 10, 25, 200 + 349): 64,
                    (3, 11, 25, 552 + 3*11): 1,
                    (3, 21, 25, 549 + 585): 64}
        self.assertEqual(verify.BLOCK_SUMS, expected)
        rows = with_reference(verify.ROOT / "catalogue" / "block_sums.csv", "block_sums")
        self.assertEqual(len(rows), len(expected))
        self.assertCountEqual([row["json"] for row in rows],
                              ["schemes/" + verify.mmc_filename(*s) for s in expected])
        for row in rows:
            spec = (*map(int, row["format"].split("x")), int(row["products"]))
            self.assertEqual(expected[spec], int(row["denominator_lcm"]))
            self.assertEqual(spec[3], int(row["previous_comparison"]))
            self.assertLess(spec[3], min(int(row["Lille"]), int(row["MMC_Q"])))

    def test_orly_terms_in_both_sums(self):
        # The first nine columns use (W, V^T, U) from the 200-product seed.
        seed = verify.ROOT / "construction" / "seeds" / "3x9x10_200.txt"
        rows = list(verify.text_rows(seed, 3*9, 9*10, 3*10))
        self.assertEqual(len(rows), 200)
        for k, rank in ((10, 549), (21, 1134)):
            path = verify.ROOT / "schemes" / verify.filename(3, k, 25, rank)
            terms = verify.text_rows(path, 3*k, k*25, 3*25)
            for u, v, w in rows:
                a, b, c = next(terms)
                for i in range(3):
                    self.assertEqual(a[i*k:(i+1)*k], w[i*10:(i+1)*10] + ["0"]*(k-10))
                    self.assertEqual(c[i*25:(i+1)*25], u[i*9:(i+1)*9] + ["0"]*16)
                for j in range(10):
                    self.assertEqual(b[j*25:(j+1)*25], v[j::10] + ["0"]*16)
                self.assertEqual(b[10*25:], ["0"]*((k-10)*25))
            terms.close()

    def test_block_sum_corruption(self):
        # The last 33 products supply the extra column. Check its final sign.
        spec = (3, 11, 25, 585)
        name = verify.mmc_filename(*spec)
        obj = json.loads((verify.ROOT / "schemes" / name).read_bytes())
        self.assertEqual(obj["w"][-1][-1], 1)
        obj["w"][-1][-1] = -1
        with TemporaryDirectory() as folder:
            path = Path(folder) / name
            path.write_text(json.dumps(obj))
            for kernel in {None, KERNEL}:
                with self.assertRaisesRegex(ValueError, "Brent residual"):
                    verify.check(path, *spec, kernel=kernel)

    def test_grouped_plan(self):
        plan = json.loads((verify.ROOT / "construction" / "grouped_plan.json").read_bytes())
        expected = {f"{m}x{k}x{n}": rank for m, k, n, rank in verify.GROUPED}
        self.assertEqual(len(expected), 36)
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.GROUPED), 636858704)
        self.assertEqual(len(plan["blocks"]), 33)
        self.assertEqual(plan["inputs"]["3x4x8"], 73)
        self.assertEqual(plan["outer"], "3x4x8_75_ZT.txt")
        seen = {}
        for name, spec in plan["blocks"].items():
            rows, cols = spec["rows"], spec["cols"]
            self.assertEqual((len(rows), len(cols)), (3, 4))
            self.assertGreater(min(rows+cols), 0)
            dims = sorted([sum(rows), 8, sum(cols)])
            self.assertEqual(name, "x".join(map(str, dims)))
            seen[name] = spec["rank"]
            if "append" in spec:
                extra = spec["append"]
                other = sorted([extra["width"], *dims[1:]])
                cost = plan["inputs"]["x".join(map(str, other))]
                self.assertEqual(extra["rank"], spec["rank"]+cost)
                target = dims[1:] + [8+extra["width"]]
                self.assertEqual(extra["format"], "x".join(map(str, target)))
                seen[extra["format"]] = extra["rank"]
        self.assertEqual(seen, expected)
        rows = with_reference(verify.ROOT / "catalogue" / "grouped.csv", "grouped")
        self.assertEqual({r["format"]: int(r["products"]) for r in rows}, expected)
        self.assertEqual(sum(int(r["saving"]) for r in rows), 270)
        for row in rows:
            self.assertEqual(int(row["before"]) - int(row["products"]), int(row["saving"]))
            self.assertLess(int(row["products"]), min(int(row["Lille"]), int(row["MMC_Q"])))

    def test_six_pairs(self):
        from construction.six_pairs import sumy

        folder = verify.ROOT / "construction" / "six_pairs"
        index = "matmulcatalog-index.json"
        current = json.loads((verify.ROOT / index).read_bytes())["schemes"]
        variants = json.loads((folder / index).read_bytes())["schemes"]
        self.assert_release_sources(variants[:1], [e for e in current if e["format"] == [7, 11, 12]])
        a = [(i*i + 7*i) % 31 - 13 for i in range(77)]
        b = [(i**3 + 3*i) % 37 - 16 for i in range(132)]
        expected = [sum(a[i*11+h] * b[h*12+j] for h in range(11))
                    for i in range(7) for j in range(12)]
        for name, entry in zip(("shared", "direct"), variants, strict=True):
            self.assertEqual(verify.ROOT / entry["path"], sumy.coefficients(name))
            raw = sumy.coefficients(name).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"])
            self.assertEqual(hashlib.sha256(gzip.decompress(raw)).hexdigest(), entry["json_sha256"])
            self.assertEqual(sumy.multiply(a, b, sumy.load_plan(name)), expected)

    def test_public_results(self):
        public = verify.ROOT / "catalogue" / "results.csv"
        with public.open() as src:
            rows = list(csv.DictReader(src))
        self.assertEqual(list(rows[0]), [
            "format", "products", "method", "coefficient_class", "denominator_lcm",
            "equations", "json", "txt", "maple", "sha256", "json_sha256"
        ])
        self.assertEqual([(*map(int, r["format"].split("x")), int(r["products"]))
                          for r in rows], list(verify.BOUNDS))
        with (public.parent / "ring_variants.csv").open() as src:
            variants = {r["format"]: r for r in csv.DictReader(src)}
        self.assertEqual([(*map(int, r["format"].split("x")), int(r["products"]))
                          for r in variants.values()], list(verify.RING_VARIANTS))
        for filename in ["README.md", "by_method.md"]:
            text = (public.parent / filename).read_text(encoding="utf-8")
            table = [line.split("|")[1:-1] for line in text.splitlines()
                     if line.startswith("| ⟨")]
            self.assertEqual(len(table), len(rows))
            self.assertTrue(all(len(row) == 4 for row in table))
            by_format = {row[0].strip(): row for row in table}
            for r in rows:
                key = r["format"]
                row = by_format["⟨"+key.replace("x", ",")+"⟩"]
                col = 2 if r["coefficient_class"] == "Q" else 1
                self.assertTrue(row[col].strip().startswith("**"+r["products"]+"**"))
                self.assertIn(r["json"], row[col])
                alt = variants.get(key)
                if alt:
                    self.assertNotEqual(alt["coefficient_class"] == "Q", col == 2)
                    self.assertTrue(row[3-col].strip().startswith(alt["products"]+" "))
                    self.assertIn(alt["json"], row[3-col])
                else:
                    self.assertFalse(row[3-col].strip())
            for label in ["Lille", "MMC_Q", "Superseded", "Matched", "| Here |"]:
                self.assertNotIn(label, text)

    def test_derived_schemes(self):
        from collections import Counter
        from math import prod

        directory = verify.ROOT / "construction" / "derived"
        plans = json.loads((directory / "plan.json").read_bytes())
        with (directory / "results.csv").open(encoding="utf-8") as src:
            results = list(csv.DictReader(src))
        with (directory / "components.csv").open(encoding="utf-8") as src:
            components = list(csv.DictReader(src))
        self.assertEqual(len(plans), 58)
        self.assertEqual(len(results), 58)
        self.assertEqual(sum((m*k*n)**2 for m,k,n,_ in verify.DERIVED), 5968773377)
        self.assertTrue(set(verify.DERIVED) <= set(verify.BOUNDS + verify.HISTORY))
        self.assertEqual(set(verify.DERIVED) & verify.TERNARY,
                         {(7,7,29,932), (7,7,30,958), (14,14,29,3292)})
        self.assertEqual(sum(any(h[:3] == s[:3] and h[3] > s[3] for h in verify.HISTORY)
                             for s in verify.DERIVED), 15)
        self.assertEqual({row["format"] for row in components},
                         {p["format"] for p in plans})
        found = {}
        for plan, row in zip(plans, results, strict=True):
            fmt = row["format"]
            dims = tuple(map(int, fmt.split("x")))
            count = int(row["products"])
            spec = (*dims, count)
            found[spec] = int(row["denominator_lcm"])
            self.assertEqual((plan["format"], plan["method"], plan["products"]),
                             (fmt, row["method"], count))
            children = plan["children"]
            expected = Counter((c["component"], int(c["products"]))
                               for c in components if c["format"] == fmt and c["role"] == "inner"
                               for _ in range(int(c["multiplicity"])))
            self.assertEqual(Counter(map(tuple, children)), expected)
            combine = prod if plan["method"] == "tensor product" else sum
            self.assertEqual(combine(r for _, r in children), plan["pre_pruning"])
            self.assertEqual(count, plan["pre_pruning"] - plan["pruned"])
            if "orientations" in plan:
                a, b = plan["orientations"]
                self.assertEqual([sorted(a), sorted(b)],
                                 [list(map(int, f.split("x"))) for f, _ in children])
                if plan["method"] == "axis split":
                    axis = plan["axis"]
                    self.assertTrue(all(a[j] == b[j] for j in range(3) if j != axis))
                    self.assertEqual(tuple(a[j]+b[j] if j == axis else a[j] for j in range(3)), dims)
                else:
                    self.assertEqual(tuple(x*y for x,y in zip(a,b)), dims)
            if "split" in plan:
                self.assertEqual(len(children), 7)
                self.assertEqual(tuple(map(sum, plan["split"])), dims)
            if "rows" in plan:
                self.assertEqual(tuple(sorted([sum(plan["rows"]), sum(plan["cols"]), 8])), dims)
            for label, fn in [("txt",verify.filename), ("json",verify.mmc_filename),
                              ("maple",verify.maple_filename)]:
                self.assertEqual(Path(row[label]).name, fn(*spec))
                data = gzip.decompress((verify.ROOT / row[label]).read_bytes())
                self.assertEqual(hashlib.sha256(data).hexdigest(), row[label+"_sha256"])
        self.assertEqual(found, verify.DERIVED)

    def test_grid_quotients_and_sums(self):
        self.assertEqual(len(verify.QUOTIENTS), 154)
        self.assertTrue(set(verify.QUOTIENTS) <= set(verify.BOUNDS + verify.HISTORY))
        self.assertEqual(sum((m*k*n)**2 for m,k,n,_ in verify.QUOTIENTS), 376285230)
        self.assertEqual(verify.QUOTIENTS[3,8,20,336], 4)
        self.assertEqual(verify.QUOTIENTS[4,7,43,847], 1680)
        self.assertIn((3,8,31,535), verify.HISTORY)
        self.assertIn((3,8,20,351), verify.HISTORY)
        path = verify.ROOT / 'construction' / 'quotients' / 'results.csv'
        rows = with_reference(path, "quotients")
        self.assertEqual(sum(bool(x['repo_606']) for x in rows), 57)
        self.assertEqual(sum(x['method']=='sum' for x in rows), 128)
        self.assertEqual(sum(bool(x['Lille'] and x['MMC_Q']) for x in rows), 141)
        self.assertEqual(len(rows), len(verify.QUOTIENTS))
        specs = {}
        for row in rows:
            spec = (*map(int, row['format'].split('x')), int(row['products']))
            specs[spec] = int(row['denominator_lcm'])
            self.assertLess(spec[3], int(row['baseline']))
            for label, fn in [('txt', verify.filename), ('json', verify.mmc_filename),
                              ('maple', verify.maple_filename)]:
                self.assertEqual(Path(row[label]).name, fn(*spec))
                data = gzip.decompress((verify.ROOT / row[label]).read_bytes())
                self.assertEqual(hashlib.sha256(data).hexdigest(), row[label+'_sha256'])
        self.assertEqual(specs, verify.QUOTIENTS)

    def test_projected_schemes(self):
        self.assertEqual(len(verify.PROJECTED), 43)
        self.assertTrue(set(verify.PROJECTED) <= set(verify.BOUNDS + verify.HISTORY))
        self.assertEqual(sum((m*k*n)**2 for m,k,n,_ in verify.PROJECTED), 40953035)
        self.assertEqual(verify.PROJECTED[3,8,27,462], 4)
        self.assertEqual(verify.PROJECTED[4,4,16,182], 24)
        self.assertIn((3,8,31,546), verify.HISTORY)
        self.assertNotIn((2,8,8,97), verify.BOUNDS)
        spec = (3,8,27,462)
        name = verify.mmc_filename(*spec)
        with TemporaryDirectory() as folder:
            target = Path(folder) / name
            data = json.loads(gzip.decompress((verify.ROOT / 'schemes' / name).read_bytes()))
            data['u'][0][0] = 1234567
            target.write_bytes(gzip.compress(json.dumps(data).encode()))
            with self.assertRaisesRegex(ValueError, 'Brent residual'):
                verify.check(target, *spec)

    def test_two_factor_schemes(self):
        self.assertEqual(len(verify.TWO_FACTOR), 5)
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.TWO_FACTOR), 4855040)
        self.assertTrue(set(verify.TWO_FACTOR) <= set(verify.HISTORY))
        for spec in ((4, 4, 16, 187), (4, 4, 26, 302)):
            self.assertIn(spec, verify.HISTORY)
            self.assertEqual(verify.DENOMINATORS[spec], 4)
        src = verify.ROOT / "construction" / "seeds" / verify.TWO_FACTOR_INPUT
        with TemporaryDirectory() as folder:
            bad = Path(folder) / src.name
            rows = src.read_text().splitlines(keepends=True)
            i = next(i for i, line in enumerate(rows) if not line.startswith("#"))
            rows[i] = rows[i].replace("|", "", 1)
            bad.write_text("".join(rows))
            with self.assertRaisesRegex(ValueError, "expected three factors"):
                verify.check(bad, 4, 4, 16, 184)

    def test_grouped_variants(self):
        root = verify.ROOT / "construction" / "seeds"
        for name, (spec, _) in verify.SEED_VARIANTS.items():
            self.assertEqual(verify.check(root / name, *spec), (spec[0]*spec[1]*spec[2])**2)
        with TemporaryDirectory() as folder:
            # Swapping two 73-product variants preserves the dimensions and rank.
            path = Path(folder) / "3x4x8_73_Lille.txt"
            path.write_bytes((root / "3x4x8_73.txt").read_bytes())
            with self.assertRaisesRegex(ValueError, "common denominator"):
                verify.check(path, 3, 4, 8, 73)

    def test_grouped_corruption(self):
        spec = (8, 14, 24, 1645)
        name = verify.mmc_filename(*spec)
        self.assertTrue(name.endswith("_Z.json"))
        obj = json.loads((verify.ROOT / "schemes" / name).read_bytes())
        i = next(i for i, value in enumerate(obj["u"][0]) if value)
        obj["u"][0][i] *= -1
        with TemporaryDirectory() as folder:
            path = Path(folder) / name
            path.write_text(json.dumps(obj))
            for kernel in {None, KERNEL}:
                with self.assertRaisesRegex(ValueError, "Brent residual"):
                    verify.check(path, *spec, kernel=kernel)

    def test_shortened_blocks(self):
        plan = json.loads((verify.ROOT / "construction" / "shortened_plan.json").read_bytes())
        expected = {f"{m}x{k}x{n}": r for m, k, n, r in verify.SHORTENED}
        self.assertEqual(len(expected), 21)
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.SHORTENED), 689464091)
        self.assertEqual(len(plan["blocks"]), 18)
        self.assertEqual(len(plan["sums"]), 3)
        self.assertCountEqual([*plan["blocks"], *plan["sums"]], expected.keys())

        def block_cost(dims):
            return plan["inputs"]["x".join(map(str, sorted(dims)))][0]

        for name, spec in plan["blocks"].items():
            outer = list(map(int, spec["outer"].split("x")))
            inner = list(map(int, spec["inner"].split("x")))
            j = spec["axis"]
            short = inner.copy()
            short[j] -= spec["remove"]
            self.assertGreater(short[j], 0)
            target = [a*b for a, b in zip(outer, inner)]
            target[j] -= spec["remove"]
            self.assertEqual(name, "x".join(map(str, sorted(target))))
            e, eta = spec["e"], spec["eta"]
            self.assertEqual((len(e), len(eta)), (outer[j], outer[j]))
            self.assertNotEqual(sum(x*y for x, y in zip(e, eta)), 0)
            h = spec["short_blocks"]
            cost = (block_cost(outer)-h)*block_cost(inner) + h*block_cost(short)
            self.assertEqual((cost, spec["products"]), (expected[name], expected[name]))
        for name, (rank, a, b) in plan["sums"].items():
            self.assertEqual(rank, expected[name])
            self.assertEqual(rank, expected[a] + plan["inputs"][b][0])
        self.assertEqual(verify.TERNARY.intersection(verify.SHORTENED),
                         {(13, 14, 32, 3403), (14, 14, 31, 3463)})

    def test_shortened_corruption(self):
        spec = (7, 9, 27, 1098)
        name = verify.mmc_filename(*spec)
        obj = json.loads((verify.ROOT / "schemes" / name).read_bytes())
        with TemporaryDirectory() as folder:
            path = Path(folder) / name
            obj["u"][0][0] = int(obj["u"][0][0]) + 3
            path.write_text(json.dumps(obj))
            for kernel in {None, KERNEL}:
                with self.assertRaisesRegex(ValueError, "Brent residual"):
                    verify.check(path, *spec, kernel=kernel)

    def test_large_cyclic_parameters(self):
        self.assertCountEqual([s for s in verify.CYCLIC if max(s[:3]) > 32], verify.LARGE)
        self.assertEqual(len(verify.LARGE), 7)
        for a, b, c, r in verify.LARGE:
            length = lcm(a + 1, b + 1)
            self.assertEqual(c, 2 * length)
            self.assertEqual(r, length * ((a + 1) * (b + 1) - 2))
            self.assertIn((a, b, c, r), verify.TERNARY)

    def test_revised_sums_and_cuts(self):
        actual = {s[:3]: s[3] for s in verify.BOUNDS}
        self.assertEqual([actual[t] for t in ((3, 7, 25), (3, 7, 26), (3, 8, 31))],
                         [378, 390, 531])
        for old in ((3, 7, 25, 381), (3, 7, 26, 397), (3, 8, 31, 533)):
            self.assertIn(old, verify.HISTORY)
        self.assertIn((3, 8, 31, 548), verify.HISTORY)
        self.assertEqual(len(verify.COLUMN_CUTS), 5)
        for a, b, c, r in verify.COLUMN_CUTS:
            self.assertEqual(actual[a, b, c+1], r+3)
        for a, b, c, r in verify.CYCLIC_BASE:
            self.assertEqual(c % 2, 0)
            self.assertEqual(r, c // 2 * ((a+1)*(b+1)-2))

    def test_structured_restrictions(self):
        self.assertEqual(len(set(verify.STRUCTURED_CUTS)), 16)
        self.assertIn((11, 11, 23, 1700), verify.STRUCTURED_CUTS)
        self.assertTrue(set(verify.STRUCTURED_CUTS) <= verify.TERNARY)
        self.assertEqual(set(verify.RESTRICTIONS) - verify.TERNARY, {(3, 8, 31, 548)})
        self.assertTrue(set(verify.RESTRICTIONS) <= set(verify.CYCLIC))
        self.assertEqual(sum((m*k*n)**2 for m, k, n, _ in verify.RESTRICTIONS), 66655289)

    def test_548_column_split(self):
        spec = (3, 8, 31, 548)
        self.assertEqual(verify.DENOMINATORS[spec], 64)
        left = verify.ROOT / "schemes" / "3x8x17_298.txt"
        right = verify.ROOT / "construction" / "seeds" / "3x8x14_250.txt"
        path = verify.ROOT / "schemes" / verify.filename(*spec)
        combined = verify.text_rows(path, 24, 8*31, 3*31)
        for src, width, offset, rank in ((left, 17, 0, 298), (right, 14, 17, 250)):
            count = 0
            for u, v, w in verify.text_rows(src, 24, 8*width, 3*width):
                whole_u, whole_v, whole_w = next(combined)
                self.assertEqual(whole_u, u)
                for block, whole in ((v, whole_v), (w, whole_w)):
                    for i in range(len(block) // width):
                        row = block[i*width:(i+1)*width]
                        padded = ["0"]*offset + row + ["0"]*(31-offset-width)
                        self.assertEqual(whole[i*31:(i+1)*31], padded)
                count += 1
            self.assertEqual(count, rank)
        self.assertIsNone(next(combined, None))

    def test_ternary_class_and_wrong_sign(self):
        spec = (3, 7, 16, 240)
        name = verify.mmc_filename(*spec)
        data = json.loads((verify.ROOT / "schemes" / name).read_bytes())
        pos = next(i for i, x in enumerate(data["u"][0]) if x)
        old = data["u"][0][pos]
        with TemporaryDirectory() as folder:
            dest = Path(folder) / name
            for value, error in ((-old, "Brent residual"), (2, "ternary class")):
                data["u"][0][pos] = value
                dest.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, error):
                    verify.check(dest, *spec)

    def test_denominators_666(self):
        spec = (6, 6, 6, 151)
        path = verify.ROOT / "schemes" / verify.filename(*spec)
        terms, scales = verify.parse(path, *spec)
        self.assertEqual(dict(terms[93][2])[2*6+1], Fraction(-1, 8))
        self.assertEqual(lcm(*scales), 216)
        self.assertEqual(max(x.denominator for t in terms for row in t for _, x in row), 108)

    def test_corrupted_maple_and_json(self):
        spec = (6, 6, 6, 151)
        with TemporaryDirectory() as folder:
            name = verify.mmc_filename(*spec)
            data = json.loads((verify.ROOT / "schemes" / name).read_bytes())
            dest = Path(folder) / name
            self.assertEqual(data["w"][93][1*6+2], "-1/8")
            data["w"][93][1*6+2] = "1/8"
            dest.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "Brent residual"):
                verify.check(dest, *spec)

            name = verify.maple_filename(*spec)
            src = verify.ROOT / "catalogue" / "maple" / name
            dest = Path(folder) / name
            dest.write_text(src.read_text().replace("-1/8", "1/8", 1))
            with self.assertRaisesRegex(ValueError, "Brent residual"):
                verify.check(dest, *spec)
            dest.write_text(src.read_text().replace("1..151", "1..150"))
            with self.assertRaisesRegex(ValueError, "check line"):
                verify.check(dest, *spec)


def mul(a, b):
    """Multiply 2 by 2 blocks. Flatten all four entries in row-major order."""
    return tuple(a[2*i]*b[j] + a[2*i+1]*b[2+j]
                 for i in range(2) for j in range(2))


def linear(weights, blocks):
    nz = [(w, block) for w, block in zip(weights, blocks) if w]
    return tuple(sum(w*block[i] for w, block in nz) for i in range(4))


class CompressedTests(unittest.TestCase):
    def test_orders_and_corruption(self):
        for spec in [(3, 8, 17, 296), (3, 10, 25, 542)]:
            m, k, n, r = spec
            files = [verify.ROOT / "schemes" / verify.filename(*spec),
                     verify.ROOT / "schemes" / verify.mmc_filename(*spec),
                     verify.ROOT / "catalogue/maple" / verify.maple_filename(*spec)]
            for path in files:
                self.assertEqual(path.suffix, ".gz")
                self.assertEqual(verify.check(path, *spec, kernel=KERNEL), (m*k*n)**2)
            doc = json.loads(verify.read_ascii(files[1]))
            row = doc["u"][0]
            j = next(i for i, x in enumerate(row) if x)
            row[j] = -row[j] if isinstance(row[j], int) else str(-Fraction(row[j]))
            with TemporaryDirectory() as folder:
                bad = Path(folder) / files[1].name
                bad.write_bytes(gzip.compress(json.dumps(doc).encode()))
                with self.assertRaisesRegex(ValueError, "Brent residual"):
                    verify.check(bad, *spec, kernel=KERNEL)

    def test_survey(self):
        base = verify.ROOT / "construction" / "dependencies"
        with (base / "survey.csv").open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 504)
        self.assertEqual(sum(int(r["tests"]) for r in rows), 286308)
        self.assertEqual(sum(int(r["removed"]) for r in rows), 141)
        self.assertEqual(sum(int(r["initial"])-int(r["after"]) for r in rows), 178)
        self.assertEqual(sum(r["method"] == "reduced" for r in rows), 21)
        self.assertEqual(sum(r["method"] == "sums" for r in rows), 8)
        self.assertEqual(len(json.loads((base / "eliminations.json").read_bytes())), 25)


class BlockTest(unittest.TestCase):
    def test_noncommuting_entries(self):
        for spec in [*verify.TWO_FACTOR, (3, 8, 17, 296), (3, 10, 25, 542), *verify.BLOCK_SUMS, (8, 9, 22, 989), (8, 14, 24, 1645),
                     (4, 5, 25, 360), (4, 6, 36, 614), (4, 5, 27, 392),
                     (3, 4, 9, 80), (4, 4, 6, 72), (6, 6, 6, 151), (3, 6, 20, 265),
                     (3, 7, 16, 240), (7, 7, 15, 493), (3, 7, 26, 397),
                     (3, 6, 56, 728), (3, 8, 17, 298), (3, 8, 31, 548), (7, 9, 27, 1098)]:
            with self.subTest(format=spec):
                self.evaluate(*spec)

    def evaluate(self, m, k, n, rank):
        a = [(i, 1, i-2, 3) for i in range(m*k)]
        b = [(2, j-5, 1, -j) for j in range(k*n)]
        self.assertNotEqual(mul(a[0], b[0]), mul(b[0], a[0]))
        expected = []
        for i in range(m):
            for l in range(n):
                products = [mul(a[i*k+j], b[j*n+l]) for j in range(k)]
                expected.append(tuple(map(sum, zip(*products))))

        # Direct evaluation, independent of verify.parse and the generator.
        out = [[0]*4 for _ in expected]
        path = verify.ROOT / "schemes" / verify.filename(m, k, n, rank)
        for line in verify.read_ascii(path).splitlines():
            values = list(map(Fraction, line.split()))
            u, v, w = values[:m*k], values[m*k:m*k+k*n], values[m*k+k*n:]
            block = mul(linear(u, a), linear(v, b))
            for q, weight in enumerate(w):
                for i in range(4):
                    out[q][i] += weight*block[i]
        self.assertEqual(list(map(tuple, out)), expected)


if __name__ == "__main__":
    unittest.main()
