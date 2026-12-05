#!/usr/bin/env python3
"""Fit CFG page 7 title and narrative text after Google font substitution."""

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
SLIDE = "ppt/slides/slide7.xml"
FONT_SIZES = {"967": "5400", **{str(i): "3200" for i in (969, 970, 972, 974, 976, 991)}}
EXPECTED_TEXT = {
    "967": "A better representation",
    "969": "Most test requirements are defined using a program’s",
    "970": "control flow graph (CFG)",
    "972": "More structured representation than program text",
    "974": "Many metrics of test quality are defined in terms of CFGs",
    "976": "Nodes represent control-free sequences of statements",
    "991": "Edges represent branches",
}


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        shapes = {}
        for shape in root.findall(".//p:sp", NS):
            c_nv = shape.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None:
                shapes[c_nv.get("id", "")] = shape
        missing = set(EXPECTED_TEXT) - shapes.keys()
        if missing:
            raise ValueError(f"Missing expected page-7 text objects: {sorted(missing)}")

        for object_id, expected in EXPECTED_TEXT.items():
            shape = shapes[object_id]
            actual = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if actual != expected:
                raise ValueError(f"Unexpected text in page-7 object {object_id}: {actual!r}")
            size = FONT_SIZES[object_id]
            for style in shape.findall(".//a:rPr", NS) + shape.findall(".//a:endParaRPr", NS):
                if style.get("sz") is not None:
                    style.set("sz", size)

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
