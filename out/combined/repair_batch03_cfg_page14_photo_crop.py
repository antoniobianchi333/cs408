#!/usr/bin/env python3
"""Crop the off-slide white padding from CFG page 14's portrait asset."""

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

# Pixel bounds around the divider and portrait in the original image5.png.
CROP = (213, 306, 648, 872)
EXPECTED = (4_160_160, -3_456_000, 8_227_800, 11_064_960)


def repair(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as src:
        rel_name = "ppt/slides/_rels/slide14.xml.rels"
        rel_root = ET.fromstring(src.read(rel_name))
        matching = [r for r in rel_root if r.get("Target") == "../media/image5.png"]
        if len(matching) != 1:
            raise ValueError(f"Expected one slide-14 relationship to image5.png, got {len(matching)}")

        slide_name = "ppt/slides/slide14.xml"
        slide = ET.fromstring(src.read(slide_name))
        target = None
        for pic in slide.findall(".//p:pic", NS):
            c_nv = pic.find("p:nvPicPr/p:cNvPr", NS)
            if c_nv is not None and c_nv.get("id") == "1491":
                target = pic
                break
        if target is None:
            raise ValueError("Could not find the page-14 portrait object 1491")

        xfrm = target.find("p:spPr/a:xfrm", NS)
        off = xfrm.find("a:off", NS) if xfrm is not None else None
        ext = xfrm.find("a:ext", NS) if xfrm is not None else None
        actual = (int(off.get("x")), int(off.get("y")), int(ext.get("cx")), int(ext.get("cy"))) if off is not None and ext is not None else None
        if actual != EXPECTED:
            raise ValueError(f"Unexpected page-14 portrait geometry: {actual!r}")

        media_name = "ppt/media/image5.png"
        image = Image.open(io.BytesIO(src.read(media_name))).convert("RGBA")
        if image.size != (648, 872):
            raise ValueError(f"Unexpected portrait image dimensions: {image.size!r}")
        left, top, right, bottom = CROP
        cropped = image.crop(CROP)
        scale_x = EXPECTED[2] / image.width
        scale_y = EXPECTED[3] / image.height
        new_off_x = EXPECTED[0] + round(left * scale_x)
        new_off_y = EXPECTED[1] + round(top * scale_y)
        new_ext_cx = round((right - left) * scale_x)
        new_ext_cy = round((bottom - top) * scale_y)
        off.set("x", str(new_off_x))
        off.set("y", str(new_off_y))
        ext.set("cx", str(new_ext_cx))
        ext.set("cy", str(new_ext_cy))
        slide_bytes = ET.tostring(slide, encoding="utf-8", xml_declaration=True)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as tmp:
            temp_path = Path(tmp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as dst:
                for info in src.infolist():
                    if info.filename == slide_name:
                        data = slide_bytes
                    elif info.filename == media_name:
                        buffer = io.BytesIO()
                        cropped.save(buffer, format="PNG")
                        data = buffer.getvalue()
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
