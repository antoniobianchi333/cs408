#!/usr/bin/env python3
"""Update current Batch 5 Round 13 status in the project Markdown files."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
STAMP = "2026-12-10 07:43 EST (America/Indiana/Indianapolis)"
REVISION = "u60giBn-mCcffQ"
PDF = "140 pages, 3,292,894 bytes, SHA256 `677ace8d628f618660e48a0f2f4c5802d8be4c9f8a5f177bde2704b80ccbe787`"
CORE = (
    f"Batch 5 remains WIP with 140 ordered slides at Slides API revision `{REVISION}`. "
    f"The fresh connected-API PDF has {PDF}, rendered at 120 dpi under "
    "`out/.build/wip-batch-05/round62-page17/api-render`. Round13 expands active-source "
    "PDF page 17 / Keynote order 18 into four cumulative states at outputs 105–108: the "
    "introductory clause-coverage statement, then criteria A, B, and C. Outputs 105–107 "
    "are editable duplicates; native `p84` remains the complete final state at output 108. "
    "All four were inspected full-size against the exact source page and decoded chunk "
    "order; no added clipping or overlap was found. The all-deck 12-sheet contact scan "
    "covers all 140 outputs, and all 137 prior native slide IDs are PNG-byte-identical to "
    "Round61. Fresh API order and all 140 speaker-notes runs pass at 9 pt. The issue "
    "checker reports only the two intentional typed bullets in the original poll callout "
    "on output 37. The source-authored callout overlap on page 15 remains documented. "
    "Source/build reconciliation, an independent full-batch second pass, native-package "
    "audit, acceptance, and rename remain open."
)
LINKS_README = (
    " See the [Round13 full-batch ledger](out/combined/final-batches/batch-05-round13-output001-140-full-batch-review.csv), "
    "[current 140-row source map](out/combined/final-batches/batch-05-wip-source-map.csv), "
    "[Round13 order/notes audit](out/combined/final-batches/batch-05-round13-native-order-notes-audit.csv), "
    "[four-state review](out/combined/final-batches/batch-05-round13-page17-build-state-review.csv), "
    "and [Round13 Drive/render record](out/combined/GOOGLE_DRIVE_ACCESS.md#batch-5-round-13--active-page-17-build-and-full-deck-first-pass)."
)


def replace_between(text: str, start: str, end: str, replacement: str) -> str:
    i = text.index(start)
    j = text.index(end, i)
    return text[:i] + replacement + text[j:]


def edit(relative: str, transform) -> None:
    path = ROOT / relative
    path.write_text(transform(path.read_text(encoding="utf-8")), encoding="utf-8")


def update_readme(text: str) -> str:
    text = text.replace(
        "*Updated 2026-12-10 07:17 EST (America/Indiana/Indianapolis).*",
        f"*Updated {STAMP}.*", 1)
    return replace_between(
        text,
        "**Batch 5 — active WIP:**",
        "\n\n**Historical Rounds 286–293:**",
        "**Batch 5 — active WIP:** " + CORE + LINKS_README + "\n",
    )


def update_manual(text: str) -> str:
    return replace_between(
        text,
        "## Current manual-export queue — 2026-12-10 07:17 EST (America/Indiana/Indianapolis)",
        "\n\nBatch 3 is accepted",
        "## Current manual-export queue — " + STAMP + "\n"
        "No manual Keynote export is currently required. " + CORE + LINKS_README.replace("out/", "") +
        " The first source page-17 visual comparison records minor font/rasterization "
        "differences. The next sequence is active-logic PDF page 18 / Keynote order 19 / "
        "current output 109; inspect its decoded source chunks before selecting the state count.\n",
    )


def update_plan(text: str) -> str:
    text = replace_between(
        text,
        "**Current project checkpoint — 2026-12-10 07:17 EST (America/Indiana/Indianapolis):**",
        "\n\n**Cleanup —",
        "**Current project checkpoint — " + STAMP + ":** All 16 decks are in Drive. "
        "Batches 1–4 are accepted; Batches 5–16 remain WIP. " + CORE + LINKS_README.replace("out/", "") + "\n",
    )
    text = text.replace(
        "## Current WIP status — Batch 5 active",
        "## Historical Batch 5 WIP status — Round 60 (superseded by the checkpoint above)",
        1,
    )
    return replace_between(
        text,
        "**Ordered next steps:**",
        "\n\n## User-directed build and transition rule",
        "**Ordered next steps:** Continue Batch 5 source/build reconciliation at active-logic "
        "PDF page 18 / Keynote order 19 / current output 109. Decode and inspect the source "
        "build chunks before choosing cumulative states. Continue the remaining meaningful "
        "source sequences and update the current map. Then complete the independent "
        "full-batch second pass and native-package audit; the Round13 140-slide API PDF, "
        "slide order, and 9 pt notes audit passed. Accept and rename only after every gate "
        "passes, then proceed through Batches 6–16 in numerical order.\n",
    )


def update_conversion(text: str) -> str:
    return replace_between(
        text,
        "## Current checkpoint — 2026-12-10 07:17 EST (America/Indiana/Indianapolis)",
        "### Batch 5 Round 61",
        "## Current checkpoint — " + STAMP + "\n\n"
        "Batches 1–4 are accepted. Batch 4 remains accepted with its complete Fall source "
        "map, 9 pt notes, full visual review, and independent second pass.\n\n"
        + CORE + " See the [Round13 full-batch ledger](final-batches/batch-05-round13-output001-140-full-batch-review.csv), "
        "[current 140-row map](final-batches/batch-05-wip-source-map.csv), "
        "[native order/notes audit](final-batches/batch-05-round13-native-order-notes-audit.csv), "
        "[page-17 four-state review](final-batches/batch-05-round13-page17-build-state-review.csv), "
        "[request generator](repair_batch05_round13_active_logic_page17_builds.py), and "
        "[review recorder](record_batch05_round13_page17_build_review.py). The next source "
        "sequence is active-logic PDF page 18 / Keynote order 19 / output 109.\n\n"
        "### Batch 5 Round 13 — active page 17 four-state build and full-deck first pass\n\n"
        "Active-source PDF page 17 / Keynote order 18 contains one By Paragraph event with "
        "four chunks. Three revision-guarded native duplicates of `p84` precede the complete "
        "source slide: output 105 shows the introductory statement; output 106 adds criterion "
        "A; output 107 adds criterion B; and output 108 / native `p84` adds criterion C and "
        "is the complete state. The source-object groups and order were read from Keynote and "
        "confirmed against live Slides API page elements. All four states were inspected "
        "full-size at 120 dpi. The final state matches source page 17 in content, emphasis, "
        "and layout, with minor font/rasterization differences and no added clipping or "
        "overlap.\n\n"
        "The live API readback confirms 140 slides at revision `u60giBn-mCcffQ`, outputs "
        "105–108 in the expected order, and one 9 pt speaker-notes run on all 140 slides. "
        "The fresh API PDF has 140 pages, 3,292,894 bytes, SHA256 "
        "`677ace8d628f618660e48a0f2f4c5802d8be4c9f8a5f177bde2704b80ccbe787`. It was "
        "rendered at 120 dpi; all 140 slides were screened in 12 contact sheets. All 137 "
        "pre-existing native slide IDs match Round61 PNG-byte-for-byte. The issue checker "
        "reports two intentional literal-bullet warnings on output 37. Batch 5 remains WIP; "
        "source/build reconciliation, independent second pass, package audit, acceptance, "
        "and rename remain open.\n\n"
        "The export helper first received a streamed PDF reference without a workspace path. "
        "The connected Drive API fetch used the bounded inline compatibility path and the "
        "Slides receiver wrote the PDF under ignored `.build`; a long `pdftoppm` render "
        "finished in its workspace command session and was validated as 140 pages. No "
        "curl, shell/network downloader, or `/tmp` file was used. See the [four-state review]"
        "(final-batches/batch-05-round13-page17-build-state-review.csv), [140-row ledger]"
        "(final-batches/batch-05-round13-output001-140-full-batch-review.csv), [render delta]"
        "(../.build/wip-batch-05/round62-page17/render-delta-by-native-slide-id.csv), "
        "[native order/notes audit](final-batches/batch-05-round13-native-order-notes-audit.csv), "
        "[current source map](final-batches/batch-05-wip-source-map.csv), and [source-page "
        "comparison](../.build/wip-batch-05/round62-page17/page17-source-render-comparison.csv).\n\n",
    )


def update_drive(text: str) -> str:
    return replace_between(
        text,
        "## Current access checkpoint — 2026-12-10 07:17 EST (America/Indiana/Indianapolis)",
        "The user-approved cleanup is complete:",
        "## Current access checkpoint — " + STAMP + "\n\n"
        "All 16 batch presentations plus STATUS and Pilots remain in the project root. "
        "Batches 1–4 are accepted; Batches 5–16 remain staged WIP. Batch 4 remains "
        "accepted with its complete source map, full review, 9 pt notes, and independent "
        "second pass. " + CORE.replace("out/.build/", "../.build/") + " See the [Round13 ledger]"
        "(final-batches/batch-05-round13-output001-140-full-batch-review.csv), [current "
        "140-row map](final-batches/batch-05-wip-source-map.csv), [native order/notes audit]"
        "(final-batches/batch-05-round13-native-order-notes-audit.csv), and [four-state "
        "review](final-batches/batch-05-round13-page17-build-state-review.csv).\n\n"
        "**Round13 current work:** Outputs 105–107 show the introductory statement, then "
        "criteria A and B; output 108 / `p84` is the complete page-17 state with criterion C. "
        "Fresh API readback confirms 140 ordered slides and 9 pt notes throughout. The "
        "140-page PDF was rendered and scanned in 12 contact sheets; the 137 pre-existing "
        "native slide images are byte-identical to Round61. The API export initially returned "
        "a file reference without a workspace path; authenticated Drive fetch with "
        "`download_raw_file=true`, `include_base64=true`, and "
        "`raw_export_mime_type=application/pdf`, plus the bundled Slides receiver, wrote it "
        "inside the workspace. No curl, shell/network downloader, or `/tmp` file was used. "
        "Batch 5 remains WIP pending remaining source/build reconciliation, independent "
        "second pass, and native-package review. Next: active-logic PDF page 18 / Keynote "
        "order 19 / output 109.\n\n",
    )


edit("README.md", update_readme)
edit("out/MANUALLYCONVERT.md", update_manual)
edit("out/PLAN.md", update_plan)
edit("out/combined/SLIDE_CONVERSION.md", update_conversion)
edit("out/combined/GOOGLE_DRIVE_ACCESS.md", update_drive)
print("Updated current Batch 5 Round13 status in README, MANUALLYCONVERT, PLAN, SLIDE_CONVERSION, and GOOGLE_DRIVE_ACCESS.")
