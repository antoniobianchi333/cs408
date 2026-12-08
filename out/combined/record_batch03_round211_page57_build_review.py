#!/usr/bin/env python3
"""Record Batch 3 Round 211's five page-57 build states and evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round211-coverage-criteria-page57-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round211-page57-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-57.png"
OUTPUTS = [284, 285, 286, 287, 288]
SLIDES = ["r211o284", "r211o285", "r211o286", "r211o287", "p86"]
COUNTS = [31, 33, 37, 40, 42]
CHUNKS = ["", "1717876", "1718279", "1719284", "1718410"]
STATES = [
    "Static baseline; all four ordered paragraphs hidden",
    "Chunk 1; reveal sidetrips-tour definition introduction",
    "Chunk 2; add the Tour With Sidetrips definition",
    "Chunk 3; add the example path and side trip",
    "Chunk 4; add the same-node condition; complete source state",
]
OBJECTS = [
    "all slide elements except p86_i3777–p86_i3787 text and bullet groups",
    "p86_i3777 bullet and p86_i3778 introduction; later paragraphs hidden",
    "paragraphs 1–2, including p86_i3779–p86_i3782",
    "paragraphs 1–3, including p86_i3783–p86_i3785",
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
    if PDF.stat().st_size != 2923842:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 289:
        raise SystemExit(f"Expected 289 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p86")
    if source["output_slide"] != "284" or source["source_pdf_page"] != "57":
        raise SystemExit("Expected source p86 at output 284 / Fall page 57")

    new_fields = [
        "round211_final_visual_status", "round211_pdf_pages", "round211_pdf_bytes",
        "round211_pdf_sha256", "round211_api_revision", "round211_state",
        "round211_review_finding", "round211_notes_audit", "round211_png_sha256",
        "round211_source_png_sha256", "round211_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 284:
            row["output_slide"] = str(int(row["output_slide"]) + 4)

    source.update({
        "source_slide_id": "1717736", "source_slide_node_id": "1717800",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "4",
        "source_build_chunk_ids": "1717876;1718279;1719284;1718410",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; chunks 1717876;1718279;1719284;1718410",
        "build_status": "PASS; five cumulative states reproduce one decoded By Paragraph event with four chunks; cached node event count 3 is documented",
        "review_status": "Round 211 individual visual review passed for all five states against exact Fall page 57 and decoded chunk order; cache discrepancy documented for batch-level disposition",
    })
    clones = []
    for i in range(4):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/5: {STATES[i]}",
            "review_status": "Round 211 individual visual review passed against exact Fall page 57 and ordered chunks; cache discrepancy documented; Batch 3 acceptance review remains pending",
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
                "round211_final_visual_status": "PASS",
                "round211_pdf_pages": "293", "round211_pdf_bytes": str(PDF.stat().st_size),
                "round211_pdf_sha256": sha(PDF), "round211_api_revision": args.revision,
                "round211_state": STATES[i],
                "round211_review_finding": "PASS; four decoded By Paragraph chunks accumulate in exact order; final state matches exact Fall page 57; no added clipping or overlap. Keynote cached count 3 differs from the single decoded event and is recorded for batch-level source audit disposition.",
                "round211_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round211_png_sha256": sha(png), "round211_source_png_sha256": sha(SOURCE),
                "round211_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 293 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 294)]:
        raise SystemExit("Updated map is not contiguous at 293 rows")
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
                "round": "211", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "57", "source_keynote_order": "61",
                "source_build_state": STATES[i], "source_chunk_id": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "293", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 57 and ordered By Paragraph chunks; no added clipping or overlap. Cached Keynote count 3 versus one decoded event is documented for batch-level disposition.",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded five Round 211 states; map has 293 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
