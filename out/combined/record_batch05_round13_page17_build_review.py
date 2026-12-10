#!/usr/bin/env python3
"""Record Batch 5 Round 13 page-17 build and full-deck evidence."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round62-page17"
FINAL = ROOT / "out/combined/final-batches"
REVISION = "u60giBn-mCcffQ"
PDF_PAGES = 140
PDF_SHA256 = "677ace8d628f618660e48a0f2f4c5802d8be4c9f8a5f177bde2704b80ccbe787"
PDF_BYTES = 3292894
OLD_LEDGER = FINAL / "batch-05-round12-output001-137-full-batch-review.csv"
OLD_MAP = FINAL / "batch-05-wip-source-map.csv"


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, header: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def note_data(slide: dict) -> tuple[str, list[float], int]:
    notes_page = slide.get("slideProperties", {}).get("notesPage", {})
    note_id = notes_page.get("notesProperties", {}).get("speakerNotesObjectId", "")
    note_shape = next(
        (element.get("shape", {}) for element in notes_page.get("pageElements", [])
         if element.get("objectId") == note_id),
        {},
    )
    runs = [element["textRun"] for element in note_shape.get("text", {}).get("textElements", [])
            if "textRun" in element]
    sizes = [float(run.get("style", {}).get("fontSize", {}).get("magnitude", -1)) for run in runs]
    return note_id, sizes, len(runs)


raw = json.loads((ROUND / "raw-output.json").read_text(encoding="utf-8"))
presentation = raw["structuredContent"]
slides = presentation["slides"]
assert presentation["revisionId"] == REVISION
assert len(slides) == PDF_PAGES

design = json.loads((ROUND / "design-system.json").read_text(encoding="utf-8"))
assert [slide["objectId"] for slide in slides] == [slide["slideId"] for slide in design["slides"]]
assert [slide["objectId"] for slide in slides[104:108]] == ["b5p84s1", "b5p84s2", "b5p84s3", "p84"]

notes_header = ["output_slide", "native_slide_id", "api_revision", "page_element_count",
                "speaker_notes_object_id", "speaker_notes_text_run_count",
                "speaker_notes_font_sizes_pt", "order_check", "notes_check"]
notes_rows = []
for position, slide in enumerate(slides, start=1):
    note_id, sizes, run_count = note_data(slide)
    notes_rows.append({
        "output_slide": str(position),
        "native_slide_id": slide["objectId"],
        "api_revision": REVISION,
        "page_element_count": str(len(slide.get("pageElements", []))),
        "speaker_notes_object_id": note_id,
        "speaker_notes_text_run_count": str(run_count),
        "speaker_notes_font_sizes_pt": ";".join(str(size).rstrip("0").rstrip(".") for size in sizes),
        "order_check": "PASS",
        "notes_check": "PASS" if run_count == 1 and sizes == [9.0] else "REVIEW",
    })
assert all(row["notes_check"] == "PASS" for row in notes_rows)
write_csv(FINAL / "batch-05-round13-native-order-notes-audit.csv", notes_header, notes_rows)

# Confirm each paragraph state against native page-element visibility.
expected = [
    ("b5p84s1", "1/4 introductory statement only", False, False, False),
    ("b5p84s2", "2/4 adds criterion A", True, False, False),
    ("b5p84s3", "3/4 adds criterion B", True, True, False),
    ("p84", "4/4 adds criterion C; complete source state", True, True, True),
]
state_header = ["output_slide", "native_slide_id", "source_pdf_page", "keynote_order",
                "build_state", "page_element_count", "criterion_a_present",
                "criterion_b_present", "criterion_c_present", "native_readback", "visual_review"]
state_rows = []
for offset, (slide_id, label, has_a, has_b, has_c) in enumerate(expected, start=105):
    slide = slides[offset - 1]
    assert slide["objectId"] == slide_id
    element_ids = {e["objectId"].rsplit("_", 1)[-1] for e in slide.get("pageElements", [])}
    actual = (
        "i4955" in element_ids and "i4956" in element_ids,
        all(f"i{i}" in element_ids for i in (4957, 4958, 4959)),
        all(f"i{i}" in element_ids for i in (4960, 4961, 4962)),
    )
    assert actual == (has_a, has_b, has_c)
    state_rows.append({
        "output_slide": str(offset),
        "native_slide_id": slide_id,
        "source_pdf_page": "17",
        "keynote_order": "18",
        "build_state": label,
        "page_element_count": str(len(slide.get("pageElements", []))),
        "criterion_a_present": str(actual[0]).upper(),
        "criterion_b_present": str(actual[1]).upper(),
        "criterion_c_present": str(actual[2]).upper(),
        "native_readback": "PASS; ordered API readback and expected page elements confirmed",
        "visual_review": "PASS; full-size 120 dpi review against source page 17; no added clipping or overlap",
    })
write_csv(FINAL / "batch-05-round13-page17-build-state-review.csv", state_header, state_rows)

# Compare all pre-existing native IDs to the prior complete API render.
delta_header, delta_rows = read_csv(ROUND / "render-delta-by-native-slide-id.csv")
assert len(delta_rows) == 140
assert sum(row["render_comparison"] == "IDENTICAL PNG" for row in delta_rows) == 137
assert sum(row["render_comparison"] == "NEW NATIVE SLIDE" for row in delta_rows) == 3
assert sum(row["render_comparison"] == "PIXEL DIFFERENT" for row in delta_rows) == 0

pdf_path = ROUND / "api-render/presentation.pdf"
assert pdf_path.stat().st_size == PDF_BYTES
assert hashlib.sha256(pdf_path.read_bytes()).hexdigest() == PDF_SHA256

# Carry Round 12's source/build review forward by native ID, shifting the
# affected later positions. Only the new paragraph reveals and p84 are fresh.
ledger_header, old_ledger = read_csv(OLD_LEDGER)
assert len(old_ledger) == 137
ledger_rows: list[dict[str, str]] = []
new_positions = {"b5p84s1": 105, "b5p84s2": 106, "b5p84s3": 107}
for old in old_ledger:
    old_position = int(old["output_slide"])
    if old["native_slide_id"] == "p84":
        continue
    row = dict(old)
    row["round"] = "13"
    row["output_slide"] = str(old_position if old_position < 105 else old_position + 3)
    row["api_revision"] = REVISION
    row["pdf_pages"] = str(PDF_PAGES)
    row["pdf_bytes"] = str(PDF_BYTES)
    row["pdf_sha256"] = PDF_SHA256
    row["render_directory"] = "out/.build/wip-batch-05/round62-page17/api-render"
    current_position = int(row["output_slide"])
    row["review_method"] = "Round62 120 dpi full-deck contact-sheet scan; PNG-byte comparison by native slide ID versus Round61"
    row["comparison"] = (
        f"Current output {current_position} is byte-identical to the Round61 render for native slide "
        f"{row['native_slide_id']}; earlier source/build comparison remains applicable."
    )
    row["result"] = "PASS; IDENTICAL REVIEWED RENDER"
    row["review_notes"] = (
        "Round62 all-deck contact sheets were visually scanned. The render is byte-identical to Round61 by native slide ID; "
        "this carries forward first-pass source/build evidence, not the independent full-batch second pass."
    )
    ledger_rows.append(row)

new_review = {
    "round": "13",
    "output_slide": "",
    "native_slide_id": "",
    "source_filename": "09-408st-active-logic-coverage.pdf",
    "source_pdf_page": "17",
    "build_state": "",
    "review_method": "Individual 120 dpi full-size Slides API render and Round62 all-deck contact-sheet scan",
    "comparison": "",
    "result": "PASS; FIRST-PASS BUILD-STATE REVIEW",
    "review_notes": "",
    "api_revision": REVISION,
    "pdf_pages": str(PDF_PAGES),
    "pdf_bytes": str(PDF_BYTES),
    "pdf_sha256": PDF_SHA256,
    "render_directory": "out/.build/wip-batch-05/round62-page17/api-render",
}
for state in state_rows[:-1]:
    row = dict(new_review)
    row["output_slide"] = state["output_slide"]
    row["native_slide_id"] = state["native_slide_id"]
    row["build_state"] = f"Build state {state['build_state']}; decoded Keynote order 18 By Paragraph chunk sequence"
    if state["native_slide_id"] == "p84":
        row["comparison"] = (
            "The complete source criterion list matches exact Fall source PDF page 17 in wording, order, color emphasis, "
            "and layout. Full-size inspection found no added clipping or overlap; minor rasterization/font metrics differ."
        )
        row["review_notes"] = (
            "Criterion C completes the source's four-chunk sequence. Title, intro, criteria A–C, color emphasis, and line wraps "
            "are present and legible. The full source slide was compared at 120 dpi; no added clipping or overlap. "
            "Independent second-pass and batch acceptance remain open."
        )
    else:
        row["comparison"] = (
            "Expected cumulative paragraph visibility matches decoded Keynote order 18 and exact Fall page 17; "
            "the title and intro remain visible."
        )
        row["review_notes"] = (
            f"{state['build_state']}. Full-size render is legible and keeps the source title/intro; no added clipping or overlap. "
            "Independent second-pass and batch acceptance remain open."
        )
    ledger_rows.append(row)

# Restore the complete p84 record as a current final-state review row.
p84_state = state_rows[-1]
p84_row = dict(new_review)
p84_row.update({
    "output_slide": "108",
    "native_slide_id": "p84",
    "build_state": "Build state 4/4: complete source state after Criterion C; source Keynote order 18",
    "comparison": (
        "The complete source criterion list matches exact Fall source PDF page 17 in wording, order, color emphasis, "
        "and layout. Full-size inspection found no added clipping or overlap; minor rasterization/font metrics differ."
    ),
    "review_notes": (
        "Criterion C completes the source's four-chunk sequence. Title, intro, criteria A–C, color emphasis, and line wraps "
        "are present and legible. Full-size API render reviewed against source page 17. Independent second-pass and acceptance remain open."
    ),
})
ledger_rows.append(p84_row)
ledger_rows.sort(key=lambda row: int(row["output_slide"]))
assert [int(row["output_slide"]) for row in ledger_rows] == list(range(1, 141))
write_csv(FINAL / "batch-05-round13-output001-140-full-batch-review.csv", ledger_header, ledger_rows)

# Build the current, 140-position source map from Round 12 without mutating it.
map_header, old_map = read_csv(OLD_MAP)
assert len(old_map) == 137
round12_map_snapshot = FINAL / "batch-05-round12-wip-source-map.csv"
if not round12_map_snapshot.exists():
    write_csv(round12_map_snapshot, map_header, old_map)
map_rows: list[dict[str, str]] = []
for old in old_map:
    row = dict(old)
    old_position = int(old["wip_output_slide"])
    if old["native_slide_id"] == "p84":
        row["wip_output_slide"] = "108"
        row["build_state"] = "Build state 4/4: complete source state after Criterion C; source Keynote order 18"
    elif old_position >= 105:
        row["wip_output_slide"] = str(old_position + 3)
    row["api_revision"] = REVISION
    row["wip_status"] = (
        "WIP; Round13 API export has 140 ordered slides; all 137 prior native slide renders are byte-identical to Round61; "
        "source/build reconciliation, independent second pass, and acceptance gates remain open"
    )
    map_rows.append(row)

clone_specs = [
    (105, "b5p84s1", "Build state 1/4: introductory statement only; source Keynote order 18"),
    (106, "b5p84s2", "Build state 2/4: adds criterion A; source Keynote order 18"),
    (107, "b5p84s3", "Build state 3/4: adds criterion B; source Keynote order 18"),
]
base = next(row for row in old_map if row["native_slide_id"] == "p84")
for position, slide_id, label in clone_specs:
    row = dict(base)
    row["wip_output_slide"] = str(position)
    row["native_slide_id"] = slide_id
    row["build_state"] = label
    row["api_revision"] = REVISION
    row["wip_status"] = (
        "WIP; Round13 cumulative state individually inspected at 120 dpi against exact source PDF page 17 and decoded Keynote order 18; "
        "no added clipping or overlap; independent second pass and acceptance gates remain open"
    )
    map_rows.append(row)
map_rows.sort(key=lambda row: int(row["wip_output_slide"]))
assert len(map_rows) == 140
assert [int(row["wip_output_slide"]) for row in map_rows] == list(range(1, 141))
write_csv(FINAL / "batch-05-round13-wip-source-map.csv", map_header, map_rows)
write_csv(OLD_MAP, map_header, map_rows)

print(json.dumps({
    "revision": REVISION,
    "slides": len(slides),
    "notes_9pt_pass": sum(row["notes_check"] == "PASS" for row in notes_rows),
    "same_id_render_identical": 137,
    "new_slide_ids": 3,
    "page17_states": 4,
    "pdf_bytes": PDF_BYTES,
    "pdf_sha256": PDF_SHA256,
    "outputs": [
        "batch-05-round13-page17-build-state-review.csv",
        "batch-05-round13-native-order-notes-audit.csv",
        "batch-05-round13-output001-140-full-batch-review.csv",
        "batch-05-round13-wip-source-map.csv",
    ],
}, indent=2))
