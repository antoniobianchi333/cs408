#!/usr/bin/env python3
"""Record Batch 3 Round 190's page-36 two-callout build review."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round190-prime-path-coverage-page36-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round190-page36-review"
SOURCE_RENDER = RENDER_DIR / "source-page-036-36.png"
CHUNKS = ["1808974", "1809183"]
STATES = [
    "Static baseline: title, CFG, PPC definition, and Intuition; both callouts hidden",
    "First All-at-Once event: add the lower-right prime-path question",
    "Second event: add the blue Key assumption callout; complete source state",
]
OBJECT_GROUPS = [
    "native title, CFG, and two body paragraphs; both callouts hidden",
    "p65_i2074;p65_i2076;p65_i2079 question frame and text",
    "p65_i2077;p65_i2078;p65_i2080;p65_i2081;p65_i2082 Key assumption panel and text",
]
ELEMENT_COUNTS = [42, 45, 50]
SLIDES = ["r190o250", "r190o251", "p65"]
NOTES = "PASS; API-exported PPTX notes XML has one whitespace run at 9 pt (sz=900)"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation-final2.pdf"
    if not pdf.exists() or not SOURCE_RENDER.exists():
        raise SystemExit("Round 190 source render or fresh API PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 278:
        raise SystemExit(f"Expected 278-page fresh API PDF, found {pages}")
    images = [RENDER_DIR / f"repaired-slide-{n}.png" for n in range(250, 253)]
    if any(not p.exists() for p in images):
        raise SystemExit("One or more repaired individual-review renders are missing")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields, rows = reader.fieldnames, list(reader)
    if not fields or len(rows) != 276:
        raise SystemExit(f"Expected 276 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p65")
    if source["output_slide"] != "250":
        raise SystemExit("Unexpected pre-expansion p65 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 250:
            row["output_slide"] = str(int(row["output_slide"]) + 2)
    source.update({
        "source_slide_id": "1808869",
        "source_slide_node_id": "1808874",
        "keynote_build_event_count": "2",
        "keynote_build_chunk_count": "2",
        "source_build_chunk_ids": ";".join(CHUNKS),
        "build_status": "PASS; All-at-Once question callout, then By Paragraph Key assumption callout",
        "review_status": "Round 190 individual visual review passed after body fit repair; Batch 3 acceptance review remains pending",
    })
    clones = []
    for output in (250, 251):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r190o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {output - 249}/3: {STATES[output - 250]}",
            "review_status": "Round 190 individual visual review passed after body fit repair; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 278 or [row["output_slide"] for row in rows] != [str(i) for i in range(1, 279)]:
        raise SystemExit("Updated map is not contiguous at 278 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    pdf_bytes, pdf_sha = pdf.stat().st_size, sha(pdf)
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
        for i, output in enumerate(range(250, 253)):
            image = images[i]
            writer.writerow({
                "round": "190", "output_slide": str(output), "native_slide_id": SLIDES[i],
                "source_pdf_page": "36", "source_keynote_order": "40", "source_build_state": STATES[i],
                "source_chunk_id": CHUNKS[min(i, 1)], "native_visible_object_ids": OBJECT_GROUPS[i],
                "api_revision": args.revision, "pdf_pages": str(pages), "pdf_bytes": str(pdf_bytes),
                "pdf_sha256": pdf_sha, "render_path": str(image.relative_to(ROOT)), "render_dpi": "120",
                "render_sha256": sha(image), "source_render_path": str(SOURCE_RENDER.relative_to(ROOT)),
                "source_render_sha256": sha(SOURCE_RENDER), "notes_audit": NOTES,
                "api_object_count": str(ELEMENT_COUNTS[i]),
                "review_finding": "PASS; individually inspected in source/build order against exact Fall page 36; 33 pt body fit repair clears right-edge clipping, baselines align, source callout overlap preserved",
                "acceptance_status": "Batch 3 WIP; full-batch review and independent double-check pending",
            })
    print(f"Recorded three Round 190 states; map has {len(rows)} contiguous rows at revision {args.revision}.")
    print(f"Review evidence: {REVIEW}")


if __name__ == "__main__":
    main()
