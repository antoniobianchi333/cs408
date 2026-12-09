#!/usr/bin/env python3
"""Record Batch 3 Round 215's ten page-62 states and render evidence."""
import argparse
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round215-recap-page62-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round215-page62-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = ROOT / "out/.build/batch-03/reconciliation/fall-coverage/page-62.png"
OUTPUTS = list(range(304, 314))
SLIDES = [f"r215o{n}" for n in range(304, 313)] + ["p91"]
COUNTS = [3, 6, 8, 11, 14, 17, 19, 21, 24, 26]
CHUNKS = ["", "1580402", "1580402;1580398", "1580402;1580398;1580370",
          "1580402;1580398;1580370;1580431",
          "1580402;1580398;1580370;1580431;1580595",
          "1580402;1580398;1580370;1580431;1580595;1663495",
          "1580402;1580398;1580370;1580431;1580595;1663495;1663496",
          "1580402;1580398;1580370;1580431;1580595;1663495;1663496;1663497",
          "1580402;1580398;1580370;1580431;1580595;1663495;1663496;1663497;1798166"]
STATES = [
    "Static baseline; all recap content hidden",
    "Chunk 1; reveal the Today heading and underline",
    "Chunk 2; add the coverage-criteria summary",
    "Chunk 3; add Node, Edge, and Edge-Pair coverage",
    "Chunk 4; add Prime Paths coverage",
    "Chunk 5; add stronger criteria subsumption",
    "Chunk 6; add syntactic requirements and semantic satisfaction",
    "Chunk 7; add sidetrips, detours, and best-effort touring",
    "Chunk 8; add the Next Time heading and underline",
    "Chunk 9; add More semantic coverage criteria; complete state",
]
OBJECTS = [
    "Recap title and title underline only",
    "p91_i3921–i3922 and i3941: Today bullet, heading, and underline",
    "through p91_i3923–i3924: first summary bullet",
    "through p91_i3925–i3927: Node/Edge/Edge-Pair item",
    "through p91_i3928–i3930: Prime Paths item",
    "through p91_i3931–i3933: stronger criteria item",
    "through p91_i3934–i3935: syntactic/semantic item",
    "through p91_i3936–i3937: sidetrips/detours item",
    "through p91_i3938–i3939 and i3942: Next Time heading and underline",
    "all nine chunks, ending with p91_i3940 and i3943",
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
    if PDF.stat().st_size != 2959330:
        raise SystemExit(f"Unexpected API PDF byte count: {PDF.stat().st_size}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = list(reader.fieldnames), list(reader)
    if len(rows) != 304:
        raise SystemExit(f"Expected 304 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p91")
    if source["output_slide"] != "304" or source["source_pdf_page"] != "62":
        raise SystemExit("Expected source p91 at output 304 / Fall page 62")

    new_fields = [
        "round215_final_visual_status", "round215_pdf_pages", "round215_pdf_bytes",
        "round215_pdf_sha256", "round215_api_revision", "round215_state",
        "round215_review_finding", "round215_notes_audit", "round215_png_sha256",
        "round215_source_png_sha256", "round215_api_object_count",
    ]
    for field in new_fields:
        if field not in fields:
            fields.append(field)
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 304:
            row["output_slide"] = str(int(row["output_slide"]) + 9)

    source.update({
        "source_slide_id": "1580364", "source_slide_node_id": "1580367",
        "keynote_build_event_count": "1", "keynote_build_chunk_count": "9",
        "source_build_chunk_ids": "1580402;1580398;1580370;1580431;1580595;1663495;1663496;1663497;1798166",
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; nine ordered chunks",
        "build_status": "PASS; ten cumulative states reproduce one decoded By Paragraph event with nine chunks; cached node event count 7 is documented",
        "review_status": "Round 215 individual visual review passed for all ten states against exact Fall page 62 and decoded chunk order; cache discrepancy remains for batch-level source audit",
    })
    clones = []
    for i in range(9):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[i], "output_slide": str(OUTPUTS[i]),
            "row_type": "build_state", "build_status": f"PASS; state {i+1}/10: {STATES[i]}",
            "review_status": "Round 215 individual visual review passed against exact Fall page 62 and ordered By Paragraph chunks; cached event-count discrepancy documented; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    rows[rows.index(source):rows.index(source)] = clones
    rows.sort(key=lambda row: int(row["output_slide"]))
    pdf_sha = sha(PDF)
    source_sha = sha(SOURCE)
    finding = "PASS; one decoded By Paragraph event accumulates nine recap chunks in exact order; final state matches the previously reviewed complete slide pixel-for-pixel. Title underline, section underlines, colored emphasis, and all text remain visible; no added clipping or overlap. The cached node event count 7 versus one decoded event is recorded for batch-level reconciliation."
    for row in rows:
        out = int(row["output_slide"])
        if out in OUTPUTS:
            i = OUTPUTS.index(out)
            image = RENDER_DIR / f"slide-{out}.png"
            row.update({
                "round215_final_visual_status": "PASS",
                "round215_pdf_pages": "313", "round215_pdf_bytes": str(PDF.stat().st_size),
                "round215_pdf_sha256": pdf_sha, "round215_api_revision": args.revision,
                "round215_state": STATES[i], "round215_review_finding": finding,
                "round215_notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "round215_png_sha256": sha(image), "round215_source_png_sha256": source_sha,
                "round215_api_object_count": str(COUNTS[i]),
            })
    if len(rows) != 313 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 314)]:
        raise SystemExit("Updated map is not contiguous at 313 rows")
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
                "round": "215", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "62", "source_keynote_order": "66",
                "source_build_state": STATES[i], "source_chunk_ids": CHUNKS[i],
                "native_visible_object_ids": OBJECTS[i], "api_revision": args.revision,
                "pdf_pages": "313", "pdf_bytes": str(PDF.stat().st_size), "pdf_sha256": pdf_sha,
                "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": source_sha,
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]), "review_finding": finding,
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded ten Round 215 states; map has 313 contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
