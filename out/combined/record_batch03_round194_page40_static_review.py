#!/usr/bin/env python3
"""Record Batch 3 Round 194's single-state page-40 build review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round194-prime-path-coverage-page40-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round190-page36-review"
PDF = RENDER_DIR / "presentation-final2.pdf"
SOURCE = RENDER_DIR / "source-page-040.png"
OUTPUT = RENDER_DIR / "output-256.png"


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
    row = next(r for r in rows if r["output_slide"] == "256")
    if row["google_wip_slide_object_id"] != "p69":
        raise SystemExit("Output 256 no longer maps to p69")
    row.update({
        "google_wip_revision_id": args.revision,
        "source_slide_id": "1717721",
        "source_slide_node_id": "1717815",
        "keynote_build_event_count": "1",
        "keynote_build_chunk_count": "1",
        "source_build_chunk_ids": "1720494",
        "build_status": "PASS; one All-at-Once apple:pop chunk at slide entry; final state is the sole slide state",
        "review_status": "Round 194 individual visual review passed against exact Fall page 40; Batch 3 acceptance review remains pending",
    })
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    fields = ["round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order",
              "source_build_state", "source_chunk_id", "api_revision", "pdf_pages", "pdf_bytes",
              "pdf_sha256", "render_path", "render_dpi", "render_sha256", "source_render_path",
              "source_render_sha256", "notes_audit", "api_object_count", "review_finding",
              "acceptance_status"]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerow({
            "round": "194", "output_slide": "256", "native_slide_id": "p69",
            "source_pdf_page": "40", "source_keynote_order": "44",
            "source_build_state": "Single final state; one All-at-Once apple:pop chunk at slide entry",
            "source_chunk_id": "1720494", "api_revision": args.revision, "pdf_pages": str(pages),
            "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
            "render_path": str(OUTPUT.relative_to(ROOT)), "render_dpi": "120",
            "render_sha256": sha(OUTPUT), "source_render_path": str(SOURCE.relative_to(ROOT)),
            "source_render_sha256": sha(SOURCE),
            "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
            "api_object_count": "106",
            "review_finding": "PASS; individually inspected against exact Fall page 40. The All-at-Once pop occurs at entry and the retained slide is the complete single state. CFG, algorithm, and all three path panels fit; no added clipping or overlap. Small font-metric differences remain.",
            "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
        })
    print(f"Recorded Round 194 output 256 at revision {args.revision}; 278-row map preserved.")
    print(REVIEW)


if __name__ == "__main__":
    main()
