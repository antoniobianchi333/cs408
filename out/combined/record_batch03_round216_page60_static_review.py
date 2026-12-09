#!/usr/bin/env python3
"""Record the static source and layout review for Batch 3 output 299."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
AUDIT = ROOT / "out/combined/final-batches/batch-03-graph-coverage-available-keynote-build-audit.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round216-page60-static-review.csv"
RENDER = ROOT / "out/.build/batch-03/round216-page60-static-review/slide-299.png"
SOURCE = ROOT / "out/.build/batch-03/round216-page60-static-review/source-page60.png"
PDF = ROOT / "out/.build/batch-03/round215-page62-build-review/presentation.pdf"
REVISION = "4Ii55_oVEy9dMw"
FINDING = "PASS; static Coverage Criteria 2.0 hierarchy matches exact Fall PDF page 60 in text, box order, connecting marks, colors, and composition. All elements fit with no added clipping or overlap."


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    for path in (MAP, AUDIT, RENDER, SOURCE, PDF):
        if not path.exists():
            raise SystemExit(f"Missing review evidence: {path}")
    if PDF.stat().st_size != 2959330:
        raise SystemExit(f"Unexpected fresh API PDF size: {PDF.stat().st_size}")
    with AUDIT.open(newline="", encoding="utf-8") as stream:
        audit = next(r for r in csv.DictReader(stream) if r["source_slide_order"] == "64")
    if (audit["source_slide_id"], audit["slide_node_id"], audit["decoded_build_count"], audit["decoded_build_chunk_count"]) != ("1832070", "1832071", "0", "0"):
        raise SystemExit("Source order 64 is not the expected static page-60 slide")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 313:
        raise SystemExit(f"Expected 313 map rows, found {len(rows)}")
    row = next(r for r in rows if r["output_slide"] == "299")
    if row["google_wip_slide_object_id"] != "p89" or row["source_pdf_page"] != "60":
        raise SystemExit("Expected p89 at output 299 / source page 60")
    for key, value in {
        "google_wip_revision_id": REVISION,
        "source_slide_id": "1832070", "source_slide_node_id": "1832071",
        "keynote_build_event_count": "0", "keynote_build_chunk_count": "0",
        "source_build_chunk_ids": "",
        "keynote_effect_markers": "none; static source slide",
        "build_status": "PASS; source order 64 has zero decoded build events and zero chunks",
        "review_status": "Round 216 individual static visual review passed at 120 dpi against exact Fall PDF page 60; Batch 3 acceptance review remains pending",
        "round216_final_visual_status": "PASS",
        "round216_pdf_pages": "313", "round216_pdf_bytes": str(PDF.stat().st_size),
        "round216_pdf_sha256": sha(PDF), "round216_api_revision": REVISION,
        "round216_review_finding": FINDING,
        "round216_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
        "round216_png_sha256": sha(RENDER), "round216_source_png_sha256": sha(SOURCE),
        "round216_api_object_count": "30",
    }.items():
        if key not in fields:
            fields.append(key)
        row[key] = value
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    review_fields = ["round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order", "source_build_state", "source_slide_id", "source_node_id", "api_revision", "pdf_pages", "pdf_bytes", "pdf_sha256", "render_path", "render_dpi", "render_sha256", "source_render_path", "source_render_dpi", "source_render_sha256", "notes_audit", "api_object_count", "review_finding", "acceptance_status"]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=review_fields, lineterminator="\n")
        writer.writeheader()
        writer.writerow({
            "round": "216", "output_slide": "299", "native_slide_id": "p89",
            "source_pdf_page": "60", "source_keynote_order": "64", "source_build_state": "Static; zero decoded build events or chunks",
            "source_slide_id": "1832070", "source_node_id": "1832071", "api_revision": REVISION,
            "pdf_pages": "313", "pdf_bytes": PDF.stat().st_size, "pdf_sha256": sha(PDF),
            "render_path": str(RENDER.relative_to(ROOT)), "render_dpi": "120", "render_sha256": sha(RENDER),
            "source_render_path": str(SOURCE.relative_to(ROOT)), "source_render_dpi": "120", "source_render_sha256": sha(SOURCE),
            "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
            "api_object_count": "30", "review_finding": FINDING,
            "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
        })
    print(f"Recorded output 299 static source review at {REVIEW}")


if __name__ == "__main__":
    main()
