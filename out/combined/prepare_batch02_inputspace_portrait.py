#!/usr/bin/env python3
"""Crop the exact Input Space speaker portrait for native Slides replacement.

Google's Round66 import displays the wrong embedded flyer on source PDF pages
17–18. This extracts only the portrait region from the exact Fall 2026 PDF;
the rest of each slide stays native and editable.
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE_PDF = ROOT / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
DEFAULT_OUTPUT = ROOT / "out/.build/batch-02/assets/inputspace-speaker-portrait.png"
PAGE = 17
DPI = 120
CROP = (0, 938, 220, 1280)
EXPECTED_RENDER_SIZE = (1707, 1280)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-pdf", type=Path, default=SOURCE_PDF)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    if not args.source_pdf.is_file():
        raise SystemExit(f"missing exact source PDF: {args.source_pdf}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    prefix = args.output.parent / "inputspace-source-page-17"
    subprocess.run([
        "pdftoppm", "-png", "-r", str(DPI), "-f", str(PAGE), "-l", str(PAGE),
        str(args.source_pdf), str(prefix),
    ], check=True)
    rendered = prefix.with_name(f"{prefix.name}-{PAGE}.png")
    with Image.open(rendered) as page:
        if page.size != EXPECTED_RENDER_SIZE:
            raise SystemExit(
                f"unexpected rendered page size {page.size}; expected {EXPECTED_RENDER_SIZE}"
            )
        portrait = page.convert("RGB").crop(CROP)
        if portrait.size != (220, 342):
            raise SystemExit(f"unexpected portrait crop size: {portrait.size}")
        portrait.save(args.output, format="PNG", optimize=True)
    rendered.unlink()
    print(f"wrote {args.output} ({portrait.width}x{portrait.height})")


if __name__ == "__main__":
    main()
