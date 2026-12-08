#!/usr/bin/env python3
"""Record Batch 3 Round 213's five page-59 build states and evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round213-coverage-criteria-page59-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round213-page59-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-59.png"
OUTPUTS = [294, 295, 296, 297, 298]
SLIDES = ["r213o294", "r213o295", "r213o296", "r213o297", "p88"]
COUNTS = [5, 9, 11, 14, 17]
CHUNKS = ["", "1719316", "1830951", "1830952", "1830953"]
STATES = [
    "Static baseline; all four ordered paragraphs hidden",
    "Chunk 1; reveal the problem statement",
    "Chunk 2; add the best-effort solution",
    "Chunk 3; add the first solution step",
    "Chunk 4; add the remaining-criteria step; complete state",
]
OBJECTS = [
    "title and static layout only; build text and bullets hidden",
    "p88_i3862 bullet and p88_i3863–p88_i3865 problem statement",
    "paragraphs 1–2, including p88_i3866 and p88_i3867",
    "paragraphs 1–3, including p88_i3868–p88_i3870",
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
    if PDF.stat().st_size != 2939798:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 297:
        raise SystemExit(f"Expected 297 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p88")
    if source["output_slide"] != "294" or source["source_pdf_page"] != "59":
        raise SystemExit("Expected source p88 at output 294 / Fall page 59")

    new_fields = [
        "round213_final_visual_status", "round213_pdf_pages", "round213_pdf_bytes",
        "round213_pdf_sha256", "round213_api_revision", "round213_state",
        "round213_review_finding", "round213_notes_audit", "round213_png_sha256",
        "round213_source_png_sha256", "round213_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 294:
            row["output_slide"] = str(int(row["output_slide"]) + 4)

    source.update({
        "source_slide_id": "1717703", "source_slide_node_id": "1717794",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "4",
        "source_build_chunk_ids": "1719316;1830951;1830952;1830953",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; chunks 1719316;1830951;1830952;1830953",
        "build_status": "PASS; five cumulative states reproduce one decoded By Paragraph event with four chunks; cached node event count 3 is documented",
        "review_status": "Round 213 individual visual review passed for all five states against exact Fall page 59 and decoded chunk order; cache discrepancy documented for batch-level disposition",
    })
    clones = []
    for i in range(4):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/5: {STATES[i]}",
            "review_status": "Round 213 individual visual review passed against exact Fall page 59 and ordered chunks; cache discrepancy documented; Batch 3 acceptance review remains pending",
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
                "round213_final_visual_status": "PASS",
                "round213_pdf_pages": "301", "round213_pdf_bytes": str(PDF.stat().st_size),
                "round213_pdf_sha256": sha(PDF), "round213_api_revision": args.revision,
                "round213_state": STATES[i],
                "round213_review_finding": "PASS; four decoded By Paragraph chunks accumulate in exact order; final state matches exact Fall page 59; no added clipping or overlap. Keynote cached count 3 differs from the single decoded event and is recorded for batch-level source audit disposition.",
                "round213_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round213_png_sha256": sha(png), "round213_source_png_sha256": sha(SOURCE),
                "round213_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 301 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 302)]:
        raise SystemExit("Updated map is not contiguous at 301 rows")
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
                "round": "213", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "59", "source_keynote_order": "63",
                "source_build_state": STATES[i], "source_chunk_id": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "301", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 59 and ordered By Paragraph chunks; no added clipping or overlap. Cached Keynote count 3 versus one decoded event is documented for batch-level disposition.",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded five Round 213 states; map has 301 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
