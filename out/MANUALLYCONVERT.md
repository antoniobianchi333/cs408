# Manual Keynote PDF exports

**Latest project check — 2026-12-04 21:07 EST:** Batch 2 remains active and unaccepted; its 356-slide native order and 9 pt notes audits pass, while the local package/order gate and exact combined-layout visual reference for output 298 remain open. Work on Batch 3 has continued without waiting for Keynote: the 91-slide exact-Fall-PDF editable candidate assembles and passes local structure/notes checks, but its LibreOffice render shows widespread text clipping and overlap. A full-size comparison of candidate output 3 with exact Fall PDF page 2 confirms the defect: text overflows the right edge and duplicate “Black Box SUT” text layers overlap. The source ODG also has text frames extending beyond the page edge. It is not ready for Google import. Retain the source PDFs and candidate as evidence; conversion geometry/font behavior remains under investigation, and Batch 3 is not visually reviewed. See the [Batch 2 acceptance record](combined/final-batches/batch-02-acceptance.md), [Batch 3 inputs](combined/final-batches/batch-03-inputs.json), and ignored local contact sheets under `.build/batch-03/reconciliation/fall-editable-candidate/`.

R435 dispositioned the remaining visible differences at outputs 29, 107, 320, 298, and 334. R437 confirms output 298 fits in the current WIP at 150 dpi; its exact combined-source visual reference remains open, and its example values match the source build chunk. The user cannot use Keynote now and directed continued work on Batch 2 and later batches without waiting for this export. Keep the exact complete-deck request below; use the Fall PDF, current-Keynote LibreOffice conversion, decoded build chunk, and native WIP as the best available evidence, while leaving the combined-layout visual comparison explicitly unresolved. The local PPTX package gate remains open: direct Drive PPTX export returns HTTP 403, and the streamed fetch returns only a user-scoped reference without a local path.

R436 reread all 356 live slides and confirmed map order, notes objects on every slide, and explicit 9 pt across all 1,441 speaker-note runs; see the [current audit](combined/final-batches/batch-02-round436-current-order-notes-recheck.csv).

**Last checked:** 2026-12-04 20:34 EST Indianapolis time. R437 inspected output 298 at 150 dpi: its populated editable table and four editable examples fit without visible clipping or overlap. Its example text frame geometry and 36 pt/45% bullet sizing match the current-Keynote LibreOffice conversion. That conversion has an empty table frame 122.83 pt narrower than the WIP; Fall page 36 has the populated table without examples. Exact current Keynote table content/geometry and combined layout remain open. The user cannot use Keynote now and has directed that Batch 2 and later batches proceed without waiting. Continue to request the complete current Keynote deck PDF in original order and use the best available sources until it arrives. R431 rendered all 356 current WIP pages at 60 dpi and compared output 320 at 120 dpi with exact Fall page 46. The R430 narrow-width trial was rolled back after it wrapped the # Blocks header; original table widths are restored, and the minor divider residual remains. R411–415 screened all 356 pages; R416 and R436 verified native order and 9 pt notes. R418 cleared output 208’s table-width difference within 2 pixels. R419 and R426 improved output 107 title/body placement; the title now aligns exactly and body baseline residuals are at most 3.96 pt. R420 confirmed output 110’s baseline repair. R421 aligned output 29 code starts, leaving a small font-metric difference. R422–423 aligned output 42 code starts exactly and baselines within 0.8 pt; R429 matched all seven line-number markers to source gray, clearing the contrast difference. R425 corrected output 68 arrowhead size with native editable triangles. Output 334’s formula matches current Keynote source. R438's direct PPTX export returned 403; streamed fetch returned a 28,202,045-byte user-scoped reference without local bytes/path. No local Batch 2 PPTX is available. Batch 3 local preparation is now underway: use the two selected Fall PDFs as authoritative sources, and treat older available Keynotes only as provisional build/visual evidence pending page reconciliation. Batch 3's 91-position starting map is provisional and does not yet expand animation states. Automated text-match review flagged 47/89 candidate page alignments for low score, small score margin, reused candidate pages, or non-increasing order; all candidate matches remain provisional until visual page and source/build reconciliation. See the [R438 package recheck](combined/final-batches/batch-02-round438-package-retrieval-recheck.csv) and [Batch 3 source readiness](combined/final-batches/batch-03-source-readiness.csv).

Batch 1 is accepted. Batch 2 remains active and unaccepted. The root Google Slides WIP has 356 slides at revision Uw2Gm_M8NFm6Yw. The latest Google PDF has 356 pages, 8,878,781 bytes, SHA256 dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514; all 356 pages were rendered at 60 dpi after R431. Output 42’s marker-gray and code-geometry repairs were checked at 150 dpi against exact Fall page 11 after R429. Output 320 was checked at 120 dpi against exact Fall page 46 after R431: its header remains on one line, outer bounds align within 1 px, and internal column/row divider residuals remain minor at up to 11/14 px; no clipping or overlap. The R430 column-width trial was rolled back at R431 because the narrower # Blocks column caused a wrapped header; original editable table widths are restored. Outputs 31–35 were checked at 120 dpi after R428, output 107 at 150 dpi after R426, and output 68 at 150 dpi after R425. R429 matched output42’s seven line-number markers to source gray while restoring syntax colors; code starts remain exact to 0.001 pt and baselines within 0.8 pt. R427–428 cleared the same marker-color difference on outputs 31–35. R425 cleared output68 arrowhead geometry with native editable triangles; R426 aligned output107’s title top exactly and reduced its maximum body baseline residual to 3.96 pt. R421 aligned output29 code horizontally; a small Source Code Pro/Menlo glyph-top metric difference remains. Remaining visual differences are output29 font metrics, output107 body baselines within 3.96 pt, and output320 table proportions. R416 confirms all 356 native IDs match map order and all 1,441 speaker-note runs are 9 pt. R417 confirms output298 editable examples match source build chunk 2021847, but the combined-layout exact Keynote-app PDF reference remains unavailable. R418 confirms output208 table boundaries match exact Fall page 13 within 2 pixels. Output334’s formula matches current Keynote source. Local package validation remains open: Drive PPTX export returned 403, connector fetch returned a file reference without bytes, and no local Batch 2 package is available. Batch 2 remains unaccepted; Batch 3 is on hold.

### Round 417 — output 298 source-build content reconciliation

At revision `4BPq5gGtEkWb9w`, native readback of output 298 / p76 finds six editable page elements and 25 text runs. Its four examples — scalene (3, 4, 5), isosceles, not equilateral (3,3,4), equilateral (3,3,3), and impossible (-1, 0, 12) — match source All-at-Once build chunk 2021847 exactly. The Fall PDF page 36 shows the table without examples. The current-Keynote LibreOffice PDF includes examples on page 37 with an empty table frame; neither PDF shows the combined table-plus-examples layout. See the [Round 417 map](combined/final-batches/batch-02-round417-output298-source-content-review.csv), [R437 review](combined/final-batches/batch-02-round437-output298-local-pdf-review.csv), and the [expanded source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

### Round 416 — current native order and speaker-notes audit

At revision `4BPq5gGtEkWb9w`, native readback confirms all 356 slide object IDs match the 356-row source/build map in order. Every slide has a speaker-notes text object; all 1,441 speaker-notes text runs have explicit 9 pt font size. See the [356-row audit](combined/final-batches/batch-02-round416-native-order-notes-audit.csv) and [expanded source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

### Round 415 — Input Space outputs 321–356 current-export review

Outputs 321–356 were screened in cumulative source order. Output 356 was compared at 120 dpi with exact Fall PDF page 52; text, emphasis, line breaks, and hierarchy match closely, with no clipping or overlap. This completes the current-export sequence screen of all 356 WIP pages. The 356-row source/build map has unique contiguous output/WIP positions and 47 complete cumulative sequences; see [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). See the [Round 415 map](combined/final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv) and [fresh renders](.build/batch-02/round415-output321-356-review/).

### Round 414 — Input Space outputs 295–320 current-export review

Outputs 295–320 were screened in cumulative source order. Output 320 was compared at 120 dpi with exact Fall PDF page 46; text and values match, with the previously documented minor table-column proportion difference and no clipping. See the [Round 414 map](combined/final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv) and [fresh renders](.build/batch-02/round414-output295-320-review/).

### Round 413 — Input Space outputs 268–294 current-export review

Outputs 268–294 were screened in cumulative source order. Output 294 was compared at 120 dpi with exact Fall PDF page 34; the title, editable text, triangle diagram, and completed four-column table match closely, with no clipping or overlap. See the [Round 413 map](combined/final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv) and [fresh renders](.build/batch-02/round413-output268-294-review/).

### Round 412 — Input Space outputs 240–267 current-export review

Outputs 240–267 were rendered from the fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` and screened in cumulative source order across Input Space source slides 22–30. Output 267 was compared at 120 dpi with exact Fall PDF page 30; title, text hierarchy, emphasis, and line breaks match closely, with no clipping or overlap. See the [Round 412 map](combined/final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv) and [fresh renders](.build/batch-02/round412-output240-267-review/).

### Round 411 — Input Space outputs 225–239 current-export review

Outputs 225–239 were screened in cumulative order across source slides 18–21. Output 239 was compared at 120 dpi with exact Fall PDF page 21; content, emphasis, layout, and line breaks match without clipping or overlap. See the [Round 411 map](combined/final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv) and [fresh renders](.build/batch-02/round411-output225-239-review/).

### Round 402 — Test Anatomy outputs 102–107 current-export screen

Outputs 102–107 / source slide 38 / exact Fall page 37 were rendered from the fresh 356-page Google export at revision `4BPq5gGtEkWb9w` and screened in cumulative build order. The six states and editable hierarchy match. Output 107 retains a documented 11–18 pt lower placement across parts of the title/body layout; no clipping or overlap. See the [Round 402 map](combined/final-batches/batch-02-round402-test-anatomy-outputs102-107-current-review.csv). The next slide is output 108, the Input Space Partitioning divider.

### Round 401 — Test Anatomy outputs 99–101 wrap repair and review

Outputs 99–101 / source slide 37 / exact Fall page 36 were reviewed from the fresh PDF. Output 101’s editable second-paragraph indent now keeps “checkable” on the source line; its 36 pt Source Sans Pro text, position, and paragraph content remain intact. Output 100’s body frame was restored and checked. All three cumulative states match their source build state, with no clipping or overlap. See the [Round 401 map](combined/final-batches/batch-02-round401-test-anatomy-outputs099-101-wrap-review.csv) and [indent repair record](combined/repair_batch02_test_anatomy_slide36_round401_paragraph_indent.py).

### Round 405 — Input Space source slide 3, outputs 111–161 current-export review

The fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` was rendered at 60 dpi and screened across all 51 cumulative states. The reveal sequence remains in order. Output 161 was rendered at 120 dpi and compared with exact Fall page 3; the final diagram, legend, text and hierarchy match with no clipping or overlap. See the [Round 405 map](combined/final-batches/batch-02-round405-inputspace-slide03-current-export-review.csv). Next is output 162.

### Round 410 — Input Space outputs 217–224 current-export review

Outputs 217–224 / source slide 17 were screened in cumulative order from the fresh export. The repaired editable portrait is present from the first state. Output 224 matches exact Fall page 17; the Key Idea callout covers the same lower content region as in the source. See the [Round 410 map](combined/final-batches/batch-02-round410-inputspace-outputs217-224-current-export-review.csv). Next is output 225.

### Round 409 — Input Space outputs 212–216 current-export review

Outputs 212–216 / source slide 16 were screened in cumulative order. Output 216 matches exact Fall page 16; the final Key Idea callout intentionally overlaps the same table/image region in the source. See the [Round 409 map](combined/final-batches/batch-02-round409-inputspace-outputs212-216-current-review.csv).

### Round 408 — Input Space outputs 209–211 current-export review

Output 209 matches the static source page; outputs 210–211 preserve the two-step red X sequence in the order shown by the decoded source build. Full-size review of output 211 against exact Fall page 15 shows no clipping or overlap. See the [Round 408 map](combined/final-batches/batch-02-round408-inputspace-outputs209-211-current-review.csv).

### Round 407 — Input Space outputs 198–208 current-export review

Outputs 198–208 / source slides 12–13 were screened from the fresh Google export in cumulative order. Outputs 202 and 208 were rendered at 120 dpi and compared with exact Fall pages 12–13. Output 208 retains the previously measured table-column proportion difference; the final sequence and content are intact without clipping. See the [Round 407 map](combined/final-batches/batch-02-round407-inputspace-outputs198-208-current-export-review.csv). Next is output 209.

### Round 406 — Input Space outputs 162–197 current-export review

Outputs 162–197 / source slides 4–11 were screened from the fresh Google export at 60 dpi. Output 162 and the final state output 197 were rendered at 120 dpi and compared with exact Fall pages 4 and 11. The cumulative states remain ordered; those full-size comparisons show no clipping or overlap. See the [Round 406 map](combined/final-batches/batch-02-round406-inputspace-outputs162-197-current-export-review.csv). Next is output 198.

### Round 404 — Input Space output 110 current-export review

Output 110 / source slide 2 / exact Fall page 2 was rendered from the fresh Google export and compared at 120 dpi. The text, inline emphasis, bullet hierarchy and composition match. The original Round 404 note reported the heading about 12 pt and later lines 3–6 pt above source. Round 420 rechecked output 110 in the latest R419 PDF against exact Fall page 2 and confirmed the Round 366 baseline repair instead; the Round 404 exception is superseded. See the [Round 420 map](combined/final-batches/batch-02-round420-output110-baseline-reconciliation.csv) and the historical [Round 404 map](combined/final-batches/batch-02-round404-inputspace-slide02-current-review.csv). Output 111 and the full sequence remain covered by Round 405.

### Round 403 — Input Space divider and output 109 review

Output 108’s native divider has the required exact deck filename/topic, centered Arial text and pale-yellow background. Output 109 was compared at 120 dpi with exact Fall page 1; the title card, heron crop and three body lines match closely, with body baselines within about 1.5 pt. A small title-glyph font-metric difference remains documented. See the [Round 403 map](combined/final-batches/batch-02-round403-inputspace-divider-and-slide01-review.csv).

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
Round 437's page recheck corrects the earlier page-37 description: page 36 has
context and an empty table frame; page 37 has the four example values under an
empty table frame. The Fall PDF page 36 has the populated table without those
examples. Neither source PDF supplies the combined visual reference. Keep the
complete Keynote-app PDF request open; do not request a partial deck or split
the topic.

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

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
