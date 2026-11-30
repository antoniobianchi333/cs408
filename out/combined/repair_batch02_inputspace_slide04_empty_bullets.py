#!/usr/bin/env python3
"""Remove four imported whitespace-only bullets from Input Space slide 4.

The exact Fall PDF shows no blank bullets between the two agenda headings and
their visible entries. The expanded candidate's editable body text shape has
four paragraphs containing only whitespace. Remove only those paragraphs;
retain every heading, visible bullet, emphasis run, and paragraph style.

Usage:
  python3 out/combined/repair_batch02_inputspace_slide04_empty_bullets.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r104.pptx \
    --output out/.build/batch-02/assembled/batch-02-build-expansion-r106.pptx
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
TARGET_POSITION = 162
TARGET_SHAPE_ID = "288"
EXPECTED_TEXT = [
    "Last Time:",
    "Dissecting Tests",
    "Unit vs. integration tests",
    "Doubles",
    "Today:",
    "How to create good test input values",
]


def slide_part_at(archive: ZipFile, position: int) -> str:
    presentation = etree.fromstring(archive.read("ppt/presentation.xml"))
    rels = etree.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    slide_ids = presentation.xpath("//p:sldId", namespaces=NS)
    if len(slide_ids) != 356 or position < 1 or position > len(slide_ids):
        raise ValueError(f"expected a 356-slide candidate; found {len(slide_ids)}")
    target = targets[slide_ids[position - 1].get(f"{{{R}}}id")]
    return posixpath.normpath(posixpath.join("ppt", target))


def repair(source: Path, destination: Path) -> int:
    with ZipFile(source) as zin:
        part = slide_part_at(zin, TARGET_POSITION)
        tree = etree.fromstring(zin.read(part))
        matches = tree.xpath(
            f"//p:sp[p:nvSpPr/p:cNvPr[@id='{TARGET_SHAPE_ID}']]",
            namespaces=NS,
        )
        if len(matches) != 1:
            raise ValueError(f"expected one source body shape {TARGET_SHAPE_ID}; found {len(matches)}")
        body = matches[0].find("p:txBody", NS)
        if body is None:
            raise ValueError("source body text shape has no text body")
        paragraphs = body.findall("a:p", NS)
        visible = [
            "".join(p.xpath(".//a:t/text()", namespaces=NS)).strip()
            for p in paragraphs
        ]
        if [x for x in visible if x] != EXPECTED_TEXT:
            raise ValueError(f"source body text changed: {visible}")
        blanks = [p for p, value in zip(paragraphs, visible) if not value]
        if len(blanks) != 4:
            raise ValueError(f"expected four whitespace-only paragraphs; found {len(blanks)}")
        for paragraph in blanks:
            body.remove(paragraph)
        result = [
            "".join(p.xpath(".//a:t/text()", namespaces=NS)).strip()
            for p in body.findall("a:p", NS)
        ]
        if result != EXPECTED_TEXT:
            raise ValueError(f"visible agenda changed after repair: {result}")
        replacement = etree.tostring(tree, xml_declaration=True, encoding="UTF-8", standalone=True)
        with ZipFile(destination, "w", ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = replacement if item.filename == part else zin.read(item.filename)
                zout.writestr(item, data)

    with ZipFile(destination) as check:
        if check.testzip() is not None:
            raise ValueError("output PPTX has a ZIP CRC error")
        if len(check.namelist()) != 1702:
            raise ValueError(f"candidate package part count changed: {len(check.namelist())}")
        if len(etree.fromstring(check.read("ppt/presentation.xml")).xpath("//p:sldId", namespaces=NS)) != 356:
            raise ValueError("candidate slide count changed")
    return len(blanks)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error(f"input file not found: {args.input}")
    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must differ")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    count = repair(args.input, args.output)
    print(f"Removed {count} whitespace-only bullets from Input Space source slide 4 at candidate output 162: {args.output}")


if __name__ == "__main__":
    main()
