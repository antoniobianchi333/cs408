#!/usr/bin/env python3
"""Record Batch 3 Round 188's page-34 two-event build review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round188-simple-vs-prime-page34-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round188-page34-review"
SOURCE_RENDER = RENDER_DIR / "source-034-34.png"
CHUNKS = ["1720255", "1720101"]
STATES = [
    "Static baseline: title, prompt, and CFG only",
    "First All-at-Once event: add the tilted question callout",
    "Second All-at-Once event: add the complete simple/prime path lists",
]
OBJECT_GROUPS = [
    "native title, prompt, and CFG; callout and path lists hidden",
    "native title, prompt, CFG, and callout; path lists hidden",
    "complete source state; all native objects visible",
]
ELEMENT_COUNTS = [25, 30, 45]
SLIDES = ["r188o244", "r188o245", "p63"]
NOTES = "PASS; API-exported PPTX notes XML has one whitespace run at 9 pt (sz=900)"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation-final2.pdf"
    if not pdf.exists() or not SOURCE_RENDER.exists():
        raise SystemExit("Round 188 source render or fresh API PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 274:
        raise SystemExit(f"Expected 274-page fresh API PDF, found {pages}")
    images = [RENDER_DIR / f"verified-slide-{n:03}.png" for n in range(244, 247)]
    if any(not p.exists() for p in images):
        raise SystemExit("One or more individually reviewed slide images are missing")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    if not fields or len(rows) != 272:
        raise SystemExit(f"Expected 272 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p63")
    if source["output_slide"] != "244":
        raise SystemExit("Unexpected pre-expansion p63 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 244:
            row["output_slide"] = str(int(row["output_slide"]) + 2)
    source.update({
        "source_slide_id": "1717731",
        "source_slide_node_id": "1717791",
        "keynote_build_event_count": "2",
        "keynote_build_chunk_count": "2",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "build_status": "PASS; first All-at-Once question callout, then All-at-Once path lists",
        "review_status": "Round 188 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    clones = []
    for output in (244, 245):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r188o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {output - 243}/3: {STATES[output - 244]}",
            "review_status": "Round 188 individual visual review passed; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 274 or [row["output_slide"] for row in rows] != [str(i) for i in range(1, 275)]:
        raise SystemExit("Updated map is not contiguous at 274 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    pdf_bytes, pdf_sha = pdf.stat().st_size, sha(pdf)
    fields = [
        "round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order",
        "source_build_state", "source_chunk_id", "native_visible_object_ids", "api_revision",
        "pdf_pages", "pdf_bytes", "pdf_sha256", "render_path", "render_dpi", "render_sha256",
        "source_render_path", "source_render_sha256", "notes_audit", "api_object_count",
        "review_finding", "acceptance_status",
    ]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for i, output in enumerate(range(244, 247)):
            image = images[i]
            writer.writerow({
                "round": "188", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "34", "source_keynote_order": "38", "source_build_state": STATES[i],
                "source_chunk_id": CHUNKS[min(i, 1)], "native_visible_object_ids": OBJECT_GROUPS[i],
                "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(pdf_bytes),
                "pdf_sha256": pdf_sha, "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE_RENDER.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE_RENDER), "notes_audit": NOTES,
                "api_object_count": str(ELEMENT_COUNTS[i]),
                "review_finding": "PASS; individually compared in source/build order with exact Fall page 34; no added clipping or overlap",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded three Round 188 states; map has {len(rows)} contiguous rows at revision {args.revision}.")
    print(f"Review evidence: {REVIEW}")


if __name__ == "__main__":
    main()
