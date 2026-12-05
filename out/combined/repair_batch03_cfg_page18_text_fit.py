#!/usr/bin/env python3
"""Fit CFG page 18 narrative text and state rows after Google font substitution."""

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
SLIDE = "ppt/slides/slide18.xml"
FONT_SIZE_CENTIPOINTS = {"1635": "5600", "1637": "3200", "1638": "3200", "1643": "3200"}
CARD_TEXT_RIGHT = {
    **{str(i): 2_410_560 for i in (1834, 1835, 1836, 1837, 1841)},
    **{str(i): 5_698_080 for i in (1843, 1844, 1845, 1846, 1850)},
    **{str(i): 9_329_040 for i in (1852, 1853, 1854, 1855, 1857)},
    **{str(i): 12_458_880 for i in (1864, 1865, 1866, 1867, 1869)},
}


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        shapes = {}
        for shape in root.findall(".//p:sp", NS):
            c_nv = shape.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None:
                shapes[c_nv.get("id", "")] = shape
        required = set(FONT_SIZE_CENTIPOINTS) | set(CARD_TEXT_RIGHT)
        missing = required - shapes.keys()
        if missing:
            raise ValueError(f"Missing expected page-18 text objects: {sorted(missing)}")

        for object_id, size in FONT_SIZE_CENTIPOINTS.items():
            shape = shapes[object_id]
            if not "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip():
                raise ValueError(f"Page-18 object {object_id} has no text")
            for run_style in shape.findall(".//a:rPr", NS) + shape.findall(".//a:endParaRPr", NS):
                if run_style.get("sz") is not None:
                    run_style.set("sz", size)

        for object_id, right_edge in CARD_TEXT_RIGHT.items():
            shape = shapes[object_id]
            xfrm = shape.find("p:spPr/a:xfrm", NS)
            off = xfrm.find("a:off", NS) if xfrm is not None else None
            ext = xfrm.find("a:ext", NS) if xfrm is not None else None
            if off is None or ext is None:
                raise ValueError(f"Page-18 object {object_id} has no explicit geometry")
            current_right = int(off.get("x")) + int(ext.get("cx"))
            if current_right > right_edge:
                raise ValueError(f"Page-18 object {object_id} already exceeds its state card")
            ext.set("cx", str(right_edge - int(off.get("x"))))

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
