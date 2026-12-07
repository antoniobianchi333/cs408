#!/usr/bin/env python3
"""Record the first full-deck contact-sheet screen for the Batch 15 WIP."""

from __future__ import annotations

import csv
from pathlib import Path


MAP = Path("out/combined/final-batches/batch-15-static-candidate-map.csv")
OUTPUT = Path("out/combined/final-batches/batch-15-wip-visual-review.csv")
API_REVISION = "qK5wPGIWwTQS8A"
PDF_SHA256 = "23d37b54c6418ddfac480a0d25d047cb2df4107c20adc2f1401d4b8050cf719c"

FINDINGS: dict[int, str] = {
    3: "Fall static-analysis Game Plan retains outdated Project 2 and Homework 5 dates.",
    8: "The blue question panel overlays body text; inspect and expand the source build sequence.",
    9: "The blue question panel overlays body text; inspect and expand the source build sequence.",
    12: "The source slide contains overlapping prompt, code, and question layers.",
    13: "Text, a foreground callout, and an illustration overlap in the static conversion.",
    14: "Text, a foreground callout, and an illustration overlap in the static conversion.",
    17: "The slide includes duplicate overprinted text and code from an unexpanded build.",
    18: "The slide includes duplicate overprinted text and code from an unexpanded build.",
    21: "The data-flow example body, code, and analysis labels overlap.",
    22: "The data-flow example body, code, and analysis labels overlap.",
    23: "Multiple program/code states overlap; expand the decoded source build order.",
    24: "Multiple program/code states overlap; expand the decoded source build order.",
    25: "Multiple program/code states overlap; expand the decoded source build order.",
    26: "Multiple program/code states overlap; expand the decoded source build order.",
    27: "Multiple program/code states overlap; expand the decoded source build order.",
    28: "Multiple program/code states overlap; expand the decoded source build order.",
    31: "Constant-folding explanation, code, and analysis layers are overprinted.",
    32: "Constant-folding explanation, code, and analysis layers are overprinted.",
    33: "Constant-folding explanation, code, and analysis layers are overprinted.",
    37: "Constant-folding explanation, code, and analysis layers are overprinted.",
    38: "Constant-folding explanation, code, and analysis layers are overprinted.",
    41: "The constant-analysis worklist diagram overlays code and labels.",
    42: "The constant-analysis worklist diagram overlays code and labels.",
    43: "The constant-analysis worklist diagram overlays code and labels.",
    44: "The constant-analysis worklist diagram overlays code and labels.",
    45: "The constant-analysis worklist diagram overlays code and labels.",
    46: "The constant-analysis worklist diagram overlays code and labels.",
    47: "The constant-analysis worklist diagram overlays code and labels.",
    48: "The constant-analysis worklist diagram overlays code and labels.",
    49: "The constant-analysis worklist diagram overlays code and labels.",
    50: "The constant-analysis worklist diagram overlays code and labels.",
    51: "The constant-analysis worklist diagram overlays code and labels.",
    52: "The constant-analysis worklist diagram overlays code and labels.",
    53: "The constant-analysis worklist diagram overlays code and labels.",
    54: "The constant-analysis worklist diagram overlays code and labels.",
    55: "The constant-analysis worklist diagram overlays code and labels.",
    56: "The constant-analysis worklist diagram overlays code and labels.",
    57: "The constant-analysis worklist diagram overlays code and labels.",
    58: "The constant-analysis worklist diagram overlays code and labels.",
    59: "The constant-analysis worklist diagram overlays code and labels.",
    61: "The constant-folding CFG and abstract values overprint the program and labels.",
    62: "The constant-folding CFG and abstract values overprint the program and labels.",
    63: "The constant-folding CFG and abstract values overprint the program and labels.",
    64: "The constant-folding CFG and abstract values overprint the program and labels.",
    65: "The constant-folding CFG and abstract values overprint the program and labels.",
    66: "The constant-folding CFG and abstract values overprint the program and labels.",
    67: "The constant-folding CFG and abstract values overprint the program and labels.",
    68: "The constant-folding CFG and abstract values overprint the program and labels.",
    69: "The constant-folding CFG and abstract values overprint the program and labels.",
    70: "The constant-folding CFG and abstract values overprint the program and labels.",
    71: "The constant-folding CFG and abstract values overprint the program and labels.",
    72: "The constant-folding CFG and abstract values overprint the program and labels.",
    73: "The constant-folding CFG and abstract values overprint the program and labels.",
    74: "The constant-folding CFG and abstract values overprint the program and labels.",
    75: "The constant-folding CFG and abstract values overprint the program and labels.",
    76: "The constant-folding CFG and abstract values overprint the program and labels.",
    78: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    79: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    80: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    81: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    82: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    83: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    84: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    85: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    86: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    87: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    88: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    89: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    90: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    91: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    92: "The loopy-sign-analysis slide shows repeated CFG and abstract-state layers.",
    94: "This appears to be an incomplete build state with most analyzed content hidden.",
    96: "The source question panel overlaps the analysis slide; expand and inspect its build state.",
    97: "The source answer panel overlaps the underlying code and prose.",
    98: "Static Analysis Limitations text and the side image are crowded at this scale.",
    101: "The Static versus Dynamic Analysis comparison has overlapping text layers.",
    106: "The older Static Testing Tools deck retains outdated Project 2 administration.",
    107: "The older deck's tentative schedule is stale; update it from current course materials.",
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
    print("Coverage: 7 contact sheets, all 130 pages screened; individual source comparison and acceptance review remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
