#!/usr/bin/env python3
"""Restore the editable partition table and bullet glyphs on Input Space slide 19.

The Fall PDF has a 3x4 partition table whose cell text was lost by the Keynote
PPTX conversion. The imported paragraph bullets also have empty DrawingML
glyphs. This repair fills the original table frame and sets explicit editable
bullet glyphs, preserving the six cumulative build states and their order.

Example:
  python3 out/combined/repair_batch02_inputspace_slide19.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r119.pptx \
    --output out/.build/batch-02/round121-slide19/batch-02-build-expansion-r121.pptx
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

FIRST_OUTPUT = 226
STATE_COUNT = 6
TABLE_SHAPE_ID = "662"
TEXT_SHAPE_ID = "659"
TABLE_VALUES = (
    ("Characteristic", "b1", "b2", "b3"),
    ("a is null", "true", "false", "false"),
    ("length of a", "any", "0", ">0"),
)


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def slide_part_for_position(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is outside {len(slide_ids)} slides")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relation = next((n for n in rels.findall("rel:Relationship", NS)
                     if n.get("Id") == rel_id), None)
    if relation is None:
        raise ValueError(f"slide position {position} has no package relationship")
    return posixpath.normpath(posixpath.join("ppt", relation.get("Target", "")))


def fill_cell(cell: etree._Element, text: str, row: int, col: int) -> None:
    if cell.find("a:txBody", NS) is not None:
        raise ValueError(f"table cell {row + 1},{col + 1} is not empty")
    body = etree.Element(f"{{{A}}}txBody")
    body_pr = etree.SubElement(body, f"{{{A}}}bodyPr", anchor="ctr")
    body_pr.set("vert", "horz")
    etree.SubElement(body, f"{{{A}}}lstStyle")
    para = etree.SubElement(body, f"{{{A}}}p")
    etree.SubElement(para, f"{{{A}}}pPr", algn="ctr")
    run = etree.SubElement(para, f"{{{A}}}r")
    rpr = etree.SubElement(run, f"{{{A}}}rPr", lang="en-US", sz="1600")
    if row == 0 and col == 0 or row > 0 and col == 0:
        rpr.set("b", "1")
    if row == 0 and col > 0:
        etree.SubElement(rpr, f"{{{A}}}solidFill").append(
            etree.Element(f"{{{A}}}srgbClr", val="813889")
        )
    etree.SubElement(rpr, f"{{{A}}}latin", typeface="Source Sans Pro")
    etree.SubElement(run, f"{{{A}}}t").text = text
    end = etree.SubElement(para, f"{{{A}}}endParaRPr", lang="en-US", sz="1600")
    etree.SubElement(end, f"{{{A}}}latin", typeface="Source Sans Pro")
    tc_pr = cell.find("a:tcPr", NS)
    if tc_pr is None:
        raise ValueError(f"table cell {row + 1},{col + 1} has no tcPr")
    tc_pr.set("anchor", "ctr")
    cell.insert(cell.index(tc_pr), body)


def repair_slide(slide: etree._Element, position: int) -> None:
    tables = slide.xpath(
        f'.//p:graphicFrame[p:nvGraphicFramePr/p:cNvPr[@id="{TABLE_SHAPE_ID}"]]',
        namespaces=NS,
    )
    if len(tables) != 1:
        raise ValueError(f"output {position}: expected one table {TABLE_SHAPE_ID}; got {len(tables)}")
    rows = tables[0].findall(".//a:tbl/a:tr", NS)
    if len(rows) != len(TABLE_VALUES):
        raise ValueError(f"output {position}: expected 3 table rows; got {len(rows)}")
    for ri, (row_node, values) in enumerate(zip(rows, TABLE_VALUES, strict=True)):
        cells = row_node.findall("a:tc", NS)
        if len(cells) != len(values):
            raise ValueError(f"output {position}: row {ri + 1} expected 4 cells; got {len(cells)}")
        for ci, (cell, value) in enumerate(zip(cells, values, strict=True)):
            fill_cell(cell, value, ri, ci)

    texts = slide.xpath(
        f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{TEXT_SHAPE_ID}"]]', namespaces=NS
    )
    if len(texts) != 1:
        raise ValueError(f"output {position}: expected one text shape {TEXT_SHAPE_ID}; got {len(texts)}")
    changes = 0
    for ppr in texts[0].xpath(".//a:p/a:pPr", namespaces=NS):
        bullet = ppr.find("a:buChar", NS)
        if bullet is not None and bullet.get("char", "") == "":
            bullet.set("char", "•")
            font = ppr.find("a:buFont", NS)
            if font is None:
                font = etree.Element(f"{{{A}}}buFont")
                ppr.insert(ppr.index(bullet), font)
            font.set("typeface", "Arial")
            changes += 1
    if changes < 1:
        raise ValueError(f"output {position}: no empty editable bullet glyphs found")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--first-output", type=int, default=FIRST_OUTPUT)
    parser.add_argument("--state-count", type=int, default=STATE_COUNT)
    args = parser.parse_args()
    with ZipFile(args.input) as src:
        parts = {name: src.read(name) for name in src.namelist()}
    seen_parts: set[str] = set()
    for position in range(args.first_output, args.first_output + args.state_count):
        part = slide_part_for_position(parts, position)
        if part in seen_parts:
            raise ValueError(f"output {position} reuses a previously patched slide part {part}")
        seen_parts.add(part)
        slide = etree.fromstring(parts[part])
        repair_slide(slide, position)
        parts[part] = xml_bytes(slide)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as dst:
        for name, payload in parts.items():
            dst.writestr(name, payload)
    print(f"Repaired outputs {args.first_output}–{args.first_output + args.state_count - 1}: {args.output}")


if __name__ == "__main__":
    main()
