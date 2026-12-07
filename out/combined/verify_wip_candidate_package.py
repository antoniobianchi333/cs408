#!/usr/bin/env python3
"""Check a static WIP PPTX package against its ordered assembly map."""

from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_batch_candidate import (  # noqa: E402
    A,
    NS,
    REL,
    load_zip,
    notes_part_for_slide,
    presentation_slides,
    rels_path,
    resolve_target,
    source_part_for_rels,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--expected-slides", type=int, required=True)
    args = parser.parse_args()

    with ZipFile(args.pptx) as archive:
        corrupt = archive.testzip()
        if corrupt:
            raise ValueError(f"corrupt ZIP member: {corrupt}")

    parts = load_zip(args.pptx)
    _, _, slides = presentation_slides(parts)
    if len(slides) != args.expected_slides:
        raise ValueError(f"expected {args.expected_slides} ordered slides, found {len(slides)}")

    with args.map.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    positions = [int(row["output_slide"]) for row in rows]
    expected_positions = list(range(1, args.expected_slides + 1))
    if positions != expected_positions:
        raise ValueError("assembly map does not enumerate every output slide exactly once in order")

    checked_notes = 0
    for position, _, slide_part in slides:
        notes_part = notes_part_for_slide(parts, slide_part)
        if not notes_part or notes_part not in parts:
            raise ValueError(f"slide {position} has no readable speaker-notes page")
        notes_root = etree.fromstring(parts[notes_part])
        properties = {
            f"{{{A}}}rPr",
            f"{{{A}}}defRPr",
            f"{{{A}}}endParaRPr",
        }
        runs = [node for node in notes_root.iter() if node.tag in properties]
        if not runs or any(node.get("sz") != "900" for node in runs):
            raise ValueError(f"slide {position} speaker notes are not explicitly 9 pt")
        checked_notes += 1

    dangling: list[tuple[str, str]] = []
    for rels_part, data in parts.items():
        source_part = source_part_for_rels(rels_part)
        if source_part is None:
            continue
        root = etree.fromstring(data)
        for rel in root.findall(f"{{{REL}}}Relationship"):
            if rel.get("TargetMode") == "External":
                continue
            target = resolve_target(source_part, rel.get("Target", ""))
            if target not in parts:
                dangling.append((rels_part, target))
    if dangling:
        raise ValueError(f"dangling package relationship(s): {dangling[:5]}")

    digest = hashlib.sha256(args.pptx.read_bytes()).hexdigest()
    print(
        f"PASS: {len(slides)} ordered slides; map reconciles; {checked_notes} notes pages at 9 pt; "
        f"zero dangling relationships; ZIP CRC valid; {args.pptx.stat().st_size} bytes; SHA256 {digest}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
