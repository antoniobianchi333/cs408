#!/usr/bin/env python3
"""Record Batch 3 Round 187's page-33 ten-state build evidence."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round187-prime-paths-page33-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round187-page33-review"
SOURCE_RENDER = RENDER_DIR / "source-page-033.png"
CHUNKS = ["1717908", "1719249", "1718400", "1718359", "1718388", "1719024", "1719735", "1720932", "1718813", "1718669"]
STATE_TEXT = [
    "All-at-once CFG and Observe callout; graphic-only opening state",
    "Prime-path definition paragraph",
    "Intuition paragraph",
    "Examples heading",
    "Example path 1",
    "Example path 2",
    "Example path 3",
    "Non-examples heading",
    "Non-example path 1",
    "Non-example path 2; complete source state",
]
OBJECT_GROUPS = [
    "native title, CFG, and Observe callout; no paragraph text",
    "p62_i1898;p62_i1899;p62_i1900",
    "p62_i1901;p62_i1902;p62_i1916",
    "p62_i1903;p62_i1904",
    "p62_i1905;p62_i1906",
    "p62_i1907;p62_i1908",
    "p62_i1909;p62_i1910",
    "p62_i1911;p62_i1912",
    "p62_i1913;p62_i1914",
    "p62_i1915;p62_i1918",
]
ELEMENT_COUNTS = [38, 41, 44, 46, 48, 50, 52, 54, 56, 58]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    parser.add_argument("--notes-verified", action="store_true")
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation-final2.pdf"
    if not args.notes_verified:
        raise SystemExit("Confirm native 9 pt notes readback before recording visual PASS")
    if not SOURCE_RENDER.exists() or not pdf.exists():
        raise SystemExit("Round 187 source render or fresh PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 272:
        raise SystemExit(f"Expected 272-page fresh PDF, found {pages}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    if not fields or len(rows) != 263:
        raise SystemExit(f"Expected 263 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p62")
    if source["output_slide"] != "234":
        raise SystemExit("Unexpected pre-expansion p62 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 234:
            row["output_slide"] = str(int(row["output_slide"]) + 9)
    source.update({
        "source_slide_id": "1717724",
        "source_slide_node_id": "1717820",
        "keynote_build_event_count": "2",
        "keynote_build_chunk_count": "10",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "build_status": "PASS; all-at-once CFG/Observe graphic followed by nine ordered cumulative Prime Paths paragraphs",
        "review_status": "Round 187 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    clones = []
    for output in range(234, 243):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r187o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {output - 233}/10: {STATE_TEXT[output - 234]}",
            "review_status": "Round 187 individual visual review passed; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 272 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 273)]:
        raise SystemExit("Updated map is not contiguous at 272 rows")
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
        for index, output in enumerate(range(234, 244)):
            native = f"r187o{output}" if output < 243 else "p62"
            image = RENDER_DIR / f"verified-slide-{output:03}.png"
            if not image.exists():
                raise SystemExit(f"Missing individually reviewed render: {image}")
            writer.writerow({
                "round": "187",
                "output_slide": str(output),
                "native_slide_id": native,
                "source_pdf_page": "33",
                "source_keynote_order": "37",
                "source_build_state": f"{index + 1}/10: {STATE_TEXT[index]}",
                "source_chunk_id": CHUNKS[index],
                "native_visible_object_ids": OBJECT_GROUPS[index],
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
                "api_object_count": str(ELEMENT_COUNTS[index]),
                "review_finding": "PASS; individually inspected in decoded source/build order against exact Fall page 33; source-edge Observe cut preserved, no added clipping or overlap",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded ten Round 187 states; map has {len(rows)} rows at revision {args.revision}.")
    print(f"Review evidence: {REVIEW}")


if __name__ == "__main__":
    main()
