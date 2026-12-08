#!/usr/bin/env python3
"""Record Batch 3 Round 186's page-32 six-state build evidence."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round186-simple-paths-page32-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round186-page32-review"
SOURCE_RENDER = RENDER_DIR / "source-page-032.png"
CHUNKS = ["1718091", "1719963", "1720573", "1718811", "1718727", "1720694"]
OBJECT_GROUPS = [
    "p61_i1851;p61_i1852;p61_i1853",
    "p61_i1854;p61_i1855",
    "p61_i1856;p61_i1857",
    "p61_i1858;p61_i1859",
    "p61_i1860;p61_i1861",
    "p61_i1862;p61_i1864",
]
STATE_TEXT = [
    "Simple-path definition paragraph",
    "Properties of simple test paths heading",
    "No internal loops",
    "Can bound their length",
    "Can create any path by composing simple paths",
    "Many simple paths exist for most programs; complete source state",
]
ELEMENT_COUNTS = [37, 39, 41, 43, 45, 47]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    parser.add_argument("--notes-verified", action="store_true")
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation.pdf"
    if not args.notes_verified:
        raise SystemExit("Confirm native 9 pt notes readback before recording visual PASS")
    if not SOURCE_RENDER.exists() or not pdf.exists():
        raise SystemExit("Round 186 source render or fresh PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 263:
        raise SystemExit(f"Expected 263-page fresh PDF, found {pages}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    if not fields or len(rows) != 258:
        raise SystemExit(f"Expected 258 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p61")
    if source["output_slide"] != "228":
        raise SystemExit("Unexpected pre-expansion p61 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 228:
            row["output_slide"] = str(int(row["output_slide"]) + 5)
    source.update({
        "source_slide_id": "1717719",
        "source_slide_node_id": "1717824",
        "keynote_build_event_count": "5",
        "keynote_build_chunk_count": "6",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "build_status": "PASS; final state 6/6 retains all six Simple Paths paragraphs and the source CFG",
        "review_status": "Round 186 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    clones = []
    for state, output in enumerate(range(228, 233), start=1):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r186o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {state}/6: {STATE_TEXT[state - 1]}",
            "review_status": "Round 186 individual visual review passed; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 263 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 264)]:
        raise SystemExit("Updated map is not contiguous at 263 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    pdf_bytes = pdf.stat().st_size
    pdf_sha = sha(pdf)
    headers = [
        "round", "output_slide", "native_slide_id", "source_pdf_page",
        "source_keynote_order", "source_build_state", "source_chunk_id",
        "native_visible_object_ids", "api_revision", "pdf_pages", "pdf_bytes",
        "pdf_sha256", "render_path", "render_dpi", "render_sha256",
        "source_render_path", "source_render_sha256", "notes_audit",
        "api_object_count", "review_finding", "acceptance_status",
    ]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        for state, output in enumerate(range(228, 234), start=1):
            native = f"r186o{output}" if output < 233 else "p61"
            image = RENDER_DIR / f"slide-{output:03}.png"
            if not image.exists():
                raise SystemExit(f"Missing reviewed render: {image}")
            writer.writerow({
                "round": "186",
                "output_slide": str(output),
                "native_slide_id": native,
                "source_pdf_page": "32",
                "source_keynote_order": "36",
                "source_build_state": f"{state}/6: {STATE_TEXT[state - 1]}",
                "source_chunk_id": CHUNKS[state - 1],
                "native_visible_object_ids": OBJECT_GROUPS[state - 1],
                "api_revision": args.revision,
                "pdf_pages": str(pages),
                "pdf_bytes": str(pdf_bytes),
                "pdf_sha256": pdf_sha,
                "render_path": str(image.relative_to(ROOT)),
                "render_dpi": "120",
                "render_sha256": sha(image),
                "source_render_path": str(SOURCE_RENDER.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE_RENDER),
                "notes_audit": "PASS; exactly one native speaker-notes run at 9 pt",
                "api_object_count": str(ELEMENT_COUNTS[state - 1]),
                "review_finding": "PASS; individually inspected in source/build order against exact Fall page 32; no added clipping or overlap",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded six Round 186 states; map has {len(rows)} rows at revision {args.revision}.")
    print(f"Review evidence: {REVIEW}")


if __name__ == "__main__":
    main()
