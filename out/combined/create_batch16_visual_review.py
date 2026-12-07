#!/usr/bin/env python3
"""Record the first full-deck contact-sheet screen for the Batch 16 WIP."""

from __future__ import annotations

import csv
from pathlib import Path


MAP = Path("out/combined/final-batches/batch-16-static-candidate-map.csv")
OUTPUT = Path("out/combined/final-batches/batch-16-wip-visual-review.csv")
API_REVISION = "rTo-xEBAkQpMNA"
PDF_SHA256 = "3908d840363afc6d3ad2ad8202593b7f6479d8161a54afe2f60eff00d1a6d975"

FINDINGS: dict[int, str] = {
    3: "The final-exam announcement retains the old May 8 schedule and homework references.",
    6: "The final-preparation slide says the sample final is today and refers to current homework, so its course timing is stale.",
    13: "The coverage example contains crowded, overlapping build layers and a dense table/diagram area.",
    14: "The logical-coverage example has build content and illustrations compressed into the lower half.",
    15: "The logical-coverage example has crowded overlapping table and illustration content.",
    16: "The logical-coverage example has crowded overlapping text and illustration content.",
    19: "A blue question callout covers part of the active-clauses explanation.",
    24: "The symbolic-execution example shows overprinted code and table build states.",
    25: "The symbolic-execution example shows overprinted code and table build states.",
    28: "The XACC example has overlapping prompt, solution, and answer-table content.",
    30: "The generalized active-clause example has crowded prompt and answer-table content.",
    33: "The final teaser slide is mostly blank with a very small, hard-to-read prompt.",
    50: "The blue takeaway callout obscures part of the regression-testing prompt.",
    51: "The static-analysis recap has visibly superimposed text and image layers.",
    53: "The static-versus-dynamic analysis slide has colliding labels and body text.",
    56: "The static-sign-analysis example has overlapping code and explanation text.",
    57: "The static-sign-analysis example has code crowding the explanation and transfer-function content.",
    58: "The static-sign-analysis example shows multiple overprinted code states.",
    59: "The static-sign-analysis example shows overprinted code and analysis states.",
    60: "The static-sign-analysis example shows crowded code and control-flow diagrams.",
    61: "The static-sign-analysis example shows repeated CFG and abstract-state layers.",
    62: "The static-sign-analysis example shows repeated CFG and abstract-state layers.",
    63: "The static-sign-analysis example shows repeated CFG and abstract-state layers.",
    64: "The static-sign-analysis example shows repeated CFG and abstract-state layers.",
    65: "The static-sign-analysis example shows repeated CFG and abstract-state layers.",
    68: "A blue callout overlays the photograph and obscures text in the testing-lifecycle slide.",
    83: "The closing recap retains a 'Next Time: ??????' placeholder.",
}


def main() -> None:
    with MAP.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))

    fields = [
        "api_revision",
        "render_pdf_sha256",
        "render_dpi",
        "output_slide",
        "row_type",
        "source_filename",
        "source_keynote_slide_order",
        "review_status",
        "visible_finding",
    ]
    with OUTPUT.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            number = int(row["output_slide"])
            finding = FINDINGS.get(number, "")
            if row["row_type"] == "source_deck_divider":
                status = "SCREENED: divider text and position confirmed by Slides API; detailed acceptance review pending"
            elif finding:
                status = "DEFECT: visible at 80 dpi contact-sheet screen; repair before acceptance"
            else:
                status = "SCREENED: no obvious defect at 80 dpi contact-sheet scale; detailed acceptance review pending"
            writer.writerow(
                {
                    "api_revision": API_REVISION,
                    "render_pdf_sha256": PDF_SHA256,
                    "render_dpi": 80,
                    "output_slide": number,
                    "row_type": row["row_type"],
                    "source_filename": row["source_filename"],
                    "source_keynote_slide_order": row["source_keynote_slide_order"],
                    "review_status": status,
                    "visible_finding": finding,
                }
            )


if __name__ == "__main__":
    main()
