#!/usr/bin/env python3
"""Record Batch 3 Round 209's four page-55 build states and evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round209-coverage-criteria-page55-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round209-page55-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-55.png"
OUTPUTS = [274, 275, 276, 277]
SLIDES = ["r209o274", "r209o275", "r209o276", "p84"]
COUNTS = [42, 44, 46, 47]
CHUNKS = ["", "1829060", "1829061", "1718022"]
STATES = [
    "Static baseline; hide both question/answer paragraphs and final hierarchy symbol",
    "By Paragraph chunk 1; reveal question and its bullet",
    "By Paragraph chunk 2; add answer and its bullet",
    "All at Once chunk; reveal final hierarchy symbol; complete source state",
]
VISIBLE = [
    "all slide elements except p84_i3704, p84_i3705, p84_i3706, p84_i3708, and p84_i3728",
    "question p84_i3705 and bullet p84_i3704; answer and final hierarchy symbol hidden",
    "question/answer p84_i3705 and p84_i3708 with bullets p84_i3704 and p84_i3706; final hierarchy symbol hidden",
    "all source slide elements, including p84_i3728",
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
    if PDF.stat().st_size != 2900163:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 281:
        raise SystemExit(f"Expected 281 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p84")
    if source["output_slide"] != "274" or source["source_pdf_page"] != "55":
        raise SystemExit("Expected source p84 at output 274 / Fall page 55")

    new_fields = [
        "round209_final_visual_status", "round209_pdf_pages", "round209_pdf_bytes",
        "round209_pdf_sha256", "round209_api_revision", "round209_state",
        "round209_review_finding", "round209_notes_audit", "round209_png_sha256",
        "round209_source_png_sha256", "round209_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 274:
            row["output_slide"] = str(int(row["output_slide"]) + 3)

    source.update({
        "source_slide_id": "1717732", "source_slide_node_id": "1717822",
        "keynote_build_event_count": "2", "keynote_build_chunk_count": "3",
        "source_build_chunk_ids": "1829060;1829061;1718022",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; All at Once: apple:bc-appear",
        "build_status": "PASS; four cumulative states reproduce two ordered events and three chunks",
        "review_status": "Round 209 individual visual review passed for all four states against exact Fall page 55 and source build order; Batch 3 acceptance review remains pending",
    })
    clones = []
    for i in range(3):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/4: {STATES[i]}",
            "review_status": "Round 209 individual visual review passed against exact Fall page 55 and ordered chunks; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    rows[rows.index(source):rows.index(source)] = clones
    rows.sort(key=lambda row: int(row["output_slide"]))
    for row in rows:
        out = int(row["output_slide"])
        if out in OUTPUTS:
            i = OUTPUTS.index(out)
            png = RENDER_DIR / f"slide-{out}.png"
            row.update({
                "round209_final_visual_status": "PASS",
                "round209_pdf_pages": "284", "round209_pdf_bytes": str(PDF.stat().st_size),
                "round209_pdf_sha256": sha(PDF), "round209_api_revision": args.revision,
                "round209_state": STATES[i],
                "round209_review_finding": "PASS; source bullets and text reveal in decoded order; final state matches exact Fall page 55; no added clipping or overlap",
                "round209_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round209_png_sha256": sha(png), "round209_source_png_sha256": sha(SOURCE),
                "round209_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 284 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 285)]:
        raise SystemExit("Updated map is not contiguous at 284 rows")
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
                "round": "209", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "55", "source_keynote_order": "59",
                "source_build_state": STATES[i], "source_chunk_id": CHUNKS[i],
                "native_visible_object_ids": VISIBLE[i], "api_revision": args.revision,
                "pdf_pages": "284", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": sha(PDF),
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 55 and ordered By Paragraph / All at Once chunks; no added clipping or overlap",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded four Round 209 states; map has 284 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
