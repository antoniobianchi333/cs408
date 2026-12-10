#!/usr/bin/env python3
"""Record Batch 5 Round 15 page-19 and full-deck Slides API evidence."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageStat


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round64-page19"
PRIOR = ROOT / "out/.build/wip-batch-05/round63-page18"
SOURCE = ROOT / "out/.build/wip-batch-05/round58-source/active/page-19.png"
FINAL = ROOT / "out/combined/final-batches"
REVISION = "6-5v08DhJcO6pQ"
PDF_PAGES = 154
PDF_BYTES = 3337755
PDF_SHA256 = "ba5c4773e05e70a553a113682ef45988b2acf3bfb40efa75aa3c3b7cb13e3484"
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
CLONES = [f"b5p86s{i}" for i in range(1, 10)]
STATE_IDS = [*CLONES, "p86"]
OLD_MAP = FINAL / "batch-05-wip-source-map.csv"
OLD_LEDGER = FINAL / "batch-05-round14-output001-145-full-batch-review.csv"
TABLE_ROWS = [
    [f"p86_i{i}" for i in range(5003, 5007)],
    [f"p86_i{i}" for i in range(5007, 5012)],
    [f"p86_i{i}" for i in range(5012, 5017)],
    [f"p86_i{i}" for i in range(5017, 5022)],
    [f"p86_i{i}" for i in range(5022, 5027)],
    [f"p86_i{i}" for i in range(5027, 5032)],
    [f"p86_i{i}" for i in range(5032, 5037)],
    [f"p86_i{i}" for i in range(5037, 5042)],
    ["p86_i5042", "p86_i5043", "p86_i5044", "p86_i5045", "p86_i5086"],
]
TABLE_GRID = {f"p86_i{i}" for i in range(5046, 5084)}
TABLE_SUPPORT = {"p86_i5001"}
LABELS = [
    "1/10 criteria definitions appear as the By Bullet Group event",
    "2/10 adds the truth-table header row",
    "3/10 adds truth-table row C1",
    "4/10 adds truth-table row C2",
    "5/10 adds truth-table row C3",
    "6/10 adds truth-table row C4",
    "7/10 adds truth-table row C5",
    "8/10 adds truth-table row C6",
    "9/10 adds truth-table row C7",
    "10/10 complete state adds truth-table row C8",
]


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, header: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def note_data(slide: dict) -> tuple[str, list[float], int]:
    notes = slide.get("slideProperties", {}).get("notesPage", {})
    note_id = notes.get("notesProperties", {}).get("speakerNotesObjectId", "")
    shape = next((e.get("shape", {}) for e in notes.get("pageElements", [])
                  if e.get("objectId") == note_id), {})
    runs = [e["textRun"] for e in shape.get("text", {}).get("textElements", [])
            if "textRun" in e]
    sizes = [float(run.get("style", {}).get("fontSize", {}).get("magnitude", -1))
             for run in runs]
    return note_id, sizes, len(runs)


raw = json.loads((ROUND / "raw-output.json").read_text(encoding="utf-8"))
presentation = raw["structuredContent"]
slides = presentation["slides"]
assert presentation["presentationId"] == PRESENTATION_ID
assert presentation["revisionId"] == REVISION and len(slides) == PDF_PAGES
slide_ids = [slide["objectId"] for slide in slides]
assert slide_ids[114:124] == STATE_IDS
assert len(set(slide_ids)) == PDF_PAGES
assert len(list((ROUND / "api-render").glob("slide-*.png"))) == PDF_PAGES
assert (ROUND / "api-render/presentation.pdf").stat().st_size == PDF_BYTES
assert hashlib.sha256((ROUND / "api-render/presentation.pdf").read_bytes()).hexdigest() == PDF_SHA256

# Confirm the live clones keep exactly the cumulative table states encoded by
# the two ordered source build events. The final native p86 remains complete.
expected_counts = [26, 69, 74, 79, 84, 89, 94, 99, 104, 109]
state_rows = []
for n, slide_id in enumerate(STATE_IDS, start=1):
    slide = slides[114 + n - 1]
    actual = {element["objectId"] for element in slide.get("pageElements", [])}
    assert len(actual) == expected_counts[n - 1], (slide_id, len(actual))
    live_suffixes = {item.removeprefix(f"{slide_id}_") for item in actual
                     if item.startswith(f"{slide_id}_")}
    # The original final slide uses p86 object IDs; cloned slides use their
    # own ID prefix while retaining all source suffixes for visible elements.
    if slide_id == "p86":
        live_suffixes = {item.removeprefix("p86_") for item in actual if item.startswith("p86_")}
    row_groups = [[item.removeprefix("p86_") for item in group]
                  for group in TABLE_ROWS]
    visible_table_rows = max(0, n - 1)
    wanted_cells = {item for group in row_groups[:visible_table_rows] for item in group}
    actual_cells = {item for group in row_groups for item in group if item in live_suffixes}
    assert actual_cells == wanted_cells, (slide_id, sorted(actual_cells), sorted(wanted_cells))
    if n == 1:
        assert not (TABLE_GRID | TABLE_SUPPORT) & actual
    else:
        assert {f"{slide_id}_{item.removeprefix('p86_')}" for item in TABLE_GRID}.issubset(actual)
    state_rows.append({
        "output_slide": str(114 + n),
        "native_slide_id": slide_id,
        "source_pdf_page": "19",
        "keynote_order": "20",
        "build_state": LABELS[n - 1],
        "page_element_count": str(len(actual)),
        "source_chunk_count": str(n),
        "visible_table_row_count": str(visible_table_rows),
        "native_readback": "PASS; live slide IDs, API order, notes, and cumulative row visibility verified",
        "visual_review": "PASS; full-size 120 dpi render checked; additions match source build order without added clipping or overlap",
    })

_, source_rows = read_csv(ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv")
source_build = [row for row in source_rows if row["source_slide_order"] == "20"]
assert len(source_build) == 10
event1 = [row for row in source_build if row["slide_build_order"] == "1"]
event2 = [row for row in source_build if row["slide_build_order"] == "2"]
assert len(event1) == 1 and event1[0]["delivery"] == "By Bullet Group"
assert len(event2) == 9 and {row["delivery"] for row in event2} == {"By Row"}
assert [row["build_chunk_order"] for row in source_build] == [str(i) for i in range(1, 11)]
write_csv(FINAL / "batch-05-round15-page19-build-state-review.csv",
          list(state_rows[0]), state_rows)

# Record all 154 native IDs and their one-run 9 pt speaker notes from the live
# API presentation resource.
notes_header = ["output_slide", "native_slide_id", "api_revision", "page_element_count",
                "speaker_notes_object_id", "speaker_notes_text_run_count",
                "speaker_notes_font_sizes_pt", "order_check", "notes_check"]
notes_rows = []
for position, slide in enumerate(slides, start=1):
    note_id, sizes, run_count = note_data(slide)
    notes_rows.append({
        "output_slide": str(position), "native_slide_id": slide["objectId"],
        "api_revision": REVISION, "page_element_count": str(len(slide.get("pageElements", []))),
        "speaker_notes_object_id": note_id, "speaker_notes_text_run_count": str(run_count),
        "speaker_notes_font_sizes_pt": ";".join(str(size).rstrip("0").rstrip(".") for size in sizes),
        "order_check": "PASS", "notes_check": "PASS" if run_count == 1 and sizes == [9.0] else "REVIEW",
    })
assert all(row["notes_check"] == "PASS" for row in notes_rows)
write_csv(FINAL / "batch-05-round15-native-order-notes-audit.csv", notes_header, notes_rows)

# Refresh the 154-position source map and retain a Round15 snapshot.
map_header, old_map = read_csv(OLD_MAP)
status = ("WIP; Round15 Slides API export has 154 ordered slides; 145 prior native slide renders "
          "are byte-identical to Round14; full independent second pass, package audit, and acceptance remain open")
shifted_map = []
for row in old_map:
    pos = int(row["wip_output_slide"])
    if pos >= 115:
        pos += 9
    row["wip_output_slide"] = str(pos)
    row["api_revision"] = REVISION
    row["wip_status"] = status
    if row["native_slide_id"] == "p86":
        row["build_state"] = "Build state 10/10: complete state after table row C8; Keynote order 20"
    shifted_map.append(row)
new_map_rows = []
for n, slide_id in enumerate(CLONES, start=1):
    if n == 1:
        state = "Build state 1/10: criteria By Bullet Group; before the truth-table rows; Keynote order 20"
    elif n == 2:
        state = "Build state 2/10: adds truth-table header row; Keynote order 20"
    else:
        state = f"Build state {n}/10: adds truth-table row C{n-2}; Keynote order 20"
    new_map_rows.append({
        "batch": "05", "wip_output_slide": str(114 + n), "native_slide_id": slide_id,
        "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "19",
        "topic": "Active Clause Coverage", "build_state": state,
        "api_revision": REVISION, "notes_font_pt": "9", "wip_status": status,
    })
current_map = sorted([*shifted_map, *new_map_rows], key=lambda row: int(row["wip_output_slide"]))
assert len(current_map) == PDF_PAGES
assert [int(row["wip_output_slide"]) for row in current_map] == list(range(1, PDF_PAGES + 1))
assert [row["native_slide_id"] for row in current_map] == slide_ids
write_csv(FINAL / "batch-05-round15-wip-source-map.csv", map_header, current_map)
write_csv(OLD_MAP, map_header, current_map)

# Make the current full-batch ledger from Round14, carrying forward earlier
# visual review only where the same native slide render is byte-identical.
ledger_header, old_ledger = read_csv(OLD_LEDGER)
old_by_id = {row["native_slide_id"]: row for row in old_ledger}
full_rows = []
for pos, slide_id in enumerate(slide_ids, start=1):
    if slide_id in CLONES:
        state_no = CLONES.index(slide_id) + 1
        state = LABELS[state_no - 1]
        row = {
            "round": "15", "output_slide": str(pos), "native_slide_id": slide_id,
            "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "19",
            "build_state": f"Build state {state_no}/10 {state}; source Keynote order 20; 1 By Bullet Group + 9 By Row chunks",
            "review_method": "Individual full-size 120 dpi API render plus 20-sheet full-deck contact scan",
            "comparison": "Cumulative criteria/table content matches the ten ordered source build chunks; the static table grid is retained after the table header build.",
            "result": "PASS; FIRST-PASS BUILD-STATE REVIEW",
            "review_notes": "Full-size state inspected. Content remains legible with no added clipping or overlap. Independent Batch 5 second pass and acceptance remain open.",
        }
    else:
        row = dict(old_by_id[slide_id])
        old_pos = int(row["output_slide"])
        if old_pos >= 115:
            old_pos += 9
        assert old_pos == pos
        row["output_slide"] = str(pos)
        if slide_id == "p86":
            row.update({
                "round": "15", "source_pdf_page": "19",
                "build_state": "Build state 10/10 complete state after table row C8; source Keynote order 20",
                "review_method": "Individual full-size 120 dpi API render plus 20-sheet full-deck contact scan",
                "comparison": "Final truth-table state matches exact active-logic PDF page 19 in content, order, and composition; minor font/rasterization differences only.",
                "result": "PASS; FIRST-PASS BUILD-STATE REVIEW",
                "review_notes": "Full-size final state compared with the exact source page. No added clipping or overlap. Independent second pass and acceptance remain open.",
            })
        else:
            row.update({
                "round": "15",
                "review_method": "Round64 120 dpi API render, 20-sheet full-deck contact scan, and native-ID PNG comparison against Round63; prior focused review carried forward",
                "comparison": "Fresh API render is byte-identical by native slide ID to the previously reviewed Round63 render.",
                "result": "PASS; IDENTICAL REVIEWED RENDER",
                "review_notes": "The prior slide-specific visual review remains applicable because its native-ID render is unchanged. The independent Batch 5 second pass remains open.",
            })
    row.update({"api_revision": REVISION, "pdf_pages": str(PDF_PAGES),
                "pdf_bytes": str(PDF_BYTES), "pdf_sha256": PDF_SHA256,
                "render_directory": "out/.build/wip-batch-05/round64-page19/api-render"})
    full_rows.append(row)
assert len(full_rows) == PDF_PAGES
write_csv(FINAL / "batch-05-round15-output001-154-full-batch-review.csv",
          ledger_header, full_rows)

# Confirm unchanged/added API PNGs by native ID and mark the exact source pair.
delta_path = ROUND / "render-delta-by-native-slide-id.csv"
_, delta = read_csv(delta_path)
assert len(delta) == PDF_PAGES
assert sum(row["status_vs_round63"] == "UNCHANGED" for row in delta) == 145
assert sum(row["status_vs_round63"] == "NEW" for row in delta) == 9
assert not any(row["status_vs_round63"] == "CHANGED" for row in delta)
source_img = Image.open(SOURCE).convert("RGB")
final_img = Image.open(ROUND / "api-render/slide-124.png").convert("RGB")
assert source_img.size == final_img.size
mae = sum(ImageStat.Stat(ImageChops.difference(source_img, final_img)).mean) / 3
comparison = [{
    "source_pdf_page": "19", "keynote_order": "20", "current_output": "124",
    "native_slide_id": "p86", "source_image": "out/.build/wip-batch-05/round58-source/active/page-19.png",
    "api_render": "out/.build/wip-batch-05/round64-page19/api-render/slide-124.png",
    "width": str(source_img.width), "height": str(source_img.height),
    "mean_absolute_rgb_difference": f"{mae:.6f}",
    "visual_review": "PASS; full-size source/API comparison, minor font/rasterization differences, no added clipping or overlap",
}]
write_csv(FINAL / "batch-05-round15-page19-source-render-comparison.csv",
          list(comparison[0]), comparison)
copy_fields, contact_rows = read_csv(ROUND / "contact-sheet-map.csv")
assert len(contact_rows) == PDF_PAGES
assert len(list((ROUND / "contact-sheets").glob("*.jpg"))) == 20

print(f"Round15 recorded: {PDF_PAGES} slides at {REVISION}; all notes are 9 pt; "
      "10 page-19 states reviewed; 145 prior native renders unchanged; "
      f"9 new IDs; PDF SHA256 {PDF_SHA256}; source/API RGB MAE {mae:.6f}.")
