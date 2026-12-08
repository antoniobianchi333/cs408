#!/usr/bin/env python3
"""Record Batch 3 Round 205's static prime-path slide review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round205-prime-path-coverage-page51-static-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round190-page36-review"
PDF = RENDER_DIR / "presentation-final2.pdf"
SOURCE = RENDER_DIR / "source-page-051.png"
OUTPUT = RENDER_DIR / "output-267.png"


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
        map_fields, rows = reader.fieldnames, list(reader)
    if len(rows) != 278:
        raise SystemExit(f"Expected 278 map rows, found {len(rows)}")
    row = next(r for r in rows if r["output_slide"] == "267")
    if row["google_wip_slide_object_id"] != "p80":
        raise SystemExit("Output 267 no longer maps to p80")
    row.update({
        "google_wip_revision_id": args.revision,
        "source_slide_id": "1717707",
        "source_slide_node_id": "1717809",
        "keynote_build_event_count": "0",
        "keynote_build_chunk_count": "0",
        "source_build_chunk_ids": "",
        "build_status": "PASS; static source slide, zero decoded build events or chunks",
        "review_status": "Round 205 individual visual review passed against exact Fall page 51; Batch 3 acceptance review remains pending",
    })
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=map_fields, lineterminator="\n")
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
            "round": "205", "output_slide": "267", "native_slide_id": "p80",
            "source_pdf_page": "51", "source_keynote_order": "55",
            "source_build_state": "Static; source audit reports zero build events and zero chunks",
            "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(PDF.stat().st_size),
            "pdf_sha256": sha(PDF), "render_path": str(OUTPUT.relative_to(ROOT)), "render_dpi": "120",
            "render_sha256": sha(OUTPUT), "source_render_path": str(SOURCE.relative_to(ROOT)),
            "source_render_sha256": sha(SOURCE),
            "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
            "api_object_count": "79",
            "review_finding": "PASS; individually inspected against exact Fall page 51. CFG, algorithm, Marked Paths list, and the nine Prime Paths and all three Observe statements are present; category colors match the source, with no added clipping or overlap.",
            "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
        })
    print(f"Recorded Round 205 output 267 at revision {args.revision}; 278-row map preserved.")
    print(REVIEW)


if __name__ == "__main__":
    main()
