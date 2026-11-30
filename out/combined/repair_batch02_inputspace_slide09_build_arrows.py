#!/usr/bin/env python3
"""Restore editable arrow paths across Input Space slide 9 build states.

Candidate outputs 174–178 contain the first arrow (shape 438); outputs
176–178 also contain the second (shape 443). The PPTX conversion preserves
both custom paths as editable shapes but gives them oversized, off-slide
transforms. Restore the source Keynote bounds and endpoints on every state
where each arrow is visible. The Fall PDF's arrowheads point to “Choose” and
“block” in Step 2; Google maps DrawingML ``tailEnd`` to the path endpoint.

Example:
  python3 out/combined/repair_batch02_inputspace_slide09_build_arrows.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r109.pptx \
    --output out/.build/batch-02/assembled/batch-02-build-expansion-r111.pptx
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
ARROW_STATES = {
    174: ("438",),
    175: ("438",),
    176: ("438", "443"),
    177: ("438", "443"),
    178: ("438", "443"),
}
ARROW_LAYOUTS = {
    # Google maps the imported DrawingML tailEnd marker to the path endpoint.
    # Put the callout at the path start so the editable arrowhead points at
    # the highlighted source term, as it does in the Fall PDF.
    "438": ((325.7193, 416.4567, 300.4159, 222.3480), (100000, 100000), (0, 0)),
    "443": ((349.3282, 419.3286, 516.8269, 191.3851), (0, 100000), (100000, 0)),
}


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def slide_part_at(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if len(slide_ids) != 356:
        raise ValueError(f"expected 356 ordered candidate slides, found {len(slide_ids)}")
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is out of range")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relationship = next((item for item in rels.findall("rel:Relationship", NS)
                         if item.get("Id") == rel_id), None)
    if relationship is None or not relationship.get("Target"):
        raise ValueError(f"candidate output {position} has no slide relationship")
    target = relationship.get("Target")
    return (posixpath.normpath(target.lstrip("/")) if target.startswith("/")
            else posixpath.normpath(posixpath.join("ppt", target)))


def set_path(slide: etree._Element, shape_id: str,
             bbox: tuple[float, float, float, float],
             start: tuple[int, int], end: tuple[int, int]) -> None:
    matches = slide.xpath(
        ".//p:sp[p:nvSpPr/p:cNvPr[@id=$sid]]", namespaces=NS, sid=shape_id
    )
    if len(matches) != 1:
        raise ValueError(f"expected one editable arrow shape {shape_id}, found {len(matches)}")
    shape = matches[0]
    transform = shape.find("p:spPr/a:xfrm", NS)
    if transform is None:
        raise ValueError(f"arrow shape {shape_id} has no editable transform")
    offset, extent = transform.find("a:off", NS), transform.find("a:ext", NS)
    if offset is None or extent is None:
        raise ValueError(f"arrow shape {shape_id} has incomplete transform")
    x, y, width, height = bbox
    offset.set("x", str(round(x * EMU_PER_PT)))
    offset.set("y", str(round(y * EMU_PER_PT)))
    extent.set("cx", str(round(width * EMU_PER_PT)))
    extent.set("cy", str(round(height * EMU_PER_PT)))

    path_list = shape.find("p:spPr/a:custGeom/a:pathLst", NS)
    if path_list is None:
        raise ValueError(f"arrow shape {shape_id} has no custom editable path")
    paths = path_list.findall("a:path", NS)
    if len(paths) != 1:
        raise ValueError(f"expected one custom path for shape {shape_id}, found {len(paths)}")
    path = paths[0]
    path.set("w", "100000")
    path.set("h", "100000")
    for child in list(path):
        path.remove(child)
    move = etree.SubElement(path, f"{{{A}}}moveTo")
    etree.SubElement(move, f"{{{A}}}pt", x=str(start[0]), y=str(start[1]))
    line = etree.SubElement(path, f"{{{A}}}lnTo")
    etree.SubElement(line, f"{{{A}}}pt", x=str(end[0]), y=str(end[1]))
    tail = shape.find("p:spPr/a:ln/a:tailEnd", NS)
    if tail is not None:
        tail.set("type", "triangle")


def repair(source_path: Path, output_path: Path) -> None:
    with ZipFile(source_path) as source:
        bad = source.testzip()
        if bad:
            raise ValueError(f"input PPTX has corrupt member {bad}")
        parts = {item.filename: source.read(item.filename) for item in source.infolist()}

    for position, shape_ids in ARROW_STATES.items():
        part = slide_part_at(parts, position)
        slide = etree.fromstring(parts[part])
        for shape_id in shape_ids:
            bbox, start, end = ARROW_LAYOUTS[shape_id]
            set_path(slide, shape_id, bbox, start, end)
        parts[part] = xml_bytes(slide)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_path, "w", ZIP_DEFLATED) as output:
        for name, data in parts.items():
            output.writestr(name, data)

    with ZipFile(output_path) as check:
        bad = check.testzip()
        if bad:
            raise ValueError(f"output PPTX has corrupt member {bad}")
        if len(check.namelist()) != 1705:
            raise ValueError(f"package part count changed: {len(check.namelist())}, expected 1705")
        for position, shape_ids in ARROW_STATES.items():
            slide = etree.fromstring(check.read(slide_part_at(
                {"ppt/presentation.xml": check.read("ppt/presentation.xml"),
                 "ppt/_rels/presentation.xml.rels": check.read("ppt/_rels/presentation.xml.rels")},
                position,
            )))
            for shape_id in shape_ids:
                bbox = ARROW_LAYOUTS[shape_id][0]
                shape = slide.xpath(
                    ".//p:sp[p:nvSpPr/p:cNvPr[@id=$sid]]", namespaces=NS, sid=shape_id
                )[0]
                off = shape.find("p:spPr/a:xfrm/a:off", NS)
                ext = shape.find("p:spPr/a:xfrm/a:ext", NS)
                actual = tuple(round(int(off.get(k)) / EMU_PER_PT, 3) for k in ("x", "y")) + \
                         tuple(round(int(ext.get(k)) / EMU_PER_PT, 3) for k in ("cx", "cy"))
                expected = tuple(round(value, 3) for value in bbox)
                if actual != expected:
                    raise ValueError(f"output {position} arrow {shape_id} bounds {actual} != {expected}")
                path = shape.find("p:spPr/a:custGeom/a:pathLst/a:path", NS)
                points = path.xpath("./a:moveTo/a:pt | ./a:lnTo/a:pt", namespaces=NS)
                expected_points = ARROW_LAYOUTS[shape_id][1:]
                actual_points = tuple((int(point.get("x")), int(point.get("y"))) for point in points)
                if actual_points != expected_points:
                    raise ValueError(
                        f"output {position} arrow {shape_id} path {actual_points} != {expected_points}"
                    )
        count = len(etree.fromstring(check.read("ppt/presentation.xml")).xpath(
            "//p:sldId", namespaces=NS
        ))
        if count != 356:
            raise ValueError(f"candidate slide count changed: {count}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        parser.error("input and output must differ")
    repair(args.input, args.output)
    print("Restored editable Input Space slide 9 arrows 438 and 443 on outputs 174–178.")
    print(f"Validated 356-slide package and ZIP CRC: {args.output} ({args.output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
