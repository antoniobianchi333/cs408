#!/usr/bin/env python3
"""Render clean static Scientific Method build states from the exact Fall PDF.

The converted source used large rectangular masks over a full-page diagram crop.
Those masks erased unrelated strokes where Keynote build objects overlapped.
This repair removes only the exact PDF SVG layers belonging to future build
groups. It leaves the native Google title and slide order untouched; the seven
diagram PNGs are intended for guarded native ``replaceImage`` edits on outputs
240–246 in the existing WIP.

All generated files belong under ignored ``out/.build/``.
"""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import subprocess
from pathlib import Path

from lxml import etree
from PIL import Image

SVG_NS = "http://www.w3.org/2000/svg"
NS = {"svg": SVG_NS}

EXPECTED_SOURCE_PDF_SHA256 = (
    "8926277856f81e65f5d6793af3b6ee24b39f4f9ffa01528b84c3ceebf0ed4412"
)
SOURCE_FILENAME = "02-408st-fault-error-failure.key"
SOURCE_KEYNOTE_SLIDE = "101"
SOURCE_PDF_PAGE = "73"
OUTPUT_SLIDES = range(240, 247)
EXPECTED_SURFACE_CHILDREN = 46
PAGE_WIDTH_PT = 1024
PAGE_HEIGHT_PT = 768
DIAGRAM_TOP_PT = 160
RENDER_WIDTH_PX = 2048

# SVG surface1 child indices identified by matching the rendered PDF layers to
# Keynote drawable IDs and the decoded build sequence in the batch map:
#   1: 1444373 + 1544060  (upper arc; conjectured-final-states label)
#   2: 1442462 + 1544062  (Head -> Test 1 arrow; Test 1 label)
#   3: 1440398 + 1544063  (Test 1 -> conjecture arrow; first black node)
#   4: 1440287            (conjecture -> Head arrow)
#   5: 1444498 + 1544064  (Head -> Test 2 outer arrow; Test 2 label)
#   6: 1442715 + 1544061  (Test 2 -> black node arrow; second black node)
#   7: 1442554            (remaining diagonal arrow)
# Paired path/stroke and arrowhead layers are kept together. Text layers and
# dots are grouped with their decoded appearance events.
DYNAMIC_LAYERS = {
    1: set(range(9, 18)) | {42, 43},
    2: set(range(5, 8)) | {30, 31},
    3: {25, 26, 36},
    4: {27, 28},
    5: set(range(38, 41)) | {44, 45},
    6: {34, 35, 41},
    7: {32, 33},
}


def read_map(path: Path) -> dict[int, dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))
    selected = {
        int(row["output_slide"]): row
        for row in rows
        if int(row["output_slide"]) in OUTPUT_SLIDES
    }
    if set(selected) != set(OUTPUT_SLIDES):
        raise ValueError("map must include exactly outputs 240–246")
    expected_chunks = [
        "1544473;1544060",
        "1442453;1544062",
        "1440291;1544063",
        "1440287",
        "1444498;1544064",
        "1442715;1544061",
        "1442554",
    ]
    for state, output in enumerate(OUTPUT_SLIDES, start=1):
        row = selected[output]
        expected = {
            "row_type": "source_build_state",
            "source_filename": SOURCE_FILENAME,
            "source_keynote_slide_order": SOURCE_KEYNOTE_SLIDE,
            "source_pdf_page": SOURCE_PDF_PAGE,
            "source_build_state": f"{state}/7",
            "source_build_chunk_ids": expected_chunks[state - 1],
        }
        for key, value in expected.items():
            if row.get(key) != value:
                raise ValueError(
                    f"output {output}: expected {key}={value!r}, "
                    f"found {row.get(key)!r}"
                )
    return selected


def extract_source_svg(reference_pdf: Path, work_dir: Path) -> Path:
    digest = hashlib.sha256(reference_pdf.read_bytes()).hexdigest()
    if digest != EXPECTED_SOURCE_PDF_SHA256:
        raise ValueError(f"unexpected Fall PDF revision: SHA256 {digest}")
    work_dir.mkdir(parents=True, exist_ok=True)
    prefix = work_dir / "source-page73"
    subprocess.run(
        [
            "pdftocairo", "-f", SOURCE_PDF_PAGE, "-l", SOURCE_PDF_PAGE,
            "-svg", str(reference_pdf), str(prefix),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    candidates = [prefix, prefix.with_suffix(".svg"), Path(f"{prefix}-73.svg")]
    candidates.extend(sorted(work_dir.glob("source-page73*.svg")))
    svg_path = next((path for path in candidates if path.is_file()), None)
    if svg_path is None:
        raise FileNotFoundError("pdftocairo did not produce the page 73 SVG")
    root = etree.parse(str(svg_path)).getroot()
    if (root.get("width"), root.get("height"), root.get("viewBox")) != (
        "1024pt", "768pt", "0 0 1024 768"
    ):
        raise ValueError("unexpected exact PDF SVG dimensions")
    surfaces = root.xpath(".//svg:g[@id='surface1']", namespaces=NS)
    if len(surfaces) != 1:
        raise ValueError(f"expected one surface1 group, found {len(surfaces)}")
    if len(surfaces[0]) != EXPECTED_SURFACE_CHILDREN:
        raise ValueError(
            f"expected {EXPECTED_SURFACE_CHILDREN} vector layers, "
            f"found {len(surfaces[0])}; review the source revision"
        )
    return svg_path


def render_states(reference_pdf: Path, work_dir: Path) -> dict[int, Path]:
    map_rows = read_map(Path("out/combined/final-batches/batch-01-round39-expanded-map.csv"))
    source_svg = extract_source_svg(reference_pdf, work_dir)
    source_tree = etree.parse(str(source_svg))
    crop_y = round(DIAGRAM_TOP_PT * RENDER_WIDTH_PX / PAGE_WIDTH_PT)
    full_height = round(PAGE_HEIGHT_PT * RENDER_WIDTH_PX / PAGE_WIDTH_PT)
    outputs: dict[int, Path] = {}

    for state, output in enumerate(OUTPUT_SLIDES, start=1):
        tree = copy.deepcopy(source_tree)
        surface = tree.getroot().xpath(".//svg:g[@id='surface1']", namespaces=NS)[0]
        original = list(surface)
        future_layers = set().union(
            *(DYNAMIC_LAYERS[group] for group in range(state + 1, 8))
        )
        for layer in sorted(future_layers, reverse=True):
            surface.remove(original[layer])

        svg_path = work_dir / f"output-{output}.svg"
        page_png = work_dir / f"output-{output}-page.png"
        diagram_png = work_dir / f"output-{output}-diagram.png"
        tree.write(
            str(svg_path), encoding="UTF-8", xml_declaration=True, standalone=True
        )
        subprocess.run(
            [
                "inkscape", str(svg_path), f"--export-filename={page_png}",
                f"--export-width={RENDER_WIDTH_PX}",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        with Image.open(page_png) as page:
            if page.size != (RENDER_WIDTH_PX, full_height):
                raise ValueError(f"output {output}: unexpected render size {page.size}")
            page.crop((0, crop_y, RENDER_WIDTH_PX, full_height)).save(
                diagram_png, format="PNG", optimize=True
            )
        with Image.open(diagram_png) as diagram:
            if diagram.size != (2048, 1216):
                raise ValueError(
                    f"output {output}: unexpected diagram crop size {diagram.size}"
                )
        outputs[output] = diagram_png
        print(
            f"output {output}: state {state}/7, "
            f"chunks {map_rows[output]['source_build_chunk_ids']}, "
            f"future SVG layers removed {sorted(future_layers)}"
        )
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reference-pdf", type=Path,
        default=Path("slides/f26-pdfs/02-408st-fault-error-failure.pdf"),
    )
    parser.add_argument(
        "--output-dir", type=Path, required=True,
        help="ignored out/.build directory for source SVG and generated images",
    )
    args = parser.parse_args()
    outputs = render_states(args.reference_pdf, args.output_dir)
    print(f"rendered {len(outputs)} mapped static states")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
