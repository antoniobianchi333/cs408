#!/usr/bin/env python3
"""Render and extract the four AppleSymbols glyphs from exact Fall PDF page 50.

Google Slides imports the original AppleSymbols text as a horizontal Arial
subset glyph. These tiny transparent PNGs preserve only the four rotated
source glyphs; labels, boxes, and connectors remain native editable objects.
All rendered outputs are written under ignored out/.build/.
"""

from __future__ import annotations

import argparse
import math
import subprocess
from pathlib import Path

from PIL import Image


BOUNDS = {
    # Exact text bounding boxes from pdftotext -bbox-layout, in PDF points.
    "1580": (384.707900, 462.782299, 418.515303, 521.470300),
    "1582": (677.352380, 472.684828, 736.040379, 507.141000),
    "1585": (386.469974, 621.820400, 419.191500, 680.508401),
    "1587": (663.734900, 617.088399, 697.542303, 675.776400),
}
PAGE_WIDTH_PT = 1024
PAGE_HEIGHT_PT = 768
RENDER_DPI = 300
PAD_PT = 1.5


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_pdf", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--pdftoppm", default="pdftoppm")
    args = parser.parse_args()
    if not args.source_pdf.is_file():
        parser.error(f"source PDF not found: {args.source_pdf}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    prefix = args.output_dir / "source50"
    subprocess.run(
        [
            args.pdftoppm,
            "-f",
            "50",
            "-l",
            "50",
            "-png",
            "-r",
            str(RENDER_DPI),
            str(args.source_pdf),
            str(prefix),
        ],
        check=True,
    )
    rendered = args.output_dir / "source50-50.png"
    if not rendered.is_file():
        raise FileNotFoundError(f"expected rendered source page: {rendered}")
    page = Image.open(rendered).convert("RGB")
    scale_x = page.width / PAGE_WIDTH_PT
    scale_y = page.height / PAGE_HEIGHT_PT

    for number, (x0, y0, x1, y1) in BOUNDS.items():
        left = math.floor((x0 - PAD_PT) * scale_x)
        top = math.floor((y0 - PAD_PT) * scale_y)
        right = math.ceil((x1 + PAD_PT) * scale_x)
        bottom = math.ceil((y1 + PAD_PT) * scale_y)
        crop = page.crop((left, top, right, bottom))
        rgba = Image.new("RGBA", crop.size, (0, 0, 0, 0))
        pixels = []
        for red, green, blue in crop.getdata():
            if max(red, green, blue) - min(red, green, blue) > 12:
                alpha = 0
            else:
                alpha = 255 - round((red + green + blue) / 3)
            pixels.append((0, 0, 0, alpha))
        rgba.putdata(pixels)
        output = args.output_dir / f"symbol-{number}.png"
        rgba.save(output, optimize=True)
        print(f"{output} {rgba.width}x{rgba.height}")

    # Build one transparent image for this single repeated glyph group so each
    # Google state uses one local image sidecar. The empty rectangle between
    # glyphs remains transparent; it does not flatten the boxes or connectors.
    x0 = min(v[0] for v in BOUNDS.values()) - PAD_PT
    y0 = min(v[1] for v in BOUNDS.values()) - PAD_PT
    x1 = max(v[2] for v in BOUNDS.values()) + PAD_PT
    y1 = max(v[3] for v in BOUNDS.values()) + PAD_PT
    left = math.floor(x0 * scale_x)
    top = math.floor(y0 * scale_y)
    right = math.ceil(x1 * scale_x)
    bottom = math.ceil(y1 * scale_y)
    composite = Image.new("RGBA", (right - left, bottom - top), (0, 0, 0, 0))
    for number, (gx0, gy0, gx1, gy1) in BOUNDS.items():
        glyph = Image.open(args.output_dir / f"symbol-{number}.png").convert("RGBA")
        gx = math.floor((gx0 - PAD_PT) * scale_x) - left
        gy = math.floor((gy0 - PAD_PT) * scale_y) - top
        composite.alpha_composite(glyph, (gx, gy))
    group_path = args.output_dir / "symbol-group.png"
    composite.save(group_path, optimize=True)
    print(f"{group_path} {composite.width}x{composite.height}")


if __name__ == "__main__":
    main()
