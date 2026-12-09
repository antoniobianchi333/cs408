#!/usr/bin/env python3
"""Record Batch 3 Round 214's four page-61 states and API render evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round214-round-trip-page61-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round214-page61-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-61.png"
OUTPUTS = [300, 301, 302, 303]
SLIDES = ["r214o300", "r214o301", "r214o302", "p90"]
COUNTS = [3, 6, 10, 13]
CHUNKS = ["", "1717985", "1717985;1720839", "1717985;1720839;1718992"]
STATES = [
    "Static baseline; all three bullet groups hidden",
    "Chunk 1; reveal the round-trip path definition",
    "Chunk 2; add the simple round-trip coverage definition",
    "Chunk 3; add the complete round-trip coverage definition; complete state",
]
OBJECTS = [
    "title and underline only; all build bullets hidden",
    "p90_i3909–p90_i3911: first bullet and two definition lines",
    "first bullet plus p90_i3912–p90_i3915: second bullet and three definition lines",
    "all three bullet groups; final source slide p90",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    for path in [PDF, SOURCE, *(RENDER_DIR / f"slide-{n}.png" for n in OUTPUTS)]:
        if not path.exists():
            raise SystemExit(f"Missing review evidence: {path}")
    if PDF.stat().st_size != 2943621:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 301:
        raise SystemExit(f"Expected 301 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p90")
    if source["output_slide"] != "300" or source["source_pdf_page"] != "61":
        raise SystemExit("Expected source p90 at output 300 / Fall page 61")

    new_fields = [
        "round214_final_visual_status", "round214_pdf_pages", "round214_pdf_bytes",
        "round214_pdf_sha256", "round214_api_revision", "round214_state",
        "round214_review_finding", "round214_notes_audit", "round214_png_sha256",
        "round214_source_png_sha256", "round214_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 300:
            row["output_slide"] = str(int(row["output_slide"]) + 3)

    source.update({
        "source_slide_id": "1717712", "source_slide_node_id": "1717803",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "3",
        "source_build_chunk_ids": "1717985;1720839;1718992",
        "keynote_effect_markers": "By Bullet Group: apple:bc-appear; chunks 1717985;1720839;1718992",
        "build_status": "PASS; four cumulative states reproduce one decoded By Bullet Group event with three chunks; cached node event count 3 versus one decoded event is documented for batch-level reconciliation",
        "review_status": "Round 214 individual visual review passed for all four states against exact Fall page 61 and decoded chunk order; cached event-count discrepancy is documented for batch-level source review",
    })
    clones = []
    for i in range(3):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/4: {STATES[i]}",
            "review_status": "Round 214 individual visual review passed against exact Fall page 61 and ordered By Bullet Group chunks; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    rows[rows.index(source):rows.index(source)] = clones
    rows.sort(key=lambda row: int(row["output_slide"]))
    pdf_sha = sha(PDF)
    source_sha = sha(SOURCE)
    finding = "PASS; one decoded By Bullet Group event accumulates three bullet groups in exact order; final state matches the previously reviewed complete slide pixel-for-pixel; no added clipping or overlap. The cached node event count 3 versus one decoded event is recorded for batch-level source reconciliation."
    for row in rows:
        out = int(row["output_slide"])
        if out in OUTPUTS:
            i = OUTPUTS.index(out)
            image = RENDER_DIR / f"slide-{out}.png"
            row.update({
                "round214_final_visual_status": "PASS",
                "round214_pdf_pages": "304", "round214_pdf_bytes": str(PDF.stat().st_size),
                "round214_pdf_sha256": pdf_sha, "round214_api_revision": args.revision,
                "round214_state": STATES[i], "round214_review_finding": finding,
                "round214_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round214_png_sha256": sha(image), "round214_source_png_sha256": source_sha,
                "round214_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 304 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 305)]:
        raise SystemExit("Updated map is not contiguous at 304 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    review_fields = [
        "round", "output_slide", "native_slide_id", "source_pdf_page", "source_keynote_order",
        "source_build_state", "source_chunk_ids", "native_visible_object_ids", "api_revision",
        "pdf_pages", "pdf_bytes", "pdf_sha256", "render_path", "render_dpi", "render_sha256",
        "source_render_path", "source_render_sha256", "notes_audit", "api_object_count",
        "review_finding", "acceptance_status",
    ]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=review_fields, lineterminator="\n")
        writer.writeheader()
        for i, output in enumerate(OUTPUTS):
            image = RENDER_DIR / f"slide-{output}.png"
            writer.writerow({
                "round": "214", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "61", "source_keynote_order": "65",
                "source_build_state": STATES[i], "source_chunk_ids": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "304", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": pdf_sha,
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": source_sha,
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]), "review_finding": finding,
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded four Round 214 states; map has 304 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
