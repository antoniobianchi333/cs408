#!/usr/bin/env python3
"""Record first-pass contact-sheet findings for the Batch 13 Google WIP."""

from __future__ import annotations

import csv
from pathlib import Path


MAP = Path("out/combined/final-batches/batch-13-static-candidate-map.csv")
OUTPUT = Path("out/combined/final-batches/batch-13-wip-visual-review.csv")
API_REVISION = "NgmcOuXsXCQXsQ"
PDF_SHA256 = "91a1560a1eea5443f85e5e4e9038b029274058ed6235cfc1170033a1f554803d"

# These pages show visible collisions or incomplete build content in the static
# WIP render. They remain WIP findings, not acceptance decisions.
FINDINGS = {
    2: "Cover title is partial/cropped over the photo; inspect source build states.",
    3: "Game-plan announcement text collides and duplicates.",
    4: "Message text is crowded and runs into adjacent content.",
    5: "Collage captions cross the overlapping photos; inspect source composition.",
    7: "Game-plan list has overlapping and duplicated lines.",
    9: "Thread/code reveal objects overlap; source build states are unexpanded.",
    10: "Thread/code reveal objects overlap; source build states are unexpanded.",
    11: "Thread/code/execution objects overlap; source build states are unexpanded.",
    12: "Thread/code/execution objects overlap; source build states are unexpanded.",
    13: "Multiple thread and execution states overlap.",
    14: "Photo captions overlap each other; inspect source build order.",
    15: "Definition, question, and code elements overlap.",
    16: "Thread/code states and text collide.",
    17: "Thread/code states and text collide.",
    21: "Question and answer choices are crowded; inspect overlaps at full size.",
    22: "Code and explanatory text collide near the lower half.",
    23: "Data-race and race-condition text blocks overlap.",
    26: "Diagram labels collide with the overlapping circles and connectors.",
    28: "Title, prose, and portrait collage overlap.",
    29: "Diagram and thread labels overlap the central illustration.",
    30: "Title, subtitle, and table content are crowded.",
    31: "Definition text is duplicated and overlaps.",
    32: "Definition text is duplicated and overlaps.",
    33: "Definition text is duplicated and overlaps.",
    34: "Recap list contains overlapping/duplicated lines.",
    36: "Photo title text is partial; inspect source build states.",
    37: "Game-plan list has overlapping and duplicated lines.",
    39: "Review title and body text overlap; thread diagrams are crowded.",
    40: "Review title and body text overlap; thread diagrams are crowded.",
    41: "Review title and body text overlap; thread diagrams are crowded.",
    45: "Large diagram contains misaligned labels and empty frames.",
    47: "Photo caption and source title overlap.",
    49: "Lockset example heading and numbered state overlap.",
    50: "Lockset example heading and numbered state overlap.",
    51: "Lockset example heading and numbered state overlap.",
    52: "Lockset example heading and numbered state overlap.",
    53: "False-positive/false-negative labels collide with code blocks.",
    54: "Instructions and code frames collide.",
    55: "Key-idea and core text overlap.",
    56: "Happens-before prose is duplicated and crowded.",
    57: "Happens-before text overlaps thread diagrams.",
    58: "Happens-before text overlaps thread diagrams.",
    59: "Happens-before text overlaps thread diagrams.",
    61: "Text and code panels overlap in the example.",
    62: "Question heading and two-thread example collide.",
    63: "Analysis heading and body text overlap.",
    64: "Analysis heading and body text overlap.",
    65: "Analysis heading and body text overlap.",
    67: "Automatic-detection title is obscured by logos and duplicated text.",
    68: "Automatic-detection title is obscured by logos and duplicated text.",
    69: "Interleaving slide is blank below its heading; likely an incomplete build state.",
    70: "Interleaving animation state is incomplete; elements begin to overlap.",
    71: "Interleaving animation state is incomplete; thread labels collide.",
    72: "Interleaving animation state is incomplete; thread labels collide.",
    73: "Interleaving animation state is incomplete; thread labels collide.",
    74: "Coverage formula and diagram annotations overlap.",
    75: "Recap list contains overlapping text.",
    77: "Lab title, author, and date collide; update the stale course screenshot/title details.",
    86: "Testing-framework text is compressed and stacked; inspect source build state.",
    89: "Pthread appendix text is crowded and overlaps.",
    90: "LD_PRELOAD heading/numbering is malformed and crowded.",
    91: "Demo heading overlaps explanatory text.",
    92: "Demo heading overlaps explanatory text.",
    93: "Demo heading overlaps explanatory text.",
    94: "Demo heading overlaps explanatory text.",
    97: "Bug-detector labels and code block overlap.",
    99: "Demo heading/caption overlaps terminal output.",
    100: "Demo heading/caption overlaps terminal output.",
    110: "Incorrect-output explanation text overlaps.",
    113: "Reference-implementation explanation contains overlapping paragraphs.",
    116: "Concurrency-bug summary contains overlapping text.",
    119: "Green hypothesis banner covers explanatory text.",
    122: "Diagram labels and connector lines collide.",
    123: "Green bars obscure diagram labels and output text.",
    127: "Formal-verification paragraphs overlap.",
    131: "Large green starburst obscures the verified-code diagram.",
    132: "Table slide is an incomplete build state; the table has no revealed results.",
    133: "Table slide is an incomplete build state; crash marker obscures the table.",
    134: "Table/build-state illustrations overlap the table.",
    135: "Brown banner and icons obscure table content.",
    138: "Verification diagram labels, markers, and arrows collide.",
    139: "Study-methodology copy and diagram labels are crowded.",
    142: "Resource-limit diagram labels overlap illustrations and callouts.",
    143: "Prevention text collides with the diagram.",
    144: "Prevention text collides with the diagram.",
    146: "Specification-bug text overlaps the illustration.",
    147: "Specification diagram labels collide with the examples.",
    148: "Specification text and example callouts overlap.",
    149: "Prevention diagram labels overlap.",
    151: "Verifier-bug text and callouts collide with the diagram.",
    152: "Prevention labels crowd and overlap the diagram.",
    154: "Real-world systems annotations overlap the table and logos.",
    155: "Conclusion text overlaps and the final bullet is crowded.",
}


def main() -> int:
    with MAP.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    fields = [
        "api_revision", "render_pdf_sha256", "render_dpi", "output_slide",
        "row_type", "source_filename", "source_pdf_page",
        "source_keynote_slide_order", "review_status", "visible_finding",
    ]
    with OUTPUT.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            page = int(row["output_slide"])
            if row["row_type"] == "source_deck_divider":
                status = "PASS: divider wording and planned section boundary confirmed in Slides API readback and render"
                finding = ""
            elif page in FINDINGS:
                status = "DEFECT: visible at 120 dpi contact-sheet review; repair before acceptance"
                finding = FINDINGS[page]
            else:
                status = "SCREENED: no obvious collision/crop at contact-sheet scale; detailed acceptance review pending"
                finding = ""
            writer.writerow({
                "api_revision": API_REVISION,
                "render_pdf_sha256": PDF_SHA256,
                "render_dpi": "120",
                "output_slide": page,
                "row_type": row["row_type"],
                "source_filename": row["source_filename"],
                "source_pdf_page": row["source_pdf_page"],
                "source_keynote_slide_order": row["source_keynote_slide_order"],
                "review_status": status,
                "visible_finding": finding,
            })
    print(f"Recorded {len(rows)} slide reviews and {len(FINDINGS)} visible findings in {OUTPUT}.")
    print("Coverage: 18 contact sheets, all 155 pages represented; individual full-size acceptance review remains pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
