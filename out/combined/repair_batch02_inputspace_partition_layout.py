#!/usr/bin/env python3
"""Repair editable Input Space slide 11/15 example text geometry.

The imported source text boxes on slides 11 and 15 are narrower than their
visible single-line contents in the Fall PDFs. Google Slides consequently
wraps the examples into stacked characters. The same 9pt notes and text runs
remain editable. This repair widens only those existing text frames, using the
native measurements already confirmed on full-WIP output 51. Table geometry
is preserved exactly. Google import maps Source Sans Pro table text to Arial in
the pilot; restore the source table font as a revision-guarded native Google
edit after import, rather than changing table columns to compensate for that
font substitution.

Run after ``repair_batch02_inputspace_partition_photo_imports.py`` and before
expanding the static candidate:

  python3 out/combined/repair_batch02_inputspace_partition_layout.py \
    --input out/.build/batch-02/repaired/input-space-partition-photos-r95-static.pptx \
    --map out/.build/batch-02/assembled/batch-02-repaired-static-map.csv \
    --output out/.build/batch-02/repaired/input-space-partition-layout-r97-static.pptx

No text is rasterized or rewritten. The script verifies source slide identity,
shape IDs/text, original table-grid widths, and preserves all object order,
positions, heights, styles, and notes.
"""

from __future__ import annotations

import argparse
import csv
import posixpath
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}
EMU_PER_PT = 12700
INPUT_SPACE = "04-408st-input-space-partitioning.key"

# The source object geometry is resolved from the static candidate map.
# Existing WIP output 51 supplies Google-native widths that already render the
# slide-11 values on one line. Slide 15 uses the same matching widths, with the
# two ``b3, b4`` labels sized for their longer source text.
TEXT_SHAPES: dict[int, dict[str, int]] = {
    11: {
        "473": 1_092_300,  # null; 86.0 pt, confirmed by WIP output 51
        "474": 914_400,    # [1]; 72 pt, confirmed by WIP output 51
        "475": 914_400,    # [2]
        "476": 1_587_600,  # [3, 5]; 125 pt
        "477": 2_540_100,  # [3, 5, 10]; 200 pt
        "478": 914_400,    # [ ]
        "479": 1_333_500,  # ∈ b1; 105 pt, confirmed by WIP output 51
        "480": 1_333_500,
        "481": 1_333_500,
        "482": 1_333_500,
        "483": 1_333_500,
        "484": 1_333_500,
    },
    15: {
        "611": 1_092_300,  # null
        "612": 914_400,    # [1]
        "613": 914_400,    # [2]
        "614": 1_587_600,  # [3, 5]
        "615": 2_540_100,  # [3, 5, 10]
        "616": 914_400,    # [ ]
        "617": 1_333_500,  # ∈ b1
        "618": 2_032_000,  # ∈ b3, b4; 160 pt
        "619": 2_032_000,
        "620": 1_333_500,  # ∈ b4
        "621": 1_333_500,
        "622": 1_333_500,  # ∈ b2
    },
}

# Verify that the editable table's source dimensions and proportions are
# unchanged by this text-frame repair.
TABLE_GRIDS: dict[int, list[int]] = {
    11: [2_492_121, 1_291_844, 1_141_095, 1_196_086],
    15: [2_449_703, 1_044_702, 1_053_719, 1_104_646, 1_104_519],
}


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def slide_part_for_position(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is outside {len(slide_ids)} slides")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relationship = next(
        (node for node in rels.findall("rel:Relationship", NS)
         if node.get("Id") == rel_id),
        None,
    )
    if relationship is None:
        raise ValueError(f"slide position {position} has no package relationship")
    return posixpath.normpath(posixpath.join("ppt", relationship.get("Target", "")))


def mapped_targets(map_path: Path) -> dict[int, int]:
    with map_path.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    result: dict[int, int] = {}
    for row in rows:
        if (Path(row["source_filename"]).name != INPUT_SPACE
                or row.get("row_type") == "generated_divider"):
            continue
        try:
            order = int(row["source_keynote_slide_order"])
            position = int(row["output_slide"])
        except (TypeError, ValueError):
            continue
        if order in TEXT_SHAPES:
            if order in result:
                raise ValueError(f"static map has duplicate source slide {order}")
            result[order] = position
    missing = sorted(set(TEXT_SHAPES) - set(result))
    if missing:
        raise ValueError(f"static map lacks selected source slides {missing}")
    return result


def shape_by_id(slide: etree._Element, shape_id: str) -> etree._Element:
    matches = slide.xpath(
        f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{shape_id}"]]', namespaces=NS
    )
    if len(matches) != 1:
        raise ValueError(f"expected one text shape {shape_id}, found {len(matches)}")
    return matches[0]


def patch_text_shapes(slide: etree._Element, source_order: int) -> int:
    expected_ids = TEXT_SHAPES[source_order]
    found_ids = {
        node.get("id")
        for node in slide.xpath(".//p:sp/p:nvSpPr/p:cNvPr", namespaces=NS)
        if node.get("id") in expected_ids
    }
    if found_ids != set(expected_ids):
        raise ValueError(
            f"source slide {source_order}: shape ID drift; "
            f"missing {sorted(set(expected_ids)-found_ids)}"
        )
    changed = 0
    for shape_id, target_width in expected_ids.items():
        shape = shape_by_id(slide, shape_id)
        text = "".join(shape.xpath(".//a:t/text()", namespaces=NS))
        if not text:
            raise ValueError(f"source slide {source_order}: shape {shape_id} has no text")
        ext = shape.find("p:spPr/a:xfrm/a:ext", NS)
        if ext is None:
            raise ValueError(f"source slide {source_order}: shape {shape_id} lacks extents")
        current = int(ext.get("cx"))
        # Make the script safe to rerun without widening text frames again.
        if current < target_width:
            ext.set("cx", str(target_width))
            changed += 1
    return changed


def verify_table_grid(slide: etree._Element, source_order: int) -> None:
    frames = slide.xpath(".//p:graphicFrame[.//a:tbl]", namespaces=NS)
    targets = []
    for frame in frames:
        table = frame.find(".//a:tbl", NS)
        if table is None:
            continue
        cells = ["".join(tc.xpath(".//a:t/text()", namespaces=NS))
                 for tc in table.xpath("./a:tr/a:tc", namespaces=NS)]
        if "Characteristic" in cells:
            targets.append((frame, table))
    if len(targets) != 1:
        raise ValueError(
            f"source slide {source_order}: expected one Characteristic table, found {len(targets)}"
        )
    frame, table = targets[0]
    grid_cols = table.findall("a:tblGrid/a:gridCol", NS)
    actual = [int(column.get("w")) for column in grid_cols]
    expected = TABLE_GRIDS[source_order]
    if actual != expected:
        raise ValueError(
            f"source slide {source_order}: table grid drifted; "
            f"found {actual}, expected {expected}"
        )
    ext = frame.find("p:xfrm/a:ext", NS)
    if ext is None or int(ext.get("cx")) != sum(expected):
        raise ValueError(f"source slide {source_order}: table outer width drifted")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--map", dest="map_path", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    positions = mapped_targets(args.map_path)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.input) as source:
        bad = source.testzip()
        if bad:
            raise ValueError(f"input PPTX has corrupt member {bad}")
        infos = source.infolist()
        parts = {info.filename: source.read(info.filename) for info in infos}

    for source_order, position in positions.items():
        part = slide_part_for_position(parts, position)
        slide = etree.fromstring(parts[part])
        text_count = patch_text_shapes(slide, source_order)
        verify_table_grid(slide, source_order)
        parts[part] = xml_bytes(slide)
        print(
            f"source slide {source_order} -> static slide {position}: "
            f"widened {text_count} text frames; preserved source table grid"
        )

    with ZipFile(args.output, "w") as result:
        for info in infos:
            result.writestr(info, parts[info.filename])
    with ZipFile(args.output) as result:
        bad = result.testzip()
        if bad:
            raise ValueError(f"repaired PPTX failed ZIP integrity check at {bad}")
    print(f"Wrote editable layout repairs to {args.output}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
