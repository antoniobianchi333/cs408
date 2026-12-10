#!/usr/bin/env python3
"""Update current Batch 5 Round 15 status in the project Markdown files."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
STAMP = "2026-12-10 08:43 EST (America/Indiana/Indianapolis)"
REVISION = "6-5v08DhJcO6pQ"
PDF = "154 pages, 3,337,755 bytes, SHA256 `ba5c4773e05e70a553a113682ef45988b2acf3bfb40efa75aa3c3b7cb13e3484`"
CORE = (
    f"Batch 5 remains WIP with 154 ordered slides at Slides API revision `{REVISION}`. "
    f"The fresh connected-API PDF has {PDF}, rendered at 120 dpi under "
    "`out/.build/wip-batch-05/round64-page19/api-render`. Round15 completes active-logic "
    "PDF page 19 / Keynote order 20 as ten cumulative states at outputs 115–124: the "
    "criteria By Bullet Group event, then the table header and rows C1–C8. Outputs "
    "115–123 are editable duplicates; native `p86` is the full source state at output "
    "124. All ten states were individually reviewed full-size against source/build order; "
    "the final state matches the exact source layout with minor font/rasterization "
    "differences and no added clipping or overlap. All 20 contact sheets covering all "
    "154 outputs were reviewed, and all 145 prior native slide IDs are PNG-byte-identical "
    "to Round14. Fresh API order and all 154 speaker-notes runs pass at 9 pt. The issue "
    "scan reports only the two intentional typed bullets on output 37. Source/build "
    "reconciliation, an independent full-batch second pass, native-package audit, "
    "acceptance, and rename remain open."
)
LINKS = (
    " See the [Round15 full-batch ledger](out/combined/final-batches/batch-05-round15-output001-154-full-batch-review.csv), "
    "[current 154-row source map](out/combined/final-batches/batch-05-wip-source-map.csv), "
    "[Round15 order/notes audit](out/combined/final-batches/batch-05-round15-native-order-notes-audit.csv), "
    "[ten-state review](out/combined/final-batches/batch-05-round15-page19-build-state-review.csv), "
    "[source comparison](out/combined/final-batches/batch-05-round15-page19-source-render-comparison.csv), "
    "and [Round15 Drive/render record](out/combined/GOOGLE_DRIVE_ACCESS.md#batch-5-round-15--active-page-19-ten-state-build-and-full-deck-review)."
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
        "*Updated 2026-12-10 08:15 EST (America/Indiana/Indianapolis).*",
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
        " The next sequence is active-logic PDF page 20 / Keynote order 21 / current "
        "output 125; inspect its decoded source chunks before selecting cumulative states.\n",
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
        "## Historical Batch 5 WIP status — Round 13 (superseded by the checkpoint above)",
        "## Historical Batch 5 WIP status — Round 14 (superseded by the checkpoint above)",
        1,
    )
    return replace_between(
        text,
        "**Ordered next steps:**",
        "\n\n## User-directed build and transition rule",
        "**Ordered next steps:** Continue Batch 5 source/build reconciliation at active-logic "
        "PDF page 20 / Keynote order 21 / current output 125. Decode and inspect the source "
        "build chunks before selecting cumulative states. Continue remaining meaningful "
        "source sequences and keep the 154-row map current. Then complete the independent "
        "full-batch second pass and native-package audit; the Round15 API PDF, slide order, "
        "and 9 pt notes audit passed. Accept and rename only after every gate passes, then "
        "proceed through Batches 6–16 in numerical order.\n",
    )


def update_conversion(text: str) -> str:
    return replace_between(
        text,
        "## Current checkpoint —",
        "### Batch 5 Round 14",
        "## Current checkpoint — " + STAMP + "\n\n"
        "Batches 1–4 are accepted. Batch 4 remains accepted with its complete Fall source "
        "map, 9 pt notes, full visual review, and independent second pass.\n\n"
        + CORE + " See the [Round15 full-batch ledger](final-batches/batch-05-round15-output001-154-full-batch-review.csv), "
        "[current 154-row map](final-batches/batch-05-wip-source-map.csv), "
        "[native order/notes audit](final-batches/batch-05-round15-native-order-notes-audit.csv), "
        "[page-19 ten-state review](final-batches/batch-05-round15-page19-build-state-review.csv), "
        "[source comparison](final-batches/batch-05-round15-page19-source-render-comparison.csv), "
        "[request generator](repair_batch05_round15_active_logic_page19_builds.py), and "
        "[review recorder](record_batch05_round15_page19_build_review.py). The next source "
        "sequence is active-logic PDF page 20 / Keynote order 21 / output 125.\n\n"
        "### Batch 5 Round 15 — active page 19 ten-state build and full-deck review\n\n"
        "Active-source PDF page 19 / Keynote order 20 has two ordered events: one By Bullet "
        "Group chunk for the criteria, then nine By Row chunks for the truth-table header "
        "and rows C1–C8. Nine revision-guarded editable copies of `p86` precede the original "
        "full state. Outputs 115–123 progress from the criteria to the header and successive "
        "rows C1–C7; output 124 / native `p86` adds C8 and is the complete state. The exact "
        "source grid and callout remain intact in later states. All ten were inspected "
        "full-size at 120 dpi against the decoded order; no added clipping or overlap was "
        "found. The complete state matches source page 19 with minor font/rasterization "
        "differences.\n\n"
        "Fresh API readback confirms 154 ordered slides at revision `6-5v08DhJcO6pQ`, "
        "outputs 115–124 in the expected order, and one 9 pt notes run on all 154 slides. "
        "The API PDF has 154 pages, 3,337,755 bytes, SHA256 "
        "`ba5c4773e05e70a553a113682ef45988b2acf3bfb40efa75aa3c3b7cb13e3484` as recorded "
        "in the full-batch ledger; all 154 outputs were screened across 20 contact sheets. "
        "All 145 prior native slide IDs match Round14 PNG-byte-for-byte. Batch 5 remains "
        "WIP while source/build reconciliation, an independent second pass, package audit, "
        "acceptance, and rename remain open.\n\n"
        "The first API PDF file reference was not materialized to a workspace path, so the "
        "Slides renderer used authenticated Google Drive API fetch with the bounded inline "
        "compatibility path. The receiver, PDF, renders, and contact sheets are under "
        "workspace `.build`; no curl, shell/network downloader, or `/tmp` file was used. "
        "See the [ten-state review](final-batches/batch-05-round15-page19-build-state-review.csv), "
        "[154-row ledger](final-batches/batch-05-round15-output001-154-full-batch-review.csv), "
        "[render delta](../.build/wip-batch-05/round64-page19/render-delta-by-native-slide-id.csv), "
        "[native order/notes audit](final-batches/batch-05-round15-native-order-notes-audit.csv), "
        "[current source map](final-batches/batch-05-wip-source-map.csv), and [source-page "
        "comparison](final-batches/batch-05-round15-page19-source-render-comparison.csv).\n\n",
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
        "second pass. " + CORE.replace("out/.build/", "../.build/") + " See the [Round15 ledger]"
        "(final-batches/batch-05-round15-output001-154-full-batch-review.csv), [current "
        "154-row map](final-batches/batch-05-wip-source-map.csv), [native order/notes audit]"
        "(final-batches/batch-05-round15-native-order-notes-audit.csv), and [ten-state "
        "review](final-batches/batch-05-round15-page19-build-state-review.csv).\n\n"
        "**Round15 current work:** Outputs 115–123 show the criteria group, table header, "
        "and rows C1–C7; output 124 / `p86` is the complete state with C8. Fresh API "
        "readback confirms 154 ordered slides and 9 pt notes throughout. The 154-page PDF "
        "was rendered and all 20 contact sheets were reviewed; the 145 pre-existing native "
        "slide images are byte-identical to Round14. The first export reference was not "
        "materialized, so authenticated Google Drive API fetch used the bounded inline "
        "compatibility path. All files remain under the workspace. No curl, shell/network "
        "downloader, or `/tmp` file was used. Batch 5 remains WIP pending source/build "
        "reconciliation, independent second pass, and native-package review. Next: "
        "active-logic PDF page 20 / Keynote order 21 / output 125.\n\n",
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
        + CORE + " The next source is active-logic PDF page 20 / Keynote order 21 / output "
        "125. See the [Round15 review ledger](final-batches/batch-05-round15-output001-154-full-batch-review.csv), "
        "[current 154-row map](final-batches/batch-05-wip-source-map.csv), and [ten-state "
        "page-19 review](final-batches/batch-05-round15-page19-build-state-review.csv).\n\n",
    )


edit("README.md", update_readme)
edit("out/MANUALLYCONVERT.md", update_manual)
edit("out/PLAN.md", update_plan)
edit("out/combined/SLIDE_CONVERSION.md", update_conversion)
edit("out/combined/GOOGLE_DRIVE_ACCESS.md", update_drive)
edit("out/combined/BATCH_BOUNDARIES.md", update_boundaries)
print("Updated current Batch 5 Round15 status in README, MANUALLYCONVERT, PLAN, SLIDE_CONVERSION, GOOGLE_DRIVE_ACCESS, and BATCH_BOUNDARIES.")
