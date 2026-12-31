"""List missing source time in edited conversations. Read UTF-8 CSVs, never edit audio."""

import argparse
import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def intervals(path, marks=False):
    fields = {"scene", "source", "start_seconds", "end_seconds_exclusive"}
    if marks:
        fields.add("label")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, strict=True)
        header = rows.fieldnames or []
        if not fields.issubset(header) or len(header) != len(set(header)):
            raise ValueError(f"{path}: expected unique columns including {', '.join(sorted(fields))}")
        found = False
        for row in rows:
            where = f"{path}:{rows.line_num}"
            if None in row or not all((row[k] or "").strip() for k in fields):
                raise ValueError(f"{where}: missing value or extra field")
            times = [row[k].strip() for k in ("start_seconds", "end_seconds_exclusive")]
            if not all(re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", t) for t in times):
                raise ValueError(f"{where}: expected nonnegative seconds with a decimal point or integer")
            a, b = map(Decimal, times)
            if a >= b:
                raise ValueError(f"{where}: expected 0 <= start < end in source seconds")
            found = True
            yield (row["scene"].strip(), row["source"].strip()), a, b, row.get("label") or ""
        if not found:
            raise ValueError(f"{path}: no intervals")


def missing(spans, start, end):
    """Subtract sorted source coverage, including repeats and nested overlaps."""
    cursor = start
    for left, right in spans:
        if left >= end:
            break
        if left > cursor:
            yield cursor, left
        cursor = max(cursor, right)
        if cursor >= end:
            return
    if cursor < end:
        yield cursor, end


def check(cuts, marks):
    groups = defaultdict(list)
    for key, a, b, _ in intervals(cuts):
        groups[key].append((a, b))
    for key, spans in groups.items():
        scene, source = key
        for (_, last_end), (start, _) in zip(spans, spans[1:]):
            if start < last_end:
                yield f"REVISIT {scene} / {source}: {last_end:f} -> {start:f}"
        spans.sort()
        for a, b in missing(spans, spans[0][0], max(end for _, end in spans)):
            yield f"GAP {scene} / {source}: [{a:f}, {b:f}) = {b-a:f} s"
    if marks:
        for key, start, end, label in intervals(marks, marks=True):
            scene, source = key
            for a, b in missing(groups.get(key, []), start, end):
                kind = "LOST" if (a, b) == (start, end) else "TRIMMED"
                yield f"{kind} {scene} / {source}: [{a:f}, {b:f}) {label.strip()}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cuts", type=Path, help="kept voice intervals in edit order, source clock")
    parser.add_argument("--marks", type=Path, help="labelled source intervals to preserve")
    args = parser.parse_args()
    try:
        findings = list(check(args.cuts, args.marks))
    except (OSError, ValueError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 2
    for finding in findings:
        print(finding)
    print(f"Review flags: {len(findings)}. Listen to the original and the final mix.")
    return int(bool(findings))


if __name__ == "__main__":
    sys.exit(main())
