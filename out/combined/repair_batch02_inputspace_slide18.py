#!/usr/bin/env python3
"""Repair Input Space Partitioning slide 18 before Google Slides import.

The converted PPTX leaves the 4x5 editable table cells empty, imports an
unrelated promotional image in place of the portrait, and uses slide geometry
that is wider/taller than the Fall 2026 reference. This script restores the
table as native cells and replaces only the portrait picture with a crop from
the exact Fall PDF. All other objects, text, slide order, and speaker notes
remain editable and intact.

Example for the one-slide test package:
  python3 out/combined/repair_batch02_inputspace_slide18.py \
    --input out/.build/batch-02/round119-slide18/input-space-slide18-output225.pptx \
    --output out/.build/batch-02/round119-slide18/input-space-slide18-output225-r120.pptx \
    --portrait-crop out/.build/batch-02/round119-slide18/portrait-exact-crop.png \
    --slide-position 1

For the expanded candidate, pass its 356-row map and omit --slide-position.
"""

from __future__ import annotations

import argparse
import csv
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
SOURCE_FILE = "04-408st-input-space-partitioning.key"
SOURCE_ORDER = 18
TABLE_SHAPE_ID = "651"
PICTURE_SHAPE_ID = "653"
TABLE_VALUES = (
    ("Characteristic", "b1", "b2", "b2", "b3"),
    ("# of 2 in a", "0", "1", "1", ">1"),
    ("1st position of 2 in a", "any", "0", "0", ">0"),
    ("sorted-ness of a", "any", "ascending", "descending", "unsorted"),
)
TABLE_COL_WIDTHS_PT = (260, 96, 146, 134, 113)
TABLE_ROW_HEIGHTS_PT = (65, 46, 46, 64)


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def package_parts(source: Path) -> dict[str, bytes]:
    with ZipFile(source) as archive:
        return {name: archive.read(name) for name in archive.namelist()}


def slide_part_for_position(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is outside {len(slide_ids)} slides")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relation = next((node for node in rels.findall("rel:Relationship", NS)
                     if node.get("Id") == rel_id), None)
    if relation is None:
        raise ValueError(f"slide position {position} has no package relationship")
    return posixpath.normpath(posixpath.join("ppt", relation.get("Target", "")))


def position_from_map(path: Path) -> int:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    matches = []
    for row in rows:
        if Path(row.get("source_filename", "")).name != SOURCE_FILE:
            continue
        try:
            order = int(row.get("source_keynote_slide_order", ""))
            output = int(row.get("output_slide", ""))
        except (TypeError, ValueError):
            continue
        if order == SOURCE_ORDER and row.get("row_type") != "generated_divider":
            matches.append(output)
    if len(matches) != 1:
        raise ValueError(f"expected one mapped output for source slide 18; found {matches}")
    return matches[0]


def set_table_text_body(cell: etree._Element, text: str, row: int, col: int) -> None:
    tx_body = etree.Element(f"{{{A}}}txBody")
    body_pr = etree.SubElement(tx_body, f"{{{A}}}bodyPr", anchor="ctr")
    body_pr.set("vert", "horz")
    etree.SubElement(tx_body, f"{{{A}}}lstStyle")
    para = etree.SubElement(tx_body, f"{{{A}}}p")
    etree.SubElement(para, f"{{{A}}}pPr", algn="ctr")
    run = etree.SubElement(para, f"{{{A}}}r")
    font_size = 3000 if (row == 3 and col in {2, 3}) else (
        2200 if (row == 3 and col == 4) else 2800
    )
    rpr = etree.SubElement(run, f"{{{A}}}rPr", lang="en-US", sz=str(font_size))
    if row == 0 or col == 0:
        rpr.set("b", "1")
    etree.SubElement(rpr, f"{{{A}}}solidFill").append(
        etree.Element(f"{{{A}}}srgbClr", val="000000")
    )
    etree.SubElement(rpr, f"{{{A}}}latin", typeface="Source Sans Pro")
    etree.SubElement(run, f"{{{A}}}t").text = text
    end = etree.SubElement(para, f"{{{A}}}endParaRPr", lang="en-US", sz=str(font_size))
    etree.SubElement(end, f"{{{A}}}latin", typeface="Source Sans Pro")
    tc_pr = cell.find("a:tcPr", NS)
    if tc_pr is None:
        raise ValueError("table cell has no tcPr")
    tc_pr.set("anchor", "ctr")
    cell.insert(cell.index(tc_pr), tx_body)


def repair_table(slide: etree._Element) -> None:
    frames = slide.xpath(
        f'.//p:graphicFrame[p:nvGraphicFramePr/p:cNvPr[@id="{TABLE_SHAPE_ID}"]]',
        namespaces=NS,
    )
    if len(frames) != 1:
        raise ValueError(f"expected one table frame {TABLE_SHAPE_ID}, found {len(frames)}")
    frame = frames[0]
    xfrm = frame.find("p:xfrm", NS)
    off, ext = xfrm.find("a:off", NS), xfrm.find("a:ext", NS)
    off.set("x", str(round(181 * EMU_PER_PT)))
    off.set("y", str(round(522 * EMU_PER_PT)))
    ext.set("cx", str(sum(TABLE_COL_WIDTHS_PT) * EMU_PER_PT))
    ext.set("cy", str(sum(TABLE_ROW_HEIGHTS_PT) * EMU_PER_PT))
    table = frame.find(".//a:tbl", NS)
    grid = table.find("a:tblGrid", NS)
    cols = grid.findall("a:gridCol", NS)
    if len(cols) != 5:
        raise ValueError(f"expected 5 table columns, found {len(cols)}")
    for node, width in zip(cols, TABLE_COL_WIDTHS_PT, strict=True):
        node.set("w", str(width * EMU_PER_PT))
    rows = table.findall("a:tr", NS)
    if len(rows) != len(TABLE_VALUES):
        raise ValueError(f"expected 4 table rows, found {len(rows)}")
    for row_index, (row_node, row_values, height) in enumerate(
        zip(rows, TABLE_VALUES, TABLE_ROW_HEIGHTS_PT, strict=True)
    ):
        row_node.set("h", str(height * EMU_PER_PT))
        cells = row_node.findall("a:tc", NS)
        if len(cells) != len(row_values):
            raise ValueError(f"table row {row_index + 1}: expected 5 cells, found {len(cells)}")
        for col_index, (cell, text) in enumerate(zip(cells, row_values, strict=True)):
            if cell.find("a:txBody", NS) is not None:
                raise ValueError(f"table cell {row_index + 1},{col_index + 1} is not empty")
            set_table_text_body(cell, text, row_index, col_index)


def patch_picture(parts: dict[str, bytes], slide_part: str, portrait_path: Path) -> None:
    slide = etree.fromstring(parts[slide_part])
    matches = slide.xpath(
        f'.//p:pic[p:nvPicPr/p:cNvPr[@id="{PICTURE_SHAPE_ID}"]]', namespaces=NS
    )
    if len(matches) != 1:
        raise ValueError(f"expected one picture shape {PICTURE_SHAPE_ID}, found {len(matches)}")
    picture = matches[0]
    xfrm = picture.find("p:spPr/a:xfrm", NS)
    off, ext = xfrm.find("a:off", NS), xfrm.find("a:ext", NS)
    # The exact Fall source places the portrait flush left at the lower edge.
    off.set("x", "0")
    off.set("y", str(558 * EMU_PER_PT))
    ext.set("cx", str(135 * EMU_PER_PT))
    ext.set("cy", str(210 * EMU_PER_PT))
    xfrm.attrib.pop("flipH", None)
    blip = picture.find("p:blipFill/a:blip", NS)
    rel_id = blip.get(f"{{{R}}}embed")
    rel_path = posixpath.join(posixpath.dirname(slide_part), "_rels",
                              posixpath.basename(slide_part) + ".rels")
    rels = etree.fromstring(parts[rel_path])
    relation = next((node for node in rels.findall("rel:Relationship", NS)
                     if node.get("Id") == rel_id), None)
    if relation is None:
        raise ValueError(f"picture relationship {rel_id} is missing")
    relation.set("Target", "../media/round119-slide18-portrait.png")
    parts[slide_part] = xml_bytes(slide)
    parts[rel_path] = xml_bytes(rels)
    parts["ppt/media/round119-slide18-portrait.png"] = portrait_path.read_bytes()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--portrait-crop", type=Path, required=True)
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--slide-position", type=int)
    where.add_argument("--map", type=Path)
    args = parser.parse_args()
    position = args.slide_position if args.slide_position is not None else position_from_map(args.map)
    parts = package_parts(args.input)
    slide_part = slide_part_for_position(parts, position)
    slide = etree.fromstring(parts[slide_part])
    repair_table(slide)
    parts[slide_part] = xml_bytes(slide)
    patch_picture(parts, slide_part, args.portrait_crop)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as archive:
        for name, payload in parts.items():
            archive.writestr(name, payload)
    print(f"Repaired source slide 18 at output {position}: {args.output}")


if __name__ == "__main__":
    main()
