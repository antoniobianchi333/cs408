#!/usr/bin/env python3
"""Repair the portrait and final editable text in Input Space slide 8 builds.

Candidate outputs 167–169 are the three ordered cumulative states: portrait,
first narrative reveal, and final narrative/code. Replace each poster rectangle
with the portrait clipped from the exact Fall PDF page 8. In the last state,
merge the overlapping editable continuation into the original narrative box.

Example:
  python3 out/combined/repair_batch02_inputspace_slide08_builds.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r108.pptx \
    --reference-pdf slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    --output out/.build/batch-02/assembled/batch-02-build-expansion-r109.pptx
"""

from __future__ import annotations

import argparse
import copy
import posixpath
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from repair_batch02_inputspace_page8_portrait import (  # noqa: E402
    add_png_content_type,
    extract_pdf_picture,
    find_slide_part,
    replace_picture,
    xml_bytes,
)

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"p": P, "a": A, "r": R}
POSITIONS = (167, 168, 169)
EXPECTED_FINAL = [
    "I’m going to need you to come in on Monday and write some tests",
    "for this function:",
    "public boolean",
    "inSortedList(int[] a, int n)",
]


def paragraph_text(paragraph: etree._Element) -> str:
    return "".join(paragraph.xpath(".//a:t/text()", namespaces=NS))


def merge_final_text(slide: etree._Element) -> None:
    first = slide.xpath("//p:sp[p:nvSpPr/p:cNvPr[@id='431']]", namespaces=NS)
    continuation = slide.xpath("//p:sp[p:nvSpPr/p:cNvPr[@id='432']]", namespaces=NS)
    if len(first) != 1 or len(continuation) != 1:
        raise ValueError("output 169 must contain unique editable text shapes 431 and 432")
    first_body = first[0].find("p:txBody", NS)
    next_body = continuation[0].find("p:txBody", NS)
    first_paragraphs = first_body.findall("a:p", NS) if first_body is not None else []
    next_paragraphs = next_body.findall("a:p", NS) if next_body is not None else []
    if len(first_paragraphs) != 1 or paragraph_text(first_paragraphs[0]) != \
            "I’m going to need you to come in":
        raise ValueError("output 169 first editable sentence differs from audited source")
    if [paragraph_text(p) for p in next_paragraphs] != [
        "on Monday and write some tests", "for this function:", "public boolean",
        "inSortedList(int[] a, int n)",
    ]:
        raise ValueError("output 169 continuation text or paragraph order changed")

    first_paragraph = first_paragraphs[0]
    if first_paragraph.find("a:endParaRPr", NS) is not None:
        first_paragraph.remove(first_paragraph.find("a:endParaRPr", NS))
    first_continuation_run = True
    for child in next_paragraphs[0]:
        if child.tag != f"{{{A}}}endParaRPr":
            clone = copy.deepcopy(child)
            if first_continuation_run and clone.tag == f"{{{A}}}r":
                text = clone.find("a:t", NS)
                if text is None:
                    raise ValueError("continuation paragraph starts with an empty run")
                text.text = " " + (text.text or "")
                text.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                first_continuation_run = False
            first_paragraph.append(clone)
    for paragraph in next_paragraphs[1:]:
        first_body.append(copy.deepcopy(paragraph))
    if [paragraph_text(p) for p in first_body.findall("a:p", NS)] != EXPECTED_FINAL:
        raise ValueError("merged output 169 text does not match the exact source order")
    parent = continuation[0].getparent()
    if parent is None:
        raise ValueError("continuation text shape has no parent")
    parent.remove(continuation[0])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--reference-pdf", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must differ")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    import tempfile
    with tempfile.TemporaryDirectory(prefix="cs408-batch02-slide08-builds-") as work:
        portrait_png, bbox_pt = extract_pdf_picture(
            args.reference_pdf, Path(work), "image11", 2048
        )
        with ZipFile(args.input) as source:
            bad = source.testzip()
            if bad:
                raise ValueError(f"input package has corrupt member {bad}")
            parts = {item.filename: source.read(item.filename) for item in source.infolist()}

        add_png_content_type(parts)
        for position in POSITIONS:
            part = find_slide_part(parts, position)
            media_part = f"ppt/media/cs408-batch02-page8-build-{position}.png"
            if media_part in parts:
                raise ValueError(f"input already contains {media_part}; use a clean candidate")
            parts[media_part] = portrait_png.read_bytes()
            replace_picture(parts, part, "433", media_part, bbox_pt)
            if position == 169:
                slide = etree.fromstring(parts[part])
                merge_final_text(slide)
                parts[part] = xml_bytes(slide)

        with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
            for name, data in parts.items():
                target.writestr(name, data)

    with ZipFile(args.output) as check:
        if check.testzip() is not None:
            raise ValueError("output package has a ZIP CRC error")
        presentation = etree.fromstring(check.read("ppt/presentation.xml"))
        if len(presentation.xpath("//p:sldId", namespaces=NS)) != 356:
            raise ValueError("slide count changed; expected 356")
        final_part = find_slide_part({name: check.read(name) for name in
                                      ("ppt/presentation.xml", "ppt/_rels/presentation.xml.rels")}, 169)
        final = etree.fromstring(check.read(final_part))
        if final.xpath("//p:sp[p:nvSpPr/p:cNvPr[@id='432']]", namespaces=NS):
            raise ValueError("overlapping continuation shape remains on output 169")
        final_shape = final.xpath("//p:sp[p:nvSpPr/p:cNvPr[@id='431']]", namespaces=NS)[0]
        if [paragraph_text(p) for p in final_shape.xpath("./p:txBody/a:p", namespaces=NS)] \
                != EXPECTED_FINAL:
            raise ValueError("merged editable source text failed package readback")
        for position in POSITIONS:
            media_part = f"ppt/media/cs408-batch02-page8-build-{position}.png"
            if media_part not in check.namelist():
                raise ValueError(f"missing repaired portrait media {media_part}")

    print("Repaired the clipped portrait on candidate outputs 167–169.")
    print("Merged the final build's overlapping continuation into editable shape 431.")
    print(f"Validated 356-slide package and ZIP CRC: {args.output} ({args.output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
