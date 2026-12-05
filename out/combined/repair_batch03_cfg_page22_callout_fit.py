#!/usr/bin/env python3
"""Fit CFG page 22's two question lines inside the slanted callout."""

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
SLIDE = "ppt/slides/slide22.xml"
FONT_SIZE_CENTIPOINTS = "3300"
EXPECTED = {
    "2104": "How many execution paths does this program have?",
    "2105": "How many test paths?",
}


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        shapes = {}
        for shape in root.findall(".//p:sp", NS):
            c_nv = shape.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None:
                shapes[c_nv.get("id", "")] = shape
        for object_id, expected_text in EXPECTED.items():
            shape = shapes.get(object_id)
            if shape is None:
                raise ValueError(f"Missing expected page-22 callout object {object_id}")
            actual_text = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if actual_text != expected_text:
                raise ValueError(f"Unexpected page-22 callout text for {object_id}: {actual_text!r}")
            for run_style in shape.findall(".//a:rPr", NS) + shape.findall(".//a:endParaRPr", NS):
                if run_style.get("sz") is not None:
                    run_style.set("sz", FONT_SIZE_CENTIPOINTS)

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
