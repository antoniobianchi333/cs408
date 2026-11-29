#!/usr/bin/env python3
"""Render exact PDF vector layers for RIPR builds and replace PPTX crop images.

Run after build-state expansion. Future vector layers are removed in decoded
Keynote order, retaining intersecting static strokes. Only picture 655 on
outputs 210–216 is replaced; titles, notes, and slide order remain unchanged.
Write all generated files under ignored out/.build/.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import posixpath
import subprocess
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree
from PIL import Image

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
SVG_NS = "http://www.w3.org/2000/svg"
NS = {"p": P, "a": A, "r": R, "rel": REL, "ct": CT}

EXPECTED_SOURCE_PDF_SHA256 = "8926277856f81e65f5d6793af3b6ee24b39f4f9ffa01528b84c3ceebf0ed4412"
SOURCE_FILENAME = "02-408st-fault-error-failure.key"
SOURCE_KEYNOTE_SLIDE = "90"
SOURCE_PDF_PAGE = "65"
PICTURE_SHAPE_ID = "655"
OUTPUT_SLIDES = range(210, 217)
EXPECTED_SLIDE_COUNT = 272
EXPECTED_SURFACE_CHILDREN = 127
PAGE_WIDTH_PT = 1024
PAGE_HEIGHT_PT = 768
DIAGRAM_TOP_PT = 160
RENDER_WIDTH_PX = 2048

# Top-level surface1 layer indices in the exact Fall PDF page. Group 1
# (Reaches) is already visible at output 210. Each future group is removed
# from earlier states; removing individual vector layers preserves static
# outlines underneath overlapping animated shapes.
DYNAMIC_LAYERS = {
    2: set(range(15, 25)) | {55, 56} | set(range(63, 68)),  # program state, Infects
    3: set(range(25, 33)) | {57, 58} | set(range(68, 75)),  # output state, Propagates
    4: {59},                                                # overlap capsule
    5: {75, 76} | set(range(78, 83)),                       # Reveals arrow and label
    6: set(range(83, 104)),                                 # second-state card
    7: set(range(104, 127)),                                # final-state card and X
}


def q(namespace: str, local: str) -> str:
    return f"{{{namespace}}}{local}"


def validate_map(map_path: Path) -> dict[int, dict[str, str]]:
    with map_path.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    if len(rows) != EXPECTED_SLIDE_COUNT:
        raise ValueError(f"expected {EXPECTED_SLIDE_COUNT} map rows, found {len(rows)}")
    selected = {
        int(row["output_slide"]): row for row in rows
        if int(row["output_slide"]) in OUTPUT_SLIDES
    }
    if set(selected) != set(OUTPUT_SLIDES):
        raise ValueError("map must include exactly outputs 210–216")
    for state, output in enumerate(OUTPUT_SLIDES, start=1):
        row = selected[output]
        expected = {
            "row_type": "source_build_state",
            "source_filename": SOURCE_FILENAME,
            "source_keynote_slide_order": SOURCE_KEYNOTE_SLIDE,
            "source_pdf_page": SOURCE_PDF_PAGE,
            "source_build_state": f"{state}/7",
        }
        for key, value in expected.items():
            if row.get(key) != value:
                raise ValueError(f"output {output}: expected {key}={value!r}, found {row.get(key)!r}")
    return selected


def render_vector_states(reference_pdf: Path, work_dir: Path) -> dict[int, Path]:
    digest = hashlib.sha256(reference_pdf.read_bytes()).hexdigest()
    if digest != EXPECTED_SOURCE_PDF_SHA256:
        raise ValueError(f"unexpected exact Fall PDF revision: SHA256 {digest}")
    work_dir.mkdir(parents=True, exist_ok=True)
    prefix = work_dir / "source-page65"
    subprocess.run(
        ["pdftocairo", "-f", "65", "-l", "65", "-svg", str(reference_pdf), str(prefix)],
        check=True, capture_output=True, text=True,
    )
    candidates = [prefix, prefix.with_suffix(".svg"), Path(f"{prefix}-65.svg")]
    candidates.extend(sorted(work_dir.glob("source-page65*.svg")))
    source_svg = next((path for path in candidates if path.is_file()), None)
    if source_svg is None:
        raise FileNotFoundError("pdftocairo did not produce the page 65 SVG")

    source_tree = etree.parse(str(source_svg))
    root = source_tree.getroot()
    if (root.get("width"), root.get("height"), root.get("viewBox")) != (
        "1024pt", "768pt", "0 0 1024 768"
    ):
        raise ValueError("unexpected exact PDF SVG dimensions")
    surfaces = root.xpath(".//svg:g[@id='surface1']", namespaces={"svg": SVG_NS})
    if len(surfaces) != 1:
        raise ValueError(f"expected one surface1 group, found {len(surfaces)}")
    if len(surfaces[0]) != EXPECTED_SURFACE_CHILDREN:
        raise ValueError(
            f"expected {EXPECTED_SURFACE_CHILDREN} vector layers, found {len(surfaces[0])}; "
            "review the PDF revision and layer map"
        )

    crop_y = round(DIAGRAM_TOP_PT * RENDER_WIDTH_PX / PAGE_WIDTH_PT)
    full_height = round(PAGE_HEIGHT_PT * RENDER_WIDTH_PX / PAGE_WIDTH_PT)
    outputs: dict[int, Path] = {}
    for state, output in enumerate(OUTPUT_SLIDES, start=1):
        tree = copy.deepcopy(source_tree)
        surface = tree.getroot().xpath(
            ".//svg:g[@id='surface1']", namespaces={"svg": SVG_NS}
        )[0]
        original = list(surface)
        future = set().union(*(DYNAMIC_LAYERS[g] for g in range(state + 1, 8)))
        for layer in sorted(future, reverse=True):
            surface.remove(original[layer])

        svg_path = work_dir / f"output-{output}.svg"
        full_png = work_dir / f"output-{output}-page.png"
        cropped_png = work_dir / f"output-{output}-diagram.png"
        tree.write(str(svg_path), encoding="UTF-8", xml_declaration=True, standalone=True)
        subprocess.run(
            ["inkscape", str(svg_path), f"--export-filename={full_png}",
             f"--export-width={RENDER_WIDTH_PX}"],
            check=True, capture_output=True, text=True,
        )
        with Image.open(full_png) as page:
            if page.size != (RENDER_WIDTH_PX, full_height):
                raise ValueError(f"output {output}: unexpected raster size {page.size}")
            page.crop((0, crop_y, RENDER_WIDTH_PX, full_height)).save(
                cropped_png, format="PNG", optimize=True
            )
        with Image.open(cropped_png) as crop:
            if crop.size != (2048, 1216):
                raise ValueError(f"output {output}: unexpected crop size {crop.size}")
        outputs[output] = cropped_png
    return outputs


def presentation_order(parts: dict[str, bytes]) -> list[str]:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    relationships = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    targets = {node.get("Id"): node.get("Target")
               for node in relationships.findall("rel:Relationship", NS)}
    order: list[str] = []
    for node in presentation.findall("p:sldIdLst/p:sldId", NS):
        target = targets[node.get(q(R, "id"))]
        part = target.lstrip("/") if target.startswith("/") else posixpath.normpath(
            posixpath.join("ppt", target)
        )
        order.append(part)
    return order


def rels_path(slide_part: str) -> str:
    directory, basename = posixpath.split(slide_part)
    return posixpath.join(directory, "_rels", basename + ".rels")


def resolve_target(source_part: str, target: str) -> str:
    return target.lstrip("/") if target.startswith("/") else posixpath.normpath(
        posixpath.join(posixpath.dirname(source_part), target)
    )


def ensure_png_content_type(parts: dict[str, bytes]) -> None:
    root = etree.fromstring(parts["[Content_Types].xml"])
    if root.find('ct:Default[@Extension="png"]', NS) is None:
        etree.SubElement(root, q(CT, "Default"), Extension="png", ContentType="image/png")
    parts["[Content_Types].xml"] = etree.tostring(
        root, xml_declaration=True, encoding="UTF-8", standalone=True
    )


def patch_candidate(input_pptx: Path, output_pptx: Path,
                    states: dict[int, Path]) -> None:
    with ZipFile(input_pptx) as archive:
        parts = {name: archive.read(name) for name in archive.namelist()}
    order = presentation_order(parts)
    if len(order) != EXPECTED_SLIDE_COUNT:
        raise ValueError(f"candidate has {len(order)} slides, expected {EXPECTED_SLIDE_COUNT}")

    for output_slide, png_path in states.items():
        slide_part = order[output_slide - 1]
        slide = etree.fromstring(parts[slide_part])
        matches = slide.xpath(
            ".//p:pic[p:nvPicPr/p:cNvPr[@id=$sid]]",
            namespaces=NS, sid=PICTURE_SHAPE_ID,
        )
        if len(matches) != 1:
            raise ValueError(
                f"output {output_slide}: expected one image {PICTURE_SHAPE_ID}, found {len(matches)}"
            )
        blip = matches[0].find(".//a:blip", NS)
        if blip is None or not blip.get(q(R, "embed")):
            raise ValueError(f"output {output_slide}: picture has no embedded image")
        rel_part = rels_path(slide_part)
        rels = etree.fromstring(parts[rel_part])
        relationship = rels.find(
            f'rel:Relationship[@Id="{blip.get(q(R, "embed"))}"]', NS
        )
        if relationship is None or not relationship.get("Type", "").endswith("/image"):
            raise ValueError(f"output {output_slide}: image relationship is missing")
        media_part = f"ppt/media/cs408-round53-output-{output_slide}.png"
        parts[media_part] = png_path.read_bytes()
        relationship.set(
            "Target", posixpath.relpath(media_part, posixpath.dirname(slide_part))
        )
        parts[rel_part] = etree.tostring(
            rels, xml_declaration=True, encoding="UTF-8", standalone=True
        )

    ensure_png_content_type(parts)
    output_pptx.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_pptx, "w", ZIP_DEFLATED) as archive:
        for name, data in parts.items():
            archive.writestr(name, data)

    with ZipFile(output_pptx) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"output PPTX has corrupt member {bad}")
        verified = {name: archive.read(name) for name in archive.namelist()}
    if presentation_order(verified) != order:
        raise ValueError("output PPTX slide order changed")
    for output_slide, png_path in states.items():
        slide_part = order[output_slide - 1]
        slide = etree.fromstring(verified[slide_part])
        matches = slide.xpath(
            ".//p:pic[p:nvPicPr/p:cNvPr[@id=$sid]]",
            namespaces=NS, sid=PICTURE_SHAPE_ID,
        )
        blip = matches[0].find(".//a:blip", NS)
        rels = etree.fromstring(verified[rels_path(slide_part)])
        relationship = rels.find(
            f'rel:Relationship[@Id="{blip.get(q(R, "embed"))}"]', NS
        )
        media_part = resolve_target(slide_part, relationship.get("Target"))
        if verified[media_part] != png_path.read_bytes():
            raise ValueError(f"output {output_slide}: image readback differs from sidecar")


def mark_local_review(map_path: Path) -> None:
    with map_path.open(newline="", encoding="utf-8") as source:
        reader = csv.DictReader(source)
        fieldnames = reader.fieldnames
        rows = list(reader)
    if not fieldnames:
        raise ValueError("source/build map has no header")
    for row in rows:
        output = int(row["output_slide"])
        if output not in OUTPUT_SLIDES:
            continue
        row["build_status"] = (
            f"R-I-P-R model diagram: source-derived static state "
            f"{output - min(OUTPUT_SLIDES) + 1}/7 after its Keynote build group; "
            "later vector layers are omitted."
        )
        row["review_status"] = (
            "Exact PDF vector-layer preview and local PPTX image readback reviewed; "
            "native Google image readback and fresh PDF review pending."
        )
    temporary = map_path.with_suffix(map_path.suffix + ".tmp")
    with temporary.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(map_path)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-pptx", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--reference-pdf", type=Path, required=True)
    parser.add_argument("--output-pptx", type=Path, required=True)
    parser.add_argument("--work-dir", type=Path, required=True)
    args = parser.parse_args()

    rows = validate_map(args.map)
    for output, row in rows.items():
        print(f"Map output {output}: state {row['source_build_state']} "
              f"chunks {row['source_build_chunk_ids']}")
    states = render_vector_states(args.reference_pdf, args.work_dir)
    patch_candidate(args.input_pptx, args.output_pptx, states)
    mark_local_review(args.map)
    print("Rendered seven exact-source vector-layer states.")
    print("Replaced picture 655 on outputs 210–216; native slide order is unchanged.")
    print(f"PPTX: {args.output_pptx}")
    print(f"Sidecars: {args.work_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
