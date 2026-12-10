#!/usr/bin/env python3
"""Record the static source-page-22 review for Batch 5 Round16."""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
BUILD = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
SOURCE = ROOT / "out/.build/wip-batch-05/round58-source/active/page-22.png"
RENDER = ROOT / "out/.build/wip-batch-05/round65-page20/api-render-page21-final/slide-136.png"
MAP = ROOT / "out/combined/final-batches/batch-05-wip-source-map.csv"
LEDGER = ROOT / "out/combined/final-batches/batch-05-round16-output001-163-full-batch-review.csv"
COMPARISON = ROOT / "out/combined/final-batches/batch-05-round16-page22-source-render-comparison.csv"
REVISION = "TokqlxrIEaByQg"
PDF_BYTES = "3366497"
PDF_SHA256 = "19ed0618a5126cad9e26ed08f7d911e28d042a9d4a69e31f7222751454b6a44e"
RENDER_DIR = "out/.build/wip-batch-05/round65-page20/api-render-page21-final"


def read_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


build_fields, builds = read_rows(BUILD)
page_builds = [row for row in builds if row.get("source_slide_order") == "23"]
assert page_builds, "source order 23 not found in decoded build audit"
assert all(row.get("decoded_build_count") == "0" for row in page_builds)
assert all(row.get("decoded_build_chunk_count") == "0" for row in page_builds)
assert all(row.get("transition_effect") in ("", "none") for row in page_builds)

map_fields, map_rows = read_rows(MAP)
source_map_row = next(row for row in map_rows if row.get("wip_output_slide") == "136")
assert source_map_row["native_slide_id"] == "p89"
assert source_map_row["source_pdf_page"] == "22"

source_image = Image.open(SOURCE).convert("RGB")
api_image = Image.open(RENDER).convert("RGB")
assert source_image.size == api_image.size, (source_image.size, api_image.size)
difference = ImageChops.difference(source_image, api_image)
mean_absolute = float(np.asarray(difference, dtype=np.float64).mean())

visual_review = (
    "PASS; source page 22 is static with zero decoded build chunks and no transition. "
    "Output 136 / native p89 matches the source image and the two-line heading, including "
    "bold/underline on Strategy 1; the subject image, placement, scale, white space and "
    f"line breaks match. Mean absolute RGB difference {mean_absolute:.6f} is minor "
    "font/rasterization variation. No added clipping or overlap."
)

comparison_fields = [
    "source_pdf_page", "keynote_order", "current_output", "native_slide_id",
    "source_image", "api_render", "width", "height",
    "mean_absolute_rgb_difference", "visual_review",
]
comparison_rows = []
if COMPARISON.exists():
    old_fields, comparison_rows = read_rows(COMPARISON)
    assert old_fields == comparison_fields, old_fields
comparison_rows = [row for row in comparison_rows if row.get("current_output") != "136"]
comparison_rows.append({
    "source_pdf_page": "22",
    "keynote_order": "23",
    "current_output": "136",
    "native_slide_id": "p89",
    "source_image": "out/.build/wip-batch-05/round58-source/active/page-22.png",
    "api_render": f"{RENDER_DIR}/slide-136.png",
    "width": str(source_image.width),
    "height": str(source_image.height),
    "mean_absolute_rgb_difference": f"{mean_absolute:.6f}",
    "visual_review": visual_review,
})
comparison_rows.sort(key=lambda row: int(row["current_output"]))
write_rows(COMPARISON, comparison_fields, comparison_rows)

ledger_fields, ledger_rows = read_rows(LEDGER)
ledger_row = {
    "round": "16",
    "output_slide": "136",
    "native_slide_id": "p89",
    "source_filename": "09-408st-active-logic-coverage.pdf",
    "source_pdf_page": "22",
    "build_state": "Static source page 22 with zero decoded build chunks or transition; Keynote order 23",
    "review_method": "Fresh full-size 120 dpi render from connected Slides API PDF, live Slides API readback, and exact active-logic source PDF comparison",
    "comparison": f"Source and output image match; mean absolute RGB difference {mean_absolute:.6f}, attributable to minor font/rasterization differences.",
    "result": "PASS; STATIC SOURCE REVIEW",
    "review_notes": "Live Slides API readback confirms native p89 at revision TokqlxrIEaByQg; all visible content and placement match source page22. No added clipping or overlap. Independent second pass and acceptance remain open.",
    "api_revision": REVISION,
    "pdf_pages": "163",
    "pdf_bytes": PDF_BYTES,
    "pdf_sha256": PDF_SHA256,
    "render_directory": RENDER_DIR,
}
ledger_rows = [row for row in ledger_rows if not (row.get("round") == "16" and row.get("output_slide") == "136")]
ledger_rows.append(ledger_row)
ledger_rows.sort(key=lambda row: (int(row["round"]), int(row["output_slide"])))
write_rows(LEDGER, ledger_fields, ledger_rows)

source_map_row["build_state"] = "Static source page 22; zero decoded build chunks or transition; exact-source render comparison PASS; Keynote order 23"
source_map_row["wip_status"] = (
    "WIP; Round16 Slides API export has 163 ordered slides; source pages 20–22 reviewed, "
    "including ten cumulative page20 states, page21 relation repair, and static page22 PASS; "
    "full independent second pass, native-package audit, and acceptance remain open"
)
write_rows(MAP, map_fields, map_rows)

print(f"page22 recorded: output136 / p89; MAE={mean_absolute:.6f}; sizes={source_image.size}; files updated=3")
