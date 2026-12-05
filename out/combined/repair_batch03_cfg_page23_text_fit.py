#!/usr/bin/env python3
"""Fit the final long narrative bullet on CFG page 23 for Google Slides."""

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
SLIDE = "ppt/slides/slide23.xml"
OBJECT_ID = "2135"
EXPECTED_TEXT = "Reaching a fault does not mean it triggers an error state"


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        root = ET.fromstring(src.read(SLIDE))
        shape = None
        for candidate in root.findall(".//p:sp", NS):
            c_nv = candidate.find("p:nvSpPr/p:cNvPr", NS)
            if c_nv is not None and c_nv.get("id") == OBJECT_ID:
                shape = candidate
                break
        if shape is None:
            raise ValueError(f"Missing expected page-23 text object {OBJECT_ID}")
        actual = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
        if actual != EXPECTED_TEXT:
            raise ValueError(f"Unexpected page-23 text: {actual!r}")
        for style in shape.findall(".//a:rPr", NS) + shape.findall(".//a:endParaRPr", NS):
            if style.get("sz") is not None:
                style.set("sz", "3300")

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
