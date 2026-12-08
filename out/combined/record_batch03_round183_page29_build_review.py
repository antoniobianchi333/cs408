#!/usr/bin/env python3
"""Record Batch 3 Round 183's page-29 build expansion and visual evidence."""
import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-03-round34-wip-slide-map.csv"
REVIEW = ROOT / "out/combined/final-batches/batch-03-round183-coverage-criteria-page29-build-review.csv"
PDF = ROOT / "out/.build/batch-03/round183-page29-review/presentation.pdf"
RENDER_DIR = ROOT / "out/.build/batch-03/round183-page29-review"
SOURCE_RENDER = RENDER_DIR / "source-page-029.png"
REVISION = "RwoODzPibcnVzQ"
PDF_PAGES = 248
PDF_BYTES = 2802088
PDF_SHA256 = "8e46a29a913d93e949ac2f9bc30a1bc3f045b2f43a84e7aac64b1511ec6aa15c"
CHUNKS = [
    "1712522", "1712518", "1712496", "1712576", "1712491",
    "1712563", "1712500", "1712556", "1712528", "1712503",
]
STATE_TEXT = [
    "Node Coverage definition; later content hidden",
    "Node definition plus first subset relation",
    "Edge Coverage label and box added",
    "Edge Coverage definition added",
    "Second subset relation added",
    "Edge-Pair Coverage label and box added",
    "Edge-Pair Coverage definition added",
    "Third subset relation added",
    "Complete Path Coverage label and box added",
    "Complete Path Coverage definition; complete source state",
]
ELEMENT_COUNTS = [8, 9, 12, 15, 16, 19, 22, 23, 26, 29]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


if not PDF.exists() or PDF.stat().st_size != PDF_BYTES or sha(PDF) != PDF_SHA256:
    raise SystemExit("Fresh Round 183 PDF does not match the verified API export")
if not SOURCE_RENDER.exists():
    raise SystemExit("Copy the exact Fall source page-29 render into the Round 183 review folder first")

with MAP.open(newline="", encoding="utf-8") as stream:
    reader = csv.DictReader(stream)
    fields = reader.fieldnames
    rows = list(reader)
assert fields and len(rows) == 239, f"Unexpected pre-expansion map row count: {len(rows)}"

source = next(
    row for row in rows
    if row["google_wip_slide_object_id"] == "p58" and row["source_pdf_page"] == "29"
)
assert source["output_slide"] == "206"

# The new states are inserted directly before p58. Shift all existing later
# output numbers, retaining each row's native slide ID and source identity.
for row in rows:
    row["google_wip_revision_id"] = REVISION
    if int(row["output_slide"]) >= 206:
        row["output_slide"] = str(int(row["output_slide"]) + 9)

source.update({
    "source_slide_id": "1712473",
    "source_slide_node_id": "1712474",
    "keynote_build_event_count": "7",
    "keynote_build_chunk_count": "10",
    "build_status": "PASS; final state 10/10 retains the complete Coverage Criteria source slide",
    "review_status": "Round 183 individual visual review passed; Batch 3 acceptance review remains pending",
})

new_rows = []
for state, output in enumerate(range(206, 215), start=1):
    row = source.copy()
    row.update({
        "google_wip_slide_object_id": f"r183o{output}",
        "output_slide": str(output),
        "row_type": "build_state",
        "build_status": f"PASS; state {state}/10: {STATE_TEXT[state - 1]}",
        "review_status": "Round 183 individual visual review passed; Batch 3 acceptance review remains pending",
    })
    new_rows.append(row)

source_index = rows.index(source)
rows[source_index:source_index] = new_rows
assert len(rows) == 248
assert [row["output_slide"] for row in rows] == [str(i) for i in range(1, 249)]
with MAP.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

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
    for state, output in enumerate(range(206, 216), start=1):
        native = f"r183o{output}" if output < 215 else "p58"
        image = RENDER_DIR / f"slide-{output:03}.png"
        writer.writerow({
            "round": 183,
            "output_slide": output,
            "native_slide_id": native,
            "source_pdf_page": 29,
            "source_keynote_order": 33,
            "source_build_state": STATE_TEXT[state - 1],
            "visible_chunk_ids": ";".join(CHUNKS[:state]),
            "api_revision": REVISION,
            "pdf_pages": PDF_PAGES,
            "pdf_bytes": PDF_BYTES,
            "pdf_sha256": PDF_SHA256,
            "render_path": image.relative_to(ROOT),
            "render_dpi": 120,
            "render_sha256": sha(image),
            "source_render_path": SOURCE_RENDER.relative_to(ROOT),
            "source_render_sha256": sha(SOURCE_RENDER),
            "notes_audit": "PASS; native notes object has one 9 pt run",
            "api_object_count": ELEMENT_COUNTS[state - 1],
            "review_finding": (
                f"PASS: cumulative Keynote chunk order matches state {state}/10; "
                "the source content appears without added clipping or overlap. "
                "Output 215 is the complete state compared with exact Fall page 29."
            ),
            "acceptance_status": "Individual state review complete; Batch 3 remains WIP pending full-batch acceptance review.",
        })

print(f"Updated {MAP.relative_to(ROOT)}: 248 ordered rows")
print(f"Wrote {REVIEW.relative_to(ROOT)}: 10 individually reviewed states")
