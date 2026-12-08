#!/usr/bin/env python3
"""Record Batch 3 Round 210's six page-56 build states and evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round210-coverage-criteria-page56-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round210-page56-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-56.png"
OUTPUTS = [278, 279, 280, 281, 282, 283]
SLIDES = ["r210o278", "r210o279", "r210o280", "r210o281", "r210o282", "p85"]
COUNTS = [31, 35, 38, 41, 43, 45]
CHUNKS = ["", "1719687", "1720326", "1719858", "1718055", "1720175"]
OBJECTS = [
    "all slide elements except the five text/build groups and the chunk-1 underline",
    "paragraph 1: bullet p85_i3732; text p85_i3733 and p85_i3734; underline p85_i3744",
    "paragraphs 1–2; chunks 3–5 remain hidden",
    "paragraphs 1–3; chunks 4–5 remain hidden",
    "paragraphs 1–4; chunk 5 remains hidden",
    "all five source paragraphs and their bullets; complete state",
]
STATES = [
    "Static baseline; all five ordered paragraphs hidden",
    "Chunk 1; reveal Limitations statement",
    "Chunk 2; add infeasible-path explanation",
    "Chunk 3; add the two-loop-exit setup",
    "Chunk 4; add the first example path",
    "Chunk 5; add the second example path; complete source state",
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
    if PDF.stat().st_size != 2913529:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 284:
        raise SystemExit(f"Expected 284 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p85")
    if source["output_slide"] != "278" or source["source_pdf_page"] != "56":
        raise SystemExit("Expected source p85 at output 278 / Fall page 56")

    new_fields = [
        "round210_final_visual_status", "round210_pdf_pages", "round210_pdf_bytes",
        "round210_pdf_sha256", "round210_api_revision", "round210_state",
        "round210_review_finding", "round210_notes_audit", "round210_png_sha256",
        "round210_source_png_sha256", "round210_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 278:
            row["output_slide"] = str(int(row["output_slide"]) + 5)

    source.update({
        "source_slide_id": "1717716", "source_slide_node_id": "1717804",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "5",
        "source_build_chunk_ids": "1719687;1720326;1719858;1718055;1720175",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; chunks 1719687;1720326;1719858;1718055;1720175",
        "build_status": "PASS; six cumulative states reproduce one decoded By Paragraph event with five chunks; stale cached event count 4 is documented",
        "review_status": "Round 210 individual visual review passed for all six states against exact Fall page 56 and decoded chunk order; build-cache discrepancy documented; Batch 3 acceptance review remains pending",
    })
    clones = []
    for i in range(5):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/6: {STATES[i]}",
            "review_status": "Round 210 individual visual review passed against exact Fall page 56 and ordered chunks; build-cache discrepancy documented; Batch 3 acceptance review remains pending",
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
                "round210_final_visual_status": "PASS",
                "round210_pdf_pages": "289", "round210_pdf_bytes": str(PDF.stat().st_size),
                "round210_pdf_sha256": sha(PDF), "round210_api_revision": args.revision,
                "round210_state": STATES[i],
                "round210_review_finding": "PASS; five decoded By Paragraph chunks accumulate in exact order; final composition matches exact Fall page 56; no added clipping or overlap. Keynote cached count 4 differs from the single decoded event and is recorded for batch-level source audit disposition.",
                "round210_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round210_png_sha256": sha(png), "round210_source_png_sha256": sha(SOURCE),
                "round210_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 289 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 290)]:
        raise SystemExit("Updated map is not contiguous at 289 rows")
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
                "round": "210", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "56", "source_keynote_order": "60",
                "source_build_state": STATES[i], "source_chunk_id": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "289", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 56 and ordered By Paragraph chunks; no added clipping or overlap. Stale Keynote cached event count 4 versus one decoded build event is documented for batch-level disposition.",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded six Round 210 states; map has 289 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
