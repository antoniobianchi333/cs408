#!/usr/bin/env python3
"""Merge the cumulative Input Space slide 7 text into one editable text box.

The final build state imports the continuation text in a second text box that
overlaps the first sentence. The source PDF shows one continuous paragraph,
followed by a sentence and two code lines. Keep the first-build slide as-is;
for candidate output 166, merge the continuation's first paragraph into the
first shape and append its remaining styled paragraphs, then remove the
overlapping text shape.

Usage:
  python3 out/combined/repair_batch02_inputspace_slide07_build_text.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r106.pptx \
    --output out/.build/batch-02/assembled/batch-02-build-expansion-r108.pptx
"""

from __future__ import annotations

import argparse
import copy
import posixpath
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}
OUTPUT_POSITION = 166
FIRST_SHAPE_ID = "423"
OVERLAPPING_SHAPE_ID = "424"
EXPECTED_FIRST = "I’m going to need you to come in on Saturday"
EXPECTED_CONTINUATION = [
    "and write some tests",
    "for this function:",
    "public boolean",
    "foo(int[] a, int n)",
]
EXPECTED_FINAL = [
    "I’m going to need you to come in on Saturday and write some tests",
    "for this function:",
    "public boolean",
    "foo(int[] a, int n)",
]


def text_of(paragraph: etree._Element) -> str:
    return "".join(paragraph.xpath(".//a:t/text()", namespaces=NS))


def slide_part_at(archive: ZipFile, position: int) -> str:
    presentation = etree.fromstring(archive.read("ppt/presentation.xml"))
    rels = etree.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {rel.get("Id"): rel.get("Target") for rel in rels.findall("rel:Relationship", NS)}
    slide_ids = presentation.xpath("//p:sldId", namespaces=NS)
    if len(slide_ids) != 356 or not 1 <= position <= len(slide_ids):
        raise ValueError(f"expected a 356-slide candidate; found {len(slide_ids)}")
    target = targets[slide_ids[position - 1].get(f"{{{R}}}id")]
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    return posixpath.normpath(posixpath.join("ppt", target))


def repair(source: Path, destination: Path) -> None:
    with ZipFile(source) as zin:
        part = slide_part_at(zin, OUTPUT_POSITION)
        tree = etree.fromstring(zin.read(part))
        first = tree.xpath(
            f"//p:sp[p:nvSpPr/p:cNvPr[@id='{FIRST_SHAPE_ID}']]", namespaces=NS
        )
        continuation = tree.xpath(
            f"//p:sp[p:nvSpPr/p:cNvPr[@id='{OVERLAPPING_SHAPE_ID}']]", namespaces=NS
        )
        if len(first) != 1 or len(continuation) != 1:
            raise ValueError(
                f"expected one text shape {FIRST_SHAPE_ID} and {OVERLAPPING_SHAPE_ID}; "
                f"found {len(first)} and {len(continuation)}"
            )
        first_body = first[0].find("p:txBody", NS)
        continuation_body = continuation[0].find("p:txBody", NS)
        if first_body is None or continuation_body is None:
            raise ValueError("expected both shapes to have editable text bodies")
        first_paragraphs = first_body.findall("a:p", NS)
        continuation_paragraphs = continuation_body.findall("a:p", NS)
        if len(first_paragraphs) != 1 or text_of(first_paragraphs[0]) != EXPECTED_FIRST:
            raise ValueError("the first-build editable sentence changed")
        if [text_of(p) for p in continuation_paragraphs] != EXPECTED_CONTINUATION:
            raise ValueError("the continuation text or paragraph order changed")

        first_paragraph = first_paragraphs[0]
        continuation_first = continuation_paragraphs[0]
        # Preserve the first sentence's runs (including the orange Saturday
        # highlight), then append the continuation's editable, styled runs.
        end_para = first_paragraph.find("a:endParaRPr", NS)
        if end_para is not None:
            first_paragraph.remove(end_para)
        first_continuation_run = True
        for child in continuation_first:
            if child.tag != f"{{{A}}}endParaRPr":
                clone = copy.deepcopy(child)
                if first_continuation_run and clone.tag == f"{{{A}}}r":
                    first_text = clone.find("a:t", NS)
                    if first_text is None:
                        raise ValueError("continuation paragraph starts with an empty run")
                    first_text.text = " " + (first_text.text or "")
                    first_text.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    first_continuation_run = False
                first_paragraph.append(clone)
        continuation_end = continuation_first.find("a:endParaRPr", NS)
        if continuation_end is not None:
            first_paragraph.append(copy.deepcopy(continuation_end))
        for paragraph in continuation_paragraphs[1:]:
            first_body.append(copy.deepcopy(paragraph))

        if [text_of(p) for p in first_body.findall("a:p", NS)] != EXPECTED_FINAL:
            raise ValueError("merged editable paragraph order or text is incorrect")
        sp_tree = continuation[0].getparent()
        if sp_tree is None:
            raise ValueError("overlapping text shape has no parent")
        sp_tree.remove(continuation[0])
        replacement = etree.tostring(
            tree, xml_declaration=True, encoding="UTF-8", standalone=True
        )
        with ZipFile(destination, "w", ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                data = replacement if item.filename == part else zin.read(item.filename)
                zout.writestr(item, data)

    with ZipFile(destination) as check:
        if check.testzip() is not None:
            raise ValueError("output PPTX has a ZIP CRC error")
        if len(check.namelist()) != 1702:
            raise ValueError(f"package part count changed: {len(check.namelist())}")
        slide_count = len(
            etree.fromstring(check.read("ppt/presentation.xml")).xpath(
                "//p:sldId", namespaces=NS
            )
        )
        if slide_count != 356:
            raise ValueError(f"candidate slide count changed: {slide_count}")
        repaired = etree.fromstring(check.read(part))
        still_there = repaired.xpath(
            f"//p:sp[p:nvSpPr/p:cNvPr[@id='{OVERLAPPING_SHAPE_ID}']]", namespaces=NS
        )
        if still_there:
            raise ValueError("overlapping continuation text shape remains")
        final_shape = repaired.xpath(
            f"//p:sp[p:nvSpPr/p:cNvPr[@id='{FIRST_SHAPE_ID}']]", namespaces=NS
        )[0]
        final_paragraphs = final_shape.xpath("./p:txBody/a:p", namespaces=NS)
        if [text_of(p) for p in final_paragraphs] != EXPECTED_FINAL:
            raise ValueError("repaired slide text did not survive package write")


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
    repair(args.input, args.output)
    print(
        "Merged Input Space slide 7 continuation into the existing editable text "
        f"box on candidate output {OUTPUT_POSITION}: {args.output}"
    )


if __name__ == "__main__":
    main()
