#!/usr/bin/env python3
"""Generate native requests to repair Test Anatomy source slide 5's diagram.

The imported 23 diagram connector objects on the retained final state `p6`
render as long, malformed lines. This generator reconstructs the 20 cubic
connectors, three straight connectors, and 23 arrowheads from exact Fall PDF
page 5 as editable native line segments and triangle shapes. It preserves the
editable title, code, legend, target region, nodes, labels, and notes.

Create the source SVG with:
  pdftocairo -svg -f 5 -l 5 slides/f26-pdfs/03-408st-Test-Anatomy.pdf \
    out/.build/batch-02/round241-slide5-repair/source-page
Then run this script with that SVG path. It makes no Drive calls. Read the
live presentation and verify `p6` is at WIP page 19 with a fresh revision
before applying the generated requests.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from repair_batch02_test_anatomy_slide4_diagram import (
    EXPECTED_SOURCE_SHA256,
    SOURCE_PDF,
    create_line,
    create_triangle,
    source_arrowheads,
    source_connectors,
    source_straight_connectors,
)

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p6"
OUTPUT_NUMBER = 20  # retained final state; output 19 is inserted before it
BROKEN_OBJECT_IDS = tuple(f"p6_i{i}" for i in range(355, 377)) + ("p6_i378",)
PREFIX = "r241s5"
SVG_NS = "{http://www.w3.org/2000/svg}"
MATRIX_RE = re.compile(r"matrix\(1,0,0,1,[-+\d.eE]+,([-+\d.eE]+)\)")


def build(svg_path: Path) -> dict:
    actual_hash = hashlib.sha256(SOURCE_PDF.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_SOURCE_SHA256:
        raise ValueError(f"Fall source PDF checksum changed: {actual_hash}")
    root = ET.parse(svg_path).getroot()
    curves = source_connectors(root)
    straight = source_straight_connectors(root)
    arrows = source_arrowheads(root)

    # Guard against parsing a different page with coincidentally similar path
    # counts. All 20 source curve offsets for page 5 lie in this page band.
    surface = root.find(f"{SVG_NS}g[@id='surface1']")
    assert surface is not None
    offsets = []
    for path in surface.findall(f".//{SVG_NS}path"):
        style, d = path.get("style", ""), path.get("d", "")
        if "fill:none" not in style or "stroke:rgb(0%,0%,0%)" not in style:
            continue
        if not 80 < len(d) < 200 or "C" not in d:
            continue
        match = MATRIX_RE.search(path.get("transform", ""))
        if match:
            offsets.append(float(match.group(1)))
    if len(offsets) != 20 or not all(480 <= y <= 710 for y in offsets):
        raise ValueError(f"Unexpected page 5 connector placement: {offsets}")

    requests: list[dict] = [
        {"deleteObject": {"objectId": object_id}}
        for object_id in BROKEN_OBJECT_IDS
    ]
    z_order_ids: list[str] = []
    for i, segments in enumerate(curves, 1):
        for j, segment in enumerate(segments, 1):
            object_id = f"{PREFIX}_c{i:02d}_s{j:02d}"
            z_order_ids.append(object_id)
            requests.extend(create_line(SLIDE_ID, object_id, segment))
    for i, segments in enumerate(straight, 1):
        for j, segment in enumerate(segments, 1):
            object_id = f"{PREFIX}_l{i:02d}_s{j:02d}"
            z_order_ids.append(object_id)
            requests.extend(create_line(SLIDE_ID, object_id, segment))
    for i, triangle in enumerate(arrows, 1):
        object_id = f"{PREFIX}_a{i:02d}"
        z_order_ids.append(object_id)
        requests.extend(create_triangle(SLIDE_ID, object_id, triangle))
    requests.append({"updatePageElementsZOrder": {
        "pageElementObjectIds": z_order_ids,
        "operation": "SEND_TO_BACK",
    }})
    return {
        "presentationId": PRESENTATION_ID,
        "round": 241,
        "output": OUTPUT_NUMBER,
        "native_slide_id": SLIDE_ID,
        "source_pdf_sha256": actual_hash,
        "source_pdf_page": 5,
        "curves": len(curves),
        "curve_segments": sum(map(len, curves)),
        "straight_connectors": len(straight),
        "straight_segments": sum(map(len, straight)),
        "arrowheads": len(arrows),
        "deleted_malformed_objects": list(BROKEN_OBJECT_IDS),
        "created_object_ids": z_order_ids,
        "requests": requests,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    args = parser.parse_args()
    print(json.dumps(build(args.svg), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
