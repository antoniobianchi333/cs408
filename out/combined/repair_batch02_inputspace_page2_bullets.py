#!/usr/bin/env python3
"""Repair the editable agenda bullets on Input Space Partitioning source slide 2.

The Keynote-to-PPTX export leaves two whitespace-only bullet paragraphs and
exports empty bullet characters for the heading and three agenda items. This
repair removes the empty paragraphs, restores the intended two-level list,
sets visible native DrawingML bullets, and aligns the list text with the exact
Fall PDF page 2. All wording, mixed text runs, and slide objects remain editable.

Example:
  python3 out/combined/repair_batch02_inputspace_page2_bullets.py \
    --input out/.build/batch-02/source-pptx/04-408st-input-space-partitioning.pptx \
    --output out/.build/batch-02/repaired/input-space-page2-bullets.pptx
"""

from __future__ import annotations

import argparse
import posixpath
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}
EMU_PER_PT = 12700
EXPECTED = [
    "Announcements:",
    "HW1 released tomorrow, due 9/11 at 6p",
    "Attendance Policy Poll closes tomorrow",
    "No Office Hours on Monday (Labor Day!)",
]


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def find_slide_part(parts: dict[str, bytes], slide_position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if slide_position < 1 or slide_position > len(slide_ids):
        raise ValueError(f"slide position {slide_position} is outside the presentation")
    rel_id = slide_ids[slide_position - 1].get(f"{{{R}}}id")
    relationship = next(
        (node for node in rels.findall("rel:Relationship", NS)
         if node.get("Id") == rel_id),
        None,
    )
    if relationship is None:
        raise ValueError(f"slide position {slide_position} has no relationship")
    target = relationship.get("Target", "")
    return target.lstrip("/") if target.startswith("/") else posixpath.normpath(
        posixpath.join("ppt", target)
    )


def paragraph_text(paragraph: etree._Element) -> str:
    return "".join(paragraph.xpath(".//a:t/text()", namespaces=NS)).strip()


def set_native_bullet(paragraph: etree._Element, *, level: int,
                      margin_pt: float, indent_pt: float) -> None:
    properties = paragraph.find("a:pPr", NS)
    if properties is None:
        properties = etree.Element(f"{{{A}}}pPr")
        paragraph.insert(0, properties)
    properties.set("lvl", str(level))
    properties.set("marL", str(round(margin_pt * EMU_PER_PT)))
    properties.set("indent", str(round(indent_pt * EMU_PER_PT)))

    for node in properties.findall("a:buNone", NS):
        properties.remove(node)
    bullet_font = properties.find("a:buFont", NS)
    if bullet_font is None:
        bullet_font = etree.Element(f"{{{A}}}buFont")
        properties.append(bullet_font)
    bullet_font.set("typeface", "Source Sans Pro")
    bullet_character = properties.find("a:buChar", NS)
    if bullet_character is None:
        bullet_character = etree.Element(f"{{{A}}}buChar")
        properties.append(bullet_character)
    bullet_character.set("char", "•")


def repair_slide(parts: dict[str, bytes], slide_position: int) -> str:
    slide_part = find_slide_part(parts, slide_position)
    slide = etree.fromstring(parts[slide_part])
    shapes = slide.xpath(
        './/p:sp[p:nvSpPr/p:cNvPr[@id="163"]]', namespaces=NS
    )
    if len(shapes) != 1:
        raise ValueError(f"expected the unique audited agenda shape 163; found {len(shapes)}")
    paragraphs = shapes[0].findall("p:txBody/a:p", NS)
    before = [paragraph_text(paragraph) for paragraph in paragraphs]
    expected_before = [EXPECTED[0], "", "", *EXPECTED[1:]]
    if before != expected_before:
        raise ValueError(f"agenda paragraph structure differs from the audited source: {before!r}")

    body = shapes[0].find("p:txBody", NS)
    for paragraph in paragraphs:
        if not paragraph_text(paragraph):
            body.remove(paragraph)
    paragraphs = body.findall("a:p", NS)
    if [paragraph_text(paragraph) for paragraph in paragraphs] != EXPECTED:
        raise ValueError("removing empty list paragraphs changed the agenda content")

    # Match the Fall page's heading bullet/text x positions and the nested
    # announcement bullet/text x positions in the source's 960 x 720 pt space.
    set_native_bullet(paragraphs[0], level=0, margin_pt=19.0, indent_pt=-19.0)
    for paragraph in paragraphs[1:]:
        set_native_bullet(paragraph, level=1, margin_pt=56.0, indent_pt=-19.0)

    parts[slide_part] = xml_bytes(slide)
    return slide_part


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--slide-position", type=int, default=2)
    args = parser.parse_args()

    with ZipFile(args.input) as source:
        bad = source.testzip()
        if bad:
            raise ValueError(f"input PPTX has a corrupt ZIP member: {bad}")
        parts = {item.filename: source.read(item.filename) for item in source.infolist()}

    slide_part = repair_slide(parts, args.slide_position)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
        for name, data in parts.items():
            target.writestr(name, data)
    with ZipFile(args.output) as result:
        bad = result.testzip()
        if bad:
            raise ValueError(f"output PPTX has a corrupt ZIP member: {bad}")

    print(f"Repaired editable two-level bullets in {slide_part}.")
    print("Removed two empty list paragraphs and restored visible native bullet characters.")
    print(f"Output: {args.output} ({args.output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
