#!/usr/bin/env python3
"""Generate native Google Slides requests to repair Test Anatomy slide 4 paths.

The imported connector paths on outputs 10–18 render as long horizontal lines
that extend beyond the slide. This script reads the exact available Fall PDF's
SVG and replaces only the 22 malformed lower-diagram path objects on each
state with editable line segments and editable arrowhead triangles. Titles,
code, labels, nodes, target area, legends, and slide order are retained.

Generate an SVG first:
  pdf2svg slides/f26-pdfs/03-408st-Test-Anatomy.pdf \
    out/.build/batch-02/round233-focus/source-page04.svg 4
  python3 out/combined/repair_batch02_test_anatomy_slide4_diagram.py \
    out/.build/batch-02/round233-focus/source-page04.svg

This script makes no Drive calls. Read the current native deck and verify the
slide IDs/revision before applying any generated request. The output targets
the last verified Round 233 state IDs for outputs 10–18.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_PDF = Path(__file__).resolve().parents[2] / "slides/f26-pdfs/03-408st-Test-Anatomy.pdf"
EXPECTED_SOURCE_SHA256 = "1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8"
SLIDES = {
    10: "r233o10",
    11: "r233o11",
    12: "r233o12",
    13: "r233o13",
    14: "r233o14",
    15: "r233o15",
    16: "r233o16",
    17: "r233o17",
    18: "p5",
}
FIRST_BROKEN_SOURCE_OBJECT = 283
LAST_BROKEN_SOURCE_OBJECT = 304
BASE_LINE_SIZE_EMU = 3_000_000
EMU_PER_POINT = 12_700
CURVE_SEGMENTS = 6
SVG_NS = "{http://www.w3.org/2000/svg}"
MATRIX_RE = re.compile(
    r"matrix\(\s*1\s*,\s*0\s*,\s*0\s*,\s*1\s*,\s*([-+\d.eE]+)\s*,\s*([-+\d.eE]+)\s*\)"
)
TRIANGLE_RE = re.compile(
    r"M\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
    r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
    r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+Z"
)


def numeric_values(value: str) -> list[float]:
    return [float(x) for x in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", value)]


def transform_offset(element: ET.Element) -> tuple[float, float]:
    match = MATRIX_RE.search(element.get("transform", ""))
    if not match:
        raise ValueError(f"Unexpected or missing source transform: {element.get('transform')}")
    return tuple(map(float, match.groups()))  # type: ignore[return-value]


def path_segments(d: str, tx: float, ty: float) -> list[tuple[float, float, float, float]]:
    """Approximate source M/C/L connector commands with editable line chords."""
    chunks = re.findall(r"([MLC])\s*([^MLC]+)", d)
    current: tuple[float, float] | None = None
    result: list[tuple[float, float, float, float]] = []
    for command, raw in chunks:
        values = numeric_values(raw)
        if command == "M":
            current = (values[0] + tx, values[1] + ty)
        elif command == "C":
            if current is None or len(values) < 6:
                raise ValueError(f"Unexpected cubic path: {d}")
            p0 = current
            p1 = (values[0] + tx, values[1] + ty)
            p2 = (values[2] + tx, values[3] + ty)
            p3 = (values[4] + tx, values[5] + ty)
            previous = p0
            for i in range(1, CURVE_SEGMENTS + 1):
                t = i / CURVE_SEGMENTS
                u = 1 - t
                point = tuple(
                    u**3 * p0[k] + 3 * u**2 * t * p1[k]
                    + 3 * u * t**2 * p2[k] + t**3 * p3[k]
                    for k in (0, 1)
                )
                result.append((previous[0], previous[1], point[0], point[1]))
                previous = point
            current = p3
        elif command == "L":
            if current is None or len(values) < 2:
                raise ValueError(f"Unexpected line path: {d}")
            for i in range(0, len(values) - 1, 2):
                point = (values[i] + tx, values[i + 1] + ty)
                result.append((current[0], current[1], point[0], point[1]))
                current = point
    if not result:
        raise ValueError(f"No connector segments parsed: {d}")
    return result


def source_connectors(root: ET.Element) -> list[list[tuple[float, float, float, float]]]:
    surface = root.find(f"{SVG_NS}g[@id='surface1']")
    if surface is None:
        raise ValueError("Could not find SVG surface1")
    curves = []
    for path in surface.findall(f".//{SVG_NS}path"):
        style, d = path.get("style", ""), path.get("d", "")
        if "fill:none" not in style or "stroke:rgb(0%,0%,0%)" not in style:
            continue
        if not 80 < len(d) < 200 or "C" not in d:
            continue
        tx, ty = transform_offset(path)
        # Source page 4's diagram connectors occupy the bottom half of the page.
        if 480 <= ty <= 710:
            curves.append(path_segments(d, tx, ty))
    if len(curves) != 20:
        raise ValueError(f"Expected 20 source diagram connectors; found {len(curves)}")
    return curves


def source_straight_connectors(root: ET.Element) -> list[list[tuple[float, float, float, float]]]:
    """Return the three source paths that contain straight L segments only."""
    surface = root.find(f"{SVG_NS}g[@id='surface1']")
    if surface is None:
        raise ValueError("Could not find SVG surface1")
    paths = []
    for path in surface.findall(f".//{SVG_NS}path"):
        style, d = path.get("style", ""), path.get("d", "")
        if "fill:none" not in style or "stroke:rgb(0%,0%,0%)" not in style:
            continue
        if "C" in d or not 50 <= len(d) < 80 or "L" not in d:
            continue
        tx, ty = transform_offset(path)
        if 480 <= ty <= 710:
            paths.append(path_segments(d, tx, ty))
    if len(paths) != 3:
        raise ValueError(f"Expected 3 straight source connectors; found {len(paths)}")
    return paths


def source_arrowheads(root: ET.Element) -> list[tuple[tuple[float, float], ...]]:
    surface = root.find(f"{SVG_NS}g[@id='surface1']")
    assert surface is not None
    triangles = []
    for path in surface.findall(f".//{SVG_NS}path"):
        style, d = path.get("style", ""), path.get("d", "")
        if "stroke:none" not in style or "fill:rgb(0%,0%,0%)" not in style:
            continue
        for match in TRIANGLE_RE.finditer(d):
            values = list(map(float, match.groups()))
            points = tuple((values[i], values[i + 1]) for i in (0, 2, 4))
            if all(90 <= x <= 900 and 480 <= y <= 720 for x, y in points):
                triangles.append(points)
    if len(triangles) != 23:
        raise ValueError(f"Expected 23 source diagram arrowheads; found {len(triangles)}")
    return triangles


def create_line(slide_id: str, object_id: str,
                segment: tuple[float, float, float, float]) -> list[dict]:
    x1, y1, x2, y2 = segment
    dx, dy = x2 - x1, y2 - y1
    return [
        {"createLine": {
            "objectId": object_id,
            "category": "STRAIGHT",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {"width": {"magnitude": BASE_LINE_SIZE_EMU, "unit": "EMU"},
                         "height": {"magnitude": BASE_LINE_SIZE_EMU, "unit": "EMU"}},
                "transform": {
                    "scaleX": dx * EMU_PER_POINT / BASE_LINE_SIZE_EMU,
                    "scaleY": dy * EMU_PER_POINT / BASE_LINE_SIZE_EMU,
                    "translateX": x1 * EMU_PER_POINT,
                    "translateY": y1 * EMU_PER_POINT,
                    "unit": "EMU",
                },
            },
        }},
        {"updateLineProperties": {
            "objectId": object_id,
            "lineProperties": {
                "lineFill": {"solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}},
                "weight": {"magnitude": 2, "unit": "PT"},
                "startArrow": "NONE",
                "endArrow": "NONE",
            },
            "fields": "lineFill,weight,startArrow,endArrow",
        }},
    ]


def create_triangle(slide_id: str, object_id: str,
                    points: tuple[tuple[float, float], ...]) -> list[dict]:
    (b1x, b1y), (tipx, tipy), (b2x, b2y) = points
    bx, by = (b1x + b2x) / 2, (b1y + b2y) / 2
    dx, dy = tipx - bx, tipy - by
    height = math.hypot(dx, dy)
    width = math.hypot(b1x - b2x, b1y - b2y)
    theta = math.atan2(dy, dx) + math.pi / 2
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    return [
        {"createShape": {
            "objectId": object_id,
            "shapeType": "TRIANGLE",
            "elementProperties": {
                "pageObjectId": slide_id,
                "size": {"width": {"magnitude": width, "unit": "PT"},
                         "height": {"magnitude": height, "unit": "PT"}},
                "transform": {
                    "scaleX": cos_t, "scaleY": cos_t,
                    "shearX": -sin_t, "shearY": sin_t,
                    "translateX": tipx - cos_t * width / 2,
                    "translateY": tipy - sin_t * width / 2,
                    "unit": "PT",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": object_id,
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}, "alpha": 1}},
                "outline": {"propertyState": "NOT_RENDERED"},
            },
            "fields": "shapeBackgroundFill,outline.propertyState",
        }},
    ]


def build(svg_path: Path, selected_outputs: set[int] | None = None) -> dict:
    actual_hash = hashlib.sha256(SOURCE_PDF.read_bytes()).hexdigest()
    if actual_hash != EXPECTED_SOURCE_SHA256:
        raise ValueError(f"Fall source PDF checksum changed: {actual_hash}")
    root = ET.parse(svg_path).getroot()
    curves = source_connectors(root)
    straight = source_straight_connectors(root)
    arrows = source_arrowheads(root)
    requests: list[dict] = []
    for output, slide_id in SLIDES.items():
        if selected_outputs is not None and output not in selected_outputs:
            continue
        if output in {17, 18}:
            # Replace the Round 238 curve-only pass with the complete source
            # geometry, including three omitted straight connectors.
            for i, segments in enumerate(curves, 1):
                for j, _ in enumerate(segments, 1):
                    requests.append({"deleteObject": {"objectId": f"r234o{output}_c{i:02d}_s{j:02d}"}})
            for i in range(1, len(arrows) + 1):
                requests.append({"deleteObject": {"objectId": f"r234o{output}_a{i:02d}"}})
        # These are the only native elements replaced. The editable circles,
        # labels, code, legend, target region, and slide title are retained.
        if output not in {17, 18}:
            for suffix in range(FIRST_BROKEN_SOURCE_OBJECT, LAST_BROKEN_SOURCE_OBJECT + 1):
                requests.append({"deleteObject": {"objectId": f"{slide_id}_i{suffix}"}})
        # Google imported one straight connector as a long malformed custom
        # path at object 306. Replace it along with all three PDF line paths.
        requests.append({"deleteObject": {"objectId": f"{slide_id}_i306"}})
        new_ids = []
        for i, segments in enumerate(curves, 1):
            for j, segment in enumerate(segments, 1):
                object_id = f"r234o{output}_c{i:02d}_s{j:02d}"
                new_ids.append(object_id)
                requests.extend(create_line(slide_id, object_id, segment))
        for i, segments in enumerate(straight, 1):
            for j, segment in enumerate(segments, 1):
                object_id = f"r234o{output}_l{i:02d}_s{j:02d}"
                new_ids.append(object_id)
                requests.extend(create_line(slide_id, object_id, segment))
        for i, triangle in enumerate(arrows, 1):
            object_id = f"r234o{output}_a{i:02d}"
            new_ids.append(object_id)
            requests.extend(create_triangle(slide_id, object_id, triangle))
        # Source connectors sit below native nodes, labels, legend, and target
        # region. Moving the new paths behind existing elements preserves that
        # readable overlap order while retaining every source object.
        requests.append({"updatePageElementsZOrder": {
            "pageElementObjectIds": new_ids,
            "operation": "SEND_TO_BACK",
        }})
    return {
        "presentationId": PRESENTATION_ID,
        "round": 234,
        "outputs": list(SLIDES),
        "source_pdf_sha256": actual_hash,
        "connectors": len(curves),
        "straight_connectors": len(straight),
        "arrowheads": len(arrows),
        "replaced_source_object_ids": [
            f"{FIRST_BROKEN_SOURCE_OBJECT}–{LAST_BROKEN_SOURCE_OBJECT}"
        ],
        "requests": requests,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--outputs", type=int, nargs="+",
                        help="subset of outputs 10–18; group writes to stay below API request limits")
    args = parser.parse_args()
    selected = set(args.outputs) if args.outputs else None
    if selected and not selected <= set(SLIDES):
        raise SystemExit(f"Output IDs must be within {min(SLIDES)}–{max(SLIDES)}")
    result = build(args.svg, selected)
    if selected:
        result["outputs"] = sorted(selected)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
