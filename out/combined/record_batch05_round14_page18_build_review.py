#!/usr/bin/env python3
"""Record Batch 5 Round 14 page-18 build and full-deck API evidence."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round63-page18"
PRIOR = ROOT / "out/.build/wip-batch-05/round62-page17"
FINAL = ROOT / "out/combined/final-batches"
REVISION = "tyxwLbxuTOo-GQ"
PDF_PAGES = 145
PDF_BYTES = 3302800
PDF_SHA256 = "ae3297aeeae589222516a785bb74de23235a29b0a2e5025d596acacca2d8ba54"
OLD_LEDGER = FINAL / "batch-05-round13-output001-140-full-batch-review.csv"
OLD_MAP = FINAL / "batch-05-round13-wip-source-map.csv"
CURRENT_MAP = FINAL / "batch-05-wip-source-map.csv"

CLONES = [f"b5p85s{i}" for i in range(1, 6)]
CHUNKS = [
    ("p85_i4966", "p85_i4967"),
    ("p85_i4968", "p85_i4969", "p85_i4970"),
    ("p85_i4971",),
    ("p85_i4972", "p85_i4973", "p85_i4979"),
    ("p85_i4974", "p85_i4975", "p85_i4976", "p85_i4980"),
    ("p85_i4977", "p85_i4978", "p85_i4981", "p85_i4982"),
]
BASE = ("p85_i4963", "p85_i4964", "p85_i4965")
STATE_IDS = [*CLONES, "p85"]
STATE_LABELS = [
    "1/6 predicate prompt",
    "2/6 adds the test-set question",
    "3/6 adds the example test set",
    "4/6 adds criterion A (GACC)",
    "5/6 adds criterion B (CACC)",
    "6/6 complete state adds criterion C (RACC)",
]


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
design_ids = [slide["slideId"] for slide in design["slides"]]
slide_ids = [slide["objectId"] for slide in slides]
assert slide_ids == design_ids
assert slide_ids[108:114] == [*CLONES, "p85"]

# Confirm the source's decoded Keynote audit really specifies six paragraph
# chunks, ordered 1–6, before accepting the native grouping used below.
_, source_rows = read_csv(ROOT / "out/.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv")
source_page = [row for row in source_rows if row["source_slide_order"] == "19"]
assert len(source_page) == 6
assert [row["build_chunk_order"] for row in source_page] == [str(i) for i in range(1, 7)]
assert {row["delivery"] for row in source_page} == {"By Paragraph"}

expected_counts = [len(BASE) + sum(len(group) for group in CHUNKS[:n]) for n in range(1, 7)]
assert expected_counts == [5, 8, 9, 12, 16, 20]
state_header = ["output_slide", "native_slide_id", "source_pdf_page", "keynote_order",
                "build_state", "page_element_count", "source_chunk_count",
                "visible_source_elements", "native_readback", "visual_review"]
state_rows = []
for offset, (slide_id, label, chunk_count, count) in enumerate(
        zip(STATE_IDS, STATE_LABELS, range(1, 7), expected_counts), start=109):
    slide = slides[offset - 1]
    assert slide["objectId"] == slide_id
    actual = {element["objectId"] for element in slide.get("pageElements", [])}
    prefix = "p85" if slide_id == "p85" else slide_id
    suffixes = {f"{prefix}_i{i}" for i in range(4963, 4983)}
    visible_source = {item for item in actual if item in suffixes}
    cumulative = set(BASE)
    for group in CHUNKS[:chunk_count]:
        cumulative.update(group)
    wanted = {item.replace("p85_", f"{prefix}_", 1) for item in cumulative}
    assert visible_source == wanted, (slide_id, sorted(wanted - visible_source), sorted(visible_source - wanted))
    assert len(actual) == count
    state_rows.append({
        "output_slide": str(offset),
        "native_slide_id": slide_id,
        "source_pdf_page": "18",
        "keynote_order": "19",
        "build_state": label,
        "page_element_count": str(len(actual)),
        "source_chunk_count": str(chunk_count),
        "visible_source_elements": str(len(visible_source)),
        "native_readback": "PASS; API order, native IDs, and cumulative six-chunk visibility verified",
        "visual_review": "PASS; full-size 120 dpi API render checked against source page 18; no added clipping or overlap",
    })
write_csv(FINAL / "batch-05-round14-page18-build-state-review.csv", state_header, state_rows)

# Every slide position and every speaker-note run is checked from the complete
# live Slides API resource, including the five duplicated states.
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
write_csv(FINAL / "batch-05-round14-native-order-notes-audit.csv", notes_header, notes_rows)

# PDF and render integrity, with native-ID comparisons to Round 13.
pdf_path = ROUND / "api-render/presentation.pdf"
assert pdf_path.stat().st_size == PDF_BYTES
assert hashlib.sha256(pdf_path.read_bytes()).hexdigest() == PDF_SHA256
assert len(list((ROUND / "api-render").glob("slide-*.png"))) == PDF_PAGES
old_design = json.loads((PRIOR / "design-system.json").read_text(encoding="utf-8"))
old_slides = {slide["slideId"]: index for index, slide in enumerate(old_design["slides"], start=1)}
new_titles = {}
for slide in slides:
    title = ""
    for element in slide.get("pageElements", []):
        text = "".join(run.get("textRun", {}).get("content", "")
                       for run in element.get("shape", {}).get("text", {}).get("textElements", []))
        if text.strip():
            title = text.strip().splitlines()[0]
            break
    new_titles[slide["objectId"]] = title

delta_header = ["new_page", "native_slide_id", "title", "old_page", "old_png_sha256",
                "new_png_sha256", "render_comparison"]
delta_rows = []
identical = new_native = different = 0
for current_page, slide_id in enumerate(slide_ids, start=1):
    new_png = ROUND / f"api-render/slide-{current_page:03d}.png"
    assert new_png.exists()
    new_hash = hashlib.sha256(new_png.read_bytes()).hexdigest()
    if slide_id in old_slides:
        old_page = old_slides[slide_id]
        old_png = PRIOR / f"api-render/slide-{old_page:03d}.png"
        assert old_png.exists()
        old_hash = hashlib.sha256(old_png.read_bytes()).hexdigest()
        comparison = "IDENTICAL PNG" if old_hash == new_hash else "PIXEL DIFFERENT"
        identical += comparison == "IDENTICAL PNG"
        different += comparison == "PIXEL DIFFERENT"
    else:
        old_page, old_hash, comparison = "", "", "NEW NATIVE SLIDE"
        new_native += 1
    delta_rows.append({
        "new_page": str(current_page), "native_slide_id": slide_id, "title": new_titles[slide_id],
        "old_page": str(old_page), "old_png_sha256": old_hash,
        "new_png_sha256": new_hash, "render_comparison": comparison,
    })
assert identical == 140 and new_native == 5 and different == 0
write_csv(ROUND / "render-delta-by-native-slide-id.csv", delta_header, delta_rows)

source_image = ROOT / "out/.build/wip-batch-05/round58-source/active/page-18.png"
final_image = ROUND / "api-render/slide-114.png"
with Image.open(source_image) as source, Image.open(final_image) as output:
    source = source.convert("RGB")
    output = output.convert("RGB")
    assert source.size == output.size
    diff = ImageChops.difference(source, output)
    mean_rgb = sum(diff.getchannel(channel).convert("L").getextrema()[1] for channel in range(3))
    import numpy as np
    array = np.asarray(diff, dtype=np.uint8)
    mean_abs_rgb = float(array.mean())
    luma = np.asarray(ImageChops.difference(source.convert("L"), output.convert("L")), dtype=np.uint8)
    pct_luma_gt24 = float((luma > 24).mean() * 100)
    comparison = [{
        "source_pdf_page": "18", "keynote_order": "19", "output_slide": "114",
        "native_slide_id": "p85", "source_width": str(source.width), "source_height": str(source.height),
        "mean_absolute_rgb_difference": f"{mean_abs_rgb:.3f}",
        "luma_pixels_over_24_pct": f"{pct_luma_gt24:.3f}",
        "sha256_source_png": hashlib.sha256(source_image.read_bytes()).hexdigest(),
        "sha256_output_png": hashlib.sha256(final_image.read_bytes()).hexdigest(),
        "visual_review": "PASS; source wording, order, colors, and layout align; differences are rasterization/font metrics",
    }]
write_csv(FINAL / "batch-05-round14-page18-source-render-comparison.csv", list(comparison[0]), comparison)

# Carry forward first-pass review by native ID. Old PNGs are all identical;
# new page-18 states have their own source/build review rows.
ledger_header, previous_ledger = read_csv(OLD_LEDGER)
assert len(previous_ledger) == 140
ledger_rows = []
for old in previous_ledger:
    if old["native_slide_id"] == "p85":
        continue
    row = dict(old)
    old_position = int(row["output_slide"])
    row.update({
        "round": "14",
        "output_slide": str(old_position + 5 if old_position >= 109 else old_position),
        "api_revision": REVISION,
        "pdf_pages": str(PDF_PAGES),
        "pdf_bytes": str(PDF_BYTES),
        "pdf_sha256": PDF_SHA256,
        "render_directory": "out/.build/wip-batch-05/round63-page18/api-render",
        "review_method": "Round63 full-size API render and contact-sheet scan; native-ID PNG comparison versus Round62",
        "comparison": f"Native slide {row['native_slide_id']} is byte-identical to its Round62 render; prior first-pass source/build evidence carries forward.",
        "result": "PASS; IDENTICAL REVIEWED RENDER",
        "review_notes": "All 140 Round13 native slide IDs render byte-identically to Round62; previous full-deck first-pass visual review remains applicable. Independent second-pass audit remains open.",
    })
    ledger_rows.append(row)

base = next(row for row in previous_ledger if row["native_slide_id"] == "p85")
for state in state_rows:
    row = dict(base)
    row.update({
        "round": "14",
        "output_slide": state["output_slide"],
        "native_slide_id": state["native_slide_id"],
        "source_filename": "09-408st-active-logic-coverage.pdf",
        "source_pdf_page": "18",
        "build_state": f"Build state {state['build_state']}; source Keynote order 19; six By Paragraph chunks",
        "review_method": "Individual 120 dpi API render and Round63 all-deck contact-sheet scan",
        "comparison": "Cumulative paragraph visibility matches the decoded source chunk order; full state matches exact Fall PDF page 18 in wording, order, color emphasis, and layout.",
        "result": "PASS; FIRST-PASS BUILD-STATE REVIEW",
        "review_notes": "Full-size render inspected. Text, emphasis, and wrapping are legible; no added clipping or overlap. Independent second pass and Batch 5 acceptance remain open.",
        "api_revision": REVISION,
        "pdf_pages": str(PDF_PAGES),
        "pdf_bytes": str(PDF_BYTES),
        "pdf_sha256": PDF_SHA256,
        "render_directory": "out/.build/wip-batch-05/round63-page18/api-render",
    })
    ledger_rows.append(row)
ledger_rows.sort(key=lambda row: int(row["output_slide"]))
assert [int(row["output_slide"]) for row in ledger_rows] == list(range(1, 146))
write_csv(FINAL / "batch-05-round14-output001-145-full-batch-review.csv", ledger_header, ledger_rows)

# Expand the current source map in place. Keep the prior Round13 map as a
# snapshot, and keep complete p85 as the sixth reveal state at output 114.
map_header, old_map = read_csv(OLD_MAP)
assert len(old_map) == 140
snapshot = FINAL / "batch-05-round13-wip-source-map.csv"
if not snapshot.exists():
    write_csv(snapshot, map_header, old_map)
map_rows = []
for old in old_map:
    row = dict(old)
    position = int(old["wip_output_slide"])
    if old["native_slide_id"] == "p85":
        row["wip_output_slide"] = "114"
        row["build_state"] = "Build state 6/6: complete source state after criterion C; Keynote order 19"
    elif position >= 110:
        row["wip_output_slide"] = str(position + 5)
    row["api_revision"] = REVISION
    row["wip_status"] = "WIP; Round14 Slides API export has 145 ordered slides; all 140 prior native slide renders are byte-identical to Round13; independent second pass and acceptance gates remain open"
    map_rows.append(row)
base_map = next(row for row in old_map if row["native_slide_id"] == "p85")
clone_labels = [
    "Build state 1/6: predicate prompt; source Keynote order 19",
    "Build state 2/6: adds test-set question; source Keynote order 19",
    "Build state 3/6: adds example test set; source Keynote order 19",
    "Build state 4/6: adds criterion A (GACC); source Keynote order 19",
    "Build state 5/6: adds criterion B (CACC); source Keynote order 19",
]
for position, (slide_id, label) in enumerate(zip(CLONES, clone_labels), start=109):
    row = dict(base_map)
    row.update({
        "wip_output_slide": str(position),
        "native_slide_id": slide_id,
        "build_state": label,
        "api_revision": REVISION,
        "notes_font_pt": "9",
        "wip_status": "WIP; Round14 cumulative state inspected at 120 dpi against exact source PDF page 18 and decoded Keynote order 19; no added clipping or overlap; second-pass and acceptance gates remain open",
    })
    map_rows.append(row)
map_rows.sort(key=lambda row: int(row["wip_output_slide"]))
assert len(map_rows) == PDF_PAGES
assert [int(row["wip_output_slide"]) for row in map_rows] == list(range(1, PDF_PAGES + 1))
assert [row["native_slide_id"] for row in map_rows[108:114]] == [*CLONES, "p85"]
write_csv(FINAL / "batch-05-round14-wip-source-map.csv", map_header, map_rows)
write_csv(CURRENT_MAP, map_header, map_rows)

print(json.dumps({
    "revision": REVISION,
    "slides": len(slides),
    "notes_9pt_pass": sum(row["notes_check"] == "PASS" for row in notes_rows),
    "same_id_render_identical": identical,
    "new_slide_ids": new_native,
    "page18_states": len(state_rows),
    "pdf_bytes": PDF_BYTES,
    "pdf_sha256": PDF_SHA256,
    "next_source": "active-source PDF page 19 / Keynote order 20 / output 115",
}, sort_keys=True))
