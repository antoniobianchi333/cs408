#!/usr/bin/env python3
"""Build an exact-source arrow overlay and native repair requests for slide 22.

Outputs 240–249 are the ten cumulative states for Input Space source slide 22.
The Google Slides import malformed the 23 editable custom arrow paths. This
script extracts only those 23 strokes and their 23 arrowheads from exact Fall
PDF page 22, then emits requests to hide the malformed imported strokes and
place a transparent overlay between the black-box panel and editable labels.
Every other diagram object and all slide text remain native/editable.

Use the `asset` mode to create SVG/PNG under ignored out/.build/. Use `requests`
to print one selected phase as Google Slides API JSON. Re-read the native deck
revision before any write; apply the requests through the connected Slides
tool with `image_uris` set to the generated absolute PNG path.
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
BUILD = ROOT / "out/.build/batch-02/round289-inputspace-slide22"
SVG_NS = "http://www.w3.org/2000/svg"
NS = {"svg": SVG_NS}
PDF_PAGE = 22
ARROW_TOP = 480.0
EXPECTED = 23
PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
CLONE_PREFIX = "SLIDES_API1407402472_"
SOURCE_SLIDE = "p62"
CLONE_SLIDES = {n: f"r188o{n}" for n in range(240, 249)}
PNG = BUILD / "input-space-slide22-arrow-overlay.png"


def normalized_style(path: etree._Element) -> str:
    return "".join((path.get("style") or "").split()).lower()


def is_arrow_stroke(path: etree._Element) -> bool:
    style = normalized_style(path)
    data = path.get("d", "")
    transform = path.get("transform", "")
    match = re.fullmatch(
        r"matrix\([^,]+,[^,]+,[^,]+,[^,]+,([^,]+),([^\)]+)\)", transform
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
    svg_path = BUILD / "input-space-slide22-arrow-overlay.svg"
    source_svg = BUILD / "source-svg/page22.svg"
    if not source_svg.exists():
        source_svg.parent.mkdir(parents=True, exist_ok=True)
        run([
            "pdftocairo", "-f", str(PDF_PAGE), "-l", str(PDF_PAGE), "-svg",
            str(REFERENCE), str(source_svg.with_suffix("")),
        ])
    source = etree.parse(str(source_svg)).getroot()
    if source.get("viewBox", "").split() != ["0", "0", "1024", "768"]:
        raise ValueError("Exact Fall PDF page 22 has an unexpected SVG viewBox")
    surfaces = source.xpath('//svg:g[@id="surface1"]', namespaces=NS)
    if len(surfaces) != 1:
        raise ValueError("Exact Fall PDF page 22 has no unique SVG surface")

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
            f"Expected 23 arrow strokes and 23 heads; found {stroke_count}/{head_count}"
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


def slide_and_arrow_ids(output: int) -> tuple[str, list[str]]:
    if output == 249:
        return SOURCE_SLIDE, [
            *(f"p62_i{n}" for n in range(745, 767)), "p62_i768"
        ]
    if output not in CLONE_SLIDES:
        raise ValueError(f"Unexpected output slide: {output}")
    base = (output - 240) * 104
    return CLONE_SLIDES[output], [
        *(f"{CLONE_PREFIX}{n}" for n in range(base + 41, base + 63)),
        f"{CLONE_PREFIX}{base + 64}",
    ]


def repair_requests(outputs: tuple[int, ...]) -> list[dict]:
    requests: list[dict] = []
    for output in outputs:
        slide_id, arrow_ids = slide_and_arrow_ids(output)
        for arrow_id in arrow_ids:
            requests.append({"updateShapeProperties": {
                "objectId": arrow_id,
                "shapeProperties": {"outline": {"propertyState": "NOT_RENDERED"}},
                "fields": "outline.propertyState",
            }})
        image_id = f"r289o{output}arrows"
        requests.append({"createImage": {
            "objectId": image_id,
            "url": str(PNG),
            "elementProperties": {
                "pageObjectId": slide_id,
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
        for _ in range(17):
            requests.append({"updatePageElementsZOrder": {
                "pageElementObjectIds": [image_id],
                "operation": "SEND_BACKWARD",
            }})
        # The native slide has title, body, then the black-box panel. After
        # creating at the front, 17 SEND_BACKWARD operations reach the back;
        # three BRING_FORWARD operations put the image just above the panel,
        # below editable labels, dots, partition lines, and box text.
        for _ in range(3):
            requests.append({"updatePageElementsZOrder": {
                "pageElementObjectIds": [image_id],
                "operation": "BRING_FORWARD",
            }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("asset", "requests"))
    parser.add_argument("--outputs", default="240-249",
                        help="Inclusive range such as 249-249 or 240-249")
    args = parser.parse_args()
    if args.mode == "asset":
        print(build_asset())
        return
    if "-" in args.outputs:
        first_text, last_text = args.outputs.split("-", 1)
    else:
        first_text = last_text = args.outputs
    outputs = tuple(range(int(first_text), int(last_text) + 1))
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "outputs": outputs,
        "image_uris": str(PNG),
        "requests": repair_requests(outputs),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
