#!/usr/bin/env python3
"""Match CFG graph highlight fills to the Fall PDF's rendered green."""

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
TARGETS = {
    2: "100",
    3: "324",
    5: "561",
    6: "797",
    18: "1662",
    26: "2320",
    27: "2576",
}


def repair(input_path: Path, output_path: Path) -> None:
    replacements: dict[str, bytes] = {}
    with zipfile.ZipFile(input_path, "r") as src:
        for page, object_id in TARGETS.items():
            member = f"ppt/slides/slide{page}.xml"
            root = ET.fromstring(src.read(member))
            shape = None
            for candidate in root.findall(".//p:sp", NS):
                c_nv = candidate.find("p:nvSpPr/p:cNvPr", NS)
                if c_nv is not None and c_nv.get("id") == object_id:
                    shape = candidate
                    break
            if shape is None:
                raise ValueError(f"Missing recap highlight shape {object_id} on page {page}")
            fill = shape.find("p:spPr/a:solidFill/a:srgbClr", NS)
            if fill is None or fill.get("val", "").upper() not in {"008F00", "9CD39C"}:
                raise ValueError(f"Unexpected recap highlight fill on page {page}")
            fill.set("val", "9CD39C")
            replacements[member] = ET.tostring(root, encoding="utf-8", xml_declaration=True)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    dst.writestr(info, replacements.get(info.filename, src.read(info.filename)))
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
