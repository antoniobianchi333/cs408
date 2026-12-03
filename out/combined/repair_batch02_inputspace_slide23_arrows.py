#!/usr/bin/env python3
"""Build and apply the exact-source arrow-layer repair for output 250.

Input Space source slide 23 is a single static state. Google import turned its
19 curved custom arrow strokes into malformed shapes and omitted the heads.
This script extracts only the 19 strokes and 19 arrowheads from exact Fall PDF
page 23, then emits revision-guarded requests to hide the 19 broken nested
shapes and place a transparent overlay above the black-box panel but beneath
the native diagram group. Text, labels, class partitions, dots, and nodes stay
editable.

Use ``asset`` to create the SVG/PNG under ignored ``out/.build``. Use
``requests`` to emit Google Slides API JSON. Re-read the live presentation
revision before writing and pass the generated PNG through ``image_uris``.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import re
import subprocess
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
BUILD = ROOT / "out/.build/batch-02/round290-inputspace-slide23"
SVG_NS = "http://www.w3.org/2000/svg"
NS = {"svg": SVG_NS}
PDF_PAGE = 23
ARROW_TOP = 480.0
EXPECTED = 19
PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE = "p63"
ARROW_IDS = tuple(f"p63_i{n}" for n in range(862, 881))
PNG = BUILD / "input-space-slide23-arrow-overlay.png"


def normalized_style(path: etree._Element) -> str:
    return "".join((path.get("style") or "").split()).lower()


def is_arrow_stroke(path: etree._Element) -> bool:
    style = normalized_style(path)
    data = path.get("d", "")
    transform = path.get("transform", "")
    match = re.fullmatch(
        r"matrix\([^,]+,[^,]+,[^,]+,[^,]+,([^,]+),([^)]+)\)", transform
    )
    return bool(
        "fill:none" in style
        and "stroke:rgb(0%,0%,0%)" in style
        and "z" not in data.lower()
        and ("c" in data.lower() or "l" in data.lower())
        and match
        and float(match.group(2)) >= ARROW_TOP
    )


def is_arrowhead(path: etree._Element) -> bool:
    style = normalized_style(path)
    data = path.get("d", "")
    return bool(
        "fill:rgb(0%,0%,0%)" in style
        and "stroke:none" in style
        and "z" in data.lower()
        and "c" not in data.lower()
        and len(re.findall(r"\bL\b", data)) >= 2
    )


def run(args: list[str], *, env: dict[str, str] | None = None) -> None:
    subprocess.run(args, check=True, capture_output=True, text=True, env=env)


def build_asset() -> Path:
    BUILD.mkdir(parents=True, exist_ok=True)
    svg_path = BUILD / "input-space-slide23-arrow-overlay.svg"
    source_svg = BUILD / "source-svg/page23"
    if not source_svg.exists():
        source_svg.parent.mkdir(parents=True, exist_ok=True)
        run([
            "pdftocairo", "-f", str(PDF_PAGE), "-l", str(PDF_PAGE), "-svg",
            str(REFERENCE), str(source_svg.with_suffix("")),
        ])
    source = etree.parse(str(source_svg)).getroot()
    if source.get("viewBox", "").split() != ["0", "0", "1024", "768"]:
        raise ValueError("Exact Fall PDF page 23 has an unexpected SVG viewBox")
    surfaces = source.xpath('//svg:g[@id="surface1"]', namespaces=NS)
    if len(surfaces) != 1:
        raise ValueError("Exact Fall PDF page 23 has no unique SVG surface")

    selected: list[etree._Element] = []
    stroke_count = head_count = 0
    for child in surfaces[0]:
        if child.tag == f"{{{SVG_NS}}}path" and is_arrowhead(child):
            selected.append(copy.deepcopy(child))
            head_count += 1
            continue
        paths = (
            child.xpath(".//svg:path", namespaces=NS)
            if child.tag == f"{{{SVG_NS}}}g"
            else [child] if child.tag == f"{{{SVG_NS}}}path" else []
        )
        matching = [path for path in paths if is_arrow_stroke(path)]
        if matching:
            if len(matching) != 1:
                raise ValueError("An arrow wrapper contains multiple stroke paths")
            selected.append(copy.deepcopy(child))
            stroke_count += 1
    if (stroke_count, head_count) != (EXPECTED, EXPECTED):
        raise ValueError(
            f"Expected 19 arrow strokes and 19 heads; found {stroke_count}/{head_count}"
        )

    overlay = etree.Element(
        f"{{{SVG_NS}}}svg",
        nsmap={None: SVG_NS},
        width="960pt",
        height="270pt",
        viewBox=f"0 {ARROW_TOP:g} 1024 {768 - ARROW_TOP:g}",
        version="1.2",
        preserveAspectRatio="xMidYMid meet",
    )
    definitions = source.find(f"{{{SVG_NS}}}defs")
    if definitions is not None:
        overlay.append(copy.deepcopy(definitions))
    for element in selected:
        overlay.append(element)
    etree.ElementTree(overlay).write(
        str(svg_path), xml_declaration=True, encoding="UTF-8"
    )
    env = os.environ.copy()
    env["INKSCAPE_PROFILE_DIR"] = str(BUILD / "inkscape-profile")
    run([
        "inkscape", str(svg_path), "--export-type=png",
        f"--export-filename={PNG}", "--export-width=2880",
    ], env=env)
    if not PNG.is_file() or PNG.stat().st_size < 1000:
        raise ValueError("The transparent exact-source arrow PNG is missing")
    return PNG


def repair_requests() -> list[dict]:
    requests: list[dict] = []
    for object_id in ARROW_IDS:
        requests.append({"updateShapeProperties": {
            "objectId": object_id,
            "shapeProperties": {"outline": {"propertyState": "NOT_RENDERED"}},
            "fields": "outline.propertyState",
        }})
    image_id = "r290o250arrows"
    requests.append({"createImage": {
        "objectId": image_id,
        "url": str(PNG),
        "elementProperties": {
            "pageObjectId": SLIDE,
            "size": {
                "width": {"magnitude": 960, "unit": "PT"},
                "height": {"magnitude": 270, "unit": "PT"},
            },
            "transform": {
                "scaleX": 1,
                "scaleY": 1,
                "translateX": 0,
                "translateY": 450,
                "unit": "PT",
            },
        },
    }})
    # The top-level order is title, body, black-box panel, box text, then the
    # editable diagram group. Move the arrow layer above the panel but behind
    # its label and the group of native input/output points.
    for _ in range(20):
        requests.append({"updatePageElementsZOrder": {
            "pageElementObjectIds": [image_id],
            "operation": "SEND_BACKWARD",
        }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("asset", "requests"))
    args = parser.parse_args()
    if args.mode == "asset":
        print(build_asset())
        return
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "slideObjectId": SLIDE,
        "image_uris": str(PNG),
        "requests": repair_requests(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
