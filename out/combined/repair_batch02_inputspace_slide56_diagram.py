#!/usr/bin/env python3
"""Prepare a source-exact diagram-region overlay for Batch 2 outputs 348–350.

The full native readback showed that the imported nested SUT diagram group
renders with crossing/misrouted paths in the Google PDF, although the exact
Fall PDF page is clean. The title and recap text stay editable. This repair
replaces only the lower diagram region with a crop from the exact Fall PDF,
which also masks the faulty imported paths. The crop is kept under ignored
out/.build; this script emits a local-image createImage request and makes no
Drive calls.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SOURCE_PDF = ROOT / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
BUILD = ROOT / "out/.build/batch-02/round229-slide56"
SOURCE_PNG = BUILD / "source-51.png"
DIAGRAM_PNG = BUILD / "diagram-region-fall-page51.png"
PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDES = ("r168o348", "r168o349", "p91")
ELEMENT_PREFIXES = ("r168o348i", "r168o349i", "p91_i")
DIAGRAM_ELEMENT_SUFFIXES = tuple(range(1591, 1597)) + tuple(range(1691, 1699))

# The deck page is exactly 1024×768 pt. At 150 dpi the rendered source page is
# 2134×1600 px. Cropping from y=916px gives a 684px-tall lower diagram region;
# its aspect ratio matches a 1024×328.32pt image spanning to the bottom edge.
TOP_PX = 916
WIDTH_EMU = 13_004_800
HEIGHT_EMU = 4_169_664
TOP_EMU = 5_583_936


def prepare() -> Path:
    BUILD.mkdir(parents=True, exist_ok=True)
    if not SOURCE_PNG.exists():
        subprocess.run(
            ["pdftoppm", "-f", "51", "-l", "51", "-png", "-r", "150", str(SOURCE_PDF), str(BUILD / "source")],
            check=True,
        )
    with Image.open(SOURCE_PNG) as im:
        if im.size != (2134, 1600):
            raise ValueError(f"Expected 2134×1600 source page, got {im.size}")
        crop = im.convert("RGB").crop((0, TOP_PX, im.width, im.height))
        crop.save(DIAGRAM_PNG, format="PNG", optimize=True)
    return DIAGRAM_PNG


def cleanup_requests() -> list[dict]:
    # Keep title, body copy, and title rule (1588–1590) editable. Delete only
    # the malformed native diagram objects after the source-exact picture is
    # present above them.
    return [
        {"deleteObject": {"objectId": f"{prefix}{suffix}"}}
        for prefix in ELEMENT_PREFIXES
        for suffix in DIAGRAM_ELEMENT_SUFFIXES
    ]


def requests() -> list[dict]:
    image_path = str(DIAGRAM_PNG.resolve())
    out = []
    for i, slide in enumerate(SLIDES, start=1):
        out.append({"createImage": {
            "objectId": f"b2r229_slide56_diagram_{i}",
            "url": image_path,
            "elementProperties": {
                "pageObjectId": slide,
                "size": {
                    "width": {"magnitude": WIDTH_EMU, "unit": "EMU"},
                    "height": {"magnitude": HEIGHT_EMU, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1,
                    "translateX": 0, "translateY": TOP_EMU, "unit": "EMU",
                },
            },
        }})
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "requests", "cleanup"))
    parser.add_argument("--revision", help="Fresh revision ID read immediately before the repair write")
    args = parser.parse_args()
    image = prepare()
    if args.phase == "prepare":
        print(json.dumps({"image": str(image.resolve()), "bytes": image.stat().st_size}))
        return
    if not args.revision:
        parser.error("requests phase requires --revision from a fresh native read")
    print(json.dumps({
        "presentationId": PRESENTATION_ID,
        "requiredRevisionId": args.revision,
        "image_uris": [str(image.resolve())] * len(SLIDES) if args.phase == "requests" else [],
        "requests": requests() if args.phase == "requests" else cleanup_requests(),
    }, indent=2))


if __name__ == "__main__":
    main()
