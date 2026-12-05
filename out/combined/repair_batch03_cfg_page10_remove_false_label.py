#!/usr/bin/env python3
"""Remove an extraneous PDF-conversion text box from CFG page 10."""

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
SLIDE = "ppt/slides/slide10.xml"
TARGET_ID = "1290"
EXPECTED_GEOMETRY = (8_165_160, 7_818_840, 605_880, 295_920)


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        tree = root.find("p:cSld/p:spTree", NS)
        if tree is None:
            raise ValueError("slide10.xml is missing p:spTree")
        target = None
        for shape in tree.findall("p:sp", NS):
            c_nv = shape.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is None or c_nv.get("id") != TARGET_ID:
                continue
            text = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            xfrm = shape.find("p:spPr/a:xfrm", NS)
            off = xfrm.find("a:off", NS) if xfrm is not None else None
            ext = xfrm.find("a:ext", NS) if xfrm is not None else None
            geometry = (int(off.get("x")), int(off.get("y")), int(ext.get("cx")), int(ext.get("cy"))) if off is not None and ext is not None else None
            if text != "false" or geometry != EXPECTED_GEOMETRY:
                raise ValueError(f"Unexpected page-10 artifact: text={text!r}, geometry={geometry!r}")
            target = shape
            break
        if target is None:
            raise ValueError("Could not find the extra page-10 'false' text object")
        tree.remove(target)
        replacement = ET.tostring(root, encoding="utf-8", xml_declaration=True)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    data = replacement if info.filename == SLIDE else src.read(info.filename)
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
