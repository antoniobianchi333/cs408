#!/usr/bin/env python3
"""Keep only the source-visible upper portrait in CFG page 4's photo asset."""

from __future__ import annotations

import argparse
import io
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P, "a": A}
ET.register_namespace("a", A)
ET.register_namespace("p", P)

MEDIA = "ppt/media/image1.png"
CROP = (0, 0, 384, 384)
SLIDE = "ppt/slides/slide4.xml"
EXPECTED_GEOMETRY = (-66_600, 0, 9_753_120, 9_753_120)


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        uses = []
        for name in src.namelist():
            if name.startswith("ppt/slides/_rels/slide") and name.endswith(".xml.rels"):
                if "../media/image1.png" in src.read(name).decode("utf-8"):
                    uses.append(name)
        if uses != ["ppt/slides/_rels/slide4.xml.rels"]:
            raise ValueError(f"Expected image1.png only on slide 4, found {uses!r}")

        slide = ET.fromstring(src.read(SLIDE))
        target = None
        for pic in slide.findall(".//p:pic", NS):
            c_nv = pic.find("p:nvPicPr/p:cNvPr", NS)
            if c_nv is not None and c_nv.get("id") == "506":
                target = pic
                break
        if target is None:
            raise ValueError("Could not find the page-4 photo object 506")
        xfrm = target.find("p:spPr/a:xfrm", NS)
        off = xfrm.find("a:off", NS) if xfrm is not None else None
        ext = xfrm.find("a:ext", NS) if xfrm is not None else None
        actual = (int(off.get("x")), int(off.get("y")), int(ext.get("cx")), int(ext.get("cy"))) if off is not None and ext is not None else None
        if actual != EXPECTED_GEOMETRY:
            raise ValueError(f"Unexpected page-4 photo geometry: {actual!r}")
        ext.set("cx", str(EXPECTED_GEOMETRY[2] // 2))
        ext.set("cy", str(EXPECTED_GEOMETRY[3] // 2))
        slide_bytes = ET.tostring(slide, encoding="utf-8", xml_declaration=True)

        image = Image.open(io.BytesIO(src.read(MEDIA))).convert("RGB")
        if image.size != (768, 768):
            raise ValueError(f"Unexpected CFG page-4 photo dimensions: {image.size!r}")
        cropped = image.crop(CROP)
        if cropped.width != cropped.height:
            raise ValueError("The source photo crop must preserve the square frame aspect ratio")
        buffer = io.BytesIO()
        cropped.save(buffer, format="PNG")
        replacement = buffer.getvalue()

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    if info.filename == MEDIA:
                        data = replacement
                    elif info.filename == SLIDE:
                        data = slide_bytes
                    else:
                        data = src.read(info.filename)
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
