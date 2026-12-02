#!/usr/bin/env python3
"""Generate native Slides requests to repair Batch 2 output 254.

The Google import flattened 18 Keynote connector paths into distorted short
custom shapes. This generator reads those 18 paths and their arrowhead vectors
from the exact Fall PDF page 26 SVG, deletes only the broken paths, and
recreates each cubic as editable straight-line chords plus an editable native
triangle. It also widens the three editable b1/b2/b3 labels so the subscripts
stay on the same visual line. The surrounding diagram, all text, and slide
order remain native and intact.

Run pdf2svg first (or use the existing ignored build artifact):
  pdf2svg slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    out/.build/batch-02/round192-slide26-review/source-page26.svg 26
  python3 out/combined/repair_batch02_inputspace_slide26_native.py \
    out/.build/batch-02/round192-slide26-review/source-page26.svg

The script prints one JSON array for a revision-guarded batchUpdate. Inspect
the live presentation revision and slide p67 before applying it.
"""
from __future__ import annotations

import json
import hashlib
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p67"
SOURCE_PDF = Path(__file__).resolve().parents[2] / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
EXPECTED_SOURCE_SHA256 = "e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6"
EMU_PER_PT = 12700
BASE_LINE_SIZE_EMU = 3_000_000
CURVE_SEGMENTS = 10
PURPLE = {"red": 0.48235294, "green": 0.21568628, "blue": 0.5019608}
NS = "{http://www.w3.org/2000/svg}"


def number_pairs(text: str) -> list[float]:
    return [float(x) for x in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?", text)]


def path_segments(d: str, tx: float, ty: float) -> list[tuple[float, float, float, float]]:
    """Return straight segments approximating a translated M/C/L SVG path."""
    chunks = re.findall(r"([MLC])\s*([^MLC]+)", d)
    current: tuple[float, float] | None = None
    result: list[tuple[float, float, float, float]] = []
    for command, raw in chunks:
        values = number_pairs(raw)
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
            # SVG L may contain multiple coordinate pairs.
            for i in range(0, len(values) - 1, 2):
                point = (values[i] + tx, values[i + 1] + ty)
                result.append((current[0], current[1], point[0], point[1]))
                current = point
    if not result:
        raise ValueError(f"No path segments parsed: {d}")
    return result


def arrow_paths(root: ET.Element) -> list[tuple[int, list[tuple[float, float, float, float]]]]:
    surface = root.find(f"{NS}g[@id='surface1']")
    if surface is None:
        raise ValueError("Could not find SVG surface1")
    paths = []
    for clip_id in range(55, 74):
        group = surface.find(f"{NS}g[@clip-path='url(#clip{clip_id})']")
        if group is None:
            raise ValueError(f"Could not find source connector clip{clip_id}")
        path = group.find(f"{NS}path")
        if path is None:
            raise ValueError(f"No connector path in clip{clip_id}")
        transform = path.get("transform", "")
        m = re.search(r"matrix\(\s*1\s*,\s*0\s*,\s*0\s*,\s*1\s*,\s*([-+\d.eE]+)\s*,\s*([-+\d.eE]+)\s*\)", transform)
        if not m:
            raise ValueError(f"Unexpected connector transform: {transform}")
        tx, ty = map(float, m.groups())
        paths.append((clip_id, path_segments(path.get("d", ""), tx, ty)))
    return paths


def arrowhead_triangles(root: ET.Element) -> list[tuple[tuple[float, float], ...]]:
    surface = root.find(f"{NS}g[@id='surface1']")
    assert surface is not None
    triangles = []
    pattern = re.compile(
        r"M\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
        r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+"
        r"L\s*([-+\d.eE]+)\s+([-+\d.eE]+)\s+Z"
    )
    for path in surface.findall(f".//{NS}path"):
        style = path.get("style", "")
        if "stroke:none" not in style or "fill:rgb(0%,0%,0%)" not in style:
            continue
        m = pattern.search(path.get("d", ""))
        if not m:
            continue
        values = list(map(float, m.groups()))
        points = tuple((values[i], values[i + 1]) for i in (0, 2, 4))
        if all(320 <= x <= 880 and 480 <= y <= 710 for x, y in points):
            triangles.append(points)
    if len(triangles) != 19:
        raise ValueError(f"Expected 19 diagram arrowheads in source SVG; found {len(triangles)}")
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
    object_id = f"r192o254_arrow{index:02d}"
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
    actual_source_sha256 = hashlib.sha256(SOURCE_PDF.read_bytes()).hexdigest()
    if actual_source_sha256 != EXPECTED_SOURCE_SHA256:
        raise ValueError(
            "Exact Fall source PDF checksum changed: "
            f"expected {EXPECTED_SOURCE_SHA256}, got {actual_source_sha256}"
        )
    root = ET.parse(svg_path).getroot()
    paths = arrow_paths(root)
    triangles = arrowhead_triangles(root)
    if len(paths) != 19:
        raise ValueError(f"Expected 19 connector paths; found {len(paths)}")
    requests: list[dict] = []
    for i in range(1, 19):
        requests.append({"deleteObject": {"objectId": f"p67_i{1310 + i}"}})
    for i, (clip_id, segments) in enumerate(paths, 1):
        for j, segment in enumerate(segments, 1):
            requests.extend(create_line(f"r192o254_c{clip_id}_s{j:02d}", segment))
    for i, triangle in enumerate(triangles, 1):
        requests.extend(create_triangle(i, triangle))
    # Keep the original node/region group above the new connector network so
    # the circles remain on top of each connector as in the source drawing.
    requests.append({"updatePageElementsZOrder": {
        "pageElementObjectIds": ["p67_i1271"], "operation": "BRING_TO_FRONT",
    }})
    # The three purple labels wrapped their subscript into a second line in
    # the narrow import boxes. Widen to 72 pt about each existing center.
    for i, object_id in enumerate(("p67_i1367", "p67_i1368", "p67_i1369")):
        old_left = (2235960, 2423880, 2064240)[i]
        old_width = 3_000_000 * 0.14772
        new_width = 3_000_000 * 0.3048
        new_left = old_left + (old_width - new_width) / 2
        requests.append({"updatePageElementTransform": {
            "objectId": object_id, "applyMode": "ABSOLUTE",
            "transform": {"scaleX": 0.3048, "scaleY": 0.3054,
                          "translateX": new_left, "translateY":
                          (5885280, 7298640, 8049600)[i], "unit": "EMU"},
        }})
        requests.append({"updateTextStyle": {
            "objectId": object_id, "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 28, "unit": "PT"},
                      "bold": True, "foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
            "fields": "fontFamily,fontSize,bold,foregroundColor",
        }})
        requests.append({"updateTextStyle": {
            "objectId": object_id, "textRange": {"type": "FIXED_RANGE", "startIndex": 1, "endIndex": 2},
            "style": {"baselineOffset": "SUBSCRIPT"}, "fields": "baselineOffset",
        }})
        requests.append({"updateParagraphStyle": {
            "objectId": object_id, "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }})
    requests.extend(callout_requests())
    return requests


def callout_requests() -> list[dict]:
    """Restore the question text's -13 degree source angle and mixed bold."""
    return [
        {"updateTextStyle": {
            "objectId": "p67_i1371", "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 32, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }},
        {"updateTextStyle": {
            "objectId": "p67_i1371", "textRange": {"type": "FIXED_RANGE", "startIndex": 37, "endIndex": 40},
            "style": {"bold": True}, "fields": "bold",
        }},
        {"updateParagraphStyle": {
            "objectId": "p67_i1371", "textRange": {"type": "ALL"},
            "style": {"alignment": "CENTER"}, "fields": "alignment",
        }},
        {"updatePageElementTransform": {
            "objectId": "p67_i1371", "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 1.5619931635, "scaleY": 0.4450142960,
                "shearX": 0.1027396455, "shearY": -0.3606145362,
                "translateX": 7835400, "translateY": 3230280, "unit": "EMU",
            },
        }},
    ]


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--callout-only":
        output = callout_requests()
    elif len(sys.argv) == 2:
        output = build(Path(sys.argv[1]))
    else:
        raise SystemExit(f"Usage: {sys.argv[0]} page26.svg | --callout-only")
    print(json.dumps(output, separators=(",", ":")))
