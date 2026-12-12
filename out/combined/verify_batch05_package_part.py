#!/usr/bin/env python3
"""Validate one API-exported Batch 5 PPTX range against its live source map."""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, required=True, help="1-based WIP slide position")
    parser.add_argument("--end", type=int, required=True, help="inclusive WIP slide position")
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    args = parser.parse_args()
    if args.start < 1 or args.end < args.start:
        parser.error("invalid WIP slide range")

    with args.map.open(encoding="utf-8-sig", newline="") as source:
        rows = list(csv.DictReader(source))
    if args.end > len(rows):
        raise ValueError(f"range ends at {args.end}, but the live map has {len(rows)} rows")

    selected = rows[args.start - 1:args.end]
    fields = ["output_slide", "source_wip_output_slide"] + [
        field for field in rows[0] if field != "wip_output_slide"
    ]
    range_map = args.pptx.with_name(
        f"{args.pptx.stem}-map-{args.start:03}-{args.end:03}.csv"
    )
    with range_map.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for local_position, source_row in enumerate(selected, start=1):
            row = {key: value for key, value in source_row.items() if key != "wip_output_slide"}
            row["output_slide"] = str(local_position)
            row["source_wip_output_slide"] = source_row["wip_output_slide"]
            writer.writerow(row)

    verifier = Path(__file__).with_name("verify_wip_candidate_package.py")
    result = subprocess.run(
        [sys.executable, str(verifier), "--pptx", str(args.pptx), "--map", str(range_map),
         "--expected-slides", str(args.end - args.start + 1)],
        check=False,
        capture_output=True,
        text=True,
    )
    print(result.stdout, end="")
    if result.returncode:
        print(result.stderr, end="", file=sys.stderr)
        return result.returncode
    print(f"Source WIP range: {args.start:03}-{args.end:03}; map: {range_map}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
