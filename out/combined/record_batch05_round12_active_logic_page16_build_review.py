#!/usr/bin/env python3
"""Record Batch 5 Round 12 source map, first-pass visual ledger, and notes audit."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RENDER_ROOT = ROOT / "out/.build/wip-batch-05/round61-google-render"
NEW_RENDER = RENDER_ROOT / "api-render"
OLD_RENDER = ROOT / "out/.build/wip-batch-05/round60-google-render"
MAP_PATH = ROOT / "out/combined/final-batches/batch-05-wip-source-map.csv"
OLD_MAP = ROOT / "out/combined/final-batches/batch-05-round11-output001-131-full-batch-review.csv"
DESIGN = json.loads((RENDER_ROOT / "design-system.json").read_text())
OLD_DESIGN = json.loads((OLD_RENDER / "design-system.json").read_text())
RAW = json.loads((RENDER_ROOT / "raw-output.json").read_text())["structuredContent"]
REVISION = RAW["revisionId"]
PDF = NEW_RENDER / "presentation.pdf"
PDF_BYTES = PDF.stat().st_size
PDF_SHA256 = hashlib.sha256(PDF.read_bytes()).hexdigest()
PDF_PAGES = len(DESIGN["slides"])
NEW_IDS = {f"b5p83s{i}" for i in range(1, 7)}
BUILD_STATES = {
    "b5p83s1": "Build state 1/7: source Keynote order 17; All-at-Once Observe callout before body text",
    "b5p83s2": "Build state 2/7: adds Step 2 overview (By Paragraph chunk 1/6)",
    "b5p83s3": "Build state 3/7: adds Question 1 prompt (chunk 2/6)",
    "b5p83s4": "Build state 4/7: adds the Question 1 formula continuation (chunk 3/6)",
    "b5p83s5": "Build state 5/7: adds the t-top test assignment (chunk 4/6)",
    "b5p83s6": "Build state 6/7: adds the t-bottom test assignment (chunk 5/6)",
}
FIELDS = [
    "round", "output_slide", "native_slide_id", "source_filename",
    "source_pdf_page", "build_state", "review_method", "comparison",
    "result", "review_notes", "api_revision", "pdf_pages", "pdf_bytes",
    "pdf_sha256", "render_directory",
]


def read_csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


old_map = {row["native_slide_id"]: row for row in read_csv(MAP_PATH)}
old_design = {slide["slideId"]: slide["index"] + 1 for slide in OLD_DESIGN["slides"]}
new_slides = sorted(DESIGN["slides"], key=lambda slide: slide["index"])
assert len(new_slides) == 137 and len({s["slideId"] for s in new_slides}) == 137

map_rows = []
for slide in new_slides:
    sid = slide["slideId"]
    row = dict(old_map.get(sid, {}))
    if sid in NEW_IDS:
        row.update({
            "batch": "05",
            "native_slide_id": sid,
            "source_filename": "09-408st-active-logic-coverage.pdf",
            "source_pdf_page": "16",
            "topic": "Active Clause Coverage",
            "build_state": BUILD_STATES[sid],
        })
    if sid == "p83":
        row["build_state"] = "Final state 7/7: all six By Paragraph chunks plus the All-at-Once Observe callout"
    row["wip_output_slide"] = str(slide["index"] + 1)
    row["api_revision"] = REVISION
    row["notes_font_pt"] = "9"
    if sid.startswith("b5p82s") or sid == "p82":
        row["wip_status"] = "WIP; current Round12 render confirms the previously reviewed state; source-authored page15 callout overlap remains documented; independent second pass and acceptance gates pending"
    elif sid in NEW_IDS or sid == "p83":
        row["wip_status"] = "WIP; Round12 page16 cumulative state individually reviewed at 120 dpi; no added clipping or overlap; independent second pass and acceptance gates pending"
    else:
        row["wip_status"] = "WIP; Round12 fresh full-deck first-pass review complete; unchanged native slide render matches the prior reviewed revision; independent second pass and acceptance gates pending"
    map_rows.append(row)
write_csv(MAP_PATH, list(map_rows[0]), map_rows)

old_review = {row["native_slide_id"]: row for row in read_csv(OLD_MAP)}
old_ids = {s["slideId"] for s in OLD_DESIGN["slides"]}
review_rows = []
for slide in new_slides:
    sid = slide["slideId"]
    output = slide["index"] + 1
    mapped = next(row for row in map_rows if row["native_slide_id"] == sid)
    common = {
        "round": "12",
        "output_slide": str(output),
        "native_slide_id": sid,
        "source_filename": mapped.get("source_filename", ""),
        "source_pdf_page": mapped.get("source_pdf_page", ""),
        "build_state": mapped.get("build_state", ""),
        "api_revision": REVISION,
        "pdf_pages": str(PDF_PAGES),
        "pdf_bytes": str(PDF_BYTES),
        "pdf_sha256": PDF_SHA256,
        "render_directory": "out/.build/wip-batch-05/round61-google-render/api-render",
    }
    if sid in NEW_IDS:
        common.update({
            "review_method": "Individual full-size inspection of fresh Round61 120 dpi render",
            "comparison": "Exact Fall Active Clause Coverage PDF page 16 and decoded Keynote source slide order 17",
            "result": "PASS",
            "review_notes": "The Observe callout appears first; Step 2, Question 1 prompt, formula continuation, t-top assignment, and t-bottom assignment appear cumulatively in order. Each state is legible with no added clipping or overlap. First-pass review only; independent second pass remains open.",
        })
    else:
        old_output = old_design[sid]
        old_png = OLD_RENDER / f"slide-{old_output:03d}.png"
        new_png = NEW_RENDER / f"slide-{output:03d}.png"
        unchanged = hashlib.sha256(old_png.read_bytes()).digest() == hashlib.sha256(new_png.read_bytes()).digest()
        if not unchanged:
            raise RuntimeError(f"Existing slide {sid} changed pixels unexpectedly")
        prior = old_review[sid]
        common.update({
            "review_method": "Round61 full-deck contact-sheet scan and PNG SHA256 comparison by native slide ID",
            "comparison": f"Current output {output} is byte-identical to the Round60 reviewed render at output {old_output} for native slide {sid}; prior source/build comparison remains applicable.",
            "result": "PASS; IDENTICAL REVIEWED RENDER",
            "review_notes": "Current 120 dpi output is unchanged from the previously reviewed rendering; this carries forward first-pass evidence and is not the independent full-batch second pass.",
        })
        if sid == "p82":
            common["result"] = "PASS WITH SOURCE-LEVEL OVERLAP DISPOSITION"
            common["review_notes"] = prior["review_notes"] + " Round61 pixels remain identical; independent second pass is still open."
        if sid == "p37":
            common["review_notes"] += " The two checker warnings are intentional literal bullet glyphs inside the original poll callout."
    review_rows.append(common)

ledger_path = ROOT / "out/combined/final-batches/batch-05-round12-output001-137-full-batch-review.csv"
write_csv(ledger_path, FIELDS, review_rows)

notes_rows = []
for index, slide in enumerate(RAW["slides"], start=1):
    note_page = slide.get("slideProperties", {}).get("notesPage", {})
    runs = []
    for element in note_page.get("pageElements", []):
        for item in element.get("shape", {}).get("text", {}).get("textElements", []):
            run = item.get("textRun")
            if run:
                runs.append(run)
    sizes = sorted({str(run.get("style", {}).get("fontSize", {}).get("magnitude", "inherited")) for run in runs})
    notes_rows.append({
        "output_slide": str(index),
        "native_slide_id": slide["objectId"],
        "api_revision": REVISION,
        "page_element_count": str(len(slide.get("pageElements", []))),
        "speaker_notes_object_id": note_page.get("notesProperties", {}).get("speakerNotesObjectId", ""),
        "speaker_notes_text_run_count": str(len(runs)),
        "speaker_notes_font_sizes_pt": ";".join(sizes),
        "order_check": "PASS" if slide["objectId"] == new_slides[index - 1]["slideId"] else "FAIL",
        "notes_check": "PASS" if sizes == ["9"] else "REVIEW",
    })
notes_path = ROOT / "out/combined/final-batches/batch-05-round12-native-order-notes-audit.csv"
write_csv(notes_path, list(notes_rows[0]), notes_rows)

print(json.dumps({
    "revision": REVISION,
    "slides": len(new_slides),
    "new_build_states": len(NEW_IDS),
    "unchanged_existing_slide_pngs": len(old_ids),
    "pdf_pages": PDF_PAGES,
    "pdf_bytes": PDF_BYTES,
    "pdf_sha256": PDF_SHA256,
    "review_ledger": str(ledger_path.relative_to(ROOT)),
    "source_map": str(MAP_PATH.relative_to(ROOT)),
    "native_order_notes_audit": str(notes_path.relative_to(ROOT)),
    "notes_all_9pt": all(row["notes_check"] == "PASS" for row in notes_rows),
}, indent=2))
