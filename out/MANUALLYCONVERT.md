# Manual Keynote PDF exports

**Last checked:** 2026-12-02 14:39 Indianapolis time (EST), Rounds 243–245 completed review through output 45; output 298 remains an exact-revision source-comparison exception.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Rounds 243–245 integrated outputs 31–45 and visually checked the same native root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit). The deck has 267 ordered slides at revision `VzQEExqA9eE5Kg`; outputs 31–45 occupy pages 31–45. Notes on all reviewed slides read at 9 pt. The latest Google PDF has 267 pages, 8,036,340 bytes, SHA256 `38fc1f38eb649542f17b3bf56f4f93da9160d9ecaf99938407086523993fddd9`. Pages 31–45 were inspected against exact Fall PDF pages 9–14. Rounds 243–244 inserted both cumulative paragraph sequences; Round 245 restored the editable titles and pale background treatment on outputs 42–45. Map review confirms no build events on source slides 12–14 and one complete All-at-Once slide at output 45. The 356-output map has 89 outputs without live positions. No Drive or LibreOffice approval is pending; `python3 codex_usage.py read` timed out at 14:31, so current usage percentages are unavailable. Next continue from output 46 in source/build order; output 298 source comparison, full-batch visual review, notes audit, map/order validation, remaining exceptions, and acceptance remain open.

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

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 215 reviewed the current root WIP page 180 / Keynote slide 37 against the best available Fall reference. The editable WIP has a 3×5 table and four examples from Keynote build chunk `2021847`; Fall PDF page 36 has the table without examples, and page 37 has a different seven-item standalone list. The prior complete-deck `libreoffice --headless --convert-to pdf` attempt produced no PDF. Export the complete `.key` deck to PDF to identify the exact-revision layout/content; do not export selected pages. Until then, retain the editable Keynote content and record this source limitation in Batch 2 acceptance evidence.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
