**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual-fix estimate — Round 1952

**Checked:** 2026-12-31 19:43 EST / 2027-01-01 01:43 CET (America/Indiana/Indianapolis / Europe/Rome)
**Canonical WIP:** 237 slides, Google Slides API revision `vl2id6R6MuDtJQ`
**Current API PDF:** 237 pages, 6,972,629 bytes, SHA256 `1eee7cd08c31616c7526ae5e35006b87b112a8447511e390af5e1a3eda4c4bd6`

## Estimate

Best effort: **about 15–23 of 237 slides (6.3–9.7%) need visible layout or conversion fixes.** At least 15 are directly confirmed in this pass: outputs 82–96 have the same Original code panel in Arial 24 pt where the API-materialized editable source deck specifies Menlo 24 pt. The Slides API reads confirm the font-family difference on every state; the current API-exported glyphs are about 22.5 px high versus 27.9 px in the selected source PDF, and Arial is proportional while Menlo is monospaced. The code blocks remain readable, but the conversion has changed their typeface, width, and code alignment. Restore Menlo while retaining source-matched size, position, colors, and line numbering, then check the rendered panels.

The upper end allows up to eight more visual candidates elsewhere, carried forward from prior broad-deck screening as uncertainty, not eight observed defects. That means the estimate is evidence-based but not a complete count: only outputs 35–96 have been individually reviewed in the latest independent passes, and outputs 35–80 had no confirmed conversion-only defects. Other ranges still need equivalent source comparison.

## Evidence and method

- Re-read the live Slides API outline: 237 slides at revision `vl2id6R6MuDtJQ`. Outputs 82–89 are code-bearing Order 31 states and the selected Fall page-26 endpoint; outputs 90–96 are the Order 32 baseline plus six cumulative states for selected page 27.
- Exported the canonical deck through the connected Google Slides API. The retained API export is in `out/.build/wip-batch-06/round1945-independent-analysis/presentation.pdf`; it was rendered locally and inspected at 120 dpi.
- Compared source and API PDF font tables and text geometry. Selected source pages 26–27 embed `SourceCodePro-Regular`; the API PDF embeds Arial for these Original code panels. Native Slides API reads show Arial 24 pt on outputs 82–96 and matching panel geometry. Source glyph height is about 27.9 px and API glyph height about 22.5 px. This confirms a visible typeface substitution, not a mistaken point-size reading.
- Individually inspected outputs 81–96. Output 81 has only the explanation and no code panel. Outputs 82–96 each show the affected Original code panel. Mutant code panels are a separate, smaller design and are not included in these 15.
- Per-slide record: [outputs 81–96 review](batch-06-round1952-outputs081-096-current-review.csv). Current order and revision: [live source map](batch-06-wip-source-map.csv). Earlier review evidence: [outputs 35–49](batch-06-round1950-outputs035-049-current-review.csv), [50–64](batch-06-round1951-outputs050-064-current-review.csv), and [65–80](batch-06-round1951-outputs065-080-current-review.csv).

## Remaining work

Repair the 15 code panels through the Slides API using Menlo at the existing 24 pt and source-matched geometry. Export the deck again through the API, inspect outputs 82–96, and refresh the map to the new revision. Then continue the individual visual/source review outside outputs 35–96, plus source/build and original-note reconciliation, narration review, package/order QA, and independent acceptance. Batch 6 remains WIP.

No files were deleted.
