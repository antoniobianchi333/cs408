# Manual Keynote PDF exports

**Last checked:** 2026-12-03 12:06 EST Indianapolis time; Round 292 reviewed output 253 and updated the full-WIP map. Output 298 remains the only manual source-export request.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 292 reviewed output 253 / Input Space source slide 25 / exact Fall PDF page 25 in the existing 356-slide native WIP. The fresh Google PDF at revision `ageLQzevTijbbg` has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. Output 253 / native `p66` was rendered at 150 dpi and compared with exact Fall PDF page 25 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The static slide content, editable text, rotated question callout, four partition labels, diagram, and 19 editable arrowheads pass focused review. Native readback confirms 37 top-level elements, zero image fallbacks, the 19 native arrowhead shapes, and 9 pt speaker notes. Two import-specific text-effect approximations remain: editable dark-gray/black text for source white-outline effects on “Black Box / SUT” and “one.” They remain visible and editable. Continue at output 254 / source order 26 / exact Fall PDF page 26. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged.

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

- **Batch 2 — `slides/04-408st-input-space-partitioning.key`, complete deck, preserve original order.** Round 215 reviewed candidate output 298 / Keynote slide 37 against the best available Fall reference. The live map associates output 298 with WIP page 298 after Round 271 shifted the later positions by 50; its source alignment and exact-revision reference remain unresolved. The editable WIP has a 3×5 table and four examples from Keynote build chunk `2021847`; Fall PDF page 36 has the table without examples, and page 37 has a different seven-item standalone list. The prior complete-deck `libreoffice --headless --convert-to pdf` attempt produced no PDF. Export the complete `.key` deck to PDF to identify the exact-revision layout/content; do not export selected pages. Until then, retain the editable Keynote content and record this source limitation in Batch 2 acceptance evidence.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
