# Batch 2 diagnostic — active, not accepted
**Drive 404 rule:** if any Drive/Slides request returns 404, double-check the exact ID against fresh metadata from the CS 408 project root or the canonical saved link, correct any copied-ID error, and retry a read before diagnosing access or connector failure. Keep making independent local progress while resolving it.
**Updated:** 2026-12-02 20:14 EST Indianapolis time; latest live Drive read verified the Round 257 WIP (290 slides).
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 257 expanded Test Anatomy Keynote source order 27 / exact Fall PDF page 26 into outputs 78–80 as three ordered cumulative paragraph states. The latest verified native order has editable slides r257o78, r257o79, and retained p28 at WIP pages 78–80. Fresh project-folder listing and exact metadata confirm the same native Google Slides WIP, ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, directly in the project root; fresh Slides readback confirms 290 ordered slides at revision `je_Fbhs539Wopw`. The latest checked Google PDF is still the Round 257 290-page export (8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`); pages 78–80 passed focused review against exact Fall PDF page 26. The source/build map has 290 contiguous live positions and 66 outputs awaiting integration. Recent Drive listing, metadata, and Slides reads succeeded with no 404; no Drive or LibreOffice permission is pending. If a 404 recurs, verify the exact ID against fresh project-root metadata or its canonical link, correct any copied-ID error, and retry a read before diagnosing access. At 20:13 Indianapolis time, `python3 codex_usage.py read` exited with `TimeoutError`; current percentages are unavailable and 97%/100% is historical. Continue at output 81 / source order 28 / exact Fall PDF page 27. Full-batch page review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open.


## Round 257 — Test Anatomy source slide 27, outputs 78–80

Three ordered cumulative paragraph states represent Keynote source order 27 / exact Fall PDF page 26. The [tracked native generator](../repair_batch02_test_anatomy_slide27_native.py) repairs image/title layering, adds two editable clones, and trims each clone at the verified paragraph boundary. Native readback confirms `r257o78`, `r257o79`, and retained `p28` at pages 78–80, exact cumulative text without trailing empty bullets, and 9 pt notes. All three Google PDF pages passed focused comparison against the exact Fall PDF. See the [three-row review map](batch-02-round257-test-anatomy-slide27-review.csv).

The current WIP still has 290 ordered slides at revision `je_Fbhs539Wopw`; its latest checked PDF is 290 pages, 8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`. The live source/build map has 290 contiguous positions and 66 outputs still awaiting integration. Continue with output 81 / source order 28 / exact Fall page 27. Full-deck review, output 298 source-revision reconciliation, the all-slide notes audit, exceptions, and Batch 2 acceptance remain open.

## Round 256 — Test Anatomy static source slide 26, output 77

Output 77 is Test Anatomy Keynote source order 26 / exact Fall PDF page 25. The source inventory records one `All at Once` chunk and no meaningful intermediate state, so the source remains one complete static slide. Repair generator: [editable native repair](../repair_batch02_test_anatomy_static_slide26_visual.py). Review record: [one-row map](batch-02-round256-test-anatomy-slide26-review.csv).

Fresh native readback confirms output/WIP page 77 is `p27`, the deck remains 288 slides at revision `f9hdxmSvX7Gd2g`, and the speaker note runs are 9 pt. The title, body, syntax-highlighted code, callout polygon, and callout text are editable. The anatomy poster remains an editable picture behind an editable 0.80-alpha white rectangle; the whole slide is not flattened. Google import had reduced the source callout to 15.91 pt and removed its line tilt. The repair restores 34 pt Arial, bold `Observe:`, the source break after “only,” and a transform aligned to the banner. Focused Google PDF page 77 matches the callout angle, width, line positions, and source layout.

The fresh Google export is 288 pages, 8,047,679 bytes, SHA256 `d0b61069ce8f3be830820d2938f5845f9731bc86cf5d4bb411880196e48391c6`. It was materialized using the connected Drive fetch with bounded `include_base64: true`, then page 77 was rendered locally and inspected against `slides/f26-pdfs/03-408st-Test-Anatomy.pdf`, page 25 (37 pages, SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The source/build map now records the native position and review evidence; 288 of 356 output rows have live positions and 68 remain to integrate. No Drive call returned 404. Fresh metadata confirms the canonical WIP ID and its project-root parent. Continue at output 78 / source order 27 / exact Fall PDF page 26; expand its three paragraph states in order, then continue source order. Batch 2 remains unaccepted. The full-batch review, output 298 source-revision reconciliation, notes audit, exception log, and acceptance gate remain open.


## Round 255 — Test Anatomy source slide 25, outputs 69–76

The source-node audit records two build events and eight chunks: seven ordered `By Paragraph` reveals in body shape 508, followed by one `All at Once` code-group reveal 509. The tracked [native repair generator](../repair_batch02_test_anatomy_slide25_native.py) duplicated editable native `p26` into outputs 69–75, trimmed future body paragraphs at verified character indices, removed the code group from those seven states, and retained `p26` as output 76 / 8/8. Native order and text readback confirm all cumulative body states. Every state retains the anatomy image, editable title/body/blue rule, and an editable 0.80-alpha white wash behind the text; no full-slide fallback was used.

Output 76 initially rendered the imported image above the title and the code list without the blank row shown in the source. The repair moved the editable anatomy image behind a white wash, brought the title/body/code to the front, and inserted the missing newline so the code frame divider falls between the comment and `__init__`. Slides renumbered the blank line as `3.`; a small editable white rectangle covers only that generated number on the white code-frame area, preserving the visible sequence 1, 2, 4, 5. A first content write was rejected atomically with HTTP 400: native paragraph metadata ended at index 280, but `deleteText` rejected end index 280 because its effective text length is 279. Correcting the range to end at 279 preserved the terminal newline; readback of all clones confirmed the intended cumulative text. A first mask export exposed that `createShape` normalized the native size to 3,000,000 EMU, regardless of requested size; derive the transform scale from the returned native size, then inspect a fresh Google PDF to ensure the editable shape covers only the intended region.

Fresh native readback at revision `DDXJxgO1frelQw` confirms 288 ordered slides; outputs 69–76 are `r255o69`–`r255o75`, then `p26`. The eight states all retain 9 pt speaker-note runs. The exact Fall reference `slides/f26-pdfs/03-408st-Test-Anatomy.pdf` is 37 pages (SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The fresh Google export is 288 pages, 8,047,574 bytes, SHA256 `9ac9a09750264e956a935d9323f76cc049641fc5adc8fc613d481d9af247ac43`. The helper saved the full PDF but its bulk `pdftoppm` stage failed; local focused renders of pages 69–76 were inspected against exact PDF page 24 and the ordered source build sequence. All eight pass. See the [eight-row review map](batch-02-round255-test-anatomy-slide25-review.csv), [356-row live map](batch-02-expanded-slide-map.csv), and [repair generator](../repair_batch02_test_anatomy_slide25_native.py). There are 288 contiguous mapped positions and 68 output rows without live WIP positions. Continue at output 77 / source order 26 / exact Fall page 25; Batch 2 remains unaccepted.

## Round 254 — Test Anatomy static source slide 24, output 68

Output 68 / native `p25` is Test Anatomy Keynote source order 24 / exact Fall PDF page 23. The source-node audit confirms zero build events, chunks, or transitions, so preserve one static state. The tracked [title fit](../repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](../repair_batch02_test_anatomy_slide24_bullet_colors.py), and [source-aligned bullet text](../repair_batch02_test_anatomy_slide24_bullet_alignment.py) repair the existing WIP in place. The two-line headline overflow was corrected while preserving separate editable title, suffix, and superscript number. Source-green second-level bullets were rebuilt as five editable `#4D6600` circles; their text paragraphs have no list glyph and align at the source x=122.6 pt column. The primary Driver/Stub bullets remain native list paragraphs. The footer citation, body text, 3 component boxes, labels, and dashed arrows remain native; no slide image fallback was used.

Fresh native readback confirms 281 WIP slides at revision `eGpJyi6IoVLjAw`, output/page 68 is `p25`, the slide has 29 editable elements and zero image elements, and speaker notes are 9 pt. The fresh Google PDF has 281 pages, 8,037,237 bytes, SHA256 `b389cb68cf41907481ddadf987cddedba737ac9a58ae6d198408d341db2bf0c8`. The export helper saved the PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered page 68, then it was inspected against exact Fall PDF page 23 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). Title and subtitle one-line wraps, body line breaks and indents, bullet colors, citation, component boxes, labels, and dashed-arrow direction pass focused review. See the [review row](batch-02-round254-test-anatomy-slide24-review.csv) and the [356-row source/build map](batch-02-expanded-slide-map.csv). The WIP has 281 ordered slides; 75 map rows still lack a live position. Continue at output 69 / source order 25 / exact Fall PDF page 24, with eight cumulative build states. Batch 2 remains unaccepted.

## Round 253 — Test Anatomy static source slide 23, output 67

Output 67 / native `p24` is Test Anatomy Keynote source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero build chunks, and no transition, so preserve one static state. The [tracked visual repair generator](../repair_batch02_test_anatomy_static_slide23_visual.py) removes the import-only blank paragraph and bullet indent, restores 36 pt Source Sans Pro with the source blue/bold “Doubles” run, and aligns a transparent editable text box to the source. A first export revealed that the 450 pt imported box still wrapped “choose”; widening to 480 pt restored the exact three-line headline without moving the editable poster image. Native readback at revision `lCLL2S5MClSgyw` confirms the 2-element slide: editable poster `p24_i497` plus headline `p24_i498`; speaker notes read 9 pt. The fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered after the full-deck helper raster step stopped, then compared to exact Fall page 22. Poster brightness/crop and headline placement align closely, with no clipping or overlap. See the [review row](batch-02-round253-test-anatomy-slide23-review.csv). The live map remains 281 unique contiguous positions, with 75 of 356 output rows unmapped. Continue at output 68 / source order 24 / exact Fall PDF page 23.

## Round 252 — Test Anatomy source slide 22, outputs 60–66

Outputs 60–66 are the seven ordered cumulative states for Keynote source order 22 / exact Fall PDF page 21. The [tracked native repair generator](../repair_batch02_test_anatomy_slide22_native.py) duplicates the full final state, removes future list content at exact paragraph boundaries, and repairs the two editable list-box widths after export showed “Easier fault isolation” and “No false negatives” wrapping. State order is arrow, three right-side list paragraphs, then three left-side list paragraphs. Native readback at revision `RQiPY6Q2Y7_XrA` confirms the six clones and retained final slide in WIP pages 60–66, editable title/body/list/arrow/rule, 0.80-alpha editable image wash, and 9 pt notes on every state. The fresh Google PDF has 281 pages, 8,093,493 bytes, SHA256 `83176b49e911e5254184d6c23822fff14198fc872c9348f0f36dd932bed532ff`. The Slides helper saved the valid PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered pages 60–66, which were inspected against the exact Fall PDF. The list widths now keep both longest phrases on one source-like line. See the [seven-row review map](final-batches/batch-02-round252-test-anatomy-slide22-review.csv). The 356-row live map now has 281 unique contiguous WIP positions and 75 unmapped rows. No Drive calls returned 404; the current project-root, Slides, and Docs reads succeed. Continue at output 67 / source order 23 / Fall PDF page 22.

## Round 251 — output 59 Google repair and review

Fresh project-root metadata confirmed the canonical WIP ID and parent before the native read and writes. The title still identifies Batch 2 as WIP. The existing WIP remains 275 slides at revision `7v4GirVcHJhUbQ`; native readback, revision-guarded edits, and connected Google PDF export succeeded, with no 404. The 275-page export is 8,078,834 bytes, SHA256 `e2f7ba37686f865f79cc98ab955a4006d7357dab2d1424b1095b9e479f4f7c03`. We rendered and inspected page 59 against exact Fall Test Anatomy PDF page 20. The [tracked repair generator](../repair_batch02_test_anatomy_static_slide21_visual.py) and [review row](batch-02-round251-test-anatomy-slide21-review.csv) record the editable repair and readback. When a 404 occurs, double-check the exact requested ID against fresh root metadata or the canonical link, correct copied-ID mistakes, and retry a read before diagnosing connector access; continue local work while resolving it.

## Round 250 — Test Anatomy static source slide 20, output 58

Output 58 / native `p21` is Test Anatomy Keynote source order 20, converted slide 20, and exact Fall PDF page 19. The source sequence inventory and source-node audit report zero build events, chunks, and transitions, so retain one complete static state. The tracked [native visual repair generator](../repair_batch02_test_anatomy_static_slide20_visual.py) restores image/title layering with a 0.80-alpha editable wash, Source Sans Pro title/body, bold topic labels, and Source Code Pro 21 pt code. Measure the editable code frame from the rendered exact PDF; then align code text with paragraph indents separately. When setting the body font, explicitly restore the bold ranges because changing weighted font family to regular can remove imported bold emphasis. Native readback at revision `JRMrRdPlC8nzSw` confirms 275 ordered slides, output 58, editable text and images, measured code geometry, bold labels, and 9 pt notes. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against exact Fall PDF page 19 and matches closely. See the [review row](batch-02-round250-test-anatomy-slide20-review.csv). Continue at output 59 / source order 21.

## Round 249 — Test Anatomy source slide 19, output 57

Output 57 / native `p20` is source order 19 / Fall PDF page 18. The source sequence inventory reports no build events, chunks, or transitions, so this remains one static state. The tracked [repair generator](../repair_batch02_test_anatomy_static_slide19_visual.py) keeps the source title, body, code, image, rule, and wash editable. It fixes image/title order, restores Source Sans Pro title/body and Source Code Pro 21 pt code, and adjusts the dashed frame and code paragraph indents from exact rendered-source measurements. The native revision `A-s-TXDQwhjdWg` confirms p20 at page 57, complete text, 9 pt notes, and geometry. The fresh Google export has 275 pages (8,078,558 bytes; SHA256 `1a27017c3b76148f1da315f36200a352e227117d57ac258620ed3665df7c686e`). Page 57 passes exact Fall PDF page 18 comparison. See the [Round 249 review map](batch-02-round249-test-anatomy-slide19-review.csv). Next: output 58 / source order 20.

## Round 248 — Test Anatomy source slide 18, outputs 52–56

Outputs 52–55 are inserted cumulative states 1/5–4/5; retained native `p19` is output 56 / 5/5. The [tracked generator](../repair_batch02_test_anatomy_slide18_native.py) trims the editable body at the five verified Keynote paragraph boundaries, removes empty terminal bullets, and places a 0.80-alpha white wash over the faded anatomy background while preserving the title, code, body, rules, and separate movie poster. Native readback at revision `0J1DPENMxTP74w` confirms the 275-slide order, paragraph counts, editable source elements, and 9 pt notes. The fresh Google PDF is 275 pages, 8,078,009 bytes, SHA256 `17bff04443545aae9f762d994f974617007fb9619d97fca17d355fe945948e2c`; pages 52–56 were inspected against exact Fall PDF page 17 and all five decoded Keynote chunks. All five states pass focused visual review. The [five-row review map](batch-02-round248-test-anatomy-slide18-review.csv) records each state. The 356-row map now has 275 unique contiguous live positions and 81 unmapped outputs. Continue at output 57.
## Round 247 — Test Anatomy source slide 17, outputs 47–51

The decoded Keynote source has five ordered By Paragraph chunks; outputs 47–50 are the first four cumulative states and retained p18 is 5/5 at output 51. The [tracked generator](../repair_batch02_test_anatomy_slide17_native.py) duplicates the live native slide, trims the editable body at exact paragraph boundaries, removes empty inherited bullets, and restores the faded anatomy image/title layering with a 0.80-alpha wash. Native readback at revision `K7t2tXo2KwBuUA` confirms the 271-slide order, all five states, editable source objects, and 9 pt notes. Fresh Google PDF pages 47–51 were compared with exact Fall PDF page 16 and the build sequence; all five cumulative states pass. The full PDF has 271 pages, 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`. Bulk rendering stopped after page 58, after producing all target images. The [review map](batch-02-round247-test-anatomy-slide17-review.csv) records each state. A fresh native order read also corrected the map for output 9 / p4 to page 9; [order reconciliation](batch-02-round247-live-order-reconciliation.csv) records the evidence. Map positions 1–271 are now unique and contiguous; 85 outputs still lack live positions. Next continue at output 52.

## Round 246 — Test Anatomy source slide 16 visual repair

Output 46/page 46 is source slide order 16, a complete static state: the build inventory reports zero build events, zero explicit build markers, and zero transitions. The tracked [native layering generator](../repair_batch02_test_anatomy_static_slide16_visual.py) sent the imported anatomy image to the back, placed a full-slide white wash at 0.80 alpha over it, and restored the editable title, code, and body to the foreground. Native readback at revision `6AR-e78IPZ06Hg` confirms the 267-slide order and 9 pt speaker notes. The fresh Google PDF has 267 pages, 8,036,380 bytes, SHA256 `c19734c64c6c469ef59dec00b6c790d6cd7f2f19354ee263622c64219212b8fc`. The export helper stopped its bulk render after 58 PNGs, but the saved PDF and page 46 PNG are valid; page 46 was compared with exact Fall Test Anatomy PDF page 15 and passed. See [review map](batch-02-round246-test-anatomy-slide16-review.csv). Continue with output 47, the first of five cumulative states for source slide 17.

## Round 245 — outputs 42–45 static-source review and visual repair

The source sequence inventory confirms source orders 12–14 have no build events or transitions, and source order 15 has one complete All-at-Once state. Output 45 already holds that full state. The [tracked generator](../repair_batch02_test_anatomy_static_slides12_15_visual.py) moves each image behind a 0.80-alpha white wash and brings title/content forward while preserving editable titles, code, body, citations, rules, and the final blue callout. Native readback at revision `VzQEExqA9eE5Kg` confirms the 267-slide order and 9 pt notes. Fresh Google PDF pages 42–45 were inspected against exact Fall pages 11–14. The 267-page PDF is 8,036,340 bytes, SHA256 `38fc1f38eb649542f17b3bf56f4f93da9160d9ecaf99938407086523993fddd9`; full-deck helper rendering failed after saving, so focused local `pdftoppm` renders were used. See the [review map](batch-02-round245-test-anatomy-slides12-15-visual-review.csv).

## Round 244 — Test Anatomy source slide 11 cumulative case-anatomy states

Outputs 37–40 are four inserted cumulative states before retained output 41 (5/5), cloned from native `p12` using the freshly enumerated title, image, code, body, and rule IDs. The [tracked generator](../repair_batch02_test_anatomy_slide11_native.py) trims the editable five-paragraph text at verified boundaries, removes each empty terminal bullet with `deleteParagraphBullets`, moves the anatomy image behind a pale wash, and brings editable title/code/body/rule to the front. Native readback confirms outputs 37–41 are ordered, all note runs are 9 pt, and the wash has 0.80 alpha. The fresh 267-page PDF listed above was inspected on pages 37–41 against exact Fall PDF page 10; all five states progress title, setup, run, check, cleanup, and final output 41 matches the source. See the [five-output review map](final-batches/batch-02-round244-test-anatomy-slide11-review.csv). The export helper saved the valid PDF but its full-deck `pdftoppm` phase failed; `pdfinfo` confirmed 267 pages and focused local renders of pages 31–41 succeeded.

## Round 243 — Test Anatomy source slide 10 cumulative definition states

Outputs 31–35 are five inserted states before retained output 36 (6/6), all derived from the editable dictionary shape on native `p11`. The [tracked native generator](../repair_batch02_test_anatomy_slide10_native.py) clones the actual live element IDs, moves clones individually to preserve source order, trims at verified paragraph boundaries, and restores image/title layering with a white wash over the background and editable content in front. Native readback confirms the six cumulative paragraphs, 9 pt note runs, pages 31–36, and source order. The fresh 267-page Google PDF (8,036,227 bytes; SHA256 `5cd455f32faec02da412418fa3be4e4377ffd1fd049daa4e92988857ff058847`) was inspected on pages 31–36 against exact Fall PDF page 9. The retained final state matches the source. See the [six-output review map](final-batches/batch-02-round243-test-anatomy-slide10-review.csv).

## Round 242 — Test Anatomy source slide 7 build expansion

Outputs 22–27 are native cumulative states 1/7–6/7, followed by retained state 7/7 at output 28. They occupy WIP pages 22–28 and were read back in source order; each note is 9 pt. The full Google PDF has 258 pages, 8,000,896 bytes, SHA256 `23a9d17d766ce6f4602158a2ed418cc248cfb43d9ac4adc5fcd1ba24b2063d13`. Focused renders of pages 22–28 were checked; output 28 matches exact Fall PDF page 6. Output 22’s empty trailing bullet was removed, then page 22 was re-exported and checked. The map now has 98 outputs without live positions. The [review map](batch-02-round242-test-anatomy-slide7-review.csv) and [generator](../repair_batch02_test_anatomy_slide7_native.py) record the result.

Historical Round 238 baseline, before Rounds 239–241: the same project-root WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), last natively verified at 250 slides and revision `84kxTfYwAIxq_w`. The source/build map has 356 output rows and 106 missing outputs. Round 232 added outputs 3–6 before the retained final state 5/5 at output 7 and visually reviewed pages 3–7 against Fall PDF page 2. Round 233 added outputs 10–17 by cloning editable diagram state 10/10 and deleting mapped future objects; output 9 (`p4`) and output 18 (`p5`) remain at the ends of that source group. Native readback confirmed 250 slides and element counts then. The fresh Round 233 Google PDF has 250 pages (7,945,372 bytes; SHA256 `a007efc7788bd553da58f4d677480796fe374d6169cf53c56e8bc586e8b4896c`); Round 236 confirmed page 8 is p4 / output 9 despite visual similarity to source slide 3; output 8 remains missing. Output 19 remains missing. Output 298 still needs the exact-revision PDF. No approval is pending.


## Round 241 — Test Anatomy source slide 5 diagram and first build state

The source slide 5 final state was WIP page 20 (`p6`). Its 23 imported connector objects rendered as long malformed lines. The [tracked repair generator](../repair_batch02_test_anatomy_slide5_diagram.py) replaces only those connectors with 140 editable curve segments, six straight segments, and 23 editable arrowheads derived from the exact Fall PDF. The code, title, labels, nodes, legend, target region, and notes remain editable.

Output 19/page 19 (`r235o19`) duplicates the repaired layout and hides only group 388, which contains the future `Error States` legend item; output 20/page 20 (`p6`) is the final 2/2 state. The clone script maps the 53 existing source objects and all 169 Round 241 geometry IDs, avoiding an earlier API 400 caused by mapping a nonexistent `p6_i318`. Native readback confirms the group is absent on output 19, and both slides retain 9 pt note runs. The [review map](batch-02-round241-test-anatomy-slide5-review.csv) records both outputs.

The Round 241 Google PDF contains 252 pages (7,992,474 bytes; SHA256 `70da1a66a0729c87a79d25b45a7dd04c6c09fc7ca227d80fc24f72cc0ee86243`) at revision `kjixf79Il24qEA`. The helper saved the export but the full-deck `pdftoppm` pass failed. `pdfinfo` confirmed 252 pages; local focused rendering of pages 19–20 succeeded. Both pages were visually compared with exact Fall PDF page 5. No permission is pending for Drive. The usage helper needs an elevated platform command approval; STATUS was updated before requesting it.

## Round 239 — Test Anatomy source slide 4 connector repair

The tracked [repair generator](../repair_batch02_test_anatomy_slide4_diagram.py) now handles both curved and straight connectors. On outputs 10–18 it removes the malformed source paths plus the imported long stray object `*_i306`, recreates 20 curves as 140 editable line segments, adds the three exact-source straight connectors as six editable segments, and recreates 23 editable arrowheads. Readback at revision `Ee-2YOZSjGPbDA` confirms all nine target slides, 140 curve segments, six straight segments, 23 arrowheads, and no object 306. Slide count remains 250.

The fresh Google PDF contains 250 pages, is 7,971,638 bytes, and has SHA256 `0243ddb2199f2c03fafebbb39b4d6204b8dd71a602b914e70825e85a09b6c13f`. Output 18/WIP page 17 was inspected against exact Fall Test Anatomy PDF page 4. The Slides helper saved the PDF but its batch rendering failed; focused rendering of pages 16–18 with local `pdftoppm` succeeded. The [Round 239 map](batch-02-round239-test-anatomy-path-repair.csv) records outputs, IDs, states, and evidence.

At the Round 239 checkpoint, WIP page 18/source slide 5 and output 19 were still open. Round 241 resolved both. Round 242 has since inserted and reviewed outputs 22–27 before output 28. Next integrate outputs 31–35 for source slide 10 before the retained final state output 36.


## Round 236 — Output 8 source comparison and WIP access recheck

The Round 233 Google PDF is 250 pages (7,945,372 bytes; SHA256 `a007efc7788bd553da58f4d677480796fe374d6169cf53c56e8bc586e8b4896c`). Page 8 visually resembles exact Fall PDF page 3, but the prior native readback identifies it as `p4`, source slide 4 state 1/10 (output 9). The [Round 236 map](batch-02-round236-slide03-review.csv) records this ambiguity; native identity means output 8 remains absent. Keep output 8 insertion open. The map remains at 106 missing outputs. Those Round 236 direct calls used the malformed saved ID and returned 404; Round 238 corrected the ID and verified metadata plus native Slides readback. No permission approval is pending.

## Round 237 — Local output 8 source candidate rebuilt

The ignored local 356-slide candidate was rerun through the tracked Test Anatomy overlay repair. It removed 80 copied “When to stop testing?” prompt objects and restored 30 pale-background placements. The complete package passes ZIP CRC and retains 356 ordered slides. Output 8 is local candidate position 8 / `ppt/slides/slide3.xml`; its “What is a program?” title is present and the copied prompt is absent. The earlier Round 103 count of 59 prompt objects refers to a prior candidate revision; Round 237 scanned the later R119 candidate. A local package audit also found one 9 pt notes page on every slide (356/356), zero missing notes pages, zero non-9 pt styles, and 100 blank note pages anchored with 9 pt text; the native WIP note audit remains pending. The [Round 237 map](batch-02-round237-output08-local-candidate.csv) records the candidate fingerprint and evidence. The live Google WIP remains at 250 slides with output 8 absent; no native WIP write occurred in Round 237. Round 238 has since verified native readback on the canonical ID; continue repairs in that same WIP using fresh revision guards.

## Round 233 — Test Anatomy diagram build expansion and visual defect

Round 233 inserted outputs 10–17 as eight ordered editable clones of the final Test Anatomy diagram slide. Output 9 is state 1/10 and output 18 is state 10/10. The WIP has 250 slides and 106 of the 356 mapped outputs remain missing. Native readback at revision `84kxTfYwAIxq_w` confirmed positions and 62–69 elements on the clones. The fresh Google PDF has 250 pages, 7,945,372 bytes, SHA256 `a007efc7788bd553da58f4d677480796fe374d6169cf53c56e8bc586e8b4896c`.

At the Round 233/236 checkpoint, inspection found malformed custom paths on output 18 and potentially its preceding cloned states. Round 239 repaired outputs 10–18 in place, including the omitted straight connectors and malformed `*_i306` object; native readback and focused Google-PDF comparison are recorded in the [Round 239 map](batch-02-round239-test-anatomy-path-repair.csv). At that historical checkpoint, outputs 8 and 19 were also absent; Rounds 239 and 241 have since integrated both outputs and repaired source slide 5.

The [Round 233 review map](batch-02-round233-test-anatomy-build-review.csv) records source/build states and export fingerprint. The [Round 234 diagram-path generator](../repair_batch02_test_anatomy_slide4_diagram.py) is prepared for outputs 10–18; the [Round 235 first-state generator](../repair_batch02_test_anatomy_slide5_first_state.py) prepares output 19 after output 8 is inserted and native readback confirms its position. The [build expansion manifest](batch-02-build-expansion.json) defines ordered hidden-object sets. The review map now lists the correct hidden IDs; deckwide note verification is still pending. Batch 2 remains unaccepted.


## Round 231 — live WIP reconciliation and stale prompt cleanup

The active native deck contains 238 slides, while the expanded source/build map and local R119 candidate contain 356 outputs. A monotonic PDF-text alignment maps each current page to a candidate output and identifies 118 required states absent from the live WIP. This is a diagnostic alignment, not acceptance proof; read back each native state while integrating missing slides in source order into the same deck. The [356-row alignment](batch-02-round231-live-wip-alignment.csv) records matched positions and missing output IDs.

Round 231 found 27 copies of “When to stop testing? How much testing is necessary?” on WIP pages 4–38. The exact Fall PDF does not contain that prompt. Revision-guarded native `deleteObject` requests removed the copies in place. The fresh Google PDF has 238 pages, 7,862,536 bytes, SHA256 `b51a381ff51aed07f9074355ff9fe9393535a4d46ed17e54e385103cb12a4d84`. Native readback at revision `UAu5yGStq9Hgpg` confirms the prompt is absent and all 1,017 speaker-note runs across 238 slides are 9 pt. The [27-row repair map](batch-02-round231-stale-prompt-repair-review.csv) records native pages/objects and PDF evidence. The early pages were reinspected in a 120 dpi contact sheet; the complete full-deck source review remains open. Output 298's exact-revision source request also remains open.

## Rounds 222–230 — Input Space Keynote slides 49–57, outputs 313–356 (focused reviews passed)

R222 output 313 / WIP page 195 / Keynote slide 49 / Fall PDF page 44 is one static state. Native `p84` has editable title/body, a 5×3 native table, formula text, two blue lines, two bullets, and 9 pt notes. Its 150 dpi Google render matches exact page 44.

R223 outputs 314–319 / WIP pages 196–201 are six ordered cumulative states for slide 50 / Fall page 45. Native IDs `r159o314`–`r159o318` and `p85` preserve source order; all six states were inspected, and the final state matches the exact source.

R224 output 320 / WIP page 202 / slide 51 / Fall page 46 has an editable 5×4 native comparison table. R225 outputs 321–327 / slide 52 / Fall page 47 and R226 outputs 328–334 / slide 53 / Fall page 48 each contain seven ordered paragraph states. R226 retains the summation formula as editable text. R227 outputs 335–339 / slide 54 / Fall page 49 contains five cumulative text states; all remain editable.

R228 outputs 340–347 / slide 55 / Fall page 50 contains eight ordered diagram states. The strategy boxes, text, and four curved connectors are native/editable. One source-derived transparent image object per state contains only unsupported AppleSymbols marks. All notes are 9 pt; the final composition matches exact page 50.

R229 repaired outputs 348–350 / WIP pages 230–232 / slide 56 / Fall page 51. Reinspection of the active 238-slide WIP found that its imported nested diagram paths rendered malformed, superseding the historical Round 168 visual pass on a 160-slide revision. The tracked [diagram repair generator](../repair_batch02_inputspace_slide56_diagram.py) creates a source-exact lower-region image, removes the corrupted imported diagram objects, and preserves the editable title/body/rule. All three exports were checked; native readback confirms 9 pt notes and four page elements per state. R230 outputs 351–356 / slide 57 / Fall page 52 contains six editable cumulative text states; the final state matches the exact source.

The latest Google PDF has 238 pages, 7,866,836 bytes, SHA256 `ff628d7888eec767cc8c3a0fcdd55af25abfb45bb1a487f1866d29b88d51cdaa`, at revision `U7VtyfQIdGrbyw`. See [R222](batch-02-round222-slide49-review.csv), [R223](batch-02-round223-slide50-review.csv), [R224](batch-02-round224-slide51-review.csv), [R225](batch-02-round225-slide52-review.csv), [R226](batch-02-round226-slide53-review.csv), [R227](batch-02-round227-slide54-review.csv), [R228](batch-02-round228-slide55-review.csv), [R229](batch-02-round229-slide56-review.csv), [R230](batch-02-round230-slide57-review.csv), and the [356-row source/build map](batch-02-expanded-slide-map.csv). All 356 outputs are accounted for. Continue with full 238-page WIP review from page 1; output 298's source-revision discrepancy remains open.

## Round 220 — Input Space slide 47, outputs 304–309 (focused review passed)

Outputs 304–309 are WIP pages 186–191 / source slide 47 / exact Fall PDF page 42. The source sequence has seven chunks but six meaningful cumulative states; chunks 6 and 7 reveal the same complete final paragraph. Native readback confirms `r156o304`–`r156o308` and `p82` in order, editable title/body/rule, and 9 pt notes. All six Google pages were reviewed at 150 dpi; final state matches the exact Fall PDF. See the [six-row review map](batch-02-round220-slide47-review.csv). Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43.

## Round 219 — Input Space slide 43, output 303 (focused review passed)

Output 303 / WIP page 185 / Keynote slide 43 / Fall PDF page 41 is one static All-at-Once state (chunk `1898153`). Native `p81` has eight elements, including editable code/text, a 3×9 table and rotated question card; notes read 9 pt. At 150 dpi, the page matches the exact Fall PDF. See the [review map](batch-02-round219-slide43-review.csv).

## Round 218 — Input Space slides 41–42, outputs 301–302 (focused review passed)

Outputs 301–302 / WIP pages 183–184 are static states for Keynote slides 41–42 / Fall PDF pages 39–40. Editable code, prompt, tables and 9 pt notes were confirmed; both pages were compared at 150 dpi. See the [two-row review map](batch-02-round218-slides41-42-review.csv).

## Round 217 — Input Space slide 40, output 300 (focused review passed)

Output 300 / WIP page 182 / Keynote slide 40 / Fall PDF page 38 retains editable title, prompt, code and 9 pt notes. The fresh Google PDF page matches the exact Fall PDF. See the [review map](batch-02-round217-slide40-review.csv).

## Round 216 — Input Space slide 38, output 299 (focused review passed)

Output 299 / WIP page 181 / Keynote slide 38 / Fall PDF page 37 has no decoded animation builds; it is one static state with seven editable example bullets. It matches the exact Fall PDF at 150 dpi, and notes read 9 pt. See the [review map](batch-02-round216-slide38-review.csv).

## Round 215 — Input Space Keynote slide 37, output 298 (best-available-source review)

Output 298 / WIP page 180 / Keynote slide 37 / Fall PDF page 36 is the single All-at-Once state (chunk `2021847`). Native ID `p76` has six page elements: editable title/body, a native 3×5 table, two triangle pictures, and the source rule. Native notes read 9 pt. The WIP retains four example values and remains readable. The exact Fall PDF page 36 has the table without the examples; page 37 has seven separate examples, so neither page is an exact same-slide reference. Output 298 has a documented source-revision exception; the complete-deck manual export request remains open. The [review map](batch-02-round215-slide37-review.csv) records the compared source pages and native elements.

## Round 214 — Input Space Keynote slide 36, outputs 295–297 (focused review passed)

Outputs 295–297 / WIP pages 177–179 are the three ordered states for Keynote slide 36 / exact Fall PDF page 35. The current Google PDF is 238 pages, 7,451,997 bytes, SHA256 `8267700b7fa876834ea72d9a2f6dc6634dc8ec3d6e8ab87a92ceb3ddcfc1d3e9`, at revision `RgXSo9Y7ZzvrZQ`. Native IDs `p75`, `b2r148s2_slide`, and `b2r148s3_slide` are ordered; all have editable code/text, a 2×5 table, and 9 pt notes. All three rendered pages were reviewed against exact Fall PDF page 35. No slide-specific exception remains. See the [three-row review map](batch-02-round214-slide35-review.csv). Continue at output 298.

## Round 213 — Input Space slide 34, outputs 285–294 (focused review passed)

Outputs 285–294 occupy WIP pages 167–176 and are the ten ordered cumulative states for Keynote slide 34 / exact Fall PDF page 34: seven paragraph reveals followed by one, two, then three editable table rows. The group was already integrated in the native WIP. Readback at revision `RgXSo9Y7ZzvrZQ` confirms IDs `p74`, `b2r147s02slide`–`b2r147s10slide` in order, five page elements in states 1–7 and six in states 8–10, native tables with 1×5, 2×5, and 3×5 dimensions, and 9 pt speaker-note runs.

The current 238-page Google PDF is 7,451,997 bytes, SHA256 `8267700b7fa876834ea72d9a2f6dc6634dc8ec3d6e8ab87a92ceb3ddcfc1d3e9`. Pages 167–176 were rendered at 150 dpi and visually checked against exact Fall PDF page 34. All ten cumulative states, source order, editable content, table progression, title, icons, and line were inspected. The final table and source layout match; no slide-specific exception remains. See the [ten-row review map](batch-02-round213-slide34-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv). Continue with output 295 / WIP page 177 / source slide 35.

## Round 212 — Input Space slide 33, outputs 276–284 (focused review passed)

Outputs 276–284 occupy WIP pages 158–166 and represent the nine ordered cumulative paragraph states from Keynote slide 33 / Fall PDF page 33. The tracked [native repair generator](../repair_batch02_inputspace_slide33_native.py) restores bold “Step 1,” source list indents, line spacing, and the final sentence width in place. The fresh Google PDF at revision `RgXSo9Y7ZzvrZQ` has 238 pages, 7,451,997 bytes, SHA256 `8267700b7fa876834ea72d9a2f6dc6634dc8ec3d6e8ab87a92ceb3ddcfc1d3e9`. All nine pages were rendered at 150 dpi and checked against exact Fall PDF page 33. Native readback confirms ordered IDs `p73`, `r146slide2`–`r146slide9`, editable text and icons, and 9 pt notes. No slide-specific exception remains. See the [nine-row review map](batch-02-round212-slide33-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv). This was next at the Round 212 checkpoint; Round 213 has now reviewed outputs 285–294. Continue at output 295 / WIP page 177 / source slide 35.

## Round 209 — Input Space slide 32, output 275 (focused review passed)

Output 275 is WIP page 157 / native slide `p72`, representing the one complete static source state for Keynote slide 32 / exact Fall PDF page 32. The tracked [native repair generator](../repair_batch02_inputspace_slide32_native.py) restores Source Sans Pro 67 pt title / 36 pt body and editable Source Code Pro 21 pt syntax-colored code. Google readback accepted `Menlo`, but the Google PDF substituted Times New Roman and compressed the code; Source Code Pro is already verified on other project slides and embeds in the PDF. Check the exported font list in addition to native family readback.

The original code object remains editable; only its too-large outline is hidden. A separate editable dashed rectangle uses the source-derived frame bounds. Compare every frame edge, not just the text baselines: a first position-only pass left the bottom 53 px too low and the right edge 27 px too far out. The final frame is within 4 px of the source on all edges. The source Nintendo image remains one native picture, not a full-slide fallback. Native readback confirms eight page elements and 9 pt note runs.

The final 238-page Google PDF is 7,451,870 bytes, SHA256 `12c8c5cb656be8d16e3899ab3c425097d945aca42a3441f4f6cc5c18864d3b5c`, at native revision `pn2_2cLrzsH4dA`. WIP page 157 was rendered at 150 dpi and compared with exact Fall PDF page 32, SHA256 `e910f209459127af4b79c1fe4378af48b9d8fa0e917c60c6`. The [one-row review map](batch-02-round209-slide32-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) retain build IDs, page, native objects, note size, and evidence. No slide-specific exception remains. This was the next group at the Round 209 checkpoint; Round 212 has since reviewed outputs 276–284. This was next at the Round 212 checkpoint; Round 213 has now reviewed outputs 285–294. Continue at output 295 / WIP page 177 / source slide 35.

## Round 204 — Input Space slide 31, outputs 268–274 (focused review passed)

The same project-root WIP now has 238 ordered slides at revision `cv8OCIXYgVcfkg`. Outputs 268–274 are the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 31 / Fall PDF page 31, at WIP pages 150–156. Existing slides `r140s1`–`r140s7` were repaired in place. Native readback confirms editable title/body/rule objects, zero images, and 9 pt notes.

The tracked [native repair generator](../repair_batch02_inputspace_slide31_native.py) restores the source title and blue rule geometry, Source Sans Pro 36 pt body typography, emphasis runs, nested list indents, and paragraph spacing. The final nested line wrapped “and” early; a native `indentEnd` value of -85 pt expanded that paragraph’s available line width without resizing its font or glyphs. The fresh full Google PDF has 238 pages, 7,451,218 bytes, SHA256 `9f24a98e25df43519d65cd99ccfd45f006537ded9154f246f3200f82cfc5f2b5`. The whole-deck renderer stopped after page 26, but the complete PDF was saved; pages 150–156 were rendered directly at 150 dpi and reviewed against exact Fall page 31 (source SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The [seven-row review map](batch-02-round204-slide31-review.csv) records every state and source chunk. No slide-specific exception remains. Batch 2 stays unaccepted; continue at output 275 / WIP page 157 / source slide 32.

## Round 203 — Input Space slide 30, outputs 261–267 (focused review passed)

The same project-root native WIP now has 238 slides at revision `h5sD44oCvD4S7Q`. Outputs 261–267 are the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 30 / Fall PDF page 30, at WIP pages 143–149. Existing slides `r137s1`–`r137s7` were repaired in place; no duplicate final-batch deck or image fallback was created.

The tracked [native repair generator](../repair_batch02_inputspace_slide30_native.py) restores the editable 67 pt Arial centered title, the missing blue underline as a native rectangle, and editable 36 pt Arial body text. It restores the source bold and blue runs, widens the text frame to keep “knowledge” on one line, and aligns first-line and text indents separately. Set paragraph `spacingMode` to `NEVER_COLLAPSE` before relying on `spaceAbove`; Google collapsed those values under `COLLAPSE_LISTS`. The final WIP’s 150 dpi page projections closely match the exact source, with paragraph rows within a few pixels. Native readback confirms three editable objects per state (title, body/list, rule), cumulative text in source order, zero image objects, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,220 bytes, SHA256 `186d5ad1336d19645eb89edd6b2fb11b3fc38ebfc1317d713be4585f579851f5`. It was exported through the connected no-curl helper. The helper saved the complete valid PDF but its whole-deck `pdftoppm` run failed after page 35; pages 143–149 were rendered directly at 150 dpi and all seven were inspected against the exact Fall PDF page 30 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The [seven-row review map](batch-02-round203-slide30-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) preserve source chunk IDs, build state, native readback, PDF evidence, and repair route. No slide-specific exception remains. Batch 2 is unaccepted; continue at output 268 / WIP page 150 / source slide 31.

## Round 195 — Input Space slide 29, output 260 (focused review passed)

The existing native slide `p69` is output 260 / WIP page 142. It represents the one-chunk All-at-Once source build, so it remains one static output. The fresh 238-page Google PDF at revision `yhYuS-FtsR_2dQ` was rendered at 150 dpi and compared with exact Fall PDF page 29 (SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The title, body text and wraps, blue emphasis, underlined labels, 4×5 editable table, cell values, borders, and overall layout match. Native readback confirms four editable top-level objects, zero images, and 9 pt notes. No repair was needed.

The [Round 195 map](final-batches/batch-02-round195-slide29-review.csv) records source chunk `2250874`, the final build state, native readback, and PDF evidence. Batch 2 remains unaccepted. Continue at output 261 / WIP page 143 / source slide 30, which expands into seven ordered paragraph states. See the [356-row source/build map](batch-02-expanded-slide-map.csv).

## Round 194 — Input Space slide 28, outputs 256–259 (focused review passed)

The tracked [native generator](../repair_batch02_inputspace_slide28_native.py) duplicated the live final slide `p68` with unique slide and element IDs, ordered the clones before the retained final state, then removed the editable table from the first three and trimmed future body paragraphs. Outputs 256–258 show paragraph 1, paragraphs 1–2, and paragraphs 1–3; output 259 retains the populated 3×4 table. Native readback confirms 238 slides at revision `yhYuS-FtsR_2dQ`, pages 138–141 in source order, no image fallbacks, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,137 bytes, SHA256 `df2221bb5888d3c416bc53ec3da3ece7d7fab0d1a18f433325bc4d8a8795a32d`. Pages 138–141 were rendered at 150 dpi; all four were reviewed against exact Fall PDF page 28 and the four-state source/build map. Progressive paragraph visibility, emphasis, final table contents, and geometry pass. The R133 pilot provided the prior state map; its exact-revision PDF remains a reference if a later visual question arises. No image fallback was needed.

One ordering detail is now reproducible: chained `duplicateObject` requests preserve clone order, but the final clone must be moved before the retained source slide. After reading the resulting outline, moving clone `r194o258` to insertion index 139 produces `r194o256`, `r194o257`, `r194o258`, then `p68`. Verify the live outline after every structural write. Batch 2 remains unaccepted; continue at output 260 / WIP page 142 / source slide 29. See the [four-row review map](final-batches/batch-02-round194-slide28-review.csv) and [native request generator](../repair_batch02_inputspace_slide28_native.py).

## Round 193 — Input Space slide 27, output 255 (focused review passed)

The exact source sequence audit found that source slide 27 / Fall PDF page 27 was missing between source slide 26 and slide 28. The live 234-slide WIP had source slide 28 at page 137. Round 193 duplicated the repaired page 136 in place as `r193o255`, removed the 11 editable line segments and one editable triangle representing source26's clip57 lower-left connector, and retained the rest of the native diagram. The same project-root WIP now has 235 ordered slides at revision `onMexxUwqeFVtA`; output 255 is WIP page 137 and slide28 begins at page 138.

Native readback confirms 215 page elements, including 183 editable lines and 18 editable triangles, zero images, and a blank notes body with its ordinary-space run at 9 pt. The fresh full Google PDF has 235 pages, 7,445,927 bytes, SHA256 `e9fe586f81e0a49226ab8cb00668be380afa9c997d04542f8c42f5bd55ef8311`. Output 255 passed focused review at 150 dpi against exact Fall PDF page 27. The next group is outputs 256–259 / WIP pages 138–141: four ordered states for source slide 28. See the [Round 193 map](final-batches/batch-02-round193-slide27-review.csv) and [native request generator](../repair_batch02_inputspace_slide27_native.py). Batch 2 remains unaccepted; full-deck review, map/order reconciliation, all-slide 9 pt note audit, exceptions, and acceptance remain open.

## Round 192 — Input Space slide 26, output 254 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide26_native.py) reads the exact Fall PDF page 26 vector SVG and repairs the existing `p67` in place. Google had imported 18 custom connector curves with malformed bounds and omitted one of the 19 source paths. The repair removes only those broken custom paths and recreates the 19 curves from PDF Béziers as 191 editable 2 pt straight-line segments, then adds all 19 source arrowheads as editable triangles. It widens and recenters the three `b1`–`b3` boxes to 72 pt so their subscript digits do not wrap, and applies the source-matched -13 degree transform to the callout text while keeping `not` bold. The R131 body width and dark-gray editable “one” remain. No slide was flattened; slide count/order remain 234, and the note reads at 9 pt. The source PDF checksum is `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.

The fresh full Google PDF has 234 pages, 7,432,466 bytes, SHA256 `e96771302e0092774839ac85baca7ddc5fadf795f4152198327414d363071084`. WIP page 136 was rendered at 120 dpi and compared with exact Fall PDF page 26. The callout, text wraps, labels, connector paths, arrow directions, input partitions, and diagram regions pass focused review; there is no image fallback. The source white-outline effects on “Black Box / SUT” and “one” remain documented readable editable approximations. See the [Round 192 review map](final-batches/batch-02-round192-slide26-review.csv) and the [356-row map](batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 255 / WIP page 137 / Fall page 27 / Input Space slide 27.


## Round 191 — Input Space slide 25, output 253 (focused review passed)

The tracked [native repair generator](../repair_batch02_inputspace_slide25_native.py) integrates the R130 pilot repairs into existing slide `p66`, recreates the missing `b4` text box, and adds 19 measured connector arrowheads as native triangle shapes. Their vertices were measured from a PDF-to-SVG vector rendering; preserve the connector direction when identifying triangle tips. Native readback confirms position 135 in the 234-slide deck, 37 top-level page elements, zero image elements, all four 28 pt bold subscript labels in 72 pt boxes, Source Sans Pro title/body/callout, and a 9 pt speaker note.

The fresh Google PDF has 234 pages, 7,428,335 bytes, SHA256 `c733f987d6fada7a86093fe8a8926ebc70f708605b69da450995df56b65c9d61`. WIP page 135 was inspected at 150 dpi against exact Fall PDF page 25 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The R130 pilot and full-WIP page now agree on editable geometry, callout rotation, four labels, and diagram arrowheads. The source white-outline effects on “Black Box / SUT” and “one” remain documented editable-text approximations; there is no image fallback. See the [Round 191 review map](batch-02-round191-slide25-review.csv). Continue at output 254 / WIP page 136 / Fall page 26.

## Round 190 — Input Space slide 24, outputs 251–252 (focused review passed)

The tracked [native request generator](../repair_batch02_inputspace_slide24_native.py) repaired existing slides `p64` and `p65` in the same root WIP without changing count or order. Native readback confirms 234 ordered slides at revision `WGLDQIp84JVf_A`; `p64` and `p65` remain WIP pages 133–134. The first state is the popped blue callout with its premature question text removed. The second adds editable question text, restored to Source Sans Pro 32 pt and rotated -13 degrees to follow the source callout. Title/body styling is Source Sans Pro 59 pt and 36/34/34 pt; editable bold/color ranges and 16.2 pt bullet glyphs are preserved. Both slides retain editable diagrams/callouts, contain no image fallback, and native speaker-note readback confirms 9 pt.

The fresh Google PDF has 234 pages, 7,427,586 bytes, SHA256 `d906e9d8c15244c096e89835279b2fbdc92ffad926c83b3a883577680e6ffaf5`. WIP pages 133–134 were rendered at 150 dpi. Page 133 was checked against the first state in the R129 native pilot because the available exact Fall PDF shows only the final state; page 134 was compared with exact Fall PDF page 24 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the R129 pilot final state. Title/body layout, paragraph wraps, emphasis, callout state/order, question angle/line breaks, and diagram remain close to the source. The callout's intentional overlap of underlying content is preserved. See the [two-row review map](batch-02-round190-slide24-review.csv), [356-row source/build map](batch-02-expanded-slide-map.csv), and [R129 pilot evidence](#round-129--input-space-slide-24). Batch 2 remains unaccepted; continue at output 253 / WIP page 135 / Fall page 25.

## Round 189 — Input Space slide 23, output 250 (focused review passed)

The tracked [native generator](../repair_batch02_inputspace_slide23_native.py) repaired existing source slide `p63` in place at WIP page 132; the WIP order and count remain unchanged. Native readback confirms the Source Sans Pro 59 pt title, 36/34/34 pt body paragraphs, source emphasis, four 28 pt bold subscript labels in 72 pt boxes, three editable bullet masks/ellipses, 23 total native page elements, and 9 pt notes. The source outline effect around white “one” is unavailable in the Google import; that editable word is black for visibility and the difference is logged.

The fresh PDF has 234 pages, 7,427,624 bytes, SHA256 `19d460819d2a7e12eaf1044ab79ad20005c172794289ea49664a82fd3dd4ff3f`; the deck revision is `qTa1EgPyyeCdHw`. Page 132 passed focused 150 dpi comparison against exact Fall PDF page 23 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). See the [one-row review map](batch-02-round189-slide23-review.csv) and updated [source/build map](batch-02-expanded-slide-map.csv). Continue at output 251 / WIP page 133 / Fall page 24; 106 outputs remain. Batch 2 full-deck review and acceptance remain open.

## Round 188 — Input Space slide 22, outputs 240–249 (focused review passed)

The tracked [native generator](../repair_batch02_inputspace_slide22_native.py) added nine cumulative clones `r188o240`–`r188o248` and retained `p62` as state 10. Outputs 240–249 occupy WIP pages 122–131. Native readback confirmed the 10–17 page-element progression, source title/body text and typography, diagram objects, cumulative paragraphs and line/label sequence, and 9 pt speaker notes. The decoded order is first body paragraph, second body paragraph, three purple partition lines interleaved with labels `b1`–`b4`, then the final body paragraph. The imported white “one” was repaired to black for visibility.

The fresh Google export has 234 pages, 7,427,082 bytes, SHA256 `aa7fa4f198b5ba19f85c18550ed6ee1c32b6260b0fbe1c2ff6b40dc04024b10d`; its native revision is `bfZgjlTO2jeaEA`. Pages 122–131 were inspected at 150 dpi against exact Fall PDF page 22 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). State sequence, text layout, source colors, line progression, label order, and final composition pass. See the [10-row review map](batch-02-round188-slide22-review.csv) and [updated source/build map](batch-02-expanded-slide-map.csv). Continue at output 250 / WIP page 132 / Fall page 23; 107 outputs remain after output 249. Batch 2 full-deck review and acceptance remain open.

## Round 187 — Input Space slide 21, outputs 233–239 (focused review passed)

The tracked [native request generator](../repair_batch02_inputspace_slide21_native.py) created six ordered copies of `p61`, retained `p61` as state 7, and repaired title/body styling, emphasis, paragraph indents, and 9 pt notes. Native readback confirms all seven states at positions 115–121 with 2/4/6/8/10/12/14 R187 marker overlay objects and every note at 9 pt. The native outline confirms cumulative text and output order; no images are used.

R186's first editable bullet overlay set was visibly misplaced: the coordinate generator assumed a 720 pt wide page, while the live WIP reports 1024×768 pt. R187 deleted the misplaced shapes and recreated white masks and editable ellipse markers with the measured 2134×1600 px render-to-1024 pt conversion. The corrected Google PDF was inspected across all seven states against exact Fall page 21. The body/list content, bold/color emphasis, bullet size and placement, and line wraps pass focused review. Record the live slide `pageSize` before converting pixel measurements to points; never infer a default page width.

The fresh Google export has 225 pages, 7,339,379 bytes, SHA256 `303037227ee0414eab5b9c3b4dfd6e38f541725b5843e8b7fcb64f0a546292d3`; the native revision is `fL0XZK2_427q7A`. The [seven-row review map](batch-02-round187-slide21-review.csv) and updated [356-row source/build map](batch-02-expanded-slide-map.csv) preserve source/build and page mappings. Batch 2 remains unaccepted; continue at output 240.


## Round 185 — Input Space slide 20, output 232 (focused review passed)

The tracked [native request generator](../repair_batch02_inputspace_slide20_native.py) repaired existing slide `p60` at WIP page 114; no structural change was needed. Native Source Sans Pro restored source typography, including bold emphasis on `predicate` and `One solution`. Four label boxes were widened around their centers. The imported custom tree paths lost arrowheads, and Google’s `CURVED` preset changed the shallow right branch into a horizontal line. Six source branches are now editable straight lines. The final source Bézier was sampled at 24 points into editable native line segments; only the first segment carries the original arrowhead. The former preset curve was deleted, while all seven imported custom path outlines were set `NOT_RENDERED` instead of deleted. Native readback confirms 55 page elements, 24 curve segments, 2 pt line weights, original source branch locations, and 9 pt notes.

The first attempted combined update was atomically rejected because six already-created straight-line IDs were reused. A fresh slide read confirmed no partial write and the same revision; the corrected update targeted only the curved branch. If Google rejects an object-ID collision, reread the live page and revise the request set rather than retrying the same batch.

The fresh Google PDF has 219 pages, 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`. WIP page 114 was rendered at 150 dpi and compared with exact Fall PDF page 20 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text, formulas, label wraps, diagram arrows, and the sampled curve match the source. The [one-row review map](batch-02-round185-slide20-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) record the mapping, readback, repairs, and evidence. No slide-specific exception remains; Batch 2 remains unaccepted.



## Round 184 — Input Space slide 19, outputs 226–231 (focused review passed)

The tracked [native repair generator](../repair_batch02_inputspace_slide19_native.py) duplicated `p59` five times and retained it as the final state. Outputs 226–231 occupy pages 108–113 as `r184o226`–`r184o230` and `p59`, at revision `hvyZ-ixAgCRxNg` in the same 219-slide WIP. The [six-row review map](batch-02-round184-slide19-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) record each source chunk, output, native ID, build state, repair, readback, and review evidence.

The six states preserve the full editable 3×4 table with all 12 values, editable text/formula and mixed font runs, and 9 pt notes. Native edits restored the purple bold `predicate` run and source table rules. The exact Fall PDF page 19 vector paths show a 6 pt blue frame, 3 pt header-bottom and first-column divider, 2 pt remaining inner verticals, and 1 pt body-row separator. An `updateTableBorderProperties` request with `RIGHT` over a multi-column range changed only the range's outside edge; use one-column ranges for each intended internal boundary. The final native readback confirms all expected 6/3/2/1 pt edges on every state.

When trimming later paragraphs, the first request ended at 273 and Google rejected it because the editable text length is 272; the failed batch was atomic. End at 272 to preserve the final paragraph terminator. Trimming inherited an empty terminal bullet on partial states, so `deleteParagraphBullets` was applied to each blank terminal paragraph. All six slide readbacks now show no empty bullets.

The fresh Google PDF has 219 pages, 7,324,246 bytes, SHA256 `03b70bb368dc5eda7530a97f9dbb4407451ac4916cc93278cdd61ccace27fdc2`. The export helper stopped whole-deck rasterization at page 47, but the complete PDF is valid; pages 108–113 were rendered directly at 150 dpi and visually reviewed. The six states follow decoded Keynote order, and output 231/page113 matches exact Fall PDF page 19 (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). No slide-specific exception remains. Full-deck review is still pending.

## Round 183 — Input Space slide 18, output 225 (focused review passed)

The tracked [native repair generator](../repair_batch02_inputspace_slide18_native.py) applied 72 revision-guarded style/layout requests to existing slide `p58` in the same full-WIP deck. This is one complete static All-at-Once state; no duplicate slide or order change was needed. Native readback confirms `p58` remains at WIP page 107, immediately before `p59` / page 108, in the 214-slide deck at revision `jbJBIpCEWQEBuQ`.

The editable 4×5 table contains all 20 source values. All cells use Source Sans Pro, centered paragraphs, and MIDDLE vertical alignment; heading and row-label emphasis is preserved. Title/body use Source Sans Pro; the slanted banner is Source Sans Pro 30 pt bold white with centered/middle content and source-matched transform; code remains Source Code Pro 25 pt. The existing native portrait `p58_source_portrait` already matched the exact source crop, so the repair preserved it and sent no image replacement requests. Speaker-note text and newline runs read back at 9 pt. Native readback finds 10 page elements, including editable text/table and one native portrait image.

The fresh Google PDF has 214 pages, 7,313,211 bytes, SHA256 `02cc75a406f3760e07e66fdadf2589e74a09e963f0a8f14d31300a1c59c23926`. Page 107 was rendered at 150 dpi and compared with exact Fall PDF page 18 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Line breaks, emphasis, code bubble, slanted banner, table geometry/content, and portrait match; no slide-specific exception remains. Focused review passes; Batch 2 remains unaccepted. See the [one-row review map](batch-02-round183-slide18-review.csv) and [356-row map](batch-02-expanded-slide-map.csv).

## Round 180 — Input Space slide 15, outputs 210–211 (focused review passed)

Round 180 duplicated source slide `p55`, placed clone `r179o210` immediately before retained `p55`, and removed the second red diagonal from the clone. Native order is output 210 at WIP page 92, then output 211 at page 93. The WIP revision is `9LYIMh9mkhQ_LA` with 203 slides. The [tracked generator](../repair_batch02_round179_slide15_builds.py) records duplication, reorder, first-state cleanup, image crop repair, and source-photo recreation.

The fresh 203-page Google PDF is 7,286,508 bytes, SHA256 `841c1fde524ffa5e0a2e6d5a80aa7475008ef6db10d926c05ec7b5c789cb9ca1`. Outputs 210–211 and exact Fall PDF page 15 were rendered at 150 dpi. The two states are in decoded Keynote order and the completed state matches the source. The import repair sets editable example/member labels to 22 pt, widens the first table column while retaining native cells, and widens/repositions the null box. Both photo objects use the source-matched crop. On output 211, `replaceImage` produced a too-small image despite matching transforms; deleting and recreating only that image with explicit size/position, then sending it behind other objects, fixed the render. The table, text, diagram, and labels remain editable; the photo is one native image object. The two speaker notes had already been read back at 9 pt and were not edited. The [two-row review map](batch-02-round180-slide15-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) record the native IDs and evidence. Focused review passes; full-deck review, note audit, exceptions, and Batch 2 acceptance remain open. Continue at output 212 / WIP page 94 / Fall page 16 / Keynote slide 16.

## Historical integration queue — after Round 185 (superseded by the current checkpoint and PLAN.md)

1. **Output 240 / Input Space slide 22:** continue in source order on the same WIP, verify the source/build disposition, repair from exact source evidence, and verify native order/editability/9 pt notes and focused Google-PDF pages.
2. Continue through output 356. There are 117 planned output rows after output 239. Resolve output 298's four editable examples against the exact-revision PDF when source order reaches it.
3. Finish complete page review, source/build map and slide-order reconciliation, note audit, exception log, and acceptance before starting Batch 3.

The Round 185 queue above is historical. Use the Round 257 checkpoint at the top of this diagnostic and `out/PLAN.md` for live status and the next action.

## Round 182 — Input Space slide 17, outputs 217–224 (focused review passed)

The tracked [native request generator](../repair_batch02_round182_slide17_native.py) duplicated source slide `p57` seven times and retained `p57` as state 8. Outputs 217–224 map to native IDs `r182o217`–`r182o223` and `p57`, at WIP positions 99–106. State 1 retains the static panel and portrait; state 2 adds the code signature; states 3–7 reveal table columns 1–5; state 8 adds the Key Idea text. The Keynote build crosswalk lists only portrait, code, table, and text as animated targets; the pale-blue panel is static and remains throughout. It overlaps body text in intermediate states, matching source object layering, so this source limitation was recorded and preserved. Native readback confirms element counts 6, 8, 9, 9, 9, 9, 9, 10; table columns 0, 0, 1, 2, 3, 4, 5, 5; and 9 pt speaker notes on all eight states. Text, table, and picture objects remain native/editable. The final Key Idea text is Source Sans Pro 36 pt with emphasis preserved.

The fresh Google PDF has 214 pages, 7,313,279 bytes, SHA256 `e9eacb3573628556a998a3d126add3ead348ea4ef515c8be8ae7d4ae533cfe04`. WIP pages 99–106 were inspected at 150 dpi; state 8 matches exact Fall PDF page 17 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The [eight-row review map](batch-02-round182-slide17-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv) record every output. Batch 2 remains unaccepted.

## Historical Round 181 — Input Space slide 16, outputs 212–216 (focused review passed)

The tracked [native request generator](../repair_batch02_round181_slide16_native.py) duplicated live slide `p56` into four clones and moved the original to the fifth/final state. Outputs 212–215 reveal the four editable paragraphs cumulatively; output 216 adds the Key Idea callout. Both editable callout objects were removed from states 1–4. Source Sans Pro 36 pt was restored on the final callout while preserving bold and color runs.

The same project-root WIP has 207 ordered slides at revision `kRk3MWmi36SvVQ`. Outputs 212–216 occupy WIP pages 94–98 as `r181o212`–`r181o215` and `p56`. Native readback confirms expected element counts, callout visibility, and 9 pt notes. The fresh Google PDF has 207 pages, 7,295,821 bytes, SHA256 `6ad75b1c52854c67d0f3057149ead9d660661bd987ef612cd0cb6a5a70232711`. Pages 94–98 passed 150 dpi review against exact Fall PDF page 16. The [five-row review map](batch-02-round181-slide16-review.csv) and 356-row source/build map preserve mappings and evidence. Batch 2 remains unaccepted. This was the active pointer at Round 181; Rounds 182–184 have since passed focused review. The current pointer is output 232 / WIP page 114 / Fall page 20 / Keynote slide 20.

## Historical Round 179 — Input Space slide 14, output 209

Round 179 applied the tracked Round 116 repair to the existing full WIP. Output 209 is WIP page 91 / native slide `p54`, a single static state from Input Space source slide 14. The 18 revision-guarded native requests used pre-write revision `XqIo36AWp4tutw`; readback confirms revision `pM0riyLU2eCeGg`, 202 ordered slides, and 21 native page elements.

The repair widens the first column of the editable 3×5 table by 30 pt, taking 7.5 pt from each remaining column; sets six example/value labels and six membership labels to 22 pt; and widens/repositions the `null` box. Native readback confirms all targeted text sizes and the 9 pt speaker note. Page 91 was inspected at 150 dpi against exact Fall PDF page 14 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The table header and example labels now fit on single lines. The source photo and partition sketch remain editable. The Round 179 Google PDF has 202 pages, 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`. Focused review passes; Batch 2 remains unaccepted. See the [R179 review map](batch-02-round179-slide14-review.csv), [source/build map](batch-02-expanded-slide-map.csv), and [repair generator](../repair_batch02_inputspace_slide14_table_examples.py). That was the next pointer at Round 179; Round 180 has since passed focused review. Continue at output 212 / WIP page 94 / Fall page 16 / Keynote slide 16.

## Round 178 — Input Space slide 13, outputs 203–208

Round 178 duplicated live source slide `p53` five times and kept `p53` as the sixth/final state. The states reveal one through five table columns, then the final `∈b4` membership label. The Round 115 native repair widened the first editable table column, reduced example text to 22 pt, and widened the null value box. Native readback confirms 202 ordered WIP slides, outputs 203–208 at positions 85–90, 9 pt notes on all six, and the final label only on the last state. Exact Fall PDF page 13 and all six output pages were inspected at 150 dpi. See the [R178 review map](batch-02-round178-slide13-review.csv), [356-row map](batch-02-expanded-slide-map.csv), and [native generator](../repair_batch02_round178_slide13_native.py).



## Round 177 — Input Space slide 12, outputs 198–202

Round 177 duplicated native source slide `p52` four times to create five ordered static states. Outputs 198–202 reveal Test Set 1, OR 1, Test Set 2, OR 2, then Test Set 3. The full-WIP repair retains native/editable text, table, groups, divider lines, and examples. The live repair restores Source Sans Pro 34 pt body text, bold “Step 2:”, and the exact source line break with a 24 pt nested-paragraph right indent. All five notes read back at 9 pt. The fresh PDF was inspected at 150 dpi against the exact Fall page 12. See the [R177 review map](batch-02-round177-slide12-review.csv), [356-row map](batch-02-expanded-slide-map.csv), and [tracked native generator](../repair_batch02_round177_slide12_native.py).



## Round 176 — Input Space slide 11, outputs 180–197

Round 176 duplicated the existing native `p51` into seventeen ordered static
states and retained it as the eighteenth/final state. The [18-row review map](batch-02-round176-slide11-review.csv), [356-row source/build map](batch-02-expanded-slide-map.csv), and tracked [native request generator](../repair_batch02_round176_slide11_native.py) preserve source chunks, state sequence, WIP positions, editability, verification, and the minor bullet-glyph difference.

Outputs 180–184 show the function callout and reveal table columns 1–4. Output
185 adds the partition sketch. Outputs 186–196 reveal the twelve mapped
example text objects in Keynote chunk order; output 197 is the complete
original source state. Native presentation readback at revision
`YnP7LB4fUxeo2g` confirms 193 ordered slides and outputs 180–197 at positions
62–79, followed by source slide `p52`. Readback of output 180 and final output
197 confirms 9 pt speaker-note text. The table, sketch, labels, title/body,
callout, and portrait remain editable; no image fallback was added.

The fresh full Google PDF has 193 pages, 7,357,088 bytes, SHA256
`d1bdcfec5a6ad78bb08717cf55fc88a5cba1c4c10089816eee7f8321c0cceecd`.
Pages 62–79 were rendered at 150 dpi and inspected across three contact sheets
against exact Fall PDF page 11 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
the decoded Keynote build order. The progressive state content and layout
match; Google renders the editable bullet glyphs somewhat smaller than the
source. This minor import difference is recorded. Focused review passes;
The Round 177 next pointer was superseded by Round 178. Continue at output 209 / WIP page 91 /
Fall PDF page 12 / Keynote slide 12. Output 298's four examples absent from
the available PDF, full-deck review, final map/order validation, and acceptance
remain open.

## Round 175 — Input Space slide 10, output 179

Output 179 is the single static final state of Input Space Keynote slide 10 /
exact Fall PDF page 10, WIP page 61 / native slide p50. The [review row]
(batch-02-round175-slide10-review.csv), [356-row map]
(batch-02-expanded-slide-map.csv), and tracked [native repair generator]
(../repair_batch02_round175_slide10_wrap.py) preserve the source/build mapping
and verification.

Round 113's Source Sans Pro 32 pt Key Idea style repair is now integrated.
Round 175 replaced the space before “you can” with an editable paragraph break,
matching the exact Fall line breaks while preserving the source geometry,
mixed emphasis, editable objects, and 9 pt notes. The fresh 176-page Google
export was rendered at 36 dpi; output 179 was rendered at 150 dpi and compared
with exact Fall page 10 and the Round 113 pilot. The Key Idea line breaks
match. The 36 pt Arial body text remains fully visible/editable but its line
wrapping differs from the source font; this is recorded. The focused review
passes, and Batch 2 remains unaccepted.

Output 298 / Fall page 36 still contains four editable examples
absent from the available PDF. The complete exact-revision Input Space PDF
remains requested as a last resort. Full-deck review, map/order validation,
remaining exceptions, and Batch 2 acceptance remain open. Continue at output
180 / WIP page 62 / Fall PDF page 11 / Keynote slide 11.

## Round 174 — Input Space page 9, outputs 170–178

Round 174 integrated all nine ordered, animation-free states for `04-408st-input-space-partitioning.key`, Keynote slide 9 / Fall PDF page 9, into the same full WIP. The [nine-row review map](batch-02-round174-slide09-review.csv), [356-row expanded map](batch-02-expanded-slide-map.csv), and tracked [native request generator](../repair_batch02_round174_slide09_native.py) record the build mapping, state edits, and review evidence. Source chunks in playback order are `1645923`, `1645924`, `1645925`, `1335387`, `1335395`, `1374071`, `1374921`, `1645926`, and `1645927`.

At the Round 174 checkpoint, the WIP had 176 ordered slides at revision `NWh5i7q4plPKTQ`; this historical revision was superseded by Round 175. Outputs 170–178 occupy WIP positions 52–60 as `r174o170`–`r174o177` followed by retained final source slide `p49`. The states reveal the intro, Steps 0–1, Partition callout and arrow, Blocks callout and arrow, then Steps 2–3. Editable text and callouts are preserved; both arrows are native editable line objects. Empty trailing paragraph bullets on partial states were removed after the first export showed the stray glyph. Native readback confirms the nine-slide order, correct visible paragraph/callout/arrow sequence, and 9 pt speaker notes. A deck-wide readback found no nonempty note run outside 9 pt across all 176 slides.

The final Google PDF has 176 pages, 7,269,165 bytes, SHA256 `16363e78397d6640eb2193c48e4a22e3d331044c933a985af7d4d8dcb33a77c7`. The exact Fall PDF is page 9 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf` (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Outputs 52–60 were rendered from that export at 150 dpi and inspected against the source composition and the nine-state Round 112 pilot. The state order, text, callout geometry, and arrow endpoints match. Google renders the editable arrows as straight solid lines while the source uses a textured hand-drawn stroke; that visible style approximation is recorded and the arrows remain editable. This focused review passes; Batch 2 remains unaccepted pending the rest of its review and final gate. All PDF/render artifacts remain under ignored `out/.build/batch-02/round174-final/`.

The first 72 dpi helper rendering exceeded its local process wait after saving a valid PDF and producing the pages. A fresh helper run at 36 dpi completed the full 176-page render; the nine changed pages were then rendered at 150 dpi for inspection. A direct connector fetch returned extracted slide text rather than PDF bytes; use the documented export/render helper and bounded `include_base64: true` wrapper for the local PDF handoff.

This Round 175 next pointer was superseded by Rounds 176–180 above. Rounds 183–184 have since passed focused review; the current pointer is output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Output 298 / Fall page 36 still has four editable examples absent from the available PDF; its complete exact-revision source PDF remains requested. There are 145 planned output rows after output 211. Full-deck review, map/order validation, remaining exceptions, and Batch 2 acceptance remain open.

## Round 173 — Input Space page 8, outputs 167–169

Outputs 167–169 map to Fall PDF page 8 / Input Space Keynote slide 8, with ordered chunks 1771244, 1778898, and 1778936. The [three-row review map](batch-02-round173-slide08-review.csv), [356-row expanded map](batch-02-expanded-slide-map.csv), and tracked [native repair generator](../repair_batch02_round173_slide08_native.py) record mapping and edits.

The same root WIP has 168 slides at revision `NWL9R6jlEwYpRA`; outputs 167–169 occupy positions 49–51 as `r173o167`, `r173o168`, and retained `p48`. They show portrait only, the opening sentence, and the completed sentence/code. Native readback confirms editable narrative and callout, separate photo and portrait pictures, restored source fonts/emphasis, and twelve 9 pt note runs on each slide.

The fresh 168-page Google PDF has SHA256 `0f7adedcdaac832f29e427faf00bb727357285b16b0f30e7fc2e72c27fa96023`. Pages 49–51 were rendered at 150 dpi. The first two match the Round 109 pilot states and decoded build order; page 51 matches exact Fall PDF page 8 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text, wraps, emphasis, code, portrait crop, and callout placement pass. Focused review passes; full-deck review, final map/order validation, deckwide note audit, exception logging, and Batch 2 acceptance remain open.

The working expanded map was found with only 166 rows even though the tracked baseline had 356. Rows 1–166 from the active copy were preserved; baseline rows 167–356 were restored and outputs 167–169 were updated from this review. The resulting map has 356 data rows and contiguous output IDs; selected content and batch boundaries did not change.

This Round 173 next pointer was superseded by Rounds 174–180. Rounds 183–184 have since passed focused review; the current pointer is output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Output 298 / Fall page 36 still has four editable examples absent from the available PDF; the complete exact-revision source PDF remains requested. Do not begin Batch 3 until the complete Batch 2 gate passes.

## Round 172 — Input Space page 7, outputs 165–166

Outputs 165 and 166 map to Fall PDF page 7 / Input Space Keynote slide 7, which has two ordered cumulative build chunks, 1728858 then 1728929. The [two-row review map](batch-02-round172-slide07-review.csv) and [356-row expanded map](batch-02-expanded-slide-map.csv) record output mapping and review evidence.

The same root WIP now has 166 slides at revision `GbwFhlqLJqP9Bg`. The first state is at position 47 (`p47`) and contains only “I’m going to need you to come in on Saturday”; the imported overlapping continuation object was removed. The final state is at position 48 (`r172o166`), immediately before source slide 8 (`p48`). Its continuation was merged into one editable thought-cloud text object; the prose is Source Sans Pro 36 pt and the two code lines are Source Code Pro 29 pt. The original orange emphasis on “Saturday” remains. The source photo remains a single image, other shapes and text remain native, and notes read back at 9 pt.

The fresh Round 172 Google PDF has 166 pages, 7,250,854 bytes, SHA256 `a62d9d0e51e7bd4a109835687e5bee42c71be863524bd2be5ff95a194a7d5cbc`. Its helper saved the full PDF; whole-deck 100 dpi rasterization stopped after page 115. Pages 47–48 were rendered from that exact saved PDF and inspected: page 47 matches the Round 108 first-state pilot, and page 48 matches both the Round 108 completed state and exact Fall PDF page 7. Text, emphasis, code, line wraps, photo, and thought-cloud placement pass. Focused review passes; full-deck source review remains open. The tracked [native repair generator](../repair_batch02_round172_inputspace_slide07_native.py) records the edit. Continue in source order at output 167 / Fall PDF page 8 / Keynote slide 8.

## Round 171 — Input Space page 6, output 164

Output 164 is WIP page 46 and maps to Fall PDF page 6 / Keynote slide 6. The exact Fall source PDF SHA256 is `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. The source-node audit records zero decoded build events and chunks, so this is one static slide. Before repair, native readback found two whitespace-only bullet paragraphs in editable text shape `p46_i415`; they created oversized blank gaps after “Last Time:” and “Today:”.

The revision-guarded native repair deleted ranges `[75,79]` and `[12,16]` in descending index order. The source wording, hierarchy, bullet levels, mixed emphasis, underline rule, and all meaningful editable content remain unchanged. The full-size deck remains at 165 ordered slides; readback at revision `JAi5MNrf50uIUQ` confirms three top-level page elements, zero images, and the note run at 9 pt. The tracked [request generator](../repair_batch02_round171_slide06_agenda.py) preserves the exact repair.

The fresh Google PDF has 165 pages, 7,249,235 bytes, SHA256 `f27f7129fff2a14882a36e054c6b3f70fd95b2df7820ce02a23ee6ec2a3b549c`. The prescribed export helper wrote the PDF; its 120 dpi whole-deck raster stopped after page 34. Page 46 was rendered directly at 120 dpi and compared with exact Fall page 6. The empty gaps are gone; title placement, agenda hierarchy, text, and line wraps closely match the source. The [one-row review map](batch-02-round171-slide06-review.csv) and [356-row map](batch-02-expanded-slide-map.csv) record source/build mapping, native readback, repair route, and evidence. Focused review passes; the full-deck review and Batch 2 gate remain open.

This historical pointer was superseded by Rounds 174–177. Continue at output 203 / Fall PDF page 13 / Keynote slide 13. Output 298 / Fall page 36 still has four editable examples absent from the available PDF; the complete exact-revision source export remains requested. Full-deck review, map/order validation, deckwide 9 pt note audit, exception logging, and acceptance remain open.

## Round 170 — Input Space pages 4–5, outputs 162–163

The same root WIP remains at 165 slides. Outputs 162 and 163 are WIP pages 44 and 45, respectively, mapped to exact Fall PDF pages 4 and 5 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf` (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The [two-row review map](batch-02-round170-slides04-05-review.csv) and expanded source/build map record the page mapping and repairs.

Revision-guarded native edits removed whitespace-only agenda paragraphs on both pages. On output 163, width adjustments alone did not keep the seven diagram legend labels on one line. Native readback showed editable text, so the labels were reduced from 14 pt to 11 pt Arial; this small figure-label size matches the source and restores one-line labels. The diagram, text, shapes, and notes remain native; neither page uses an image fallback. Native readback confirms the seven labels at 11 pt, 9 pt speaker-note runs, and zero images.

The fresh Google PDF has 165 pages, 7,249,305 bytes, SHA256 `d8cd9a5fc92b39533117af8506d17ea82ae30be71e36f82c0476f01602b10e2c`. The prescribed export helper saved the PDF, but its 120 dpi whole-deck raster command stopped after page 41. Pages 44–45 were rendered directly from that exact PDF at 120 dpi and visually compared with Fall pages 4–5; both focused reviews pass. This is not a full-deck visual review. Keep the PDF and focused renders under ignored `out/.build/batch-02/round170-final-export/` while needed.

The tracked [Round 170 native repair generator](../repair_batch02_round170_agenda_legend_native.py) defaults to the font-size requests; the full WIP has already received that update. Use `--full-from-pristine-wip` only on a deck where none of Round 170's whitespace, width, or font requests have landed. The erroneous Round 169 next pointer to output 357 / Fall page 53 / Keynote slide 58 is superseded: the exact Fall PDF has 52 pages, the selected Keynote has 57 nodes with five skipped, and the expanded output map ends at 356. The Round 170 next pointer was superseded by Round 171, and Round 171 by Round 172; continue at output 167 / Fall page 8 / Keynote slide 8. Output 298 / Fall page 36 still has four editable examples absent from the available PDF; the complete exact-revision PDF request remains open. Full-deck review, map/order validation, deckwide note audit, remaining-exception log, and Batch 2 acceptance remain open.

Output 298 / WIP page 107 still has four editable examples absent from Fall page 36; its complete exact-revision Input Space PDF remains requested. Full-deck review, final map/order validation, deckwide note audit, exception logging, and Batch 2 acceptance remain open. Continue in the same WIP.

## Round 169 — Input Space PDF page 52, Keynote slide 57, outputs 351–356

The same project-root WIP has 165 ordered slides at revision `xKzSORwmtE7cKQ`. Outputs 351–355 (`r169o351`–`r169o355`) are five cumulative paragraph states before original slide `p92`, output 356. They occupy positions 160–165. The [six-row review map](batch-02-round169-slide52-review.csv) and [356-row expanded source/build map](batch-02-expanded-slide-map.csv) record source chunks, output order, native IDs, editability, visual findings, and notes.

The tracked [Round 169 generator](../repair_batch02_round169_slide52_builds.py) records duplicate, trim, typography, paragraph geometry, bullet indentation, and reorder requests. Every state retains three top-level editable objects (two text boxes and an underline line), has zero images, and preserves source speaker-note content. Live `get_slide` reads at the final revision confirm three nonempty 9 pt speaker-note runs on all six outputs.

The exact source is `slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, page 52, SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. The fresh Google PDF has 165 pages, 7,249,437 bytes, SHA256 `6f851f4154f6f8d602d8cf0cf860808267ebb158ab0916fd9f267e01d15961ca`. Pages 160–165 were inspected at 150 dpi against exact Fall page 52 and decoded Keynote chunks 2203038–2203043. Text, emphasis, line wraps, and cumulative state order match. Google renders the native filled-circle bullet glyph larger than the source; this minor import difference is recorded, while text and bullet structure remain editable.

Focused source/build review passes with the glyph difference recorded. Batch 2 remains unaccepted. The Round 169 next pointer was superseded by Rounds 171–180; continue at output 209 / Fall page 14 / Keynote slide 14.

## Round 168 — Input Space PDF page 51, Keynote slide 56, outputs 348–350

The same project-root WIP now has 160 ordered slides at revision
`-DB5AzQCxvFW0Q`. Round 168 duplicated source slide `p91` into two ordered
cumulative paragraph states and retained the original as the third/final state.
Outputs 348–350 occupy positions 157–159 as `r168o348`, `r168o349`, and `p91`.
The [three-row review map](batch-02-round168-slide51-review.csv) and [356-row
main output map](batch-02-expanded-slide-map.csv) preserve build chunks
2203030–2203032, native IDs, page positions, visual review, and notes evidence.

The tracked [Round 168 repair generator](../repair_batch02_round168_slide51_builds.py)
records the duplicate/trim/reorder operations, Source Sans Pro formatting,
mixed emphasis, preserved editable diagram, and -28 pt paragraph right indent.

**Historical revision note:** this 160-slide review predates the active 238-slide WIP. Round 229 found malformed imported nested diagram paths in the current deck and repaired only the lower diagram region with an exact Fall source crop; recap text remains editable. Use the [Round 229 review](batch-02-round229-slide56-review.csv) as current evidence.
The initial native import wrapped “for” onto another line, shifting the Key Idea
down toward the diagram. The right indent restores the two-line Input paragraph
and keeps the final text clear of the diagram without reducing its font size.
The first two outputs show Today only, then add Input; the original slide shows
the full Key Idea state.

The fresh Google PDF has 160 pages, 7,240,099 bytes, SHA256
`41f9dc7c77330123fed6ae23dd292dcbe0ab4357ed1db9335e59aaa41a17cf9a`. Pages
157–159 were rendered at 150 dpi and inspected against exact Fall PDF page 51
(source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the
decoded Keynote build order. Each slide retains 17 top-level native elements
(12 shapes, 4 lines, 1 element group); text and diagram are editable. Native
notes-page reads for `r168o348:notes`, `r168o349:notes`, and `p91:notes` each
confirm three 9 pt runs. The visual and native checks pass for this focused
source/build group; the full Batch 2 acceptance gate remains open.

Continue at output 351 / Fall PDF page 52 / Keynote slide 57, a six-state
paragraph build. Output 298 / WIP page 107 still lacks four editable examples
present in the selected Keynote but absent from Fall page 36; the exact-revision
complete Input Space PDF remains requested. Full-deck visual review, map/order
reconciliation, deckwide note audit, exception logging, and Batch 2 acceptance
remain open.

## Round 167 — Input Space PDF page 50, Keynote slide 55, outputs 340–347

Round 167 extended the same root WIP from 151 to 158 slides. The eight ordered
`All at Once` object builds from Keynote slide 55 were converted to cumulative
static states and inserted at positions 149–156. Copies `r167o340`–`r167o346`
precede final original slide `p90`. The [eight-row review map](batch-02-round167-slide50-review.csv) links
each output to its source build chunk, position, editable objects, visual
comparison, and native readback. The [356-row main map](batch-02-expanded-slide-map.csv)
now points outputs 340–347 to that review.

The tracked [Round 167 repair generator](../repair_batch02_round167_slide50_builds.py)
records duplicate/state order, native typography and geometry repairs, editable
curved connectors, and source-derived image fallback for only the four
AppleSymbols marks. The [symbol asset builder](../prepare_batch02_round167_symbol_assets.py)
reproduces the tightly cropped transparent glyph composite from the exact Fall
PDF page. Text, three box shapes, underline, bullets, and connector arrows stay
editable. Each slide has two 9 pt speaker-note runs.

The exact Fall source is `slides/f26-pdfs/04-408st-input-space-partitioning.pdf`,
page 50, SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. The fresh full Google export at revision
`w96taqlCxfBxfw` has 158 pages, 7,220,950 bytes, SHA256 `bc96d30fd364ebdc8300f626f7181f9e8c4e8a65075481ea70a0095e890b65f0`. Pages
149–156 were rendered at 150 dpi and inspected in order against the Fall page
and decoded Keynote build events. Keynote encodes four connector events that
the Fall PDF's final composition does not show. The arrows follow the later
Keynote build source; this is a documented reference delta. The font, line
wrap, boxes, labels, symbols, markers, and state progression passed focused
review. A small source-derived glyph-group image is the only image fallback.

This Round 167 next step was completed by Round 168 below. Output 298 / WIP
page 107 still has four editable examples absent from Fall page 36; the
exact-revision Input Space PDF remains requested as a last resort. Full-deck
review, final map/order validation, deckwide note audit, exception logging,
and Batch 2 acceptance remain open. Continue at output 351 in the same root
WIP.

## Round 166 — Input Space PDF page 49, Keynote slide 54, outputs 335–339

The same full WIP was read before the structural edit and after final repair.
Native readback confirms 151 slides at revision `PoAm-_2GfMQJRw`. Outputs 335–338 are
copies `r166o335`–`r166o338`; output 339 is original slide `p89`. They occupy
positions 144–148. The [Round 166 review map](batch-02-round166-slide49-review.csv)
records the source page, five cumulative build chunks, output positions, native
IDs, editability, note checks, and visual evidence. The main [356-row output
map](batch-02-expanded-slide-map.csv) links these rows to the review record.

The editable Source Sans Pro title and body styles were restored before the
cumulative text was trimmed, preserving original bold spans. Google paragraph
boundaries did not equal Keynote build chunks because of an extra blank
spacer. Four trimmed copies also retained a bullet marker on the new empty
terminal paragraph; deleting that paragraph's bullet removed the artifact.
The title underline and color/emphasis runs remain editable. No image fallback
was used.

The fresh Round 166 Google PDF has 151 pages, 6,875,890 bytes, SHA256
`a20196b5b82f289090ed57a4fb356f512fd4ba075ce02c41f3c22e3ec2ed9ed2`. Pages 144–148 were inspected at 150 dpi against exact Fall PDF
page 49 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
decoded Keynote build order. All five pages pass focused review. Native
readback confirms three editable page elements, zero images, and two 9 pt note
runs on each slide. The [Round 166 repair generator](../repair_batch02_round166_slide49_builds.py)
records the build, style, trimming, terminal-bullet cleanup, and order changes.

Round 168 completed the Round 166 next action at outputs 348–350. Continue at output 351 / Fall page 52 / Keynote slide 57.
Output 298 / WIP page 107 still has four editable examples absent from Fall
page 36; its complete exact-revision source PDF remains requested. Full-deck
review, map/order validation, exception logging, and Batch 2 acceptance remain
open. Continue using this same root WIP.

## Round 165 — Input Space PDF pages 47–48, Keynote slides 52–53, outputs 321–334

The same full WIP was read before edits and before final export. Its current
native readback confirms 147 slides at revision `elRwuTHR7yXA9A`. Outputs
321–327 occupy positions 130–136 (`r164o321`–`r164o326`, then original `p87`);
outputs 328–334 occupy positions 137–143 (`r165o328`–`r165o333`, then original
`p88`). The [Round 165 review map](batch-02-round165-slide48-review.csv) records
all fourteen outputs, source/build chunk, WIP position, native slide ID,
editability, source comparison, note audit, and current Google PDF evidence.
The main [356-row output map](batch-02-expanded-slide-map.csv) now links these
rows to the Round 165 record.

For outputs 321–327 / exact Fall PDF page 47 / Keynote slide 52, Round 165
rechecked the seven states after correcting their title-box vertical offset.
The fresh Google PDF title top is 62.7768 pt versus 62.7813 pt in the source.
The previously repaired Source Sans Pro body, underline, citation, paragraph
wraps, bolding, indents, and one-through-seven editable ellipse markers remain
intact. At 150 dpi, body line wraps and x positions match; body y positions
remain within 0.71 pt of source. No image fallback was used.

For outputs 328–334 / exact Fall PDF page 48 / Keynote slide 53, Round 165
expanded the seven ordered `By Paragraph` chunks `1681616`–`1681622` into
cumulative static slides. The source is slide `1600988`, node `1600989`; copies
`r165o328`–`r165o333` precede final original `p88`. The title, body, underline,
citation, and seven 9 pt ellipse markers remain editable. Google’s import had
lost the inline formula object, so the imported U+FFFC placeholder was removed
and the equation reconstructed from ten editable STIX Two Text/Math shapes.
This kept the content editable and required no image fallback. The source’s
specialized sigma glyph renders slightly taller than the editable replacement;
this minor font-render variance is the only focused exception recorded for
these seven states.

The fresh Round 165 Google PDF has 147 pages, 6,869,689 bytes, SHA256
`f6698614b6a94aaa869982d95b9f573bed5b49451392b70c54352cd2dc607d67`. Pages
130–143 were rendered at 150 dpi and inspected against exact Fall PDF pages
47–48 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
decoded Keynote build order. Native readback confirms slide order and the
editable formula; a prior deckwide audit found 547 speaker-note runs at 9 pt
across the 147-slide deck, with no empty notes. The final geometry-only update
did not change note content or structure. See the [Round 165 generator](../repair_batch02_round165_slide48_builds.py)
and [note-size generator](../repair_batch02_round165_note_sizes.py).

Round 166 later reviewed output 335 and outputs 336–339; see the current
Round 168 checkpoint above. At this point in the historical Round 165 record,
the supported next group was output 335 / Fall PDF page 49 / Keynote slide 54. Output 298 / WIP page 107 still has
four editable examples absent from Fall PDF page 36; the complete exact-revision
source PDF remains requested. Full-deck review, final map/order validation,
exception recording, and Batch 2 acceptance remain open. Keep the same root WIP
and do not start Batch 3 until the full acceptance gate passes.

## Round 164 — Input Space PDF page 47 / Keynote slide 52, outputs 321–327

Round 164 expanded the seven ordered `By Paragraph` build chunks from
`04-408st-input-space-partitioning.key`, source slide `2159135`, node `2159136`,
into cumulative static states. Outputs 321–326 are copies `r164o321`–`r164o326`;
output 327 is original slide `p87`. They occupy WIP positions 130–136. The
[tracked generator](../repair_batch02_round164_slide47_builds.py) records the
source repair, copy/state creation, order changes, and native visual repairs.
The [Round 164 review map](batch-02-round164-slide47-review.csv) maps each
output to its chunk, native ID, position, and comparison evidence.

The seven slides retain an editable title, Source Sans Pro body, blue underline,
citation, and source shapes. Each cumulative state has one through seven
separate 9 pt editable ellipse markers; the imported paragraph bullet artifact
was removed. The repair restored the 36 pt Source Sans Pro body, source bold
spans, paragraph indents, 104.1667% line spacing, text-box geometry, and source
paragraph rhythm. The text remains editable and no image fallback was used.
Native readback at revision `qd5Qqwousd8Xow` confirms 141 ordered slides,
outputs 321–327 at positions 130–136, expected marker counts, editable objects,
and 9 pt note runs.

The fresh Round 164 Google PDF has 141 pages, 6,834,371 bytes, SHA256
`5515b44a63d7ee0581f8129e5469c3cc3f2fc2cc6f1f9008c8fc919978800a39`. Pages
130–136 were rendered at 150 dpi and inspected against exact Fall PDF page 47
(source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
decoded Keynote build order. All seven focused pages pass. Text wraps match;
source and Google x starts differ by less than 0.0001 pt, and Google y tops are
within 0.71 pt of source. There is no remaining focused exception for these
outputs.

A first `deleteText` request used end index 348 for text whose valid length is
347 and was rejected without changing the slides. The generator now ends at
347 and preserves the terminal newline. A visual gap before “Weights” was
caused by “Constraints” wrapping to its second line; the final repair sets the
following paragraph's `spaceAbove` to zero, matching source rhythm. The final
native readback and Google PDF—not the failed request or earlier spacing
variant—are the accepted evidence for this focused review.

This was the live handoff at the end of Round 164. Round 165 expanded and reviewed outputs 328–334; see the Round 165 section above, which was current at that time. Output 298, full-deck review, final map/order validation, and Batch 2 acceptance remain open.

## Round 163 — Input Space PDF page 46 table-width assessment and final review

Output 320 is `04-408st-input-space-partitioning.key`, Fall PDF page 46,
Keynote slide 51, chunk `2090505`, WIP page 129 / native slide `p86`. An
exact-source pixel comparison found the editable 5×4 table's second and third
internal dividers 14 px right of source while its first divider and outer
bounds matched. A trial reduced column 2 from 120 pt to 113.28 pt and
transferred the width to column 4; the dividers aligned, but the 28 pt bold
“# Blocks” header wrapped. A table-cell-padding request was rejected because
Google's `TableCellProperties` schema has no `paddingLeft` or `paddingRight`
fields. The tracked [R163 generator](../repair_batch02_round163_slide46_table_columns.py)
restores the original column widths so all headers remain on one line. No
table text or cell values were changed. The 14 px internal-divider variance is
recorded as the remaining focused visual difference.

Native readback at revision `PwmkKBJUu8Z7gw` confirms 135 slides, the original
editable 5×4 table widths `[2551800, 1524000, 2141200, 5300825]` EMU, the
single-line 28 pt header, and 9 pt notes. The fresh Round 163 Google PDF has
135 pages, 6,821,755 bytes, SHA256
`945637436580e219eeb3645dbe7778a2e75b270ac4eb9bbe1f4da619023de9d8`. Page 129
was rendered at 150 dpi and compared with exact Fall PDF page 46 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
title, text inset and line wraps, bullet size/position, citation, table outer
bounds, row geometry, cell values, and colors pass focused review with the
internal divider variance documented. See the [R163 review map](batch-02-round163-slide46-review.csv).

This focused page review does not accept Batch 2. Full-deck visual review,
deckwide native 9 pt notes audit, full map/order validation, output 298's
exact-revision source reference, and final acceptance remain open. Next in
the next source group was output 321 / Fall page 47 / Keynote slide 52.
Round 164 expanded and reviewed that seven-state build; see the section above.

## Round 162 — Input Space PDF page 46 bullet and text-inset repair

Round 161 restored Source Sans Pro and corrected title/body/citation wrapping,
but a later pixel check found the imported paragraph bullet too small (14 px
instead of 18 px) and the body text 32 px too far right. The tracked [R162
generator](../repair_batch02_round162_slide46_bullet.py) removes only the body
list marker, sets `indentStart` and `indentFirstLine` to 21 pt, and adds the
editable black 9 pt ellipse `b2r162_p86_pwc` at source center (177, 487.5 px at
150 dpi). Text remains Source Sans Pro 36 pt. Native readback at revision
`xSRgslflJWGlXQ` confirms no paragraph bullet, the editable marker, the 5×4
table, and 9 pt notes.

The final R162 Google PDF before the table-width assessment has 135 pages,
6,821,755 bytes, SHA256
`9a90c1f49ae18c89aae5262c4319682d1a1c3d09abe02066f20d47d9759d9c6f`. Its
150 dpi page 129 was compared against exact Fall PDF page 46. The title and
body wrapping, body start, bullet center/diameter, and citation fit match.
R163 later inspected the internal table dividers and records the final table
disposition. See the [R162 review map](batch-02-round162-slide46-review.csv).

## Round 161 — Input Space PDF page 46 font-family repair (superseded review)

Output 320 maps to `04-408st-input-space-partitioning.key`, Fall PDF page 46,
Keynote slide 51, chunk `2090505`, and native WIP page 129 / slide `p86`. Its
title, body, citation, underline, and 5×4 data table remain editable. The
Google import substituted Arial for Source Sans Pro in the title, body, and
citation. The tracked [repair generator](../repair_batch02_round161_slide46_native.py)
changes only those three weighted font families; source sizes, colors,
geometry, paragraph formatting, table, and 9 pt speaker notes remain intact.

Native readback at revision `GDKEFNGuy3VzUg` confirms 135 slides, Source Sans
Pro at 67 pt / 36 pt / 22.6 pt for title / body / citation, the editable
Source Sans Pro 28 pt 5×4 table, and 9 pt notes. The fresh Round 161 Google PDF
has 135 pages, 6,821,660 bytes, SHA256
`b7f0c321cf39b7f3667dd2a9ae4979b892751f9dcba399aa143135aff97542df`. Page 129
was rendered at 150 dpi and compared with exact Fall PDF page 46 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
title/body wrapping matches and the citation fits on one line; the table values,
styling, and layout pass focused review. See the [Round 161 review map](batch-02-round161-slide46-review.csv).

The R161 font-family changes remain part of the final page. Its original
focused-pass disposition was superseded after the later bullet-size and text-
inset comparison; see R162 and R163 above for the final review.

## Round 160 — Input Space PDF page 45 bullet-marker repair and focused review

Round 160 repaired outputs 314–319 / Fall PDF page 45 / Keynote slide 50 at
WIP pages 123–128. The imported paragraph bullets were removed and replaced by
1–6 black 9 pt editable ellipses, placed at source-measured centers. Text
paragraphs remain editable; explicit indent starts/first lines keep each body
line aligned with the exact Fall source. Native readback at revision `hUNjtDrWULG2jA`
confirms 135 slides, six ordered states, no paragraph bullets, the expected
cumulative editable markers, 36 pt body text, source styling, and 9 pt speaker
notes.

The fresh Round 160 Google PDF has 135 pages, 6,821,586 bytes, SHA256 `9104a8eb5a8529d6679811f5a92a8aebc953bed42ab2889da1326e77a2912fd6`.
Pages 123–128 were rendered at 150 dpi and visually compared with exact Fall
PDF page 45 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the
decoded Keynote build order. All six focused pages pass. The tracked [repair
generator](../repair_batch02_round160_slide45_bullets.py) and [Round 160 review
map](batch-02-round160-slide45-review.csv) record the request, readback,
comparison, and Google PDF evidence. Local PDF/renders are regenerable scratch
under `out/.build/batch-02/round160-slide45-final-review/`.

The first native font-size-only bullet attempt did not match the source: the
glyphs remained too small and shifted to the right. Replacing just the marker
with separate editable ellipses measured from the exact source worked. Because
`deleteParagraphBullets` changes inherited paragraph indents, explicitly set
both `indentStart` and `indentFirstLine` on each affected paragraph range. For a
large export, the connected helper saved the full PDF but its 150 dpi whole-deck
raster pass exceeded its command window; retrying the whole deck at 50 dpi
completed, then rendering only changed pages 123–128 locally at 150 dpi enabled
focused source comparison without another Drive export.

Focused review of these six pages passes; this is not Batch 2 acceptance.
Full-deck review, native-note audit, map/order validation, output 298's complete
exact-revision PDF reference, and the acceptance gate remain open. Continue in
source order at output 321 / Fall PDF page 47 / Keynote slide 52.

## Round 159 — Input Space PDF page 45 / Keynote slide 50 / outputs 314–319 (historical pre-repair state)

This checkpoint records the visual issue found before Round 160; its repair and focused review now pass. See Round 160 above.

Outputs 314–319 are six ordered cumulative static states from
`04-408st-input-space-partitioning.key`, source slide `1571731`, node
`1571734`, and chunk IDs `1680633`, `1680634`, `2071158`, `2096288`,
`2156321`, and `2157615`. They map to Fall PDF page 45 / Keynote slide 50 and
occupy native WIP pages 123–128. Pages 123–127 are duplicated states
`r159o314`–`r159o318`; page 128 is the original complete state `p85`. The same
root WIP grew from 130 to 135 slides because five copies were added while the
original became the sixth mapped state.

The tracked [native repair generator](../repair_batch02_round159_slide45_native.py)
creates the five copies and emits ordered content, geometry, text styling,
cleanup, and position phases. It restores Source Sans Pro on titles, bodies,
and footnotes; reapplies source bold/color runs; removes the whitespace spacer
from cumulative body states; aligns text and indents to the source; and removes
unintended terminal empty bullets. Native readback at revision
`fWR7n4w-YljHAg` confirms 135 ordered slides, six cumulative text states,
editable title/body/graphic/citation objects, and 9 pt speaker-note runs.

The fresh Round 159 Google PDF has 135 pages, 6,819,599 bytes, SHA256
`e68077c86fffcbb14c90b3b72ba8b729c5290be7820f1170127efd796ad9fc47`. Pages
123–128 were rendered at 150 dpi and compared with exact Fall PDF page 45
(source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the
decoded Keynote build order. Cumulative content, order, text wrapping, and editable geometry are present.
At this Round 159 snapshot, imported bullet glyphs measured about 33 px wide
versus 19 px in the exact source at 150 dpi. Round 160 repaired the markers
with measured editable ellipses and all six pages now pass focused review; see
the [Round 160 review map](batch-02-round160-slide45-review.csv). The [Round 159
review map](batch-02-round159-slide45-review.csv) preserves the initial finding.

The 356-row map has 135 current WIP slides by count, with 221 planned output
rows remaining; full map/order reconciliation is still open. Output 298 / WIP
page 107 still needs the complete exact-revision PDF reference for four
editable examples absent from Fall PDF page 36. Full-deck visual review,
deckwide native 9 pt note audit, and Batch 2 acceptance remain open.

## Round 158 — Input Space PDF page 44 / Keynote slide 49 / output 313

Output 313 is one complete All at Once static state from
`04-408st-input-space-partitioning.key`, source slide `2049524`, node `2049525`,
chunk `2150732`. It occupies WIP page 122 / native slide `p84`; the main body
object is `p84_i1550`. The exact Fall PDF is page 44 of
`slides/f26-pdfs/04-408st-input-space-partitioning.pdf` (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`).

Pre-repair comparison found a collapsed visible gap between “include” and
“contain”, 45%-size source bullets imported at 36 pt, and an Arial substitution
in one body paragraph. The title and table typography already matched. The
native repair replaced the gap with a nonbreaking space, removed imported
paragraph bullets, created two editable black 9 pt ellipses, restored Source
Sans Pro 36 pt body text and source bold/color runs, and aligned indents.
Native `get_slide` readback at revision `M3McMGk6Amn7jw` confirms 11 editable
page elements and five 9 pt speaker-note runs.

The fresh Round 158 Google PDF has 130 pages, 6,808,488 bytes, SHA256
`657d6c163905128be9b9672cc1f56b3b6f64b38ff68d53a0db711ac61ae18114`. Page
122 was rendered at 150 dpi and visually compared with exact Fall page 44. The
title, spacing, body text, bullets, formula, table, and composition match; the
focused review passes. The connected helper wrote the PDF and 130 ordered page
images but returned before reporting the whole-deck raster command's exit
result. Page 122 was rendered directly as well. The [Round 158 review map](batch-02-round158-slide44-review.csv)
and [native repair generator](../repair_batch02_round158_slide44_native.py)
record repair requests, readback, and PDF evidence. Full-deck page review,
the native note audit, and Batch 2 acceptance remain open. At this checkpoint, outputs 314–319 were next. They are now integrated; see
Round 160 above. Their focused review now passes.

## Round 157 — Input Space PDF page 43 / Keynote slide 48 / outputs 310–312

This was the previous completed page-level checkpoint; Round 158 followed it.
Round 160 above is current.

Outputs 310–312 are three cumulative states from source slide ID `1560105`,
node ID `1560106`, and ordered paragraph chunks `1676551`, `1678792`, and
`1678793`. The states occupy WIP pages 119–121 as native slides `r157o310`,
`r157o311`, and `p83`. The first contains the definition, the second adds the
A-combinations paragraph, and the final state adds the B combinations.

The tracked [native repair generator](../repair_batch02_round157_slide43_native.py)
duplicates the editable complete state twice, restores Source Sans Pro 67 pt
on the title and 36 pt on the body, reapplies source bold runs, trims each copy
to its cumulative state, removes only the inherited bullet marker from each
empty terminal paragraph, and moves the original complete slide after the
copies. All three slides retain editable title, body, and connector objects.
Readback at revision `sHhgX9zEhCPRAA` confirms the source emphasis/colors and
9 pt speaker-note text/newline runs on every state. `get_slide` exposes
`slideProperties.notesPage`; use its speaker-notes object to inspect note runs.
Compact `get_presentation` responses may omit the notes page.

The fresh Round 157 Google PDF has 130 pages, 6,808,349 bytes, SHA256
`f1058c1ab307097dbfde5384bdb9ede04e0bb66b430fd6868017009eb928dcdd`. Pages
119–121 were rendered and inspected against the cumulative build progression
and exact Fall PDF page 43 (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
source wording “include contain” is preserved. See the [Round 157 review map](batch-02-round157-slide43-review.csv).
This focused review passes; full-deck visual/source review, the deckwide
native notes audit, and Batch 2 acceptance remain open.

The export helper saved the complete 130-page Google PDF, but its single
30-second full-deck raster pass exceeded the render window, produced only
partial PNG output, and failed. Pages 119–121 were rendered directly from the
saved PDF and inspected. This focused check does not count as full-deck visual
review. Render and inspect remaining pages in bounded groups, reusing the
saved PDF while the WIP revision is unchanged.

At that checkpoint, output 313 / WIP page 122 / Fall PDF page 44 / Keynote
slide 49 was next as one complete static state; it now passes focused review.
Continue with outputs 314–319 / WIP pages 123–128 / Fall PDF page 45 / Keynote
slide 50, preserving its six ordered cumulative states. Output 298 / WIP page 107 still contains four
editable example values absent from Fall page 36; keep them pending the
complete exact-revision PDF request in [MANUALLYCONVERT.md](../../MANUALLYCONVERT.md).
Do not start Batch 3 until every Batch 2 acceptance check passes.

## Round 156 — Input Space PDF page 42 / Keynote slide 47 / outputs 304–309

This is a historical checkpoint; use Round 157 above for current status.

## Round 156 — Input Space PDF page 42 / Keynote slide 47 / outputs 304–309

Outputs 304–309 are six cumulative states from Input Space source slide 47,
source slide ID `1356346`, node ID `1356347`, and seven ordered source chunks.
Chunk IDs `1675608`, `1675609`, `1675610`, `1675611`, and `1675612` create the
first five states. Chunks `1675613` and `1946065` share the completed final
paragraph state. The states occupy WIP pages 113–118 as native slides
`r156o304`–`r156o308` and `p82`.

The tracked native request generator duplicates the fully editable source
slide, trims its body to each cumulative paragraph state, restores Source Sans
Pro, reapplies bold to “Step 3” after the font-family update, removes only the
unintended terminal bullet markers left on generated copies, and moves the
complete source state after the five generated states. All six slides retain
three editable elements: title, body text, and connector line. Native readback
at revision `WKPC9fCt61c-iA` confirms 128 ordered slides, all six text states,
the source emphasis and subscripts, and 9 pt speaker-note runs.

The fresh Round 156 Google PDF has 128 pages, 6,805,114 bytes, SHA256
`170801b53709e2104c7e3f221e0a6a8b25966adc567d12dc2ca5cb9194995cdc`. Pages
113–118 were visually inspected in order against the source build progression;
page 118 matches exact Fall PDF page 42 (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). A
fresh text extraction confirms no empty terminal bullets remain. This focused
page review passes; full-deck visual review and the deckwide native note audit,
and Batch 2 acceptance remain open. See the [Round 156 review map](batch-02-round156-slide42-review.csv)
and [native repair generator](../repair_batch02_round156_slide42_native.py).

Output 310 / WIP page 119 / Fall PDF page 43 / Keynote slide 48 has since been
integrated as three cumulative states in Round 157. Output 313 / WIP page 122 /
Fall PDF page 44 / Keynote slide 49 is next as one complete static state.
Output 298 / WIP page
107 still has four editable examples absent from Fall PDF page 36; its complete
exact-revision PDF request remains open in [MANUALLYCONVERT.md](../../MANUALLYCONVERT.md).
Keep working in source order while that reference is pending. Do not start
Batch 3 until Batch 2 passes every acceptance check.

## Historical Round 155 — Input Space PDF page 41 / Keynote slide 43 / output 303

## Round 155 — Input Space PDF page 41 / Keynote slide 43 / output 303

Output 303 is WIP page 112 / native slide p81. The source node 1519943
contains one All at Once event/chunk 1898153, represented by one complete
static output slide with no additional state. The original Google import
compressed the blue banner into a parallelogram. Exact Fall PDF vector
inspection showed a rotated rectangle, 643.674 by 190 pt, with a 10-degree
tilt, fill #3190D0, and 8 pt outline #004D80. The guarded native repair
created editable rectangle r155_banner303, placed it behind the still-editable
white banner text p81_i1466, and rotated that text to match the source while
retaining its emphasis. The editable 3×9 table's >50, <100 value wrapped to
three lines; column b6 was widened to 85.61 pt and b8 narrowed to 91.88 pt,
preserving total table width and allowing the value to fit on two lines.

Native readback at revision nuJyh7PtyXqQzw confirms 123 ordered slides, eight
page elements on p81, the editable rectangle/text/table in the correct order,
and all table cell values. Speaker notes were unchanged; their existing 9 pt
runs had been checked before this repair set. The fresh Google PDF has 123 pages,
6,797,524 bytes, SHA256
8ec97e16d27cec13a0e7df3658673b02b3fccf0a1935d5d0ba2053eb6af36474. The
connected helper's first result lacked workspace_path; its bounded
include_base64 true route saved the PDF. Its full-deck image pass stopped
after 41 pages without a diagnostic. Page 112 was rendered directly at 120 dpi
and compared with exact Fall PDF page 41 (source PDF SHA256
e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6). The
banner shape/angle, text, table values, and page composition match. This focused
check passes; full-deck visual review and Batch 2 acceptance remain open. See
the [R155 review map](batch-02-round155-slide41-review.csv) and [native repair
generator](../repair_batch02_round155_slide41_native.py).

Output 298 / WIP page 107 still has four editable example values absent from
Fall PDF page 36; its complete exact-revision PDF request remains open in
[MANUALLYCONVERT.md](../../MANUALLYCONVERT.md). Round 156 has since integrated
outputs 304–309; continue in source order at output 310 / Input Space PDF page
43 / Keynote slide 48 / WIP page 119. Continue independent review while
resolving the output 298 reference. Do not start Batch 3 until Batch 2 passes
every acceptance check.


## Round 154 — Input Space PDF page 40 / Keynote slide 42 / output 302

Output 302 is WIP page 111 / native slide `p80`. The source-node audit for
source slide 42 records zero decoded build events/chunks and transition
`none`, so the complete source is one static state. The lower native 2×9 table
`p80_i1456` retained all editable text, but the Google export wrapped four
Price values and clipped the lower row. A revision-guarded native repair
widened columns b₆/b₇/b₈/b₁₁ to 110/60/120/75 pt and moved the table left
49.14 pt while keeping its right edge fixed. The 28 pt Source Sans Pro text and
48 pt row heights remain unchanged; every value now fits on one line.

Native readback at revision `5ypzE58EPcLfhg` confirms seven page elements, all
18 table cells, 48 pt rows, and preserved speaker notes with every text and
newline run at 9 pt. The fresh Round 154 Google PDF has 123 pages, 6,797,502
bytes, SHA256
`03668ab492b81c98b2eeb2b7ae9230f119740717d2b27eada2442f0b1dd46827`. The
helper's full-deck `pdftoppm` step stopped without a diagnostic after saving
the complete PDF; page 111 was rendered directly and visually compared with
exact Fall PDF page 40 (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
table values and surrounding composition now match. The focused page check
passes; full-deck visual review and Batch 2 acceptance remain open. See the
[R154 review map](batch-02-round154-slide40-review.csv) and [native repair
generator](../repair_batch02_round154_slide40_native.py).

Output 298 / WIP page 107 still has four editable example values absent from
Fall PDF page 36; its full exact-revision PDF request remains open in
[`MANUALLYCONVERT.md`](../../MANUALLYCONVERT.md). Continue there while moving
in source order. The next mapped output is 303 / Input Space PDF page 41 /
Keynote slide 43 / WIP page 112.

## Round 153 — Input Space PDF page 39 / Keynote slide 41 / output 301

Output 301 is WIP page 110 / native slide `p79`. The source-node audit records
zero decoded build events and chunks, so it is one static slide. Native
readback confirmed that table `p79_i1449` retained the complete editable `<50`
value, but the Google export wrapped/clipped the final zero in its 52 pt b₄
column. A revision-guarded native repair widened that editable column to 68 pt
and shifted the table left 8 pt to preserve its center. Other cell values,
Source Sans Pro 28 pt styling, row heights, and page objects remain unchanged.

The same root WIP advanced to revision `Zh0o58TeFMO5Og`. Native readback
confirms 123 ordered slides, seven page elements on `p79`, the editable table
and cell values, the 68 pt column, and 9 pt speaker-note text/newline runs. The
fresh Google PDF has 123 pages, 6,797,620 bytes, SHA256
`2d8d9d8b3a43e392124e16b1af9bf3989d5616d9095f2509e533c7b5f115db85`. Page 110
was rendered at 120 dpi and compared with exact Fall PDF page 39 (source PDF
SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`).
The `<50` value and table composition now match. This focused page check passes;
full-batch review and acceptance remain open. The [R153 review map](batch-02-round153-slide39-review.csv) records the source/build map, repair,
native readback, and PDF result; the [request generator](../repair_batch02_round153_slide39_native.py) records the guarded column-width
and table-position operations.

The next unmapped output is 302 / Input Space PDF page 40 / Keynote slide 42 /
WIP page 111. Output 298 / WIP page 107 still has four editable example
values absent from the available Fall PDF page 36; its full-deck exact-revision
PDF request remains open in [`MANUALLYCONVERT.md`](../../MANUALLYCONVERT.md).
Continue source review and integration in order while the reference is pending.

## Round 152 — Input Space PDF page 38 / Keynote slide 40 / output 300

Output 300 is WIP page 109 / native slide `p78`. The source-node audit records
zero decoded build events and chunks, so this is one static slide. The native
slide keeps its title, prompt, syntax-colored code box with dashed frame,
divider rule, and bullet editable. A revision-guarded repair restored Source Sans Pro 67 pt
title and 36 pt prompt, replaced the oversized/misplaced imported paragraph
bullet with a measured 9 pt editable ellipse, and set the prompt indent to
21.25 pt. The source uses Menlo for code, but setting Menlo exported as Times
New Roman in Google's PDF. Source Code Pro 24 pt retains the monospaced code
and syntax colors. An `indentEnd` of -5 pt keeps the final brace on the source
line without moving the dashed frame.

Native readback at revision `3tpOZOSgjw20vA` confirms five page elements,
editable text/code/bullet, the above font settings, and a 9 pt speaker-note
placeholder. The fresh full Google PDF has 123 pages, 6,797,646 bytes, SHA256
`fac48c9a8b5af4d4c6f31a154be88e48a21017e6b5bebceb54b619cef3c1d432`;
page 109 was rendered directly and visually compared with exact Fall PDF page
38. The source PDF SHA256 is
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. This
focused comparison passes; full-batch review and acceptance remain open. The
[Round 152 review map](batch-02-round152-slide38-review.csv) records the
native readback and source/PDF evidence. The reusable request generator is
[`repair_batch02_round152_slide38_native.py`](../repair_batch02_round152_slide38_native.py).

The next unmapped output is 301 / Input Space PDF page 39 / WIP page 110.
Output 298 / WIP page 107 still has four editable example values absent from
the available Fall PDF page 36; its full-deck exact-revision PDF request
remains open in [`MANUALLYCONVERT.md`](../../MANUALLYCONVERT.md). Continue
source review and integration in order while that reference is pending.

## Round 151 — Input Space PDF page 37 / Keynote slide 38 / output 299

Candidate output 299 is WIP page 108 / native slide `p77`. The exact Fall PDF
page 37 uses Source Sans Pro; the Google import had widened the Arial title so
it collided with the right triangle logo. A revision-guarded native repair
restored the editable title to Source Sans Pro 59 pt and the body to Source Sans
Pro 36 pt. The Google importer also rendered the source's 45% bullet glyphs at
full body size. The repair removes that oversized list formatting, keeps the
seven list lines editable, and creates seven editable ellipse bullets matching
the source positions and size. It also adjusts body indent, line spacing, and
vertical position. Logos, line, title, and body remain native editable objects.

Native readback at revision `mFFs3B0UYqh35w` confirms 12 page elements, all
seven list items, the title/body font sizes, and a 9 pt speaker-note placeholder.
The fresh full Google export has 123 pages, 6,796,125 bytes, SHA256
`21a0e215355c7d6338bbf9cb6bbfdf5fdc946a7ab73c97029d7c29a9b81cef6a`. Its
page 108 was rendered directly and visually compared with exact Fall PDF page
37 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`);
the title, list text, bullet placement/size, line spacing, logos, and title rule
match. The full `pdftoppm` pass stopped before finishing all 123 page images;
the complete Google PDF was saved and page 108 was rendered directly. The
[Round 151 review map](batch-02-round151-slide37-review.csv) records evidence.
This is a page-level check; full-batch review and acceptance remain open.

The reusable native request generator is
[`repair_batch02_round151_slide37_native.py`](../repair_batch02_round151_slide37_native.py).
It emits the source font, text geometry, and editable bullet-shape operations;
apply its revision-guarded request to the same live WIP only after a fresh read.

## Round 150 — Triangle Example poster resize, output 275 / WIP page 84

The editable poster image `p72_i1392` was undersized compared with exact Fall
PDF page 32. Native readback before the repair confirmed the existing image was
editable. Its bounds were resized and repositioned in place to match the source
poster region; no other page objects changed. The fresh Google export has 123
pages, 6,795,579 bytes, SHA256
`fbc148d8d0c57d48abbcc5a7a1a717807f66b6bea6f390dd07255a31d3881682`. The
full-deck renderer stopped before completing all PNGs, but page 84 was rendered
directly and visually checked against exact Fall PDF page 32. The poster now
matches the source's top-right size and placement while remaining an editable
native image. Native readback confirms slide `p72` still has the original text,
code, line, and image elements. The [Round 150 review map](batch-02-round150-poster-review.csv) records the page-level result. Full-deck
source review and Batch 2 acceptance remain open.

## Round 149 — source/build alignment check for output 298

Candidate output 298 maps to Input Space PDF page 36 / Keynote slide 37 and is
already represented at WIP page 107 as native slide `p76`. Native readback at
revision `T3tvF-P-3lBXjw` confirms the editable title, two-row source table,
line/images, and four editable triangle example values. WIP page 108 (`p77`)
contains the seven-value examples list from the following Keynote slide / Fall
PDF page 37. The available exact Fall PDF page 36 shows the table but omits the
four example values present on native WIP page 107. The source Keynote build
sequence also contains those values. This is a source-revision discrepancy;
do not remove or flatten the native objects until an exact-revision visual
reference resolves it.

A full-deck PDF export of `04-408st-input-space-partitioning.key` is now listed
in [`MANUALLYCONVERT.md`](../../MANUALLYCONVERT.md). The authorized local
`libreoffice --headless --convert-to pdf` attempt produced no PDF. The [R149
review record](batch-02-round149-slide36-review.csv) records the native page and
discrepancy. Continue independent Batch 2 review while this complete-deck
reference is obtained.

## Round 148 — Input Space PDF page 35 / Keynote slide 36 / outputs 295–297

The three-state source group was repaired in the small Google Slides pilot
[`CS408 Batch 2 R148 - Input Space slide 35 states 295-297 - Pilot`](https://docs.google.com/presentation/d/1v1gm9QsaSK8j7glFkWmZiGEy4juO7KGcLOw4RwC-dLE)
and integrated into the same root WIP in place. The root presentation now has
123 slides at revision `T3tvF-P-3lBXjw`. Native readback confirms positions
104–106 contain the three ordered states with editable text/table objects;
position 107 is the next source slide. The repaired table uses Source Sans Pro
28 pt, except the source's 24 pt `Equalateral` cell, and bold labels remain
intact. The pilot's three-page PDF (76,361 bytes, SHA256
`3ab29190adbd13a3ccad1bc09708ee43b6081955b21e99be939387311593e1b1`) and all
three integrated states were inspected against exact Fall PDF page 35. The
fresh full-WIP Google PDF has 123 pages, 6,795,588 bytes, SHA256
`aa1e76638a70e5e9b03f9fea0a0ea6b51ef2b0015a3ef1e6663609c3d9379b4b`; pages
104–107 were rendered and checked for state order and continuity into the
following slide. The source map identifies PPTX table frame 1418 and text shape
1412. Code styling remains separate. The compact `get_presentation` response
used for this historical check omitted notes-page metadata. A later
single-slide `get_slide` read showed `slideProperties.notesPage`; the Round 148
note runs can be verified by a follow-up `get_slide` audit, but that historical
round did not perform it.
The [Round 148 review map](batch-02-round148-slide35-review.csv) records the
source/build and WIP page mapping. This does not complete the full-batch review.

See the [Round 148 conversion notes](../SLIDE_CONVERSION.md#round-148--input-space-pdf-page-35-three-state-repair-and-wip-integration).

## Round 147 — Input Space slide 34 / outputs 285–294

The same root WIP now has 121 slides at revision `mkRLjum1T1SkRw`. The fresh
Round 147 Google PDF has 121 pages, 6,787,638 bytes, SHA256
`81a2cb4474340711f95bebe85fc38697e58492aed5e4dfc726c4969addefdfb2`. Ten
cumulative states for source slide 34 occupy WIP positions 94–103; position
104 is Fall PDF page 35 / Keynote slide 36. Full-WIP pages 94–104 were rendered
at 120 dpi and inspected against exact Fall PDF pages 34–35. The final state
retains the editable title/body, triangle pictures, line, and populated table.
The R147 pilot export is ten pages (81,217 bytes, SHA256
`2b7d85dc310f476f4d4c1a67d7405f8b94e3b2ce42f5f91072d4b6af6772cc1f`); the
full export contact sheet and final state were also checked.

The source mapping specifies seven paragraph reveals followed by three
cumulative table-row reveals. The source table repair fills table object 1403
with all 15 editable cell values and measured geometry before expansion. The
pilot's imported text needed Source Sans Pro 67 pt title / 36 pt body and 28 pt
table text. A family-only font update cleared some bold flags, so targeted
source bold ranges were restored separately while retaining color. Correcting
paragraph indents to 21.25 pt (outer paragraphs) and 37.28 pt (nested X/Y/Z),
then widening the body by 10 pt and moving it up 7 pt, restored source wraps
without shrinking text. The root WIP slide p74 already had the earlier Round
71 font/indent/geometry repairs, so those were inherited by the native copies.

Round 147 duplicates the full editable p74 slide in reverse state order,
trims later paragraphs, removes the table in states 1–7, deletes the final one
or two rows in states 8–9, and removes bullets only from the empty terminal
paragraphs left by trimming. The [request generator](../repair_batch02_round147_slide34_native.py)
records the native operation batch. The compact `get_presentation` response used in this historical review omitted
notes pages; the note body was copied by `duplicateObject`, but that round did
not verify native 9 pt runs. A current follow-up audit can use `get_slide`,
which exposes `slideProperties.notesPage`. The counts and open work in this
Round 147 snapshot were later superseded; use the Round 177 checkpoint at the
top of this diagnostic and the current queue in PLAN.md.

See the [R147 review map](batch-02-round147-slide34-review.csv) and the
[Round 147 conversion notes](../SLIDE_CONVERSION.md#round-147--input-space-slide-34-build-integration).

**Historical-entry note:** Every section below Round 154 records the state at
its own round. Earlier instructions and WIP counts are superseded by the
current Round 257 checkpoint above and ordered queue in PLAN.md.

## Round 146 — Input Space slide 33 / outputs 276–284

The prior Round 146 full PDF had 112 pages at revision `4xJUygeFKCGLpA`; the
nine ordered source-slide-33 states occupied positions 85–93 and page 94 was
checked against source page 34. That checkpoint was superseded when Round 147
replaced the static page 94 with the complete ten-state source slide 34 build.
The [R146 review map](batch-02-round146-slide33-review.csv) preserves its
repair and source evidence.

Batch 1 is accepted. Batch 2 is active and not accepted. Continue through all
16 batches in order; pilots and partial batches are progress, not completion.

## Round 131 — Input Space slide 26 / output 254

The one-slide pilot is
[`CS408 Batch 2 R131 - Input Space slide 26 output 254 - Pilot`](https://docs.google.com/presentation/d/1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to/edit),
ID `1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to`, in `Pilots`, final
revision `HfUgJBFxEz2gJw`. Drive metadata confirms the expected pilot parent.
The native readback has one slide, 17 editable page elements, and no image
elements. The exact Fall PDF page 26 shows the angled blue callout covering
part of two body lines; retain that source composition. The imported body box
was proportionally too narrow for the Google page dimensions, so widening its
native scaleX to 4.023 (about 13.2 in while preserving x/y/height) restores
source-like wrapping and places the final bullet above the diagram. The white
outlined word “one” imported invisibly; dark-gray editable text is the
readable approximation because Slides does not retain the source outline
effect. The local note part is 9 pt; the compact `get_presentation` response
used in this round omitted notes. This round did not perform native note
readback; the current `get_slide` route exposes `slideProperties.notesPage`
for a follow-up audit.

The fresh one-page Google PDF is 55,587 bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`; it was
visually inspected against exact Fall PDF page 26. See the [R131 review map](batch-02-round131-slide26-review.csv). This is pilot evidence only. Apply
the native geometry and color repairs to output 254 in the same root WIP after
checking its live revision, then verify the slide in a fresh full-deck export.

## Round 132 — Input Space slide 27 / output 255

The one-slide pilot is
[`CS408 Batch 2 R132 - Input Space slide 27 output 255 - Pilot`](https://docs.google.com/presentation/d/1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo/edit),
ID `1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo`, in `Pilots`, final
revision `mWrVeq4gyHlILA`. Metadata confirms the correct pilot parent. Native
readback confirms one slide, 17 editable page elements, zero image elements,
and the repaired body transform. Widening the body to scaleX 4.023 (about
13.2 in) restores source-like wraps and places the final bullet above the
diagram. Keep the source's overlap between the angled callout and the first
two bullet lines. Dark-gray editable text replaces the invisible imported
white outline on “one”; Google Slides does not retain that outline effect.
The local PPTX notes part is 9 pt. The compact `get_presentation` response
used in this pilot omitted notes, so this historical pilot did not verify the
native note runs. A follow-up `get_slide` read exposes `slideProperties.notesPage`.

The fresh one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; it was
visually inspected against exact Fall PDF page 27. See the [R132 review map](batch-02-round132-slide27-review.csv). Pilot evidence only. Apply the native
body-width and color changes to output 255 in the same root WIP after reading
its live revision; continue at output 256 / Input Space slide 28.

## Round 133 — Input Space slide 28 / outputs 256–259

The exact Fall PDF page 28 shows four cumulative states: the first bullet,
then the second bullet, then the third bullet, and finally the completed
editable table. The native pilot readback confirms four slides in order, with
the 3×4 table absent in states 1–3 and present/populated in state 4. There are
no image elements.

The current expanded candidate had an empty editable table frame on output
259. The tracked
[`repair_batch02_inputspace_slide28_table.py`](../repair_batch02_inputspace_slide28_table.py)
reuses the table map's 12 cell texts/styles and measured geometry; it patches
only table object 1375 on output 259, preserving the 356-slide package order
and passing ZIP CRC and table-text readback. The repaired local candidate was
imported into the four-slide pilot
[`CS408 Batch 2 R133 - Input Space slide 28 outputs 256-259 - Repaired pilot`](https://docs.google.com/presentation/d/1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM/edit),
ID `1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM`, in `Pilots`. Native
readback at revision `J8RRYzkGi3f7-A` confirms the build order, 17 native
elements over four slides, the populated 3×4 table on state 4, and zero image
elements. The local notes part has four 9 pt runs on the final state.

Native font updates restored Source Sans Pro on the title, body, and table.
Readback caught that these updates cleared bold from “creativity”, “domain”,
“Interface-based partitioning”, “types”, and the table header/first column.
A single consolidated bold-range repair is prepared. Google Slides returned
`WriteRequestsPerMinutePerProject` 429 twice for it. The second readback showed
revision `J8RRYzkGi3f7-A` unchanged, confirming neither attempted write applied.
Wait for quota recovery, retry once with that fresh revision, verify bold
ranges, then export and inspect the four-page Google PDF against the exact
Fall PDF and decoded build order. No final PDF review is claimed yet.

See the [R133 review map](batch-02-round133-slide28-review.csv). The full
root WIP remains the earlier 92-slide deck; integrate the local table repair
and native font/emphasis repairs after completing the slide source review and
rechecking that WIP's current metadata/revision.

## Source group and maps

Batch 2 covers the complete Fall 2026 Test Anatomy deck and the complete Fall
2026 Input Space Partitioning deck. The source maps contain 38 unskipped Test
Anatomy nodes and 52 unskipped Input Space nodes. One newer Test Anatomy
Keynote slide has no corresponding page in the September PDF. Preserve it in
the candidate and document that comparison-reference gap; do not invent an
exact PDF match. Input Space's five skipped show-tree nodes remain excluded.

Durable source, build-sequence, and object-crosswalk files:

- [`batch-02-inputs.json`](batch-02-inputs.json)
- [`batch-02-expanded-slide-map.csv`](batch-02-expanded-slide-map.csv)
- [`batch-02-test-anatomy-page-map.csv`](batch-02-test-anatomy-page-map.csv)
- [`batch-02-input-space-page-map.csv`](batch-02-input-space-page-map.csv)
- [`batch-02-test-anatomy-build-sequences.csv`](batch-02-test-anatomy-build-sequences.csv)
- [`batch-02-input-space-build-sequences.csv`](batch-02-input-space-build-sequences.csv)
- [`batch-02-source-node-audit.csv`](batch-02-source-node-audit.csv)
- [`batch-02-test-anatomy-build-object-crosswalk.csv`](batch-02-test-anatomy-build-object-crosswalk.csv)
- [`batch-02-input-space-build-object-crosswalk.csv`](batch-02-input-space-build-object-crosswalk.csv)
- [`batch-02-input-space-table-map.csv`](batch-02-input-space-table-map.csv)
- [`batch-02-round109-slide08-builds-review.csv`](batch-02-round109-slide08-builds-review.csv)
- [`batch-02-round112-slide09-review.csv`](batch-02-round112-slide09-review.csv)
- [`batch-02-round113-slide10-review.csv`](batch-02-round113-slide10-review.csv)
- [`batch-02-round120-slide18-review.csv`](batch-02-round120-slide18-review.csv)
- [`batch-02-round131-slide26-review.csv`](batch-02-round131-slide26-review.csv)
- [`batch-02-round132-slide27-review.csv`](batch-02-round132-slide27-review.csv)
- [`batch-02-round133-slide28-review.csv`](batch-02-round133-slide28-review.csv)
- [`repair_batch02_inputspace_slide28_table.py`](../repair_batch02_inputspace_slide28_table.py)
- [`repair_batch02_inputspace_slide18.py`](../repair_batch02_inputspace_slide18.py)
- [`repair_batch02_inputspace_slide18_native.py`](../repair_batch02_inputspace_slide18_native.py)
- [`repair_batch02_inputspace_slide08_builds.py`](../repair_batch02_inputspace_slide08_builds.py)
- [`repair_batch02_inputspace_tables.py`](../repair_batch02_inputspace_tables.py)

The initial 92-slide local static candidate has two dividers, 38 Test Anatomy
source slides, and 52 Input Space source slides. It includes source repairs
for Input Space slides 2, 3, and 8, mapped to outputs 42, 43, and 48. The full
native 92-slide WIP is in the project root as
[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, current revision
`l-oeZoiXRn3Mfg`. Live metadata confirms the exact title
`CS408 Batch 2 - WIP - needs fixes`, the project-root parent, and 92 ordered
slide IDs. All full-batch WIPs use `CS408 Batch <n> - WIP - needs fixes` and
are renamed in place only after acceptance; do not create duplicate full-batch
decks.

The Round 92 manifest classifies all 17 Test Anatomy build slides: 15 expand
to 83 cumulative states and two single-event builds remain static. It also
classifies all 38 selected, unskipped Input Space build-bearing slides: 29
meaningful sequences expand into 225 cumulative states and nine remain complete
static slides. The separate source-order 35 show-tree node is explicitly
skipped and excluded. The 356-slide Round 97 candidate and map contain 308
build-state rows, 46 other source-slide rows, and two divider rows. All 356
slides carry 9 pt note metadata. The 85 Test Anatomy build targets and all 238
selected Input Space targets resolve in the crosswalks.

Slide 8 is three cumulative states: editable portrait picture 433, then text
shapes 431 and 432, at candidate outputs 167–169. Slide 22 remains ten states
at outputs 215–224; its three LineDrawForLine targets map to editable purple
partition lines 806–808 within 0.02 pt. Newly classified Input Space states
include source slide 11 at outputs 180–197, slide 15 at 210–211, slide 17 at
217–224, and slide 36 at 295–297. Slide 32 has a movie-start event, but the
Keynote bundle contains poster PNG assets and no playable movie file or PPTX
video relationship; preserve it as one static poster composite at output 275
and do not create artificial reveal copies.

The tracked local PPTX table repair now restores 21 editable table frames with
all 312 mapped cells. Crosswalk repair also resolves the seven prior unmatched
selected targets. For slide 11, the group/table/data objects map to group 461,
table 460, and shapes 473–486; the repeated `b3` labels were distinguished by
their exact bounds. Slide 15's red line events map to shapes 624 and 625.
Slide 17 maps its portrait, text, progressive table, and Key Idea objects to
picture 643, shape 645, table 641, and shape 647. Other resolved static targets
include slide 29/table 1379, slide 36/table 1418 and text 1412, slide 37/shape
1426, and slide 49/shape 1571. Exact entries are in the tracked crosswalk.

The rebuildable PPTX candidate and local renders stay under ignored
`out/.build/batch-02/`. The current 356-row output map is tracked as
[`batch-02-expanded-slide-map.csv`](batch-02-expanded-slide-map.csv); it links
each output to its source/build state and attaches the latest available pilot
review record, while clearly marking full-WIP review as pending. The tracked
manifest, crosswalks, repair scripts, map, and diagnostic make the decisions
reproducible. The latest
[`audit_keynote_build_objects.py`](../audit_keynote_build_objects.py) uses
Keynote chunk order as playback order; `slide_build_order` is not playback
order.

Round 103's tracked [global overlay repair](../repair_batch02_test_anatomy_global_overlay.py)
removes the copied “When to stop testing? How much testing is necessary?”
object wherever it appears in the expanded Test Anatomy deck. Text extraction
confirms that the exact 37-page Fall PDF contains no such prompt; the expanded
candidate contained 59 copies. The repair also blends the repeated full-slide
anatomy image to 15% against white and moves its 30 picture placements behind
the editable foreground. The 356-slide package passes CRC and slide-count
checks, and no prompt remains. The durable [Round 103 output review map](batch-02-round103-overlay-review.csv)
identifies every changed output and the six representative Google pilot pages.

The seven-slide Google pilot is in `Pilots`, ID
`1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, at revision
`g8ZEv-MWfeslXg`. Native readback confirms seven ordered slides, the generated
divider, editable foreground text, six retained image objects, and no stale
prompt. All seven Google PDF pages were inspected; the PDF is 521,902 bytes,
SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`.
The exact source page 31 has the same picture-over-bullets composition visible
in pilot page 5; the local repair preserves it. This is representative pilot
evidence only. The full 356-slide candidate still needs source-by-source visual
review and reconciliation into the existing 92-slide project-root WIP.

## Round 104 — Input Space cover title and gradient repair

Contact-sheet follow-up exposed a broken title stack on output 109 (Input Space
source slide 1 / exact Fall PDF page 1): the photo and opaque gradient covered
the editable title, its brown panel fill was missing, and the substituted wide
font wrapped the final word into a third line. The tracked
[`repair_batch02_inputspace_cover.py`](../repair_batch02_inputspace_cover.py)
restores the title box's editable `#805540` panel at 76% opacity, puts the
title above the photo and gradient but below the separate lower panel, uses
the source Bebas Neue face at 97 pt, and makes both gradient stops 50%
transparent. It adds one small exact-source PDF crop for the text-free photo
region missing at the left between the two editable panels. The title, photo,
panels, gradient, and cropped photo picture remain separate objects. The repair is listed in
[`batch-02-round104-cover-review.csv`](batch-02-round104-cover-review.csv).

The R104 package retains 356 slides and passes ZIP CRC/slide-count checks. Its
356-page local PDF is 35,669,884 bytes, SHA256
`7a1c0eac0f187898c7910176b2e042bb65f54de67247489daf66072d1e430a2b`. Output
109 was compared with the exact Fall PDF. Some photo-only region coverage was
restored using a cropped source-PDF picture while editable text/panels stay
separate. LibreOffice substitutes for Bebas Neue, so the local font preview is
not decisive. The one-slide Google pilot is ID
`1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`; native readback confirms the
editable title is Bebas Neue 97 pt and the cropped photo picture exists. The
fresh Google PDF is one page, 462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`, and was
visually inspected against exact Fall PDF page 1. Title, panel, lower callout,
and photo coverage are present. No R104 full-WIP write has occurred. Continue
the full source review, then reconcile R104 into the same root WIP.

## Round 105 — Input Space slide 3 build and legend import repair

Expanded outputs 111–161 are the 51 cumulative states of Input Space source
slide 3 / exact Fall PDF page 3. A local contact sheet confirmed the agenda
reveals before the diagram and the final graph contains the complete legend,
expected-final-state region, nodes, and arrow overlay. The source page's
editable Source Sans Pro 14 pt legend labels were imported as Arial, causing
“Intermediate States,” “Unreachable States,” and “Expected Final States” to
wrap. A one-slide pilot of final state 51, ID
`19jO_l-W33pi1MeOmxzllkNZNXfTHF6Qc__5WtALJgos`, revision
`cflJSEUQkG66fg`, confirms a native text-style repair to Source Sans Pro 14 pt
on the seven existing label shapes. The fresh one-page Google PDF is 91,461
bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`; all
labels are single-line and match the exact Fall PDF page 3. Native readback
confirms the seven editable text runs retain 14 pt Source Sans Pro.

Apply those seven revision-guarded text-style updates to every one of the 51
slides after reconciliation into the full WIP; preserve the source geometry,
editable text, nodes, and diagram. The durable review row is
[`batch-02-round105-slide03-review.csv`](batch-02-round105-slide03-review.csv).

## Round 106 — Input Space slide 4 blank-bullet cleanup

Candidate output 162 is Input Space source slide 4 / exact Fall PDF page 4.
The editable agenda body contained four whitespace-only paragraphs between
visible agenda content. The tracked repair
[`repair_batch02_inputspace_slide04_empty_bullets.py`](../repair_batch02_inputspace_slide04_empty_bullets.py)
removes only those four empty paragraphs, preserving all six visible agenda
paragraphs and their formatting. It asserts the exact source text, 356-slide
order, 1,702 package parts, and ZIP integrity. The repaired local candidate
passed those structural checks.

The one-slide Google pilot `1OY36zDEZyXSsCzUuyzudZ0Qzi48oBYUdY7kVDOUOMkY`
(revision `mUCWbBi1dqDDOg`) has Drive metadata confirming native Slides MIME
and parent folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj` (`Pilots`). Native
readback confirms six meaningful body paragraphs and no empty bullet paragraphs. Its fresh one-page Google PDF is 38,206 bytes, SHA256
`d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`, and was
visually inspected against exact Fall page 4. The text and bullets remain
editable. This is a verified small pilot; output 162 is not yet integrated
into the full native WIP. The review map is
[`batch-02-round106-slide04-review.csv`](batch-02-round106-slide04-review.csv).

After rebuilding the candidate, retain the R106 cleanup, reconcile the
candidate into the same root WIP, then verify output 162 in the fresh full
Google export. Continue source-by-source review of all 356 candidate slides.

## Round 108 — Input Space slide 7 continuation and font repair

Outputs 165–166 are the two cumulative builds of Input Space source slide 7 /
exact Fall PDF page 7. The two-slide Round 107 import pilot exposed a real
Google overprint: the continued sentence appeared in a second text box over the
first sentence. The source candidate's final state had the same two editable
shapes, with shape 424 starting at the top of the bubble instead of continuing
at the end of shape 423.

The tracked repair
[`repair_batch02_inputspace_slide07_build_text.py`](../repair_batch02_inputspace_slide07_build_text.py)
merges the first continuation paragraph into the existing editable sentence
shape on output 166, preserves the orange “Saturday” run and remaining styled
paragraphs, and removes only the overlapping continuation shape. It retains
the first state unchanged and checks the exact four paragraph strings, 356
slide order, 1,702 package parts, and ZIP CRC. The rebuilt package passes those
checks.

The fixed two-slide Google pilot is
[`CS408 Batch 2 Round 108 Input Space Slide 7 Merged Text Pilot`](https://docs.google.com/presentation/d/1sqYUa-YzZ-9JffAPds556x3KFXPy55UdsNn4YcZvrSk/edit),
ID `1sqYUa-YzZ-9JffAPds556x3KFXPy55UdsNn4YcZvrSk`, revision
`5PyEzdWK6PDDmA`. Drive metadata confirms native Slides MIME and exact parent
`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj` (`Pilots`). Native readback preserves the
sentence at 36 pt Source Sans Pro and code at 29 pt Source Code Pro; the
speaker notes remain intact. Google initially substituted Arial for Source
Sans Pro, causing “tests” to wrap onto an extra line. A native family update to
Source Sans Pro on the narrative text ranges of both states restores the exact
source line breaks. The fresh two-page Google PDF is 240,106 bytes, SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`; both
pages were visually checked against exact Fall page 7. The source map is
[`batch-02-round108-slide07-review.csv`](batch-02-round108-slide07-review.csv).

This repair is pilot-verified, not integrated into the 92-slide root WIP. When
reconciling the full candidate, carry the local text merge into output 166,
then make the two native Source Sans Pro updates after import and verify both
builds in the full Google PDF. Round 109 reviewed outputs 167–169; see below.

## Round 109 — Input Space slide 8 three-state build repair

Candidate outputs 167–169 are the three ordered states of Input Space source
slide 8 / exact Fall PDF page 8. The original imported poster was a full photo
rectangle instead of the source-clipped portrait; in the final reveal, the
editable sentence in shape 431 and continuation in shape 432 overprinted.
Tracked [`repair_batch02_inputspace_slide08_builds.py`](../repair_batch02_inputspace_slide08_builds.py)
replaces picture 433 on all three states with the exact clipped portrait
object from the Fall PDF and merges the final state's continuation into the
existing editable text box. The script checks text order, the 356-slide
sequence, package relationships, and ZIP integrity.

The three-slide Google pilot is
[`CS408 Batch 2 Round 109 Input Space Slide 8 Build Pilot`](https://docs.google.com/presentation/d/1TqAuCK7NSe0BF6egGV_St6n_yG83u27xGP89iMX312A/edit),
ID `1TqAuCK7NSe0BF6egGV_St6n_yG83u27xGP89iMX312A`. Metadata confirms its
native Slides type and exact `Pilots` parent. The first import substituted
Arial for Source Sans Pro, making output 168 overflow the speech bubble. A
revision-guarded native update restored Source Sans Pro 36 pt on the narrative
ranges of outputs 168–169; Source Code Pro code remains editable. A fresh
three-page Google PDF (459,132 bytes, SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`) confirms
the three-state order, corrected portrait, and final text layout. All pages
were inspected against exact Fall PDF page 8. This is pilot evidence, not a
full-WIP change. Carry the portrait/text repair and two native font updates
into the 356-slide candidate and existing root WIP. See the
[`Round 109 review row`](batch-02-round109-slide08-builds-review.csv).

## Round 112 — Input Space slide 9 nine-state arrow repair

Candidate outputs 170–178 are all nine ordered states of Input Space source
slide 9 / exact Fall PDF page 9. The tracked
[`repair_batch02_inputspace_slide09_build_arrows.py`](../repair_batch02_inputspace_slide09_build_arrows.py)
restores editable custom paths 438 on outputs 174–178 and 443 on outputs
176–178, with source bounds and path directions that put arrowheads at “Choose”
and “block” in Step 2. Google maps DrawingML `tailEnd` to the path endpoint;
reversing each source path makes its arrow point out of the callout box, matching
the Fall source.

The nine-slide Google pilot is
[`CS408 Batch 2 Round 112 Input Space Slide 9 Build Pilot`](https://docs.google.com/presentation/d/1_dMJAMLIlLdruTcywlEJRLdN7FsMsmVnT6tJgjVZX6c/edit),
ID `1_dMJAMLIlLdruTcywlEJRLdN7FsMsmVnT6tJgjVZX6c`. Metadata confirms it is a
native Slides file in `Pilots`; native readback at revision `g43vHpzaBTi7Lg`
confirms nine ordered slides, editable arrow objects, and 9 pt speaker notes
on every slide. The fresh nine-page Google PDF is 65,218 bytes, SHA256
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. All nine
pages were inspected; states and arrow targets match exact Fall PDF page 9.
This remains pilot evidence. Apply the tracked path repair to the full
candidate/WIP and verify outputs 170–178 in the full Google export. See the
[`R112 review row`](batch-02-round112-slide09-review.csv).

Round 113 has since reviewed output 179 / Input Space slide 10; see its section
below. Round 114 has since reviewed outputs 198–202 / Input Space slide 12.

## Round 113 — Input Space slide 10 Key Idea wrap repair

Candidate output 179 is the single static state of Input Space source slide 10
/ exact Fall PDF page 10. The rotated Key Idea banner intentionally overlaps
the underlying paragraph and arrows in the source; preserve that geometry and
keep its text and the surrounding callouts editable. Native Google import
changed the mixed-style Key Idea wrap. The tracked
[`repair_batch02_inputspace_slide10_keyidea.py`](../repair_batch02_inputspace_slide10_keyidea.py)
emits revision-guarded native update requests that restore Source Sans Pro
32 pt and the source's three-line wrap while preserving bold, underline, and
color runs. Supply the live Key Idea object ID from native readback.

The one-slide Google pilot is
[`CS408 Batch 2 Round 113 Input Space Slide 10 Pilot`](https://docs.google.com/presentation/d/1B6cghAl8N6D6yDqCrwws13PouqwLSNDPpzBn9e2QP8E/edit),
ID `1B6cghAl8N6D6yDqCrwws13PouqwLSNDPpzBn9e2QP8E`. Metadata confirms it is a
native Slides file in `Pilots`; native readback at revision `tblO3qf17SUS-A`
confirms the 32 pt Source Sans Pro runs, preserved emphasis, 12 slide elements,
and 9 pt notes. Its final one-page Google PDF is 61,506 bytes, SHA256
`310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`. The page
was visually compared with exact Fall PDF page 10. This remains pilot evidence;
apply the request generator to the full WIP using its live object ID and verify
output 179 in the full Google PDF. See the
[`R113 review row`](batch-02-round113-slide10-review.csv).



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
generator](../repair_batch02_inputspace_slide12_build_groups.py) and
[review map](batch-02-round114-slide12-review.csv).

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
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](../repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](batch-02-round115-slide13-review.csv).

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
See the [R116 repair generator](../repair_batch02_inputspace_slide14_table_examples.py) and [review
map](batch-02-round116-slide14-review.csv).

Historical Round 117 rechecked outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. At that checkpoint the pilot revision was `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. The R117 full-WIP work was later completed
and passed in Round 180; use that current record above. See the [R117 review
map](batch-02-round117-slide15-review.csv) for the retained pilot evidence.

## Historical Round 118 — Input Space slide 16 pilot, outputs 212–216

The five cumulative states were regenerated from the 356-slide R118 candidate
and compared page by page with exact Fall PDF page 16. The first four states
reveal the four text paragraphs; the fifth adds the Key Idea. The source build
map now hides both editable Key Idea background shape 636 and text shape 637 in
states 1–4. This prevents the empty pale-blue panel from covering the earlier
text/table states.

A five-slide Google pilot in `Pilots` (ID
`1e2VlZeTSbTSEnBRSA_-8D1VPBQBysj27CXiAgFADtd0`) was repaired in place.
Revision-guarded native edits remove the panel only from states 1–4 and set the
final editable text shape to Source Sans Pro 36 pt. The source's bold, blue,
and green runs were read back and restored; the final Google PDF now wraps at
the same three line endings as the exact Fall source. Readback confirms five
ordered slides, the panel only on state 5, and native 9 pt notes. The PDF has
five pages, 283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. All five
pages were visually inspected. This remains pilot evidence; at that checkpoint
the 92-slide root WIP was unchanged. The five outputs still need integration
into the current 203-slide WIP and a fresh full-deck export review. See the
[R118 review map](batch-02-round118-slide16-review.csv).

This next pointer was current in the Round 118 era and has been superseded.
Round 121 reviewed outputs 226–231 in a pilot. Full-WIP integration and
focused review later completed for outputs 180–231 through Rounds 174–184.
The active queue above resumes at output 232; full-deck comparison and Batch 2
acceptance remain open.

The latest full Google PDF is Round 74 at revision
`l-oeZoiXRn3Mfg`: 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, in
`out/.build/batch-02/full-wip-google-round74-table-header-repair/`. It confirms
Fresh Drive metadata and native readback on 2026-11-30 04:10 Indianapolis
confirm the same exact-title root WIP, parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`,
92 slides, and revision `l-oeZoiXRn3Mfg`; no WIP write occurred.

## Round 119 / 120 — Input Space slide 18 portrait, table, and native layout

Output 225 is the one-state Input Space source slide 18. A source comparison
with exact Fall PDF page 18 exposed an empty 4×5 table and a flipped
promotional-poster image in the portrait slot. The tracked local repair
`repair_batch02_inputspace_slide18.py` fills all 20 editable table cells,
rebuilds the source row/column geometry, and replaces only the portrait region
with a crop from the exact Fall PDF. The full 356-slide R119 candidate and
pruned one-slide package pass ZIP checks; all 356 candidate notes parts have
explicit 9 pt runs.

The one-slide native Google pilot is `CS408 Batch 2 R120 - Input Space slide
18 - Pilot`, ID `1RIJlRLfK4Jd_vFNV-IRcAoULDr7OEx96mqrqe3HIm0E`, in `Pilots`.
Native edits restore Source Sans Pro for title/body/table/banner, Source Code
Pro for code, centered/middle table cells, the source emphasis, 24 pt for the
long `descending` cell so it stays on one line, and an 8.4-degree banner
rotation. The source portrait crop is recreated last to place it above the
imported overlays. Current native readback at revision `mRgGuznJ29rAxg`
confirms all 20 exact cell values, editable text/table/image objects, and a 9
pt speaker note. The final one-page Google PDF is 51,653 bytes, SHA256
`33517f5e5dde253c7bc5a881fe7af752f8105433b0d987374e427b90f97268d`; its page
was inspected against exact Fall page 18. See the [R120 review map](batch-02-round120-slide18-review.csv) and [native request generator](../repair_batch02_inputspace_slide18_native.py).

This is pilot evidence only. The 92-slide root WIP remains unreconciled; no
full-batch write or fresh full-deck PDF occurred. Continue source review at
output 232 / Input Space slide 20, then integrate all reviewed source/build
repairs into that same WIP and verify the complete Google export.

The Round 74 PDF confirms
the exact Fall portrait crop and source placement on outputs 51, 53, and 54,
the Round 72 text/formula repairs on outputs 74 and 84, and Round 73 table
headers on outputs 84 and 86. All 92 pages were rendered at 120 dpi; after the
helper's 30-second wait stopped at page 43, the remainder was rendered locally
in bounded chunks from the same PDF.

Round 97 made no full-WIP write or fresh full-deck export. The existing native
Google WIP remains the 92-slide presentation at the last fully logged revision
shown above; current Drive metadata/readback confirms its exact title,
project-root parent, and 92 ordered slide IDs. Re-read its exact metadata and
revision before a write. Its Round 74 PDF is the latest full Google evidence.
Output pages 2–3 were repaired in place and visually inspected against exact
Fall PDF pages 1–2. Page 2's cover banner is restored; page 3's two blank
bullet paragraphs are gone, its HW1 line is 33 pt, and the neighboring 37 pt
attendance text is preserved. This is targeted review; the complete post-build
page-by-page review remains open.

## Verified page 8 repair

Input Space source slide 8 is candidate output 48 and Fall PDF page 8. The
original PPTX import substituted a rectangular poster image for the source's
clipped portrait and split “on Monday” from the next phrase in overlapping
editable text boxes.

The reproducible source repair is
[`repair_batch02_inputspace_page8_portrait.py`](../repair_batch02_inputspace_page8_portrait.py).
It extracts exact Fall PDF SVG image `#image11` together with its clip paths
and replaces only picture shape `433` with a transparent PNG. It repairs the
sentence order using the existing editable shapes `431` and `432`, retains
the green `Monday`, restores Source Sans Pro, and fits the text boxes and code
indent to the PDF. Source Code Pro code remains separate and editable.

The successful local-source import is the small
[Round 3 pilot](https://docs.google.com/presentation/d/1s_B6Y57KTJDqoAamm9EdJap0gzzqEp3basdQ6x_PdR0/edit)
in `Pilots`, presentation ID
`1s_B6Y57KTJDqoAamm9EdJap0gzzqEp3basdQ6x_PdR0`. Its latest native revision
is `AzvqEQt6OYJ91A`. Native readback confirmed the ordered phrase
“I’m going to need you to come in / on Monday and write some tests / for this
function:”, editable text shapes, Source Sans Pro 36 pt narrative, Source Code
Pro 27/30 pt code, the method indentation, and a separate editable image
object. The picture is not a flattened slide.

Google imported the local Source Sans Pro typeface as Arial despite a full
font-family name in the PPTX. A revision-guarded native Slides style update
restored Source Sans Pro; native paragraph updates restored spacing that the
PPTX import omitted. The final fresh Google PDF is one page, 313,545 bytes,
SHA256 `29531938f3f3ddd8bde6cb9e4f82664bca79e21b89f7ae79915689a4a38840a6`.
It is in ignored
`out/.build/batch-02/pilots/google-render-page8-portrait-round3-native-font-repair/`.
Text-box coordinates measured from the Google PDF match the Fall page within
about two points; the portrait crop matches the exact source image. Source
font glyph-height metrics differ slightly in the Google PDF even though its
font family and point size are correct.

Round 2 caught a local XML insertion-order error: recomputing the insertion
index after each sibling insertion put “Monday” after “and write some tests.”
The script now captures one insertion index and advances it while inserting
the ordered prefix runs. Round 3 native readback confirmed the corrected
phrase before the final PDF was exported.

This source repair is integrated into the rebuilt 92-slide static candidate.
Repeat the native font correction on the full WIP if Google import substitutes
Arial; the pilot remains small and does not replace the full-batch verification.

## Verified page 2 agenda repair

Input Space source slide 2 is candidate output 42 and exact Fall PDF page 2.
The source PPTX retained all wording and mixed-style runs but had two
whitespace-only bullet paragraphs, empty DrawingML bullet characters, and
three agenda items at the wrong list level and indent. The tracked
[`repair_batch02_inputspace_page2_bullets.py`](../repair_batch02_inputspace_page2_bullets.py)
removes the two empty paragraphs, restores a two-level native bullet list,
sets the source-matched indents, and preserves all text as editable runs.

The source-PPTX repair was imported as a small two-slide pilot (the generated
deck divider plus source slide 2) in `Pilots`:
[page 2 bullet repair pilot](https://docs.google.com/presentation/d/1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0/edit).
Its Drive ID is `1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0`; metadata
confirms native Google Slides MIME type and the `Pilots` parent. Native
readback of slide `p2` at revision `dxUNREHTdb0Gyg` confirms the editable
80 pt Arial title, editable 41 pt heading and 37 pt agenda text, three native
bullets with heading and nested levels, correct run emphasis, and 9 pt notes.
No blank bulleted paragraphs remain. The fresh two-page Google PDF is
47,534 bytes, SHA256
`ca5e9cf25869c1554f942f96dae19026c8c55c489411b4a8d14934310cc38f2c`.
Both pilot pages were inspected; the divider follows the required style and
source slide 2's title, spacing, hierarchy, bullets, and wording visually
match exact Fall PDF page 2.

This source repair is integrated into the rebuilt 92-slide static candidate.
The two-slide pilot remains small; carry any Google import-specific differences
into the full WIP after native readback.

## Verified page 3 graph and agenda repair

Input Space source slide 3 is candidate output 43 and exact Fall PDF page 3.
Its imported custom arrow objects were malformed: all 23 paths became long
straight connectors that left the graph. The tracked
[`repair_batch02_inputspace_page3_graph.py`](../repair_batch02_inputspace_page3_graph.py)
extracts the exact page 3 arrow paths and arrowheads, removes the 23 broken
shapes, and inserts a transparent high-resolution arrow-only overlay at their
original layer. State nodes, legend markers, agenda, and all text remain
editable. This is the smallest reliable image fallback found for the path
geometry; the slide is not flattened.

The same source script removes two whitespace-only bullet paragraphs from the
Game Plan agenda and restores its two-level native bullet structure. It widens
the six internal legend boxes to 120 pt and clears horizontal insets on those
labels and “Expected Final States,” preserving the 14 pt source font. Google
import still required revision-guarded native geometry updates: the six legend
labels were set to 131.65 pt usable box width and the expected-final label to
145 pt. Google import also lost bold on “Last Time” and “Today”; native text
readback and repair restored bold 41 pt Source Sans Pro while preserving
underline. The native repair pilot is
[in `Pilots`](https://docs.google.com/presentation/d/14Y-9j4H1kWMH9viZ7MtkX6hjZm0WL-TonhmVLG9ME5Y/edit),
at revision `gGykbex72iHF7A`. Its fresh two-page Google PDF is 100,642 bytes,
SHA256 `22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`.
Both pages were inspected: the divider follows the project divider standard,
and the graph, curved arrows, labels, bold agenda headings, and state nodes
match exact Fall PDF page 3. The source and native repairs are integrated into
the full WIP and visually confirmed at output page 44.

That earlier evidence concerns the 92-slide static deck. The expanded 51-state
sequence uses outputs 111–161 and is tracked separately in Round 105: its
Google import retains geometry but substitutes Arial for the Source Sans Pro
legend labels, so the seven label families must be restored on every state.

The page 2, page 3, and page 8 source fixes were chained into
`out/.build/batch-02/repaired/input-space-pages2-3-8-repaired.pptx`. The tracked
candidate builder then produced the 92-slide static candidate and map in
`out/.build/batch-02/assembled/`. These are ignored rebuild outputs, not Git
artifacts. Re-run the page 2, page 8, and page 3 repair scripts in that order
before rebuilding; running page 3 directly from the original source would
overwrite the chained page 2/page 8 repairs.

## Verified page 17 portrait and editable-layout pilot

Input Space source slide 17 is represented by eight ordered build states at
Round 94 candidate outputs 217–224. The tracked source repair is
[`repair_batch02_inputspace_page17_portrait.py`](../repair_batch02_inputspace_page17_portrait.py).
It extracts the exact masked portrait object (PDF SVG image `#image5`) from
Fall PDF page 17, preserves its clip-path composition, and replaces only
picture shape 643 on candidate slide position 57. The table, text, and code
remain separate editable objects. The repaired source PPTX is
`out/.build/batch-02/repaired/input-space-page17-portrait-r94-static.pptx`;
the expanded candidate is
`out/.build/batch-02/assembled/batch-02-build-expansion-r94.pptx` with its
356-row map. These are ignored rebuild outputs.

The tracked repair also widens editable body shape 639 to 920 pt at its
original position. The text, table, Key Idea, and code remain separate native
objects; only the clipped portrait is image-backed.

The nine-slide Google pilot, consisting of the source-deck divider and all
eight states, is
[in `Pilots`](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit).
Drive metadata confirms the pilot parent, and native readback confirms nine
ordered slides at revision `1pLsxVTH4MD9DQ`. On the final slide (`p9`), the
native objects are title `p9_i638`, body `p9_i639`, table `p9_i641`, portrait
`p9_i643`, code `p9_i645`, and Key Idea `p9_i647`.

Native repairs restored Source Sans Pro while preserving mixed bold/underline
formatting: 59 pt title, 36 pt body and Key Idea, and the table's original cell
sizes and emphasis (4 rows × 5 columns, 20 editable cells). The body box was
widened from 900 pt to 920 pt at its original x/y position. This removes the
extra wrap on “domain” and moves the “In other words” and final bullet lines
back to their source vertical positions, clearing the code callout. The
portrait no longer covers the table. Native readback confirms 9 pt notes on
all nine slides.

The Key Idea was corrected from 27 pt to 36 pt after source PDF metrics showed
that its intended three-line wrap matched the 36 pt body text. The fresh pilot
PDF after this final style change is 9 pages, 139,266 bytes, SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`, saved at
`out/.build/batch-02/pilots/slide17-google-review-r94-source-size-final/presentation.pdf`.
The final page was visually compared with exact Fall PDF page 17: the Key Idea
wraps to three lines, and the portrait, editable table, body, and code align
with the source. The nine-page pilot contact sheet has also been inspected.
Across the eight ordered states, the table grows by column and the Key Idea
text appears in the final state, consistent with its mapped reveal. The
pale-blue callout panel remains visible before that text reveal, as expected
for its separate static background shape. This pilot does not pass the
full-batch gate.

## Historical pilot-only repair queue (superseded by full-WIP rounds)

The table below preserves pilot findings and original follow-up proposals as
technical history. It is not the active work list: later rounds integrated and
verified many items. Use the current integration queue above, the latest dated
round records, and `out/PLAN.md` for live work.

| Area | Evidence at pilot checkpoint | Follow-up proposed at that checkpoint |
| --- | --- | --- |
| Input Space slide 9 | Round 112 verifies all nine build states at outputs 170–178 against exact Fall PDF page 9. Editable arrow 438 points from the Partition callout to “Choose”; editable arrow 443 points from the Blocks callout to “block.” Native readback confirms the correct reveal states and 9 pt notes; the fresh nine-page Google PDF SHA256 is `3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. | Carry the tracked path repair into the full candidate/WIP and verify all nine outputs in its fresh Google PDF. |
| Input Space slide 10 | Round 113 verifies output 179 against exact Fall PDF page 10. The source's rotated Key Idea overlay and mixed emphasis remain editable; native Source Sans Pro 32 pt restores the exact three-line wrap. The final one-page Google PDF SHA256 is `310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`; notes read back at 9 pt. | Round 175 applied the repair to output 179 and verified it in the full export; see the Round 175 review map. |
| Input Space slide 8 | Round 109 repairs outputs 167–169 using the exact clipped Fall portrait on each state and merges the final overlapping continuation into editable shape 431. Native Source Sans Pro 36 pt fixes output 168 overflow; all three Google PDF pages were inspected against exact Fall page 8. | Carry the portrait and text merge into the full candidate, apply native Source Sans Pro on outputs 168–169 after import, then verify all three states in the fresh full Google PDF. |
| Input Space slide 3 | The 23 malformed imported arrows were replaced by the exact Fall arrow-only overlay. The 51 states map to outputs 111–161. Round 105 pilot of output 161 showed Google import changed the seven editable Source Sans Pro labels to Arial and wrapped three labels; a revision-guarded native font-family repair restores single-line labels at source size 14 pt. Pilot ID `19jO_l-W33pi1MeOmxzllkNZNXfTHF6Qc__5WtALJgos`; PDF SHA256 `dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`. | After the full WIP import, apply the seven native font-family fixes across outputs 111–161. Keep the exact-source arrow overlay as the limited image fallback; retain editable nodes, labels, and all other text. |
| Build mappings and crosswalks | All 17 Test Anatomy builds and all 38 selected, unskipped Input Space builds are classified. There are 44 expanded sequences / 308 cumulative states and 11 static single-event builds. All 85 Test Anatomy and 238 selected Input Space targets resolve. Input Space source order 35 is skipped and excluded. | Preserve the Round 94 source order and generated map through repair/rebuild. Keep source slide 32 as one poster-composite state because no playable movie asset exists. |
| Test Anatomy slide 11 image and title stack | Source slide 11 outputs 37–41 had the same dark image above title and unmapped prompt; tracked `repair_batch02_test_anatomy_slide11_background.py` removes the prompt and moves a 15% image behind text. R102 six-slide Google pilot `1L3zTwfAVVDvMsQxkUxBJCsFqnOpFaHHJSzWubbOVsQQ` matches exact Fall PDF page 10 across five states; notes are 9 pt. PDF SHA256 `f9611b7598d14f286fd66f36ef9ee22213985beed070ed37b3293c90a1413392`. | Apply after rebuild; verify outputs 37–41 in the full WIP. |\n| Test Anatomy slide 10 image and title stack | Source slide 10 outputs 31–36 imported an over-dark background above its title, plus an unmapped prompt. Tracked `repair_batch02_test_anatomy_slide10_background.py` removes the prompt, fades the image to 15%, and puts it behind text. R101 seven-slide Google pilot `1DTivP0dB1-JzC8G4fRPsMMBUMrO9-T4MnfKGp7CHE2s` matches the source composition and six build states; all notes are 9 pt. PDF SHA256 `f993803d78422a0ecaa0b54d0a2fe07bfaa0acc05911674a9c9d1c5952a1d5bf`. | Apply after candidate rebuild and verify outputs 31–36 in full WIP export. |\n| Test Anatomy slide 4 prompt overlap | Source slide 4 maps to outputs 9–18. Exact Fall PDF page 4 has no “When to stop testing?” prompt, but imported PPTX shape 247 overlays the title in all ten states. Tracked `repair_batch02_test_anatomy_slide4_prompt.py` removes only that stale shape. R98 11-slide Google pilot `1OIcgXuq0IKx99wPr2gCh8XfllhitnEtzd2Fx2-RxhiM` confirms clean title, ordered diagram progression, and 9 pt notes on all states; its PDF is 157,649 bytes, SHA256 `320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`. | Reapply the tracked repair after candidate rebuild, then verify outputs 9–18 in the full WIP export. |
| Input Space slides 11, 15, and 17 layouts | Their builds map to outputs 180–197, 210–211, and 217–224. Slide 17 is source-matched in its nine-slide pilot. Round 97 repairs slides 11 and 15 in the local candidate while preserving the original table grid; its 21-slide Google pilot readback confirms all 216 populated table cells in 19 editable tables use Source Sans Pro 28 pt, and confirms the divider and build ordering. The fresh 21-page PDF (234,645 bytes, SHA256 `8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`) was inspected across all pages, including full pages 19 and 21. | Review the full 356-slide candidate against source PDFs, then reconcile these source repairs into the existing WIP and verify them in a fresh full Google export. |
| Input Space tables and photos | The local PPTX repair restores 21 editable table frames with all 312 mapped cells. The existing native WIP previously read back 21 populated tables. Round 69 confirms exact Fall photo crops and source placement on outputs 51, 53, and 54; output 75's 24 pt “Equalateral” cell fits. | Inspect every mapped table state and photo in a fresh post-reconciliation Google export, including source slide 40's two tables and the output 52 `OR` spacing repair. |
| Input Space cover | Output 109 / source slide 1 is locally repaired in R104. Its separate editable title, 76%-opacity brown panel, picture, and translucent gradient are retained; a small text-free photo crop comes from the exact Fall PDF. The one-slide Google pilot is ID `1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`; native readback confirms Bebas Neue 97 pt and the photo-patch picture object. The fresh one-page Google PDF was inspected against Fall PDF page 1 (462,850 bytes; SHA256 `37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`). | Reconcile the repair into the full candidate/WIP and recheck output 109. |
| Existing native visual repairs | Round 72 repaired old WIP output 74's editable body width and output 84's formula; Round 73 widened headers on outputs 84 and 86 while preserving table width and 28 pt text. Round 74 verifies these against Fall pages 34, 44, and 46. | Keep these repairs in the same live deck and recheck their new mapped positions in the expanded Google PDF. |
| Historical Round 97 full-batch checkpoint | At that checkpoint the WIP had 92 slides at revision `l-oeZoiXRn3Mfg`; Round 74 was then the latest full PDF. | Superseded by Round 147, summarized at the top of this diagnostic. |

Keep speaker-note text at 9 pt on every slide, including empty note bodies, and
verify only through native note metadata. Keep full-size PPTX/PDF/renders in
ignored `out/.build/`; keep the full working deck in the shared Drive root and
small pilots only in `Pilots`. Do not use shell or network downloaders for
Drive files. Continue until all 16 batches are converted, uploaded, and
verified; no reason is a good reason to stop early.

## Round 121 — Input Space slide 19, outputs 226–231

Exact Fall PDF page 19 shows six cumulative paragraph builds, a static 3×4
partition table, and the final valid-partition formula. The imported table frame
662 had 12 empty cells, and the paragraph list had empty DrawingML bullet
glyphs. The tracked local repair
[`repair_batch02_inputspace_slide19.py`](../repair_batch02_inputspace_slide19.py)
populates the editable table with all 12 source values, including subscript
headers b₁/b₂/b₃, and sets explicit Arial bullet symbols while preserving
paragraph order and indents. The six output states remain separate and ordered.

The six-slide native Google pilot is
[`CS408 Batch 2 R121 - Input Space slide 19 states 226-231 - Pilot`](https://docs.google.com/presentation/d/1bAQ0-Zmo6lmKSwvhSPvuKIM23u2LF1m-R2Y6Zj5kQFo/edit),
inside `Pilots`, at revision `1gYM_M7VdfKqqA`. Native readback confirms all 12
editable cell values, Source Sans Pro 59 pt title and 36 pt narrative, Source
Code Pro 28/36 pt code runs, six ordered build states, and explicit 9 pt notes.
The fresh six-page Google PDF is 83,674 bytes, SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`. Every
pilot page was visually compared with the source build progression and exact
Fall PDF page 19; the final table, line wraps, formula, and bullet marks match.
See the [R121 review map](batch-02-round121-slide19-review.csv).

This is pilot evidence, not full-WIP integration. The same 92-slide root WIP
remains unchanged at its last verified Round 74 revision and export. Continue
source review at output 232 / Input Space slide 20, then integrate all reviewed
groups into the existing WIP and confirm them in a fresh full Google export.

## Round 122 — Input Space slide 20, output 232

Exact Fall PDF page 20 is the static “Partitioning: Science” slide. Its title,
bullet progression, mixed bold/color/underline emphasis, formula, and decision
tree remain editable. The Round 122 native pilot restores Source Sans Pro for
the title, narrative, and labels, and Source Code Pro for formula identifiers
and Boolean values. Readback showed that Google import had lost bold on
`predicate` and `One solution`; the native repair restores both. Four narrow
decision-tree label boxes wrapped their source-size 28 pt text. The native
repair widens boxes `p1_i672` and `p1_i673` to 1,450,000 EMU and boxes
`p1_i678` and `p1_i680` to 2,100,000 EMU, preserving their centers. The labels
now render on one line as in the exact Fall PDF. Text, circles, connectors,
and all other diagram elements remain editable.

The one-slide pilot is
[`CS408 Batch 2 R122 - Input Space slide 20 - Pilot`](https://docs.google.com/presentation/d/1VrZxgGYl-kedFafXCGl7x_M6ucANcFx9FXqB0OB8JUA/edit),
in `Pilots`. Native readback confirms revision `J1IyCP7Mxgcy5Q`, source
families and sizes, restored bold ranges, updated label geometry, and the 9 pt
speaker note. The final fresh one-page Google PDF is 68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`; it was
visually inspected against exact Fall PDF page 20. See the [R122 review map](batch-02-round122-slide20-review.csv).

This is pilot evidence only. The same 92-slide project-root WIP has not been
edited; Round 74 is still its latest full-deck PDF. Integrate output 232 into
that same native deck only after the expanded candidate and reviewed repairs
are reconciled, then inspect it in a fresh full-deck export. Continue at output
240 / Input Space source slide 22.

## Round 126 — Input Space slide 21 bullet scale and seven build states

Outputs 233–239 are the seven cumulative states of Input Space source slide
21 / exact Fall PDF page 21. The tracked
[`repair_batch02_inputspace_slide21_bullets.py`](../repair_batch02_inputspace_slide21_bullets.py)
sets each missing editable `•` glyph to Arial and changes DrawingML bullet
scale from 45% to 100%. The 80% R125 pilot rendered visibly smaller bullets
than the Fall page; the R126 100% scale matches the source. The 356-slide local
R126 package retains 356 ordered slides and 356 9 pt note parts; outputs
233–239 contain 28 explicit bullets across seven cumulative paragraph states.

The native Google pilot is
[`CS408 Batch 2 R126 - Input Space slide 21 builds 233-239 - Pilot`](https://docs.google.com/presentation/d/1v5a149AcaEhp3E8CPFyUz7p9Zphx66RjedYYMyfxem0/edit),
ID `1v5a149AcaEhp3E8CPFyUz7p9Zphx66RjedYYMyfxem0`, stored in `Pilots`. After
import, native Source Sans Pro updates initially flattened emphasis and left
the last paragraph in Arial because the text ranges were misbounded. Reapply
bold after font-family updates and use the exact paragraph text ranges
`[0,85)`, `[86,147)`, `[148,172)`, `[173,192)`, `[193,212)`, `[213,314)`, and
`[315,384)`; exclude paragraph-newline indexes from font updates, but include
each newline in the corresponding paragraph-indent update. Restore bold ranges
`[3,23)`, `[35,44)`, `[46,55)`, `[57,67)` on all states and `[295,314)` on
states 6–7. Native readback at revision `aLGPA0pQmijGxA` confirms Source Sans
Pro 59 pt title, 33.12 pt body, 33.12 pt Arial bullets, bold runs, and 9 pt
notes on all seven slides.

All seven pages of the final Google PDF were inspected against exact Fall page
21. The final export has 7 pages, 39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`; the
ordered reveals and line wraps match the source. The review map is
[`batch-02-round126-slide21-review.csv`](batch-02-round126-slide21-review.csv).
This remains pilot-only: integrate the local bullet repair and native style
updates into outputs 233–239 in the existing root WIP after the remaining
source review. The R127 pilot review for outputs 240–249 follows below.

## Round 127 — Input Space slide 22, outputs 240–249

The ten cumulative states were imported to a small native Google pilot and
visually inspected in its final ten-page Google PDF against exact Fall PDF
page 22. Source text, diagram lines, labels, and callouts remain editable. The
first Google render wrapped paragraph 2 one line early and pushed the final
bullet into the diagram. Restoring Source Sans Pro did not resolve the metric
difference, so paragraphs 2–3 were set to 34 pt on visible states; the final
bullet now remains above the diagram. The source's white `one` run was
invisible in Google, so that run is visible black text. Preserve this route
when applying the repair to the full WIP.

Pilot ID `1I9HU-YSeUW8n1qShvNtKAhzunurroxpCMHuLaAr2TvQ` is in `Pilots`; the
final native revision is `f73lLy8CHYPOMw`. Native readback confirms 10 slides,
ordered states, and 9 pt notes. The Google PDF has 10 pages, 142,335 bytes,
SHA256 `38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`.
See the [R127 review map](batch-02-round127-slide22-review.csv). This is pilot
evidence only. Carry the paragraph styling into outputs 241–249 in the
existing root WIP after rechecking its live revision, then verify all ten
states in a fresh full-deck Google PDF.

## Round 128 — Input Space slide 23, output 250

The static slide was inspected against exact Fall PDF page 23. The native pilot
restores Source Sans Pro, 16.2 pt bullets, and 72 pt editable subscript-label
boxes. Paragraphs 2–3 are 34 pt so all text stays above the diagram. All 17
page elements remain editable, with no image fallback. Its one-page Google PDF
is 41,504 bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`; revision
`pS1DIjzyyyeChg` reads back with a 9 pt note. See the [R128 review map](batch-02-round128-slide23-review.csv). Apply the repair in the same root WIP
after verifying its revision; integration remains pending.

## Round 129 — Input Space slide 24, outputs 251–252

The two ordered cumulative states were compared against exact Fall PDF page
24. Output 251 contains the popped callout shape; output 252 adds its question
text. The title, body, diagram, callout, and goal text remain editable; neither
pilot page uses image fallback. Native Source Sans Pro restores title/body
metrics. Keep the first paragraph at 36 pt and paragraphs 2–3 at 34 pt so the
last bullet clears the diagram. The local source speaker-note part is 9 pt.

Pilot ID `1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA`, final revision
`43cN0nvRGPnUAA`. Readback confirms 20 and 21 editable page elements and zero
images. The fresh two-page Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; both
pages were inspected against the exact source. See the [R129 review map](batch-02-round129-slide24-review.csv). This remains pilot-only. Apply the
repairs to outputs 251–252 in the same root WIP after rechecking its live
revision, then export and inspect the full deck.

## Round 130 — Input Space slide 25, output 253

The static slide was compared with exact Fall PDF page 25. The native repair
restores Source Sans Pro for title/body, 36 pt for paragraph 1 and 34 pt for
paragraphs 2–3, source bold/color runs, and 16.2 pt bullet glyphs. Widen the
four editable `b1`–`b4` boxes to 72 pt around their original centers and
restore subscript digits. Rotate the question text box -13 degrees to match
the blue callout. The dark-gray editable “Black Box / SUT” text approximates
the source outline treatment, which Google Slides cannot preserve on editable
text. All 19 page elements remain editable; the Google PDF contains no image
fallback. The one-page PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`.

Pilot ID `1ZbwZW3Nm-Ic5XD-JL-YucRwmKMBQoeGMI4R6OoxkXuc`, final revision
`dAzwimti2_3Z7Q`; local note part is 9 pt. See the [R130 review map](batch-02-round130-slide25-review.csv). This remains pilot-only. Integrate its
repair into output 253 in the same root WIP after rechecking the live revision,
then inspect a fresh full-deck PDF. Continue at output 254 / slide 26.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
