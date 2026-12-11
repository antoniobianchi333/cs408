#!/usr/bin/env python3
"""Record and reconcile Batch 5 Round 49 opening Active Logic states."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "out/combined/final-batches"
BUILD = ROOT / "out/.build/wip-batch-05/round65-opening-active-builds"
EXPORT = BUILD / "current-export"
MAP = FINAL / "batch-05-wip-source-map.csv"
REVISION = "qXGxanXmPiZ0Sw"
PDF = EXPORT / "presentation.pdf"

P72_STATES = (
    ("b5p72s2", "1/11: truth-table header appears"),
    ("b5p72s3", "2/11: table row C1 appears"),
    ("b5p72s4", "3/11: table row C2 appears"),
    ("b5p72s5", "4/11: table row C3 appears"),
    ("b5p72s6", "5/11: table row C4 appears"),
    ("b5p72s7", "6/11: table ellipsis row appears"),
    ("b5p72s8", "7/11: table row C9 appears"),
    ("b5p72s9", "8/11: table row C10 appears"),
    ("b5p72s10", "9/11: table row C11 appears"),
    ("b5p72s11", "10/11: bottom table ellipsis row appears"),
    ("p72", "11/11: complete table and observation callout"),
)
P73_STATES = (
    ("b5p73s1", "1/7: Last time heading"),
    ("b5p73s2", "2/7: adds Logic Coverage summary"),
    ("b5p73s3", "3/7: adds Step 1"),
    ("b5p73s4", "4/7: adds Step 2"),
    ("b5p73s5", "5/7: adds criteria tradeoff"),
    ("b5p73s6", "6/7: adds Today heading"),
    ("p73", "7/7: complete Game Plan with Today summary"),
)

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

def main() -> None:
    assert PDF.is_file() and PDF.stat().st_size == 4_151_192
    checksum = sha256(PDF)
    assert checksum == "05e9812facd870c6d59ef1432c29f6177daf9bccb7e969e018b08958cd6449e4"
    for number in range(1, 266):
        assert (EXPORT / f"slide-{number:03}.png").is_file(), number

    with MAP.open(encoding="utf-8-sig", newline="") as stream:
        original = list(csv.DictReader(stream))
    original = [row for row in original
                if not row["native_slide_id"].startswith(("b5p72s", "b5p73s"))]
    assert len(original) == 249
    by_id = {row["native_slide_id"]: row for row in original}
    assert "p72" in by_id and "p73" in by_id

    expanded: list[dict] = []
    for row in original:
        native_id = row["native_slide_id"]
        if native_id == "p72":
            for slide_id, state in P72_STATES[:-1]:
                added = dict(row)
                added["native_slide_id"] = slide_id
                added["build_state"] = f"Active Logic Coverage source page 5; {state}; Keynote order 5"
                expanded.append(added)
            row["build_state"] = "Active Logic Coverage source page 5; final state 11/11, table and observation callout; Keynote order 5"
        elif native_id == "p73":
            for slide_id, state in P73_STATES[:-1]:
                added = dict(row)
                added["native_slide_id"] = slide_id
                added["build_state"] = f"Active Logic Coverage source page 6; {state}; Keynote order 6"
                expanded.append(added)
            row["build_state"] = "Active Logic Coverage source page 6; final state 7/7, complete Game Plan; Keynote order 6"
        expanded.append(row)
    assert len(expanded) == 265
    assert [r["native_slide_id"] for r in expanded[77:95]] == [
        *(x[0] for x in P72_STATES), *(x[0] for x in P73_STATES)]

    status = (
        f"WIP; live Slides API revision {REVISION}; 265 ordered slides. Fresh API export: 265 pages, "
        f"{PDF.stat().st_size:,} bytes, SHA256 {checksum}; all pages rendered at 120 dpi. "
        "Round 49 added ten editable cumulative states before p72: outputs 78–87 show the table header "
        "then C1–C4, the ellipsis row, and C9–C11 plus bottom ellipsis, in source build order. Output 88 "
        "is the complete table plus the final observation callout. Outputs 89–94 reveal Game Plan "
        "paragraphs 1–6 cumulatively; output 95 is complete. Focused full-size visual review and live "
        "Slides API object/notes checks passed for outputs 78–95. The fresh complete deck has 265 pages. "
        "The fresh full-deck render reconciliation is recorded: all 249 preexisting native slide IDs "
        "are pixel-identical to their Round 46 renders, and the 16 new frames have focused review. "
        "The remaining source/build queue is 65 Logic Coverage pages (outputs 2–66); these are review "
        "targets, not confirmed defects or a known number of required additions. The independent second pass for 20 build-state frames "
        "is complete (20/20 pass; see Round 50). Remaining source/build reconciliation, current "
        "notes/order and package audits, and acceptance remain open."
    )
    for index, row in enumerate(expanded, start=1):
        row["wip_output_slide"] = str(index)
        row["api_revision"] = REVISION
        row["notes_font_pt"] = "9"
        row["wip_status"] = status
    write_csv(MAP, expanded, list(original[0]))

    review = []
    p72_counts = [81, 88, 95, 102, 109, 116, 123, 130, 137, 144, 151]
    p73_counts = [7, 11, 14, 17, 20, 23, 25]
    for output, (slide_id, state) in enumerate(P72_STATES, start=78):
        i = output - 78
        review.append({"round": 49, "output_slide": output, "native_slide_id": slide_id,
                       "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": 5,
                       "source_keynote_order": 5, "build_state": state, "api_revision": REVISION,
                       "page_element_count": p72_counts[i], "notes_font_pt": 9,
                       "api_render": f"out/.build/wip-batch-05/round65-opening-active-builds/current-export/slide-{output:03}.png",
                       "source_render": "out/.build/wip-batch-05/round58-source/active/page-05.png",
                       "visual_result": "PASS; full-size state inspected against exact source page and ordered Keynote chunks; callout appears only on final state; no added clipping or overlap"})
    for output, (slide_id, state) in enumerate(P73_STATES, start=89):
        i = output - 89
        review.append({"round": 49, "output_slide": output, "native_slide_id": slide_id,
                       "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": 6,
                       "source_keynote_order": 6, "build_state": state, "api_revision": REVISION,
                       "page_element_count": p73_counts[i], "notes_font_pt": 9,
                       "api_render": f"out/.build/wip-batch-05/round65-opening-active-builds/current-export/slide-{output:03}.png",
                       "source_render": "out/.build/wip-batch-05/round58-source/active/page-06.png",
                       "visual_result": "PASS; full-size state inspected against exact source page and ordered By Paragraph chunks; no added clipping or overlap"})
    review_path = FINAL / "batch-05-round49-opening-active-build-review.csv"
    write_csv(review_path, review, list(review[0]))

    print(json.dumps({"map_rows": len(expanded), "pdf_pages": 265, "pdf_bytes": PDF.stat().st_size,
                      "pdf_sha256": checksum, "build_state_rows": len(review),
                      "source_build_queue": 65, "review_ledger": str(review_path.relative_to(ROOT))},
                     separators=(",", ":")))

if __name__ == "__main__":
    main()
