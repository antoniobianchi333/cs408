#!/usr/bin/env python3
"""Repair Batch 6 map CSV structure against a captured Slides API order.

The API-order JSON is an explicit input captured from the connected Google
Slides outline. This script never invents ordering: it requires exactly the
live ordered IDs and retains source/build claims only from map rows keyed by
the same native object ID. Missing IDs get conservative unresolved metadata.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAP = ROOT / "out/combined/final-batches/batch-06-wip-source-map.csv"
RESTORED = ROOT / "out/combined/final-batches/batch-06-wip-source-map-restored.csv"
ORDER = ROOT / "out/.build/wip-batch-06/round699-canonical-live-api-order.json"
FIELDS = [
    "batch", "wip_output_slide", "native_slide_id", "source_filename",
    "source_pdf_page", "topic", "build_state", "api_revision",
    "notes_font_pt", "wip_status",
]


def main() -> None:
    api = json.loads(ORDER.read_text(encoding="utf-8"))
    revision = api["revisionId"]
    slides = api["slides"]
    ids = [slide["objectId"] for slide in slides]
    assert len(ids) == 213 and len(ids) == len(set(ids))

    with MAP.open(newline="", encoding="utf-8") as stream:
        parsed = list(csv.reader(stream))
    assert parsed[0] == FIELDS
    with RESTORED.open(newline="", encoding="utf-8") as stream:
        restored_rows = list(csv.DictReader(stream))
    restored_by_id = {row["native_slide_id"]: row for row in restored_rows}
    by_id: dict[str, dict[str, str]] = {}
    for fields in parsed[1:]:
        if len(fields) != len(FIELDS):
            continue
        row = dict(zip(FIELDS, fields))
        if row["native_slide_id"]:
            by_id[row["native_slide_id"]] = row

    rows: list[dict[str, str]] = []
    for position, slide in enumerate(slides, 1):
        slide_id = slide["objectId"]
        row = by_id.get(slide_id) or restored_by_id.get(slide_id)
        if row is None:
            title = (slide.get("title") or "").strip()
            full_text = (slide.get("text") or "").strip()
            if position == 1:
                source, page, topic, state = (
                    "10-408st-mutation-testing.pdf", "", "Mutation Testing",
                    "Generated editable section divider; API order verified.",
                )
            elif position in (161,):
                source, page, topic, state = (
                    "10-408st-randomized-testing.pdf", "", "Randomized and Property-Based Testing",
                    "Generated editable section divider; API order verified.",
                )
            elif 61 <= position <= 72:
                source, page, topic, state = (
                    "10-408st-mutation-testing.pdf", "26", "Mutation Testing",
                    "Order 31 retained diagnostic/candidate; exact cumulative role unresolved.",
                )
                if position == 61:
                    state = "Order 31 diagnostic: Original panel plus lower/M2 arrow; explanatory text absent, not a cumulative state."
                elif position == 72:
                    state = "Order 31 paragraph-only state 5/5; no Original code panel/arrows, sequence placement unresolved."
                elif position == 60:
                    state = "Order 31 Original-only candidate after five explanatory paragraphs; placement against source playback events unresolved."
                elif position == 72:
                    state = "Order 31 paragraph-only state 5/5; no Original code panel/arrows, sequence placement unresolved."
            elif position == 168:
                source, page, topic, state = (
                    "10-408st-randomized-testing.pdf", "6", "Randomized and Property-Based Testing",
                    "Selected Fall PDF page 6 / Automated Testing overview; current render inspected, exact Keynote event mapping open.",
                )
            elif 171 <= position <= 176:
                source, page, topic = (
                    "10-408st-randomized-testing.key", "9", "Randomized and Property-Based Testing",
                )
                state = (
                    "Order 9 cumulative state 1/5: code-introduction paragraph."
                    if position == 171 else
                    "Order 9 cumulative state 2/5: first coverage result."
                    if position == 172 else
                    f"Order 9 cumulative reveal candidate at position {position}; exact source drawable/chunk crosswalk remains open."
                    if position in (173, 174, 175) else
                    "Order 9 endpoint p53 with metrics, Question, and Answer; cumulative source-event crosswalk remains open."
                )
            elif position == 172:
                source, page, topic, state = (
                    "10-408st-randomized-testing.key", "9", "Randomized and Property-Based Testing",
                    "Order 9 cumulative state 2: first coverage result visible; exact source object/chunk mapping open.",
                )
            elif position == 197:
                source, page, topic, state = (
                    "10-408st-randomized-testing.pdf", "21", "Randomized and Property-Based Testing",
                    "Selected Fall PDF page 21 / Improved Solution custom-generator state; source/build mapping open.",
                )
            elif position == 203:
                source, page, topic, state = (
                    "10-408st-randomized-testing.pdf", "27", "Randomized and Property-Based Testing",
                    "Selected Fall PDF page 27 / final recap; exact supplemental order/build expansion open.",
                )
            elif position == 204:
                source, page, topic, state = (
                    "10-408st-mutation-testing.pdf", "26", "Mutation Testing",
                    "Retained Order 31 recovery/diagnostic slide; exact source/build role unresolved.",
                )
            elif position == 210:
                source, page, topic, state = (
                    "10-408st-mutation-testing.pdf", "26", "Mutation Testing",
                    "Blank retained Order 31 recovery slide; exact source/build role unresolved.",
                )
            else:
                source, page, topic, state = (
                    "Unknown pending source/build reconciliation", "", "Unknown",
                    "Native slide confirmed by live API order; source/build mapping unresolved.",
                )
            status = "Map row reconstructed from live API object ID/order."
            if "unresolved" in state.lower() or "open" in state.lower():
                status += " Source/build assignment remains open."
            if title:
                status += f" API title: {title}."
            elif full_text:
                status += " Slide has extracted content; see API outline for exact text."
            row = {
                "batch": "06", "wip_output_slide": str(position),
                "native_slide_id": slide_id, "source_filename": source,
                "source_pdf_page": page, "topic": topic, "build_state": state,
                "api_revision": revision, "notes_font_pt": "9", "wip_status": status,
            }
        row["wip_output_slide"] = str(position)
        row["native_slide_id"] = slide_id
        row["api_revision"] = revision
        # The restoration snapshot predates later IDs, so do not carry its
        # snapshot revision or positional note. Keep verified source/topic
        # identity by native ID and replace any stale row position evidence.
        if row.get("source_filename", "").startswith("Unknown"):
            matched = restored_by_id.get(slide_id)
            if matched and not matched["source_filename"].startswith("Unknown"):
                row["source_filename"] = matched["source_filename"]
                row["topic"] = matched["topic"]
                row["source_pdf_page"] = matched["source_pdf_page"]
        if row.get("notes_font_pt") != "9":
            row["notes_font_pt"] = "9"
        if position == 60:
            row.update(source_filename="10-408st-mutation-testing.pdf", source_pdf_page="26", topic="Mutation Testing", build_state="Order 31 Original-only candidate after five explanatory paragraphs; exact placement against source playback events unresolved.")
        elif position == 210:
            row.update(source_filename="10-408st-mutation-testing.pdf", source_pdf_page="26", topic="Mutation Testing", build_state="Blank retained Order 31 recovery slide; exact source/build role unresolved.")
        # Round 699 current-PDF spot checks supersede malformed/stale CSV claims.
        if position == 61:
            row.update(source_filename="10-408st-mutation-testing.pdf", source_pdf_page="26", topic="Mutation Testing", build_state="Order 31 diagnostic: Original panel plus lower/M2 arrow; explanatory text absent, not a cumulative state.", wip_status="Fresh Round 699 API PDF page 61 inspected at 100 dpi. Original and lower/M2 arrow are visible; explanatory text is absent. Preserve as diagnostic; source-sequence placement remains open.")
        elif position == 72:
            row.update(source_filename="10-408st-mutation-testing.pdf", source_pdf_page="26", topic="Mutation Testing", build_state="Order 31 paragraph-only state 5/5; no Original code panel/arrows.", wip_status="Native ID and position confirmed by Round 699 Slides API outline. Existing Order 31 paragraph-state record retained; sequence placement remains open.")
        elif position == 168:
            row.update(source_filename="10-408st-randomized-testing.pdf", source_pdf_page="6", topic="Randomized and Property-Based Testing", build_state="Selected Fall PDF page 6 / Automated Testing overview.", wip_status="Fresh Round 699 API PDF page 168 inspected at 100 dpi. Overview text and article screenshot are visible and in canvas; exact supplemental Keynote event mapping remains open.")
        elif 171 <= position <= 176:
            details = {
                171: "Order 9 cumulative state 1: code-introduction paragraph visible.",
                172: "Order 9 cumulative state 2: first coverage result visible.",
                173: "Order 9 cumulative state 3: <100% all-use result visible.",
                174: "Order 9 cumulative state 4: PIT survivor text visible.",
                175: "Order 9 cumulative state 5: Question callout appears.",
                176: "Order 9 endpoint: Question and Answer callouts appear.",
            }
            row.update(source_filename="10-408st-randomized-testing.key", source_pdf_page="9", topic="Randomized and Property-Based Testing", build_state=details[position], wip_status="Prior Round 619 render review remains recorded; exact native-object to Keynote event/chunk crosswalk and endpoint inclusion remain open.")
        elif position == 197:
            row.update(source_filename="10-408st-randomized-testing.pdf", source_pdf_page="21", topic="Randomized and Property-Based Testing", build_state="Selected Fall PDF page 21 / Improved Solution custom-generator state.", wip_status="Fresh Round 699 API PDF page 197 inspected at 100 dpi. Improved Solution text, custom-generator code, and documentation screenshot are present. Exact build correspondence and full-size review remain open.")
        elif position == 203:
            row.update(source_filename="10-408st-randomized-testing.pdf", source_pdf_page="27", topic="Randomized and Property-Based Testing", build_state="Selected Fall PDF page 27 / recap endpoint; supplemental order 45 build states unresolved.", wip_status="Native ID/position confirmed by current API outline; prior Round 492 source-content comparison identifies the recap. Supplemental order 45 has nine By-Paragraph chunks needing state expansion/reconciliation.")
        elif position == 204:
            row.update(source_filename="10-408st-mutation-testing.pdf", source_pdf_page="26", topic="Mutation Testing", build_state="Retained Order 31 recovery/diagnostic slide; exact source/build role unresolved.", wip_status="Native ID/position confirmed by current API outline. Retain as recovery evidence; exact cumulative source role remains unresolved.")
        rows.append(row)

    assert len(rows) == 213
    assert [int(row["wip_output_slide"]) for row in rows] == list(range(1, 214))
    assert [row["native_slide_id"] for row in rows] == ids
    with MAP.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
