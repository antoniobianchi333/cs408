**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual-fix estimate — corrected Round 1958 review

**Checked:** 2026-12-31 21:16 EST / 2027-01-01 03:16 CET (America/Indiana/Indianapolis / Europe/Rome)
**Canonical WIP:** 237 slides, live Google Slides API revision `qmQUJKHthTltjA`
**API exports:** the 237-page baseline PDF is 6,972,650 bytes, SHA256 `d69d6f83d1f7936fea1197ac102ef0f3fbf6b9bff791db1749384e2642ecbc1c`. A fresh API export after the Source Code Pro experiment is retained in `out/.build/wip-batch-06/round1960-current-api-typography-review/presentation.pdf` (237 pages; 6,972,662 bytes; SHA256 `9d7089475e38ab46a18afb62ae97b998bf507af2a79881f92b3f9c9437eef4f0`). The verified Arial restoration export in `out/.build/wip-batch-06/round1961-output82-font-rollback-review/presentation.pdf` is byte-identical to the baseline export (237 pages; 6,972,650 bytes; SHA256 `d69d6f83d1f7936fea1197ac102ef0f3fbf6b9bff791db1749384e2642ecbc1c`).

## Estimate

Best effort for visible layout and source-fidelity fixes: **about 15–23 of 237 slides (6.3–9.7%)**. Outputs 82–96 (15 slides) have source typography mismatch in their Original code panels: proportional Arial in place of monospaced Source Code Pro/Menlo at the same 24 pt. Only output 82 clearly lacks the syntax colors. Outputs 83–96 already retain syntax colors, so their issue is the typeface/spacing fidelity, not missing syntax coloring. The top of the range carries up to eight uncertain candidates from the earlier broad-deck screen; they are not confirmed defects.

This is a visual/layout estimate, not a completion percentage. Narration quality, exact original-note preservation, source/build chronology, package/order QA, and acceptance are separate open gates.

## Confirmed evidence

- The current native Slides API outline was read directly: title “CS408 Batch 6 - WIP - needs fixes,” 237 slides, revision `cNtqxFV-qETzEg`.
- A fresh 237-page Google Slides API export was rendered locally. Outputs 82–96 were screened at 120 dpi, with full-size comparison on representative baseline and endpoint states and an overview of every state. These are Order 31 and Order 32 progressive code examples.
- The editable source PPTX specifies Menlo-Regular 24 pt with syntax-colored runs, and the selected source PDF embeds SourceCodePro-Regular. In the API export, output 82's Original code panel is Arial 24 pt and gray; outputs 83–96 show colored runs but use Arial 24 pt and proportional spacing. All 15 panels therefore have source typography/spacing mismatch; only output 82 has a confirmed missing-color defect. Outputs 82–88 are Order 31 states, output 89 is its selected-page endpoint, and outputs 90–96 are Order 32 baseline/reveal states ending at selected page 27.
- The source deck used for comparison is `out/.build/wip-batch-06/round1388-order22-source-pptx/10-408st-mutation-testing.pptx`; its editable slides 31–32 specify Menlo-Regular in the Original panels. The exact selected Fall PDF pages 26–27 visibly retain the syntax-colored monospaced Original panels. The current API render and source renders are retained in `out/.build/wip-batch-06/round1958-final-independent-review/`.
- After the baseline review, a revision-guarded one-slide API experiment changed the ten code-line objects on output 82 to Source Code Pro 24 pt. A fresh connected export and render at `out/.build/wip-batch-06/round1960-current-api-typography-review/` shows overlapping and wrapped lines at output 82. The change was rolled back through the Slides API at revision `qmQUJKHthTltjA`: all ten line objects are Arial again, transforms and text were preserved, and a fresh 120 dpi API-exported page 82 is readable and matches the baseline. Output 82 still has gray code and no monospaced spacing, so the source-fidelity fix remains open.
- The immediately preceding independent screen individually checked outputs 35–80 and found zero confirmed conversion-only defects. Its upper allowance of eight remains uncertainty for the rest of the deck, not an observed issue count.

Per-slide evidence: [outputs 82–96, Round 1958](batch-06-round1958-outputs082-096-current-review.csv). Current order and IDs: [live source map](batch-06-wip-source-map.csv). Earlier adjacent checks: [outputs 35–49](batch-06-round1950-outputs035-049-current-review.csv), [outputs 50–64](batch-06-round1951-outputs050-064-current-review.csv), and [outputs 65–80](batch-06-round1951-outputs065-080-current-review.csv).

Batch 6 remains WIP. The one-slide experiment is incomplete and unverified. Do not count it as a finished repair. Reconcile output 82's ten API text objects with source PPTX line/run boundaries; compare rendered output against source before deciding the native run-edit method. Then review the uncertain slides and refresh this estimate.

No files were deleted.
