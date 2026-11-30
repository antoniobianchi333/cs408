#!/usr/bin/env python3
"""Extract only the exact Fall photo regions for Input Space slides 11, 13–15.

The imported picture frames in the Batch 2 WIP show the uncropped flyer image
and are shifted right relative to the exact Fall PDF.  These PNGs preserve
only the source photo object; slide text, tables, and diagrams remain native.
Generated files are rebuildable scratch assets under out/.build/.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from PIL import Image


ROOT = Path(__file__).resolve().parents[2]
SOURCE_PDF = ROOT / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
OUTPUT_DIR = ROOT / "out/.build/batch-02/assets"
DPI = 120
EXPECTED_PAGE_SIZE = (1707, 1280)

# Pixel bounds at 120 dpi, measured from the exact Fall PDF render. Each crop
# is the portrait photo object at the lower-left of its source slide.
PHOTO_BOUNDS = {
    11: (0, 833, 326, 1280),
    13: (0, 833, 326, 1280),
    14: (0, 833, 326, 1280),
    15: (0, 833, 326, 1280),
}


def main() -> None:
    if not SOURCE_PDF.is_file():
        raise SystemExit(f"missing exact source PDF: {SOURCE_PDF}")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for page_number, bounds in PHOTO_BOUNDS.items():
        prefix = OUTPUT_DIR / f"inputspace-partition-photo-source-page-{page_number}"
        subprocess.run(
            [
                "pdftoppm",
                "-png",
                "-r",
                str(DPI),
                "-f",
                str(page_number),
                "-l",
                str(page_number),
                str(SOURCE_PDF),
                str(prefix),
            ],
            check=True,
        )
        rendered = prefix.with_name(f"{prefix.name}-{page_number}.png")
        output = OUTPUT_DIR / f"inputspace-partition-photo-source-page-{page_number}.png"
        try:
            with Image.open(rendered) as page:
                if page.size != EXPECTED_PAGE_SIZE:
                    raise SystemExit(
                        f"unexpected page {page_number} size {page.size}; "
                        f"expected {EXPECTED_PAGE_SIZE}"
                    )
                photo = page.convert("RGB").crop(bounds)
                expected = (bounds[2] - bounds[0], bounds[3] - bounds[1])
                if photo.size != expected:
                    raise SystemExit(
                        f"unexpected crop size for page {page_number}: {photo.size}"
                    )
                photo.save(output, format="PNG", optimize=True)
        finally:
            rendered.unlink(missing_ok=True)
        print(f"wrote {output} ({photo.width}x{photo.height})")


if __name__ == "__main__":
    main()
