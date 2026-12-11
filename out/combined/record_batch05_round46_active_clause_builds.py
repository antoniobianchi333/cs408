#!/usr/bin/env python3
"""Record the Batch 5 source/build expansion around Active Clause pages 11–13."""
from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "out/combined/final-batches"
SOURCE_MAP = FINAL / "batch-05-wip-source-map.csv"
REVIEW = FINAL / "batch-05-round46-active-clause-build-review.csv"
SEQUENCE_REVIEW = FINAL / "batch-05-round44-active-clauses-page-review.csv"
REVISION = "y2_uC-K_g0EW_A"
PDF_BYTES = 4_081_894
PDF_SHA256 = "974c711894937d8fafafc3a0182d484a5f5c5c6bbef1c74952b3c8450620824e"

with SOURCE_MAP.open(encoding="utf-8-sig", newline="") as stream:
    original = list(csv.DictReader(stream))
if len(original) == 249:
    # Make the recorder safely repeatable after it has written the expanded map.
    added_ids = {"b5p78s1", "b5p79s1", "b5p79s2", "b5p80s1"}
    original = [row for row in original if row["native_slide_id"] not in added_ids]
assert len(original) == 245
assert {row["native_slide_id"] for row in original}.isdisjoint({"b5p78s1", "b5p79s1", "b5p79s2", "b5p80s1"})

by_id = {row["native_slide_id"]: row for row in original}
assert {key for key in ("p77", "p78", "p79", "p80", "p81") if key not in by_id} == set()

status = (
    f"WIP; current live Slides API revision {REVISION}; 249 ordered slides; fresh connected-API PDF: "
    f"249 pages, {PDF_BYTES:,} bytes, SHA256 {PDF_SHA256}. Round 46 resolves the Active Clause Coverage "
    "source orders 12–14: outputs 86–87 are the two states for the page 11 truth-table appearance; "
    "outputs 88–90 are the three states for page 12 (before the table, table before the automatic "
    "definition banner, final banner); outputs 91–92 are page 13 before and after its callout pop. "
    "Output 93 / page 14 is static with no decoded build. Focused API renders for outputs 86–93 were "
    "visually reviewed, and the page 12 final frame matches the previously reviewed final render. "
    "Fresh native readback confirms 249 ordered IDs and one explicit 9 pt notes run on each slide. "
    "The remaining source/build review queue is 67 positions: Logic Coverage outputs 2–66 (65 source "
    "pages), plus Active Logic Coverage outputs 78–79 (source orders 5–6). Orders 5 and 6 have "
    "11 and 7 ordered reveal chunks; the two source pages likely need 18 added cumulative states. "
    "These counts distinguish review targets from confirmed defects. Complete the remaining source/build "
    "reconciliation, full-deck visual and independent second pass, and package/order audits before acceptance."
)

def clone_row(base_id: str, native_id: str, build_state: str) -> dict[str, str]:
    row = dict(by_id[base_id])
    row["native_slide_id"] = native_id
    row["build_state"] = build_state
    return row


add_after = {
    "p77": [clone_row("p78", "b5p78s1", "Build state 1/2: page 11 baseline before the All-at-Once truth-table appearance (source Keynote order 12)")],
    "p78": [
        clone_row("p79", "b5p79s1", "Build state 1/3: page 12 baseline before the truth table and formal-definition banner (source Keynote order 13)"),
        clone_row("p79", "b5p79s2", "Build state 2/3: page 12 truth table visible before the automatic formal-definition banner pop (source Keynote order 13)"),
    ],
    "p79": [clone_row("p80", "b5p80s1", "Build state 1/2: page 13 before the All-at-Once under-what callout pop (source Keynote order 14)")],
}
overrides = {
    "p77": "static page; source Keynote order 11 has zero decoded build events and chunks; Round 44 source review passed",
    "p78": "Final state 2/2: page 11 complete truth table after its All-at-Once apple:appear event (source Keynote order 12)",
    "p79": "Final state 3/3: page 12 truth table and formal-definition banner after apple:appear then automatic apple:bc-pop (source Keynote order 13)",
    "p80": "Final state 2/2: page 13 complete under-what callout after its All-at-Once apple:bc-pop (source Keynote order 14)",
    "p81": "static page; source Keynote order 15 has zero decoded build events and chunks",
    "p70": "static source page 3; source Keynote order 3 has zero decoded build chunks or transition; exact-source render comparison PASS",
    "p71": "static final source page 4; source Keynote order 4 has one All-at-Once dissolve, with no intermediate reveal state; transition omitted",
    "p72": "final source page 5; source Keynote order 5 has 10 By Row table chunks followed by one All-at-Once callout pop; 11 cumulative states remain to be represented before this final state",
    "p73": "final source page 6; source Keynote order 6 has 7 By Paragraph chunks; 7 cumulative states remain to be represented before this final state",
    "p74": "static source page 7; source Keynote order 8 is skipped in the source audit and has no decoded builds; exact-source render comparison PASS",
    "p75": "static source page 8; source Keynote order 9 has only a transition, omitted per project rule; exact-source render comparison PASS",
    "p89": "Static source page 22; zero decoded build chunks or transition; exact-source render comparison PASS; Keynote order 23",
    "p90": "Static source page 23; zero decoded build chunks or transition; exact-source render comparison PASS; Keynote order 24",
}

rows: list[dict[str, str]] = []
for old in original:
    native_id = old["native_slide_id"]
    if native_id in overrides:
        old["build_state"] = overrides[native_id]
    rows.append(old)
    rows.extend(add_after.get(native_id, []))

assert len(rows) == 249
for index, row in enumerate(rows, start=1):
    row["wip_output_slide"] = str(index)
    row["api_revision"] = REVISION
    row["notes_font_pt"] = "9"
    row["wip_status"] = status

with SOURCE_MAP.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(original[0]))
    writer.writeheader()
    writer.writerows(rows)

visuals = {
    86: ("b5p78s1", 11, 12, "1/2", 16, "PASS; title, basic idea, example, and prompts visible; animated table absent"),
    87: ("p78", 11, 12, "2/2", 107, "PASS; complete editable table visible; matches source page 11 final frame"),
    88: ("b5p79s1", 12, 13, "1/3", 16, "PASS; page 12 text baseline visible with both table and formal-definition banner absent"),
    89: ("b5p79s2", 12, 13, "2/3", 107, "PASS; complete editable table visible; formal-definition banner absent"),
    90: ("p79", 12, 13, "3/3", 118, "PASS; final table-plus-banner frame matches the source PDF page 12 and prior final render"),
    91: ("b5p80s1", 13, 14, "1/2", 115, "PASS; Your Turn page and table visible before the under-what callout"),
    92: ("p80", 13, 14, "2/2", 120, "PASS; final editable callout visible in source position and style"),
    93: ("p81", 14, 15, "static", 9, "PASS; source Keynote order 15 has no decoded build; final static page visible"),
}
with REVIEW.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow([
        "round", "output_slide", "native_slide_id", "source_filename", "source_pdf_page",
        "source_keynote_order", "build_state", "api_revision", "page_element_count",
        "notes_run_count", "notes_font_pt", "api_render", "visual_result", "review_notes",
    ])
    for output, (native_id, page, order, state, elements, result) in visuals.items():
        writer.writerow([
            46, output, native_id, "09-408st-active-logic-coverage.pdf", page, order, state,
            REVISION, elements, 1, 9,
            f"out/.build/wip-batch-05/round46-page11-13-render/page-{output:03}.png",
            result,
            "Focused page rendered at 120 dpi from the fresh 249-page Drive API PDF and inspected individually. "
            "Native order, element count, and one explicit 9 pt speaker-notes run were read back through the Slides API.",
        ])

with SEQUENCE_REVIEW.open(encoding="utf-8", newline="") as stream:
    review_rows = list(csv.DictReader(stream))
headers = list(review_rows[0])
states = {
    10: ("82–84", "PASS; three cumulative source states expanded and reviewed", "Existing Round 13 evidence covers the basic idea, example formula, and truth table."),
    11: ("85", "PASS; static source frame, no decoded builds", "Source Keynote order 11 has zero build events/chunks; output 85 is the static page 10 composition."),
    12: ("86–87", "PASS; two states now represented", "The All-at-Once apple:appear targets Table 1H. Output 86 hides the editable table; output 87 shows the complete table and matches the source final frame."),
    13: ("88–90", "PASS; three cumulative states now represented", "The table apple:appear precedes the automatic formal-definition apple:bc-pop. Output 88 has neither object, output 89 has the table without the banner, and output 90 has both; the final frame matches source."),
    14: ("91–92", "PASS; two states now represented", "The All-at-Once apple:bc-pop targets the under-what callout. Output 91 omits its editable panel, border, and three text lines; output 92 shows the final callout."),
    15: ("93", "PASS; static source frame, no decoded builds", "Source Keynote order 15 has zero build events/chunks; output 93 is the static page 14 composition."),
}
with SEQUENCE_REVIEW.open("w", encoding="utf-8", newline="") as stream:
    writer = csv.DictWriter(stream, fieldnames=headers)
    writer.writeheader()
    for row in review_rows:
        order = int(row["source_keynote_order"])
        if order in states:
            positions, disposition, evidence = states[order]
            row["current_output_positions"] = positions
            row["disposition"] = disposition
            row["evidence_and_open_question"] = evidence + " See the Round 46 focused build review."
        writer.writerow(row)

print(f"Wrote {len(rows)} mapped slide states and {len(visuals)} focused review rows at {REVISION}.")
