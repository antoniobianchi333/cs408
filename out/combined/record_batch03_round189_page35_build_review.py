#!/usr/bin/env python3
"""Record Batch 3 Round 189's page-35 two-chunk build review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round189-prime-path-coverage-page35-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round189-page35-review"
SOURCE_RENDER = RENDER_DIR / "source-page-035-35.png"
CHUNKS = ["1720752", "1718277"]
STATES = [
    "Static baseline: title and CFG only",
    "First paragraph: PPC definition with bold blue heading and italic p",
    "Second paragraph: underlined Intuition line; complete source state",
]
OBJECT_GROUPS = [
    "native title and CFG; both paragraph groups hidden",
    "native title, CFG, and PPC definition; Intuition paragraph hidden",
    "complete source state; definition and Intuition paragraphs visible",
]
ELEMENT_COUNTS = [34, 38, 42]
SLIDES = ["r189o247", "r189o248", "p64"]
NOTES = "PASS; API-exported PPTX notes XML has one whitespace run at 9 pt (sz=900)"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation-final.pdf"
    if not pdf.exists() or not SOURCE_RENDER.exists():
        raise SystemExit("Round 189 source render or fresh API PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 276:
        raise SystemExit(f"Expected 276-page fresh API PDF, found {pages}")
    images = [RENDER_DIR / f"verified-slide-{n}.png" for n in range(247, 250)]
    if any(not p.exists() for p in images):
        raise SystemExit("One or more individually reviewed slide images are missing")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    if not fields or len(rows) != 274:
        raise SystemExit(f"Expected 274 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p64")
    if source["output_slide"] != "247":
        raise SystemExit("Unexpected pre-expansion p64 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 247:
            row["output_slide"] = str(int(row["output_slide"]) + 2)
    source.update({
        "source_slide_id": "1717730",
        "source_slide_node_id": "1717807",
        "keynote_build_event_count": "1",
        "keynote_build_chunk_count": "2",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "build_status": "PASS; one By Paragraph event reveals PPC definition, then underlined Intuition paragraph",
        "review_status": "Round 189 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    clones = []
    for output in (247, 248):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r189o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {output - 246}/3: {STATES[output - 247]}",
            "review_status": "Round 189 individual visual review passed; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 276 or [row["output_slide"] for row in rows] != [str(i) for i in range(1, 277)]:
        raise SystemExit("Updated map is not contiguous at 276 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    pdf_bytes, pdf_sha = pdf.stat().st_size, sha(pdf)
    review_fields = [
        "round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order",
        "source_build_state", "source_chunk_id", "native_visible_object_ids", "api_revision",
        "pdf_pages", "pdf_bytes", "pdf_sha256", "render_path", "render_dpi", "render_sha256",
        "source_render_path", "source_render_sha256", "notes_audit", "api_object_count",
        "review_finding", "acceptance_status",
    ]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=review_fields, lineterminator="\n")
        writer.writeheader()
        for i, output in enumerate(range(247, 250)):
            image = images[i]
            writer.writerow({
                "round": "189", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "35", "source_keynote_order": "39", "source_build_state": STATES[i],
                "source_chunk_id": CHUNKS[min(i, 1)], "native_visible_object_ids": OBJECT_GROUPS[i],
                "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(pdf_bytes),
                "pdf_sha256": pdf_sha, "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE_RENDER.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE_RENDER), "notes_audit": NOTES,
                "api_object_count": str(ELEMENT_COUNTS[i]),
                "review_finding": "PASS; individually compared in cumulative source/build order with exact Fall page 35; text emphasis preserved, no added clipping or overlap",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded three Round 189 states; map has {len(rows)} contiguous rows at revision {args.revision}.")
    print(f"Review evidence: {REVIEW}")


if __name__ == "__main__":
    main()
