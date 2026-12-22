#!/usr/bin/env python3
"""Clean a messy CSV: trim cells, normalize headers, drop empty and duplicate rows.

Usage: python3 clean_csv.py input.csv output.csv
"""
import csv
import sys


def clean(input_path: str, output_path: str) -> tuple[int, int]:
    with open(input_path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        raise SystemExit("Input file is empty.")

    header = [h.strip().lower().replace(" ", "_") for h in rows[0]]
    seen: set[tuple[str, ...]] = set()
    cleaned: list[list[str]] = []
    for row in rows[1:]:
        cells = [c.strip() for c in row]
        if not any(cells):
            continue
        key = tuple(cells)
        if key in seen:
            continue
        seen.add(key)
        cleaned.append(cells)

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(cleaned)
    return len(rows) - 1, len(cleaned)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    before, after = clean(sys.argv[1], sys.argv[2])
    print(f"Rows: {before} -> {after} (removed {before - after} empty/duplicate rows)")
