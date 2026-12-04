# Manual Keynote PDF exports

**Last checked:** 2026-12-03 19:03 EST Indianapolis time; Round 324 reviewed outputs 9–18 on the current Batch 2 export. Output 298 / Input Space source slide 37 / Fall PDF page 36 remains the only manual source-export request.

Batch 1 remains accepted. Batch 2 is active and unaccepted. The current 356-slide native WIP is revision `_KHhXxmOJbquQQ`; its Google PDF has 356 pages, 8,876,191 bytes, SHA256 `819d178c0fecf778148599945fa32e103b9c5e2f8cb4efb4834cd690b1edb5b0`. Round 324 repaired and passed full-size review for outputs 9–18 against exact Fall page 4; Round 323 passed outputs 3–7 against exact Fall page 2. Round 322 output 21 / Test Anatomy source slide 6 maps to page 6 of a 38-page LibreOffice PDF rendered from the exact current Keynote. The Test Anatomy Fall PDF is 37 pages and omits that current slide; the LibreOffice PDF has font/build-rendering differences on other pages, so use the Fall PDF where available and the LibreOffice page 6 only for this missing slide. This resolved the Test Anatomy reference gap without a manual export. Input Space output 298 still needs the complete exact-revision Keynote PDF. Full-size follow-up for remaining unresolved pages, source/build reconciliation, exception disposition, package/order checks, and Batch 2 acceptance remain open. Batch 3 stays on hold pending both visual double-checks and Batch 2 acceptance. Drive and LibreOffice permissions are active; the usage helper timed out, so current percentages are unavailable. `GOAL.md` is unchanged.

Scratch cleanup on 2026-12-03 removed ignored `out/.build/`, Python caches, and the temporary page-bbox file after review evidence was captured. No source PDFs or course PNG assets were deleted.

The Test Anatomy Fall PDF has 37 pages and predates a later Keynote update.
Authorized LibreOffice conversion of the exact current `.key` produced a
38-page PDF, identifying the missing source slide 6 at page 6. Its font and
build rendering differs on other pages, so use the exact Fall PDF for pages it
covers and the current-Keynote LibreOffice page 6 only for this source delta.
No manual Test Anatomy export is needed. The Input Space slide 37 discrepancy
still meets the manual-export condition: available PDF and local rendering
methods were tried, but no exact-revision PDF was produced.

**Keep-going rule:** a missing manual export is a reference task, not a reason
to stop the project. No reason is a good reason to stop before all 16 batches
are accepted; continue independent work and return to the source when it is
needed.

Use this list only as a last resort, after checking exact-revision PDFs already in the repository and trying documented conversion/rendering methods. If a manual export becomes necessary, export the complete `.key` deck to PDF and preserve original slide order. Never request a partial source deck or split a topic for export.

Batch 1 is accepted. Its 272 source/build output rows are present in the native deck and map. The R56b full-page review compared the fresh Google export with the Fall Introduction and Fault/Error PDFs. Those PDFs also supplied source vector layers for Fault/Error build repairs and the source image for page 36. Intermediate animation states were assessed using decoded Keynote build order where the PDFs show only the final state. No source-page or reference gap required a manual export.

The active Batch 2 sources have local PDFs. Test Anatomy has both the 37-page Fall PDF and a 38-page PDF from the exact current Keynote via authorized LibreOffice; use the former for covered pages and the latter's page 6 only for the current-source slide omitted by Fall. Input Space Partitioning has a complete 52-page Fall PDF, but slide 37 needs an exact-revision reference. Other batches still have selected Fall Keynotes without matching full-deck PDFs. Resolve each gap only when its batch becomes active, using exact-revision local PDFs or another documented reference first. Add a deck here only after those options fail. See the [PDF coverage audit](combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Keynote files to export

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 215 reviewed candidate output 298 / Keynote slide 37 against the best available Fall reference. The live map associates output 298 with WIP page 298 after Round 271 shifted the later positions by 50; its source alignment and exact-revision reference remain unresolved. The editable WIP has a 3×5 table and four examples from Keynote build chunk `2021847`; Fall PDF page 36 has the table without examples, and page 37 has a different seven-item standalone list. The prior complete-deck `libreoffice --headless --convert-to pdf` attempt produced no PDF. Export the complete `.key` deck to PDF to identify the exact-revision layout/content; do not export selected pages. Until then, retain the editable Keynote content and record this source limitation in Batch 2 acceptance evidence.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
