# Manual Keynote PDF exports

**Last checked:** 2026-12-02 20:14 EST Indianapolis time; latest live Drive read verified the Round 257 WIP (290 slides).
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 257 expanded Test Anatomy Keynote source order 27 / exact Fall PDF page 26 into outputs 78–80 as three ordered cumulative paragraph states. The latest verified native order has editable slides r257o78, r257o79, and retained p28 at WIP pages 78–80. Fresh project-folder listing and exact metadata confirm the same native Google Slides WIP, ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, directly in the project root; fresh Slides readback confirms 290 ordered slides at revision `je_Fbhs539Wopw`. The latest checked Google PDF is still the Round 257 290-page export (8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`); pages 78–80 passed focused review against exact Fall PDF page 26. The source/build map has 290 contiguous live positions and 66 outputs awaiting integration. Recent Drive listing, metadata, and Slides reads succeeded with no 404; no Drive or LibreOffice permission is pending. If a 404 recurs, verify the exact ID against fresh project-root metadata or its canonical link, correct any copied-ID error, and retry a read before diagnosing access. At 20:13 Indianapolis time, `python3 codex_usage.py read` exited with `TimeoutError`; current percentages are unavailable and 97%/100% is historical. Continue at output 81 / source order 28 / exact Fall PDF page 27. Full-batch page review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open.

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
