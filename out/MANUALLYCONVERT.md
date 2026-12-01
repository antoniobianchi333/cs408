# Manual Keynote PDF exports

**Last checked:** 2026-12-01 15:24 Indianapolis (America/Indiana/Indianapolis), after Round 177. The same full WIP has 197 slides at revision qgi0qhPkzE5znQ; the fresh Round 177 Google PDF has 197 pages, 7,381,687 bytes, SHA256 bc647a60d96faadfdcba60777e0a2dfab425d583f1c0b385561e65cf19f690b1. Outputs 198–202 / WIP pages 80–84 / Fall PDF page 12 / Input Space Keynote slide 12 are integrated and focused-reviewed as five ordered cumulative states. Source Sans Pro 34 pt, bold emphasis, nested-bullet line wrap, table, diagram, and example blocks match; all five notes read back at 9 pt. The 356-row map covers outputs through 202, with 154 planned rows remaining. See the [R177 review map](combined/final-batches/batch-02-round177-slide12-review.csv), [native generator](combined/repair_batch02_round177_slide12_native.py), and [runbook entry](combined/SLIDE_CONVERSION.md#round-177--input-space-slide-12-outputs-198202). Output 298 / WIP page 107 / Fall page 36 still has four editable examples absent from the available PDF; a complete exact-revision Input Space PDF remains requested. Full-deck review, map/order validation, and Batch 2 acceptance remain open. Continue at output 203 / WIP page 85 / Fall page 13 / Keynote slide 13. The selected Fall PDF ends at page 52 and the final map ends at output 356.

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
