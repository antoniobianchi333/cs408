# Manual Keynote PDF exports

**Last checked:** 2026-12-01 13:45 Indianapolis, after the Round 174 documentation coherence pass. The same full WIP has 176 slides at revision `NWh5i7q4plPKTQ`; its fresh Google PDF has 176 pages, 7,269,165 bytes, SHA256 `16363e78397d6640eb2193c48e4a22e3d331044c933a985af7d4d8dcb33a77c7`. Outputs 170–178 / WIP pages 52–60 are integrated and focused-reviewed. Round 174 expands Input Space Keynote slide 9 into nine ordered cumulative states; editable text/callouts and native line arrows are retained, the empty trailing paragraph bullets are removed, and all 176 slides pass the 9 pt note audit. Its [review map](combined/final-batches/batch-02-round174-slide09-review.csv), [repair generator](combined/repair_batch02_round174_slide09_native.py), and [runbook entry](combined/SLIDE_CONVERSION.md#round-174--input-space-page-9-outputs-170-178) record the state map and source comparison. Pages 52–60 were rendered at 150 dpi against exact Fall PDF page 9 and the Round 112 build pilot. The native solid-arrow texture difference from the hand-drawn source is recorded. The complete source/build map has 356 rows and outputs through 178 integrated; 178 planned output rows remain. The complete-deck Input Space PDF remains requested as a last resort to resolve output 298 / WIP page 107 / Fall page 36, which contains four editable examples absent from the available PDF. Export the complete Input Space deck in original order; do not request selected pages. Full-deck review, map/order validation, and Batch 2 acceptance remain open. Continue at output 179 / WIP page 61 / Fall PDF page 10 / Keynote slide 10. The selected Fall PDF ends at page 52 and the final map ends at output 356; the earlier output-357 pointer was invalid.

The Test Anatomy Fall PDF has the same
37-page span as the Keynote but predates a later Keynote update; use it as a
documented comparison reference while checking the newer source delta. The
Input Space slide 37 discrepancy meets the manual-export condition: available
PDF and local rendering methods were tried, but no exact-revision PDF was
produced.

**Keep-going rule:** a missing manual export is a reference task, not a reason
to stop the project. No reason is a good reason to stop before all 16 batches
are accepted; continue independent work and return to the source when it is
needed.

Use this list only as a last resort, after checking exact-revision PDFs already in the repository and trying documented conversion/rendering methods. If a manual export becomes necessary, export the complete `.key` deck to PDF and preserve original slide order. Never request a partial source deck or split a topic for export.

Batch 1 is accepted. Its 272 source/build output rows are present in the native deck and map. The R56b full-page review compared the fresh Google export with the Fall Introduction and Fault/Error PDFs. Those PDFs also supplied source vector layers for Fault/Error build repairs and the source image for page 36. Intermediate animation states were assessed using decoded Keynote build order where the PDFs show only the final state. No source-page or reference gap required a manual export.

The active Batch 2 sources have local full-deck PDFs. Test Anatomy's 37-page PDF is dated earlier than its latest Keynote; compare the entire deck, identify the newer content/build delta, and document the limit. Input Space Partitioning has a complete 52-page Fall PDF. Other batches still have selected Fall Keynotes without matching full-deck PDFs. Resolve each gap only when its batch becomes active, using exact-revision local PDFs or another documented reference first. Add a deck here only after those options fail. See the [PDF coverage audit](combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Keynote files to export

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 149 compared the current WIP's source-slide-37 page (WIP page 107) with exact Fall PDF page 36. The PDF shows the triangle table but omits the four example values present in the selected Keynote content and native editable WIP objects. Page 37 of the PDF contains a separate seven-value list. The local `libreoffice --headless --convert-to pdf` attempt produced no PDF, so a complete Keynote PDF export is requested to determine whether this is a revision difference or a WIP mismatch. Do not export only selected pages.
