#!/usr/bin/env python3
"""Remove duplicate CFG page-2 labels and recreate them above the diagram."""

from __future__ import annotations

import argparse
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P, "a": A}
ET.register_namespace("a", A)
ET.register_namespace("p", P)

LABELS = (
    (9001, "Black", 5_270_760, 5_964_120, 4_068_360, 1_567_080),
    (9002, "Box SUT", 4_479_120, 7_653_240, 5_631_840, 1_567_080),
)
TARGET_IDS = {"283", "287", "288", "290"}


def make_label(object_id: int, text: str, x: int, y: int, cx: int, cy: int) -> ET.Element:
    sp = ET.Element(f"{{{P}}}sp")
    nv = ET.SubElement(sp, f"{{{P}}}nvSpPr")
    ET.SubElement(nv, f"{{{P}}}cNvPr", {"id": str(object_id), "name": f"{text} label"})
    ET.SubElement(nv, f"{{{P}}}cNvSpPr", {"txBox": "1"})
    ET.SubElement(nv, f"{{{P}}}nvPr")

    sp_pr = ET.SubElement(sp, f"{{{P}}}spPr")
    xfrm = ET.SubElement(sp_pr, f"{{{A}}}xfrm")
    ET.SubElement(xfrm, f"{{{A}}}off", {"x": str(x), "y": str(y)})
    ET.SubElement(xfrm, f"{{{A}}}ext", {"cx": str(cx), "cy": str(cy)})
    geom = ET.SubElement(sp_pr, f"{{{A}}}prstGeom", {"prst": "rect"})
    ET.SubElement(geom, f"{{{A}}}avLst")
    ET.SubElement(sp_pr, f"{{{A}}}noFill")
    line = ET.SubElement(sp_pr, f"{{{A}}}ln", {"w": "0"})
    ET.SubElement(line, f"{{{A}}}noFill")

    tx = ET.SubElement(sp, f"{{{P}}}txBody")
    body = ET.SubElement(tx, f"{{{A}}}bodyPr", {"lIns": "0", "rIns": "0", "tIns": "0", "bIns": "0", "anchor": "t"})
    ET.SubElement(body, f"{{{A}}}noAutofit")
    ET.SubElement(tx, f"{{{A}}}lstStyle")
    para = ET.SubElement(tx, f"{{{A}}}p")
    run = ET.SubElement(para, f"{{{A}}}r")
    rpr = ET.SubElement(run, f"{{{A}}}rPr", {"lang": "en-US", "sz": "10600", "b": "0"})
    fill = ET.SubElement(rpr, f"{{{A}}}solidFill")
    ET.SubElement(fill, f"{{{A}}}srgbClr", {"val": "FFFFFF"})
    ET.SubElement(rpr, f"{{{A}}}latin", {"typeface": "Source Sans Pro"})
    ET.SubElement(run, f"{{{A}}}t").text = text
    end = ET.SubElement(para, f"{{{A}}}endParaRPr", {"lang": "en-US", "sz": "10600"})
    ET.SubElement(end, f"{{{A}}}latin", {"typeface": "Source Sans Pro"})
    return sp


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        slide_name = "ppt/slides/slide2.xml"
        root = ET.fromstring(src.read(slide_name))
        tree = root.find("p:cSld/p:spTree", NS)
        if tree is None:
            raise ValueError("slide2.xml is missing p:spTree")

        found: dict[str, str] = {}
        for child in list(tree):
            if child.tag != f"{{{P}}}sp":
                continue
            c_nv = child.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None and c_nv.get("id") in TARGET_IDS:
                found[c_nv.get("id", "")] = "".join(t.text or "" for t in child.findall(".//a:t", NS)).strip()
                tree.remove(child)
        expected = {"283": "Black", "287": "Box SUT", "288": "Black", "290": "Box SUT"}
        if found != expected:
            raise ValueError(f"Unexpected page-2 label set: {found!r}")

        for label in LABELS:
            tree.append(make_label(*label))
        new_ids = [e.get("id") for e in tree.findall("p:sp/p:nvSpPr/p:cNvPr", NS)]
        if len(new_ids) != len(set(new_ids)):
            raise ValueError("The repaired slide has duplicate shape IDs")
        replacement = ET.tostring(root, encoding="utf-8", xml_declaration=True)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    data = replacement if info.filename == slide_name else src.read(info.filename)
                    dst.writestr(info, data)
            temp_path.replace(output_path)
        finally:
            temp_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    repair(args.input, args.output)
    print(args.output)


if __name__ == "__main__":
    main()
