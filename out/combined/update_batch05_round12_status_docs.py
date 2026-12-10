#!/usr/bin/env python3
"""Update the current Batch 5 checkpoint in the project's working Markdown."""
from pathlib import Path

STAMP = "2026-12-10 07:17 EST (America/Indiana/Indianapolis)"
REVISION = "ru9ScPVTYPYcGQ"
PDF = "137 pages, 3,286,809 bytes, SHA256 `b2e2cf4f8fec8595fdd28fa343e081fe1cc79007b7e6b65bc64d6482cd0094bd`"
CORE = (
    f"Batch 5 remains WIP with 137 ordered slides at Slides API revision `{REVISION}`. "
    f"The fresh connected-API PDF has {PDF}, rendered at 120 dpi under "
    "`out/.build/wip-batch-05/round61-google-render/api-render`. Meaningful builds cover "
    "active-source PDF page 2 at outputs 69–75, page 9 at outputs 82–84, page 15 at "
    "outputs 90–97, and page 16 at outputs 98–104. Six editable page-16 states "
    "(outputs 98–103) precede native `p83`, the complete state at output 104. Round61 "
    "contact sheets cover all 137 outputs; all 131 pre-existing native slide IDs are "
    "PNG-byte-identical to Round60, and the six new page-16 states were individually "
    "inspected at full size against exact Fall page 16 and decoded source order. The "
    "Round12 native/order/notes audit confirms all 137 positions match the API order and "
    "every speaker-notes run is 9 pt. The updated 137-row source map and Round12 first-pass "
    "ledger are linked below. The page-15 source-authored callout overlap remains "
    "documented; output 37 has two intentional literal-bullet checker warnings inside its "
    "original poll callout. Remaining: reconcile other source builds, complete the "
    "independent full-batch second pass and native-package audit, then accept and rename "
    "only after all gates pass."
)


def replace_between(text, start, end, replacement):
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + replacement + text[j:]


def update(path, transform):
    file = Path(path)
    file.write_text(transform(file.read_text()))


def update_readme(text):
    text = text.replace(
        "*Updated 2026-12-10 06:56 EST (America/Indiana/Indianapolis).*",
        f"*Updated {STAMP}.*", 1)
    return replace_between(
        text,
        "**Batch 5 — active WIP:**",
        "\n\n**Historical Rounds 286–293:**",
        "**Batch 5 — active WIP:** " + CORE +
        " See the [Round12 first-pass ledger](out/combined/final-batches/batch-05-round12-output001-137-full-batch-review.csv), "
        "[137-row source map](out/combined/final-batches/batch-05-wip-source-map.csv), and "
        "[native order/notes audit](out/combined/final-batches/batch-05-round12-native-order-notes-audit.csv).\n",
    )


def update_manual(text):
    return replace_between(
        text,
        "## Current manual-export queue — 2026-12-10 06:56 EST (America/Indiana/Indianapolis)",
        "\n\nBatch 3 is accepted",
        "## Current manual-export queue — " + STAMP +
        "\nNo manual Keynote export is currently required. " + CORE +
        " See the [Round12 first-pass ledger](combined/final-batches/batch-05-round12-output001-137-full-batch-review.csv), "
        "[137-row source map](combined/final-batches/batch-05-wip-source-map.csv), and "
        "[native order/notes audit](combined/final-batches/batch-05-round12-native-order-notes-audit.csv). "
        "The connected Slides API and existing Fall PDFs are sufficient for current work. "
        "The next source sequence is active-logic PDF page 17 / Keynote order 18 / current "
        "output 105; four By Paragraph chunks imply five ordered static states.\n",
    )


def update_plan(text):
    text = replace_between(
        text,
        "**Current project checkpoint — 2026-12-10 06:56 EST (America/Indiana/Indianapolis):**",
        "\n\n**Cleanup —",
        "**Current project checkpoint — " + STAMP + ":** All 16 decks are in Drive. "
        "Batches 1–4 are accepted; Batches 5–16 remain WIP. " + CORE +
        " See the [Round12 first-pass ledger](combined/final-batches/batch-05-round12-output001-137-full-batch-review.csv), "
        "[137-row map](combined/final-batches/batch-05-wip-source-map.csv), and "
        "[native order/notes audit](combined/final-batches/batch-05-round12-native-order-notes-audit.csv).\n",
    )
    return replace_between(
        text,
        "**Ordered next steps:**",
        "\n\n## User-directed",
        "**Ordered next steps:** Continue Batch 5 source/build reconciliation, starting "
        "with active-logic PDF page 17 / Keynote order 18 at current output 105; its four "
        "By Paragraph chunks should become five ordered static states. Continue the other "
        "meaningful source sequences and update the map. Then complete the independent "
        "full-batch second pass and native-package audit; the current 137-slide API PDF, "
        "slide order, and 9 pt notes have passed. Accept and rename only after every gate "
        "passes. Then proceed through Batches 6–16 in numerical order.\n",
    )


def update_conversion(text):
    text = text.replace(
        "## Current checkpoint — 2026-12-10 06:56 EST (America/Indiana/Indianapolis)",
        "## Current checkpoint — " + STAMP, 1)
    details = (
        f"Batch 5 remains WIP with 137 ordered slides at Slides API revision `{REVISION}`. "
        f"Its fresh connected-API PDF has {PDF}, rendered at 120 dpi under "
        "`out/.build/wip-batch-05/round61-google-render/api-render`. The current build map "
        "covers source PDF pages 2, 9, 15, and 16 at outputs 69–75, 82–84, 90–97, and "
        "98–104. The 137-row Round12 ledger records a fresh full-deck first pass. Round61 "
        "contact sheets cover all 137 slides; the 131 existing IDs are byte-identical to "
        "Round60, and outputs 98–103 were individually inspected full-size against page 16 "
        "and source chunk order. Native readback confirms 137 ordered slides and 9 pt notes "
        "throughout. The page-15 source-authored callout overlap is retained and documented; "
        "output 37’s two bullet-glyph warnings are intentional. Source/build reconciliation, "
        "the independent second pass, package audit, acceptance, and rename remain open. "
        "See the [Round12 ledger](final-batches/batch-05-round12-output001-137-full-batch-review.csv), "
        "[137-row map](final-batches/batch-05-wip-source-map.csv), "
        "[native order/notes audit](final-batches/batch-05-round12-native-order-notes-audit.csv), "
        "[request generator](repair_batch05_round12_active_logic_page16_builds.py), and "
        "[review recorder](record_batch05_round12_active_logic_page16_build_review.py).\n\n"
        "### Batch 5 Round 61 — active page 16, seven-state build and full-deck first pass\n\n"
        "The source Keynote order 17 has one All-at-Once Observe callout followed by six "
        "By Paragraph chunks. Six editable copies of `p83` precede the complete source "
        "slide: output 98 shows the callout, output 99 adds Step 2, output 100 adds the "
        "Question 1 prompt, output 101 adds its formula continuation, outputs 102–103 add "
        "the two test assignments, and output 104 is the complete state with Question 2. "
        "All seven outputs 98–104 were individually inspected at 120 dpi; text and equations "
        "are legible, with no added clipping or overlap. The full 137-slide export is "
        "3,286,809 bytes, SHA256 `b2e2cf4f8fec8595fdd28fa343e081fe1cc79007b7e6b65bc64d6482cd0094bd`, "
        "at revision `ru9ScPVTYPYcGQ`. Round61 contact sheets cover all outputs; all 131 "
        "prior native IDs are byte-identical to Round60. The source map and native "
        "order/9 pt notes audit cover all 137 slides. This remains first-pass review only. "
        "Next: source PDF page 17 / Keynote order 18 / current output 105; four By Paragraph "
        "chunks imply five ordered states. The independent full-batch second pass, "
        "native-package audit, and acceptance remain open.\n"
    )
    return replace_between(
        text,
        "Batch 5 remains WIP with 131 ordered slides",
        "\n\n### Batch 5 Round 60",
        details,
    )


def update_drive(text):
    text = text.replace(
        "## Current access checkpoint — 2026-12-10 06:56 EST (America/Indiana/Indianapolis)",
        "## Current access checkpoint — " + STAMP, 1)
    drive = (
        "All 16 batch presentations plus STATUS and Pilots remain in the project root. "
        "Batches 1–4 are accepted; Batches 5–16 remain staged WIP. Batch 4 remains "
        "accepted at revision S5XiTW1_UhOf9g with its complete source map, full review, "
        "9 pt notes, and independent second pass. " + CORE +
        " See the [Round12 first-pass ledger](final-batches/batch-05-round12-output001-137-full-batch-review.csv), "
        "[137-row source map](final-batches/batch-05-wip-source-map.csv), and "
        "[native order/notes audit](final-batches/batch-05-round12-native-order-notes-audit.csv). "
        "The export/render helper returned a PDF reference without `workspace_path`; the "
        "same authenticated Drive fetch used `download_raw_file=true`, `include_base64=true`, "
        "and `raw_export_mime_type=application/pdf`, and the bundled Slides receiver streamed "
        "the PDF into the workspace. The PDF has 137 pages and was rendered at 120 dpi. "
        "No curl, shell/network downloader, or `/tmp` file was used.\n\n"
        "**Round12 current work:** Outputs 98–103 are the six newly added page-16 states "
        "and output 104 is the complete `p83` slide. All six new states were inspected "
        "individually; the remaining 131 native slide images match the Round60 review "
        "byte-for-byte. The map, 137-row first-pass ledger, order audit, and notes audit "
        "are current. Batch 5 remains WIP pending other source/build sequences, independent "
        "second pass, and package validation. The next source sequence is PDF page 17 / "
        "Keynote order 18 / current output 105.\n"
    )
    return replace_between(
        text,
        "All 16 batch presentations plus STATUS and Pilots remain in the project root.",
        "\n\nThe user-approved cleanup is complete",
        drive,
    )


update("README.md", update_readme)
update("out/MANUALLYCONVERT.md", update_manual)
update("out/PLAN.md", update_plan)
update("out/combined/SLIDE_CONVERSION.md", update_conversion)
update("out/combined/GOOGLE_DRIVE_ACCESS.md", update_drive)
print("updated README, MANUALLYCONVERT, PLAN, SLIDE_CONVERSION, and GOOGLE_DRIVE_ACCESS")
