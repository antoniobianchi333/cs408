#!/usr/bin/env python3
"""Record Batch 3 Round 191's static prime-path slide review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round191-prime-path-coverage-page37-static-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round190-page36-review"
PDF = RENDER_DIR / "presentation-final2.pdf"
SOURCE = RENDER_DIR / "source-page-037.png"
OUTPUT = RENDER_DIR / "output-253.png"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    for path in (PDF, SOURCE, OUTPUT):
        if not path.exists():
            raise SystemExit(f"Missing review evidence: {path}")
    info = subprocess.run(["pdfinfo", str(PDF)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 278:
        raise SystemExit(f"Expected a fresh 278-page API PDF, found {pages}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    if len(rows) != 278:
        raise SystemExit(f"Expected 278 map rows, found {len(rows)}")
    row = next(r for r in rows if r["output_slide"] == "253")
    if row["google_wip_slide_object_id"] != "p66":
        raise SystemExit("Output 253 no longer maps to p66")
    row.update({
        "google_wip_revision_id": args.revision,
        "source_slide_id": "1717733",
        "source_slide_node_id": "1717817",
        "keynote_build_event_count": "0",
        "keynote_build_chunk_count": "0",
        "source_build_chunk_ids": "",
        "build_status": "PASS; static source slide, zero decoded build events or chunks",
        "review_status": "Round 191 individual visual review passed against exact Fall page 37; Batch 3 acceptance review remains pending",
    })
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    fields = ["round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order",
              "source_build_state", "api_revision", "pdf_pages", "pdf_bytes", "pdf_sha256",
              "render_path", "render_dpi", "render_sha256", "source_render_path", "source_render_sha256",
              "notes_audit", "api_object_count", "review_finding", "acceptance_status"]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerow({
            "round": "191", "output_slide": "253", "native_slide_id": "p66",
            "source_pdf_page": "37", "source_keynote_order": "41",
            "source_build_state": "Static; source audit reports zero build events and zero chunks",
            "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(PDF.stat().st_size),
            "pdf_sha256": sha(PDF), "render_path": str(OUTPUT.relative_to(ROOT)), "render_dpi": "120",
            "render_sha256": sha(OUTPUT), "source_render_path": str(SOURCE.relative_to(ROOT)),
            "source_render_sha256": sha(SOURCE),
            "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
            "api_object_count": "48",
            "review_finding": "PASS; individually inspected against exact Fall page 37. Title, CFG, and all nine algorithm lines are present; editable elements fit within the slide with no added clipping or overlap. Font metrics and a few baselines differ slightly from source.",
            "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
        })
    print(f"Recorded Round 191 output 253 at revision {args.revision}; 278-row map preserved.")
    print(REVIEW)


if __name__ == "__main__":
    main()
