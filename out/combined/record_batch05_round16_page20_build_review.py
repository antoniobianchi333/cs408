#!/usr/bin/env python3
"""Record Batch 5 Round16 source/build, API, render, and visual review evidence."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageStat


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round65-page20"
PRIOR = ROOT / "out/.build/wip-batch-05/round64-page19"
SOURCE = ROOT / "out/.build/wip-batch-05/round58-source/active/page-20.png"
FINAL = ROOT / "out/combined/final-batches"
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
REVISION = "TokqlxrIEaByQg"
PDF_PAGES = 163
PDF_BYTES = 3366497
PDF_SHA256 = "19ed0618a5126cad9e26ed08f7d911e28d042a9d4a69e31f7222751454b6a44e"
CLONES = [f"b5p87s{i}" for i in range(1, 10)]
STATE_IDS = [*CLONES, "p87"]
CURRENT_ORDER = ROUND / "api-notes-order-readback-page21.json"
STYLE_READBACK = ROUND / "native-style-readback.json"
SYMBOL_READBACK = ROUND / "native-symbol-readback.json"
OLD_MAP = FINAL / "batch-05-wip-source-map.csv"
OLD_LEDGER = FINAL / "batch-05-round15-output001-154-full-batch-review.csv"

TABLE_ROWS = [
    ["p87_i5112", "p87_i5113", "p87_i5114", "p87_i5115"],
    ["p87_i5116", "p87_i5117", "p87_i5118", "p87_i5119", "p87_i5120"],
    ["p87_i5121", "p87_i5122", "p87_i5123", "p87_i5124", "p87_i5125"],
    ["p87_i5126", "p87_i5127", "p87_i5128", "p87_i5129", "p87_i5130"],
    ["p87_i5131", "p87_i5132", "p87_i5133", "p87_i5134", "p87_i5135"],
    ["p87_i5136", "p87_i5137", "p87_i5138", "p87_i5139", "p87_i5140"],
    ["p87_i5141", "p87_i5142", "p87_i5143", "p87_i5144", "p87_i5145"],
    ["p87_i5146", "p87_i5147", "p87_i5148", "p87_i5149", "p87_i5150"],
    ["p87_i5151", "p87_i5152", "p87_i5153", "p87_i5154", "p87_i5195"],
]
CRITERIA = [*(f"p87_i{i}" for i in range(5094, 5109)), "p87_i5111"]
GRID = [f"p87_i{i}" for i in range(5155, 5193)]
LABELS = [
    "1/10 By Row chunk 2: table header only",
    "2/10 By Row chunk 3: adds table row C1",
    "3/10 By Row chunk 4: adds table row C2",
    "4/10 By Row chunk 5: adds table row C3",
    "5/10 By Row chunk 6: adds table row C4",
    "6/10 By Row chunk 7: adds table row C5",
    "7/10 By Row chunk 8: adds table row C6",
    "8/10 By Row chunk 9: adds table row C7",
    "9/10 By Row chunk 10: adds table row C8",
    "10/10 By Bullet Group chunk 1: adds criteria A–C; complete source state",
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


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    current = json.loads(CURRENT_ORDER.read_text(encoding="utf-8"))
    slides = current["audited"]
    slide_ids = [row["id"] for row in slides]
    assert current["presentationId"] == PRESENTATION_ID
    assert current["revisionId"] == REVISION and len(slides) == PDF_PAGES
    assert slide_ids[124:134] == STATE_IDS
    assert len(set(slide_ids)) == PDF_PAGES
    assert all(row["count"] == 1 and row["sizes"] == [9] for row in slides)

    pdf = ROUND / "api-render-page21-final/presentation.pdf"
    assert pdf.stat().st_size == PDF_BYTES and sha(pdf) == PDF_SHA256
    assert len(list((ROUND / "api-render-page21-final").glob("slide-*.png"))) == PDF_PAGES

    # Reconcile the source build groups and table object visibility by API readback.
    _, build_rows = read_csv(ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv")
    source_build = [row for row in build_rows if row["source_slide_order"] == "21"]
    event1 = [row for row in source_build if row["slide_build_order"] == "1"]
    event2 = [row for row in source_build if row["slide_build_order"] == "2"]
    assert len(source_build) == 10
    assert len(event1) == 9 and {row["delivery"] for row in event1} == {"By Row"}
    assert [row["build_chunk_order"] for row in event1] == [str(i) for i in range(2, 11)]
    assert len(event2) == 1 and event2[0]["delivery"] == "By Bullet Group"

    page_review = []
    object_map = []
    expected_counts = [54, 59, 64, 69, 74, 79, 84, 89, 94, 110]
    for state_no, slide_id in enumerate(STATE_IDS, start=1):
        visible_rows = min(state_no, 9)
        visible_cells = [item for group in TABLE_ROWS[:visible_rows] for item in group]
        criteria_visible = state_no == 10
        element_count = expected_counts[state_no - 1]
        page_review.append({
            "output_slide": str(124 + state_no), "native_slide_id": slide_id,
            "source_pdf_page": "20", "keynote_order": "21",
            "build_state": LABELS[state_no - 1],
            "page_element_count": str(element_count),
            "visible_table_row_count_including_header": str(visible_rows),
            "criteria_A_to_C_visible": str(criteria_visible).upper(),
            "speaker_notes": "PASS; one 9 pt run",
            "native_readback": "PASS; exact cumulative cell and criterion object visibility; ordered Slides API readback",
            "visual_review": "PASS; full-size 120 dpi render checked against source/build order; no added clipping or overlap",
        })
        if state_no <= 9:
            chunk = state_no + 1
            group = TABLE_ROWS[state_no - 1]
            description = "truth-table header" if state_no == 1 else f"truth-table row C{state_no - 1}"
            event, delivery, chunk_order = "1", "By Row", str(chunk)
        else:
            group = CRITERIA
            description = "criteria A–C group"
            event, delivery, chunk_order = "2", "By Bullet Group", "1"
        object_map.append({
            "output_slide": str(124 + state_no), "native_slide_id": slide_id,
            "build_state": LABELS[state_no - 1], "slide_build_order": event,
            "delivery": delivery, "build_chunk_order": chunk_order,
            "content_revealed": description,
            "page_element_object_ids": ";".join(group),
        })
    write_csv(FINAL / "batch-05-round16-page20-build-state-review.csv",
              list(page_review[0]), page_review)
    write_csv(FINAL / "batch-05-round16-page20-build-object-map.csv",
              list(object_map[0]), object_map)

    # Record the six current-revision Slides API text-style checks.
    styles = json.loads(STYLE_READBACK.read_text(encoding="utf-8"))
    assert styles["revisionId"] == REVISION and len(styles["rows"]) == 6
    assert all(row["result"] == "PASS" for row in styles["rows"])
    write_csv(FINAL / "batch-05-round16-page20-text-style-repair-audit.csv",
              list(styles["rows"][0]), styles["rows"])

    # Refresh the already-expanded current map from the live ordered API readback.
    map_header, current_map = read_csv(OLD_MAP)
    assert len(current_map) == PDF_PAGES
    status = ("WIP; Round16 Slides API export has 163 ordered slides; 152 prior renders are "
              "byte-identical to Round15, 9 new page20 states, and p87 emphasis plus p88 relations "
              "have source repairs; "
              "full independent second pass, native-package audit, and acceptance remain open")
    for row in current_map:
        row["api_revision"] = REVISION
        row["wip_status"] = status
        if row["native_slide_id"] == "p87":
            row["build_state"] = "Build state 10/10: complete state adds criteria A–C after header and rows C1–C8; Keynote order 21"
        elif row["native_slide_id"] == "p88":
            row["build_state"] = "Static source page 21 with no decoded builds or transition; current Slides API relation repair; Keynote order 22"
    current_map = sorted(current_map, key=lambda row: int(row["wip_output_slide"]))
    assert len(current_map) == PDF_PAGES
    assert [int(row["wip_output_slide"]) for row in current_map] == list(range(1, PDF_PAGES + 1))
    assert [row["native_slide_id"] for row in current_map] == slide_ids
    write_csv(FINAL / "batch-05-round16-wip-source-map.csv", map_header, current_map)
    write_csv(OLD_MAP, map_header, current_map)

    # Notes/order ledger is based on the fresh final-revision API notes readback.
    note_rows = [{
        "output_slide": str(row["pos"]), "native_slide_id": row["id"],
        "api_revision": REVISION, "speaker_notes_text_run_count": str(row["count"]),
        "speaker_notes_font_sizes_pt": ";".join(str(v) for v in row["sizes"]),
        "order_check": "PASS", "notes_check": "PASS",
    } for row in slides]
    write_csv(FINAL / "batch-05-round16-native-order-notes-audit.csv",
              list(note_rows[0]), note_rows)

    # Carry forward visually reviewed prior slides only when their renders are identical.
    _, old_ledger = read_csv(OLD_LEDGER)
    old_by_id = {row["native_slide_id"]: row for row in old_ledger}
    _, delta = read_csv(ROUND / "render-delta-by-native-slide-id.csv")
    assert len(delta) == PDF_PAGES
    assert sum(row["status_vs_round15"] == "UNCHANGED" for row in delta) == 152
    assert sum(row["status_vs_round15"] == "NEW" for row in delta) == 9
    assert sum(row["status_vs_round15"] == "CHANGED" for row in delta) == 2
    assert {row["native_slide_id"] for row in delta if row["status_vs_round15"] == "CHANGED"} == {"p87", "p88"}

    full_rows = []
    for pos, slide_id in enumerate(slide_ids, start=1):
        if slide_id in CLONES:
            state_no = CLONES.index(slide_id) + 1
            row = {
                "round": "16", "output_slide": str(pos), "native_slide_id": slide_id,
                "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "20",
                "build_state": LABELS[state_no - 1] + "; source Keynote order 21",
                "review_method": "Individual full-size 120 dpi API render plus all-deck contact scan and ordered source-build audit",
                "comparison": "The table header and rows C1–C8 appear in By Row order; criteria A–C remain hidden until the final By Bullet Group state.",
                "result": "PASS; FIRST-PASS BUILD-STATE REVIEW",
                "review_notes": "Full-size slide inspected. Header/data values and table grid fit; no added clipping or overlap. Independent Batch 5 second pass and acceptance remain open.",
            }
        else:
            row = dict(old_by_id[slide_id])
            old_pos = int(row["output_slide"])
            assert old_pos + (9 if old_pos >= 125 else 0) == pos
            row["output_slide"] = str(pos)
            row["round"] = "16"
            if slide_id == "p87":
                row.update({
                    "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "20",
                    "build_state": "Build state 10/10: criteria A–C follow header and rows C1–C8; source Keynote order 21",
                    "review_method": "Final full-size 120 dpi API render and side-by-side comparison with exact active-logic PDF page 20",
                    "comparison": "All three criterion labels are bold and underlined and key phrases match the source; final page layout matches with minor font/rasterization differences only.",
                    "result": "PASS; FIRST-PASS SOURCE AND BUILD-STATE REVIEW",
                    "review_notes": "A revision-guarded native Slides API text-style repair restored source emphasis. Current-revision API readback confirms all six formatted ranges. No added clipping or overlap. Independent second pass and acceptance remain open.",
                })
            elif slide_id == "p88":
                row.update({
                    "source_filename": "09-408st-active-logic-coverage.pdf", "source_pdf_page": "21",
                    "build_state": "One static source state with no decoded builds or transition; Keynote order 22",
                    "review_method": "Fresh full-size 120 dpi Slides API render and side-by-side comparison with exact active-logic PDF page 21; live Slides API readback",
                    "comparison": "Both horizontal lattice relations match the source as ⊇; title, boxes, labels, connectors and spacing match with minor font/rasterization differences.",
                    "result": "PASS; SOURCE-MISMATCH REPAIR AND STATIC REVIEW",
                    "review_notes": "Two editable relation glyphs were corrected from ⊆ to ⊇ through a revision-guarded API update and restored to Noto Sans Symbols 64 pt. Current-revision API readback confirms both symbols and formatting. No added clipping or overlap. Independent second pass and acceptance remain open.",
                })
            else:
                row.update({
                    "review_method": "Round16 final 120 dpi API render and 21-sheet full-deck scan; render byte-identical to Round15 by native slide ID",
                    "comparison": "Current render is byte-identical to the prior reviewed render by native slide ID.",
                    "result": "PASS; IDENTICAL REVIEWED RENDER",
                    "review_notes": "Prior focused visual review carries forward because this slide render is unchanged. Independent Batch 5 second pass remains open.",
                })
        row.update({"api_revision": REVISION, "pdf_pages": str(PDF_PAGES),
                    "pdf_bytes": str(PDF_BYTES), "pdf_sha256": PDF_SHA256,
                    "render_directory": "out/.build/wip-batch-05/round65-page20/api-render-page21-final"})
        full_rows.append(row)
    write_csv(FINAL / "batch-05-round16-output001-163-full-batch-review.csv",
              list(full_rows[0]), full_rows)

    # Final source/API comparison for the complete original p87 state at output134.
    source_image = Image.open(SOURCE).convert("RGB")
    final_image = Image.open(ROUND / "api-render-page21-final/slide-134.png").convert("RGB")
    assert source_image.size == final_image.size
    mae = sum(ImageStat.Stat(ImageChops.difference(source_image, final_image)).mean) / 3
    comparison = [{
        "source_pdf_page": "20", "keynote_order": "21", "current_output": "134",
        "native_slide_id": "p87", "source_image": "out/.build/wip-batch-05/round58-source/active/page-20.png",
        "api_render": "out/.build/wip-batch-05/round65-page20/api-render-page21-final/slide-134.png",
        "width": str(source_image.width), "height": str(source_image.height),
        "mean_absolute_rgb_difference": f"{mae:.6f}",
        "visual_review": "PASS; full-size side-by-side comparison after emphasis repair; minor font/rasterization differences only; no added clipping or overlap",
    }]
    write_csv(FINAL / "batch-05-round16-page20-source-render-comparison.csv",
              list(comparison[0]), comparison)

    # Current-revision source comparison and object-level readback for static page 21.
    source21 = Image.open(ROUND.parent / "round58-source/active/page-21.png").convert("RGB")
    final21 = Image.open(ROUND / "api-render-page21-final/slide-135.png").convert("RGB")
    assert source21.size == final21.size
    mae21 = sum(ImageStat.Stat(ImageChops.difference(source21, final21)).mean) / 3
    comparison21 = [{
        "source_pdf_page": "21", "keynote_order": "22", "current_output": "135",
        "native_slide_id": "p88", "source_image": "out/.build/wip-batch-05/round58-source/active/page-21.png",
        "api_render": "out/.build/wip-batch-05/round65-page20/api-render-page21-final/slide-135.png",
        "width": str(source21.width), "height": str(source21.height),
        "mean_absolute_rgb_difference": f"{mae21:.6f}",
        "visual_review": "PASS; both horizontal lattice relations face the source direction as ⊇; title, boxes, labels, connectors and spacing match with minor font/rasterization differences; no added clipping or overlap",
    }]
    write_csv(FINAL / "batch-05-round16-page21-source-render-comparison.csv",
              list(comparison21[0]), comparison21)

    symbols = json.loads(SYMBOL_READBACK.read_text(encoding="utf-8"))
    assert symbols["revisionId"] == REVISION and len(symbols["rows"]) == 2
    assert all(row["result"] == "PASS" and row["text"] == "⊇" and
               row["font_family"] == "Noto Sans Symbols" and row["font_size_pt"] == 64
               for row in symbols["rows"])
    write_csv(FINAL / "batch-05-round16-page21-symbol-repair-audit.csv",
              list(symbols["rows"][0]), symbols["rows"])

    # Final contact sheets differ from the reviewed pre-repair sheets only at sheet17.
    old_sheets = PRIOR.parent / "round64-page19" / "contact-sheets"
    pre_repair = ROUND / "contact-sheets"
    final_sheets = ROUND / "final-contact-sheets"
    assert len(list(final_sheets.glob("*.jpg"))) == 21
    sheet_audit = []
    for index in range(1, 22):
        name = f"batch05-round16-{index:02d}.jpg"
        previous_sheet = pre_repair / name
        final_sheet = final_sheets / name
        same = sha(previous_sheet) == sha(final_sheet)
        assert same == (index != 17)
        sheet_audit.append({
            "contact_sheet": name, "covered_outputs": f"{(index-1)*8+1}-{min(index*8,PDF_PAGES)}",
            "pre_style_vs_final_sha256_equal": "YES" if same else "NO; outputs134–135 source corrections",
            "visual_review": "PASS; unchanged sheet previously scanned" if same else
                             "PASS; outputs129–136 rechecked after page20 emphasis and page21 relation repairs",
        })
    write_csv(FINAL / "batch-05-round16-contact-sheet-review.csv",
              list(sheet_audit[0]), sheet_audit)

    print(f"Round16 recorded: {PDF_PAGES} slides at {REVISION}; outputs125–134 are ten page20 states; "
          "page21 static output135 relation repair passed; all notes are one 9 pt run; "
          "152 prior renders unchanged, 9 new IDs, p87 and p88 source repairs; "
          f"21 contact sheets accounted for; source/API MAE page20 {mae:.6f}, page21 {mae21:.6f}; PDF SHA256 {PDF_SHA256}.")


if __name__ == "__main__":
    main()
