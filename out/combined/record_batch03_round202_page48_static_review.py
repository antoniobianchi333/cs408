#!/usr/bin/env python3
"""Record Batch 3 Round 202's static prime-path slide review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round202-prime-path-coverage-page48-static-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round190-page36-review"
PDF = RENDER_DIR / "presentation-final2.pdf"
SOURCE = RENDER_DIR / "source-page-048.png"
OUTPUT = RENDER_DIR / "output-264.png"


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
    row = next(r for r in rows if r["output_slide"] == "264")
    if row["google_wip_slide_object_id"] != "p77":
        raise SystemExit("Output 264 no longer maps to p77")
    row.update({
        "google_wip_revision_id": args.revision,
        "source_slide_id": "1717709",
        "source_slide_node_id": "1717813",
        "keynote_build_event_count": "0",
        "keynote_build_chunk_count": "0",
        "source_build_chunk_ids": "",
        "keynote_effect_markers": "Transition: apple:magic-move-implied-motion-path; parity disposition pending",
        "build_status": "PASS for static source content, with zero object builds or chunks; Keynote Magic Move transition parity disposition remains pending",
        "review_status": "Round 202 static visual review passed against exact Fall page 48; Keynote transition parity disposition and Batch 3 acceptance remain pending",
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
            "round": "202", "output_slide": "264", "native_slide_id": "p77",
            "source_pdf_page": "48", "source_keynote_order": "52",
            "source_build_state": "Static; no object builds or chunks. Source Keynote transition is apple:magic-move-implied-motion-path; transition parity disposition remains pending",
            "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(PDF.stat().st_size),
            "pdf_sha256": sha(PDF), "render_path": str(OUTPUT.relative_to(ROOT)), "render_dpi": "120",
            "render_sha256": sha(OUTPUT), "source_render_path": str(SOURCE.relative_to(ROOT)),
            "source_render_sha256": sha(SOURCE),
            "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
            "api_object_count": "145",
            "review_finding": "PASS for static content against exact Fall page 48: CFG, algorithm, Marked Paths, and Prime Paths match, with no added clipping or overlap. Source metadata includes a Magic Move transition; static PDF comparison does not verify transition parity, which remains open for batch-wide disposition.",
            "acceptance_status": "Batch 3 WIP; transition parity disposition, full-batch review, and independent double-check pending",
        })
    print(f"Recorded Round 202 output 263 at revision {args.revision}; 278-row map preserved.")
    print(REVIEW)


if __name__ == "__main__":
    main()
