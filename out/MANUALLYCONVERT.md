# Manual Keynote PDF exports

**Last checked:** 2026-12-01 16:03 Indianapolis (America/Indiana/Indianapolis), after Round 179. Batch 1 is accepted; Batch 2 remains active and unaccepted. The same project-root WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 202 ordered slides at revision `pM0riyLU2eCeGg`. The fresh Round 179 Google PDF has 202 pages, 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`. The complete 356-row map covers outputs through 209; 147 planned output rows remain. Output 209 / WIP page 91 / Fall PDF page 14 / Input Space Keynote slide 14 passed focused review as one static state. Native readback confirms 21 editable elements, a 3-row by 5-column table, all 12 example/value and membership labels at 22 pt, widened null box, and 9 pt notes. Page 91 was inspected at 150 dpi against exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The table header and example labels fit on single lines; the table, text, source photo, diagram, and code remain editable. Output 298 / WIP page 107 / Fall page 36 still has four editable examples absent from the available PDF; a complete exact-revision Input Space PDF remains requested. Full-deck review, map/order validation, and Batch 2 acceptance remain open. Continue at output 210 / WIP page 92 / Fall page 15 / Keynote slide 15. The selected Fall PDF ends at page 52 and the final map ends at output 356.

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
