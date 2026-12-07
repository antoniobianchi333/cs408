#!/usr/bin/env python3
"""Record the first full-deck contact-sheet screen for the Batch 14 WIP."""

from __future__ import annotations

import csv
from pathlib import Path


MAP = Path("out/combined/final-batches/batch-14-static-candidate-map.csv")
OUTPUT = Path("out/combined/final-batches/batch-14-wip-visual-review.csv")
API_REVISION = "QI9dMYTMWAlLLQ"
PDF_SHA256 = "ab23467cb9a17fbdb71c58f72027a8ab8032b60f9cdd50fd99925acbe749ddbd"

FINDINGS = {
    14: "Several line fragments around the synchronization callout are separated or collide; compare against source and build order.",
    21: "Exercise question text and the three-interleaving diagram collide; the static baseline contains multiple cumulative states.",
    22: "The exercise body and interleaving labels are crowded; check source build order and expand the intended states.",
    32: "Opening title card still says Fall 2025; replace stale course administration during repair.",
    33: "Opening content slide still says Fall 2025; replace stale course administration during repair.",
    34: "HW5 announcement is stale; update from the current syllabus before acceptance.",
    35: "Schedule graphic shows an older term and dates; replace or remove during repair.",
    70: "A small 'Review' label is stranded at the upper-right edge; inspect whether it is an annotation or source object.",
    72: "Opening title card still says Fall 2025; replace stale course administration during repair.",
    73: "Lecture schedule refers to a 12/26 final-review lecture; update from the current syllabus.",
    74: "A small 'Review' label is stranded at the upper-right edge.",
    75: "A small 'Review' label is stranded at the upper-right edge.",
    76: "Full-page research-paper image/text is too small to read at presentation scale; inspect intended source treatment.",
    77: "A small 'Review' label is stranded at the upper-right edge.",
    78: "A small 'Review' label is stranded at the upper-right edge.",
    79: "A small 'Review' label is stranded at the upper-right edge.",
    89: "Performance chart labels and chart elements overlap or appear distorted in the static conversion.",
    93: "Multiple shared-memory snapshots and captions overlap; source build states are not expanded.",
    94: "Shared-memory images and captions overlap; source build states are not expanded.",
    95: "Balloon photographs, captions, and highlight frames overlap; inspect and expand source builds.",
    97: "Performance-analysis content is largely obscured by vertical yellow blocks; likely an incomplete static build state.",
    101: "Slide is nearly blank except for vertical yellow shapes; inspect the source build sequence.",
    102: "Slide is nearly blank except for vertical yellow shapes; inspect the source build sequence.",
    103: "Slide is nearly blank except for vertical yellow shapes; inspect the source build sequence.",
    104: "Slide is nearly blank except for vertical yellow shapes; inspect the source build sequence.",
    105: "Slide is nearly blank except for vertical yellow shapes; inspect the source build sequence.",
    109: "Large blank yellow blocks obscure most of the content; inspect the source build sequence.",
    111: "Example-execution illustration has multiple overlapping state diagrams and labels; expand the original build order.",
}


def main() -> int:
    with MAP.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    fields = [
        "api_revision", "render_pdf_sha256", "render_dpi", "output_slide",
        "row_type", "source_filename", "source_keynote_slide_order",
        "review_status", "visible_finding",
    ]
    with OUTPUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            page = int(row["output_slide"])
            if row["row_type"] == "source_deck_divider":
                status = "SCREENED: divider text and position confirmed by Slides API; detailed acceptance review pending"
            elif page in FINDINGS:
                status = "DEFECT: visible at 80 dpi contact-sheet screen; repair before acceptance"
            else:
                status = "SCREENED: no obvious defect at 80 dpi contact-sheet scale; detailed acceptance review pending"
            writer.writerow({
                "api_revision": API_REVISION,
                "render_pdf_sha256": PDF_SHA256,
                "render_dpi": "80",
                "output_slide": page,
                "row_type": row["row_type"],
                "source_filename": row["source_filename"],
                "source_keynote_slide_order": row["source_keynote_slide_order"],
                "review_status": status,
                "visible_finding": FINDINGS.get(page, ""),
            })
    print(f"Recorded all {len(rows)} slides; {len(FINDINGS)} visible WIP findings in {OUTPUT}.")
    print("Coverage: 6 contact sheets, all 119 pages screened; individual source comparison and acceptance review remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
