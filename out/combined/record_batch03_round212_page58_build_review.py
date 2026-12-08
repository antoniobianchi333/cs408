#!/usr/bin/env python3
"""Record Batch 3 Round 212's five page-58 build states and evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round212-coverage-criteria-page58-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round212-page58-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-58.png"
OUTPUTS = [289, 290, 291, 292, 293]
SLIDES = ["r212o289", "r212o290", "r212o291", "r212o292", "p87"]
COUNTS = [31, 33, 37, 39, 42]
CHUNKS = ["", "1719901", "1719205", "1719375", "1718650"]
STATES = [
    "Static baseline; all four ordered paragraphs hidden",
    "Chunk 1; show the sidetrips/detours introduction",
    "Chunk 2; add the Tour With Detours definition",
    "Chunk 3; add the example path and detour",
    "Chunk 4; add the successor condition; complete source state",
]
OBJECTS = [
    "all slide elements except p87_i3819–p87_i3829 text and bullet groups",
    "p87_i3819 bullet and p87_i3820 introduction; later paragraphs hidden",
    "paragraphs 1–2, including p87_i3821–p87_i3824",
    "paragraphs 1–3, including p87_i3825–p87_i3826",
    "all four source paragraphs and their bullets",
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
    if PDF.stat().st_size != 2934058:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 293:
        raise SystemExit(f"Expected 293 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p87")
    if source["output_slide"] != "289" or source["source_pdf_page"] != "58":
        raise SystemExit("Expected source p87 at output 289 / Fall page 58")

    new_fields = [
        "round212_final_visual_status", "round212_pdf_pages", "round212_pdf_bytes",
        "round212_pdf_sha256", "round212_api_revision", "round212_state",
        "round212_review_finding", "round212_notes_audit", "round212_png_sha256",
        "round212_source_png_sha256", "round212_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 289:
            row["output_slide"] = str(int(row["output_slide"]) + 4)

    source.update({
        "source_slide_id": "1717706", "source_slide_node_id": "1717798",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "4",
        "source_build_chunk_ids": "1719901;1719205;1719375;1718650",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; chunks 1719901;1719205;1719375;1718650",
        "build_status": "PASS; five cumulative states reproduce one decoded By Paragraph event with four chunks; cached node event count 3 is documented",
        "review_status": "Round 212 individual visual review passed for all five states against exact Fall page 58 and decoded chunk order; cache discrepancy documented for batch-level disposition",
    })
    clones = []
    for i in range(4):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/5: {STATES[i]}",
            "review_status": "Round 212 individual visual review passed against exact Fall page 58 and ordered chunks; cache discrepancy documented; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    insert_at = rows.index(source)
    rows[insert_at:insert_at] = clones
    rows.sort(key=lambda row: int(row["output_slide"]))
    for row in rows:
        out = int(row["output_slide"])
        if out in OUTPUTS:
            i = OUTPUTS.index(out)
            png = RENDER_DIR / f"slide-{out}.png"
            row.update({
                "round212_final_visual_status": "PASS",
                "round212_pdf_pages": "297", "round212_pdf_bytes": str(PDF.stat().st_size),
                "round212_pdf_sha256": sha(PDF), "round212_api_revision": args.revision,
                "round212_state": STATES[i],
                "round212_review_finding": "PASS; four decoded By Paragraph chunks accumulate in exact order; final state matches exact Fall page 58; no added clipping or overlap. Keynote cached count 3 differs from the single decoded event and is recorded for batch-level source audit disposition.",
                "round212_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round212_png_sha256": sha(png), "round212_source_png_sha256": sha(SOURCE),
                "round212_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 297 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 298)]:
        raise SystemExit("Updated map is not contiguous at 297 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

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
        for i, output in enumerate(OUTPUTS):
            image = RENDER_DIR / f"slide-{output}.png"
            writer.writerow({
                "round": "212", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "58", "source_keynote_order": "62",
                "source_build_state": STATES[i], "source_chunk_id": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "297", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 58 and ordered By Paragraph chunks; no added clipping or overlap. Cached Keynote count 3 versus one decoded event is documented for batch-level disposition.",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded five Round 212 states; map has 297 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
