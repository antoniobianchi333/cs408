#!/usr/bin/env python3
"""Restore the two editable arrow paths on Input Space Partitioning page 9.

Keynote's line-draw bounds are available in the tracked object crosswalk. The
converted PPTX retained custom paths but imported them with oversized,
off-canvas transforms. This repair preserves both as editable custom paths,
places them at their source bounds, and points their arrowheads at the terms.

Example:
  python3 out/combined/repair_batch02_inputspace_page9_arrows.py \
    --input out/.build/batch-02/assembled/batch-02-repaired-static.pptx \
    --output out/.build/batch-02/assembled/batch-02-page9-arrows-repaired.pptx
"""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P, "a": A}
EMU_PER_PT = 12700


def pt(value: float) -> str:
    return str(round(value * EMU_PER_PT))


def repair_shape(root: etree._Element, shape_id: str, bbox: tuple[float, ...],
                 start: tuple[int, int], end: tuple[int, int]) -> None:
    matches = root.xpath(
        ".//p:sp[p:nvSpPr/p:cNvPr[@id=$sid]]", namespaces=NS, sid=shape_id
    )
    if len(matches) != 1:
        raise ValueError(f"expected one page-9 editable shape {shape_id}, found {len(matches)}")
    shape = matches[0]
    x, y, width, height = bbox
    xfrm = shape.find("p:spPr/a:xfrm", NS)
    if xfrm is None:
        raise ValueError(f"shape {shape_id} has no editable transform")
    off, ext = xfrm.find("a:off", NS), xfrm.find("a:ext", NS)
    off.set("x", pt(x)); off.set("y", pt(y))
    ext.set("cx", pt(width)); ext.set("cy", pt(height))
    path_list = shape.find("p:spPr/a:custGeom/a:pathLst", NS)
    if path_list is None:
        raise ValueError(f"shape {shape_id} has no custom editable path")
    paths = path_list.findall("a:path", NS)
    if len(paths) != 1:
        raise ValueError(f"expected one path for shape {shape_id}, found {len(paths)}")
    path = paths[0]
    path.set("w", "100000"); path.set("h", "100000")
    for child in list(path):
        path.remove(child)
    move = etree.SubElement(path, f"{{{A}}}moveTo")
    etree.SubElement(move, f"{{{A}}}pt", x=str(start[0]), y=str(start[1]))
    line = etree.SubElement(path, f"{{{A}}}lnTo")
    etree.SubElement(line, f"{{{A}}}pt", x=str(end[0]), y=str(end[1]))
    tail = shape.find("p:spPr/a:ln/a:tailEnd", NS)
    if tail is not None:
        tail.set("type", "triangle")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    with ZipFile(args.input) as source:
        parts = {item.filename: source.read(item.filename) for item in source.infolist()}
    slide = etree.fromstring(parts["ppt/slides/slide49.xml"])
    # Bboxes are the exact Keynote drawable bounds from the object crosswalk.
    # Google maps DrawingML tailEnd to the path endpoint. Keep each callout at
    # the path start so the arrowhead points to the Fall PDF targets: “Choose”
    # and “block” in Step 2.
    repair_shape(slide, "438", (325.7193, 416.4567, 300.4159, 222.3480),
                 (100000, 100000), (0, 0))
    repair_shape(slide, "443", (349.3282, 419.3286, 516.8269, 191.3851),
                 (0, 100000), (100000, 0))
    parts["ppt/slides/slide49.xml"] = etree.tostring(
        slide, xml_declaration=True, encoding="UTF-8", standalone=True
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
        for name, data in parts.items():
            target.writestr(name, data)
    print(f"Repaired editable arrow paths 438 and 443: {args.output}")


if __name__ == "__main__":
    main()
