# Manual Keynote PDF exports

**Last checked:** 2026-12-02 20:35 EST Indianapolis time; Round 259 reviewed output 82 / source order 29 against exact Fall PDF page 28.
Batch 1 is accepted; Batch 2 remains active and unaccepted. Rounds 258–259 reviewed outputs 81–82 / source orders 28–29 as static slides (zero builds/chunks, no transition); native `p29`/`p30` are in order with title/picture objects and 9 pt speaker notes; Google PDF pages 81–82 visually match exact Fall PDF pages 27–28. The current WIP remains at 290 ordered slides, revision `je_Fbhs539Wopw`; the latest checked Google PDF is the unchanged Round 257 export (290 pages, 8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`). The map has 290 contiguous live positions and 66 outputs awaiting integration. Continue at output 83 / source order 30 / exact Fall PDF page 29. Full-batch review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open. The usage helper last timed out at 20:13; current percentages remain unavailable.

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

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 215 reviewed candidate output 298 / Keynote slide 37 against the best available Fall reference. The live map currently associates output 298 with WIP page 232; its source alignment and exact-revision reference remain unresolved. The editable WIP has a 3×5 table and four examples from Keynote build chunk `2021847`; Fall PDF page 36 has the table without examples, and page 37 has a different seven-item standalone list. The prior complete-deck `libreoffice --headless --convert-to pdf` attempt produced no PDF. Export the complete `.key` deck to PDF to identify the exact-revision layout/content; do not export selected pages. Until then, retain the editable Keynote content and record this source limitation in Batch 2 acceptance evidence.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
