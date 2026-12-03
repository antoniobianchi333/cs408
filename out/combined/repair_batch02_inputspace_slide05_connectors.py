#!/usr/bin/env python3
"""Rebuild the five distorted output-163 connectors as native Slides vectors.

The exact Fall PDF page 5 contains the measured paths and arrowhead vertices.
This generator deletes only the five imported custom paths whose Google
geometry is visibly wrong. It keeps the input points, target region, nodes,
legend, black box, and all text native and unchanged.

Generate requests from the SVG produced from the exact source PDF:

  pdf2svg slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    out/.build/batch-02/round274-output163/source-page5.svg 5
  python3 out/combined/repair_batch02_inputspace_slide05_connectors.py \
    out/.build/batch-02/round274-output163/source-page5.svg \
    > out/.build/batch-02/round274-output163/requests.json

Inspect the live presentation revision and native slide p45 before applying
the emitted revision-guarded requests. The connector lines are sent behind
the existing group and black box to preserve source layering.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p45"
SOURCE_PDF = Path(__file__).resolve().parents[2] / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
EXPECTED_SOURCE_SHA256 = "e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6"
EMU_PER_PT = 12700
BASE_LINE_SIZE_EMU = 3_000_000
CURVE_SEGMENTS = 10
NS = "{http://www.w3.org/2000/svg}"
CONNECTOR_CLIPS = (63, 64, 65, 67, 68)
BROKEN_NATIVE_PATHS = (
    "p45_i351", "p45_i352", "p45_i353", "p45_i355", "p45_i356",
)


def number_pairs(text: str) -> list[float]:
    return [float(x) for x in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", text)]


def path_segments(d: str, tx: float, ty: float) -> list[tuple[float, float, float, float]]:
    """Approximate each M/C/L SVG path by measured, editable straight segments."""
    chunks = re.findall(r"([MLC])\s*([^MLC]+)", d)
    current: tuple[float, float] | None = None
    result: list[tuple[float, float, float, float]] = []
    for command, raw in chunks:
        values = number_pairs(raw)
        if command == "M":
            current = (values[0] + tx, values[1] + ty)
        elif command == "C":
            if current is None or len(values) < 6:
                raise ValueError(f"Unexpected cubic source path: {d}")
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
                raise ValueError(f"Unexpected straight source path: {d}")
            for i in range(0, len(values) - 1, 2):
                point = (values[i] + tx, values[i + 1] + ty)
                result.append((current[0], current[1], point[0], point[1]))
                current = point
    if not result:
        raise ValueError(f"No source segments parsed: {d}")
    return result


def transform_offset(element: ET.Element) -> tuple[float, float]:
    transform = element.get("transform", "")
    m = re.search(
        r"matrix\(\s*1\s*,\s*0\s*,\s*0\s*,\s*1\s*,\s*([-+\d.eE]+)\s*,\s*([-+\d.eE]+)\s*\)",
        transform,
    )
    if not m:
        raise ValueError(f"Unexpected SVG connector transform: {transform}")
    return tuple(map(float, m.groups()))


def source_connectors(root: ET.Element) -> list[tuple[int, list[tuple[float, float, float, float]]]]:
    surface = root.find(f"{NS}g[@id='surface1']")
    if surface is None:
        raise ValueError("Could not find the source SVG surface1")
    result = []
    for clip_id in CONNECTOR_CLIPS:
        group = surface.find(f"{NS}g[@clip-path='url(#clip{clip_id})']")
        path = group.find(f"{NS}path") if group is not None else None
        if path is None:
            raise ValueError(f"Could not find the measured connector at clip{clip_id}")
        tx, ty = transform_offset(path)
        result.append((clip_id, path_segments(path.get("d", ""), tx, ty)))
    return result


def source_arrowheads(root: ET.Element) -> list[tuple[tuple[float, float], ...]]:
    """Select the five black arrowheads paired with clips 63–65, 67, and 68."""
    surface = root.find(f"{NS}g[@id='surface1']")
    if surface is None:
        raise ValueError("Could not find the source SVG surface1")
    pattern = re.compile(
        r"M\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
        r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
        r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+Z"
    )
    triangles = []
    for path in surface.findall(f".//{NS}path"):
        style = path.get("style", "")
        if "stroke:none" not in style or "fill:rgb(0%,0%,0%)" not in style:
            continue
        m = pattern.search(path.get("d", ""))
        if not m:
            continue
        values = list(map(float, m.groups()))
        points = tuple((values[i], values[i + 1]) for i in (0, 2, 4))
        # These five arrowheads are immediately to the left of the right-hand
        # target states. The sixth nearby source arrow belongs to a node hidden
        # behind the black box and is not one of the visible missing heads.
        cx = sum(p[0] for p in points) / 3
        cy = sum(p[1] for p in points) / 3
        if 740 <= cx <= 830 and 500 <= cy <= 670:
            triangles.append(points)
    if len(triangles) != 5:
        raise ValueError(f"Expected five visible source arrowheads; found {len(triangles)}")
    return triangles


def create_line(object_id: str, segment: tuple[float, float, float, float]) -> list[dict]:
    x1, y1, x2, y2 = segment
    dx, dy = x2 - x1, y2 - y1
    return [
        {"createLine": {
            "objectId": object_id,
            "category": "STRAIGHT",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
                "size": {"width": {"magnitude": BASE_LINE_SIZE_EMU, "unit": "EMU"},
                         "height": {"magnitude": BASE_LINE_SIZE_EMU, "unit": "EMU"}},
                "transform": {
                    "scaleX": dx * EMU_PER_PT / BASE_LINE_SIZE_EMU,
                    "scaleY": dy * EMU_PER_PT / BASE_LINE_SIZE_EMU,
                    "translateX": x1 * EMU_PER_PT,
                    "translateY": y1 * EMU_PER_PT,
                    "unit": "EMU",
                },
            },
        }},
        {"updateLineProperties": {
            "objectId": object_id,
            "lineProperties": {
                "lineFill": {"solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}},
                "weight": {"magnitude": 2, "unit": "PT"},
                "startArrow": "NONE", "endArrow": "NONE",
            },
            "fields": "lineFill,weight,startArrow,endArrow",
        }},
    ]


def create_triangle(index: int, points: tuple[tuple[float, float], ...]) -> list[dict]:
    (b1x, b1y), (tipx, tipy), (b2x, b2y) = points
    bx, by = (b1x + b2x) / 2, (b1y + b2y) / 2
    dx, dy = tipx - bx, tipy - by
    height = math.hypot(dx, dy)
    width = math.hypot(b1x - b2x, b1y - b2y)
    theta = math.atan2(dy, dx) + math.pi / 2
    cos_t, sin_t = math.cos(theta), math.sin(theta)
    object_id = f"r274o163_arrow{index:02d}"
    return [
        {"createShape": {
            "objectId": object_id, "shapeType": "TRIANGLE",
            "elementProperties": {
                "pageObjectId": SLIDE_ID,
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


def build(svg_path: Path) -> list[dict]:
    source_sha = hashlib.sha256(SOURCE_PDF.read_bytes()).hexdigest()
    if source_sha != EXPECTED_SOURCE_SHA256:
        raise ValueError(f"Exact Fall PDF SHA256 mismatch: {source_sha}")
    root = ET.parse(svg_path).getroot()
    paths = source_connectors(root)
    triangles = source_arrowheads(root)
    if len(paths) != 5:
        raise ValueError(f"Expected five source connectors; found {len(paths)}")

    requests: list[dict] = []
    for object_id in BROKEN_NATIVE_PATHS:
        requests.append({"deleteObject": {"objectId": object_id}})

    new_ids: list[str] = []
    for clip_id, segments in paths:
        for index, segment in enumerate(segments, 1):
            object_id = f"r274o163_c{clip_id}_s{index:02d}"
            new_ids.append(object_id)
            requests.extend(create_line(object_id, segment))
    for index, triangle in enumerate(triangles, 1):
        object_id = f"r274o163_arrow{index:02d}"
        new_ids.append(object_id)
        requests.extend(create_triangle(index, triangle))
    requests.append({"updatePageElementsZOrder": {
        "pageElementObjectIds": new_ids, "operation": "SEND_TO_BACK",
    }})
    return requests


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: repair_batch02_inputspace_slide05_connectors.py source-page5.svg")
    print(json.dumps(build(Path(sys.argv[1])), separators=(",", ":")))
