# CS 408 slide conversion plan

**Drive 404 rule:** if any Drive/Slides request returns 404, verify the exact ID against fresh CS 408 project-root metadata or the canonical saved link, correct copied-ID errors, and retry a read before diagnosing access. Keep independent local work moving while resolving it. Keep calls within the documented project folder and use the documented serial pace.

**Updated:** 2026-12-05 17:47 EST Indianapolis time. Batch 2 WIP is at revision `Uw2Gm_M8NFm6Yw`; its latest complete Google PDF has 356 pages, 8,878,781 bytes, SHA256 `dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514`. R437's 150 dpi output 298 review found no clipping/overlap and matched the examples' text-box geometry and style to the current-Keynote conversion. The converted source table is empty and narrower than the WIP table, so the current Keynote table state remains unresolved. The user cannot use Keynote now and directed continued work on Batch 2 and later batches without waiting for the complete Keynote PDF. R438 found direct PPTX export returns 403 and streamed fetch provides only a 28,202,045-byte user-scoped reference, with no local path; package validation remains open. Batch 3 uses authoritative Fall PDFs for CFG (27 pages) and Graph-Based Coverage (62 pages), plus provisional alignments to older available Keynotes; build expansion and exact page reconciliation remain open. The 91-position starting map includes two dividers. Focused CFG checks cover portions of pages 1–27; pilot v28 corrected the recurring graph highlight fill on pages 2, 3, 5, 6, 18, 26, and 27 to the exact source pixel color. Page 2's recreated label font/weight and page 18's ↦ glyph metrics remain open. Graph-Based Coverage pilot v13 has a fresh 62-page Google PDF after the page 31 repair (613,700 bytes, SHA256 `ffedf0aadd49b00b1074d84fe022de956fa58ae6356d95192f2ca75bfc7b4f0b`) and a full contact-sheet screen; repaired pages were compared at 120 dpi, including pages 2, 5, 7–14, 16–17, 27, 29–30, 35–36, 49–52, 56–58, and 61. Fresh 170 dpi source comparisons include pages 1, 3, 4, 6, 18–20, 53–55, and 59–62, plus pages 15, 26–28, and 31–36: all text and diagrams match the source, page 54's “Complete Path Coverage” label nearly touches its border, page 60's Complete Round Trip Coverage label also nearly touches its box border. Fresh 170 dpi comparison of API-exported PDF page 15 confirms both compute examples remain on one line after the frame widening at revision 4z1v7WSKHqZsDA. Page 26 first list rows were shifted right by 18 pt and 22 pt after narrowing the labels alone did not clear the rendered overlap; fresh 170 dpi comparison confirms the labels and lists are clear and all text stays inside the canvas. Page 27 also passed a fresh 170 dpi source check; the rebuilt EPC list remains legible with the documented reduced-size exception. Page 28’s content and order pass at 170 dpi with no clipping or overlap; its title is about 7.6% wider than source at similar height and remains within canvas. Page 31’s seven category labels were reduced to 27 pt through the Slides API and fit their frames; pages 32–34 pass paired 170 dpi review with all content visible and no clipping or overlap; minor font-metric/line-break differences remain. A PDF text-bound scan found no text outside the canvas. The rebuilt page-27 list has a documented size exception; full close review and repair integration remain open. Full page-level review and repair integration remain open; neither pilot stream is batch acceptance. The assembled Batch 3 candidate and full-batch review stay open; its LibreOffice render still shows widespread clipping and overlap. After each batch passes every acceptance gate, perform an independent final double-check, then rename the final Drive deck to its canonical batch name. Keep the manual export request in [MANUALLYCONVERT.md](MANUALLYCONVERT.md) and Batch 3 evidence links current. `GOAL.md` retains the original starting-state snapshot; use this plan and the live STATUS for current status.

Batch 1 is accepted. Batch 2 remains active and unaccepted. The root Google Slides WIP has 356 slides at revision Uw2Gm_M8NFm6Yw. The latest Google PDF has 356 pages, 8,878,781 bytes, SHA256 dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514; all 356 pages were rendered at 60 dpi after R431. Output 298 was checked at 150 dpi under R437: its populated table and four editable examples fit without clipping or overlap. The exact combined source layout remains unverified because the Fall PDF has the populated table without examples, while the current-Keynote LibreOffice PDF has the four examples with an empty table frame. R417 confirms the example text matches source build chunk 2021847. Output 320 was checked at 120 dpi against exact Fall page 46 after R434: its header remains on one line, outer bounds align within 1 px, and internal divider residuals are minor at up to 11/14 px; no clipping or overlap. Outputs 29, 107, and 320 retain documented small font/baseline/table residuals. R436 confirms all 356 native IDs match map order and all 1,441 note runs are 9 pt. Output334’s formula matches current Keynote source. The user has directed continued work on Batch 2 and later batches without waiting for the manual Keynote PDF; use the best verified available source evidence and retain the exact visual-reference limitation. R438: direct PPTX export returned 403; streamed fetch returned only a 28,202,045-byte user-scoped reference with no local path. No local Batch 2 package exists, so ZIP/relationship validation remains open. Batch 2 remains unaccepted.

### Round 438 — current Drive package retrieval recheck

Fresh root metadata confirms the same `CS408 Batch 2 - WIP - needs fixes` file in the shared project root and a fresh native Slides read confirms 356 ordered slide IDs at revision `Uw2Gm_M8NFm6Yw`. Direct PPTX export returned HTTP 403. The documented streamed fetch returned a 28,202,045-byte user-scoped file reference without inline bytes or a local `workspace_path`; the workspace has no Batch 2 `.pptx`, and no connected PowerPoint session is available. Package ZIP/relationship validation remains open. The user cannot use Keynote now and directed continued Batch 2 and later-batch work without waiting for the full Keynote-app PDF. See [R438 retrieval evidence](combined/final-batches/batch-02-round438-package-retrieval-recheck.csv).

### Batch 3 — preliminary source/build preparation

The selected complete Fall sources are `slides/f26-pdfs/05-408st-cfg.pdf` (27 pages) and `slides/f26-pdfs/06-408st-structural-coverage.pdf` (62 pages), per the source audit. The available local Keynotes convert to 29 and 66 slides; their decoded audits contain 128 and 153 build chunks. The converted Graph-Based Coverage deck includes a Fall 2025 title, confirming that this Keynote is older comparison/build evidence and cannot replace the selected Fall PDF. The source readiness record, 91-position divider-plus-static-page baseline, and text-similarity candidate crosswalk are linked below. They are preliminary only: the Fall pages remain authoritative, low-confidence alignments need visual reconciliation, and animation states are not yet expanded. The two local Keynotes were converted to editable PPTX under ignored `out/.build/batch-03/source/` for comparison and repair preparation.

- [Batch 3 source readiness](combined/final-batches/batch-03-source-readiness.csv)
- [Batch 3 provisional source-page map](combined/final-batches/batch-03-provisional-source-page-map.csv)
- [Fall-to-Keynote candidate page alignment](combined/final-batches/batch-03-fall-to-keynote-candidate-alignment.csv)
- [CFG candidate build audit](combined/final-batches/batch-03-cfg-available-keynote-build-audit.csv) · [Graph-Based Coverage candidate build audit](combined/final-batches/batch-03-graph-coverage-available-keynote-build-audit.csv)
- [CFG page-2 focused repair review](combined/final-batches/batch-03-round01-cfg-page2-repair-review.csv)

### Round 437 — output 298 current-page visual and source-PDF check

Output 298 / source Keynote slide 37 was rendered from the current Google PDF at 150 dpi and visually inspected. The populated editable table and four example bullets all fit; no visible clipping or overlap was found. R437 matched the examples' text-box geometry and 36 pt/45% bullet styling to the current-Keynote conversion. The Fall PDF page 36 shows a populated table without examples. The current-Keynote LibreOffice source table is empty and 122.83 pt narrower than the WIP; its page 37 shows the examples but not the populated table. The exact current Keynote table and combined layout remain unresolved. Keep the exact Keynote-app PDF request open; see the [R437 review record](combined/final-batches/batch-02-round437-output298-local-pdf-review.csv).

### Round 436 — current native-order and notes audit

At live revision `Uw2Gm_M8NFm6Yw`, all 356 native slide IDs match the expanded map in order. All 356 slides have speaker-notes objects and all 1,441 note text runs are 9 pt. See the [R436 audit](combined/final-batches/batch-02-round436-current-order-notes-recheck.csv).

### Round 435 — Batch 2 exception disposition

R435 dispositions the measured output 29, 107, and 320 residuals as documented visual differences with editable content and no clipping; output 334's formula discrepancy is cleared against the current source. Output 298's combined-layout visual reference and local PPTX package integrity remain open. See the [R435 disposition record](combined/final-batches/batch-02-round435-exception-disposition.csv).

### Round 434 — output 320 row-height trial rollback

R433 lowered the editable minimums on rows 2–4 and transferred the same height to the final row, but the fresh Google PDF retained the original row-divider positions. R434 restored the original row minima and confirms the current 356-page PDF at revision `Uw2Gm_M8NFm6Yw` (8,878,781 bytes; SHA256 `dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514`). Output 320 was rechecked at 120 dpi; its small divider residual remains, with no clipping. See the [R434 review map](combined/final-batches/batch-02-round434-output320-row-rollback-review.csv) and [rollback generator](combined/repair_batch02_inputspace_output320_table_rows_rollback_round434.py).

### Round 421 — output 29 horizontal placement repair

Output 29 / Test Anatomy source slide 8 / exact Fall PDF page 7 had editable code beginning 2.5 pt to the right of source. A revision-guarded transform shifted only code object `p9_i402` left 31,750 EMU at revision `lFmVx1SnDlRs4A`. The fresh 356-page Google PDF has 8,878,660 bytes, SHA256 `8d195fa3083ff485de68746d22051f35cbb15ce2c8c02b23e615ba948973774c`; all pages rendered at 60 dpi and page 29 was compared at 150 dpi with exact Fall page 7. The first code start now differs by 0.25 pt and nested starts by 0.002 pt; baselines align within 0.1 pt. The remaining top-bound difference is from Source Code Pro versus Menlo glyph metrics. No clipping or overlap. See the [R421 review map](combined/final-batches/batch-02-round421-output29-horizontal-repair-review.csv) and [repair request generator](combined/repair_batch02_test_anatomy_output29_geometry_round421.py).

### Round 420 — output 110 current-PDF baseline reconciliation

Output 110 / source slide 2 / exact Fall page 2 was compared at 120 dpi with page 110 from the current R419 Google PDF (356 pages, 8,878,659 bytes, SHA256 `0dbf39f82cf3272e0b9e0110887d0d61c57a73377fa4ae4b035620d95bf66dee`). The “Game Plan” heading and announcement baselines align within a few points; text, inline emphasis, two-level bullets, and composition match, with no clipping or overlap. This confirms the Round 366 native baseline repair. A focused native readback confirms the editable title and announcement text remain in slide `p42` at revision `m4JU0YhtAmpk2g`. The later Round 404 exception is stale and superseded. See the [Round 420 review map](combined/final-batches/batch-02-round420-output110-baseline-reconciliation.csv) and [expanded source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

### Round 417 — output 298 source-build content reconciliation

At revision `4BPq5gGtEkWb9w`, native readback of output 298 / p76 finds six editable page elements and 25 text runs. Its four examples — scalene (3, 4, 5), isosceles, not equilateral (3,3,4), equilateral (3,3,3), and impossible (-1, 0, 12) — match source All-at-Once build chunk 2021847 exactly. The available Fall and LibreOffice PDFs omit those examples, so exact visual comparison of the combined table-plus-examples layout remains an acceptance exception. See the [Round 417 map](combined/final-batches/batch-02-round417-output298-source-content-review.csv) and the [expanded source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

### Round 416 — current native order and speaker-notes audit

At revision `4BPq5gGtEkWb9w`, native readback confirms all 356 slide object IDs match the 356-row source/build map in order. Every slide has a speaker-notes text object; all 1,441 speaker-notes text runs have explicit 9 pt font size. See the [356-row audit](combined/final-batches/batch-02-round416-native-order-notes-audit.csv) and [expanded source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

### Round 415 — Input Space outputs 321–356 current-export review

Outputs 321–356 were screened in cumulative source order. Output 356 was compared at 120 dpi with exact Fall PDF page 52; text, emphasis, line breaks, and hierarchy match closely, with no clipping or overlap. This completes the current-export sequence screen of all 356 WIP pages. The 356-row source/build map has unique contiguous output/WIP positions and 47 complete cumulative sequences; see [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). See the [Round 415 map](combined/final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv) and [fresh renders](../.build/batch-02/round415-output321-356-review/).

### Round 414 — Input Space outputs 295–320 current-export review

Outputs 295–320 were screened in cumulative source order. Output 320 was compared at 120 dpi with exact Fall PDF page 46; text and values match, with the previously documented minor table-column proportion difference and no clipping. See the [Round 414 map](combined/final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv) and [fresh renders](../.build/batch-02/round414-output295-320-review/).

### Round 413 — Input Space outputs 268–294 current-export review

Outputs 268–294 were screened in cumulative source order. Output 294 was compared at 120 dpi with exact Fall PDF page 34; the title, editable text, triangle diagram, and completed four-column table match closely, with no clipping or overlap. See the [Round 413 map](combined/final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv) and [fresh renders](../.build/batch-02/round413-output268-294-review/).

### Round 412 — Input Space outputs 240–267 current-export review

Outputs 240–267 were rendered from the fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` and screened in cumulative source order across Input Space source slides 22–30. Output 267 was compared at 120 dpi with exact Fall PDF page 30; title, text hierarchy, emphasis, and line breaks match closely, with no clipping or overlap. See the [Round 412 map](combined/final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv) and [fresh renders](../.build/batch-02/round412-output240-267-review/).

### Round 411 — Input Space outputs 225–239 current-export review

Outputs 225–239 were screened in cumulative order across source slides 18–21. Output 239 was compared at 120 dpi with exact Fall PDF page 21; content, emphasis, layout, and line breaks match without clipping or overlap. See the [Round 411 map](combined/final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv) and [fresh renders](../.build/batch-02/round411-output225-239-review/).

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

Round 404 repeated the older heading and announcement baseline difference, but the current R419 export was reconciled in Round 420 against exact Fall page 2. The Round 366 repair is confirmed; see the [Round 420 map](combined/final-batches/batch-02-round420-output110-baseline-reconciliation.csv). Round 405 already screened output 111 and the full 51-state sequence.

### Round 403 — Input Space divider and output 109 review

Output 108’s native divider has the required exact deck filename/topic, centered Arial text and pale-yellow background. Output 109 was compared at 120 dpi with exact Fall page 1; the title card, heron crop and three body lines match closely, with body baselines within about 1.5 pt. A small title-glyph font-metric difference remains documented. See the [Round 403 map](combined/final-batches/batch-02-round403-inputspace-divider-and-slide01-review.csv).

### Round 397 — Test Anatomy outputs 95–98 current-export review

Outputs 95–98 were rendered from the complete current Google PDF at revision `8-zvzIT_Li97Ig` and compared in source/build order with exact Fall pages 34–35. Output 95’s title, baseline, wraps and diagram align; Fall page 34 uses olive nested bullets while the current source-derived WIP has black bullets, a documented source-revision difference. Outputs 96–98 contain the expected three states, and final output 98 matches Fall page 35 without clipping or overlap. See the [Round 397 map](combined/final-batches/batch-02-round397-test-anatomy-outputs095-098-current-review.csv). Next is output 99 / Test Anatomy source slide 36 / Fall page 36.

### Round 396 — Test Anatomy outputs 92–94 current-export review

Outputs 92–94 / exact Fall PDF pages 31–33 were screened from the latest complete Google PDF at revision `8-zvzIT_Li97Ig`. Output 92’s comic intentionally covers part of the previous content in both source and output; its overlay and the “are were” callout wording with superscript 3 match this slide’s source variant. Outputs 93–94 match their respective bottom-up and top-down testing layouts, including titles, bullets and diagrams. No new clipping or unintended overlap. See the [Round 396 map](combined/final-batches/batch-02-round396-test-anatomy-outputs092-094-current-review.csv). Next is output 95 / Test Anatomy source slide 33 / Fall page 34.

### Round 395 — Test Anatomy outputs 82–91 current-export review and callout repair

The current 356-page Google PDF at revision `8-zvzIT_Li97Ig` is 8,878,656 bytes, SHA256 `40b9474862ef0b0e7de6a8441589cc0c36bd3e91182c0b70ba21f535ab6f3a53`. Outputs 82–90 were reviewed in source order; the eight cumulative states remain correct. A focused comparison found output 91’s callout text had added “were”, struck through “are”, and a superscript citation absent from exact Fall page 30. The editable callout text was restored to the exact source wording and verified in a fresh full-deck export. Output 91 now matches the source callout and page composition without clipping. See the [Round 395 review map](combined/final-batches/batch-02-round395-test-anatomy-outputs082-091-current-review.csv) and [callout repair generator](combined/repair_batch02_test_anatomy_slide31_round395_callout.py). Next is output 92 / Test Anatomy source slide 32 / Fall page 31.

### Round 393 — Test Anatomy outputs 77–80 current-export review

Outputs 77–80 / Test Anatomy source slides 26–27 / exact Fall PDF pages 25–26 were rendered from the latest complete Google PDF at revision `JfSLZ5UrYRWuPA`. Output 77’s editable title, body, faded anatomy image, wash and rotated blue callout match page 25 at full size. Outputs 78–80 show the expected three cumulative paragraph states; output 80 matches page 26 at full size with no clipping or overlap. The callout’s extracted PDF text is garbled because it is rotated, but the visual rendering matches. See the [Round 393 map](combined/final-batches/batch-02-round393-test-anatomy-outputs077-080-current-review.csv). Next is output 81 / Test Anatomy source slide 28 / Fall page 27.

### Round 392 — Test Anatomy outputs 69–76 empty-bullet repair

Current-export inspection found an empty trailing bullet on each of outputs 69–74, the first six cumulative states for source slide 25 / Fall page 24. A revision-guarded native repair removed only those six blank bullet markers; all visible paragraphs remain editable and in the original order. Native readback confirms the expected visible paragraph counts. The fresh 356-page Google PDF at revision `JfSLZ5UrYRWuPA` is 8,878,752 bytes, SHA256 `5fe0e2bbad03eae46bffb4a13391680953a816357488904186b3e2954dcb1f28`. Outputs 69–76 were rendered in sequence, the empty bullets are gone, and output 76 was compared full-size with exact Fall page 24. See the [Round 392 map](combined/final-batches/batch-02-round392-test-anatomy-outputs069-076-empty-bullet-repair-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide25_empty_bullets_round392.py). Next is output 77 / Test Anatomy source slide 26 / Fall page 25.

### Round 391 — Test Anatomy outputs 67–68 current-export review

Outputs 67–68 / Test Anatomy source slides 23–24 / exact Fall PDF pages 22–23 were rendered from the latest complete Google PDF at native revision `z5DgTNEYUwyz1Q` and compared full-size with their sources. Output 67’s three-line takeaway, blue emphasis and poster placement match without clipping. Output 68’s editable title, bullets, diagram and citation fit in source order with no clipping or overlap; arrow direction and dashed-line styling match, while arrowheads are slightly larger than in the source. Native Drive metadata verifies the WIP file and the 356-slide deck revision. See the [Round 391 review map](combined/final-batches/batch-02-round391-test-anatomy-outputs067-068-current-review.csv). Next is output 69 / Test Anatomy source slide 25 / Fall page 24, the first of eight cumulative states.

### Round 390 — Test Anatomy outputs 57–66 current-export review

Outputs 57–66 / Test Anatomy source slides 19–22 / exact Fall PDF pages 18–21 were checked against the fresh complete Google PDF at revision `z5DgTNEYUwyz1Q`. The text extraction confirms source/build order, including the seven cumulative states across outputs 60–66. Outputs 57 and 66 were rendered full-size against exact Fall pages 18 and 21; outputs 58–65 were screened in the current export and retain their Round 344 exact-source visual reviews. Text, code, diagram and poster placement pass without clipping or overlap. Source gray line numbers render darker/black in Google. See the [Round 390 review map](combined/final-batches/batch-02-round390-test-anatomy-outputs057-066-current-review.csv). Next is output 67 / Test Anatomy source slide 23 / Fall page 22.

### Round 388 — Test Anatomy outputs 52–56 body and code alignment

Outputs 52–56 / Test Anatomy source slide 18 / exact Fall PDF page 17 form five cumulative states. A revision-guarded repair corrected the editable body objects’ heading, first-level and deeper bullet indents; lineSpacing is 115.74 and the body transform ends at 1722325 EMU. The editable code objects now use Source Code Pro 16 pt and a source-matched continuation indent. Native readback at `z5DgTNEYUwyz1Q` confirms the styles and 9 pt speaker notes. The fresh complete Google PDF has 356 pages, 8,878,903 bytes, SHA256 `6398111e3ffe66f6b107b0a9e43b5a729bf928a7a84601359dc11c0b92a17d61`. PDF text confirms the build order; output 56 was rendered full-size and compared with exact Fall page 17. Body positions match within 0.05 pt, line spacing matches 45 pt, and code continuation starts are within 5 pt. Source gray code line numbers remain darker/black. No clipping or overlap. See the [Round 388 review map](combined/final-batches/batch-02-round388-test-anatomy-outputs052-056-alignment-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide18_reveals.py). Next is output 57 / source slide 19 / Fall page 18.

### Round 386 — Test Anatomy outputs 47–51 body alignment and code font

Outputs 47–51 / Test Anatomy source slide 17 / exact Fall PDF page 16 are the five cumulative states: heading only; Set up; Run; Check; Cleanup. A fresh native repair set the editable code objects to Source Code Pro 18 pt and aligned the shared body objects with heading indent 21.24 pt, nested indent 37.24 pt, lineSpacing 113.2, and translateY 5080045 EMU. Readback at revision `cVyUw-O-jH7tdQ` confirms the styles. The fresh complete Google PDF has 356 pages, 8,880,135 bytes, SHA256 `9e951ba08fd4ff95c098e64bf1471c113810cab7c7c14d129dbf506a17b4a554`. PDF text confirms cumulative reveal order; the final render matches Fall page 16, with x/y starts within 0.001 pt and line-spacing drift under 0.02 pt per row. Source gray code line numbers remain darker/black, and Source Code Pro is a close substitute for Menlo. No clipping or overlap. See the [Round 386 review map](combined/final-batches/batch-02-round386-test-anatomy-outputs047-051-body-alignment-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide17_reveals.py). Next is output 52 / source slide 18 / Fall page 17.

### Round 385 — Test Anatomy outputs 43–46 current-export review

Outputs 43–46 / Test Anatomy source slides 13–16 / exact Fall PDF pages 12–15 were rendered from the fresh 356-page Google export at revision `qkPyBFnm_AJyhQ` and inspected in source order. Output 45 retains the single All-at-Once brainstorm callout state. Titles, code panels, body text, citations, background, wraps and state order visually match the source; no clipping or overlap was seen. Existing native readback confirms editable text and 9 pt speaker notes. See the [Round 385 review map](combined/final-batches/batch-02-round385-test-anatomy-outputs043-046-current-review.csv). Next is output 47 / source slide 17 / Fall page 16, the first of five cumulative build states.

### Round 384 — Test Anatomy output 42 code font and indentation

Output 42 / Test Anatomy source slide 12 / exact Fall PDF page 11 remains one complete static state. A fresh full-size comparison found that its editable code object had Arial text and continuation lines about 37 pt left of source. A revision-guarded native repair changed the code text to Source Code Pro 23 pt and adjusted continuation indentation, preserving colors and the first line. Readback at revision `qkPyBFnm_AJyhQ` confirms the font and 50.2 pt continuation indent on paragraphs 2–7; speaker notes remain 9 pt. The final 356-page Google PDF is 8,880,302 bytes, SHA256 `9ff19fb259e9b47719f6ac412c7b66ee6420adcb27eeb6230b8fffa0ca602971`; output 42 was rendered at 144 dpi and compared with exact Fall page 11. Code continuation starts are within about 8 pt, first-line/baseline offsets are 5–8 pt, line numbers remain black/darker than source, and no clipping is visible. See the [Round 384 review map](combined/final-batches/batch-02-round384-test-anatomy-output042-code-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide12_code_indent.py).

## Round 383 — Test Anatomy outputs 37–41 body alignment

Outputs 37–41 / Test Anatomy source slide 11 / exact Fall PDF page 10 preserve five cumulative paragraph states. Their editable body text was shifted to the measured source x-coordinates, the block moved up, and lineSpacing was raised to 104.2. A revision-guarded batch updated all five native text objects. Readback at revision `7i9yOGEWTL4lJg` confirms heading and nested-bullet indents, body transform translateY 5080045 EMU, and 9 pt notes. The fresh complete Google PDF has 356 pages, 8,880,315 bytes, SHA256 `bf4f17ca19bd572a13ed5586e052c6791ff1126c457a0e5d5f3055c8c5b992d5`. Pages 37–41 were checked in order; page 37 shows only the heading and pages 38–41 reveal the four bullets cumulatively. The final state’s xMin/yMin values match source within 0.001 pt; 45 pt baselines drift by about 0.014 pt per line. No clipping or overlap. Source gray code line numbers still render black; Source Code Pro remains a close visual substitute for Menlo. See the [Round 383 review map](combined/final-batches/batch-02-round383-test-anatomy-outputs037-041-body-alignment-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide11_bullet_indent.py).

## Round 377 — Test Anatomy output 36 code spacing and body wrap

Output 36 / Test Anatomy source slide 10 / exact Fall PDF page 9 retained editable code and text, but the seven code baselines drifted down by about 9 pt and one long body line wrapped the final word `its` early. A guarded native repair set the code paragraphs to 94.2 line spacing and adjusted the long paragraph's font size and indent; the remaining body paragraphs were restored to their original styles. Readback at revision `-GvEdDQl43yNZg` confirms editable Source Code Pro 23 pt code, editable Times New Roman body text, and 9 pt speaker notes. The fresh Google PDF has 356 pages, 8,880,306 bytes, SHA256 `bdacf99245707516ddc6f25aa20eaacfef0f4fc6276ed70a8860d8bb2fc85c45`. Page 36 was compared at 120 dpi with exact Fall page 9: code line spacing matches the 26 pt source baselines; the long paragraph now wraps `its` on the same line; no clipping or overlap. The first line of that paragraph remains about 9.7 pt left of source, and the source's gray markers render black. See the [Round 377 review map](combined/final-batches/batch-02-round377-test-anatomy-output036-spacing-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide10_spacing.py).

## Round 376 — Test Anatomy output 30 vertical alignment

Output 30 / Test Anatomy source slide 9 / exact Fall PDF page 8 had an editable code overlay and translucent panel sitting low. A guarded native repair at revision `Z2OtXGRN7_-mzQ` shifted both editable objects upward while preserving their scale and -9.3 degree tilt. Readback at revision `lijTrNfVBz8hKw` confirms the code and panel remain separate native objects and speaker notes remain 9 pt. The fresh Google PDF has 356 pages, 8,886,548 bytes, SHA256 `40169f7c04fc4ff67733afea56f9aac6f030882fb1ce9acf5f1d46b4f6e2e658`. Page 30 was compared at 150 dpi with exact Fall PDF page 8: first code word yMin is 91.775233 pt vs 91.775224 pt in source; panel and tilt visually align with no clipping. The Google text uses Arial instead of Menlo, leaving a 3.21 pt left offset and tighter line spacing. See the [Round 376 review map](combined/final-batches/batch-02-round376-test-anatomy-output030-vertical-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide9_vertical.py).


Output 29 / Test Anatomy source slide 8 / exact Fall PDF page 7 had six code rows indented three spaces instead of four, and Google line spacing accumulated about 1.6 pt of downward drift per row. A revision-guarded native repair added the missing editable space on each row and set code paragraph lineSpacing to 94.2. Native readback at revision `7O2RdLqyHwnlpA` confirms editable Source Sans Pro 60 pt title, Source Code Pro 23 pt code, six four-space indents, 94.2 line spacing, and 9 pt notes. The fresh Google PDF has 356 pages, 8,886,547 bytes, SHA256 `39bd59c83f28d158bc417a89e2d8ee20159666d180c9c91e0e47e7046f1921ee`; page 29 was compared at 150 dpi with exact Fall page 7. Line starts and 26 pt baselines align closely; a consistent offset of about 2.5 pt right and 2 pt high and the close Source Code Pro/Menlo substitution remain documented. No clipping or overlap. See the [Round 375 review map](combined/final-batches/batch-02-round375-test-anatomy-output029-indentation-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide8_indentation.py).

## Round 374 — Test Anatomy output 8 numbering and source-font repair

Output 8 / Test Anatomy source slide 3 had only eleven visible line numbers; the source has twelve, including marker 5 on an intentionally blank code line. A guarded native repair restored the complete editable numbered sequence, blank-line leading, Source Sans Pro 60 pt title, Source Code Pro 18 pt code, and one missing indentation space on each indented code row. At revision `BAX0oVmHZCeKYA`, native readback confirms markers 1–12, the source fonts, and 9 pt note runs. Fresh PDF page 8 (from a 356-page, 8,886,385-byte export; SHA256 `c0decef24c811b2e2a2db31da538c976ce94987bd75a6dacf81278c28c209dfc`) was compared at 150 dpi with exact Fall PDF page 3. Code and title now align closely; the blank-line marker remains a few points high. See the [Round 374 review map](combined/final-batches/batch-02-round374-test-anatomy-output008-numbering-font-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide3_blank_number.py).

## Round 366 — output 110 announcement baseline repair

Exact Fall PDF page 2 showed output 110’s “Announcements” heading about 12 pt too high and later lines about 4 pt too high. A revision-guarded native repair moved editable text `p42_i163` down 12 pt and reduced the first announcement paragraph’s `spaceAbove` from about 10 pt to 1 pt. Fresh export at revision `SG3G_fuIpiEUOg`: 356 pages, 8,876,846 bytes, SHA256 `6b72a9a6f5e996e300eda840afad66d12500a0d3a35b858a74fec3c57fb77ff0`. Page 110 was compared at 150 dpi with exact Fall page 2; the heading aligns, and later announcement lines are within a few points. See the [Round 366 map](combined/final-batches/batch-02-round366-inputspace-output110-baseline-review.csv) and [repair generator](combined/repair_batch02_inputspace_slide02_vertical_alignment.py). Batch 2 remains unaccepted.

## Round 365 — output 249 editable label color

Output 249’s native “Black Box / SUT” label rendered white in the current Google export, while the source uses white-outline lettering over the gray box. Slides does not retain that outline effect in its native text styling. A revision-guarded foreground-color update changed only the editable text to the documented dark-gray approximation. The fresh Google export at revision `yxYv83kUuzdScQ` has 356 pages, 8,876,847 bytes, SHA256 `3874aa4946816347ffca5c1dee7592f2857d2aa9198d5bc8e4efe8ae6c64b620`; page 249 was rendered at 150 dpi and compared with exact Fall PDF page 22. The label is now closer in contrast to the source, and the existing editable diagram plus arrow overlay remain intact. See the [Round 365 map](combined/final-batches/batch-02-round365-inputspace-output249-blackbox-label-review.csv) and [repair generator](combined/repair_batch02_inputspace_slide22_blackbox_label.py). Batch 2 remains unaccepted; continue with output 298’s exact-layout source reconciliation and remaining exception follow-up.

## Round 364 — outputs 208–211 editable table-proportion repair

The source table in outputs 208–211 had its first column about 30 pt too wide, narrowing the four value columns. A revision-guarded native update applied measured column widths to all four editable 3×5 tables. The fresh Google export at revision `8BBH0q4d9VJ6Xg` has 356 pages, 8,876,837 bytes, SHA256 `504f83901f7e1547c5a6101b979dc126ffbf41b1fc7a4d8c16fbd250127a97f5`. Focused 150 dpi renders were compared against the source table renders: column boundaries now align closely, output 210 retains the first red diagonal, and output 211 retains the completed X. See the [Round 364 map](combined/final-batches/batch-02-round364-inputspace-outputs208-211-table-repair-review.csv) and [native repair generator](combined/repair_batch02_inputspace_slide13_15_table_proportions.py). Batch-wide review and acceptance remain open; next, continue with unresolved output 298 source reconciliation and detailed exception follow-up.

## Ordered next work and estimates

1. Review the remaining documented source differences against available exact-source evidence and decide which need native repairs. The full current Google PDF has been screened through all 356 pages; outputs 225–356 were checked in R411–415. Native order matches all 356 expanded-map positions, and all 1,441 speaker-note text runs are 9 pt. Prioritize output 298, table proportions at outputs 208–211 and 320, and recorded typography/baseline differences. See [R411–415 maps](combined/final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv), [R416 native order/notes audit](combined/final-batches/batch-02-round416-native-order-notes-audit.csv), and the [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Estimate: 1–2 hours.
2. Resolve output 298 / Input Space source slide 37 / Fall PDF page 36. The decoded Keynote build chunk 2021847 and editable WIP contain four examples; available Fall and LibreOffice PDFs do not show the exact combined table-plus-examples layout. R417 now confirms all four values against the exact decoded source chunk and the editable WIP. A complete exact-revision Keynote PDF is still needed only to compare the combined table-plus-examples layout; preserve that visual-reference exception in the batch acceptance record. Estimate: 30–60 minutes once the source objects are reviewed.
3. Continue authorized materialization work for the current 356-slide package and complete exception disposition. R438's direct PPTX export returned 403; the streamed fetch returned only a 28,202,045-byte user-scoped file reference without a local path. No current local Batch 2 PPTX exists. Keep validating the actual package as soon as an authorized local artifact is available. See the [Batch 2 acceptance checklist](combined/final-batches/batch-02-acceptance.md) and [R438 retrieval evidence](combined/final-batches/batch-02-round438-package-retrieval-recheck.csv).
4. Per the user's 2026-12-04 direction, begin Batch 3's local source inventory, source/build mapping, and reproducible candidate preparation while Batch 2's manual Keynote PDF and local package retrieval remain open. Keep the full-batch Google Drive acceptance sequence in numerical order; do not mark Batch 2 accepted or rename its WIP while any required gate remains open.
5. Batch 1 remains accepted. After Batch 2 passes its acceptance gate, continue Batch 3 full-batch upload, native readback, Google PDF review, and acceptance in numerical order. Keep each full-batch WIP in the shared project root until accepted and named as required. Refresh this plan and the live STATUS document after milestones and about hourly during sustained work.
## Round 348 — Test Anatomy outputs 95–98 baseline repair and current-export review

The latest connected Google PDF at revision `TfvUFQ2da0vxYQ` has 356 pages, 8,877,025 bytes, and SHA256 `c2cfa32e3dae448c3b57dbeed4e022cbbfe25b159b3b20858030ac9da467be39`. Side-by-side 120 dpi renders showed output 95's title/body and outputs 96–98's shared body box above the available source baselines. A revision-guarded update moved output 95's title 6 pt and its six editable narrative boxes 10 pt down, and moved the body boxes on outputs 96–98 down 10 pt. Fresh pages 95–98 align their text baselines with the available source renders. Fresh pages 99–101 were then inspected in their three cumulative states against exact Fall PDF page 36 and decoded chunk order; all three match the source text progression, emphasis, wraps, title/background, and logo placement. Native readback confirms all seven slides remain editable with 9 pt notes. The exact current Test Anatomy `.key` converted with LibreOffice confirms black bullets on output 95 but wraps its subtitle and changes a diagram label; keep that rendering limitation open for exact Keynote-app comparison. See the [outputs 95–98 review map](combined/final-batches/batch-02-round348-test-anatomy-outputs095-098-current-review.csv), [outputs 99–101 review map](combined/final-batches/batch-02-round348-test-anatomy-outputs099-101-current-review.csv), [repair generator](combined/repair_batch02_test_anatomy_outputs095_098_round348_baselines.py), and focused renders under ignored `out/.build/batch-02/round348-output95-98-baseline-verification/`. Next: output 102.

## Round 340 — Batch 2 source-deck divider review

Outputs 1 (`p1`) and 108 (`p40`) are the two generated divider rows in the 356-row map. Native readback confirms their exact source filenames and following topics, centered 24 pt bold Arial filename and centered 28 pt regular Arial topic. The latest Google PDF page 1 and 108 images render the full-slide background as RGB(255,242,204), exactly `#FFF2CC`; text is centered, editable, and unclipped. The local divider builder emits explicit `a:prstGeom prst="rect"` geometry for both text boxes. See the [two-row Round 340 divider map](combined/final-batches/batch-02-round340-divider-review.csv).

## Round 339 — Test Anatomy outputs 31–36 typography and build-sequence repair

The active native deck was read at revision `7XQGXtbllGQAfA` before the repair. Outputs 31–35 / native `r243o31`–`r243o35` were using 27.9 pt dictionary text while retained output 36 / `p11` had been repaired to 31.5 pt. A revision-guarded native update applied 31.5 pt text, 90% leading, matching source-calibrated paragraph spacing/indents, and an editable `(2)` at the start of the second entry in output 35. Native readback at `MptFiGWgiGsHbQ` confirms all five text boxes remain editable and the 9 pt notes remain in place. The fresh Google PDF is 356 pages, 8,876,470 bytes, SHA256 `686cf4d94c3976fea95fa108982ce867a4862bd7f21cd5919aaa4d7e68a4ecbb`. The helper rasterized pages 1–50 before its `pdftoppm` step failed; the saved complete PDF was verified, and pages 31–36 were separately rendered at 120 dpi and compared in source/build order against exact Fall PDF page 9. The sequence and wraps now match closely, no clipping was seen, and the remaining small difference is black Google code markers versus gray source markers. See the [six-row Round 339 map](combined/final-batches/batch-02-round339-test-anatomy-outputs031-036-current-review.csv) and [revision-guarded repair generator](combined/repair_batch02_test_anatomy_output31_35_dictionary.py).

### Round 339 lesson — repair each cumulative build state at its actual paragraph boundary

The five earlier states shared the final slide's editable dictionary text object but had distinct cumulative text lengths. Read each native text object and paragraph boundaries before building requests; apply style ranges only to text already present. Insert the `(2)` marker only in state 5/6, where that entry first appears, and preserve state 6/6 separately. A batch request rejected for an end index one character beyond the object made no changes; reread the revision, correct the boundary, then retry with `requiredRevisionId`. Finally verify native text and paragraph style, export one fresh Google PDF, and inspect the changed states from the saved complete PDF if the helper's bulk raster stage fails.

## Round 332 — Test Anatomy outputs 31–36 initial build-sequence review

The six cumulative outputs for source slide 10 were first screened at 120 dpi from the last complete pre-R330 Google PDF. Their paragraph reveals appeared in the mapped order; output 36 was compared full-size against exact Fall PDF page 9. The initial native text size and wrapping mismatch was resolved in Round 339. See the [initial six-row Round 332 map](combined/final-batches/batch-02-round332-test-anatomy-outputs031-036-current-review.csv).

## Round 331 — Test Anatomy output 30 geometry review

Output 30 / source slide 9 was rendered at 150 dpi from the last complete pre-R330 Google PDF and compared full-size with exact Fall PDF page 8. The source code panel is tilted; Google output 30 shows its text overlay horizontally. The content appears present. Repair the mapped native p10 transform after reading it at the current live revision, then export and compare a fresh Google PDF. See the [Round 331 review map](combined/final-batches/batch-02-round331-test-anatomy-output030-current-review.csv).

## Round 329 — Test Anatomy output 29 current-WIP repair and review

Output 29 / source slide 8 was rendered at 150 dpi from the verified current PDF and compared full-size with exact Fall PDF page 7. The static slide remains editable with 9 pt notes and no clipping, but imported font metrics differ: source PDF fonts are Source Sans Pro for the title and Menlo for code, while native p9 reads Arial 60 pt and Arial 23 pt in scaled frames. Source and Google PDF text bounds document title width/vertical differences and a code-indent mismatch. A revision-guarded native font-family repair changed the title to Source Sans Pro and code to Menlo; readback at revision `NKrW_THKUL1Zjg` confirms both families and preserves the editable text. The connected full-deck export helper has not yet returned a PDF; visual verification remains open. Reread the current revision before any further write. The source/build map and one-row evidence are at [Round 329 review map](combined/final-batches/batch-02-round329-test-anatomy-output029-current-review.csv) and [font repair generator](combined/repair_batch02_test_anatomy_slide8_fonts.py).

## Round 328 — Test Anatomy outputs 22–28 current-WIP review

Outputs 22–28 / source slide 7 were inspected in source/build order from the current WIP PDF at revision `_qhcffK7uHR5gw` (356 pages, 8,876,571 bytes, SHA256 `eae40ef13ffaf5b04b1bebf46ce43e61492fd0c7c0c9561b1e767bc5d92117ab`). The contact sheet shows all seven cumulative reveals in order; output 28 was inspected full-size against exact Fall PDF page 6. Current native reads at this revision confirm output 22 / `r242o22` starts with `Last Time:` and output 28 / `p8` contains the full ordered list; both notes are 9 pt. The editable title, nested bullets, emphasis, wraps, and page fit match without clipping or overlap. See the [seven-row current-review map](combined/final-batches/batch-02-round328-test-anatomy-outputs022-028-current-review.csv).

## Round 325 — Test Anatomy outputs 19–20 native repair and visual review

At current WIP revision `_qhcffK7uHR5gw`, outputs 19–20 were rendered at 150 dpi from the fresh 356-page Google PDF (8,876,571 bytes; SHA256 `eae40ef13ffaf5b04b1bebf46ce43e61492fd0c7c0c9561b1e767bc5d92117ab`) and compared with exact Fall PDF page 5. Both slides preserve Source Sans Pro 60 pt titles, Source Code Pro 18 pt code, 12 ordered markers including marker 5 on the visually blank paragraph, 9 pt notes, and editable diagram elements. The 14 pt Source Sans Pro legend labels fit on one line. Output 19 omits the Error States legend entry; output 20 includes it in state 2/2. Read the [two-row review map](combined/final-batches/batch-02-round325-test-anatomy-outputs019-020-current-review.csv) and revision-specific [R325 style repair](combined/repair_batch02_test_anatomy_slide5_native_font.py), [follow-up](combined/repair_batch02_test_anatomy_slide5_followup.py), and [geometry finish](combined/repair_batch02_test_anatomy_slide5_finish.py).

## Round 324 — Test Anatomy outputs 9–18 native repair and visual review

At native revision `_KHhXxmOJbquQQ`, the live WIP contains 356 ordered slides. The fresh Google PDF has 356 pages, 8,876,191 bytes, SHA256 `819d178c0fecf778148599945fa32e103b9c5e2f8cb4efb4834cd690b1edb5b0`. Outputs 9–18 / source slide 4 / exact Fall PDF page 4 were repaired and reviewed as ten cumulative, animation-free states. Native text remains editable: Source Sans Pro 60 pt title, Source Code Pro 18 pt code, 12 numbered markers including the marker on the intentional blank line, source-aligned indentation, and Source Sans Pro 14 pt single-line captions. The ten-page sequence and final state visually match the exact source without clipping or overlap. See the [Round 324 review map](combined/final-batches/batch-02-round324-test-anatomy-outputs009-018-current-review.csv), [Round 324 native repair generator](combined/repair_batch02_test_anatomy_slide04_native_font.py), and [Round 324 batch diagnostic](combined/final-batches/batch-02-diagnostic.md).

## Round 323 — Test Anatomy outputs 3–7 source-font repair and review

The current 356-slide WIP is revision `BM-jAnGLduUrXg`; the fresh Google PDF has 356 pages, 8,874,342 bytes, SHA256 `f5605e104595ca036bc50e896c8d0db995317301a33a712d59f7c39a8f5cb743`. The exact Fall PDF uses Source Sans Pro on the title and body; Google had substituted Arial while preserving point sizes, widening the text. The tracked repair generator restored Source Sans Pro across the five ordered states and reapplied bold/underline ranges without changing font sizes or paragraph structure. Native readback confirms the family and runs. Outputs 3–7 were inspected in sequence and compared full-size with exact Fall page 2; text proportions/wraps now align with no clipping or overlap. See the [five-row Round 323 review map](combined/final-batches/batch-02-round323-test-anatomy-outputs003-007-current-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_slide07_fontfamily_native.py).

## Round 322 — Test Anatomy outputs 1–41 current-WIP review

The current 356-slide Google WIP is revision `GLFNPIhlQ8pN2A`; its PDF has 356 pages, 8,875,189 bytes, SHA256 `a7fd735960a9d3991e1ccf7330784c5bb7462c5fb849b47c3267109d1d61605e`. Output 21 was repaired and full-size compared with page 6 of the exact-current-Keynote LibreOffice PDF. This is the 38-page PDF (SHA256 `197a262253a5bcf82bf8784939e0a1b6599579f3fde047c981968f8c1937a75c`); Fall's 37-page PDF omits that current slide, while LibreOffice rendering differs on other pages. Use it only for missing current page 6. The Google quote now has seven source-aligned lines; native readback confirms editable Arial 36 pt text and a separate photo. Outputs 1–41 were screened at 150 dpi; output 2 has its earlier Round 310 full-size review, and output 21 passed full-size review. The rest need detailed full-size follow-up. See the [41-row Round 322 map](combined/final-batches/batch-02-round322-test-anatomy-outputs001-041-current-review.csv) and [tracked repair generator](combined/repair_batch02_test_anatomy_slide6_quote_native.py).

## Round 312 — Test Anatomy outputs 42–51 current-WIP review

The fresh connected export at revision `EENXVG5tHbTwhA` contains 356 pages, 8,875,120 bytes, SHA256 `2f27c57fa5569fef9ee328ae32d56aeaf08a7dabeafebe38fcd0a686b179cf0a`. Outputs 42–46 were compared at 120/150 dpi with exact Fall Test Anatomy PDF pages 11–15. Output 45’s editable native callout is 34 pt Arial, white, with exact three-line text and source-like tilt/placement; no clipping was found. Outputs 47–51 are the five cumulative states for source slide 17, with Setup, Run, Check, and Clean up revealed in order. Native objects remain editable. Review rows 42–51 are in [Round 312 evidence](combined/final-batches/batch-02-round312-test-anatomy-outputs042-051-current-review.csv); repair generator: [repair_batch02_test_anatomy_slide15_callout.py](combined/repair_batch02_test_anatomy_slide15_callout.py). Connected PDF/renders and scratch artifacts were removed after review; regenerate when needed.

## Round 309 — current-export visual sweep of outputs 1–267 (screening complete; close review remains)

The current 356-page Google PDF at WIP revision `H2Ce-u2B9Z-R4A` (SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) was paired with the available Fall PDFs for Test Anatomy and Input Space and screened page by page in 34 contact sheets. Outputs 1–267 show the expected content and build progression; no new obvious clipping, overlap, or missing-content issue was seen at contact-sheet scale. The complete native presentation readback confirms 356 slides and exactly 9 pt across all 1,441 speaker-note text runs, with a note body on every slide. This is a current-export screening pass, not Batch 2 acceptance: detailed full-size follow-up, source/build-state reconciliation, and documented exception disposition; live native IDs match all 356 mapped positions, and both divider styles have passed native readback remain open. Output 298 still awaits the requested complete Keynote PDF for exact-revision comparison. At the time of this dated round, Batch 3 full-batch work remained sequenced after Batch 2 acceptance; the 2026-12-05 user direction now permits local Batch 3 preparation while preserving acceptance order. See the [267-row Round 309 current-export review map](combined/final-batches/batch-02-round309-outputs001-267-current-export-screen.csv).

## Round 308 — Input Space source slides 53–57, outputs 328–356 (current-WIP visual double-check passed)

Outputs 328–334 preserve seven BCC states; outputs 335–339 preserve five ECC states; outputs 340–347 reveal the comparison diagram’s nodes and arrows in order; outputs 348–350 preserve the three Recap states with editable text and the mapped source diagram region; outputs 351–356 reveal the final recap in six ordered states. Final states were compared with exact Fall PDF pages 48–52. Current native readback at `H2Ce-u2B9Z-R4A` confirms editable text and build objects, region-level media only where mapped, and 9 pt notes on all 29 slides. The exact source content and visual structure match, with no clipping or unintended overlap. See [Round 308 review map](combined/final-batches/batch-02-round308-inputspace-slides53-57-current-review.csv). Input Space review reaches output 356. Round 309 screened outputs 1–267; finish full-size follow-up and map reconciliation.

## Round 307 — Input Space source slides 51–52, outputs 320–327 (current-WIP visual double-check passed)

Output 320 matches exact Fall page 46, including the editable comparison table. Outputs 321–327 match the seven cumulative states on source slide 52 / Fall page 47 in decoded order, from the bad-news statement through the final higher-order coverage bullet. Native IDs `p86`, `r164o321`–`r164o326`, and `p87` read back with editable text, table/bullets/citation, and 9 pt notes; no full-slide fallback, clipping, or unintended overlap. See [Round 307 review map](combined/final-batches/batch-02-round307-inputspace-slides51-52-current-review.csv). Continue at output 328.

## Round 306 — Input Space source slide 50, outputs 314–319 (current-WIP visual double-check passed)

All six Pairwise Coverage builds match decoded source order; the final state matches exact Fall page 45. The native title/body/citation/rule and progressive bullet markers remain editable; all six notes read 9 pt. The citation stays inside the footer and the nested list does not clip. See [Round 306 review map](combined/final-batches/batch-02-round306-inputspace-slide50-current-review.csv).

## Round 305 — Input Space source slides 48–49, outputs 310–313 (current-WIP visual double-check passed)

Outputs 310–312 preserve three cumulative All Combinations states in chunk order and match the decoded Keynote sequence; output 312’s complete tuple set matches exact Fall page 43. Output 313’s editable product formula and 5×3 native table match exact Fall page 44. Current native readback at revision `H2Ce-u2B9Z-R4A` confirms IDs `r157o310`, `r157o311`, `p83`, and `p84`, native text/table elements, and 9 pt notes on all four outputs. The group has no full-slide fallback, clipping, or unintended overlap. See [Round 305 review map](combined/final-batches/batch-02-round305-inputspace-slides48-49-current-review.csv).

## Round 304 — Input Space source slides 43 and 47, outputs 303–309 (current-WIP visual double-check passed)

Output 303 was checked against exact Fall page 41; outputs 304–309 were checked as six cumulative states against decoded Keynote order and exact Fall page 42. Editable content, table progression and final state match, with no clipping or overlap. Native readback confirms editable text/tables and 9 pt notes. See [Round 304 review map](combined/final-batches/batch-02-round304-inputspace-slides43-47-current-review.csv). Continue at output 298's source discrepancy, then output 310. At the time of this dated round, Batch 3 full-batch work remained sequenced after Batch 2 acceptance; the 2026-12-05 user direction now permits local Batch 3 preparation while preserving acceptance order.

## Round 303 — Input Space source slides 40–42, outputs 300–302 (current-WIP visual double-check passed)

Pages 300–302 of the current Google PDF were compared with exact Fall pages 38–40. Text/code and the two partition-table progression states match; there is no clipping/overlap. Output 302 retains the tracked editable lower-price-table expansion and left shift (49.14 pt each way to maintain its right edge) so table labels do not wrap or clip after Google import. Current native readback confirms the 2×4 and 2×9 tables and 9 pt notes. See [Round 303 review map](combined/final-batches/batch-02-round303-inputspace-slides40-42-current-review.csv). Continue at output 298’s exact-revision discrepancy; then review output 303. At the time of this dated round, Batch 3 full-batch work remained sequenced after Batch 2 acceptance; the 2026-12-05 user direction now permits local Batch 3 preparation while preserving acceptance order.

## Round 302 — Input Space source slide 38, output 299 (current-WIP visual double-check passed)

The current Google PDF page 299 was rendered at 150 dpi and compared with exact Fall PDF page 37. Title, logos and all seven examples match in order, with no clipping or overlap. Native readback confirms editable text, two source logo pictures, and 9 pt notes. See [Round 302 review map](combined/final-batches/batch-02-round302-inputspace-slide38-current-review.csv). No repair required. Continue with output 298's unresolved exact-revision source comparison, then output 300. At the time of this dated round, Batch 3 full-batch work remained sequenced after Batch 2 acceptance; the 2026-12-05 user direction now permits local Batch 3 preparation while preserving acceptance order.

## Round 301 — Input Space source slide 35, outputs 295–297 (current-WIP visual double-check passed)

The current Google PDF pages 295–297 at revision `H2Ce-u2B9Z-R4A` were rendered at 150 dpi and compared with exact Fall PDF page 35 and decoded Keynote build order. Output 295 is the table, 296 adds the question, and 297 adds its answer. Order, layout, text, logos and table match without clipping or overlap. Current native readback for output 297 confirms editable title/code/list/table, two source pictures and 9 pt notes. No repair was needed. See [Round 301 review map](combined/final-batches/batch-02-round301-inputspace-slide35-current-review.csv). Continue at output 298 / exact source page 36; its source-revision comparison remains open. At the time of this dated round, Batch 3 full-batch work remained sequenced after Batch 2 acceptance; the 2026-12-05 user direction now permits local Batch 3 preparation while preserving acceptance order.

## Round 300 — Input Space source slide 34, outputs 285–294 (current-WIP visual double-check passed)

The ten outputs were rendered from the current 356-page Google PDF at revision `H2Ce-u2B9Z-R4A` (8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) and compared in cumulative order with exact Fall PDF page 34 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`) and decoded Keynote chunks. Output 285 is state 1/10; outputs 286–291 add the four-block paragraph and X/Y/Z partitions followed by Steps 2–3; outputs 292–294 progressively reveal the native table header, first row, and representative-value row. Native slide IDs are `p74` and `b2r147s02slide`–`b2r147s10slide`. The source/build order, text emphasis, layout, and table progression match; no clipping or overlap was found. Native readback at revision `H2Ce-u2B9Z-R4A` confirms output 294 has two editable text boxes, three source pictures, one native 3-row table (six top-level elements), and 9 pt speaker notes. No repair was required. See the [10-row current-WIP review map](combined/final-batches/batch-02-round300-inputspace-slide34-current-review.csv).

## Round 299 — Input Space source slides 32–33, outputs 275–284 (current-WIP visual double-check passed)

Outputs 275–284 were rendered from the fresh current Google PDF at revision `H2Ce-u2B9Z-R4A` (356 pages, 8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) and compared in source/build order with exact Fall PDF pages 32 and 33 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). Output 275 / `p72` is the single static All-at-Once Triangle Example; the three recorded chunks compose the poster/movie content and do not require additional reveal states. Outputs 276–284 / `p73`, `r146slide2`–`r146slide9` are nine cumulative paragraph states: Step 1, three-block heading and X/Y/Z partitions, four-block refinement heading and X/Y/Z partitions. The visual review confirms text order, title/logos, code panel, emphasis, wraps, and page fit; no clipping or overlap was found. Native readback of final state `r146slide9` confirms editable title/body and source picture objects, five top-level elements, and 9 pt speaker notes. No repair was required. See the [10-row current-WIP review map](combined/final-batches/batch-02-round299-inputspace-slides32-33-current-review.csv).

## Round 298 — Input Space source slide 31, outputs 268–274 (corrected current-WIP visual double-check passed)

The existing root WIP remains a native 356-slide deck at revision `H2Ce-u2B9Z-R4A`; its fresh Google PDF has 356 pages, 8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`. Outputs 268–274 / native IDs `r140s1`–`r140s7` were rendered locally from this exact connected export at 150 dpi and compared with Fall Input Space PDF page 31 (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the decoded Keynote build chunks 1353796, 1353765, 1353768, 1353777, 1353767, 1353766, and 1971155. All seven cumulative states appear in order with the expected text, nested levels, emphasis, wraps, title, and rule. The final native readback confirms editable text/list content, seven white rectangle masks and seven black ellipse markers, zero image fallbacks, and 9 pt speaker notes. The corrected source-sized markers match the source; no clipping or overlap remains. See the [seven-row current-WIP review map](combined/final-batches/batch-02-round298-inputspace-slide31-current-review.csv) and [tracked repair generator](combined/repair_batch02_inputspace_slide31_bullet_markers.py).

The first marker overlay set was misplaced because it converted 2134×1600 source-render pixels using a mistaken 2134/1280 px-per-point ratio. Round 298 removed that 56-shape set and recreated it using the actual Google page size, 1024×768 pt, so the scale is 2134/1024 = 2.083984 px/pt. This placed masks over the oversized imported glyphs and small editable ellipses at the measured source marker geometry. Keep this page-size-based calibration in future pixel-to-point repairs; inspect a fresh Google PDF after every z-order or geometry change. The narrative remains native editable text and native list formatting.

Continue at output 275 / Input Space source slide 32 / exact Fall PDF page 32. Batch 2 remains unaccepted: output 298 source-revision reconciliation, current-export full-deck review, source/build reconciliation, complete 9 pt notes audit, exception disposition, and all acceptance checks remain open. Batch 1 passed its visual double-check. Do not start Batch 3 until Batch 2 also passes its full visual double-check and acceptance gate.

## Round 297 — Input Space source slide 30, outputs 261–267 (current-WIP visual double-check passed)

The project-root native WIP remains 356 slides at revision `OKuhxARAFD3DBg`. Its fresh Google PDF is 356 pages, 8,871,185 bytes, SHA256 `d85e16114ecae4667ef7d263451420ceec0acbbb8826c0fc360b2f170d7835f3`. Native readback confirms output pages 261–267 are `r137s1`–`r137s7`, each with editable title/body/blue-rule objects, zero image fallbacks, and 9 pt notes. The seven states were rendered at 150 dpi from this exact PDF and compared with exact Fall Input Space PDF page 30 (source SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`) and decoded Keynote build order: source chunks 1458617, 1458585, 1458630, 1458560, 1458562, 1458612, and 1458610 add the first body paragraph, preconditions heading, nested Object.wait() paragraph, inSortedList example, variable-relationships paragraph, specifications paragraph, and final nested extraction paragraph, respectively. Page text extraction confirms each cumulative state exactly; visual inspection found the title, rule, bullet levels, emphasis, wraps, and final content consistent with the source, without clipping or overlap. No repair was required. See the [seven-row current-WIP review map](combined/final-batches/batch-02-round297-inputspace-slide30-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

Continue at outputs 268–274 / source order 31 / exact Fall PDF page 31 (seven ordered states). Output 298's exact-revision source comparison, remaining full-deck review, map reconciliation, complete 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Batch 1's visual double-check passed. Per the user's instruction, do not start Batch 3 until Batch 2's full visual double-check and acceptance also pass.

## Round 296 — Input Space source slide 29, output 260 (current-WIP repair and visual double-check passed)

Batch 1 is accepted and remains at its accepted revision. Batch 2 is active and unaccepted. Round 296 repaired and visually double-checked output 260 / Input Space source slide 29 / exact Fall PDF page 29 in the 356-slide native WIP at revision `OKuhxARAFD3DBg`. The fresh Google PDF has 356 pages, 8871185 bytes, SHA256 `d85e16114ecae4667ef7d263451420ceec0acbbb8826c0fc360b2f170d7835f3`. Native `p69` retains its editable 4×5 table and text; body readback is Source Sans Pro 36 pt with source bold/underline runs, source-aligned bullet/body positions, 104.1667% line spacing, and the text frame moved up 6.82 pt. Focused 150 dpi visual review and exact PDF text-box coordinates now match the source, with no clipping or overlap. The connected export saved the full PDF but its bulk raster step failed; page 260 was rendered locally. Next: outputs 261–267 / source slide 30 / exact Fall PDF page 30 (seven ordered states). Output 298 exact-revision comparison, remaining full-deck review, map reconciliation, all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Batch 1 visual double-check is complete; do not start Batch 3 until Batch 2 passes its full visual double-check and acceptance. No Drive or LibreOffice permission is pending; usage percentages unavailable after the approved helper timed out reading Codex `/status`. `GOAL.md` is unchanged. See the [review map](combined/final-batches/batch-02-round296-inputspace-slide29-current-review.csv) and [native repair generator](combined/repair_batch02_inputspace_slide29_native.py).

## Round 295 — Input Space source slide 28, outputs 256–259 (focused current-WIP double-check passed)

Batch 1 is accepted and remains at its accepted revision. Batch 2 is active and unaccepted. Round 295 double-checked outputs 256–259 / Input Space source slide 28 / exact Fall PDF page 28 against the current 356-slide native WIP at revision `ihgjNUdKSyVtaA`. The fresh Google PDF has 356 pages, 8,871,142 bytes, SHA256 `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`. The four ordered cumulative states match the source build: first body paragraph; second paragraph; nested interface-based partitioning paragraph; final native table. Readback confirms native slide IDs `r194o256`–`r194o258` and `p68`, with 3/3/3/4 page elements, zero image fallbacks, and editable text/table. The visual comparison found no new mismatch, clipping, or overlap. Next: output 260 / source slide 29 / exact Fall page 29. Output 298 exact-revision comparison, remaining full-deck review, map reconciliation, all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Batch 1 visual double-check is complete; do not start Batch 3 until Batch 2 passes its full visual double-check and acceptance. No Drive or LibreOffice permission is pending; usage percentages unavailable after the approved helper timed out reading Codex `/status`. `GOAL.md` is unchanged. See the [four-row review map](combined/final-batches/batch-02-round295-inputspace-slide28-current-review.csv).

## Historical Round 294 — Input Space source slides 26–27, outputs 254–255 (focused current-WIP review passed)

Batch 1 is accepted and its live deck still matches its accepted revision. Batch 2 remains active and unaccepted. Round 294 repaired and reviewed outputs 254–255 / Input Space source slides 26–27 / exact Fall PDF pages 26–27 in the 356-slide native WIP. The current revision is `ihgjNUdKSyVtaA`; the fresh Google PDF has 356 pages, 8,871,142 bytes, SHA256 `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`. Both pages retain editable text/diagrams, zero image fallbacks, and 9 pt notes; source-aligned paragraph starts and wraps now match. The R293 indent-only adjustment was incomplete; R294 added source-calibrated right indents and fixed the wraps on both pages. Known white-outline text and hand-drawn line texture remain readable editable/vector approximations. Next review: outputs 256–259 / Input Space source slide 28 / exact Fall PDF page 28 (four ordered states). Output 298 exact-revision comparison, full-deck review, source/build reconciliation, all-slide notes audit, exception disposition, and Batch 2 acceptance remain open. Batch 1 double-check is complete; do not start Batch 3 until Batch 2 also passes its full visual double-check and acceptance. No Drive or LibreOffice permission is pending; current usage percentages are unavailable after the helper timed out reading Codex `/status`. `GOAL.md` is unchanged. Evidence: [two-row review map](combined/final-batches/batch-02-round294-inputspace-slides26-27-current-review.csv) and [tracked native repair generator](combined/repair_batch02_inputspace_slide26_27_bullet_geometry.py). The fresh connected Google export was saved successfully; its bulk raster stage stopped, so only pages 254–255 were rendered locally and compared with exact Fall PDF pages 26–27. The repair sets source-calibrated `indentStart` and 42 pt `indentEnd` while preserving `indentFirstLine`, bullet markers, text, diagrams, notes, and order.

## Historical Round 293 — Input Space source slide 26, output 254 (interim position repair; superseded by Round 294)

Historical interim status: Round 293 adjusted output 254 / Input Space source slide 26 / exact Fall PDF page 26 in the 356-slide native WIP; Round 294 supersedes that incomplete adjustment. Current revision `qsClQdTVAOU8Ew`; fresh Google PDF: 356 pages, 8,871,147 bytes, SHA256 `90e647c145901595f3f44e10044172db9d3300716766b73d6bc058e274992e34`. Native `p67` has 227 editable elements (194 lines, 33 shapes, zero images), including 19 native arrowheads; notes remain 9 pt. After the indent repair, measured body starts match source at x=90 pt for the first bullet and x=106 pt for the nested bullets; marker positions were preserved. A later check found the paragraph wraps were still wrong, so the initial R293 review was incomplete. Editable white-outline and hand-drawn-stroke approximations remain documented. Round 294 completes the focused review of outputs 254–255. Output 298's exact-revision source comparison, full-deck review, map reconciliation, all-slide notes audit, exceptions, and Batch 2 acceptance remain open. At the time of this Round 294 record, Batch 3 local work was held until Batch 2 acceptance. That earlier sequencing was superseded by the user's 2026-12-05 direction to continue Batch 3 local preparation while keeping full-batch acceptance in numerical order. The Batch 1 double-check is complete: fresh Drive metadata and native Slides readback match the accepted title, project-root parent, 272-slide count, and exact accepted revision `LKa7qE7SnaYQHQ`; therefore the unchanged deck remains covered by its 272-page visual review. Batch 2 still needs its completed current-WIP visual check and acceptance before Batch 3. No Drive or LibreOffice permission is pending; current usage percentages are unavailable after the helper timed out reading Codex `/status`. `GOAL.md` remains unchanged. Evidence: [Round 293 review map](combined/final-batches/batch-02-round293-inputspace-slide26-current-review.csv), [native repair generator](combined/repair_batch02_inputspace_slide26_bullet_indent.py), and [current 356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). The first pass aligned body starts by changing only paragraph `indentStart`, but it did not constrain the right edge and paragraph wraps remained wrong. Round 294 supersedes that interim result by adding a source-calibrated `indentEnd` and reviewing both outputs 254–255. That describes the earlier full-batch acceptance gate; under the 2026-12-05 direction, local Batch 3 preparation continues while full-batch acceptance stays sequential.

## Historical Round 292 — Input Space source slide 25, output 253 (focused current-WIP review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 292 reviewed output 253 / Input Space source slide 25 / exact Fall PDF page 25 in the existing 356-slide native WIP. The fresh Google PDF at revision `ageLQzevTijbbg` has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. Output 253 / native `p66` was rendered at 150 dpi and compared with exact Fall PDF page 25 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The static slide content, editable text, rotated question callout, four partition labels, diagram, and 19 editable arrowheads pass focused review. Native readback confirms 37 top-level elements, zero image fallbacks, the 19 native arrowhead shapes, and 9 pt speaker notes. Two import-specific text-effect approximations remain: editable dark-gray/black text for source white-outline effects on “Black Box / SUT” and “one.” They remain visible and editable. Continue at output 254 / source order 26 / exact Fall PDF page 26. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Evidence: [one-row current review map](combined/final-batches/batch-02-round292-inputspace-slide25-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). No new repair was needed: the Round 191 editable reconstruction of the 19 arrowheads remains in place. Local page renders are ignored evidence under `out/.build/`.

## Historical Round 291 — Input Space source slide 24, outputs 251–252 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 291 repaired and reviewed outputs 251–252 / Input Space source slide 24 / exact Fall PDF page 24 in the existing 356-slide native WIP. Output 251 is build state 1/2 and was compared with the R129 pilot state; output 252 is state 2/2 and was compared with the exact Fall source. The repair restored and resized editable Source Sans Pro callout text and added the missing editable Goal card and text to output 252. Native readback confirms the restored text and 9 pt notes. The fresh Google PDF has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`; the current native revision is `ageLQzevTijbbg`. Both output pages were rendered at 150 dpi and visually reviewed in build order. Round 292 later reviewed output 253; the current queue is output 254 / source order 26 / exact Fall PDF page 26. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Evidence: [two-row current review map](combined/final-batches/batch-02-round291-inputspace-slide24-current-review.csv), [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and [tracked native repair generator](combined/repair_batch02_inputspace_slide24_native.py). Output 251 / native `p64` is state 1/2; output 252 / `p65` is state 2/2. The repair keeps the callouts editable and preserves the ordered static build states. Local render files and the Google PDF are ignored rebuildable evidence under `out/.build/`.

## Historical Round 290 — Input Space source slide 23, output 250 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 290 repaired and reviewed output 250 / Input Space source order 23 / exact Fall PDF page 23 in the existing 356-slide native WIP. Google import rendered the source's 19 curved arrow paths incorrectly and omitted their arrowheads. The repair hides native paths p63_i862–p63_i880 and adds a transparent source-derived overlay containing only the 19 strokes and 19 arrowheads. Text, labels, the four class partitions, nodes, and black-box panel remain editable. Native readback at revision `xVPiRmLXQhWbGA` confirms all 19 paths hidden and the overlay layered above the panel, below its text and the native diagram group. The fresh Google PDF has 356 pages, 8,870,826 bytes, SHA256 `2bce8c9088a9b1fd6573370dfb014cc5a80f9d81c39446101a8e04553ad3b79e`. The helper saved the complete PDF but failed during bulk rasterization; output 250 was rendered locally at 150 dpi and compared with exact Fall PDF page 23. The documented exception remains the imported white-outline effect on “one”; its text remains editable and readable. Round 291 later reviewed outputs 251–252 and Round 292 reviewed output 253; the current queue is output 254 / source order 26 / exact Fall page 26. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Evidence: [one-row review map](combined/final-batches/batch-02-round290-inputspace-slide23-current-review.csv), [updated 356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and [tracked native arrow-overlay generator](combined/repair_batch02_inputspace_slide23_arrows.py).

Native readback confirms `p63` at position 250, 19 hidden malformed arrow paths (`p63_i862`–`p63_i880`), and the 960 × 270 pt transparent image at top-level index 3, above the black-box panel but below the box text and native diagram group. Speaker notes remain 9 pt. The repair does not replace text or nodes with pixels.

The Google export helper saved the complete 356-page PDF, 8,870,826 bytes, SHA256 `2bce8c9088a9b1fd6573370dfb014cc5a80f9d81c39446101a8e04553ad3b79e`, but stopped during bulk rasterization. The affected Google PDF page was rendered locally at 150 dpi and inspected against exact Fall PDF page 23 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). No additional export or shell/network download was used. The focused page review passes. Round 291 later reviewed outputs 251–252; the current next review is output 253 / source order 25 / exact Fall page 25.

## Round 289 — Input Space source slide 22, outputs 240–249 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 289 repaired and reviewed outputs 240–249 / Input Space source slide 22 in the existing 356-slide native WIP. Google import had changed 23 source arrow paths into unusable geometry; the repair hides those paths natively and adds a transparent exact-Fall-PDF overlay containing only the 23 curved/straight strokes and 23 arrowheads. Diagram nodes, text, partitions, labels, and panel remain editable. Native readback for all ten states at revision `5DC8m9Ccqq2VFA` confirms 23 hidden paths and the correctly layered overlay per state. The fresh Google PDF has 356 pages, 8,825,496 bytes, SHA256 `e4d281a0f34224c0ba21eaca634e74487552e92a47b86b166e538e5b2db79a1e`. All ten pages were inspected at 150 dpi in cumulative order; output 249 was compared with exact Fall PDF page 22. The helper saved the complete PDF, but its full-deck raster stage stopped; the ten review pages were rendered locally from that saved PDF. See the 10-row Round 289 review map and the current 356-row source/build map. Round 290 later repaired and reviewed output 250; Round 291 later reviewed outputs 251–252. The current queue is output 253 / source order 25 / exact Fall PDF page 25. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval is pending and no 404 is open. The usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Evidence: [10-row review map](combined/final-batches/batch-02-round289-inputspace-slide22-current-review.csv), [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and [tracked arrow-overlay/native request generator](combined/repair_batch02_inputspace_slide22_arrows.py). Round 290 later reviewed output 250 and Round 291 reviewed outputs 251–252; output 253 / source order 25 / exact Fall page 25 is the current next review.

## Historical Round 287 — Input Space source slide 17, outputs 217–224 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide17_output217_portrait_native.py) recreated the missing output 217 portrait as an editable native picture from a fresh Slides image reference, preserving its original frame and deleting the old invisible object. Native readback at revision `EWkPaIvan8PFWA` confirms output 217's repaired picture and 9 pt notes. The fresh Google PDF has 356 pages, 8,307,726 bytes, SHA256 `4c1271b2123f4d839725394a9b13dbdad62256abe127072d645a67eb2bc8341f`. Outputs 217–224 were rendered at 120 dpi and inspected in build order; output 224 was compared with exact Fall PDF page 17. All eight states pass focused review. The static pale-blue panel's overlap with body text matches the source and remains. See the [eight-row review map](combined/final-batches/batch-02-round287-inputspace-slide17-current-review.csv). Output 298 still needs exact-revision source comparison. Round 288 completed focused review for outputs 225–239; continue at output 240. Batch 2 remains unaccepted.

## Historical Round 286 — Input Space source slide 16, outputs 212–216 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide16_native.py) corrected output 216 in place while preserving the editable photo and Key Idea text. Native readback at revision `000Uwi0PTRs3rw` confirms 356 slides, the photo crop and transform on `p56_i633`, and 36 pt text in `p56_i637`. The fresh Google PDF has 356 pages, 8,291,859 bytes, SHA256 `3377e7083f93be2017552cab6584d71ced044075a12cd8ed407211868baeb757`. Outputs 212–216 were rendered at 150 dpi and inspected in cumulative source-build order; output 216 was compared with exact Fall PDF page 16. All five states pass focused review. The table-width redistribution remains recorded as an editable-object exception. See the [five-row review map](combined/final-batches/batch-02-round286-inputspace-slide16-current-review.csv). At this checkpoint, output 217 was next; Round 287 later reviewed outputs 217–224, and Round 288 later began review at output 225; use the active queue at the top of this plan. Batch 2 remains unaccepted.

## Historical Round 285 — Input Space source slide 16, outputs 212–216 (preliminary inspection; superseded by Round 286)

The existing native WIP at revision `JXFwTOq9372CFw` has 356 slides; its unchanged Google PDF has 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd270c9897c567e1`. The five pages show the cumulative paragraph sequence at outputs 212–215 and the added editable Key Idea callout at output 216. Exact Fall PDF page 16 and the decoded source image show that the same photo is cropped to a portrait view flush at the left, while current output 216 has a wide crop positioned about 58 pt to the right. The native callout text is Source Sans Pro 27 pt and wraps to two lines; the exact source treatment is three lines. Prior Round 181 noted a 36 pt callout repair, but current readback disagrees, so that historical result is not accepted as current evidence. The source's table proportions retain the already documented editable redistribution. No repair has yet been applied and the Google PDF remains pre-repair. Keep the photo and callout as native image/text objects; adjust only those objects, read them back, export once after the repair set, then review all five pages. Batch 2 remains unaccepted.

## Historical Round 284 — Input Space source slide 15, outputs 210–211

Outputs 210–211 are the two ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 15 / exact Fall PDF page 15. Current native readback at revision `JXFwTOq9372CFw` confirms slides `r179o210` and `p55`, 22/23 editable elements, a 3-row by 5-column table, and 9 pt notes. The current 356-page Google PDF (8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`) was reused because no edit followed export. Both pages were rendered at 150 dpi and checked in order; output 211 was compared with exact Fall PDF page 15 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The first red diagonal precedes the completed X, consistent with decoded Keynote order and the earlier pilot; final content and overall layout pass. The existing table repair's source proportion difference remains documented: column 0 +30 pt, columns 1–4 each −7.5 pt. See the [two-row review map](combined/final-batches/batch-02-round284-inputspace-slide15-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted. Continue at outputs 212–216 / source order 16 / exact Fall PDF page 16, five states.

## Historical Round 283 — Input Space source slide 14, output 209

Output 209 is the single static state for `04-408st-input-space-partitioning.key`, source order 14 / exact Fall PDF page 14. Current native readback at revision `JXFwTOq9372CFw` confirms slide `p54`, 21 editable page elements, a 3-row by 5-column table, and 9 pt speaker notes. The current 356-page Google PDF (8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`) was reused because no edit followed its export. Output 209 was rendered at 150 dpi and compared with exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text, table content, source photo, code callout, diagram, examples and overall placement pass. The existing editable table repair preserves a documented source proportion difference: column 0 +30 pt; columns 1–4 each −7.5 pt. See the [current review map](combined/final-batches/batch-02-round283-inputspace-slide14-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted. Continue at outputs 210–211 / source order 15 / exact Fall PDF page 15, two cumulative states.

## Historical Round 282 — Input Space source slide 13, outputs 203–208

Outputs 203–208 are the six ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 13 / exact Fall PDF page 13. At current revision `JXFwTOq9372CFw`, native readback confirms table columns progress from one to five, editable page-element counts of 20/21, and 9 pt speaker-note text on all six states. The current 356-page Google PDF (8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`) was reused because no edit followed its export. All six pages were rendered at 150 dpi and inspected in order; output 208 was compared with exact Fall PDF page 13 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Content, build order, diagram, examples, source photo, and overall placement pass. The existing editable repair changes the table proportions relative to source: column 0 is widened by 30 pt and each of columns 1–4 reduced by 7.5 pt. This is recorded as a focused-review exception. See the [six-row review map](combined/final-batches/batch-02-round282-inputspace-slide13-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted. Continue at output 209 / source order 14 / exact Fall PDF page 14, one static state.

## Historical Round 281 — Input Space source slide 12, outputs 198–202

Outputs 198–202 are the five ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 12 / exact Fall PDF page 12. The [tracked repair generator](combined/repair_batch02_round177_slide12_native.py) calibrates paragraph and bullet starts across all five states while preserving the editable Source Sans Pro 34 pt body, bold “Step 2:” and nested line wrap. Native readback at revision `JXFwTOq9372CFw` confirms the same geometry on all five slides. The fresh connected Google PDF has 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`. Pages 198–202 were inspected at 150 dpi; final output 202 was compared with exact Fall PDF page 12 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text coordinates now match closely. Google bullet markers remain slightly larger than the source. See the [five-row review map](combined/final-batches/batch-02-round281-inputspace-slide12-current-review.csv). Batch 2 remains unaccepted. Continue at output 203 / source order 13 / exact Fall PDF page 13, six states.

## Historical Round 280 — Input Space source slide 11, outputs 180–197

Outputs 180–197 are the 18 ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 11 / exact Fall PDF page 11. The tracked [native repair generator](combined/repair_batch02_inputspace_slide11_native.py) restores Source Sans Pro 59 pt title and 36 pt body and sets body paragraph indents to 21 pt / 11.4 pt. Native readback at revision `uqSebrNSO2wZJA` confirms all 18 positions in order and the repaired styles. The fresh 356-page Google PDF is 8,291,840 bytes, SHA256 `6955b3aa24159a965d62c0a1d0ed676c456c2b154ba27924ba181e2e7f9ce70b`. The 18 pages were inspected at 60 dpi for build progression; outputs 180 and 197 were inspected at 150 dpi, and output 197 was compared with exact Fall PDF page 11 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Content progression, table/sketch/example reveal, text alignment, and final composition pass. A small bullet-glyph size/left-position difference remains; body text starts at the source-like x position. See the [18-row review map](combined/final-batches/batch-02-round280-inputspace-slide11-current-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; output 298 still needs exact-revision source comparison. Continue at output 198 / source order 12 / exact Fall PDF page 12, five ordered states.

## Historical Round 279 — Input Space source slide 10, current-WIP typography and alignment repair

Output 179 / native `p50` is the single static final state of Input Space Keynote source order 10 / exact Fall PDF page 10. The [tracked generator](combined/repair_batch02_inputspace_slide10_body_font.py) restores Source Sans Pro at source sizes for the 59 pt title, 36 pt five-paragraph body, and 32 pt callouts; it reapplies emphasis/colors and sets `indentStart` and `indentFirstLine` independently to align list text and bullets. Native readback at revision `wKfi-QMudtNzZQ` confirms 12 page elements, editable text/callouts/arrows, and 9 pt notes. The fresh connected export is 356 pages, 8,292,978 bytes, SHA256 `d3b85ec2b5cf1bf1b751f5740eacc0cd586c49df692e093a7072950a12ef3e70`. Page 179 was rendered at 150 dpi and compared with exact Fall PDF page 10; font styling, body wraps, list alignment, callout text, and source overlap match closely. Straight editable arrows retain their documented textured-stroke approximation. Batch 2 remains unaccepted. See the [Round 279 review map](combined/final-batches/batch-02-round279-inputspace-slide10-current-review.csv). The current queue continues with output 180 / source order 11 / Fall PDF page 11, which expands into 18 ordered states.

## Historical Round 278 — Input Space source slide 9, nine cumulative states

Outputs 170–178 are the nine decoded ordered states. The current 356-page Google PDF (8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`) at revision `kamQ2zpk7TqJ5g` was reused because no edits had occurred since its export. Pages 170–178 were rendered at 90 dpi and reviewed as a contact sheet against all nine fixed Round 112 pilot states; progression and visible object order match. Output 178 was also inspected at 120 dpi against exact Fall PDF page 9. The straight editable arrow lines are the documented approximation for the source's hand-drawn texture. All nine states pass focused review; Batch 2 remains unaccepted. See the [Round 278 review map](combined/final-batches/batch-02-round278-inputspace-slide09-current-review.csv). Continue at output 179 / source order 10 / Fall PDF page 10.



## Historical Round 277 — Input Space source slide 8, three cumulative states

Outputs 167–169 are the portrait-only reveal, the first-sentence reveal, and the completed narrative/code state. Current native readback at revision `kamQ2zpk7TqJ5g` confirms the order, WIP positions 167–169, object counts, images, and 9 pt notes. The 356-page post-Round-276 Google PDF (8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`) remains the current WIP revision. Its three pages were rendered locally at 120 dpi and compared with the fixed Round 109 pilot states; final state output 169 also matches exact Fall PDF page 8. All three focused comparisons passed. See the [Round 277 review map](combined/final-batches/batch-02-round277-inputspace-slide08-build-review.csv). Continue at output 170 / source order 9 / Fall PDF page 9. Batch 2 remains unaccepted.

## Round 276 — Input Space source slide 7 typography and build-state review

Round 276 corrected the Arial substitution in the leading narrative phrase on both cumulative build states, outputs 165–166. Native Source Sans Pro 36 pt now matches the Fall source and fixed Round 108 pilot; the orange “Saturday” run and Source Code Pro 29 pt code remain unchanged. Revision `kamQ2zpk7TqJ5g` readback confirms seven top-level elements on each slide and 9 pt speaker notes. The fresh 356-page Google PDF (8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`) was rendered locally at 120 dpi for pages 165–166 after the connected helper's bulk render failed. Both states pass focused source/build review. See the [review map](combined/final-batches/batch-02-round276-inputspace-slide07-font-review.csv) and [tracked native repair generator](combined/repair_batch02_inputspace_slide07_source_font.py). Continue at output 167 / source order 8 / Fall PDF page 8. Batch 2 remains unaccepted; output 298's exact-revision comparison is still open.

## Historical Round 275 — output 164 source-font, emphasis and indent repair

Round 275 set the title/body runs to Source Sans Pro after exact Fall page 6 comparison identified Arial substitution and a one-line question wrap. Because changing font family reset bold runs, the generator restores source-confirmed bold ranges and the blue highlight explicitly. The first export then showed paragraph text 20–22 pt too far right, while native bullets stayed at source x positions. Updating only paragraph `indentStart` aligned text without moving bullet glyphs. Fresh readback confirms source family, 41/37 pt hierarchy, emphasis, paragraph indents, and 9 pt notes. Fresh 356-page Google PDF (8,292,923 bytes, SHA256 `e2fcb41c4d92f3b0b4e0ee9758999ca67fa381805e3fed1adfb176b54a103f46`) passes focused review on output 164. See [review row](combined/final-batches/batch-02-round275-inputspace-slide06-review.csv) and [tracked generator](combined/repair_batch02_inputspace_slide06_font.py).

## Historical Round 274 — output 163 connector-path audit and cleanup

Round 273 identified five missing source arrowheads and malformed imported connector paths on output 163. Its experimental overlays failed alignment and were removed. Round 274 supersedes the open-repair status with a native editable reconstruction and focused pass; see the [Round 274 review row](combined/final-batches/batch-02-round274-inputspace-slide05-review.csv) and [repair generator](combined/repair_batch02_inputspace_slide05_connectors.py).

**Historical-entry note:** Every dated round section after the current queue records that round’s state and next pointer, not today’s queue. Use the current ordered work above for live status.

## Historical Round 270 — Input Space Partitioning source slide 2, output 110 (focused review passed with a logged baseline exception)

The build-sequence audit records zero events, zero chunks, and no transition, so output 110 remains one complete static state. Google import rendered the native list bullets too small even though the paragraph markers carried larger styles. The tracked [native repair generator](combined/repair_batch02_inputspace_slide02_bullets_native.py) updates text style across each full paragraph, including its terminating newline; the Slides API then updates the corresponding bullet glyph style. Readback at revision `BaMq4HFJ2e5JVw` confirms 41 pt for the heading bullet, 37 pt for each nested bullet, preserved mixed bold/underline text, and 9 pt notes. The fresh Google PDF is 306 pages, 7,972,039 bytes, SHA256 `6c7855d2087492f6ec281ec5f3283402a1949dac7570669a29edad403055aac4`. Page 110 was rendered at 120 dpi and compared with exact Fall PDF page 2. The text, emphasis, hierarchy, and bullets match closely; no clipping or overlap is visible. The heading baseline is about 12 pt above the source and later list baselines about 3–6 pt above, recorded as a small review exception. See the [review row](combined/final-batches/batch-02-round270-inputspace-slide02-review.csv). Source order 3 is next: 51 cumulative states for Fall page 3; retain current `p43` as state 51 after inserting states 1–50.

## Historical Round 269 — Input Space Partitioning source slide 1, output 109 (focused visual review passed)

The Fall build-sequence audit records zero events/chunks and no transition, so output 109 remains one static source state. The [native repair generator](combined/repair_batch02_inputspace_slide01_visual.py) repairs native `p41` in ordered phases: restore the translucent title card and title z-order; split the source title after “Input Space”; align title paragraphs to source PDF text bounds; separate the body card into an editable rectangle; adjust body text transform and line spacing; then separate the title rectangle from its native text box and position both to source geometry. The title and body remain editable; only the source heron/photo remains a picture. Native readback at revision `WfP3ruy8VZOcVw` confirms the title/body objects and 9 pt notes. The fresh Google PDF has 306 pages, 7,972,051 bytes, SHA256 `8e08a0b4d265eade425cbe548ed43af5385943cd137b8ca7a638db51df37776f`. Page 109 was rendered at 120 dpi and compared with exact Fall PDF page 1; title/body geometry, wraps, panel placement, photo crop, and text line spacing pass without clipping or overlap. See the [review row](combined/final-batches/batch-02-round269-inputspace-slide01-review.csv) and [tracked generator](combined/repair_batch02_inputspace_slide01_visual.py). Continue at output 110 / source order 2 / Fall PDF page 2 after confirming build status.

## Historical Round 268 — Test Anatomy source slide 38, outputs 102–107 (focused visual review passed)

The decoded Keynote audit records one `By Paragraph` event with six chunks. The [tracked native generator](combined/repair_batch02_test_anatomy_slide38_native.py) creates five editable cumulative clones and retains the complete source slide as state 6. It compacts duplicate blank spacer paragraphs, trims each earlier state at its exact paragraph boundary, restores Source Sans Pro, restores bold-underlined Today/Next Time headings and the blue `arrange` emphasis, and corrects measured bullet indents. Native readback confirms `r268o102`–`r268o106`, `p39` at WIP pages 102–107, revision `7HZuMouqKGJUNQ`, with cumulative source order and 9 pt speaker notes. The fresh 306-page Google PDF is 7,971,931 bytes, SHA256 `8e31eb8c48e4db22b3b6ec4e0868ce9394b91b20c7cdfd294a1d01b358dd9fe7`. Pages 102–107 were rendered at 120 dpi and compared with exact available Fall PDF page 37. All six states, heading emphasis, bullet positions, final question line, and page layout pass without clipping or overlap. See the [six-row review map](combined/final-batches/batch-02-round268-test-anatomy-slide38-review.csv), [native generator](combined/repair_batch02_test_anatomy_slide38_native.py), and [source/build sequence audit](combined/final-batches/batch-02-test-anatomy-build-sequences.csv). At the Round 268 checkpoint, the next target was output 109 / next deck source order 1 / Fall PDF page 1; output 108 is the divider. This was completed and reviewed in Round 269.

## Historical Round 267 — Test Anatomy source slide 37, outputs 99–101 (focused review passed)

The decoded Keynote audit records one `By Paragraph` event with three chunks. The [tracked native generator](combined/repair_batch02_test_anatomy_slide37_native.py) duplicated the editable complete slide, trimmed clones at confirmed paragraph boundaries, and moved them after retained output 98 so source order is preserved. It restores Source Sans Pro, explicitly reapplies the source bold-blue `contracts` range and normal paragraph newline (Google resets emphasis when the font family changes), and places an editable 0.80-alpha white wash above the original anatomy image but below title/body/rule/chain. Native readback confirms output99=`r267o99`, output100=`r267o100`, output101=`p38` at pages99–101, revision `U16Bk27o1OUmlA`, with exact cumulative paragraphs and 9 pt notes. The fresh Google PDF is 301 pages, 7,965,362 bytes, SHA256 `097372499b19827fae5489466936f96cc76cd856defefc771b472847d74eb2fb`. Pages99–101 were rendered at120 dpi against available Fall PDF page36; visual order, wrapping, emphasis, faded background, chain logo, and no clipping/overlap pass. No full-slide image fallback was used. See the [three-row review map](combined/final-batches/batch-02-round267-test-anatomy-slide37-review.csv) and [Test Anatomy build-sequence audit](combined/final-batches/batch-02-test-anatomy-build-sequences.csv).


## Historical Round 266 — Test Anatomy source slide 36, outputs 96–98 (focused visual review passed)

The tracked [native repair generator](combined/repair_batch02_test_anatomy_slide36_native.py) duplicates the complete source state, trims three ordered paragraph reveals, removes empty inherited bullets, restores Source Sans Pro 60/36 pt with bold `assume` and `invalidate`, and applies source-measured primary/nested paragraph indents. It keeps the anatomy image and editable 0.80-alpha wash, replaces the chain image with the transparent source asset, and adds the two omitted bottom-left logos as one separate source-exact picture region. Native readback confirms outputs 96–98 at WIP pages 96–98, IDs `r266o96`, `r266o97`, `p37`, revision `4YN4r870m8fQcQ`; nine page elements and 9 pt note runs on each. The fresh 299-page Google PDF is 7,962,161 bytes, SHA256 `d3ec9a8904146d3bb568cc6ca1d3c901b51547902cf78e947f185da385cad288`. Pages 96–98 were rendered at 120 dpi and inspected against Fall PDF page 35; the three cumulative states, emphasis, wraps, logo layout, and no-overlap checks pass. The logo patch is the only added raster region; narrative text remains editable. See the [three-row review map](combined/final-batches/batch-02-round266-test-anatomy-slide36-review.csv) and [build-sequence audit](combined/final-batches/batch-02-test-anatomy-build-sequences.csv). Round 267 subsequently integrated outputs 99–101 for source order 37.

## Round 266 review artifacts

See the [round review CSV](combined/final-batches/batch-02-round266-test-anatomy-slide36-review.csv), [native repair generator](combined/repair_batch02_test_anatomy_slide36_native.py), and [source/build sequence audit](combined/final-batches/batch-02-test-anatomy-build-sequences.csv).

## Historical Round 265 — Test Anatomy source slide 35, output 95 (focused visual review passed)

Output 95 is one static state for source order 35 / available Fall PDF page 34. The tracked [native repair generator](combined/repair_batch02_test_anatomy_slide35_native.py) removes only the full-slide narrative raster, rebuilds the title and six lines as editable text with native paragraph bullets, and retains the Source Sans Pro suffix, blue rule, and separate diagram picture. The speaker-note runs were set to 9 pt. The latest WIP revision is `VEB9f-y6IFj6yQ`; the final geometry adjustment widened the title text frame. The fresh Google PDF is 297 pages, 7,868,814 bytes, SHA256 `985e6c04f39e1698f0050accc6952b59dbe689165d8a19ca267abb47144515cb`. Focused page 95 was compared at full-slide scale with the available Fall PDF page 34: title/suffix, wording, line wraps, vertical layout, and diagram placement match without clipping or overlap. Google renders native bullet markers black, unlike the source’s olive nested markers; the editable native lists are retained and this remains an import-style exception. The available Fall PDF predates the current Keynote revision. Final native readback at revision `VEB9f-y6IFj6yQ` confirms the title-width adjustment, all 10 elements, six native paragraph-bullet text boxes, separate diagram picture, and 9 pt notes. See the [Round 265 review row](combined/final-batches/batch-02-round265-test-anatomy-slide35-review.csv). Continue at output 96 / source order 36 / available Fall PDF page 35.

## Historical Round 264 — Test Anatomy source slide 34, output 94 (focused review passed)

Output 94 is one static state for source order 34 / available Fall PDF page 33. The tracked [native repair generator](combined/repair_batch02_test_anatomy_slide34_native.py) removes the full-slide narrative raster, adds an editable Century Gothic title and four Gill Sans 38 pt bullet paragraphs, retains the Source Sans Pro subtitle and blue rule, and preserves the integration diagram as a separate picture. The first Google export showed long bullets wrapping too early and loose vertical spacing; narrowing the native text frame from 900 to 865 pt and setting 90% line spacing restored source-like wraps and spacing. Native readback at revision `X3KrXwxVyustow` confirms native `p35` at WIP page 94, the retained diagram picture, no narrative raster, and 9 pt speaker notes. The fresh Google PDF is 297 pages, 7,935,130 bytes, SHA256 `d4440865012255d832fdeb2e45b7b5e3ef770fab5cea4a1530e14d6b185d769d`. Focused page 94 was rendered at 150 dpi and compared with Fall PDF page 33; text order, wraps, geometry, and diagram pass without clipping/overlap. The bulk raster helper stopped after page 48; the complete PDF was saved and the focused page render succeeded. See the [Round 264 review row](combined/final-batches/batch-02-round264-test-anatomy-slide34-review.csv). Continue at output 95 / source order 35 / Fall PDF page 34.

## Historical Round 263 — Test Anatomy source slide 33, output 93 (focused review passed)

Output 93 is one static state for source order 33 / exact available Fall PDF page 32. The tracked [native repair generator](combined/repair_batch02_test_anatomy_slide33_native.py) removes the imported full-slide narrative raster and rebuilds the title and four bullets as editable text, retains the separate source diagram picture, and corrects the Source Sans Pro color-run subtitle geometry. Native readback at `p1wMUqHgVFVygQ` confirms `p34` at WIP page 93 and 9 pt speaker notes. The fresh Google PDF is 297 pages, 8,012,120 bytes, SHA256 `8109dc047ff69db393bc5ee4be47e17a7797292e5a7d951c4b3ad5271f6b9fc5`; focused page 93 was rendered at 150 dpi and compared with Fall PDF page 32. Text geometry, line wraps, diagram visibility, and overlap pass. The bulk raster helper stopped after page 52; direct page rendering succeeded. The source PDF predates the latest Keynote, so the newer-revision reconciliation is a deckwide limitation. See the [review row](combined/final-batches/batch-02-round263-test-anatomy-slide33-review.csv). Continue at output 94 / source order 34 / exact Fall PDF page 33.

## Round 262 — Test Anatomy source slide 31, output 91 source-wording correction

The exact Fall source shows “of faults are were integration-related³,” with “are” struck through and “were” retained. Round 261 had dropped “were” and its strike-through; Round 262 repaired native `p32_i549` in place using the tracked [repair generator](combined/repair_batch02_test_anatomy_slide31_native.py), preserving editable text and styling only `are` with strikethrough. Native readback at revision `UQseosHev_Xl9w` confirms the exact wording/format and 9 pt notes. The fresh Google export is 297 pages, 8,069,295 bytes, SHA256 `b583ee885042a3f1f854914cac3d3e595b00af02e09876c034741c3acdcd38c9`; the saved PDF was inspected at 150 dpi on page 91 against Fall PDF page 30. The helper’s whole-deck raster stage failed after producing a valid PDF; a focused Poppler render verified page 91. See the [Round 262 correction review](combined/final-batches/batch-02-round262-test-anatomy-slide31-correction-review.csv). This correction supersedes Round 261’s preliminary PASS; no slide-specific exception remains. At that checkpoint, the next slide was output 92 / source order 32 / exact Fall PDF page 31; output 92 is documented immediately below, and the live plan now continues at output 93.


## Round 262 — Test Anatomy source slide 32, output 92

Round 262 repaired and reviewed output 92 / Test Anatomy source slide 32 / exact Fall PDF page 31. The source audit records zero decoded build events/chunks and no transition, so this is one static state. Native `p33` retains the editable title, body, callout text/card, percentage, and citation, plus separate editable anatomy and comic pictures and a 0.80-alpha wash. Google import had lost the wash, substituted Arial, wrapped the callout, split the percentage, and generated citation marker `1.`; the native repair restores the wash and Source Sans Pro styles, source-matched callout with editable struck-through “are” and retained “were,” fit for `25%`, and explicit editable citation number `3.`. Native readback at revision `1Y7-W5FRl6TzHw` confirms the exact callout run formatting and 9 pt notes. The latest 297-page Google PDF is 8,066,648 bytes, SHA256 `ed84b074e1a18ab68a394e1f4ed3e179b7eac9aa963dad260ec9e9cad4d20d16`; page 92 was rendered at 150 dpi and compared with exact Fall PDF page 31. The helper’s bulk raster step failed after saving the PDF; the focused page render verified it. See the [Round 262 output 92 review](combined/final-batches/batch-02-round262-test-anatomy-slide32-review.csv) and [tracked native repair generator](combined/repair_batch02_test_anatomy_slide32_native.py). Continue at output 93 / source order 33 / exact Fall PDF page 32.

## Round 261 — Test Anatomy source slide 31, output 91

Output 91 is one static state for Test Anatomy source order 31 / exact Fall PDF page 30; the Keynote records zero build events/chunks and a 2-second Magic Move transition, which is removed from the static Google output. The [tracked native repair generator](combined/repair_batch02_test_anatomy_slide31_native.py) repairs editable image layering, the faded anatomy background, title/body/callout placement, citation layout, and the imported citation number. Google’s automatic list marker rendered `1.` although the exact source says `3.`; the native repair removes the generated bullet and adds an editable `3.` text object. Native readback at revision `b69oZQrIFR7FcA` confirms 297 ordered slides, native `p32` at WIP page 91, and all note runs at 9 pt. The fresh 297-page Google PDF is 8,069,197 bytes, SHA256 `e410544fdd69dc7cc06077de8aa40ab8e05cf0acf2e210644a19a8d7beeeefca`; page 91 was rendered at 150 dpi and inspected against exact Fall PDF page 30 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The [one-row review map](combined/final-batches/batch-02-round261-test-anatomy-slide31-review.csv) and [356-row live map](combined/final-batches/batch-02-expanded-slide-map.csv) record source/native alignment and evidence. This preliminary pass was superseded after a closer source check found the struck “are” and retained “were”; Round 262 repaired and verified that wording. See the Round 262 correction review above. Continue at output 93 / source order 33 / exact Fall PDF page 32; Batch 2 remains unaccepted.

## Round 260 — Test Anatomy source slide 30, outputs 83–90

Round 260 expanded eight ordered cumulative states for Test Anatomy Keynote source order 30 / exact Fall PDF page 29. The tracked [native repair generator](combined/repair_batch02_test_anatomy_slide30_native.py) preserves editable text and callout shapes, repairs the callout line breaks and paragraph fit, and applies a measured transform scale to the editable full-slide wash because Google Slides normalized its created rectangle to a 3,000,000-EMU base size. Native readback confirms outputs 83–90 in order at revision `0i912R7PZDWh3g`; each note reads 9 pt. All eight pages in the fresh 297-page Google PDF were rendered at 150 dpi and reviewed against the exact Fall PDF and decoded build sequence. The [review map](combined/final-batches/batch-02-round260-test-anatomy-slide30-review.csv) records the source/build states, native IDs, and evidence. The map has 297 contiguous live positions and 59 outputs awaiting integration. Continue at output 91 / source order 31 / exact Fall PDF page 30.

## Round 259 — Test Anatomy source slide 29, output 82

Source order 29 has zero decoded build events/chunks and no transition. Native readback confirms source candidate slide 29 is `p30` at WIP page 82, with its title and source picture objects retained and speaker-note runs at 9 pt. The Google PDF page 82 was visually compared with exact Fall PDF page 28 and matches without a visible difference; no repair was needed. The [Round 259 review map](combined/final-batches/batch-02-round259-test-anatomy-slide29-review.csv) records the comparison. The WIP revision and PDF are unchanged from Round 257.

## Round 258 — Test Anatomy source slide 28, output 81

Source order 28 has zero decoded build events/chunks and no transition. Native readback confirms source candidate slide 28 is `p29` at WIP page 81, with its title and source picture objects retained and speaker-note runs at 9 pt. The Google PDF page 81 was visually compared with exact Fall PDF page 27 and matches without a visible difference; the slide remains static and needed no repair. The [Round 258 review map](combined/final-batches/batch-02-round258-test-anatomy-slide28-review.csv) records this comparison. The WIP revision and PDF are unchanged from Round 257.

Round-specific records below preserve evidence as it stood at that point. Their next-step pointers are historical; use this opening checkpoint and the ordered queue below for current work.
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 276 repaired outputs 165–166; Round 277 reviewed source slide 8 states at outputs 167–169; Round 278 passed all nine cumulative states of Input Space source slide 9, outputs 170–178. Their sequence at current WIP positions matches the fixed Round 112 nine-state pilot, and output 178 matches exact Fall PDF page 9. The current native revision remains `kamQ2zpk7TqJ5g`; current Google PDF: 356 pages, 8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`. The editable straight-arrow approximation of the source hand-drawn paths remains documented. The 356-row map is contiguous. Output 298 still needs exact-revision source comparison. Drive and LibreOffice permissions are active; no approval or 404 is pending. Usage percentages unavailable after the helper timed out reading Codex `/status`; 97%/100% is historical. `GOAL.md` is unchanged.

## Round 257 — Test Anatomy source slide 27, outputs 78–80

Round 257 expanded the three ordered paragraph states for Test Anatomy Keynote source order 27 / exact Fall PDF page 26. The [native repair generator](combined/repair_batch02_test_anatomy_slide27_native.py) repairs the editable picture/title/body layering, inserts two clones, and trims the body to the first and first two paragraphs. Final native readback confirms `r257o78`, `r257o79`, and retained `p28` at WIP pages 78–80, no empty terminal bullet, and 9 pt notes. The [three-row review map](combined/final-batches/batch-02-round257-test-anatomy-slide27-review.csv) records each state and focused Google PDF comparison.

The latest verified WIP still has 290 ordered slides at revision `je_Fbhs539Wopw`; the last checked Google PDF is 290 pages, 8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`. The source/build map has 290 contiguous live positions and 66 rows awaiting integration. Continue at output 81 / Test Anatomy source order 28 / exact Fall PDF page 27.

## Round 256 — Test Anatomy static source slide 26, output 77

Output 77 is Test Anatomy Keynote source order 26 / exact Fall PDF page 25. The source inventory records one `All at Once` chunk and no meaningful intermediate state, so the source remains one complete static slide. Repair generator: [editable native repair](combined/repair_batch02_test_anatomy_static_slide26_visual.py). Review record: [one-row map](combined/final-batches/batch-02-round256-test-anatomy-slide26-review.csv).

Fresh native readback confirms output/WIP page 77 is `p27`, the deck remains 288 slides at revision `f9hdxmSvX7Gd2g`, and the speaker note runs are 9 pt. The title, body, syntax-highlighted code, callout polygon, and callout text are editable. The anatomy poster remains an editable picture behind an editable 0.80-alpha white rectangle; the whole slide is not flattened. Google import had reduced the source callout to 15.91 pt and removed its line tilt. The repair restores 34 pt Arial, bold `Observe:`, the source break after “only,” and a transform aligned to the banner. Focused Google PDF page 77 matches the callout angle, width, line positions, and source layout.

The fresh Google export is 288 pages, 8,047,679 bytes, SHA256 `d0b61069ce8f3be830820d2938f5845f9731bc86cf5d4bb411880196e48391c6`. It was materialized using the connected Drive fetch with bounded `include_base64: true`, then page 77 was rendered locally and inspected against `slides/f26-pdfs/03-408st-Test-Anatomy.pdf`, page 25 (37 pages, SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The source/build map now records the native position and review evidence; 288 of 356 output rows have live positions and 68 remain to integrate. No Drive call returned 404. Fresh metadata confirms the canonical WIP ID and its project-root parent. Continue at output 78 / source order 27 / exact Fall PDF page 26; expand its three paragraph states in order, then continue source order. Batch 2 remains unaccepted. The full-batch review, output 298 source-revision reconciliation, notes audit, exception log, and acceptance gate remain open.


## Round 254 — Test Anatomy static source slide 24, output 68

Output 68 / native `p25` is Test Anatomy Keynote source order 24 / exact Fall PDF page 23. The source-node audit confirms zero build events, chunks, or transitions, so preserve one static state. The tracked [title fit](combined/repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](combined/repair_batch02_test_anatomy_slide24_bullet_colors.py), and [source-aligned bullet text](combined/repair_batch02_test_anatomy_slide24_bullet_alignment.py) repair the existing WIP in place. The two-line headline overflow was corrected while preserving separate editable title, suffix, and superscript number. Source-green second-level bullets were rebuilt as five editable `#4D6600` circles; their text paragraphs have no list glyph and align at the source x=122.6 pt column. The primary Driver/Stub bullets remain native list paragraphs. The footer citation, body text, 3 component boxes, labels, and dashed arrows remain native; no slide image fallback was used.

Fresh native readback confirms 281 WIP slides at revision `eGpJyi6IoVLjAw`, output/page 68 is `p25`, the slide has 29 editable elements and zero image elements, and speaker notes are 9 pt. The fresh Google PDF has 281 pages, 8,037,237 bytes, SHA256 `b389cb68cf41907481ddadf987cddedba737ac9a58ae6d198408d341db2bf0c8`. The export helper saved the PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered page 68, then it was inspected against exact Fall PDF page 23 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). Title and subtitle one-line wraps, body line breaks and indents, bullet colors, citation, component boxes, labels, and dashed-arrow direction pass focused review. See the [review row](combined/final-batches/batch-02-round254-test-anatomy-slide24-review.csv) and the [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). The WIP has 281 ordered slides; 75 map rows still lack a live position. Continue at output 69 / source order 25 / exact Fall PDF page 24, with eight cumulative build states. Batch 2 remains unaccepted.

## Round 253 — Test Anatomy static source slide 23, output 67

Output 67 / native `p24` is Test Anatomy Keynote source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero build chunks, and no transition, so preserve one static state. The [tracked visual repair generator](combined/repair_batch02_test_anatomy_static_slide23_visual.py) removes the import-only blank paragraph and bullet indent, restores 36 pt Source Sans Pro with the source blue/bold “Doubles” run, and aligns a transparent editable text box to the source. A first export revealed that the 450 pt imported box still wrapped “choose”; widening to 480 pt restored the exact three-line headline without moving the editable poster image. Native readback at revision `lCLL2S5MClSgyw` confirms the 2-element slide: editable poster `p24_i497` plus headline `p24_i498`; speaker notes read 9 pt. The fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered after the full-deck helper raster step stopped, then compared to exact Fall page 22. Poster brightness/crop and headline placement align closely, with no clipping or overlap. See the [review row](combined/final-batches/batch-02-round253-test-anatomy-slide23-review.csv). The live map remains 281 unique contiguous positions, with 75 of 356 output rows unmapped. Continue at output 68 / source order 24 / exact Fall PDF page 23.

## Round 252 — Test Anatomy source slide 22, outputs 60–66

Outputs 60–66 are the seven ordered cumulative states for Keynote source order 22 / exact Fall PDF page 21. The [tracked native repair generator](combined/repair_batch02_test_anatomy_slide22_native.py) duplicates the full final state, removes future list content at exact paragraph boundaries, and repairs the two editable list-box widths after export showed “Easier fault isolation” and “No false negatives” wrapping. State order is arrow, three right-side list paragraphs, then three left-side list paragraphs. Native readback at revision `RQiPY6Q2Y7_XrA` confirms the six clones and retained final slide in WIP pages 60–66, editable title/body/list/arrow/rule, 0.80-alpha editable image wash, and 9 pt notes on every state. The fresh Google PDF has 281 pages, 8,093,493 bytes, SHA256 `83176b49e911e5254184d6c23822fff14198fc872c9348f0f36dd932bed532ff`. The Slides helper saved the valid PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered pages 60–66, which were inspected against the exact Fall PDF. The list widths now keep both longest phrases on one source-like line. See the [seven-row review map](combined/final-batches/batch-02-round252-test-anatomy-slide22-review.csv). The 356-row live map now has 281 unique contiguous WIP positions and 75 unmapped rows. No Drive calls returned 404; the current project-root, Slides, and Docs reads succeed. Continue at output 67 / source order 23 / Fall PDF page 22.

## Round 251 — Test Anatomy static source slide 21, output 59

Output 59 / native `p22` is Test Anatomy Keynote source order 21 / exact Fall PDF page 20. The source sequence and node audits report zero build events, chunks, or transitions, so retain one complete static slide. The [tracked repair generator](combined/repair_batch02_test_anatomy_static_slide21_visual.py) restores editable title/image layering and the 0.80-alpha wash; title/body use Source Sans Pro, code uses Source Code Pro 21 pt. The source-measured code frame is x=46.5 pt/right=936.2 pt/top=527.5 pt/bottom=634.5 pt. Source line starts were aligned separately: set paragraph indents to 27.7/7.5 pt and restore one missing monospaced leading space on each indented line. Native readback at revision `7v4GirVcHJhUbQ` confirms the 275-slide order, editable source objects, and 9 pt notes. The fresh 275-page Google PDF is 8,078,834 bytes, SHA256 `e2f7ba37686f865f79cc98ab955a4006d7357dab2d1424b1095b9e479f4f7c03`; page 59 closely matches exact Fall page 20. See the [review row](combined/final-batches/batch-02-round251-test-anatomy-slide21-review.csv). Continue at output 60 / source order 22.

## Round 250 — Test Anatomy static source slide 20, output 58

Output 58 / native `p21` is Test Anatomy Keynote source order 20, converted slide 20, and exact Fall PDF page 19. The source inventory records no build events, chunks, or transitions; preserve one complete static state. The [tracked visual repair generator](combined/repair_batch02_test_anatomy_static_slide20_visual.py) keeps the title, body, code, image, rule, and wash editable, restores Source Sans Pro with bold topic labels and Source Code Pro 21 pt, and aligns code frame bounds and paragraph indents against the source PDF. Native revision `JRMrRdPlC8nzSw` confirms correct order and 9 pt notes. The fresh 275-page Google PDF is 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 passes exact Fall PDF page 19 review. See [review map](combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv).

## Historical ordered steps before Round 268

The numbered plan below was superseded when Round 268 integrated outputs 102–107. Use the current ordered plan near the top of this file. Output 298 was at WIP page 248 at this historical checkpoint; after Round 271 it maps to WIP page 298. Its exact-revision source reconciliation remains open.

## Round 248 — Test Anatomy source slide 18, outputs 52–56

Outputs 52–55 are inserted cumulative states 1/5–4/5; retained native `p19` is output 56 / 5/5. The [tracked generator](combined/repair_batch02_test_anatomy_slide18_native.py) trims the editable body at the five verified Keynote paragraph boundaries, removes empty terminal bullets, and places a 0.80-alpha white wash over the faded anatomy background while preserving the title, code, body, rules, and separate movie poster. Native readback at revision `0J1DPENMxTP74w` confirms the 275-slide order, paragraph counts, editable source elements, and 9 pt notes. The fresh Google PDF is 275 pages, 8,078,009 bytes, SHA256 `17bff04443545aae9f762d994f974617007fb9619d97fca17d355fe945948e2c`; pages 52–56 were inspected against exact Fall PDF page 17 and all five decoded Keynote chunks. All five states pass focused visual review. The [five-row review map](combined/final-batches/batch-02-round248-test-anatomy-slide18-review.csv) records each state. The 356-row map now has 275 unique contiguous live positions and 81 unmapped outputs. Continue at output 57.


## Round 247 — Test Anatomy source slide 17 build expansion

Outputs 47–50 are native cumulative states 1/5–4/5 cloned from the complete source slide; retained `p18` is output 51 / 5/5. The [tracked generator](combined/repair_batch02_test_anatomy_slide17_native.py) trims the editable body at exact paragraph boundaries, removes empty inherited bullets, and repairs the image/title layer with a 0.80-alpha white wash. Native readback confirms 271 ordered slides at revision `K7t2tXo2KwBuUA`, five cumulative text states, preserved editable objects, and 9 pt notes. The fresh Google PDF (271 pages, 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`) was inspected on pages 47–51 against exact Fall PDF page 16 and the decoded build sequence; the helper rendered the needed pages before its bulk pass stopped at page 58. The same round corrected output 9's map position from 8 to 9 based on native order. Map positions are unique and contiguous 1–271; 85 outputs remain unmapped. See the [five-state review map](combined/final-batches/batch-02-round247-test-anatomy-slide17-review.csv), [order reconciliation](combined/final-batches/batch-02-round247-live-order-reconciliation.csv), and [generator](combined/repair_batch02_test_anatomy_slide17_native.py). Continue at output 52.

## Round 246 — Test Anatomy static slide repair

Output 46 / WIP page 46 / `p17` is source slide order 16, with no source builds or transition. The title had been hidden behind the anatomy image; native z-order repair and a 0.80-alpha white wash restored the title and source contrast while keeping the image, code, and body editable. Native notes are 9 pt. The full 267-page Google PDF SHA256 is `c19734c64c6c469ef59dec00b6c790d6cd7f2f19354ee263622c64219212b8fc`; its page 46 was checked against exact Fall PDF page 15. The helper bulk render stopped after 58 images, so the valid PDF remains the visual evidence and full batch rendering/review remains open. See the [review map](combined/final-batches/batch-02-round246-test-anatomy-slide16-review.csv) and [repair generator](combined/repair_batch02_test_anatomy_static_slide16_visual.py). Next: output 47, source slide order 17.

## Round 245 — Test Anatomy outputs 42–45 visual/source alignment (focused review passed)

The source sequence inventory confirms source slide orders 12–14 have no build events, explicit builds, or transitions; keep each as one complete static slide. Source order 15 has one All-at-Once event, already represented by output 45 as the complete static state. The tracked [visual repair generator](combined/repair_batch02_test_anatomy_static_slides12_15_visual.py) moves each anatomy image behind a 0.80-alpha white wash and restores editable title/content layering on outputs 42–45. Native revision `VzQEExqA9eE5Kg` confirms the 267-slide deck order, wash, and 9 pt notes. The fresh Google PDF is 267 pages, 8,036,340 bytes, SHA256 `38fc1f38eb649542f17b3bf56f4f93da9160d9ecaf99938407086523993fddd9`; pages 42–45 were inspected against exact Fall PDF pages 11–14. See the [review map](combined/final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv). Next continue at output 46.

## Round 242 — Test Anatomy source slide 7, outputs 22–28 (focused review passed)

The same native root WIP now has 258 ordered slides at revision `1RuIjKjzYzw8oQ`. Outputs 22–27 were inserted before output 28; the six states reveal paragraphs 1–6 and the retained final state shows all seven. Native readback confirms 9 pt notes. Google PDF pages 22–28 were inspected; page 28 matches exact Fall PDF page 6. Output 22 received an in-place empty-bullet formatting repair and a fresh PDF check. The export is 258 pages, 8,000,896 bytes, SHA256 `23a9d17d766ce6f4602158a2ed418cc248cfb43d9ac4adc5fcd1ba24b2063d13`. See the [review map](combined/final-batches/batch-02-round242-test-anatomy-slide7-review.csv) and [native generator](combined/repair_batch02_test_anatomy_slide7_native.py). The source/build map has 98 outputs without live positions. Next: outputs 31–35, then 37–40.

## Round 219 — Input Space slide 43, output 303 (focused review passed)

Output 303 / WIP page 185 / Keynote slide 43 / Fall PDF page 41 is one complete static state. The editable prompt, code, rotated blue card and 3×9 table match the exact PDF. Native notes are 9 pt. See the [review map](combined/final-batches/batch-02-round219-slide43-review.csv).

## Round 218 — Input Space slides 41–42, outputs 301–302 (focused review passed)

Both static outputs match exact Fall PDF pages 39–40. Native tables, code, prompt and 9 pt notes were read back; see the [two-row review map](combined/final-batches/batch-02-round218-slides41-42-review.csv).

## Round 217 — Input Space slide 40, output 300 (focused review passed)

Output 300 / WIP page 182 matches exact Fall PDF page 38: editable discount-code example and prompt, with 9 pt notes. See the [review map](combined/final-batches/batch-02-round217-slide40-review.csv).

## Round 216 — Input Space slide 38, output 299 (focused review passed)

Output 299 / WIP page 181 matches exact Fall PDF page 37: title and all seven editable example bullets in order; 9 pt notes. The source/build map now records it as one static state with no animation builds. See the [review map](combined/final-batches/batch-02-round216-slide38-review.csv).

## Round 215 — Input Space Keynote slide 37, output 298 (best-available-source review)

Output 298 is WIP page 180 / source Keynote slide 37 / Fall PDF page 36, one All-at-Once state. Native readback confirms editable source text, a native 3×5 table, four example values, two triangle pictures, a rule, and 9 pt notes. The current WIP is readable and follows the selected Keynote content. Fall PDF page 36 has the table without examples; page 37 has a separate seven-item list. These pages do not provide an exact same-slide reference for the combined Keynote layout. Keep the complete-deck manual export request in [MANUALLYCONVERT.md](MANUALLYCONVERT.md); this documented source exception remains open for final acceptance. See the [one-row review map](combined/final-batches/batch-02-round215-slide37-review.csv).

## Round 214 — Input Space Keynote slide 36, outputs 295–297 (focused review passed)

The three cumulative states occupy WIP pages 177–179 / Fall PDF page 35. At revision `RgXSo9Y7ZzvrZQ`, native IDs `p75`, `b2r148s2_slide`, and `b2r148s3_slide` are ordered and editable; all have 2×5 tables and 9 pt notes. Pages were rendered at 150 dpi and reviewed against the exact PDF. No slide-specific exception remains. See the [three-row review map](combined/final-batches/batch-02-round214-slide35-review.csv). Continue to output 298.

## Round 213 — Input Space slide 34, outputs 285–294 (focused review passed)

Outputs 285–294 occupy WIP pages 167–176 and represent seven cumulative paragraph states followed by the header, first-row, and second-row table states for Keynote slide 34 / Fall PDF page 34. The ten-slide group was already in the native WIP; no rebuild or re-import was needed. Readback at revision `RgXSo9Y7ZzvrZQ` confirms all ten ordered IDs, editable Source Sans Pro text and native tables, and 9 pt notes. A current Google PDF export was rendered at 150 dpi and compared with the exact Fall page. The final table values and progression match; no slide-specific exception remains. See the [ten-row review map](combined/final-batches/batch-02-round213-slide34-review.csv). This was the next group at Round 213; Round 214 reviewed outputs 295–297, then Round 215 reviewed output 298. These were the next rows at Round 215; R216–R220 have since reviewed outputs 299–309. Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43.

## Round 212 — Input Space slide 33, outputs 276–284 (focused review passed)

Outputs 276–284 occupy WIP pages 158–166 and represent all nine ordered cumulative paragraph states from Keynote slide 33 / Fall PDF page 33. The tracked [native repair generator](combined/repair_batch02_inputspace_slide33_native.py) restores bold Step 1, source list indents, line spacing, and the final sentence width on the existing slides. A fresh 238-page Google PDF at revision `RgXSo9Y7ZzvrZQ` was visually checked at 150 dpi against the exact Fall PDF. The final export is 7,451,997 bytes, SHA256 `8267700b7fa876834ea72d9a2f6dc6634dc8ec3d6e8ab87a92ceb3ddcfc1d3e9`. Native readback confirmed order, editable Source Sans Pro text, title/icons/rule, and 9 pt notes. No slide-specific exception remains. Continue at output 285 / WIP page 167 / source slide 34. See the [nine-row review map](combined/final-batches/batch-02-round212-slide33-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

## Round 209 — Input Space slide 32, output 275 (focused review passed)

Output 275 is WIP page 157 / existing native slide `p72`, representing one complete static state for source Keynote slide 32 / exact Fall PDF page 32. The tracked [native repair generator](combined/repair_batch02_inputspace_slide32_native.py) restores Source Sans Pro title/body styles and keeps the code editable in the project-verified Source Code Pro 21 pt. Google accepted the native `Menlo` family in readback but exported it as Times New Roman, visibly compressing the code; inspect the Google PDF's embedded font list, not native family metadata alone. Source Code Pro embeds and reproduces the Menlo line widths.

The imported code text-box outline was 27 px too wide and 53 px too tall. Its text remains in the original editable object; the repair hides only the defective outline and adds a separate editable dashed rectangle measured against the exact source page. Measure frame bounds on all four sides, as well as text baselines, before concluding geometry matches. The poster image, code, syntax colors, title, and body remain editable native objects. Native readback confirms eight page elements and 9 pt speaker-note runs.

The fresh connected Google PDF is 238 pages, 7,451,870 bytes, SHA256 `12c8c5cb656be8d16e3899ab3c425097d945aca42a3441f4f6cc5c18864d3b5c`; deck revision `pn2_2cLrzsH4dA`. WIP page 157 was rendered at 150 dpi and compared with exact Fall PDF page 32 (source SHA256 `e910f209459127af4b79c1fe4378af48b9d8fa0e917c60c6`). Text baselines align within two PDF points and frame bounds within four pixels on the 2134×1600 render. The [review map](combined/final-batches/batch-02-round209-slide32-review.csv) records source chunks, native objects, notes, PDF evidence, and repairs. No slide-specific exception remains. This was the next group at the Round 209 checkpoint; Round 212 has since reviewed outputs 276–284. Continue at output 285 / WIP page 167 / source slide 34.

## Round 204 — Input Space slide 31, outputs 268–274 (focused review passed)

The same project-root native WIP has 238 slides at revision `cv8OCIXYgVcfkg`. Outputs 268–274 occupy WIP pages 150–156 and represent the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 31 / exact Fall PDF page 31. The tracked [repair generator](combined/repair_batch02_inputspace_slide31_native.py) restores editable title/body/rule geometry, Source Sans Pro styling, emphasis, nesting, and spacing on the existing slides. A negative 85 pt `indentEnd` on the longest nested paragraph keeps its final “and” on the source line without resizing the font or stretching the text. Native readback confirms all seven text objects, zero image fallbacks, and 9 pt notes at revision `cv8OCIXYgVcfkg`.

The fresh Google PDF has 238 pages, 7,451,218 bytes, SHA256 `9f24a98e25df43519d65cd99ccfd45f006537ded9154f246f3200f82cfc5f2b5`. Pages 150–156 were rendered at 150 dpi and reviewed against exact Fall PDF page 31 (source SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The whole-deck renderer stopped after page 26, so the seven affected pages were rendered directly from the already complete Google PDF. The [seven-row review map](combined/final-batches/batch-02-round204-slide31-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv) record each state, native slide, page, notes, and evidence. No slide-specific exception remains. Batch 2 is unaccepted; continue at output 275 / WIP page 157 / source slide 32.

## Round 203 — Input Space slide 30, outputs 261–267 (focused review passed)

The same project-root native WIP now has 238 slides at revision `h5sD44oCvD4S7Q`. Outputs 261–267 are the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 30 / Fall PDF page 30, at WIP pages 143–149. Existing slides `r137s1`–`r137s7` were repaired in place; no duplicate final-batch deck or image fallback was created.

The tracked [native repair generator](combined/repair_batch02_inputspace_slide30_native.py) restores the editable 67 pt Arial centered title, the missing blue underline as a native rectangle, and editable 36 pt Arial body text. It restores the source bold and blue runs, widens the text frame to keep “knowledge” on one line, and aligns first-line and text indents separately. Set paragraph `spacingMode` to `NEVER_COLLAPSE` before relying on `spaceAbove`; Google collapsed those values under `COLLAPSE_LISTS`. The final WIP’s 150 dpi page projections closely match the exact source, with paragraph rows within a few pixels. Native readback confirms three editable objects per state (title, body/list, rule), cumulative text in source order, zero image objects, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,220 bytes, SHA256 `186d5ad1336d19645eb89edd6b2fb11b3fc38ebfc1317d713be4585f579851f5`. It was exported through the connected no-curl helper. The helper saved the complete valid PDF but its whole-deck `pdftoppm` run failed after page 35; pages 143–149 were rendered directly at 150 dpi and all seven were inspected against the exact Fall PDF page 30 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The [seven-row review map](combined/final-batches/batch-02-round203-slide30-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv) preserve source chunk IDs, build state, native readback, PDF evidence, and repair route. No slide-specific exception remains. Batch 2 is unaccepted; continue at output 268 / WIP page 150 / source slide 31.

## Historical Round 195 — Input Space slide 29, output 260 (focused review at prior WIP revision; superseded by Round 296)

The existing native slide `p69` is output 260 / WIP page 142. It represents the one-chunk All-at-Once source build, so it remains one static output. The fresh 238-page Google PDF at revision `yhYuS-FtsR_2dQ` was rendered at 150 dpi and compared with exact Fall PDF page 29 (SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The title, body text and wraps, blue emphasis, underlined labels, 4×5 editable table, cell values, borders, and overall layout match. Native readback confirms four editable top-level objects, zero images, and 9 pt notes at that prior WIP revision. The later Round 296 current-WIP review found that Google import had reduced body text from 36 to 32 pt, dropped bold runs, and changed bullet/text geometry; Round 296 repaired and rechecked the current output 260.

The [Round 195 map](combined/final-batches/batch-02-round195-slide29-review.csv) records source chunk `2250874`, the final build state, native readback, and PDF evidence. Batch 2 remains unaccepted. Continue at output 261 / WIP page 143 / source slide 30, which expands into seven ordered paragraph states. See the [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv).

## Round 194 — Input Space slide 28, outputs 256–259 (focused review passed)

The tracked [native generator](combined/repair_batch02_inputspace_slide28_native.py) duplicated the live final slide `p68` with unique slide and element IDs, ordered the clones before the retained final state, then removed the editable table from the first three and trimmed future body paragraphs. Outputs 256–258 show paragraph 1, paragraphs 1–2, and paragraphs 1–3; output 259 retains the populated 3×4 table. Native readback confirms 238 slides at revision `yhYuS-FtsR_2dQ`, pages 138–141 in source order, no image fallbacks, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,137 bytes, SHA256 `df2221bb5888d3c416bc53ec3da3ece7d7fab0d1a18f433325bc4d8a8795a32d`. Pages 138–141 were rendered at 150 dpi; all four were reviewed against exact Fall PDF page 28 and the four-state source/build map. Progressive paragraph visibility, emphasis, final table contents, and geometry pass. The R133 pilot provided the prior state map; its exact-revision PDF remains a reference if a later visual question arises. No image fallback was needed.

One ordering detail is now reproducible: chained `duplicateObject` requests preserve clone order, but the final clone must be moved before the retained source slide. After reading the resulting outline, moving clone `r194o258` to insertion index 139 produces `r194o256`, `r194o257`, `r194o258`, then `p68`. Verify the live outline after every structural write. Batch 2 remains unaccepted; continue at output 260 / WIP page 142 / source slide 29. See the [four-row review map](combined/final-batches/batch-02-round194-slide28-review.csv) and [native request generator](combined/repair_batch02_inputspace_slide28_native.py).

## Round 193 — Input Space slide 27, output 255 (focused review passed)

The exact source sequence audit found that source slide 27 / Fall PDF page 27 was missing between source slide 26 and slide 28. The live 234-slide WIP had source slide 28 at page 137. Round 193 duplicated the repaired page 136 in place as `r193o255`, removed the 11 editable line segments and one editable triangle representing source26's clip57 lower-left connector, and retained the rest of the native diagram. The same project-root WIP now has 235 ordered slides at revision `onMexxUwqeFVtA`; output 255 is WIP page 137 and slide28 begins at page 138.

Native readback confirms 215 page elements, including 183 editable lines and 18 editable triangles, zero images, and a blank notes body with its ordinary-space run at 9 pt. The fresh full Google PDF has 235 pages, 7,445,927 bytes, SHA256 `e9fe586f81e0a49226ab8cb00668be380afa9c997d04542f8c42f5bd55ef8311`. Output 255 passed focused review at 150 dpi against exact Fall PDF page 27. The next group is outputs 256–259 / WIP pages 138–141: four ordered states for source slide 28. See the [Round 193 map](combined/final-batches/batch-02-round193-slide27-review.csv) and [native request generator](combined/repair_batch02_inputspace_slide27_native.py). Batch 2 remains unaccepted; full-deck review, map/order reconciliation, all-slide 9 pt note audit, exceptions, and acceptance remain open.

## Round 192 — Input Space slide 26, output 254 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide26_native.py) reads the exact Fall PDF page 26 vector SVG and repairs the existing `p67` in place. Google had imported 18 custom connector curves with malformed bounds and omitted one of the 19 source paths. The repair removes only those broken custom paths and recreates the 19 curves from PDF Béziers as 191 editable 2 pt straight-line segments, then adds all 19 source arrowheads as editable triangles. It widens and recenters the three `b1`–`b3` boxes to 72 pt so their subscript digits do not wrap, and applies the source-matched -13 degree transform to the callout text while keeping `not` bold. The R131 body width and dark-gray editable “one” remain. No slide was flattened; slide count/order remain 234, and the note reads at 9 pt. The source PDF checksum is `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.

The fresh full Google PDF has 234 pages, 7,432,466 bytes, SHA256 `e96771302e0092774839ac85baca7ddc5fadf795f4152198327414d363071084`. WIP page 136 was rendered at 120 dpi and compared with exact Fall PDF page 26. The callout, text wraps, labels, connector paths, arrow directions, input partitions, and diagram regions pass focused review; there is no image fallback. The source white-outline effects on “Black Box / SUT” and “one” remain documented readable editable approximations. See the [Round 192 review map](combined/final-batches/batch-02-round192-slide26-review.csv) and the [356-row map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 255 / WIP page 137 / Fall page 27 / Input Space slide 27.

## Round 191 — Input Space slide 25, output 253 (focused review passed)

The [native repair generator](combined/repair_batch02_inputspace_slide25_native.py) integrates the R130 pilot repairs into existing slide `p66`, recreates the missing `b4` text box, and restores 19 black connector arrowheads as editable native triangles. The arrowhead vertices were measured from a PDF-to-SVG vector rendering; identify each tip from the adjacent connector direction before building triangles, then compare at full size. Native readback confirms slide position 135, 37 top-level page elements, zero images, editable Source Sans Pro text, four 28 pt bold subscript labels in 72 pt boxes, and a 9 pt note.

The fresh Google PDF has 234 pages, 7,428,335 bytes, SHA256 `c733f987d6fada7a86093fe8a8926ebc70f708605b69da450995df56b65c9d61`. WIP page 135 was rendered at 150 dpi and reviewed against exact Fall PDF page 25 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). Focused review passes with no image fallback. Google import does not preserve the source white-outline effects around “Black Box / SUT” and “one”; readable editable dark-gray/black text remains the recorded approximation. The [Round 191 review map](combined/final-batches/batch-02-round191-slide25-review.csv) records native readback and PDF evidence. Continue at output 254 / WIP page 136 / Fall page 26.

## Historical Round 190 — Input Space slide 24, outputs 251–252 (pilot review superseded by Round 291)

The same project-root WIP now has 234 ordered slides at revision `WGLDQIp84JVf_A`. The two states at pages 133–134 passed focused review against the R129 native pilot and exact Fall PDF page 24. Native title/body, emphasis, bullet markers, diagram, callout text and shapes remain editable; both notes read back at 9 pt and neither slide uses an image fallback. The question text is Source Sans Pro 32 pt and rotated -13 degrees to match the source callout. The fresh 234-page Google PDF is 7,427,586 bytes, SHA256 `d906e9d8c15244c096e89835279b2fbdc92ffad926c83b3a883577680e6ffaf5`. Continue at output 253 / WIP page 135 / Fall page 25 / Input Space slide 25; 104 outputs remain.

## Round 189 — Input Space slide 23, output 250 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide23_native.py) repaired the existing static source slide `p63` in place at WIP page 132; order and slide count did not change. The R128 pilot established Source Sans Pro 59 pt title, body sizes 36/34/34 pt, 72 pt label boxes, and 9 pt notes. Full WIP text and label readback confirms those styles, four bold/color ranges, subscript digits, 23 native page elements after repair (17 source elements plus six marker overlays), and 9 pt speaker notes. Google import enlarged native bullet glyphs when restoring body text. Three small editable white masks and black ellipse markers measured from source/WIP render centers restore source bullet scale without rasterizing text or diagram. The word “one” was set to editable black because the source’s outlined white effect imported invisible.

The fresh full Google PDF has 234 pages, 7,427,624 bytes, SHA256 `19d460819d2a7e12eaf1044ab79ad20005c172794289ea49664a82fd3dd4ff3f`. WIP page 132 was rendered at 150 dpi and inspected against exact Fall PDF page 23 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Title, line wraps, body spacing, source emphasis, editable marker placement, labels, and diagram match. One difference remains: native black “one” replaces the source white outline effect that Google Slides does not retain. See the [Round 189 review map](combined/final-batches/batch-02-round189-slide23-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Round 291 later reviewed outputs 251–252 in the full WIP; output 253 / WIP page 135 / Fall page 25 is next.

## Round 187 — Input Space slide 21, outputs 233–239 (focused review passed)

The tracked [native request generator](combined/repair_batch02_inputspace_slide21_native.py) created six ordered copies of `p61`, retained `p61` as the seventh state, and restored Source Sans Pro title/body styling, bold emphasis, paragraph indents, and 9 pt notes. Native readback confirms outputs 233–239 at WIP pages 115–121, with 2/4/6/8/10/12/14 editable marker overlay objects respectively and all seven notes at 9 pt. The native outline confirms the seven content states remain in source order.

The first R186 marker pass used a 720 pt page width; it was visibly displaced because this deck's live page size is 1024×768 pt. R187 removed those misplaced shapes and added corrected editable white masks and ellipse markers measured from the 2134×1600 px Google/source renders using the actual page width. The underlying list paragraphs and all content remain editable; no page was rasterized. Reuse the live `pageSize` from `get_presentation` for future pixel-to-point conversions; do not assume a 720 pt widescreen page.

The fresh Google PDF has 225 pages, 7,339,379 bytes, SHA256 `303037227ee0414eab5b9c3b4dfd6e38f541725b5843e8b7fcb64f0a546292d3`. All seven WIP pages were rendered at 150 dpi and inspected against exact Fall PDF page 21 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Cumulative text/build order, title and body typography, emphasis, bullet scale/position, and wraps pass focused review. See the [seven-row review map](combined/final-batches/batch-02-round187-slide21-review.csv) and updated [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 240 / WIP page 122 / Fall page 22 / Input Space Keynote slide 22.

## Round 185 — Input Space slide 20, output 232 (focused review passed)

Round 185 repaired native slide `p60` in place at WIP page 114. The tracked [native request generator](combined/repair_batch02_inputspace_slide20_native.py) restores Source Sans Pro and bold emphasis, widens four tree labels while preserving their centers, and reconstructs all seven decision-tree branches as editable native lines. Google imported the source freeform strokes without arrowheads and changed the shallow rightmost curve into a straight line. Six branches use one native line each; the source Bézier uses 24 short editable line segments, with the arrowhead only on its first segment. The former preset curve was deleted, and all seven imported custom outlines were set `NOT_RENDERED` so they remain recoverable. Native readback confirms the 24 segment objects, their 2 pt black strokes, arrow placement, and the speaker-note text at 9 pt. A first replacement request batch was atomically rejected because it attempted to recreate six already existing line IDs; re-read the slide and revision after a rejected update, then target only the objects needing repair.

The WIP remains 219 ordered slides at revision `-JAQkk34rJcs7w`. The fresh Google PDF is 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`. Output page 114 was rendered at 150 dpi and inspected against exact Fall PDF page 20 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); title, text, formulas, label geometry, arrows, and curve match. See the [one-row review map](combined/final-batches/batch-02-round185-slide20-review.csv) and [updated 356-row map](combined/final-batches/batch-02-expanded-slide-map.csv). Focused review passes; Batch 2 remains unaccepted.

## Round 184 — Input Space slide 19, outputs 226–231 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide19_native.py) duplicated the live `p59` slide five times, placed the retained `p59` last, and trimmed later paragraphs to make six ordered static states. Outputs 226–231 occupy WIP pages 108–113 as `r184o226`–`r184o230` and `p59`; the deck has 219 slides at final revision `hvyZ-ixAgCRxNg`. The [six-row review map](combined/final-batches/batch-02-round184-slide19-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv) map each output to its source build chunk, native slide, page position, editability, notes, and evidence.

Native readback confirms the six cumulative states in source order; the title, narrative, code, formula, and 3×4 table remain editable, all 12 table values remain present, and every note reads back at 9 pt. Two import mismatches were repaired in place across all six states: `predicate` now keeps its purple color and bold emphasis, and table separators use the source PDF's vector stroke widths (6 pt blue frame, 3 pt header and first-column separators, 2 pt remaining inner verticals, 1 pt body-row separator). For Google Slides table borders, a `RIGHT` update over a multi-column range changed only the range's outside edge; each distinct inner edge needs its own one-column range request.

The first delete-text request used end index 273 and was atomically rejected because Google Slides reserves the final paragraph newline and reported the editable text length as 272. The corrected range ends at 272. Trimming also left inherited bullets on blank terminal paragraphs in partial states; `deleteParagraphBullets` removed those markers, and all six readbacks now contain no empty bullet. Preserve the final newline, inspect every partial state after trimming, and remove inherited bullet formatting from any empty terminal paragraph.

The fresh Google PDF has 219 pages, 7,324,246 bytes, SHA256 `03b70bb368dc5eda7530a97f9dbb4407451ac4916cc93278cdd61ccace27fdc2`. The helper saved the complete PDF but stopped its whole-deck raster at page 47; pages 108–113 were rendered directly at 150 dpi and inspected. Outputs 226–230 follow the decoded Keynote paragraph order; output 231 matches exact Fall PDF page 19 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The [review map](combined/final-batches/batch-02-round184-slide19-review.csv) records the evidence and no slide-specific exception remains. The complete Batch 2 visual review is still open. Continue at output 232 / WIP page 114 / Fall page 20 / Input Space Keynote slide 20.

## Round 183 — Input Space slide 18, output 225 (focused review passed)

The tracked [native repair generator](combined/repair_batch02_inputspace_slide18_native.py) applied 72 revision-guarded style/layout updates to existing source slide `p58`; this single All-at-Once state did not change slide count or order. Output 225 remains WIP page 107, followed by output 226 / `p59` at page 108. Native readback confirms the editable 4×5 table contains all 20 expected values, with Source Sans Pro styling, centered paragraphs, and MIDDLE cell alignment. The title and body use Source Sans Pro; the slanted banner is Source Sans Pro 30 pt bold white; code remains Source Code Pro 25 pt. The existing `p58_source_portrait` already matched the exact source crop and was preserved without image requests. The speaker-note text and newline runs remain 9 pt.

The fresh Google PDF has 214 pages, 7,313,211 bytes, SHA256 `02cc75a406f3760e07e66fdadf2589e74a09e963f0a8f14d31300a1c59c23926`. Page 107 was rendered at 150 dpi and visually compared with exact Fall PDF page 18 (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); line wraps, mixed emphasis, code bubble, slanted banner, table, and portrait match. The [one-row review map](combined/final-batches/batch-02-round183-slide18-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv) record the repair, readback, and evidence. Batch 2 remains active and unaccepted; continue at output 232 / WIP page 114 / Fall page 20 / Keynote slide 20.

## Historical Round 182 — Input Space slide 17, outputs 217–224 (focused review passed)

The tracked [native request generator](combined/repair_batch02_round182_slide17_native.py) expanded source slide `p57` into eight states. Native readback confirms revision `Nn-MqqcCTm7mmA`, 214 ordered slides, outputs 217–224 at WIP pages 99–106, the portrait on all states, signature from state 2, table columns increasing from one through five in states 3–7, and Key Idea text only in state 8. All eight notes read back at 9 pt. Text, table, and picture objects remain native/editable. The pale-blue rectangle is a static source object and stays visible before the Key Idea text; its overlap with body text is a source-layering limitation, so do not turn it into an invented build. The fresh Google PDF is 7,313,279 bytes, SHA256 `e9eacb3573628556a998a3d126add3ead348ea4ef515c8be8ae7d4ae533cfe04`; pages 99–106 passed 150 dpi focused review and state 8 matches exact Fall PDF page 17. See the [Round 182 review map](combined/final-batches/batch-02-round182-slide17-review.csv), [source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and [generator](combined/repair_batch02_round182_slide17_native.py). At the Round 182 checkpoint, output 225 was next; Rounds 183–184 later passed, and output 232 was the next pointer at Round 184. Later checkpoints supersede it; use the active queue at the top of this file. Batch 2 remains unaccepted.

## Historical Round 181 — Input Space slide 16, outputs 212–216 (focused review passed)

## Historical Round 180 — Input Space slide 15, outputs 210–211 (focused review passed)

Round 180 integrated the first-diagonal and completed-X states into the same root WIP. Native readback confirms 203 slides at revision `9LYIMh9mkhQ_LA`, with output 210 at WIP page 92 (`r179o210`) and output 211 at page 93 (`p55`). Text/table/diagram content remains native and editable; the source-matched photo crop is the only image-backed region. Labels are 22 pt, table widths and the null box were repaired. On output 211, replacing the image in place rendered it too small; recreating that image with explicit size/position and sending it behind other objects fixed the import. Both 9 pt speaker notes were previously read back and were not changed. The fresh Google PDF has 203 pages, 7,286,508 bytes, SHA256 `841c1fde524ffa5e0a2e6d5a80aa7475008ef6db10d926c05ec7b5c789cb9ca1`. Pages 92–93 passed 150 dpi visual review against exact Fall PDF page 15. See the [Round 180 review map](combined/final-batches/batch-02-round180-slide15-review.csv) and [updated 356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 212 / WIP page 94 / Fall PDF page 16 / Input Space Keynote slide 16.

## Historical Round 179 — Input Space slide 14, output 209

Round 179 applied the tracked Round 116 repair to output 209 / WIP page 91 / native slide `p54`, preserving the same full WIP. The [review map](combined/final-batches/batch-02-round179-slide14-review.csv) and [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv) record the static source state, native object, correction, readback, and source comparison. The fresh 202-page Google PDF is 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`.

At revision `pM0riyLU2eCeGg`, native readback confirms 21 page elements, an editable 3×5 table, twelve example/value and membership labels at 22 pt, widened null box geometry, and a 9 pt speaker note. Page 91 was inspected at 150 dpi against exact Fall PDF page 14 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Focused review passed at that historical checkpoint. At the Round 184 checkpoint, the pointer had advanced to output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Later checkpoints supersede it; use the active queue at the top of this file. Output 298's exact-revision discrepancy, full-deck sweep, map/order validation, note audit, and acceptance remain open.

## Historical Round 178 — Input Space slide 13, outputs 203–208 (superseded by Round 179)

Round 178 expanded live source slide `p53` into six ordered static states. Outputs 203–207 reveal the editable table columns from one to five; output 208 adds the final `∈b4` label. The [six-row review map](combined/final-batches/batch-02-round178-slide13-review.csv), [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](combined/repair_batch02_round178_slide13_native.py) record source/build identities, native IDs, order, repairs, readback, and review evidence. The same WIP is now 202 slides at revision `XqIo36AWp4tutw`; the fresh 202-page Google PDF is 7,414,808 bytes, SHA256 `1c21940465b40b02415ecdaef61bbddf73c5e9a11296df1d0580f211de60ff2b`.

All six pages (WIP 85–90) were inspected at 150 dpi against exact Fall PDF page 13. Native readback confirms five progressive table columns, the final label only in state six, 22 pt editable examples, and 9 pt speaker notes on every state. The six-state local package passes ZIP integrity and contains six slide and six notes parts. Focused review passes; Batch 2 remains unaccepted. At the Round 184 checkpoint, the pointer had advanced to output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Later checkpoints supersede it; use the active queue at the top of this file.

## Historical Round 177 — Input Space slide 12, outputs 198–202 (superseded by Round 178)

Round 177 expanded the existing native source slide `p52` into five ordered static build states by duplicating it four times, then applying native content and typography repairs to the same full WIP. The [five-row review map](combined/final-batches/batch-02-round177-slide12-review.csv), [356-row source/build map](combined/final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](combined/repair_batch02_round177_slide12_native.py) preserve source/build IDs, output/WIP positions, repairs, native readback, and PDF evidence.

Outputs 198–202 show Test Set 1, OR 1, Test Set 2, OR 2, then Test Set 3 in order. All five progressive states retain editable text, groups, table, diagram, separators, and example blocks. Import-specific typography repair restores Source Sans Pro, 34 pt body text, bold “Step 2:”, and the source-matched line break in the nested second bullet by setting its right indent to 24 pt. Native readback confirms all five speaker-note bodies are 9 pt.

The fresh Google PDF has 197 pages, 7,381,687 bytes, SHA256 `bc647a60d96faadfdcba60777e0a2dfab425d583f1c0b385561e65cf19f690b1`. Output pages 80–84 were rendered at 150 dpi and compared with exact Fall PDF page 12 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). State order, emphasis, line wrapping, table, partition diagram, and progressive example blocks match. Focused review passed at the Round 177 checkpoint; Batch 2 remains active and unaccepted. Its next pointer to output 203 was superseded by Round 178 above. Output 298's exact-revision source discrepancy, remaining full-deck sweep, map/order validation, and acceptance remain open.

### Historical ordered work and rough estimates — Round 220 (superseded by the current queue above)

1. These were the next rows at Round 215; R216–R220 have since reviewed outputs 299–309. Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43. Read the live outline/source map and inspect the complete source group before applying any repair. (~1 active hour)
2. Continue in source order through output 356, keeping each source deck/topic/build sequence whole. Resolve output 298’s four editable examples absent from the available PDF against the exact Keynote/build evidence. (~10–20 active hours; recalibrate after each grouped review)
3. Finish the Batch 2 full-deck visual review, source/build and native-order reconciliation, complete 9 pt notes audit, local package validation, exception log, and acceptance record before beginning Batch 3. (~3–6 active hours)
4. Maintain the current root WIP in place. Export one fresh Google PDF after each repair set, read back native objects, and inspect the affected pages at the same resolution as the best exact source. Refresh STATUS and PLAN at milestones and at least hourly during sustained work.

Refresh PLAN and STATUS at milestones and at least hourly during sustained work. These active-work estimates exclude serialized Drive pacing and external wait time. Batch 2 remains unaccepted until every acceptance check passes.

## Historical completed round records — pointers below are superseded by current work above

The records below preserve round-specific evidence and next-step notes as they
stood then. Follow the current status and ordered work above for today's WIP
and next action.

Historical Round 74 evidence: at revision `l-oeZoiXRn3Mfg`, its then-current WIP had 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, stored
under ignored `out/.build/batch-02/full-wip-google-round74-table-header-repair/`.
All 92 pages were rendered at 120 dpi. This export was superseded by Round 147,
which has 121 pages at revision `mkRLjum1T1SkRw`; see the current checkpoint above.

Round 120 reviews output 225 / Input Space source slide 18 against exact Fall
PDF page 18. The 356-slide local R119 candidate now has the repaired editable
4×5 table, correct portrait crop, source row/column geometry, and 9 pt notes.
The native R120 pilot restores Source Sans Pro / Source Code Pro, table text
alignment and emphasis, the slanted banner, and the portrait image order. Its
one-page Google PDF is 51,653 bytes, SHA256
`33517f5e5dde253c7bc5a881fe7af752f8105433b0d987374e427b90f97268d`; the
source-matched page and native note readback are recorded in the
[R120 review map](combined/final-batches/batch-02-round120-slide18-review.csv).
This is pilot evidence only. Continue the source review at output 226 / slide
19, then reconcile all reviewed repairs into the same root WIP.

Round 121 reviews outputs 226–231 / Input Space source slide 19 against exact
Fall PDF page 19. The tracked local repair fills the 3×4 editable table in all
six states, preserves subscript headers, and restores visible bullet glyphs.
The native pilot restores Source Sans Pro and Source Code Pro while retaining
editable mixed runs; native readback confirms six ordered states, all 12 cell
values, and 9 pt notes. Its six-page Google PDF is 83,674 bytes, SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`. All six
pages match the source progression and final composition. Pilot evidence is
recorded in the [R121 review map](combined/final-batches/batch-02-round121-slide19-review.csv).
Round 122 reviews output 232 / Input Space slide 20 against exact Fall PDF
page 20. Native Source Sans Pro / Source Code Pro, bold emphasis, and the
single-line decision-tree labels now match the source; four editable text
boxes were widened with their centers and 28 pt size preserved. Native
readback confirms 9 pt notes. The one-page Google PDF is 68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`. See the
[R122 review map](combined/final-batches/batch-02-round122-slide20-review.csv).
Outputs 233–239 / Input Space slide 21 are integrated and passed focused review
in Round 189. Continue at output 251 / slide 24 in the same root WIP.

Round 126 reviews all seven cumulative states at outputs 233–239 / Input Space
slide 21 against exact Fall PDF page 21. The tracked editable-bullet repair
sets the missing bullet glyphs to Arial and increases the source bullet scale
from 45% to 100%; the 80% pilot remained visibly too small. The native pilot
restores Source Sans Pro, bold emphasis, and source paragraph indents on all
seven states. Its final seven-page Google PDF is 39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`. Native
readback confirms 9 pt notes, 33.12 pt body, 33.12 pt Arial bullets, and bold
runs. All seven pages match the source progression and line wraps. See the
[R126 review map](combined/final-batches/batch-02-round126-slide21-review.csv).
Carry the local and native repairs into the same full WIP after source review;
no full-WIP write has occurred.
The tracked [`batch-02-expanded-slide-map.csv`](combined/final-batches/batch-02-expanded-slide-map.csv)
now records all 356 source/build rows and links the latest pilot review record
for each reviewed output while keeping full-WIP verification marked pending.

Round 127 reviews outputs 240–249 / Input Space slide 22 against exact Fall
PDF page 22. All ten cumulative Google states retain editable text and diagram
objects. Source Sans Pro was restored; native 34 pt styling on the affected
paragraphs corrects Google's earlier wrap and keeps the final bullet above the
diagram. The source's white “one” emphasis became invisible after import, so it
is visible black text in the repair. The final ten-page PDF is 142,335 bytes,
SHA256 `38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`;
native readback confirms revision `f73lLy8CHYPOMw` and 9 pt notes. See the
[R127 review map](combined/final-batches/batch-02-round127-slide22-review.csv).
Pilot evidence only; integrate outputs 240–249 into the same full WIP after
source review. Continue at output 250 / Input Space slide 23.

Round 128 reviews output 250 / Input Space slide 23 against exact Fall PDF
page 23. The pilot restores Source Sans Pro, keeps all three bullets at 16.2 pt,
and widens the four editable subscript-label boxes to 72 pt while preserving
their centers. All 17 native page elements remain editable; no image fallback
is used. Its one-page Google PDF is 41,504 bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`; native
readback confirms 9 pt notes and revision `pS1DIjzyyyeChg`. See the [R128
review map](combined/final-batches/batch-02-round128-slide23-review.csv).
Pilot evidence only; integrate the repairs into the same root WIP after source
review. Continue at output 251 / Input Space slide 24.

Round 129 reviews outputs 251–252 / Input Space slide 24 against exact Fall
PDF page 24. The ordered pop/appear states remain editable. Source Sans Pro
restores title/body metrics; the first paragraph remains 36 pt and paragraphs
2–3 are 34 pt to keep the final bullet above the diagram. The two-page Google
PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; native
readback confirms revision `43cN0nvRGPnUAA`, 20/21 editable page elements, and
no image elements. See the [R129 review map](combined/final-batches/batch-02-round129-slide24-review.csv). Pilot evidence
only; reconcile both repairs into the same root WIP after rechecking its live
revision. Output 253 is reviewed in Round 130 below.

Round 130 reviews output 253 / Input Space slide 25 against exact Fall PDF
page 25. The native pilot repairs body wrapping, restores mixed bold/color
runs, keeps bullets at 16.2 pt, fits and subscripts the four editable `b1`–`b4`
labels, and rotates the editable question text to match its callout. Its 19
page elements remain editable, with no image fallback. The one-page Google PDF
is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`; native
readback confirms revision `dAzwimti2_3Z7Q`. Google cannot preserve the
source's outlined “Black Box / SUT” text as editable lettering, so dark-gray
editable text is the documented approximation. See the [R130 review map](combined/final-batches/batch-02-round130-slide25-review.csv). Integrate the
repair into the same root WIP after rechecking its revision. Continue at output
254 / Input Space slide 26.

Round 69 had already confirmed the exact Fall photo crops and source placement
on outputs 51, 53, and 54. Native readback confirms 21 editable tables with all
312 mapped cell values, and output 75's 24 pt “Equalateral” cell fits. Round
71/72 repaired output 74's editable text width to keep the second step on one
line without colliding with its table; Round 74 visually confirms those items
against Fall page 34. Output 84's formula is editable text rather than an
`OBJ` placeholder; its `#Partitions` numerator and formula components are
source-aligned. Round 73 widened table-header columns on outputs 84 and 86,
preserving each overall table width and the original 28 pt text. Round 74
confirms `# Parameters` and `# Blocks` fit on one line, matching Fall PDF
pages 44 and 46. The durable request generator is
[`repair_batch02_round73_table_headers.py`](combined/repair_batch02_round73_table_headers.py).

Round 97 repaired Input Space slides 11 and 15 in the local expanded candidate.
Its 21-slide Google pilot verified 19 editable tables with 216 populated cells
styled in Source Sans Pro 28 pt, preserved the source table grid, checked the
divider and build order, and verified 9 pt notes on all 21 pages. The fresh
pilot PDF has 21 pages, 234,645 bytes, and SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. All
pilot pages were inspected. The candidate now needs a full 356-slide visual
review; local LibreOffice rendering is diagnostic because font substitution can
change layout. At that Round 97 checkpoint, the 92-slide root WIP had not yet been reconciled.

Round 101 repairs Test Anatomy source slide 10 outputs 31–36. A small Google pilot confirms the title is visible above the 15%-opacity background illustration and the definition builds in order; all pilot notes read back at 9 pt. Full-batch reconciliation remains pending.

R102 repairs Test Anatomy source slide 11 outputs 37–41. Its six-slide Google pilot confirms the pale image is behind the title and editable bullets; all 6 notes are 9 pt and the five builds match Fall PDF page 10. Full-batch review remains open.

Round 103 repairs the repeated Test Anatomy import overlay across the expanded candidate. The exact Fall PDF has no “When to stop testing?” prompt on any of its 37 pages; the local candidate had 59 copied prompt objects. The tracked global repair removes all 59, fades the repeated anatomy illustration to 15% against white, and sends all 30 matching picture placements behind editable text. Package validation passes at 356 slides with no prompt remaining. The seven-slide Google pilot is in `Pilots`, ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, revision `g8ZEv-MWfeslXg`; native readback and all seven rendered PDF pages confirm the divider, pale backgrounds, editable text and pictures, and removal of the prompt. Its Google PDF is 521,902 bytes, SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. The exact source page 31 itself places the digital-infrastructure picture over part of its bullet text; the pilot preserves that source composition. This repair remains pilot-verified, not integrated into the full WIP. Full 356-slide source review and remaining page-fit repairs stay open.

Round 105 verified the final state of Input Space source slide 3 in Google. Restoring Source Sans Pro 14 pt to seven editable labels corrected three import-induced wraps. Round 271 applied those updates across all 51 integrated states at outputs 111–161 and reviewed the full Google export; see the Round 271 review map. Round 106 piloted removing four whitespace-only bullet paragraphs from output 162 / Input Space slide 4. Round 272 read back the live `p44` and found exactly six visible paragraphs with no empty bullet paragraphs, so the cleanup is not needed in the full WIP. See the [R106 repair](combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [review map](combined/final-batches/batch-02-round106-slide04-review.csv).

Round 108 repairs the cumulative Input Space slide 7 at outputs 165–166. The
tracked PPTX repair merges the continuation into one editable text box; a
native Source Sans Pro 36 pt update restores source wraps, while Source Code
Pro 29 pt code stays editable. Both pages of the fixed two-slide Google pilot
were visually compared with exact Fall PDF page 7 (240,106 bytes; SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`). Apply
the local repair and native font correction after full-WIP reconciliation; see
[the R108 script](combined/repair_batch02_inputspace_slide07_build_text.py)
and [review map](combined/final-batches/batch-02-round108-slide07-review.csv).

Round 109 repairs Input Space slide 8's three cumulative states at outputs
167–169. The tracked source repair replaces the rectangular poster in each
state with the exact clipped Fall portrait and merges the final overlapping
continuation into editable text. The three-slide Google pilot restores Source
Sans Pro 36 pt natively on outputs 168–169; code stays editable in Source Code
Pro. Its 459,132-byte Google PDF (SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`) was
inspected against exact Fall page 8, and native readback confirms 9 pt notes.
Pilot evidence is recorded in the [R109 map](combined/final-batches/batch-02-round109-slide08-builds-review.csv).
These fixes are not integrated into the full WIP.

Round 112 verifies all nine Input Space slide 9 states at outputs 170–178.
The tracked editable-path repair reverses the imported arrow directions on
outputs 174–178 so arrow 438 points from the Partition callout to “Choose” and
arrow 443 points from the Blocks callout to “block,” matching Fall PDF page 9.
Native readback confirms both arrows remain editable and every note is 9 pt.
The fresh nine-page Google pilot PDF is 65,218 bytes, SHA256
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`.
Pilot evidence is in the [R112 map](combined/final-batches/batch-02-round112-slide09-review.csv).
This repair is not integrated into the full WIP.

Round 113 verifies output 179 / Input Space slide 10 against exact Fall PDF
page 10. The source's rotated Key Idea banner intentionally overlays the
paragraph and arrows; keep its source geometry and editable objects. The Google
pilot needed a native Source Sans Pro 32 pt repair to restore the source's
three-line wrap and mixed emphasis. Its final one-page Google PDF is 61,506
bytes, SHA256
`310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`;
native readback confirms 9 pt notes.

Round 114 verifies all five cumulative states of Input Space slide 12 at outputs
198–202 against exact Fall PDF page 12. The native Google import wraps the
28 pt editable table header and renders the grouped examples too large for their
boxes. A revision-guarded native repair widens table column 0 by 30 pt while
taking 10 pt from each numeric column, sets grouped Test Set text to 22 pt,
widens both OR label boxes, and widens the Test Set 3 value box. The five-page
Google PDF is 124,787 bytes, SHA256
`2b44d13e918d988bfd02bbbf09adf3821ed8ded782d77ec166d51bf2f7748e98`. All five
pages were visually checked in order; the five builds progress through Test Set
1, OR 1, Test Set 2, OR 2, and Test Set 3. The table, diagram, text, and groups
remain editable. Local notes XML retains 9 pt text. This remains pilot evidence;
apply the repair to outputs 198–202 in the full WIP. See the [R114 request
generator](combined/repair_batch02_inputspace_slide12_build_groups.py) and
[review map](combined/final-batches/batch-02-round114-slide12-review.csv).

Round 115 verifies all six cumulative states of Input Space slide 13 at outputs
203–208 against exact Fall PDF page 13. The states reveal the five table columns
in order, followed by the final ∈b4 callout. The native Google import wrapped
several editable table headers and rendered the example text too large; a
revision-guarded repair widens the first table column by 30 pt while taking
7.5 pt from each remaining column, reduces the editable example text from 30 pt
to 22 pt, and widens the final `null` text box. The six-page Google PDF is
153,561 bytes, SHA256
`c95bca9924876e26a184dec10d09aebbe40540e2b1cc1ae74f2d2461cc295a4a`. All six
pages were visually checked in order against the exact Fall source; the table,
labels, examples, and callout remain editable. Local notes XML retains 9 pt text.
This is pilot evidence only; apply the repair to outputs 203–208 in the full
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](combined/final-batches/batch-02-round115-slide13-review.csv).

Round 116 reviews output 209 / Input Space source slide 14 against exact Fall
PDF page 14. The native Google import wraps the editable `Characteristic` table
heading and breaks the example labels across lines. A revision-guarded native
repair widens table column 0 by 30 pt while taking 7.5 pt from each of the four
remaining columns, reduces the six example/value text shapes and six membership
labels from 30 pt to 22 pt, and widens the `null` box. The one-page Google PDF
is 120,896 bytes, SHA256
`4cd6dd5ae3b96fc318d85f0f4302aa43a348095e1ae07227956a8f5dd53e750a`. The
complete page was visually compared with exact Fall PDF page 14. Native
readback confirms 21 editable elements, a 3-row by 5-column table, and 9 pt
speaker notes. This is pilot evidence only; integrate the repair into the same
root WIP after full-candidate reconciliation, then inspect the complete deck.
See the [R116 repair generator](combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](combined/final-batches/batch-02-round116-slide14-review.csv).

Round 117 rechecks outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Full-WIP integration and full-export review
remain open. See the [R117 review map](combined/final-batches/batch-02-round117-slide15-review.csv).



Round 104 repairs the title stack on expanded output 109 (Input Space slide 1).
The editable title box has its translucent brown panel, is layered above the
photo and gradient, and preserves the source Bebas Neue 97 pt title. A small
exact-Fall-PDF crop restores the text-free missing photo region between the
title and lower callout panels. Native Google readback confirms the editable
title and added picture. The fresh one-page Google PDF (462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`) was
inspected against exact Fall PDF page 1. R104 remains pilot-verified and is not
integrated into the 92-slide full WIP. See the
[Round 104 diagnostic and output map](combined/final-batches/batch-02-diagnostic.md#round-104--input-space-cover-title-and-gradient-repair).

The R112 exact-source check of outputs 170–178 verifies the blue and purple
editable arrows point from the callouts to “Choose” and “block,” matching Fall
PDF page 9. The nine-state Google pilot confirms the direction and build
sequence; carry the tracked repair into the full WIP.

The source/build inventories identify 17 build-bearing Test Anatomy slides
and 39 Input Space build-bearing nodes. All 17 Test Anatomy slides are
classified: 15 expand to 83 cumulative states and two single-event builds
remain static. Input Space has 38 selected, unskipped build-bearing slides:
29 meaningful sequences expand to 225 cumulative states, and nine remain
complete static slides. Source order 35 is explicitly skipped and excluded.
The latest Round 121 local candidate has 356 ordered slides: 308 generated build-state
rows, 46 other source-slide rows, and two dividers. All 356 slides carry 9 pt
speaker-note metadata. Crosswalks resolve all 85 Test Anatomy chunks and all
238 selected Input Space targets. The Input Space movie-start target maps to
its static poster composite because the Keynote bundle has no playable video.
The newer Test Anatomy Keynote slide has no page in the September PDF; preserve
that comparison-reference gap.

The ordered source page maps, build-sequence maps, source-node audit,
crosswalks, table map, and page 17 portrait repair script are durable. The
The 356-row expanded map and current Round 121 PPTX are generated under ignored `.build`;
the tracked manifest records the state decisions. The nine-slide Google pilot
repaired Input Space slide 17's obscuring poster with the exact clipped Fall
portrait while keeping the table and text editable. Native readback confirms
Source Sans Pro styling, the editable 4×5 table, preserved bold and underline,
and a 920 pt body box. The Key Idea is 36 pt to match the source PDF's
three-line wrap; a fresh Google PDF after that update was visually compared
with exact Fall page 17. The 21 local editable tables contain all 312 mapped
cells. The local LibreOffice PDF is not Google acceptance evidence. The
existing 92-slide WIP has not been structurally reconciled, and no full-batch
write or fresh Google PDF occurred in Round 97. The nine-page slide-17 pilot
contact sheet and all eight ordered states have been reviewed. Slide 11/15
visual repairs, full candidate review, native order/object readback, a fresh
full Google PDF, page-by-page comparison, and acceptance remain open.

The page 8 Input Space repair is reproducible in
[`repair_batch02_inputspace_page8_portrait.py`](combined/repair_batch02_inputspace_page8_portrait.py).
It restores the exact Fall PDF portrait mask and keeps the headline, sentence,
and code in editable text/image objects. The one-slide Google pilot is
[`round 3`](https://docs.google.com/presentation/d/1s_B6Y57KTJDqoAamm9EdJap0gzzqEp3basdQ6x_PdR0/edit).
Its Source Sans Pro narrative and Source Code Pro code styles were verified;
the source repair is now chained into the 92-slide static candidate.

The page 2 agenda repair removes two whitespace-only paragraphs and restores
a semantic two-level native bullet hierarchy. Its two-slide isolated Google
pilot is
[in `Pilots`](https://docs.google.com/presentation/d/1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0/edit).
It was read back and visually checked against exact Fall PDF page 2; the
source repair is integrated into the rebuilt static candidate.

The page 3 repair removes 23 malformed imported arrow shapes and uses a
transparent overlay derived from exact Fall PDF page 3 paths and arrowheads.
State nodes and labels stay editable. A revision-guarded native Slides repair
made all seven 14 pt legend labels fit on one line and restored bold “Last
Time” and “Today” headings. The two-slide pilot is at revision
`gGykbex72iHF7A`; its fresh two-page Google PDF is 100,642 bytes, SHA256
`22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`. Both
pages were visually inspected. The arrow region is the slide's current
object-level image fallback; the rest of the diagram remains editable.

The static local candidate builder verifies the 92 source-slide order and adds
9 pt speaker notes; the build-state expander creates the 356-slide Round 97
candidate described above. The 21 tables map to Input Space source slides 11–19,
28–29, 34–36, 39–41, 44, and 46; source slides 39 and 40 each contain two.
Source/build-map reconciliation confirms a one-to-one match between the 21
selected source PPTX frames and 21 native Google tables. The tracked
[312-cell table map](combined/final-batches/batch-02-input-space-table-map.csv)
records exact text, styling, PDF-measured geometry, and editable row/column
sizes. The generator is
[`repair_batch02_inputspace_tables.py`](combined/repair_batch02_inputspace_tables.py).

Output pages 2–3 have been repaired in place: the Test Anatomy cover banner
matches the exact Fall PDF and the Game Plan's empty bullet paragraphs are
removed, with the HW1 announcement restored to 33 pt. Both pages were checked
against exact Fall PDF pages 1–2. The page 8 portrait/text, page 2 bullet, and
page 3 graph source repairs remain integrated in the local candidate and
verified in small `Pilots` checks. Google Drive “Allow all tools” and the
session-wide project `libreoffice --headless` authorization are active. The
sandboxed `python3 codex_usage.py read` exited while the Codex CLI loaded its
status screen at 04:18 Indianapolis time. After STATUS was refreshed, rerunning
the same approved helper command outside the sandbox succeeded at 04:41:
`5h 78% left · weekly 44% left`. The command prefix is already approved, so no
new permission was needed. If the sandboxed run exits this way again, update
STATUS first and use the already-approved outside-sandbox route.
The latest approved helper read at 05:05 Indianapolis is `5h 75% left ·
weekly 44% left`; STATUS has been refreshed with that value.

## Historical Batch 1 work log

Round 56b visually inspected all 272 pages in 34 contact sheets against the
Fall Introduction and Fault/Error PDFs and decoded Keynote build order. The
review contains 271 pages with no new defect and one user-confirmed fine
outcome; these are review dispositions, not a repair percentage. Rounds 54–56
repaired outputs 224–225, 240–246, and 165, and fit the Modeling Computations
title on outputs 166–192. Round 57 reconciled the 272-slide native readback to
the map with zero changed mappings and zero gaps. Its checked local package has
272 linked notes pages, valid ZIP integrity, complete internal relationships,
and 405 explicitly 9 pt note-body runs; all 155 populated note bodies match
the comparison package. The native notes audit records 689 runs at 9 pt,
including 411 blank-note anchors. See the
[conversion runbook](combined/SLIDE_CONVERSION.md#round-57--local-package-notes-and-live-order-reconciliation).

All 52 Batch 1 build-bearing slides were classified: 37 expand into 198
cumulative states and 15 remain static. The verified visible comment workflow
and the prior repair routes remain in the runbook. Older checkpoints below are
historical and are superseded by the acceptance record above.

Round 44 refreshed the native WIP order at revision `9XZgOPRlL04Qkg` and
confirmed 272 unique IDs match the expected candidate set. The tracked
[live-order planner](combined/plan_batch01_wip_reorder.py) simulated 129 moves
and 143 same-position no-ops. It wrote
`out/.build/batch-01/round44-reorder-plan.json` from native-readback SHA256
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`.
This was the dry run used for Round 45. The 272-request write returned
revision `iFundVtnBZdjXg`, and native readback exactly matched the final
candidate order. Re-read metadata and revision before any future write.

All 52 build-bearing slides are classified: 37 expand into 198 cumulative
states and 15 remain one final static slide. The local candidate has 272
ordered slides and 272 map rows. Its PPTX is 41,741,711 bytes, SHA256
`3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`; its
272-page diagnostic PDF is 5,228,469 bytes, SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. ZIP
integrity, map order, slide relationships, and PDF page count pass. Linux
LibreOffice substitutes fonts, so use Google rendering for font-sensitive
review. Full current Google review has not established a repaired-slide
percentage or remaining-defect count.

Round 39 repaired Fault/Error PDF page 24 (candidate output 130), retaining
its title as editable text while replacing only the image region. Page 61
(output 202) has the exact Fall wording and fitted editable body; LibreOffice's
substituted font wraps the first bullet one line more than the reference, with
no overlap. Page 69 (outputs 224–225) has a repaired four-state layout. Before
Round 43, the 142 original WIP slides were aligned to 142 candidate rows; the
companion gap map recorded the other 130 build states at 31 anchors. Round 43
integrated all 130. The 28 algorithmic map corrections and two exact-source
image-mask ties are source/map alignments, not visual repairs.

Round 40 confirmed 339 native 9 pt note runs on the original 142 slides,
including whitespace anchors on the 66 formerly empty pages. Round 46's full
native readback at `iFundVtnBZdjXg` verified all 272 notes pages, all notes
objects, and 689 text runs; every run is explicitly 9 pt, with 411 blank-note
anchors and no missing or differently sized runs. The per-slide metadata is
in [the native notes audit](combined/final-batches/batch-01-round45-native-note-audit.csv).
Never inspect notes visually. Round 45 applied 129 actual moves and 143
same-position no-ops to the full WIP. Round 44 sent a same-position request for Pilot
slide `p1` at index 0, and Google accepted it. Readback at revision
`mwVhbcO6V10VyA` confirmed the original order of all 11 Pilot slides. A fresh
272-ID WIP readback at revision `iFundVtnBZdjXg` exactly matches the expected
candidate sequence. Round 47's historical scan found these visual issues:
output 2's cover overlay; output 30's wrapped title; blank screenshot on 58;
unexplained text on 59; empty bullet markers throughout many build states;
missing/displaced diagram components in the Introduction page 26 and
Fault/Error pages 65 and 73 build sequences; and a wrapped Modeling
Computations title across outputs 166–192. Output 35's arrow direction needed
high-resolution confirmation. Output 29 was the user-owned schedule slide
`p26` and remained untouched. This historical queue is superseded by Rounds
49–58 and the [Batch 1 acceptance record](combined/final-batches/batch-01-acceptance.md);
these findings do not reopen Batch 1. Batch 2 is now active as recorded in the
current status above and its [diagnostic](combined/final-batches/batch-02-diagnostic.md).

Round 39 adds a source repair for Fault/Error PDF page 24 (candidate output
130), retaining the title as editable text and replacing only its image
region. It also restores the exact Fall wording and a fitted editable body on
Fault/Error page 61 (candidate output 202); LibreOffice's substituted font
wraps the first bullet one line more than the reference, without overlapping
the state cards. Fault/Error page 69's four-state layout is also repaired in
the local candidate (outputs 224–225). The current map is
[`batch-01-round39-expanded-map.csv`](combined/final-batches/batch-01-round39-expanded-map.csv).
Before Round 43, the 142 original WIP slides mapped in order to 142 candidate
rows. The tracked correspondence map preserves that pre-integration alignment;
the companion insertion-gap map records 130 build-state rows at 31 anchors.
Together the maps cover all 272 candidate rows, now all present in the WIP.
A full native page-element readback, including recursively collected group
text and object IDs, and the tracked
[reconciler](combined/reconcile_batch01_wip_candidate.py) corrected 28
mappings relative to the initial Round 39 alignment; exact-source visual
review corrected two image-mask ties, for 30 total. The current gap map has
130 `source_build_state` rows at 31 insertion anchors. Every original source PDF page is represented in the current WIP. Before
Round 43, Introduction page 26 was at state 8/9 and Fault/Error pages 65 and
73 were at 7/7; Round 43 inserted the missing states, including the repaired
page 26 diagram image. The overrides are recorded in
[`batch-01-wip-visual-alignment-overrides.json`](combined/final-batches/batch-01-wip-visual-alignment-overrides.json).
These mappings define structural integration, not visual repairs; the
full-page repair count is still unknown.

Round 40 set the existing WIP's speaker-note text to 9 pt on all 142 slides.
Native readback confirmed 339 runs at 9 pt, including an ordinary-space run
on each of the 66 previously empty notes pages. The notes-only write changed
the revision to `81I4pqOtZCYd2A` without changing visible slide content or
order; as of Round 40, the Round 34 PDF was the latest slide export. The tracked
[`speaker_notes.py`](combined/speaker_notes.py) helper and both local builders
now add a 9 pt notes page to every slide, including slides without authored
notes. Do not inspect notes visually. The 272-slide package check confirmed
272 notes pages and 117 whitespace anchors; the map and slide order remain
unchanged. The user-owned schedule is original WIP object p26; the final candidate maps it
to output page 29. Phase one did not target it. Preserve its content and do not
edit it.

Round 40 and Round 41's small API pilots verified `duplicateObject` with
child-ID mapping, grouped-object deletion, `deleteText` on an editable text
box, and `updateSlidesPosition`. Round 42 also verified native
`deleteTableRow`, `replaceImage` with a local image sidecar, and `createImage`
with a local image sidecar on small pilot slides. Round 41's 11-slide pilot is at
`1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0` (revision
`OrbahhG7xWvjMw` at last readback). This is operation evidence; Round 43 has since integrated the structure. Round 45 final ordering and Round 46 native 9 pt speaker-note metadata verification are complete; full-batch visual verification remains open. Google Drive Allow All Tools and the session-wide LibreOffice authorization are active. Earlier sandbox failures and the 2026-11-29 02:13 UTC platform-escalated usage read are historical. At the historical Round 52 checkpoint, `python3 codex_usage.py read` succeeded through the approved command prefix at 03:14 UTC without escalation: 5-hour usage 70% remaining and weekly usage 65% remaining. The current successful usage reading is recorded at the top of this plan. No permission is pending. If the helper fails in a future run, update STATUS first, then use the real platform approval flow if the command requires it; Drive Allow All and command prefixes do not replace that flow.

Rounds 30–34 repaired and checked selected WIP pages in place, including
pages 42–50, 64, 70, 87–90, 123–125, 132, and 139. The Round 28 eight-slide
pilot's native readback and page-by-page Google PDF review remain valid for the
page 2–3 and page 27 states. See the [Round 39 update](combined/SLIDE_CONVERSION.md#round-39--source-page-24-and-page-61-repairs).

The user set the Google Drive plugin to “Allow all tools”; no approval is
pending, and project Drive operations remain limited to the CS 408 folder.
Session-wide `libreoffice --headless` authorization is active. Before any
future permission request, first attempt to update `STATUS` with the exact
action and scope; only use the platform's actual approval flow if blocked.

The two generated source-deck dividers initially imported blank. The local
builder's editable text boxes lacked explicit DrawingML rectangle geometry;
Arial itself was present. A two-slide Google pilot confirmed that explicit
`a:prstGeom` preserves both text boxes. The same two slides now display the
exact filenames and topics in the WIP, with centered 24 pt bold and 28 pt
regular Arial over a solid pale-yellow `#FFF2CC` background. The generator and
batch instructions now enforce this style.

The Course Grading slides at output pages 24–25 were also repaired in the
Google WIP. Their Fall PDF uses an 80 pt Source Sans Pro title and 66 pt Bebas
Neue table text; the imported cells had been 24 pt Arial and top aligned. The
WIP now uses the source font sizes, middle alignment, and source-matched row
heights on page 24. A two-slide import pilot confirmed that the table font,
size, alignment, and row heights survive a fresh PPTX import. The title face
maps to Arial on that import, so the full WIP keeps a native Source Sans Pro
repair. See [Round 25](combined/SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).

**Speaker notes:** set notes to 9 pt on every slide, including slides without
authored notes. Preserve existing note wording and other properties. The
builder creates an editable notes page with a single ordinary-space run on an
empty body and styles every note run at 9 pt. Confirm every slide by native
text-size readback; do not inspect notes visually.

### Historical build and repair checkpoints

At the Round 27 checkpoint, the 111-page baseline had a 147-page partial
candidate after nine expansions. Introduction PDF pages 2, 3, 4, 6, 12, 15,
17, 18, and 27 had 2,
3, 11, 7, 2, 9, 6, 2, and 3 cumulative states. The original 37 states across
pages 4, 6, 12, 15, 17, and 18 passed local and Google PDF review. The new
states on pages 2–3 and 27 passed local review and the Round 28 native Google
pilot. Page 12's explicit Arial sizes, bullet glyphs, and line breaks
survived import while remaining editable. Page 18's source article image now
precedes its editable headline; Google needed a 31 pt text size and a small
vertical adjustment. Its final line width and baseline closely match the
Fall reference; font substitution leaves it slightly shorter vertically.
The page 6 `~24` line remains unwrapped; page 17's Google-only coarse banner
dash was repaired with a native `DOT` outline update on all six states. The
one-chunk All at Once builds on pages 14 and 16 stay single static slides.

The Keynote show trees are now decoded: Introduction has 92 ordered nodes,
62 skipped, and 30 active; Fault/Error has 108 nodes, 29 skipped, and 79
active. Every unskipped slide matches its Fall PDF page and LibreOffice
candidate slide in order. This resolves the earlier count mismatch and active
slide order. The Introduction reveals on PDF pages 4, 6, 12, 15, 17, and 18 have
11, 7, 2, 9, 6, and 2 cumulative states. All 37 states were reviewed locally
and in separate native Google pilots. Their PDFs have 11, 7, 2, 9, 6, and 2
pages; every page was visually checked, and the final states closely match
the Fall references. Page 18 retains a small Google font-substitution height
difference. Its image-first/headline-second progression has passed local and
Google PDF review. Page 17
needed a native Google `DOT` line-style update after import. Page 16's
single-chunk All at Once build adds no static state. At the Round 26
checkpoint, six earlier expansions had raised the partial candidate from 111
to 142 pages; Round 26 added two object-build sequences and the page 14
classification, for 145 pages total. Ten of 52 build-containing slides were
classified and 42 remained. Round 27 then recorded 147 slides, 11 classified
builds, and 41 remaining. Round 35 recorded 19 classified builds and 33
remaining. Round 36 recorded 37 classified, 15 remaining, and a 228-slide
local candidate. Round 37 completed all 52 build dispositions and produced a
272-slide candidate awaiting full review and structural reconciliation.

Round 16 remains the completed 38-slide diagnostic: native readback confirmed
ordered editable slides and notes on every page; all 38 pages have close
visual review, and the local audit passes package/order/PDF-page/text checks
with slide 6 as the control. Slide 21's newer System test material is retained
although it is absent from the older September PDF. The 16-batch boundary
outline is recorded. Each final batch gets a full-slide solid pale-yellow
(`#FFF2CC`) editable divider before every original source deck, labeled with
its exact filename and following topic; use 24 pt bold Arial for the filename
and 28 pt regular Arial for the topic.

Batch 1 local source repairs cover Introduction pages 2 and 17 and Fault/Error
pages 65, 68, 73, 74, 76, and 77; the three diagram-region crops are documented
last resorts. The uploaded full-batch native Google deck is the live surface
for confirmed visual-only fixes. Keep the local PPTX and maps as the
reproducible source, and rebuild/reconcile them when content, build states,
order, or structure changes, or when a local repair is needed to preserve the
intended result through import.
Introduction page 2's local repair retains the orange Fall 2026 value; its
final two-pass native repair is readable but renders that value black. On
Fault/Error page 68, Google-first loses the source photo, while the local-first
36 pt label repair preserves it and keeps both labels on one line. Keynote IWA
scans found effect markers in 32 Introduction and 37 Fault/Error slide
records; these are locator counts, not animation counts. Structural build
order is decoded; meaningful static expansion remains open. Use local PPTX
repairs by default and native Google Slides edits as a per-family backup when
import-specific defects remain or Google-first evidence is stronger. Page 17
  supports targeted Google-native repair for import-only differences; page 4
  and 6 paragraph pilots confirm local repairs for their editable text-build
  families. For the uploaded full batch, repair visual-only defects in the
  same native WIP and use a local rebuild when content or structure changes.
  Do not repeat the closed
57-deck content-selection analysis. See the
[Round 16 record](combined/SLIDE_CONVERSION.md#round-16--test-anatomy-repairs-and-google-review-complete),
[Round 17 record](combined/SLIDE_CONVERSION.md#round-17--introduction-page-17-repair-pilot),
[Round 18 record](combined/SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot),
[Round 19 record](combined/SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot),
[Round 20 record](combined/SLIDE_CONVERSION.md#round-20--batch-1-course-objectives-paragraph-build-pilot),
[Round 21 record](combined/SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22 record](combined/SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Batch 1 diagnostic](combined/final-batches/batch-01-diagnostic.md).

Round 14 imported the complete 28-slide archived concurrency-
testing lab introduction into native Google Slides. Google readback returned
28 slides in order with native text/slide objects. All 28 Google PDF pages
were visually reviewed against a local diagnostic render of the source PPTX.
The source has no notes parts or timed animations. Its Google PDF is 942,081
bytes; the source map and review PDF/contact sheets are in the pilot folder.
This validates a small direct-PPTX import for an older complete topic; it does
not exercise animation expansion, speaker notes, or `.key` export.

Round 13 imported the complete Fall Lab 1 fuzzing tutorial. Its 40 source
slides became 62 ordered static slides after expanding 8/6/11 paragraph
builds; one AFL screenshot zoom pair is also mapped as sequential states.
Native readback confirmed 62 slides and editable text/native objects; notes
were confirmed on a static slide and an expanded-build slide. All 62 Google
PDF pages were visually reviewed. The Spring Lab 2 tutorial is superseded and
comparison-only. Slide 2 follows the handout's October 30 deadline, while the
syllabus table says November 3; retain that conflict for resolution before
final integration.

Round 13's 1,017,750-byte Google PDF was rendered using one bounded connector
fetch; no `curl` or retry loop was used. Round 12 remains a technical pilot for
older Test Case Minimization pages; Fall is the complete selected TCM source.
The 205–206 concurrency build remains verified in the Round 4 Google PDF.
Part 2 (232 slides) is native Google Slides; its rev3 PDF was compared with
rev2, where 230 pages are pixel-identical and only the repaired panels on
slides 214 and 216 differ. Content selection for all 57 candidates is now
recorded; page/build source mapping remains open.
All 20 files in `slides/f26-pdfs/` and the 57 Keynote packages are present in
the active checkout, but they are not a one-to-one set of exact-revision
pairs. The PDF coverage audit records missing and older references. A
956-page text-overlap audit ranks Fall PDF pages against the current
candidate; it is triage, not a content-selection decision. A visual
pass separated older Symbolic Execution ranges into logic/CACC, symbolic,
concolic, and MultiNyx topics. The first-pass deck audit maps all 57 Spring
entries to Fall candidates (44 exact basenames, 12 topic/renumbering aliases,
and the Spring Lab 2 tutorial to Fall Lab 1/fuzzing material). All 57 entries
now have explicit content-selection outcomes. The five final comparisons
resolved on 2026-11-25: select the latest available Final Review deck with
Fall schedule repairs; include complete older Verified Distributed Systems
and Semantic/Latent Concurrency Bug Detection units; exclude the older mixed
Regression/Integration and Fall 2025 Review decks. Slide/build maps and
conversion remain open. Before the Round 23 full-deck upload, the November 27
read-only Drive root listing returned only `Pilots`. At that historical
pre-Round-23 checkpoint, the 142-slide WIP deck had just been placed in the
root; its placement is documented in the
[Drive guide](combined/GOOGLE_DRIVE_ACCESS.md#pilot-and-final-batch-folder-organization).

## Required live status document

Keep one native Google Doc titled `STATUS` directly in the CS 408 project
Drive folder root (`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`), above `Pilots`.
The [live STATUS document](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
was created and verified on 2026-11-27; its ID is
`1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`, its MIME type is native Google
Docs, and its parent is the designated project folder. Update this same
document about hourly during sustained work and after major milestones. Every
update must put these items in order: permission approvals needed (or none
pending), the current 5-hour and weekly usage percentages from
`codex_usage.py`, current work and near-term plan, the full contents of
`MANUALLYCONVERT.md`, and the full contents of this plan. The status Doc
belongs in the project root and is not a pilot artifact. Write its `Updated:`
timestamp in current Indianapolis local time (`America/Indiana/Indianapolis`)
and label that timezone explicitly. Set every character in the STATUS Doc,
including its headings and final paragraph mark, to Arial 8 pt. Bold and
italic emphasis is allowed only if it keeps the same font and size. Before any future
permission request, first try to update this Doc with the exact blocked action
and scope. If that write is itself blocked, use the platform approval flow;
do not send a substitute chat approval request.

## Branch, restart, and publishing rules

The intended working branch is `spring+2027+bianchi`, based on
`others/fall+2026` at commit `900304aa` (2026-11-15). At the start of each
session, check the actual branch and worktree; do not change remotes or Git
config. The user handles staging, commits, and pushes. Never commit or push
unless explicitly instructed. Keep durable project docs, scripts, maps,
manifests, and compact evidence in Git; keep rebuildable full-size PPTX/PDF/
render files under ignored `out/.build/` and full native decks in the shared
Drive project root.

The root `PROMPT.md` and `out/BRANCH_AND_HANDOFF.md` were temporary machine
handoff files. Their useful instructions were consolidated into
[`README.md`](../README.md), this plan, the Drive guide, and the conversion
runbook; both were retired on 2026-11-29. Recreate handoff files only when the
project is moving to another machine, using these maintained docs and the
current STATUS as sources. `GOAL.md` is user-owned and must not be changed
unless the user explicitly asks.

The main project README was moved from `out/README.md` to the repository-root
[`README.md`](../README.md) on 2026-11-29. The user has updated `GOAL.md` and
removed the old `out/README.md` path; keep the root README as the maintained
navigation hub. `GOAL.md` remains user-owned and must not be edited unless the
user explicitly asks.

**Working branch:** `spring+2027+bianchi`, based on the newest available
course branch, `others/fall+2026` at `900304aa` (2026-11-15). Its selected
documentation, scripts, and compact maps are being added; generated slide
decks and PDFs remain local and unadded because of their size.

This is the live plan for converting the selected Fall-first course material
and complete older-only topics into reliable, editable Google Slides. The
2,235-slide Spring-centered collection is a comparison baseline, not the final
source list. Update this plan after each major milestone and about hourly
during active work. Estimates are hands-on time unless noted; revise them as
batch size, API behavior, and review effort become measurable.

## Goal and fixed decisions

- Use the newest available version of each topic or artifact. Include older
  material only as a complete topic that newer sources do not cover; record
  its source and version in the crosswalk.
- Topic selection is complete for all 57 candidate rows. Do not repeat or
  broaden that analysis. Use the complete Fall source wherever Fall covers a
  topic, and include only complete older-only topics absent from Fall. The six
  selected older-only units are the archived concurrency-testing lab
  introduction, Verified Distributed Systems, Semantic/Latent Concurrency Bug
  Detection, Record and Replay, Deterministic Execution, and Static Testing
  Tools. Their decisions are in the [selection audit](combined/older-topic-selection-audit.csv).
  Do not append isolated older examples or criteria to Fall-covered topics.
- Use existing full-deck PDFs first and verify that they match the selected
  Keynote revision. Manual PDF export by the user is a last resort. The current
  [request list](MANUALLYCONVERT.md) has one open request for a complete exact-
  revision PDF of Input Space Partitioning source slide 37; use the documented
  full-deck procedure and clear the entry when fulfilled.
- Preserve original order. **Never split an original source deck or a topic.**
  A block boundary is valid only after a complete source deck and a complete
  topic. Keep adjacent decks together when one topic spans them; keep an
  entire deck together when it covers several topics.
- First identify ordered, indivisible deck/topic groups. The final upload
  target is **16 conceptual batches**, roughly one lecture week each. Let slide
  counts and file sizes vary to preserve source-deck and topic boundaries.
  Never cut a deck or topic to reach an equal-size target.
- Use the current syllabus and course sequence to place batches. Consult the
  previous course schedule to estimate roughly one class week per batch; keep
  a topic whole when it spans the estimated week boundary.
- The Introduction course schedule slide is user-owned. Do not edit its
  schedule content or let that slide block agent work; the user will make that
  correction directly.
- Preserve text, code, shapes, diagrams, pictures, and notes as editable
  objects where reliable. For text-fit problems, inspect width, height, and
  insets before reducing font size. Keep an image fallback limited to the
  smallest element that remains unreliable; whole-slide images are a last
  resort.
- Set speaker-note text to 9 pt on every slide, including slides without
  authored notes. Preserve note wording. The batch builder creates editable
  notes pages and gives each empty body a single ordinary-space run styled to
  9 pt. Confirm every slide by native text-size readback; do not inspect notes
  visually.
- **Repair route:** build reproducible source repairs in the local PPTX, then
  import and verify the Google PDF. Once the full WIP is uploaded, make
  confirmed visual-only fixes in that same native deck to avoid unnecessary
  full-deck re-imports. Rebuild/reconcile locally for source-content, build,
  order, or structural changes, or when a source-side repair is needed to
  preserve media through import. Paired page 2 and page 68 evidence and the
  full-batch workflow are in the
  [conversion runbook](combined/SLIDE_CONVERSION.md#full-batch-working-deck-workflow).
- Convert meaningful instructional animation or reveal builds into
  sequential static slides in the original build order. Map every generated
  slide to its source slide and build state. Keep the expanded sequence within
  its source deck/topic group; final output count can exceed 2,235.
- Pace Google Drive calls serially. Leave at least 5.5 seconds between
  import, structural read, export, and fetch operations, and wait longer after
  slow responses or rate-limit signals. Validate each block before uploading
  the next.
- Set the 16 contiguous conceptual batch boundaries once, using whole source
  decks/topics and the syllabus/homework sequence. Then complete Batch 1 in
  full—map, convert, repair, upload, read back, export, inspect every page,
  and document—before starting Batch 2. Repeat in order through Batch 16.
- Put every full-batch deck, including WIP copies, directly in the shared
  Google Drive folder root, one level above `Pilots`. Mark unfinished decks
  `WIP - needs fixes`; use `Pilots` only for small isolated test sets.
- Aim to keep a batch PDF below 10 MB when its natural conceptual boundaries
  allow it. Do not split a source deck or topic for size. A larger PDF triggers
  the documented no-curl LRO/browser fallback only for that actual batch; a
  standalone >10 MB transfer test is not a project gate.
- Keep this plan, the root [README](../README.md), and the runbook aligned with
  verified evidence. The root README must link to every relevant project
  Markdown file, script, and artifact folder.

## Completed and verified

- Round 14 imports `labs/lab1-archive/slides/lab1_intro.pptx` as the native
  Google deck [Concurrency Testing Lab Introduction Pilot Round 14](https://docs.google.com/presentation/d/1tAObwDTGc_EJ6aD4nXIceRTPjc3vF63hOPDdxFdZ0WE/edit)
  in the Drive `Pilots` folder. The source has 28 slides, no `p:timing` parts,
  and no speaker-note parts. Native outline readback returned exactly 28
  sequential slides and editable text; the Google PDF also has 28 pages.
  Every page was inspected in the Google contact sheets and compared with a
  local LibreOffice diagnostic rendering of the original PPTX. No layout or
  clipping issue requiring repair was found. This is an older complete
  concurrency-testing lab topic, not Fall's current fuzzing Lab 1. See the
  [Round 14 runbook record](combined/SLIDE_CONVERSION.md#round-14--older-concurrency-testing-lab-introduction)
  and [older-topic decisions](combined/older-topic-selection-audit.csv).
- Round 4 remains the full 260-slide Part 1 comparison baseline.
- Rounds 5–11 tested image recovery, code and text fit, arrows, CFG diagrams,
  subset relations, and font-fit repairs with small Google imports.
- Round 11 revision 4 covers combined slides 114–116. It keeps slide 114 as
  an unchanged control and repairs the `Program Text`, `CFG`, `true`, and
  `false` labels on slides 115–116. Google's export matches the Round 4
  control at 120 dpi; text and slide order checks passed. The final native
  deck, PDF, and page map are recorded in the
  [Round 11 runbook entry](combined/SLIDE_CONVERSION.md#round-11--cfg-label-fit-with-original-fonts).
- The Round 11 repairs preserve the original label fonts. Removing
  unnecessary horizontal insets and disabling wrapping solved the split
  labels. A local LibreOffice check substituted a wider font because Bebas
  Neue was unavailable, so LibreOffice is an optional diagnostic renderer;
  Google's PDF is the visual acceptance render.
- The local [pilot audit script](combined/google-slides-pilot/audit_conversion_pilot.py)
  passed Round 11 without a Linux PDF. It checked PPTX structure, page map and
  order, unchanged control XML, Google PDF page count and text, and
  pixel-identical control rendering. The audit does not replace visual review.
- Native text replacement and readback passed on a disposable Round 10 copy
  and on the requested Round 4 deck. On a disposable copy of Round 11 rev4,
  `updatePageElementTransform` moved an imported arrow line by 1 pt and
  readback confirmed the move; a second guarded update restored its exact
  original transform. An `updateLineProperties` color change was rejected
  with `INVALID_ARGUMENT` for that imported arrow. This establishes a tested
  position edit for that object and a failure for that style update, not
  general editability of all line objects. See the
  [Google API evidence](combined/GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).
- The Google API roundtrip used serial calls with at least 5.5 seconds between
  operations. Round 11 had no rate-limit response. Its final Google PDF is
  242,663 bytes and has three 1,024 × 768 pages.
- On November 24, 2026, the existing 232-slide editable Part 2 (slides
  261–492) imported successfully to the shared Drive folder as native Google
  Slides: [Part 2 scale-validation deck](https://docs.google.com/presentation/d/1CFsmvh6YcpiNkJJye8NR0fP2c_ScFlEAXSc8Mm9Yj3k/edit).
  A native structure readback returned exactly 232 slides with IDs `p1`
  through `p232` in order. Google generated one PDF export, 9,478,484 bytes;
  its returned text begins with Data-Flow Coverage Criteria and proceeds to
  Input Space Partitioning and the later source topics. The renderer found no
  local `workspace_path`, so this is a structural/import pass, not a visual
  pass. Do not count Part 2 as fully verified until that PDF is locally
  available and compared page by page. The single export did not produce a
  rate-limit response.
- Round 15 established an explicit LibreOffice `.key`-to-PPTX path on Linux
  and a native Google Slides import, but the Test Anatomy result is diagnostic
  only because of layout defects and one unmapped slide. Its 37-page Fall PDF
  is a useful visual baseline, but predates the latest Keynote member by a
  month. See the [Round 15 record](combined/SLIDE_CONVERSION.md#round-15--fall-test-anatomy-linux-keynote-diagnostic).
- The nine local editable batch PowerPoints now sit directly in
  `out/combined/`, with ranges in `editable-parts-manifest.json`. All 17
  Google presentations formerly at the shared folder root were confirmed by
  metadata as pilots or disposable tests and moved into its `Pilots`
  subfolder. The shared folder root is reserved for final batches. The local
  and Drive locations are described in the
  [pilot folder guide](combined/google-slides-pilot/README.md).
- All project Markdown files, every relevant conversion/repair/audit script,
  source map, manifest, and working folder are linked from the
  [root README](../README.md).
- The initial source crosswalk is at
  [source-version-crosswalk.csv](combined/source-version-crosswalk.csv). It
  maps the 19 Fall lecture PDFs and the separate Integration Testing Bad PDF
  to candidate current sections. Use the source-deck and older-topic audits
  for the recorded use/exclude decisions; this crosswalk remains a page-level
  provenance and source-map aid. **Correction from the
  metadata audit:** the Fall PDFs (August–November 2026) postdate the
  Spring-centered Keynote candidates (January–August 2026). Use Fall content
  as the latest source where it covers the same material; page/build-level
  mapping remains open. The older-topic decisions are already recorded in the
  selection audit.
- On 2026-11-25 the repository was switched to `spring+2027+bianchi`, based
  on the newest source branch, `others/fall+2026` at `900304aa`. Local tracking
  branches were created for all four pre-existing branches so `git branch`
  lists the full set.
- The 20 Fall source PDFs (19 numbered lectures plus the Integration Testing
  Bad draft, 956 pages total) are stored on `others/fall+2026` under
  `slides/f26-pdfs/`. They were extracted into `out/.build/fall-source/`
  without changing branches. All actual page counts matched the expected
  counts; the compact audit is
  [fall-source-metadata.csv](combined/fall-source-metadata.csv). All 57
  candidate rows now have recorded use/exclude outcomes; exact source/build
  mapping and conversion remain open.

## Historical planned work and estimates

This older roadmap records completed planning and checkpoints; it is not the live queue. Use the ordered next work and estimates at the top of this file.

### Historical Batch 2 queue — Round 148 checkpoint

1. Integrate the source-matched three-state native pilot for candidate outputs
   295–297 / Fall PDF page 35 / Keynote slide 36 into the same root WIP.
   Estimate: 20–40 active minutes plus paced Drive calls.
2. Continue through complete source groups in map order, applying tracked local
   and native repairs to the same root WIP. Re-read live Drive metadata and
   revision before each write set.
3. Integrate all 356 mapped rows, validate local package order and source/build
   map coverage, and verify native order, objects, and 9 pt speaker notes.
4. Export a fresh Google PDF and inspect every page against the best available
   exact source. Repair the page 84 poster-size issue and other confirmed
   defects, then accept Batch 2 only after every gate passes. Start Batch 3
   only afterward.

These are active-time ranges; Drive pacing and any repair reruns add elapsed
time. Batch 2 remains unaccepted until every exit condition is evidenced.

These estimates exclude waiting time between API calls and assume each pilot
needs no unexpected repair cycle. Confidence is lower for untested Google
behavior and for full-deck visual review.

| Order | Work | Estimate | Exit condition |
| ---: | --- | --- | --- |
| 1 | **Complete 2026-11-25.** Record content-selection outcomes for all 57 source-deck candidates and the older-only topics. | 2–4 hours · medium | Every candidate has a use/exclude decision. Six complete older-only units are selected: archived Concurrency Testing Lab Introduction, Verified Distributed Systems, Semantic/Latent Concurrency Bug Detection, Record and Replay, Deterministic Execution, and Static Testing Tools. The mixed Regression/Integration and stale Fall 2025 Review decks are excluded whole. Do not repeat selection; exact source/build mapping is a batch conversion task. See the [source-deck audit](combined/source-deck-topic-audit.csv) and [older-topic audit](combined/older-topic-selection-audit.csv). |
| 2 | **Complete 2026-11-25.** Resolve the concurrency build around combined slides 205–206 using the latest Keynote export and the existing Round 4 Google PDF. | 45–90 min · medium | Confirmed: Keynote export pages 19–20 and Google PDF pages 205–206 show the first comic panel followed by the complete comic. Two distinct picture/crop objects preserve the ordered build; no new import is needed. See the [build audit](combined/SLIDE_CONVERSION.md#animationbuild-audit-combined-slides-205206). |
| 3 | **Complete 2026-11-25 (technical pilot only).** Reconstruct four older Test Case Minimization pages to test editable math and Google font rendering. | 45–90 min active · medium | Rev2 readback confirmed four ordered editable slides with no images; all four Google PDF pages were inspected. Round 12 is a conversion-method sample, not final content; Fall is the selected complete TCM source. |
| 4 | **Complete 2026-11-25 (diagnostic only).** Test the explicit Linux LibreOffice `.key`-to-PPTX route using Fall Test Anatomy, then import into Google Slides. | 1–3 hours active · medium | Round 15 identified the repeated question, slide 9 overlay, and valid newer quote/build page; Round 16 applies targeted repairs. See [Round 15](combined/SLIDE_CONVERSION.md#round-15--fall-test-anatomy-linux-keynote-diagnostic). |
| 5 | **Removed as a separate gate.** Do not build and measure an integrated legacy Part 1 before the final batch sequence. Use existing scale evidence and measure the actual Batch 1 workflow instead. | 0 min | No standalone Part 1 import is required to begin Batch 1. |
| 6 | **Complete 2026-11-25.** Verify Part 2 rev3: 232-slide native readback, Google PDF, and full-page regression comparison against rev2. | 30–90 min · low | 232 slides/pages confirmed. Only the intentional fixes on slides 214 and 216 changed; both rendered panels and editable text were reviewed. Evidence is linked from the [Drive guide](combined/GOOGLE_DRIVE_ACCESS.md#part-2-scale-import-and-pdf-transfer). |
| 7 | **Complete 2026-11-25 (source/conversion pilot).** Import the complete Fall Lab 1 tutorial, expand and map its builds, verify native order/notes, and inspect the Google PDF. | 45–90 min active · medium | Complete: 40 source slides became 62 ordered slides; paragraph states 8/6/11 and the AFL screenshot zoom pair are mapped. All 62 Google PDF pages were inspected. Spring Lab 2 tutorial is comparison-only. The Oct 30 handout vs Nov 3 syllabus deadline conflict remains open. See [Round 13](combined/SLIDE_CONVERSION.md#round-13--fall-lab-1-fuzzing-source-and-build-mapping). |
| 8 | **Complete 2026-11-25 (older-topic import pilot).** Import the complete archived concurrency-testing lab introduction, map it, and compare every Google-rendered page with the PPTX source. | 45–90 min active · medium | Complete: 28 ordered slides and 28 Google PDF pages; all pages visually reviewed against the source's local diagnostic PDF. No layout repair needed. The source has no notes or timed animation. See [Round 14](combined/SLIDE_CONVERSION.md#round-14--older-concurrency-testing-lab-introduction). |
| 9 | **Complete 2026-11-26.** Review all 38 pages of the Round 16 Google export against the current Keynote-derived deck and September PDF where applicable; repair verified defects. | Complete · 0 min remaining | All 38 map rows have close review. Repairs cover slide 1's banner, slide 2's empty bullets and line fit, diagram regions on slides 4–5, agenda bullets on 7 and 38, and the blank code row on 25. Google shows `3.` on the restored blank row; source PDF leaves it unnumbered. The audit passes page order/count, requested text, and slide 6's unchanged XML/pixel control. See [Round 16](combined/SLIDE_CONVERSION.md#round-16--test-anatomy-repairs-and-google-review-complete). |
| 10 | **Complete 2026-11-26.** Set the 16 conceptual boundaries from the closed selection audit and Fall syllabus. | Complete · 0 min remaining | [BATCH_BOUNDARIES.md](combined/BATCH_BOUNDARIES.md) records the ordered groups, complete source topics, Week 12 Midterm 2 review and Week 15 Floyd/Dafny source gaps, and six older-only units. Confirm those source gaps before the affected batches; do not substitute an unrelated topic. Every final batch gets a full-slide, solid pale-yellow (`#FFF2CC`) editable divider before each original deck. Center the exact filename in 24 pt bold Arial and the following topic in 28 pt regular Arial; map each divider separately. |
| 11 | **Complete 2026-11-29.** Accept Batch 1 and update the in-place native deck title and records. | Complete · 0 min remaining | The 272-slide native deck is accepted in the project root. The user confirmed output 29 / `p26` is fine; no correction was needed. See the [acceptance record](combined/final-batches/batch-01-acceptance.md). |
| 12 | **In progress.** Convert, repair, upload, and accept Batches 2–16 in order; Batch 2 is active. | Batch 2: 14–28 active hours · low confidence; recalibrate after its acceptance | Every batch must have its complete source/build map, local package checks, one full native deck in the project root, native order/object readback, full Google PDF review, documented repairs/exceptions, and acceptance before the next batch begins. Finish all 16; a plan, pilot, partial batch, or successful import is not completion. |
| 13 | Use the no-curl large-PDF fallback only if a real batch export exceeds the direct response limit. | Conditional: 30–90 min if needed | Try the documented `files.download` LRO or authenticated browser route for that batch. Do not run a standalone size test and do not split a whole deck/topic just to fit the limit. |

## Historical open issues snapshot — Round 185

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 276 repaired outputs 165–166; Round 277 reviewed source slide 8 states at outputs 167–169; Round 278 passed all nine cumulative states of Input Space source slide 9, outputs 170–178. Their sequence at current WIP positions matches the fixed Round 112 nine-state pilot, and output 178 matches exact Fall PDF page 9. The current native revision remains `kamQ2zpk7TqJ5g`; current Google PDF: 356 pages, 8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`. The editable straight-arrow approximation of the source hand-drawn paths remains documented. The 356-row map is contiguous. Output 298 still needs exact-revision source comparison. Drive and LibreOffice permissions are active; no approval or 404 is pending. Usage percentages unavailable after the helper timed out reading Codex `/status`; 97%/100% is historical. `GOAL.md` is unchanged.

Resolve output 298's four editable examples against a complete exact-revision PDF when source order reaches it. Preserve the native values until their source status is established. Continue through all 124 planned outputs after output 232, then finish full-page review and the complete Batch 2 acceptance gate before starting Batch 3.

## Historical queue — Round 166 (superseded by the Round 185 checkpoint above)

1. Historical plan item: output 210 was believed to be an eight-state build. Round 180 source decoding instead produced two states, now inserted and reviewed at outputs 210–211. Its next pointer at Round 180 was output 225; by Round 184 the pointer had advanced to output 232. Later checkpoints supersede it; use the active queue at the top of this file.
2. Resolve output 298's source difference with the complete manual export
   requested in MANUALLYCONVERT.md; preserve its four editable values until the
   exact revision establishes the correct content.
3. Proceed through the remaining mapped slide states in source order. Review WIP pages in bounded groups, refresh readback and the
   Google PDF after structural repair sets, fix confirmed defects, and update
   the source/build map.
4. Verify package/map/order and native 9 pt notes for every slide using
   `get_slide`; finish page-by-page source comparison, document exceptions,
   and accept Batch 2 only after every gate passes. Then start Batch 3. Refresh
   PLAN and STATUS at milestones and about hourly during sustained work.

These active-time estimates exclude Drive pacing and external wait time. Batch
2 remains unaccepted until every completion check passes.

## Suggested `/goal` text

In the Codex app, enter `/goal` and paste this objective in the current
project thread:

```text
Complete the CS 408 slide project described in README.md and out/PLAN.md.
Deliver exactly 16 conceptual Google Slides batches covering the audited
Fall-first content plus complete older-only topics. Never split an original
source deck or topic. Convert meaningful animations into ordered static
slides. For every batch, upload to the shared Drive root, verify slide count,
order, editability, and notes, export a Google PDF, and compare every page
with an exact-revision source PDF or the best available verified reference.
Repair defects, record reusable conversion rules, and update the linked
Markdown and maps. Finish Batch 1 completely before starting Batch 2, and
continue in order. Put every full batch deck, including WIP copies, directly
in the shared Drive root, one level above Pilots. Name unfinished decks `WIP -
needs fixes`; keep improving the same native Google Slides deck there and
rename it after acceptance. Use Pilots only for small isolated test decks.
Use existing PDFs first; consult out/MANUALLYCONVERT.md only after other
reference options fail. Aim for batch PDFs below 10 MB when natural
boundaries allow; use the no-curl large-export fallback only if a real batch
exceeds the limit. Keep Drive calls at least 5.5 seconds apart; never use a
shell downloader for Drive files. Do not commit or push.
Mark the goal complete only after all 16 batches are uploaded and every batch
has a complete map, native readback, and page-by-page visual review. A pilot,
partial upload, or documentation update is not completion.
```

Keep the goal active until the acceptance records for all 16 batches pass. A
temporary approval, source, tool, or session delay is not a reason to mark the
project stalled or abandon it: record the specific dependency in STATUS, keep
working on independent tasks, and resume the dependent step when available. The
goal is complete only after all 16 full batches are uploaded and verified.

## Persistent project continuity rule

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
