"""Read the fixed comparison inputs separately from published coefficient lists."""
import csv
from pathlib import Path


def with_reference(path, name):
    """Match the exact set of formats before combining records for a historical check."""
    def rows(file):
        with file.open(encoding="utf-8", newline="") as src:
            records = list(csv.DictReader(src))
        index = {x["format"]: x for x in records}
        if len(index) != len(records):
            raise ValueError(f"{file}: duplicate format")
        return index

    results = rows(path)
    reference = rows(Path(__file__).parent / (name + ".csv"))
    if results.keys() != reference.keys():
        raise ValueError(f"{name}: mismatched formats")
    for fmt, row in results.items():
        if row.keys() & reference[fmt].keys() != {"format"}:
            raise ValueError(f"{name}: overlapping fields")
        row.update(reference[fmt])
    return list(results.values())
