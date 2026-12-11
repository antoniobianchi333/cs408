#!/usr/bin/env python3
"""Record Batch 5's seven-state API and visual review for source page 38."""
from __future__ import annotations

import csv
import hashlib
from collections import Counter
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "out/combined/final-batches"
BUILD = ROOT / "out/.build/wip-batch-05/round32-page38-build-review"
MAP = FINAL / "batch-05-wip-source-map.csv"
PDF = BUILD / "google-render/presentation.pdf"
PDF_BYTES = 3650436
PDF_SHA = "3209cf7132b9b4e095d33059b5923672870f9d10352c57910dd30f75d762cfed"
REVISION = "h0HHwgxS-HVIWw"
PRESENTATION = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = ROOT / "out/.build/wip-batch-05/round58-source/active/page-38.png"
IDS = [*(f"b5p105s{i}" for i in range(1, 7)), "p105"]
LABELS = [
    "Build state 1/7: Complete truth table, predicates, title and frames (chunk 1)",
    "Build state 2/7: Adds the duplicate marker (chunk 2)",
    "Build state 3/7: Adds the blue highlight for clause b (chunk 3)",
    "Build state 4/7: Adds the first blue wipe stroke (chunk 4)",
    "Build state 5/7: Adds the blue highlight for clause a (chunk 5)",
    "Build state 6/7: Adds the second blue wipe stroke (chunk 6)",
    "Final state 7/7: Adds the six-tests note (chunk 7)",
]
CHUNKS = [
    (1, 4272678, "a || (b && c) && d truth table"),
    (2, 4272818, "duplicates"),
    (3, 4272875, "blue clause-b highlight"),
    (4, 4272940, "first blue wipe stroke"),
    (5, 4272934, "blue clause-a highlight"),
    (6, 4272693, "second blue wipe stroke"),
    (7, 4272842, "Six tests needed for CACC on Thermostat"),
]

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)

def write_csv(path: Path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

assert PDF.is_file() and PDF.stat().st_size == PDF_BYTES and sha(PDF) == PDF_SHA
renders = BUILD / "google-render"
assert len(list(renders.glob("slide-*.png"))) == 233
source = Image.open(SOURCE).convert("RGB")
reviews = []
for output, (slide_id, label) in enumerate(zip(IDS, LABELS), start=216):
    image_path = renders / f"slide-{output}.png"
    image = Image.open(image_path).convert("RGB")
    assert image.size == source.size == (1707, 1280)
    if output == 222:
        visual = ("PASS at 120 dpi; final state compared with exact source page 38. "
                  "All truth-table rows, two translucent highlights, two blue strokes, "
                  "duplicate marker and six-tests note are present in their final state. "
                  "Content and layout align; renderer/font metric differences remain.")
    else:
        visual = ("PASS at 120 dpi; cumulative reveal state inspected against exact source "
                  "and source chunk order. Prior content remains visible; no added clipping "
                  "or overlap. Source build effect animation is represented by a static slide.")
    reviews.append({
        "round": "32", "output_slide": str(output), "native_slide_id": slide_id,
        "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "38",
        "keynote_source_order": "40", "keynote_slide_id": "4272649", "keynote_node_id": "4272653",
        "build_state": label, "source_build_count": "4", "source_build_chunk_count": "7",
        "source_build_ids": "4272665;4272658;4272663;4272659;4272662;4272666;4272661",
        "source_build_chunk_ids": "4272775;4272864;4272828;4272898;4272884;4272734;4272703",
        "source_build_chunk_order": str(output - 215), "delivery": "All at Once",
        "effect": "apple:dissolve character / apple:wipe", "transition_disposition": "No transition in source",
        "api_revision": REVISION, "api_pdf_page_count": "233", "api_pdf_bytes": str(PDF_BYTES),
        "api_pdf_sha256": PDF_SHA, "notes_font_pt": "9", "visual_status": visual,
        "source_render_path": "out/.build/wip-batch-05/round58-source/active/page-38.png",
        "api_render_path": str(image_path.relative_to(ROOT)), "api_render_sha256": sha(image_path),
    })
review_path = FINAL / "batch-05-round32-page38-build-review.csv"
review_fields = list(reviews[0])
write_csv(review_path, review_fields, reviews)

# Preserve old rows and place six reveals immediately before complete p105.
fields, rows = read_csv(MAP)
assert len(rows) == 227
assert [int(row["wip_output_slide"]) for row in rows] == list(range(1, 228))
assert rows[215]["native_slide_id"] == "p105"
original = rows[215].copy()
new_rows = []
for i, (slide_id, label) in enumerate(zip(IDS[:6], LABELS[:6]), start=1):
    row = original.copy()
    row.update({
        "native_slide_id": slide_id,
        "build_state": label + "; source order 40 / page 38; visually reviewed",
    })
    new_rows.append(row)
original["build_state"] = LABELS[6] + "; source order 40 / page 38; visually reviewed"
rows = rows[:215] + new_rows + [original] + rows[216:]
assert len(rows) == 233
for i, row in enumerate(rows, start=1):
    row["wip_output_slide"] = str(i)

status = (
    f"WIP; live Slides API revision {REVISION}; 233 ordered slides. Fresh connected-API PDF: "
    f"233 pages, {PDF_BYTES:,} bytes, SHA256 {PDF_SHA}. Round32: outputs 216–222 / "
    "b5p105s1–b5p105s6,p105 represent source page 38 / Keynote order 40 as seven cumulative "
    "states. All seven source chunks were mapped to native elements, ordered and inspected "
    "at 120 dpi; final content/layout aligns with the source. The source has no transition. "
    "Batch 5 remains WIP pending remaining source/build reconciliation, independent full-batch "
    "second pass, and final order/notes/package audit."
)
for row in rows:
    row["api_revision"] = REVISION
    row["wip_status"] = status
write_csv(MAP, fields, rows)

print("review rows:", len(reviews), "map rows:", len(rows))
print("build-state outputs:", sum("Build state" in r["build_state"] or "Final state" in r["build_state"] for r in rows))
print("PDF:", PDF_BYTES, PDF_SHA)
