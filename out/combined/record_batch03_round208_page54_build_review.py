#!/usr/bin/env python3
"""Record Batch 3 Round 208's four states for the page-54 paragraph build."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round208-prime-path-coverage-page54-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round208-page54-build-review"
PDF = RENDER_DIR / "presentation.pdf"
SOURCE = RENDER_DIR / "source-page-054.png"
CHUNKS = ["1829057", "1829058", "1829059"]
OUTPUTS = [270, 271, 272, 273]
SLIDES = ["r208o270", "r208o271", "r208o272", "p83"]
COUNTS = [47, 48, 49, 50]
STATES = [
    "Static baseline; all three build paragraphs hidden",
    "Chunk 1; reveal the PPC/EPC question",
    "Chunk 2; add the answer 'A: No!'",
    "Chunk 3; add the EPC explanation; complete source state",
]
VISIBLE = [
    "all slide elements except p83_i3655, p83_i3657, and p83_i3659",
    "p83_i3655 question; later answer and explanation hidden",
    "p83_i3655 question and p83_i3657 answer; explanation hidden",
    "p83_i3655 question, p83_i3657 answer, and p83_i3659 explanation",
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
    info = subprocess.run(["pdfinfo", str(PDF)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 281:
        raise SystemExit(f"Expected a fresh 281-page API PDF, found {pages}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    if not fields or len(rows) != 278:
        raise SystemExit(f"Expected the 278-row pre-expansion map, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p83")
    if source["output_slide"] != "270" or source["source_pdf_page"] != "54":
        raise SystemExit("Expected source p83 at pre-expansion output 270 / Fall page 54")

    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 270:
            row["output_slide"] = str(int(row["output_slide"]) + 3)
    source.update({
        "source_slide_id": "1717704",
        "source_slide_node_id": "1717808",
        "keynote_build_event_count": "1",
        "keynote_build_chunk_count": "3",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "keynote_effect_markers": "By Paragraph: apple:bc-appear; chunks " + ";".join(CHUNKS),
        "build_status": "PASS; four cumulative states reproduce one By Paragraph apple:bc-appear event with three chunks",
        "review_status": "Round 208 individual visual review passed for all four states against source/build order; Batch 3 acceptance review remains pending",
    })
    clones = []
    for index, output in enumerate(OUTPUTS[:-1]):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": SLIDES[index],
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {index + 1}/4: {STATES[index]}",
            "review_status": "Round 208 individual visual review passed against exact Fall page 54 and ordered chunks; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 281 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 282)]:
        raise SystemExit("Updated map is not contiguous at 281 rows")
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
            chunk_id = "" if i == 0 else CHUNKS[i - 1]
            writer.writerow({
                "round": "208", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "54", "source_keynote_order": "58", "source_build_state": STATES[i],
                "source_chunk_id": chunk_id, "native_visible_object_ids": VISIBLE[i],
                "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(PDF.stat().st_size),
                "pdf_sha256": sha(PDF), "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE),
                "notes_audit": "PASS; fresh Slides API readback contains one 9 pt speaker-notes run",
                "api_object_count": str(COUNTS[i]),
                "review_finding": "PASS; individually inspected against exact Fall page 54 and the ordered By Paragraph chunks; the visible paragraphs accumulate in source order, final state matches the source, with no added clipping or overlap.",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded four Round 208 states; map has {len(rows)} contiguous rows at revision {args.revision}.")
    print(REVIEW)


if __name__ == "__main__":
    main()
