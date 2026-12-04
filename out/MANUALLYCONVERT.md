# Manual Keynote PDF exports

**Last checked:** 2026-12-04 12:30 EST Indianapolis time; R362 screened the current Google export through output 356. Output 298 / Input Space source slide 37 / Fall PDF page 36 remains the only manual Keynote-app PDF request. A current-source LibreOffice PDF was produced, but its page 37 does not render the four values in the decoded All-at-Once Keynote build chunk. Output 334 / source slide 53 has an editable test-count formula in Keynote chunk 1681622 and embedded `Data/equation-7555.pdf`; its omission from exact Fall PDF page 48 is a source-version difference, not a conversion defect or a reason to request another export.

**Current slide status:** Batch 1 is accepted. Batch 2 remains active and unaccepted at revision `OzU2qvBfCzj2DA` with 356 slides. Its fresh Google PDF has 356 pages, 8,876,889 bytes, SHA256 `af30b2e0c7d23d88fa25b2908d7c16ad2dd853783ade616a425579e732a61fff`. R359–362 screened current-export outputs 240–356; R362 confirmed output 334’s test-count formula in Keynote chunk 1681622 and embedded `Data/equation-7555.pdf`; exact Fall PDF page 48 is incomplete for the current source revision, not evidence of a Google conversion defect. The exact current Input Space Keynote was converted through LibreOffice to a 57-page PDF (SHA256 `2819aef426c9fffb0773b9363211396e10cd86f88157bfa0694b093461646900`), but its page 37 omits the four examples represented by decoded source chunk `2021847` and the editable WIP. It cannot serve as the exact visual reference; the sole manual Keynote-app PDF request remains output 298. Full-page exception follow-up, map reconciliation, and acceptance checks remain open. Batch 3 remains on hold. Google Slides file create/rename and slide edit/delete/recreate work; recoverable file trash is verified on the temporary test deck. Usage percentages are unavailable after the helper timed out. `GOAL.md` is unchanged.

### Historical status snapshot — 2026-12-03 20:37 EST, superseded by R340

Batch 1 remains accepted. Batch 2 is active and unaccepted. The current 356-slide native WIP is revision `NKrW_THKUL1Zjg`; its last complete Google PDF predates the output 29 repair at revision `_qhcffK7uHR5gw` and has 356 pages, 8,876,571 bytes, SHA256 `eae40ef13ffaf5b04b1bebf46ce43e61492fd0c7c0c9561b1e767bc5d92117ab`. Round 329 compared output 29 with exact Fall page 7 and applied a native Source Sans Pro/Menlo font-family repair; fresh PDF inspection remains pending. Round 331 found output 30’s editable code overlay horizontal where exact Fall page 8 is tilted. Round 332 screened outputs 31–36 and found different final body wraps on output 36; no source PDF is missing for these pages. Round 325 repaired and passed full-size review for outputs 19–20 against exact Fall page 5; Round 324 passed outputs 9–18 against exact Fall page 4; Round 323 passed outputs 3–7 against exact Fall page 2. Round 322 output 21 / Test Anatomy source slide 6 maps to page 6 of a 38-page LibreOffice PDF rendered from the exact current Keynote. The Test Anatomy Fall PDF is 37 pages and omits that current slide; the LibreOffice PDF has font/build-rendering differences on other pages, so use the Fall PDF where available and the LibreOffice page 6 only for this missing slide. This resolved the Test Anatomy reference gap without a manual export. Input Space output 298 still needs the complete exact-revision Keynote PDF. Full-size follow-up for remaining unresolved pages, source/build reconciliation, exception disposition, package/order checks, and Batch 2 acceptance remain open. Batch 3 stays on hold pending both visual double-checks and Batch 2 acceptance. Drive and LibreOffice permissions are active; the usage helper timed out, so current percentages are unavailable. `GOAL.md` is unchanged.

The user-started scratch cleanup completed on 2026-12-03, reducing `out/.build` to 8.5 MB while preserving the final Google PDF and source assets. Later review runs regenerated ignored PDFs and page renders under `.build`; R339's connected helper saved the complete 356-page PDF, then stopped during rasterization after page 50. Keep the verified PDF and render affected pages locally rather than repeating the export. No source PDFs or course PNG assets were deleted during cleanup.

The Test Anatomy Fall PDF has 37 pages and predates a later Keynote update.
Authorized LibreOffice conversion of the exact current `.key` produced a
38-page PDF, identifying the missing source slide 6 at page 6. Its font and
build rendering differs on other pages, so use the exact Fall PDF for pages it
covers and the current-Keynote LibreOffice page 6 only for this source delta.
No manual Test Anatomy export is needed. The Input Space slide 37 discrepancy
still meets the manual-export condition. Round 341 converted the exact current
`.key` through authorized LibreOffice to a 57-page PDF (5,444,570 bytes;
SHA256 `2819aef426c9fffb0773b9363211396e10cd86f88157bfa0694b093461646900`).
Page 37 contains the 3×5 table but omits the four example values in Keynote
build chunk `2021847`. The editable WIP contains the table and examples, and
the source-object crosswalk confirms the chunk's text. The LibreOffice PDF
does not supply a visual reference for the combined state. Keep the complete
Keynote-app PDF request open; do not request a partial deck or split the topic.

**Keep-going rule:** a missing manual export is a reference task, not a reason
to stop the project. No reason is a good reason to stop before all 16 batches
are accepted; continue independent work and return to the source when it is
needed.

Use this list only as a last resort, after checking exact-revision PDFs already in the repository and trying documented conversion/rendering methods. If a manual export becomes necessary, export the complete `.key` deck to PDF and preserve original slide order. Never request a partial source deck or split a topic for export.

Batch 1 is accepted. Its 272 source/build output rows are present in the native deck and map. The R56b full-page review compared the fresh Google export with the Fall Introduction and Fault/Error PDFs. Those PDFs also supplied source vector layers for Fault/Error build repairs and the source image for page 36. Intermediate animation states were assessed using decoded Keynote build order where the PDFs show only the final state. No source-page or reference gap required a manual export.

The active Batch 2 sources have local PDFs. Test Anatomy has both the 37-page Fall PDF and a 38-page PDF from the exact current Keynote via authorized LibreOffice; use the former for covered pages and the latter's page 6 only for the current-source slide omitted by Fall. Input Space Partitioning has a complete 52-page Fall PDF, but slide 37 needs an exact-revision reference. Other batches still have selected Fall Keynotes without matching full-deck PDFs. Resolve each gap only when its batch becomes active, using exact-revision local PDFs or another documented reference first. Add a deck here only after those options fail. See the [PDF coverage audit](combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Keynote files to export

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 215 reviewed candidate output 298 / Keynote slide 37 against the best available Fall reference. The live map associates output 298 with WIP page 298; its source alignment and exact visual reference remain unresolved. The editable WIP has a 3×5 table and four examples from Keynote build chunk `2021847`; Fall PDF page 36 has the table without examples, and page 37 has a different seven-item standalone list. Round 341's authorized LibreOffice conversion of the exact current `.key` produced a 57-page PDF, but its page 37 again shows the table without the four examples. The decoded source object/build crosswalk confirms the four values belong to the one All-at-Once state, but this PDF cannot establish the combined layout. Export the complete `.key` deck with Keynote to PDF; do not export selected pages. Until then, retain the editable values and record this visual-reference limitation in Batch 2 acceptance evidence.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
