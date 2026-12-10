#!/usr/bin/env python3
"""Update current Batch 5 Round 14 status in the project Markdown files."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
STAMP = "2026-12-10 08:15 EST (America/Indiana/Indianapolis)"
REVISION = "tyxwLbxuTOo-GQ"
PDF = "145 pages, 3,302,800 bytes, SHA256 `ae3297aeeae589222516a785bb74de23235a29b0a2e5025d596acacca2d8ba54`"
CORE = (
    f"Batch 5 remains WIP with 145 ordered slides at Slides API revision `{REVISION}`. "
    f"The fresh connected-API PDF has {PDF}, rendered at 120 dpi under "
    "`out/.build/wip-batch-05/round63-page18/api-render`. Round14 completes active-logic "
    "PDF page 18 / Keynote order 19 as six cumulative states at outputs 109–114: the "
    "predicate prompt, test-set question, example test set, and criteria A, B, then C. "
    "Outputs 109–113 are editable duplicates; native `p85` is the complete state at "
    "output 114. All six states were individually inspected against the exact source "
    "page and ordered chunks, with no added clipping or overlap. All 19 contact sheets "
    "covering all 145 outputs were reviewed; the 140 prior native slide IDs are PNG-byte-identical "
    "to Round13. Fresh API order and all 145 speaker-notes runs pass at 9 pt. "
    "Source/build reconciliation, an independent full-batch second pass, native-package "
    "audit, acceptance, and rename remain open."
)
LINKS = (
    " See the [Round14 full-batch ledger](out/combined/final-batches/batch-05-round14-output001-145-full-batch-review.csv), "
    "[current 145-row source map](out/combined/final-batches/batch-05-wip-source-map.csv), "
    "[Round14 order/notes audit](out/combined/final-batches/batch-05-round14-native-order-notes-audit.csv), "
    "[six-state review](out/combined/final-batches/batch-05-round14-page18-build-state-review.csv), "
    "and [Round14 Drive/render record](out/combined/GOOGLE_DRIVE_ACCESS.md#batch-5-round-14--active-page-18-six-state-build-and-full-deck-review)."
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
        "*Updated 2026-12-10 07:43 EST (America/Indiana/Indianapolis).*",
        f"*Updated {STAMP}.*", 1)
    return replace_between(
        text,
        "**Batch 5 — active WIP:**",
        "\n\n**Historical Rounds 286–293:**",
        "**Batch 5 — active WIP:** " + CORE + LINKS + "\n",
    )


def update_manual(text: str) -> str:
    return replace_between(
        text,
        "## Current manual-export queue —",
        "\n\nBatch 3 is accepted",
        "## Current manual-export queue — " + STAMP + "\n"
        "No manual Keynote export is currently required. " + CORE + LINKS.replace("out/", "") +
        " The page-18 comparison records minor font/rasterization differences. The next "
        "sequence is active-logic PDF page 19 / Keynote order 20 / current output 115; "
        "inspect its decoded source chunks before choosing the state count.\n",
    )


def update_plan(text: str) -> str:
    text = replace_between(
        text,
        "**Current project checkpoint —",
        "\n\n**Cleanup —",
        "**Current project checkpoint — " + STAMP + ":** All 16 decks are in Drive. "
        "Batches 1–4 are accepted; Batches 5–16 remain WIP. " + CORE + LINKS.replace("out/", "") + "\n",
    )
    text = text.replace(
        "## Current WIP status — Batch 5 active",
        "## Historical Batch 5 WIP status — Round 13 (superseded by the checkpoint above)",
        1,
    )
    return replace_between(
        text,
        "**Ordered next steps:**",
        "\n\n## User-directed build and transition rule",
        "**Ordered next steps:** Continue Batch 5 source/build reconciliation at active-logic "
        "PDF page 19 / Keynote order 20 / current output 115. Decode and inspect the source "
        "build chunks before choosing cumulative states. Continue the remaining meaningful "
        "source sequences and update the current map. Then complete the independent "
        "full-batch second pass and native-package audit; the Round14 145-slide API PDF, "
        "slide order, and 9 pt notes audit passed. Accept and rename only after every gate "
        "passes, then proceed through Batches 6–16 in numerical order.\n",
    )


def update_conversion(text: str) -> str:
    return replace_between(
        text,
        "## Current checkpoint —",
        "### Batch 5 Round 13",
        "## Current checkpoint — " + STAMP + "\n\n"
        "Batches 1–4 are accepted. Batch 4 remains accepted with its complete Fall source "
        "map, 9 pt notes, full visual review, and independent second pass.\n\n"
        + CORE + " See the [Round14 full-batch ledger](final-batches/batch-05-round14-output001-145-full-batch-review.csv), "
        "[current 145-row map](final-batches/batch-05-wip-source-map.csv), "
        "[native order/notes audit](final-batches/batch-05-round14-native-order-notes-audit.csv), "
        "[page-18 six-state review](final-batches/batch-05-round14-page18-build-state-review.csv), "
        "[request generator](repair_batch05_round14_active_logic_page18_builds.py), and "
        "[review recorder](record_batch05_round14_page18_build_review.py). The next source "
        "sequence is active-logic PDF page 19 / Keynote order 20 / output 115.\n\n"
        "### Batch 5 Round 14 — active page 18 six-state build and full-deck review\n\n"
        "Active-source PDF page 18 / Keynote order 19 contains one By Paragraph event with "
        "six chunks. Five revision-guarded native duplicates of `p85` precede the complete "
        "source slide: output 109 shows the predicate prompt; output 110 adds the test-set "
        "question; output 111 adds an example test set; outputs 112 and 113 add criteria A "
        "and B; output 114 / native `p85` adds criterion C and is the complete state. All "
        "six were inspected full-size against the exact source and ordered chunks. Each "
        "successive state shows the expected additions, with no added clipping or overlap; "
        "the final state matches the source layout and content with minor font/rasterization "
        "differences.\n\n"
        "The live API readback confirms 145 slides at revision `tyxwLbxuTOo-GQ`, outputs "
        "109–114 in the expected order, and one 9 pt speaker-notes run on all 145 slides. "
        "The fresh API PDF has 145 pages, 3,302,800 bytes, SHA256 "
        "`ae3297aeeae589222516a785bb74de23235a29b0a2e5025d596acacca2d8ba54`. It was "
        "rendered at 120 dpi; all 145 slides were screened across 19 contact sheets. All "
        "140 pre-existing native slide IDs match Round13 PNG-byte-for-byte. Batch 5 remains "
        "WIP; source/build reconciliation, independent second pass, package audit, "
        "acceptance, and rename remain open.\n\n"
        "The PDF was obtained through the connected Slides/Drive API and rendered under "
        "ignored workspace `.build`; no curl, shell/network downloader, or `/tmp` file was "
        "used. See the [six-state review](final-batches/batch-05-round14-page18-build-state-review.csv), "
        "[145-row ledger](final-batches/batch-05-round14-output001-145-full-batch-review.csv), "
        "[render delta](../.build/wip-batch-05/round63-page18/render-delta-by-native-slide-id.csv), "
        "[native order/notes audit](final-batches/batch-05-round14-native-order-notes-audit.csv), "
        "[current source map](final-batches/batch-05-wip-source-map.csv), and [source-page "
        "comparison](../.build/wip-batch-05/round63-page18/page18-source-render-comparison.csv).\n\n",
    )


def update_drive(text: str) -> str:
    return replace_between(
        text,
        "## Current access checkpoint —",
        "The user-approved cleanup is complete:",
        "## Current access checkpoint — " + STAMP + "\n\n"
        "All 16 batch presentations plus STATUS and Pilots remain in the project root. "
        "Batches 1–4 are accepted; Batches 5–16 remain staged WIP. Batch 4 remains "
        "accepted with its complete source map, full review, 9 pt notes, and independent "
        "second pass. " + CORE.replace("out/.build/", "../.build/") + " See the [Round14 ledger]"
        "(final-batches/batch-05-round14-output001-145-full-batch-review.csv), [current "
        "145-row map](final-batches/batch-05-wip-source-map.csv), [native order/notes audit]"
        "(final-batches/batch-05-round14-native-order-notes-audit.csv), and [six-state "
        "review](final-batches/batch-05-round14-page18-build-state-review.csv).\n\n"
        "**Round14 current work:** Outputs 109–113 show the predicate prompt, test-set "
        "question, example test set, and criteria A and B; output 114 / `p85` is the "
        "complete page-18 state with criterion C. Fresh API readback confirms 145 ordered "
        "slides and 9 pt notes throughout. The 145-page PDF was rendered and screened in "
        "19 contact sheets; all 140 pre-existing native slide images are byte-identical to "
        "Round13. The connected Slides/Drive APIs supplied the PDF; the renderer wrote all "
        "artifacts within the workspace. No curl, shell/network downloader, or `/tmp` file "
        "was used. Batch 5 remains WIP pending source/build reconciliation, independent "
        "second pass, and native-package review. Next: active-logic PDF page 19 / Keynote "
        "order 20 / output 115.\n\n",
    )


def update_boundaries(text: str) -> str:
    return replace_between(
        text,
        "## Current boundary and work status —",
        "Cleanup is complete:",
        "## Current boundary and work status — " + STAMP + "\n\n"
        "All 16 batch decks are present in Drive: Batches 1–4 are accepted; Batches 5–16 "
        "remain WIP. Batch 4 remains accepted after its complete 43-page Fall PDF map, "
        "44-slide API export, 9 pt notes, full visual review, and independent second pass. "
        + CORE + " The next source is "
        "active-logic PDF page 19 / Keynote order 20 / output 115. See the [Round14 review "
        "ledger](final-batches/batch-05-round14-output001-145-full-batch-review.csv), "
        "[current 145-row map](final-batches/batch-05-wip-source-map.csv), and [six-state "
        "page-18 review](final-batches/batch-05-round14-page18-build-state-review.csv).\n\n",
    )


edit("README.md", update_readme)
edit("out/MANUALLYCONVERT.md", update_manual)
edit("out/PLAN.md", update_plan)
edit("out/combined/SLIDE_CONVERSION.md", update_conversion)
edit("out/combined/GOOGLE_DRIVE_ACCESS.md", update_drive)
edit("out/combined/BATCH_BOUNDARIES.md", update_boundaries)
print("Updated current Batch 5 Round14 status in README, MANUALLYCONVERT, PLAN, SLIDE_CONVERSION, GOOGLE_DRIVE_ACCESS, and BATCH_BOUNDARIES.")
