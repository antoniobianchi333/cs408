#!/usr/bin/env python3
"""Fit CFG page 20 text and correct a malformed software word."""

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
SLIDE = "ppt/slides/slide20.xml"
FONT_SIZES = {
    **{str(i): "3000" for i in (1936, 1938, 1939, 1941, 1951)},
    **{str(i): "2600" for i in (1987, 1990)},
    **{str(i): "2800" for i in (1997, 1998, 2000)},
}
EXPECTED_TEXT = {
    "1936": "Every execution trace corresponds to a test path:",
    "1938": "The test path is simply the sequence of basic blocks",
    "1939": "executed during test",
    "1941": 'If so"ware is deterministic, then each test case gives',
    "1951": "exactly one test path",
    "1987": "Test case: [x ↦ 5] ↦ test path: [C2, BB5, BB7]",
    "1990": "Test case: [x ↦ 2] ↦ test path: [C2, BB3, BB7]",
    "1997": "Key Idea: making hypotheses about the relationships",
    "1998": "between test paths and execution paths allows us to define",
    "2000": "criteria on test cases in terms of test paths",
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
            raise ValueError(f"Missing expected page-20 text objects: {sorted(missing)}")

        for object_id, expected in EXPECTED_TEXT.items():
            shape = shapes[object_id]
            actual = "".join(t.text or "" for t in shape.findall(".//a:t", NS)).strip()
            if actual != expected:
                raise ValueError(f"Unexpected text in page-20 object {object_id}: {actual!r}")
            for node in shape.findall(".//a:t", NS):
                if node.text:
                    node.text = node.text.replace('so"ware', "software")
            for style in shape.findall(".//a:rPr", NS) + shape.findall(".//a:endParaRPr", NS):
                if style.get("sz") is not None:
                    style.set("sz", FONT_SIZES[object_id])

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
