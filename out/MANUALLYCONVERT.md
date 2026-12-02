# Manual Keynote PDF exports

**Last checked:** 2026-12-02 00:16 Indianapolis (America/Indiana/Indianapolis), during Round 185. Batch 1 is accepted; Batch 2 remains active and unaccepted. The same project-root WIP has 219 ordered slides at revision `-JAQkk34rJcs7w`. Output 232 / WIP page 114 / Fall page 20 / Input Space Keynote slide 20 passed focused 150 dpi review. The repair restores editable text and the decision-tree arrows; its shallow Bézier branch is represented by 24 editable native line segments. The speaker note is 9 pt. The fresh Google PDF has 219 pages, 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`; see the [Round 185 review map](combined/final-batches/batch-02-round185-slide20-review.csv). Continue at output 233 / WIP page 115 / Fall page 21 / Keynote slide 21. Output 298 / Fall page 36 still has four editable examples absent from the available PDF; its complete exact-revision source export remains requested. The 356-output plan has 124 rows after output 232. Full-deck review, map/order validation, note audit, exception recording, and Batch 2 acceptance remain open.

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
