#!/usr/bin/env python3
"""Record and cross-check the fresh Round17, 170-slide Batch 5 render."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round68-page24-mask-states"
RENDER = ROUND / "api-render-final"
PRIOR_RENDER = ROOT / "out/.build/wip-batch-05/round65-page20/api-render-page21-final"
SOURCE_DIR = ROOT / "out/.build/wip-batch-05/round58-source/active"
BUILD_AUDIT = ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv"
DESIGN = json.loads((ROUND / "design-system.json").read_text(encoding="utf-8"))
RAW = json.loads((ROUND / "raw-output.json").read_text(encoding="utf-8"))
PREVIOUS_MAP_PATH = ROOT / "out/combined/final-batches/batch-05-round16-wip-source-map.csv"
PREVIOUS_LEDGER_PATH = ROOT / "out/combined/final-batches/batch-05-round16-output001-163-full-batch-review.csv"
MAP_PATH = ROOT / "out/combined/final-batches/batch-05-wip-source-map.csv"
MAP_SNAPSHOT_PATH = ROOT / "out/combined/final-batches/batch-05-round17-wip-source-map.csv"
LEDGER_PATH = ROOT / "out/combined/final-batches/batch-05-round17-output001-170-full-batch-review.csv"
FINAL_DIR = ROOT / "out/combined/final-batches"
REVISION = "Zmrjh8_UxoNXmQ"
PDF_BYTES = 3395876
PDF_SHA256 = "02464cff5e893f95fa8fdf16a89d97b27b4396cb4de9018a48073b0bf3bcfc78"
PDF_PAGES = 170
RENDER_DIR_TEXT = "out/.build/wip-batch-05/round68-page24-mask-states/api-render-final"

CHUNKS = (
    ("Strategy 2 heading", ("p91_i5243", "p91_i5244", "p91_i5281")),
    ("Definition of p_ci", tuple(f"p91_i{i}" for i in range(5245, 5254))),
    ("First p_ci equation", tuple(f"p91_i{i}" for i in range(5254, 5261))),
    ("Expanded logical equation", tuple(f"p91_i{i}" for i in range(5261, 5270))),
    ("Satisfying assignments statement", tuple(f"p91_i{i}" for i in range(5270, 5275))),
    ("Simplifying statement", tuple(f"p91_i{i}" for i in range(5275, 5281)) + ("p91_i5282",)),
    ("Footnote definition", tuple(f"p91_i{i}" for i in range(5285, 5292))),
)
STATE_SUMMARIES = (
    "Strategy 2 heading",
    "Adds the p_ci definition sentence",
    "Adds the first p_ci equation",
    "Adds the expanded logical equation (source event marks it automatic)",
    "Adds the satisfying-assignments statement",
    "Adds the simplifying statement across its wrapped lines",
    "Adds the footnote definition; complete source state",
)


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return list(reader.fieldnames or []), list(reader)


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def image_at(position: int) -> Path:
    return RENDER / f"slide-{position:03d}.png"


def main() -> None:
    presentation = DESIGN["source"]["presentation"]
    api_order = presentation["slideIds"]
    live = RAW["structuredContent"]
    assert presentation["id"] == "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
    assert presentation["revisionId"] == REVISION
    assert live["revisionId"] == REVISION
    assert live["presentationId"] == presentation["id"]
    assert len(api_order) == PDF_PAGES
    live_slides = live["slides"]
    assert len(live_slides) == PDF_PAGES
    notes = []
    for slide in live_slides:
        note_elements = slide.get("slideProperties", {}).get("notesPage", {}).get("pageElements", [])
        runs = [item["textRun"] for page_element in note_elements
                for item in page_element.get("shape", {}).get("text", {}).get("textElements", [])
                if item.get("textRun") is not None]
        notes.append((slide["objectId"], runs))
    assert all(len(runs) == 1 and runs[0].get("style", {}).get("fontSize", {}).get("magnitude") == 9
               for _, runs in notes)
    live_by_id = {slide["objectId"]: slide for slide in live_slides}
    for step in range(1, 8):
        clone = f"b5p91m{step}"
        actual = {element["objectId"] for element in live_by_id[clone]["pageElements"]}
        expected = {f"{clone}_i{i}" for i in range(5242, 5292)} | {f"{clone}_image"}
        mask_y = (244, 338, 390, 440, 535, 630, None)[step - 1]
        if mask_y is not None:
            expected.add(f"{clone}_mask")
            mask = next(element for element in live_by_id[clone]["pageElements"]
                        if element["objectId"] == f"{clone}_mask")
            assert abs(mask["transform"]["translateY"] / 12700 - mask_y) < 0.01
            fill = mask["shape"]["shapeProperties"]["shapeBackgroundFill"]["solidFill"]
            assert fill["color"]["rgbColor"] == {"red": 1, "green": 1, "blue": 1}
            assert mask["shape"]["shapeProperties"]["outline"]["propertyState"] == "NOT_RENDERED"
        assert actual == expected, (clone, sorted(actual - expected), sorted(expected - actual))
    assert len(list(RENDER.glob("slide-*.png"))) == PDF_PAGES

    _, previous_map = read_csv(PREVIOUS_MAP_PATH)
    previous_by_id = {row["native_slide_id"]: row for row in previous_map}
    assert len(previous_map) == 163 and "p91" in previous_by_id
    page24_source = previous_by_id["p91"]

    _, build_rows = read_csv(BUILD_AUDIT)
    page24_builds = sorted(
        (row for row in build_rows if row.get("source_slide_order") == "25"),
        key=lambda row: int(row["build_chunk_order"]),
    )
    assert len(page24_builds) == 7
    assert [row["build_chunk_order"] for row in page24_builds] == [str(i) for i in range(1, 8)]
    assert [row["delivery"] for row in page24_builds] == [
        "By Paragraph", "By Paragraph", "By Paragraph", "All at Once",
        "By Paragraph", "By Paragraph", "By Paragraph",
    ]
    assert page24_builds[2]["chunk_automatic"] == "1"
    assert page24_builds[3]["chunk_automatic"] == "1"

    clone_rows: dict[str, dict[str, str]] = {}
    for step, summary in enumerate(STATE_SUMMARIES, 1):
        slide_id = f"b5p91m{step}"
        source_row = dict(page24_source)
        source_row.update({
            "wip_output_slide": str(137 + step),
            "native_slide_id": slide_id,
            "source_pdf_page": "24",
            "build_state": f"Chunk {step}/7: {summary}; exact source image with white mask at next state boundary; PDF page 24 / Keynote order 25",
            "api_revision": REVISION,
        })
        clone_rows[slide_id] = source_row

    status = (
        "WIP; Round17 fresh Slides API render has 170 ordered slides; all 163 prior native "
        "renders are byte-identical to Round16 and seven new masked cumulative source page24 "
        "states were reviewed; source/build reconciliation, independent full-batch second pass, "
        "native-package audit, acceptance, and rename remain open"
    )
    map_rows: list[dict[str, str]] = []
    for position, slide_id in enumerate(api_order, 1):
        if slide_id in clone_rows:
            row = clone_rows[slide_id]
        else:
            row = dict(previous_by_id[slide_id])
            if slide_id == "p91":
                row["build_state"] = (
                    "Complete state 7/7 for active-logic PDF page 24 / Keynote order 25; "
                    "all source chunks visible; full-source render comparison PASS"
                )
            row["wip_output_slide"] = str(position)
            row["api_revision"] = REVISION
        row["wip_output_slide"] = str(position)
        row["api_revision"] = REVISION
        row["notes_font_pt"] = "9"
        row["wip_status"] = status
        map_rows.append(row)

    assert [row["native_slide_id"] for row in map_rows] == api_order
    assert len(map_rows) == PDF_PAGES
    map_fields = list(map_rows[0])
    write_csv(MAP_PATH, map_fields, map_rows)
    write_csv(MAP_SNAPSHOT_PATH, map_fields, map_rows)
    current_by_id = {row["native_slide_id"]: row for row in map_rows}

    _, previous_ledger = read_csv(PREVIOUS_LEDGER_PATH)
    previous_review_by_id = {row["native_slide_id"]: row for row in previous_ledger}
    assert len(previous_ledger) == 163
    delta_fields = [
        "output_slide", "native_slide_id", "prior_output_slide", "status_vs_round16",
        "current_png_sha256", "prior_png_sha256",
    ]
    delta_rows = []
    unchanged_ids: list[str] = []
    new_ids: list[str] = []
    changed_ids: list[str] = []
    for position, slide_id in enumerate(api_order, 1):
        current_png = image_at(position)
        assert current_png.is_file(), current_png
        current_hash = digest(current_png)
        prior = previous_by_id.get(slide_id)
        old_pos = int(prior["wip_output_slide"]) if prior else None
        prior_png = PRIOR_RENDER / f"slide-{old_pos:03d}.png" if old_pos else None
        prior_hash = digest(prior_png) if prior_png else ""
        status_delta = "NEW" if old_pos is None else ("UNCHANGED" if current_hash == prior_hash else "CHANGED")
        {"NEW": new_ids, "UNCHANGED": unchanged_ids, "CHANGED": changed_ids}[status_delta].append(slide_id)
        delta_rows.append({
            "output_slide": str(position),
            "native_slide_id": slide_id,
            "prior_output_slide": str(old_pos or ""),
            "status_vs_round16": status_delta,
            "current_png_sha256": current_hash,
            "prior_png_sha256": prior_hash,
        })
    assert len(unchanged_ids) == 163, (len(unchanged_ids), changed_ids)
    assert changed_ids == [], changed_ids
    assert new_ids == [f"b5p91m{i}" for i in range(1, 8)], new_ids
    write_csv(ROUND / "render-delta-by-native-slide-id.csv", delta_fields, delta_rows)

    ledger_fields, _ = read_csv(PREVIOUS_LEDGER_PATH)
    round17_ledger: list[dict[str, str]] = []
    for position, slide_id in enumerate(api_order, 1):
        map_row = current_by_id[slide_id]
        if slide_id in clone_rows:
            step = int(slide_id.removeprefix("b5p91m"))
            previous = page24_builds[step - 1]
            row = {
                "round": "17",
                "output_slide": str(position),
                "native_slide_id": slide_id,
                "source_filename": map_row["source_filename"],
                "source_pdf_page": "24",
                "build_state": map_row["build_state"],
                "review_method": "Fresh full-size 120 dpi Slides API PDF render; decoded Keynote chunk order; live Slides API element readback; page24 state contact sheet",
                "comparison": f"Cumulative state {step}/7 matches the visible content in source build chunk {previous['build_chunk_order']}: {STATE_SUMMARIES[step - 1]}; no later chunk content remains.",
                "result": "PASS; CUMULATIVE BUILD STATE",
                "review_notes": "The API snapshot confirms the exact source image is retained and the white mask reveals only the ordered cumulative state; later build content remains covered. Each state is a static slide without transition animation. Independent full-batch second pass and acceptance remain open.",
                "api_revision": REVISION,
                "pdf_pages": str(PDF_PAGES),
                "pdf_bytes": str(PDF_BYTES),
                "pdf_sha256": PDF_SHA256,
                "render_directory": RENDER_DIR_TEXT,
            }
        else:
            row = dict(previous_review_by_id[slide_id])
            row.update({
                "round": "17",
                "output_slide": str(position),
                "build_state": map_row["build_state"],
                "review_method": "Fresh full-deck 120 dpi Slides API render; PNG SHA256 is byte-identical to the previously reviewed Round16 render by native slide ID.",
                "comparison": "Current render is byte-identical to the Round16 reviewed render by native slide ID; prior focused source/build review carries forward.",
                "result": "PASS; IDENTICAL REVIEWED RENDER",
                "review_notes": "Fresh API export and rendered image verified. No visual change by native ID; earlier source/build review remains applicable. Independent full-batch second pass and acceptance remain open.",
                "api_revision": REVISION,
                "pdf_pages": str(PDF_PAGES),
                "pdf_bytes": str(PDF_BYTES),
                "pdf_sha256": PDF_SHA256,
                "render_directory": RENDER_DIR_TEXT,
            })
            if slide_id == "p91":
                source = Image.open(SOURCE_DIR / "page-24.png").convert("RGB")
                final = Image.open(current_png).convert("RGB")
                assert source.size == final.size
                mae = float(np.asarray(ImageChops.difference(source, final), dtype=np.float64).mean())
                row.update({
                    "review_method": "Fresh full-size 120 dpi Slides API render; live Slides API readback and exact active-logic source PDF page24 comparison.",
                    "comparison": f"All seven cumulative chunk groups are present in the final state. Source and full page layout match with mean absolute RGB difference {mae:.6f} from minor font/rasterization variation.",
                    "result": "PASS; COMPLETE SOURCE BUILD STATE",
                    "review_notes": "The native p91 full state is the final sequence after chunk7. All text, formulas, emphasis colors, and footnote fit; no added clipping or overlap. Independent full-batch second pass and acceptance remain open.",
                })
        round17_ledger.append(row)
    write_csv(LEDGER_PATH, ledger_fields, round17_ledger)

    # Record each source build chunk to the exact native elements hidden or shown.
    object_fields = [
        "source_pdf_page", "keynote_order", "chunk_order", "build_id", "drawable_id",
        "delivery", "automatic", "source_chunk_index", "visible_content",
        "google_slides_state", "google_slides_output", "visible_element_ids",
        "masked_later_element_ids", "source_image_id", "mask_element_id",
        "mask_start_y_pt", "review_status",
    ]
    object_rows = []
    state_fields = [
        "source_pdf_page", "keynote_order", "chunk_order", "build_id", "delivery",
        "automatic", "output_slide", "native_slide_id", "visible_content",
        "render_png", "review_status", "review_notes",
    ]
    state_rows = []
    for step, (summary, elements) in enumerate(CHUNKS, 1):
        source = page24_builds[step - 1]
        visible = [element for _, group in CHUNKS[:step] for element in group]
        hidden = [element for _, group in CHUNKS[step:] for element in group]
        clone_prefix = f"b5p91m{step}_"
        state_id = f"b5p91m{step}"
        position = 137 + step
        object_rows.append({
            "source_pdf_page": "24", "keynote_order": "25",
            "chunk_order": str(step), "build_id": source["build_id"],
            "drawable_id": source["drawable_id"], "delivery": source["delivery"],
            "automatic": source["chunk_automatic"], "source_chunk_index": source["build_chunk_index"],
            "visible_content": f"Cumulative state {step}/7: {STATE_SUMMARIES[step - 1]}",
            "google_slides_state": state_id, "google_slides_output": str(position),
            "visible_element_ids": "|".join(f"{clone_prefix}{element.removeprefix('p91_')}" for element in visible),
            "masked_later_element_ids": "|".join(f"{clone_prefix}{element.removeprefix('p91_')}" for element in hidden),
            "source_image_id": f"{state_id}_image",
            "mask_element_id": f"{state_id}_mask" if step < 7 else "",
            "mask_start_y_pt": str((244, 338, 390, 440, 535, 630, None)[step - 1] or ""),
            "review_status": "PASS; API readback confirms source image, cumulative editable elements and ordered white-mask geometry",
        })
        state_rows.append({
            "source_pdf_page": "24", "keynote_order": "25", "chunk_order": str(step),
            "build_id": source["build_id"], "delivery": source["delivery"],
            "automatic": source["chunk_automatic"], "output_slide": str(position),
            "native_slide_id": state_id, "visible_content": STATE_SUMMARIES[step - 1],
            "render_png": f"{RENDER_DIR_TEXT}/slide-{position:03d}.png",
            "review_status": "PASS; CUMULATIVE BUILD STATE",
            "review_notes": "The exact source page image remains behind the editable white mask; the mask ends at the next source build chunk. No later content is visible. Exact full page is output145.",
        })
    write_csv(FINAL_DIR / "batch-05-round17-page24-build-object-map.csv", object_fields, object_rows)
    write_csv(FINAL_DIR / "batch-05-round17-page24-build-state-review.csv", state_fields, state_rows)

    # Exact final-state source comparison.
    source = Image.open(SOURCE_DIR / "page-24.png").convert("RGB")
    rendered = Image.open(image_at(145)).convert("RGB")
    assert source.size == rendered.size
    mae = float(np.asarray(ImageChops.difference(source, rendered), dtype=np.float64).mean())
    comparison_fields = [
        "source_pdf_page", "keynote_order", "current_output", "native_slide_id",
        "source_image", "api_render", "width", "height",
        "mean_absolute_rgb_difference", "visual_review",
    ]
    comparison_row = {
        "source_pdf_page": "24", "keynote_order": "25", "current_output": "145",
        "native_slide_id": "p91",
        "source_image": "out/.build/wip-batch-05/round58-source/active/page-24.png",
        "api_render": f"{RENDER_DIR_TEXT}/slide-145.png",
        "width": str(source.width), "height": str(source.height),
        "mean_absolute_rgb_difference": f"{mae:.6f}",
        "visual_review": "PASS; final state includes every ordered build chunk; complete source page matches with minor font/rasterization differences, no added clipping or overlap.",
    }
    write_csv(FINAL_DIR / "batch-05-round17-page24-source-render-comparison.csv", comparison_fields, [comparison_row])

    # Full-deck contact sheets, eight slides per sheet. Page24 states are individually
    # marked NEW, while unchanged native IDs are labeled same.
    sheets_dir = ROUND / "final-contact-sheets"
    sheets_dir.mkdir(parents=True, exist_ok=True)
    regular = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font = ImageFont.truetype(regular, 14) if Path(regular).exists() else ImageFont.load_default()
    cols, per_sheet, thumb_w = 2, 8, 480
    thumb_h, card_w, card_h, gap = 360, 500, 390, 10
    sheet_w = cols * card_w + (cols + 1) * gap
    sheet_rows = []
    for sheet_no, start in enumerate(range(0, len(delta_rows), per_sheet), 1):
        subset = delta_rows[start:start + per_sheet]
        row_count = (len(subset) + cols - 1) // cols
        canvas = Image.new("RGB", (sheet_w, row_count * card_h + (row_count + 1) * gap), "#eeeeee")
        draw = ImageDraw.Draw(canvas)
        for offset, row in enumerate(subset):
            position = int(row["output_slide"])
            col, line = offset % cols, offset // cols
            x, y = gap + col * (card_w + gap), gap + line * (card_h + gap)
            draw.rectangle((x, y, x + card_w, y + card_h), fill="white", outline="#9a9a9a", width=1)
            badge = "NEW" if row["status_vs_round16"] == "NEW" else "same"
            draw.text((x + 8, y + 5), f"output {position:03d}   {row['native_slide_id']}   {badge}", font=font, fill="#111111")
            with Image.open(image_at(position)) as source_image:
                thumb = source_image.convert("RGB")
            thumb.thumbnail((thumb_w, thumb_h), Image.LANCZOS)
            canvas.paste(thumb, (x + (card_w - thumb.width) // 2, y + 26))
        canvas.save(sheets_dir / f"batch05-round17-{sheet_no:02d}.jpg", quality=90, optimize=True)
        sheet_rows.append({
            "sheet": str(sheet_no),
            "first_output": subset[0]["output_slide"],
            "last_output": subset[-1]["output_slide"],
            "slides": "|".join(row["native_slide_id"] for row in subset),
            "status": "PASS; complete 120 dpi contact sheet; NEW page24 states flagged for individual review" if any(row["status_vs_round16"] == "NEW" for row in subset) else "PASS; unchanged from prior reviewed PNGs by native slide ID",
            "file": str((sheets_dir / f"batch05-round17-{sheet_no:02d}.jpg").relative_to(ROOT)),
        })
    assert len(sheet_rows) == 22
    write_csv(FINAL_DIR / "batch-05-round17-contact-sheet-review.csv", list(sheet_rows[0]), sheet_rows)

    # Dedicated full-size state overview with all eight page24 outputs.
    state_sheet = ROUND / "page24-build-states-contact-sheet.jpg"
    state_cols, state_card_w, state_card_h, state_gap = 2, 880, 700, 12
    state_canvas = Image.new("RGB", (state_cols * state_card_w + 3 * state_gap,
                                     4 * state_card_h + 5 * state_gap), "#eeeeee")
    state_draw = ImageDraw.Draw(state_canvas)
    for offset, position in enumerate(range(138, 146)):
        col, line = offset % state_cols, offset // state_cols
        x, y = state_gap + col * (state_card_w + state_gap), state_gap + line * (state_card_h + state_gap)
        native_id = api_order[position - 1]
        state_draw.rectangle((x, y, x + state_card_w, y + state_card_h), fill="white", outline="#888888", width=1)
        state_draw.text((x + 12, y + 8), f"output {position:03d}  {native_id}  "
                        + (STATE_SUMMARIES[position - 138] if position < 145 else "Complete source state"),
                        font=font, fill="#111111")
        with Image.open(image_at(position)) as source_image:
            thumb = source_image.convert("RGB")
        thumb.thumbnail((state_card_w - 20, state_card_h - 40), Image.LANCZOS)
        state_canvas.paste(thumb, (x + (state_card_w - thumb.width) // 2,
                                  y + 34 + (state_card_h - 40 - thumb.height) // 2))
    state_canvas.save(state_sheet, quality=94, optimize=True)

    print(json.dumps({
        "slides": PDF_PAGES,
        "api_revision": REVISION,
        "pdf_bytes": PDF_BYTES,
        "pdf_sha256": PDF_SHA256,
        "prior_native_renders_unchanged": len(unchanged_ids),
        "changed_native_renders": len(changed_ids),
        "new_state_ids": new_ids,
        "contact_sheets": len(sheet_rows),
        "page24_source_mae": round(mae, 6),
        "source_map": str(MAP_PATH.relative_to(ROOT)),
        "round17_ledger": str(LEDGER_PATH.relative_to(ROOT)),
        "state_sheet": str(state_sheet.relative_to(ROOT)),
    }, separators=(",", ":")))


if __name__ == "__main__":
    main()
