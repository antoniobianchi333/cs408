#!/usr/bin/env python3
"""Build the durable Batch 2 Input Space table map and Slides API requests.

The map was reconciled to the final selected Keynote/PDF page map and the
existing native Google Slides table objects. Geometry comes from the exact
Fall 2026 PDF's SVG table rules; text and cell styling were transcribed from
those same pages. The script does not access Google Drive. Use the connected
Drive/Slides tools for the guarded native edit and readback.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

from build_batch_candidate import presentation_slides


HERE = Path(__file__).resolve().parent
MAP_PATH = HERE / "final-batches" / "batch-02-input-space-table-map.csv"
SOURCE_KEY = "04-408st-input-space-partitioning.key"
SOURCE_PDF = "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
FONT = "Source Sans Pro"
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P, "a": A}


def cell(text: str, *, size: float = 28, bold: bool = False,
         color: str = "#000000") -> dict[str, object]:
    return {"text": text, "size": size, "bold": bold, "color": color}


def table(source_page: int, output: int, pptx: int, slide_id: str,
          table_id: str, cells: list[list[dict[str, object]]],
          x: float, y: float, col_edges: list[float], row_edges: list[float],
          border: str = "#3190D0", header_blocks: str = "black") -> dict[str, object]:
    if header_blocks == "partition-purple":
        for item in cells[0][1:]:
            item.update(color="#7B3881", bold=False)
    elif header_blocks == "partition-orange-b4":
        for item in cells[0][1:-1]:
            item.update(color="#7B3881", bold=False)
        cells[0][-1].update(color="#DD6037", bold=True)
    elif header_blocks == "regular-black":
        for item in cells[0][1:]:
            item.update(color="#000000", bold=False)
    # Every original first-column label and every header label is bold.
    cells[0][0].update(bold=True)
    for row in cells[1:]:
        row[0].update(bold=True)
    return {
        "source_page": source_page,
        "output": output,
        "pptx": pptx,
        "slide_id": slide_id,
        "table_id": table_id,
        "cells": cells,
        "x": x,
        "y": y,
        "col_edges": col_edges,
        "row_edges": row_edges,
        "border": border,
    }


def make_cells(rows: list[list[str]], *, header_blocks: str = "black",
               base_size: float = 28) -> list[list[dict[str, object]]]:
    result = [[cell(value, size=base_size, bold=(ri == 0 or ci == 0))
               for ci, value in enumerate(row)] for ri, row in enumerate(rows)]
    if header_blocks == "partition-purple":
        for item in result[0][1:]:
            item.update(color="#7B3881", bold=False)
    elif header_blocks == "partition-orange-b4":
        for item in result[0][1:-1]:
            item.update(color="#7B3881", bold=False)
        result[0][-1].update(color="#DD6037", bold=True)
    return result


TABLES: list[dict[str, object]] = []

def add(source: int, out: int, pptx: int, slide_id: str, table_id: str,
        rows: list[list[str]], x: float, y: float,
        cols: list[float], row_edges: list[float], *,
        border: str = "#3190D0", header_blocks: str = "black",
        base_size: float = 28) -> dict[str, object]:
    item = table(source, out, pptx, slide_id, table_id,
                 make_cells(rows, header_blocks=header_blocks, base_size=base_size),
                 x, y, cols, row_edges, border, header_blocks)
    TABLES.append(item)
    return item


BASE4 = [4.0, 200.23, 301.95, 391.80, 485.98]
BASE5 = [4.0, 196.89, 279.15, 362.12, 449.10, 536.07]
BASE5_BIG = [4.0, 262.10, 357.07, 504.34, 636.64, 750.09]
ROW3 = [4.0, 56.91, 109.81, 162.72]
ROW4 = [4.0, 67.35, 112.85, 157.85, 219.73]

ARRAY3 = [
    ["Characteristic", "b₁", "b₂", "b₃"],
    ["a is null", "true", "false", "false"],
    ["length of a", "any", "0", ">0"],
]
ARRAY4 = [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["a is null", "true", "false", "false", "false"],
    ["length of a", "any", "0", "1", ">1"],
]
SCIENCE = [
    ["Characteristic", "b₁", "b₂", "b₂", "b₃"],
    ["# of 2 in a", "0", "1", "1", ">1"],
    ["1st position of 2 in a", "any", "0", "0", ">0"],
    ["sorted-ness of a", "any", "ascending", "descending", "unsorted"],
]

# The edge coordinates are the exact ruled boundaries measured from the
# selected Fall PDF's vector paths. First/last values include the border
# centerlines; successive differences are editable table column/row sizes.
add(11, 51, 11, "p51", "p51_i460", ARRAY3, 235, 417, BASE4, ROW3,
    header_blocks="partition-purple")
add(12, 52, 12, "p52", "p52_i491", ARRAY3, 83, 402, BASE4, ROW3)
add(13, 53, 13, "p53", "p53_i537", ARRAY4, 235, 417, BASE5, ROW3,
    header_blocks="partition-orange-b4")
add(14, 54, 14, "p54", "p54_i568", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["a is null", "true", "false", "false", "false"],
    ["length of a", "any", "0", "1", ">0"],
], 235, 417, BASE5, ROW3, header_blocks="partition-orange-b4")
add(15, 55, 15, "p55", "p55_i623", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["a is null", "true", "false", "false", "false"],
    ["length of a", "any", "0", "1", ">0"],
], 235, 417, BASE5, ROW3, header_blocks="partition-orange-b4")
add(16, 56, 16, "p56", "p56_i632", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["a is null", "true", "false", "false", "false"],
    ["length of a", "any", "0", "1", ">0"],
], 242, 532, BASE5, ROW3, header_blocks="partition-orange-b4")
for source, out, slide_id, table_id in [
        (17, 57, "p57", "p57_i641"), (18, 58, "p58", "p58_i651")]:
    t = add(source, out, source, slide_id, table_id, SCIENCE,
            180, 521, BASE5_BIG, ROW4)
    t["cells"][2][0]["size"] = 26.7
    t["cells"][3][2]["size"] = 24
    t["cells"][3][3]["size"] = 24
    t["cells"][3][4]["size"] = 22
add(19, 59, 19, "p59", "p59_i662", ARRAY3, 597, 290,
    [4.0, 144.21, 216.90, 281.10, 348.39],
    [4.0, 36.23, 68.47, 100.71], header_blocks="partition-purple",
    base_size=18)
add(28, 68, 28, "p68", "p68_i1375", ARRAY3, 250, 486, BASE4, ROW3)
art = add(29, 69, 29, "p69", "p69_i1379", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["# of n in a", "0", "1", "1", ">1"],
    ["1st position of 2 in a", "any", "0", "0", ">0"],
    ["sorted-ness of a", "any", "ascending", "descending", "unsorted"],
], 135, 535, BASE5_BIG, ROW4)
art["cells"][2][0]["size"] = 26.7
art["cells"][3][2]["size"] = 24
art["cells"][3][3]["size"] = 24
art["cells"][3][4]["size"] = 22
add(34, 74, 34, "p74", "p74_i1403", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["Value of x", "<0", "=0", "=1", ">1"],
    ["Representative Value", "-1", "0", "1", "2"],
], 111, 602,
    [4.0, 346.16, 414.02, 493.95, 661.54, 752.61],
    [4.0, 52.0, 97.5, 145.0], border="#703375")
triangle35 = add(35, 75, 36, "p75", "p75_i1418", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["Kind of Triangle with Sides of length sideLen1, 2, 3",
     "Scalene", "Isosceles", "Equalateral", "Impossible"],
], 54, 512,
    [4.0, 346.16, 474.54, 604.09, 749.78, 912.74],
    [4.0, 52.0, 136.0], border="#703375")
# Source-page comparison shows this word wraps at 28 pt in the native table;
# use 24 pt for this one cell so the source's single-line label is preserved.
triangle35["cells"][1][3]["size"] = 24
triangle = add(36, 76, 37, "p76", "p76_i1424", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄"],
    ["Kind of Triangle with Sides of length (sideLen1, 2, 3)",
     "Scalene", "Isosceles, not equilateral", "Equilateral", "Impossible"],
    ["Representative Value", "(3, 4, 5)", "(3,3,4)", "(3,3,3)", "(-1, 0, 12)"],
], 54, 228,
    [4.0, 346.16, 474.54, 604.09, 749.78, 912.74],
    [4.0, 52.0, 133.5, 195.64], border="#703375")
triangle["cells"][1][2]["size"] = 20
for j in range(1, 5):
    triangle["cells"][2][j]["size"] = 36

CUSTOMER = [
    ["Characteristic", "b₁", "b₂", "b₃"],
    ["Customer Type", "Regular", "Member", "VIP"],
]
PRICE = [
    ["Characteristic", "b₄", "b₅", "b₆"],
    ["Price", "<50", "<=50, <100", "100 <= price"],
]
add(39, 79, 41, "p79", "p79_i1448", CUSTOMER, 58, 559,
    [4.0, 211.66, 316.39, 443.55, 586.38], [4.0, 52.0, 100.0])
add(39, 79, 41, "p79", "p79_i1449", PRICE, 452, 663,
    [4.0, 189.72, 241.72, 387.04, 540.98], [4.0, 52.0, 100.0],
    border="#703375")
add(40, 80, 42, "p80", "p80_i1455", CUSTOMER, 47, 558,
    [4.0, 211.66, 316.39, 443.55, 586.38], [4.0, 52.0, 100.0])
add(40, 80, 42, "p80", "p80_i1456", [
    ["Characteristic", "b₄", "b₅", "b₆", "b₇", "b₈", "b₁₀", "b₁₁", "b₁₂"],
    ["Price", "<0", "=0", ">0, <50", "=50", ">50, <99", "=99", "=100", ">100"],
], 249, 661,
    [4.0, 195.62, 233.62, 278.39, 372.25, 423.25, 529.25, 612.60, 677.60, 752.61],
    [4.0, 52.0, 100.0], border="#703375")
add(41, 81, 43, "p81", "p81_i1462", [
    ["Characteristic", "b₁", "b₂", "b₃", "b₄", "b₅", "b₆", "b₇", "b₈"],
    ["Customer Type", "R", "R", "M", "M", "M", "V", "V", "V"],
    ["Purchase Amount", ">0, <50", "<0", ">100", "=100", "=99", ">50, <100", "=50", ">=100"],
], 67, 529,
    [4.0, 283.98, 363.07, 423.45, 498.91, 574.39, 639.26, 706.88, 793.60, 903.48],
    [4.0, 75.69, 134.50, 219.73])

ACOC_ROWS = [
    ["# Parameters", "# Blocks", "ACoC"],
    ["3", "3,2,2", "12"],
    ["5", "2 each", "32"],
    ["10", "2 each", "1024"],
    ["20", "2 each", "1,048,576"],
]
acoc = add(44, 84, 49, "p84", "p84_i1553", ACOC_ROWS, 391, 520,
           [4.0, 179.0, 291.0, 607.94],
           [4.0, 52.0, 97.5, 142.5, 187.5, 235.0])
for ri, color in enumerate(["#4F8F00", "#945200", "#941100", "#9437FF"], 1):
    acoc["cells"][ri][2]["color"] = color
pwc = add(46, 86, 51, "p86", "p86_i1562", [
    ["# Parameters", "# Blocks", "ACoC", "PWC (approx)"],
    ["3", "3,2,2", "12", "6"],
    ["5", "2 each", "32", "8"],
    ["10", "2 each", "1024", "14"],
    ["20", "2 each", "1,048,576", "30"],
], 55, 372,
    [4.0, 204.93, 317.87, 486.47, 910.92],
    [4.0, 52.0, 97.5, 142.5, 187.5, 235.0])
for ri, color in enumerate(["#4F8F00", "#945200", "#941100", "#942193"], 1):
    pwc["cells"][ri][2]["color"] = color
for ri in range(1, 5):
    pwc["cells"][ri][3]["color"] = "#4F8F00"


FIELDS = [
    "source_deck_filename", "source_pdf", "source_pdf_page",
    "converted_pptx_slide", "output_slide", "google_slide_object_id",
    "google_table_object_id", "table_index", "row_count", "column_count",
    "row_index", "column_index", "cell_text", "font_family",
    "font_size_pt", "bold", "text_color_hex", "horizontal_alignment",
    "vertical_alignment", "source_table_x_pt", "source_table_y_pt",
    "column_widths_pt", "row_heights_pt", "outer_border_hex",
    "outer_border_width_pt", "inner_border_hex", "inner_border_width_pt",
]


def dimensions(item: dict[str, object]) -> tuple[list[float], list[float]]:
    cols = item["col_edges"]
    rows = item["row_edges"]
    return ([round(b - a, 3) for a, b in zip(cols, cols[1:])],
            [round(b - a, 3) for a, b in zip(rows, rows[1:])])


def write_map(path: Path = MAP_PATH) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for item in TABLES:
            cells = item["cells"]
            rows = len(cells)
            cols = len(cells[0])
            widths, heights = dimensions(item)
            assert all(len(row) == cols for row in cells)
            assert len(widths) == cols and len(heights) == rows
            assert all(width >= 32 for width in widths)
            for ri, row in enumerate(cells):
                for ci, c in enumerate(row):
                    w.writerow({
                        "source_deck_filename": SOURCE_KEY,
                        "source_pdf": SOURCE_PDF,
                        "source_pdf_page": item["source_page"],
                        "converted_pptx_slide": item["pptx"],
                        "output_slide": item["output"],
                        "google_slide_object_id": item["slide_id"],
                        "google_table_object_id": item["table_id"],
                        "table_index": sum(1 for t in TABLES[:TABLES.index(item)]
                                           if t["output"] == item["output"]) + 1,
                        "row_count": rows,
                        "column_count": cols,
                        "row_index": ri,
                        "column_index": ci,
                        "cell_text": c["text"],
                        "font_family": FONT,
                        "font_size_pt": c["size"],
                        "bold": str(bool(c["bold"])).lower(),
                        "text_color_hex": c["color"],
                        "horizontal_alignment": "CENTER",
                        "vertical_alignment": "MIDDLE",
                        "source_table_x_pt": round(float(item["x"]) + item["col_edges"][0], 3),
                        "source_table_y_pt": round(float(item["y"]) + item["row_edges"][0], 3),
                        "column_widths_pt": ";".join(map(str, widths)),
                        "row_heights_pt": ";".join(map(str, heights)),
                        "outer_border_hex": item["border"],
                        "outer_border_width_pt": 6,
                        "inner_border_hex": "#000000",
                        "inner_border_width_pt": 1,
                    })
                    n += 1
    return n


def rgb(hex_color: str) -> dict[str, float]:
    value = hex_color.lstrip("#")
    return {"red": int(value[0:2], 16) / 255,
            "green": int(value[2:4], 16) / 255,
            "blue": int(value[4:6], 16) / 255}


def requests_for(item: dict[str, object]) -> list[dict[str, object]]:
    cells = item["cells"]
    rows = len(cells)
    cols = len(cells[0])
    widths, heights = dimensions(item)
    object_id = item["table_id"]
    result: list[dict[str, object]] = []
    for ci, width in enumerate(widths):
        result.append({"updateTableColumnProperties": {
            "objectId": object_id,
            "columnIndices": [ci],
            "tableColumnProperties": {"columnWidth": {"magnitude": width, "unit": "PT"}},
            "fields": "columnWidth",
        }})
    for ri, height in enumerate(heights):
        result.append({"updateTableRowProperties": {
            "objectId": object_id,
            "rowIndices": [ri],
            "tableRowProperties": {"minRowHeight": {"magnitude": height, "unit": "PT"}},
            "fields": "minRowHeight",
        }})
    table_range = {"location": {"rowIndex": 0, "columnIndex": 0},
                   "rowSpan": rows, "columnSpan": cols}
    result.append({"updateTableCellProperties": {
        "objectId": object_id,
        "tableRange": table_range,
        "tableCellProperties": {"contentAlignment": "MIDDLE"},
        "fields": "contentAlignment",
    }})
    for position, color, width in [
        ("INNER", "#000000", 1), ("OUTER", item["border"], 6)]:
        result.append({"updateTableBorderProperties": {
            "objectId": object_id,
            "tableRange": table_range,
            "borderPosition": position,
            "tableBorderProperties": {
                "tableBorderFill": {"solidFill": {"color": {"rgbColor": rgb(color)}}},
                "weight": {"magnitude": width, "unit": "PT"},
                "dashStyle": "SOLID",
            },
            "fields": "tableBorderFill.solidFill.color,weight,dashStyle",
        }})
    for ri, row in enumerate(cells):
        for ci, value in enumerate(row):
            location = {"rowIndex": ri, "columnIndex": ci}
            result.append({"insertText": {
                "objectId": object_id,
                "cellLocation": location,
                "insertionIndex": 0,
                "text": value["text"],
            }})
            result.append({"updateTextStyle": {
                "objectId": object_id,
                "cellLocation": location,
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": FONT,
                    "fontSize": {"magnitude": value["size"], "unit": "PT"},
                    "bold": bool(value["bold"]),
                    "foregroundColor": {"opaqueColor": {"rgbColor": rgb(value["color"])}},
                },
                "fields": "fontFamily,fontSize,bold,foregroundColor",
            }})
            result.append({"updateParagraphStyle": {
                "objectId": object_id,
                "cellLocation": location,
                "textRange": {"type": "ALL"},
                "style": {"alignment": "CENTER"},
                "fields": "alignment",
            }})
    return result


def _set_cell_border(tc_pr: etree._Element, edge: str, color: str, width_pt: float) -> None:
    tag = f"{{{A}}}ln{edge}"
    line = tc_pr.find(tag)
    if line is None:
        line = etree.SubElement(tc_pr, tag)
    line.set("w", str(round(width_pt * 12700)))
    for child in list(line):
        line.remove(child)
    fill = etree.SubElement(line, f"{{{A}}}solidFill")
    etree.SubElement(fill, f"{{{A}}}srgbClr", val=color.lstrip("#"))
    etree.SubElement(line, f"{{{A}}}prstDash", val="solid")


def _cell_text_body(cell_node: etree._Element, value: dict[str, object]) -> None:
    tx_body = cell_node.find("a:txBody", NS)
    if tx_body is None:
        tx_body = etree.Element(f"{{{A}}}txBody")
        cell_node.insert(0, tx_body)
    for child in list(tx_body):
        tx_body.remove(child)
    body_pr = etree.SubElement(tx_body, f"{{{A}}}bodyPr", anchor="ctr")
    body_pr.set("lIns", "90000")
    body_pr.set("rIns", "90000")
    body_pr.set("tIns", "45000")
    body_pr.set("bIns", "45000")
    etree.SubElement(tx_body, f"{{{A}}}lstStyle")
    para = etree.SubElement(tx_body, f"{{{A}}}p")
    etree.SubElement(para, f"{{{A}}}pPr", algn="ctr")
    run = etree.SubElement(para, f"{{{A}}}r")
    size = round(float(value["size"]) * 100)
    run_pr = etree.SubElement(run, f"{{{A}}}rPr", lang="en-US", sz=str(size))
    if value["bold"]:
        run_pr.set("b", "1")
    fill = etree.SubElement(run_pr, f"{{{A}}}solidFill")
    etree.SubElement(fill, f"{{{A}}}srgbClr", val=str(value["color"]).lstrip("#"))
    etree.SubElement(run_pr, f"{{{A}}}latin", typeface=FONT)
    etree.SubElement(run_pr, f"{{{A}}}ea", typeface=FONT)
    text_node = etree.SubElement(run, f"{{{A}}}t")
    text_node.text = str(value["text"])
    etree.SubElement(para, f"{{{A}}}endParaRPr", lang="en-US", sz=str(size))


def repair_pptx(input_path: Path, output_path: Path) -> int:
    """Restore the exact editable source-mapped tables in a local batch PPTX."""
    with ZipFile(input_path) as source:
        parts = {name: source.read(name) for name in source.namelist()}
    _, _, slide_rows = presentation_slides(parts)
    if len(slide_rows) < max(int(item["output"]) for item in TABLES):
        raise ValueError("PPTX is missing one or more mapped static slides")
    patched_cells = 0
    for item in TABLES:
        position = int(item["output"])
        slide_part = slide_rows[position - 1][2]
        root = etree.fromstring(parts[slide_part])
        object_id = str(item["table_id"]).rsplit("_i", 1)[1]
        frames = root.xpath(
            ".//p:graphicFrame[p:nvGraphicFramePr/p:cNvPr[@id=$fid]]",
            namespaces=NS, fid=object_id,
        )
        if len(frames) != 1:
            raise ValueError(f"output slide {position}: table {object_id} found {len(frames)} times")
        frame = frames[0]
        table_node = frame.find(".//a:tbl", NS)
        if table_node is None:
            raise ValueError(f"output slide {position}: table frame {object_id} has no table")
        row_nodes = table_node.findall("a:tr", NS)
        cells = item["cells"]
        if len(row_nodes) != len(cells):
            raise ValueError(
                f"output slide {position}: expected {len(cells)} rows, found {len(row_nodes)}"
            )
        widths_pt, heights_pt = dimensions(item)
        grid = table_node.find("a:tblGrid", NS)
        columns = grid.findall("a:gridCol", NS) if grid is not None else []
        if len(columns) != len(widths_pt):
            raise ValueError(
                f"output slide {position}: expected {len(widths_pt)} columns, found {len(columns)}"
            )
        for column, width in zip(columns, widths_pt):
            column.set("w", str(round(width * 12700)))
        for ri, (row_node, row_values, height) in enumerate(zip(row_nodes, cells, heights_pt)):
            row_node.set("h", str(round(height * 12700)))
            cell_nodes = row_node.findall("a:tc", NS)
            if len(cell_nodes) != len(row_values):
                raise ValueError(
                    f"output slide {position}, row {ri}: expected {len(row_values)} cells, found {len(cell_nodes)}"
                )
            for ci, (cell_node, value) in enumerate(zip(cell_nodes, row_values)):
                tc_pr = cell_node.find("a:tcPr", NS)
                if tc_pr is None:
                    tc_pr = etree.SubElement(cell_node, f"{{{A}}}tcPr")
                tc_pr.set("anchor", "ctr")
                border_specs = {
                    "L": (item["border"] if ci == 0 else "#000000", 6 if ci == 0 else 1),
                    "R": (item["border"] if ci == len(row_values) - 1 else "#000000", 6 if ci == len(row_values) - 1 else 1),
                    "T": (item["border"] if ri == 0 else "#000000", 6 if ri == 0 else 1),
                    "B": (item["border"] if ri == len(cells) - 1 else "#000000", 6 if ri == len(cells) - 1 else 1),
                }
                for edge, (color, width) in border_specs.items():
                    _set_cell_border(tc_pr, edge, color, width)
                _cell_text_body(cell_node, value)
                patched_cells += 1
        xfrm = frame.find("p:xfrm", NS)
        if xfrm is None:
            raise ValueError(f"output slide {position}: table frame has no transform")
        off = xfrm.find("a:off", NS)
        ext = xfrm.find("a:ext", NS)
        off.set("x", str(round((float(item["x"]) + float(item["col_edges"][0])) * 12700)))
        off.set("y", str(round((float(item["y"]) + float(item["row_edges"][0])) * 12700)))
        ext.set("cx", str(round(sum(widths_pt) * 12700)))
        ext.set("cy", str(round(sum(heights_pt) * 12700)))
        parts[slide_part] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_path, "w", ZIP_DEFLATED) as output:
        for name, content in parts.items():
            output.writestr(name, content)
    return patched_cells


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-map", action="store_true")
    parser.add_argument("--emit-requests", action="store_true")
    parser.add_argument("--start-output", type=int, default=0)
    parser.add_argument("--end-output", type=int, default=999)
    parser.add_argument("--map-path", type=Path, default=MAP_PATH)
    parser.add_argument("--repair-pptx", nargs=2, type=Path,
                        metavar=("INPUT_PPTX", "OUTPUT_PPTX"),
                        help="populate mapped editable table cells and exact geometry in a local PPTX")
    args = parser.parse_args()

    if args.repair_pptx:
        count = repair_pptx(*args.repair_pptx)
        print(f"repaired {len(TABLES)} tables / {count} editable cells into {args.repair_pptx[1]}")
    elif args.write_map:
        print(f"wrote {write_map(args.map_path)} cell rows to {args.map_path}")
    elif args.emit_requests:
        selected = [t for t in TABLES
                    if args.start_output <= int(t["output"]) <= args.end_output]
        print(json.dumps([r for t in selected for r in requests_for(t)],
                         separators=(",", ":")))
    else:
        print(f"tables={len(TABLES)} cells={sum(len(t['cells']) * len(t['cells'][0]) for t in TABLES)}")


if __name__ == "__main__":
    main()
