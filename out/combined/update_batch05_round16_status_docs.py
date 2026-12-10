#!/usr/bin/env python3
"""Update Batch 5 Round16's active checkpoint across the project runbooks."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STAMP = "2026-12-10 09:43 EST (America/Indiana/Indianapolis)"
REVISION = "TokqlxrIEaByQg"
PDF = (
    "163 pages, 3,366,497 bytes, SHA256 "
    "`19ed0618a5126cad9e26ed08f7d911e28d042a9d4a69e31f7222751454b6a44e`"
)
CORE = (
    f"Batch 5 remains WIP with 163 ordered slides at Slides API revision `{REVISION}`. "
    f"The fresh connected-Drive-API PDF has {PDF} and was rendered at 120 dpi under "
    "`out/.build/wip-batch-05/round65-page20/api-render-page21-final`. Round16 completes "
    "active-logic PDF page 20 / Keynote order 21 as ten cumulative states at outputs "
    "125–134: the table header, rows C1–C8 in By Row order, then criteria A–C in the "
    "By Bullet Group event. Nine editable duplicates precede native `p87`, the complete "
    "state at output 134. The final state matches the exact source after restoring six "
    "bold/underline emphasis ranges. Static page 21 / Keynote order 22 is output 135 / "
    "native `p88`; its two horizontal lattice relations were corrected from `⊆` to `⊇` "
    "through the Slides API, with Noto Sans Symbols 64 pt preserved. The exact-source "
    "comparisons pass with minor font/rasterization differences and no added clipping or "
    "overlap. All 163 slides have one 9 pt speaker-notes run and fresh API order matches "
    "the 163-row map. The 21 contact sheets cover the full deck; outputs 129–136 were "
    "rechecked after both source repairs. Of the prior Round15 native slide IDs, 152 "
    "renders are byte-identical, 9 IDs are new, and `p87`/`p88` are source-corrected. "
    "The issue scan still reports only the two intentional typed bullets on output 37. "
    "The independent full-batch second pass, native-package audit, acceptance, and rename "
    "remain open."
)
ROUND16_LINKS = (
    " See the [Round16 full-batch ledger](final-batches/batch-05-round16-output001-163-full-batch-review.csv), "
    "[current 163-row source map](final-batches/batch-05-wip-source-map.csv), "
    "[order/notes audit](final-batches/batch-05-round16-native-order-notes-audit.csv), "
    "[page-20 state review](final-batches/batch-05-round16-page20-build-state-review.csv), "
    "[page-20 object map](final-batches/batch-05-round16-page20-build-object-map.csv), "
    "[page-20 emphasis audit](final-batches/batch-05-round16-page20-text-style-repair-audit.csv), "
    "[page-20 source comparison](final-batches/batch-05-round16-page20-source-render-comparison.csv), "
    "[page-21 source comparison](final-batches/batch-05-round16-page21-source-render-comparison.csv), "
    "[page-21 symbol repair audit](final-batches/batch-05-round16-page21-symbol-repair-audit.csv), "
    "[contact-sheet review](final-batches/batch-05-round16-contact-sheet-review.csv), and "
    "[API render delta](../.build/wip-batch-05/round65-page20/render-delta-by-native-slide-id.csv)."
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
        "*Updated 2026-12-10 08:43 EST (America/Indiana/Indianapolis).*",
        f"*Updated {STAMP}.*", 1)
    return replace_between(
        text,
        "**Batch 5 — active WIP:**",
        "\n\n**Historical Rounds 286–293:**",
        "**Batch 5 — active WIP:** " + CORE
        + ROUND16_LINKS.replace("final-batches/", "out/combined/final-batches/").replace("../.build/", "out/.build/") + "\n",
    )


def update_manual(text: str) -> str:
    return replace_between(
        text,
        "## Current manual-export queue —",
        "\n\nBatch 3 is accepted",
        "## Current manual-export queue — " + STAMP + "\n"
        "No manual Keynote export is currently required. " + CORE.replace("out/.build/", ".build/")
        + ROUND16_LINKS.replace("final-batches/", "combined/final-batches/").replace("../.build/", ".build/")
        + " Next: inspect active-logic PDF page 22 / Keynote order 23 / current output 136 "
        "and its decoded build sequence before deciding whether it needs one or more "
        "static states.\n",
    )


def update_plan(text: str) -> str:
    text = replace_between(
        text,
        "**Current project checkpoint —",
        "\n\n**Cleanup —",
        "**Current project checkpoint — " + STAMP + ":** All 16 decks are in Drive. "
        "Batches 1–4 are accepted; Batches 5–16 remain WIP. " + CORE.replace("out/.build/", ".build/")
        + ROUND16_LINKS.replace("final-batches/", "combined/final-batches/").replace("../.build/", ".build/") + "\n",
    )
    return replace_between(
        text,
        "**Ordered next steps:**",
        "\n\n## User-directed build and transition rule",
        "**Ordered next steps:** Continue Batch 5 at active-logic PDF page 22 / Keynote "
        "order 23 / output 136. Decode its source build chunks before choosing cumulative "
        "states; page 21 / order 22 / output 135 was static and is now source-correct. "
        "Continue the source/build reconciliation and update the 163-row map as work "
        "progresses. Then complete the independent full-batch second pass and native-package "
        "audit. Accept and rename only after every gate passes, then proceed through "
        "Batches 6–16 in numerical order.\n",
    )


def update_conversion(text: str) -> str:
    checkpoint = (
        "## Current checkpoint — " + STAMP + "\n\n"
        "Batches 1–4 are accepted. Batch 4 remains accepted with its complete Fall source "
        "map, 9 pt notes, full visual review, and independent second pass.\n\n"
        + CORE.replace("out/.build/", "../.build/") + " See the [Round16 full-batch ledger](final-batches/batch-05-round16-output001-163-full-batch-review.csv), "
        "[current 163-row map](final-batches/batch-05-wip-source-map.csv), "
        "[order/notes audit](final-batches/batch-05-round16-native-order-notes-audit.csv), "
        "[page-20 ten-state review](final-batches/batch-05-round16-page20-build-state-review.csv), "
        "[page-20 object map](final-batches/batch-05-round16-page20-build-object-map.csv), "
        "[page-20 emphasis audit](final-batches/batch-05-round16-page20-text-style-repair-audit.csv), "
        "[page-21 static review](final-batches/batch-05-round16-page21-source-render-comparison.csv), "
        "[page-21 symbol repair audit](final-batches/batch-05-round16-page21-symbol-repair-audit.csv), "
        "and [current render delta](../.build/wip-batch-05/round65-page20/render-delta-by-native-slide-id.csv). "
        "Next: inspect active-logic PDF page 22 / Keynote order 23 / output 136.\n\n"
        "### Batch 5 Round 16 — active page 20 build, page 21 repair, and full-deck review\n\n"
        "Active-source PDF page 20 / Keynote order 21 contains nine By Row chunks followed "
        "by one By Bullet Group chunk. Outputs 125–133 reveal the table header and rows "
        "C1–C8; output 134 / native `p87` reveals criteria A–C and is the complete source "
        "state. Six revision-guarded text-style updates restore the source's bold and "
        "underlined criteria labels and emphasized phrases. Full-size 120 dpi comparison "
        "with exact source page 20 passes; only minor font/rasterization differences remain.\n\n"
        "Static source page 21 / Keynote order 22 is output 135 / native `p88`; source "
        "build audit reports no decoded builds or transition. The current API render had "
        "the two horizontal lattice relations facing the wrong direction. Revision-guarded "
        "Slides API text replacements corrected them from `⊆` to `⊇`, and live readback "
        "confirms both are Noto Sans Symbols 64 pt. Full-size side-by-side comparison to "
        "source page 21 passes with no added clipping or overlap.\n\n"
        "Fresh Slides API readback confirms 163 ordered slides at revision `TokqlxrIEaByQg`, "
        "with one 9 pt speaker-notes run on every slide. The 163-page API PDF is 3,366,497 "
        "bytes, SHA256 `19ed0618a5126cad9e26ed08f7d911e28d042a9d4a69e31f7222751454b6a44e`. "
        "The complete deck was rendered at 120 dpi. All 21 contact sheets are accounted "
        "for; sheet 17 was rechecked after the page 20 and 21 repairs, and all other sheets "
        "match the already reviewed images. Against Round15, 152 existing renders are "
        "byte-identical, 9 IDs are new, and `p87`/`p88` are changed by the source repairs. "
        "The current issue scan still reports only the two intentional typed bullets on "
        "output 37. Batch 5 remains WIP: the independent full-batch second pass, native "
        "package audit, source/build reconciliation, acceptance, and rename remain open.\n\n"
        "The export helper returned a Drive file reference without a workspace path or "
        "inline fallback. The fresh PDF was therefore fetched through the connected Drive "
        "API with inline content and materialized by the Slides receiver under workspace "
        "`.build`; no curl, shell/network downloader, or `/tmp` path was used. See the "
        "[full-batch ledger](final-batches/batch-05-round16-output001-163-full-batch-review.csv), "
        "[page-20 state review](final-batches/batch-05-round16-page20-build-state-review.csv), "
        "[page-20 source comparison](final-batches/batch-05-round16-page20-source-render-comparison.csv), "
        "[page-21 source comparison](final-batches/batch-05-round16-page21-source-render-comparison.csv), "
        "[symbol repair audit](final-batches/batch-05-round16-page21-symbol-repair-audit.csv), "
        "[order/notes audit](final-batches/batch-05-round16-native-order-notes-audit.csv), "
        "[current source map](final-batches/batch-05-wip-source-map.csv), and [render delta]"
        "(../.build/wip-batch-05/round65-page20/render-delta-by-native-slide-id.csv).\n\n"
        "### Batch 5 Round 15 — active page 19 ten-state build and full-deck review\n\n"
        "Active-source PDF page 19 / Keynote order 20 has two ordered events: one By Bullet "
        "Group chunk for the criteria, then nine By Row chunks for the truth-table header "
        "and rows C1–C8. Nine revision-guarded editable copies of `p86` precede the original "
        "full state. Outputs 115–123 progress from the criteria through the header and rows "
        "C1–C7; output 124 / native `p86` adds C8 and is complete. All ten states were "
        "reviewed at 120 dpi against the decoded order, with no added clipping or overlap.\n\n"
        "The live API readback confirmed 154 ordered slides at revision `6-5v08DhJcO6pQ`, "
        "and all 154 speaker-notes runs were 9 pt. The fresh connected-API PDF has 154 "
        "pages, 3,337,755 bytes, SHA256 "
        "`ba5c4773e05e70a553a113682ef45988b2acf3bfb40efa75aa3c3b7cb13e3484`. All 20 "
        "contact sheets were reviewed and all 145 prior native IDs were PNG-byte-identical "
        "to Round14. The export helper returned a reference without a workspace path, so "
        "authenticated Drive API fetch used the bounded inline compatibility path and the "
        "Slides receiver wrote the PDF under workspace `.build`. No curl, shell/network "
        "downloader, or `/tmp` file was used. See the [Round15 ten-state review]"
        "(final-batches/batch-05-round15-page19-build-state-review.csv), [154-row ledger]"
        "(final-batches/batch-05-round15-output001-154-full-batch-review.csv), [order/notes audit]"
        "(final-batches/batch-05-round15-native-order-notes-audit.csv), and [source comparison]"
        "(final-batches/batch-05-round15-page19-source-render-comparison.csv).\n\n"
    )
    return replace_between(text, "## Current checkpoint —", "### Batch 5 Round 14", checkpoint)


def update_drive(text: str) -> str:
    return replace_between(
        text,
        "## Current access checkpoint —",
        "The user-approved cleanup is complete:",
        "## Current access checkpoint — " + STAMP + "\n\n"
        "All 16 batch presentations plus STATUS and Pilots remain in the project root. "
        "Batches 1–4 are accepted; Batches 5–16 remain staged WIP. Batch 4 remains "
        "accepted with its complete source map, full review, 9 pt notes, and independent "
        "second pass. " + CORE.replace("out/.build/", "../.build/") + "\n\n"
        "**Round16 current work:** Outputs 125–134 are the ten cumulative states for active-logic "
        "page 20 / order 21. Output 135 / `p88` is static page 21 / order 22; two source-mismatched "
        "relations were repaired through revision-guarded Slides API updates and confirmed in a "
        "fresh full-size API render. The current 163-row map, API order, notes audit, and 21-sheet "
        "render review are under the workspace. The API export used connected Drive fetch and the "
        "workspace receiver after the standard export helper returned an unmaterialized reference. "
        "No curl, shell/network downloader, or `/tmp` file was used. See the [Round16 ledger]"
        "(final-batches/batch-05-round16-output001-163-full-batch-review.csv), [current map]"
        "(final-batches/batch-05-wip-source-map.csv), [order/notes audit]"
        "(final-batches/batch-05-round16-native-order-notes-audit.csv), [page-20 state review]"
        "(final-batches/batch-05-round16-page20-build-state-review.csv), [page-21 source comparison]"
        "(final-batches/batch-05-round16-page21-source-render-comparison.csv), and [symbol repair audit]"
        "(final-batches/batch-05-round16-page21-symbol-repair-audit.csv). Next: inspect active-logic "
        "page 22 / order 23 / output 136.\n\n",
    )


def update_boundaries(text: str) -> str:
    return replace_between(
        text,
        "## Current boundary and work status —",
        "Cleanup is complete:",
        "## Current boundary and work status — " + STAMP + "\n\n"
        "All 16 batch decks are present in Drive: Batches 1–4 are accepted; Batches 5–16 "
        "remain WIP. Batch 4 remains accepted after its complete 43-page source map, 44-slide "
        "API export, 9 pt notes, full visual review, and independent second pass. "
        + CORE.replace("out/.build/", "../.build/") + " "
        "Round16's source/build review covers page 20 / order 21 / outputs 125–134 and static "
        "page 21 / order 22 / output 135. The two page-21 lattice relations now match source. "
        "Next is page 22 / order 23 / output 136. See the [Round16 full-batch ledger]"
        "(final-batches/batch-05-round16-output001-163-full-batch-review.csv), [current 163-row map]"
        "(final-batches/batch-05-wip-source-map.csv), [page-20 ten-state review]"
        "(final-batches/batch-05-round16-page20-build-state-review.csv), and [page-21 source comparison]"
        "(final-batches/batch-05-round16-page21-source-render-comparison.csv).\n\n",
    )


for name, transform in [
    ("README.md", update_readme),
    ("out/MANUALLYCONVERT.md", update_manual),
    ("out/PLAN.md", update_plan),
    ("out/combined/SLIDE_CONVERSION.md", update_conversion),
    ("out/combined/GOOGLE_DRIVE_ACCESS.md", update_drive),
    ("out/combined/BATCH_BOUNDARIES.md", update_boundaries),
]:
    edit(name, transform)

print("Updated Batch 5 Round16 status in README, MANUALLYCONVERT, PLAN, SLIDE_CONVERSION, GOOGLE_DRIVE_ACCESS, and BATCH_BOUNDARIES.")
