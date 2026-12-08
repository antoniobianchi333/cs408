#!/usr/bin/env python3
"""Record Batch 3 Round 184's page-30 build expansion and visual evidence."""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round184-coverage-criteria-page30-build-review.csv"
RENDER_DIR = ROOT / "out/.build/batch-03/round184-page30-review"
SOURCE_RENDER = RENDER_DIR / "source-page-030.png"
CHUNKS = ["1806211", "1829062", "1829063", "1829064", "1829065", "1829066"]
STATE_TEXT = [
    "Key assumption callout",
    "Node Coverage definition added",
    "Edge Coverage definition added",
    "Edge-Pair Coverage definition added",
    "Complete Path Coverage definition added",
    "Loop limitation; complete source state",
]
ELEMENT_COUNTS = [23, 25, 28, 31, 34, 38]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", required=True)
    parser.add_argument("--notes-verified", action="store_true")
    args = parser.parse_args()
    pdf = RENDER_DIR / "presentation.pdf"
    if not args.notes_verified:
        raise SystemExit("Confirm native 9 pt notes readback before recording visual PASS")
    if not SOURCE_RENDER.exists() or not pdf.exists():
        raise SystemExit("Round 184 source render or fresh PDF is missing")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    pages = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    if pages != 253:
        raise SystemExit(f"Expected 253-page fresh PDF, found {pages}")

    with MAP.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    if not fields or len(rows) != 248:
        raise SystemExit(f"Expected 248 pre-expansion map rows, found {len(rows)}")
    source = next(row for row in rows if row["google_wip_slide_object_id"] == "p59")
    if source["output_slide"] != "216":
        raise SystemExit("Unexpected pre-expansion p59 output position")
    for row in rows:
        row["google_wip_revision_id"] = args.revision
        if int(row["output_slide"]) >= 216:
            row["output_slide"] = str(int(row["output_slide"]) + 5)
    source.update({
        "source_slide_id": "1805895",
        "source_slide_node_id": "1805898",
        "keynote_build_event_count": "2",
        "keynote_build_chunk_count": "6",
        "build_status": "PASS; final state 6/6 retains the complete Coverage Criteria source slide",
        "review_status": "Round 184 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    clones = []
    for state, output in enumerate(range(216, 221), start=1):
        row = source.copy()
        row.update({
            "google_wip_slide_object_id": f"r184o{output}",
            "output_slide": str(output),
            "row_type": "build_state",
            "build_status": f"PASS; state {state}/6: {STATE_TEXT[state - 1]}",
            "review_status": "Round 184 individual visual review passed; Batch 3 acceptance review remains pending",
        })
        clones.append(row)
    source_index = rows.index(source)
    rows[source_index:source_index] = clones
    if len(rows) != 253 or [r["output_slide"] for r in rows] != [str(i) for i in range(1, 254)]:
        raise SystemExit("Updated map is not contiguous at 253 rows")
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    pdf_bytes = pdf.stat().st_size
    pdf_sha = sha(pdf)
    headers = [
        "round", "output_slide", "native_slide_id", "source_pdf_page",
        "source_keynote_order", "source_build_state", "visible_chunk_ids",
        "api_revision", "pdf_pages", "pdf_bytes", "pdf_sha256", "render_path",
        "render_dpi", "render_sha256", "source_render_path", "source_render_sha256",
        "notes_audit", "api_object_count", "review_finding", "acceptance_status",
    ]
    with REVIEW.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        for state, output in enumerate(range(216, 222), start=1):
            native = f"r184o{output}" if output < 221 else "p59"
            image = RENDER_DIR / f"slide-{output:03}.png"
            writer.writerow({
                "round": 184,
                "output_slide": output,
                "native_slide_id": native,
                "source_pdf_page": 30,
                "source_keynote_order": 34,
                "source_build_state": STATE_TEXT[state - 1],
                "visible_chunk_ids": ";".join(CHUNKS[:state]),
                "api_revision": args.revision,
                "pdf_pages": pages,
                "pdf_bytes": pdf_bytes,
                "pdf_sha256": pdf_sha,
                "render_path": image.relative_to(ROOT),
                "render_dpi": 120,
                "render_sha256": sha(image),
                "source_render_path": SOURCE_RENDER.relative_to(ROOT),
                "source_render_sha256": sha(SOURCE_RENDER),
                "notes_audit": "PASS; native notes object has one explicit 9 pt run",
                "api_object_count": ELEMENT_COUNTS[state - 1],
                "review_finding": (
                    f"PASS: cumulative source build order matches state {state}/6; "
                    "the slide has no added clipping or overlap. Output 221 is the "
                    "complete source state compared with exact Fall page 30."
                ),
                "acceptance_status": "Individual state review complete; Batch 3 remains WIP pending full-batch acceptance review.",
            })
    print(f"Updated {MAP.relative_to(ROOT)}: 253 ordered rows")
    print(f"Wrote {REVIEW.relative_to(ROOT)}: 6 individually reviewed states")


if __name__ == "__main__":
    main()
