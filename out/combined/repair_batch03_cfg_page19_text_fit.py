#!/usr/bin/env python3
"""Correct a PDF text-mapping typo and fit CFG page 19 example paths."""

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
SLIDE = "ppt/slides/slide19.xml"
FONT_SIZE_CENTIPOINTS = "2900"


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        shapes = {}
        for shape in root.findall(".//p:sp", NS):
            c_nv = shape.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None:
                shapes[c_nv.get("id", "")] = shape
        for object_id in ("1879", "1925", "1928"):
            if object_id not in shapes:
                raise ValueError(f"Missing expected page-19 text object {object_id}")

        typo_shape = shapes["1879"]
        typo_run = next((r for r in typo_shape.findall(".//a:r", NS) if (r.find("a:t", NS).text or "").startswith("If so\"ware is ")), None)
        if typo_run is None:
            raise ValueError("Expected source-text typo 'If so\"ware is ' was not found")
        typo_run.find("a:t", NS).text = "If software is "

        for object_id in ("1925", "1928"):
            shape = shapes[object_id]
            text = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if not text.startswith("Test case:") or "test path:" not in text:
                raise ValueError(f"Unexpected page-19 example text in object {object_id}: {text!r}")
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
