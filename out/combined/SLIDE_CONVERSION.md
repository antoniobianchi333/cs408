## Current checkpoint — 2026-12-15, Batch 6 live order and source-map reconciliation (America/Indiana/Indianapolis)

### Live API order and map integrity recheck

The native Google Slides API confirms Batch 6 is titled `CS408 Batch 6 - WIP - needs fixes`, with 115 slides at revision `jmOlRS8THEP0fA`. The prior source map had positions 54–67 in a stale order, a fabricated placeholder at output 96, and omitted live slide `b6p28round139_m2`. The map has been rewritten in exact live API order and now contains all 115 unique native slide IDs. Outputs 50–53 are the Inserting Operators sequence. Reinspection confirms outputs 54–59 are the six expected order-32 states, while output 60 is the complete selected Fall page with arrows and explanatory text; its placement relative to the six builds requires source reconciliation. Outputs 61–67 are retained order-32 diagnostics. Output 109 is the Randomized recap, followed by retained recovery slides at 110–115. These recovery/diagnostic slides remain in the deck and in the map; no deletion was made.

**Round 308 transition and repair:** Live API outline and fresh 120 dpi export confirm outputs 80–81 are Mutation Testing pages 41–42; output 82 is the generated Randomized divider; outputs 83–90 correspond to Randomized PDF pages 1–8. The source map and current ledgers reflect this transition. Output 80’s long first bullet was reduced to 30 pt while retaining its full-width geometry; the two lower Coverage Report labels were moved left through a revision-guarded Slides API update. Fresh export and exact source page 41 comparison confirm the bullet stays on one line, does not collide with its continuation, and the report label fits. Output 89’s low-resolution article screenshot is cropped at the bottom in both WIP and exact source page 6, so preserve this source-matched composition. Outputs 85–86 (randomized pages 3–4) show the recap baseline and annotation frame; later build states still require mapping.

The pre-repair Round 308 API PDF is retained at `out/.build/wip-batch-06/round308-live-export/presentation.pdf` (115 pages, 6,159,093 bytes, SHA256 `beb407ba8116d32ecf70b9de28f3353764f4e08dae5fac7fb426f1c29d0409a7`). The fresh post-repair export is `out/.build/wip-batch-06/round308-live-export/presentation-repaired3.pdf` (115 pages, 6,159,122 bytes, SHA256 `2fc50a2571447b45c10918920abe2cebc233e8ed583158df216cd1bf60a2754b`); its live revision is `x9tC8L_VJUtoNw`. A contact sheet covers outputs 50–67, and individual 120 dpi renders of 54–60 were inspected. Corrected visual read: outputs 54–59 are the expected order-32 six-state sequence—original baseline, M2 code, labeled M2, baseline reset, M3 code, labeled M3. Output 60 is the complete selected Fall source page with explanatory text and arrows, not a visual duplicate of output 59; reconcile its place relative to the six build states against exact source events before any reorder. The earlier Round 308 interpretation of outputs 55, 58, and 60 was mistaken and is superseded here. Full source/build review, full-deck current-render review, remaining repairs, independent pass, notes/order/package audit, and acceptance remain open.

See the [updated source map](final-batches/batch-06-wip-source-map.csv) and existing focused review ledgers. Historical runbook entries below are retained as dated evidence; read this checkpoint and the plan header for current status.
### Round 307 — output 51 duplicate and numbering repair

The live Batch 6 WIP has 115 slides at revision `4p9gVGgfEj7T3g`. A fresh API export was materialized through the connected Drive API and rendered at 120 dpi; the complete PDF is 6,159,093 bytes with SHA256 `9533a8ada3a180a493f9f847d564db2465b0d2a112b46e63fea9fe1600e5774d`. Output 51 was compared against the source Mutation Testing PDF. A stale duplicate line-1 code text object (`SLIDES_API553654754_14`) was removed; separate number objects for lines 1 and 10 were aligned with their code rows, and the line-10 number box was restored to single-line width. The fresh render shows lines 1–10 once, legible and inside the dashed Original panel. The title, examples, colored editable code, and panel remain intact. Evidence: `out/.build/wip-batch-06/round307-output51/focus-051.png` and the [updated 50–55 review ledger](final-batches/batch-06-round300-outputs050-055-visual-review.csv). This resolves output 51's visual layout issue; source Keynote event-to-output reconciliation remains open.

### Round 303 — fresh render of outputs 51, 98, and 107

An API-only fetch with the documented Google Slides receiver materialized the current 115-page PDF (6,159,094 bytes); focused 120 dpi renders confirmed output 98's stray code overlay was gone and output 107's `binary_tree_gen()` remained intact on one line. The output 51 render exposed a duplicate line-1 text object and misplaced line numbers, addressed in Round 307. The renderer's full 115-page command exceeded its execution window after generating 96 pages; focused pages were rendered separately from the complete PDF. The current full export is Round 307 above.

### Round 302 — output 98 stray compute-test overlay repair

Compared live output 98 / native `p57` with exact selected Fall PDF page 13 (“Generating Inputs”). The source page contains the title, random-integer statement, and three documentation images; its rendered lower screenshot areas contain no compute-test code panel. A revision-guarded Slides API update required revision `2Fo3eqNAptI0TA` and removed the unrelated code frame/backing shapes `p57_i3287`–`p57_i3292` plus code text objects `p57_i3294`–`p57_i3297`. Fresh API readback at revision `g4lf7fnbUiPNkw` confirms 10 page elements; extracted text is limited to title, bullet, and statement, with three image elements retained. The new PDF export is 115 pages and 6,159,107 bytes, but its Drive file reference did not materialize locally, so visual confirmation of the current render remains pending. See the [115-row source map](final-batches/batch-06-wip-source-map.csv) and [Round 301 visual ledger, corrected by Round 302](final-batches/batch-06-round301-outputs088-099-visual-review.csv). Batch 6 remains WIP.

**Round 303 outcome:** The inline API fetch was received through the documented Slides skill receiver. The resulting fresh PDF was 115 pages (6,159,094 bytes); focused 120 dpi pages confirm output 98’s overlay is gone. Output 107’s `binary_tree_gen()` fits one line, with no collision against nearby diagrams. The full deck command reached the environment execution time limit after 96 pages, so only focused pages were rendered; Round 307 later produced the current complete deck export and verified output 51.

### Round 301 visual screening — outputs 70–115

**Sequence correction from the live Round 307 native order:** output 109 is `p68`, Hypothesis: Shrinking, and maps to the selected Randomized Fall PDF page 24 / supplemental Keynote order 27 / source ID 2275850; the existing code/answer overlays appear in the source's rendered text, but the exact two build frames still need comparison. Output 110 is native `b6p27_order31_original_only_native`, an Inserting Operators state from Mutation Testing order 31, and should not be identified as a separate recovery copy. Outputs 111–113 are Mutation Testing “Modifying Operators” frames, not Randomized page 25; outputs 111 and 112 currently duplicate the complete guard-condition/original-code content, while output 113 adds a mutant panel and arrow. Output 114 is blank retained recovery material. Output 115 is the completed selected Randomized Fall PDF page 25 recap, but its supplemental Keynote order 45 has nine By-Paragraph chunks not expanded. The [source map](final-batches/batch-06-wip-source-map.csv) and [107–115 ledger](final-batches/batch-06-round301-outputs107-115-visual-review.csv) record these corrected content classifications; exact source page/order and all duplicate/reveal states still need reconciliation before acceptance.

**Round 308 order-31 object/state reconciliation:** The decoded source audit has 11 ordered chunks across seven event groups (five paragraph reveals plus wipe/code/label changes). The native image comparison confirms output 110 is an M1 mutant reveal (`v = abs x;`), distinct from outputs 50–55. Outputs 50–55 show examples-only, examples+original (output 52), examples+original/M1/M2 with arrows (53), a partial original-only diagnostic (54), original-only panel (51), and a visually near-complete order-31 state on 55; the states are currently not in a proven cumulative source order. The converted object map associates source label `Mutant (m1)` with PPTX text “Mutant (m 2 )” and later source label M2 with the same object, so the map is not sufficient evidence for exact label/event placement. The current native order also interleaves output 110 after Randomized content and outputs 111–114 afterward. Source page 26 is an Inserting Operators frame; page 27 begins Modifying Operators, so these late slides cannot remain accepted as a contiguous later sequence. Do not move or remove them until reconstructing the source build order and reconciling the existing earlier outputs. The per-slide map records the current contradiction and all recovery slides remain retained.

The complete pre-output-51-edit Round 300 export was screened at 96 dpi through output 115. Outputs 70–80 match selected Mutation Testing PDF pages 30–40; output 81 is the Randomized divider. Outputs 82–99 include supplemental and selected Randomized states; the source/build crosswalk is incomplete and output 97 has a lower code/callout overlap. Output 98's conversion-only code overlay was removed and its repaired render was verified in Round 303. Outputs 100–106 provisionally map to supplemental orders 17–24; output 101's annotation hides generator code, while output 105 reproduces a source-native question/table overlap. Outputs 107–115 show an order/classification conflict: output 109 is a Hypothesis Shrinking frame, outputs 110–113 return to Mutation Testing content, output 114 is blank, and output 115 is a Randomized recap. The complete [115-row map](final-batches/batch-06-wip-source-map.csv) and focused ledgers for [70–75](final-batches/batch-06-round301-outputs070-075-visual-review.csv), [76–81](final-batches/batch-06-round301-outputs076-081-visual-review.csv), [82–87](final-batches/batch-06-round301-outputs082-087-visual-review.csv), [88–99](final-batches/batch-06-round301-outputs088-099-visual-review.csv), [100–106](final-batches/batch-06-round301-outputs100-106-visual-review.csv), and [107–115](final-batches/batch-06-round301-outputs107-115-visual-review.csv) record findings. This pass is focused visual screening, not source/build reconciliation or batch acceptance.

### Round 300 verified live state (2026-12-15; current revision 2Fo3eqNAptI0TA)

The live WIP is 115 slides at revision `2Fo3eqNAptI0TA`. The last complete PDF before the output 51 edit is 115 pages, 6,159,826 bytes, SHA256 `db10abc1259fcb03b0044d9095fba6322c77230bbf3d8809a97b8367d721ee50`, revision `5tc-2vDtejkgAA`. Output 27 retains eight inset PASS labels. Round 296–299 callout trials were exported and visually inspected, then removed. The exact source arrow/caption composition overlaps the title, explanatory paragraph, and test formulas; an arrow-only image also obscures these elements, and the native preset arrow is too small. Rebuild the callouts as compact editable arrows and concise editable captions in the open middle area. The full source slide cannot be used because it contains an unrelated baseline-failure row. Outputs 29–31 were matched to exact Fall pages 20–22 and visually pass for readability/bounds; their correct states are invalid, trivial, and equivalent mutant examples. Outputs 32–69 were visually reviewed from the pre-edit Round 300 export; see focused ledgers in the current [Batch 6 checkpoint](PLAN.md). Output 51’s line-number box was moved inside its original dashed frame with a revision-guarded Slides API edit; native object geometry is confirmed at revision `2Fo3eqNAptI0TA`, but rendered-glyph verification still needs a fresh materialized export or image. Outputs 62–67 are retained diagnostics/recovery slides, including blank output 66. Preserve them pending explicit cleanup. Batch 6 remains WIP.

The live native [Batch 6 WIP](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) currently has **115 slides** at revision `09a_o4bJ4uxGeg`; the [115-row source map](final-batches/batch-06-wip-source-map.csv) records native IDs and positions. The latest fresh API export is 115 pages, 6,159,826 bytes, SHA256 `db10abc1259fcb03b0044d9095fba6322c77230bbf3d8809a97b8367d721ee50`. Round 290 removed eight detached duplicate checkmark images from output 27; Round 291 replaced malformed emoji results with 18 pt editable PASS labels and inset them. A fresh 120 dpi render confirms all eight labels are legible within their panels. The same export confirms output 60's two source arrows are visible. Outputs 56–61 follow the six order-32 build events in order. Output 27's two callouts remain absent; source page 18 includes an extra baseline-failure row, so only isolated callout art should be restored. Selected Fall final frame remains output 58; diagnostics and blanks are retained.

Round 289 crosswalk clarifies outputs 24–28: order 20 is a six-chunk min-code sequence; order 21 is a separate test-suite-quality question/wipe; order 22 is the Coupling Effect baseline plus two callout builds (eight chunks/four events); order 23 wipes those callouts; order 24 is Uninteresting Mutants. Output 26 matches the order-22 baseline. Output 27's PASS labels pass focused visual review, while its two blue callouts remain absent. The source frame also contains an unrelated baseline-failure row, so only isolated callout art should be restored. See the [source crosswalk](final-batches/batch-06-source-keynote-crosswalk.csv), [115-row map](final-batches/batch-06-wip-source-map.csv), and [24–28 ledger](final-batches/batch-06-round202-outputs024-028-visual-review.csv). Other source/build and layout issues, full-deck review, independent pass, notes/order/package audits, and acceptance remain open. Keep the deck WIP.

Round 273 rendered the current 111-page API export at 120 dpi for outputs 76–111. Its [36-row visual ledger](final-batches/batch-06-round273-outputs076-111-visual-review.csv) records page observations. Outputs 76–92 are generally readable/in bounds, with lower-edge/source-image checks retained where noted. Outputs 93 and 97–104 have overlapping callouts or imported content that obscure underlying text/code; output 95 also shows a right-edge image clip. Output 107 is a clean “Your Turn” slide. Output 108’s callouts obscure content, but the supplemental Keynote final-frame render has the same overlap, so this is source-intent. Output 109 is a complete “Inserting Operators” frame with original and M1 panels; its sequence placement and native source identity still need reconciliation. Selected Fall PDF comparison shows some layouts are already crowded/overlapped at source, while supplemental Keynote builds differ in state and order. Do not shift/delete those objects until exact edition and frame mapping is established. Output 110 is blank and retained pending sequence disposition. Visual screening of 76–111 is recorded, while source/build mapping and several layout dispositions remain open.

### Ordered next work — 2026-12-15, Batch 6 Round 291

1. Restore output 27's two source-derived isolated callout polygons while preserving editable captions/narrative/code; export and inspect. Do not import the source page's extra baseline-failure row.
2. Reconcile outputs 24–32 and 41–55 against source build metadata, including output 55’s map/render conflict; output 60's arrow parity is visually confirmed at the latest export.
3. Continue randomized-section source/event mapping for outputs 76–111; complete the independent full-deck second pass and notes/order/package audits.
4. Complete an independent full-deck second pass and audit every slide’s native order, 9 pt notes, and export/package integrity. Keep recovery slides until mapped or included in a separately approved cleanup. Rename only after all acceptance checks pass.

### Round 291 — output 27 repair and outputs 56–61 visual review (2026-12-15)

The complete live WIP PDF was downloaded through the Google Drive API and rendered locally in the project workspace. The final 115-page PDF is 6,159,826 bytes, SHA256 `db10abc1259fcb03b0044d9095fba6322c77230bbf3d8809a97b8367d721ee50`, at revision `09a_o4bJ4uxGeg`. At 120 dpi, output 27 revealed that its eight editable T1/T2 checkmark emoji text objects rendered with detached oversized glyphs after the duplicate checkmark images had been removed. Replaced the emoji results with editable `T1: PASS` / `T2: PASS` text, reduced them to 18 pt, and inset all eight label boxes. The final page-27 render confirms all labels are single-line and legible within the four code panels. The native slide remains `p19`; the source map and review ledger record this repair and its visual evidence.

Source review found selected Fall page 18 contains both blue callouts but also a separate baseline-failure row not present in output 27. Do not use the full source slide as a bitmap overlay. Output 27 still needs only the two source-derived callout polygons, followed by another fresh export/visual check. The order-23 wipe state is also not yet represented.

The same fresh API PDF was rendered at 120 dpi for outputs 56–61. The six-state contact sheet confirms their order-32 progression. Both arrows are visible on output 60, so the older source-map note that called them missing was stale. Output 57 is the expected M2 code reveal with its label withheld; output 58 adds the label. Output 59 resets to the original-only baseline, followed by M3 code at output 60 and its label at output 61. The current visual sequence matches the six decoded event chunks. Full Batch 6 remains WIP.

The [Round 291 six-row review ledger](final-batches/batch-06-round291-outputs056-061-order32-review.csv) records each current export page and visual disposition. The contact sheet is retained at `../.build/wip-batch-06/round291-live-export/order32-contact.png`.

### Historical Round 290 — output 27 detached-checkmark cleanup (2026-12-15)

At revision `AOFYk24XJFy3Ag`, output 27 / native `p19` had eight detached duplicate checkmark images even though eight editable T1/T2 text objects already contained check glyphs. A revision-guarded Slides API update removed only image IDs `p19_i1139`, `p19_i1141`, `p19_i1165`, `p19_i1167`, `p19_i1169`, `p19_i1171`, `p19_i1173`, and `p19_i1175`. Fresh native readback at `cOUq6xVo2bchng` confirms 115 slides, all eight text results retained, and no image objects on output 27. This is a structural cleanup, not a visual pass: Drive did not materialize fresh PDF bytes and thumbnail output was not locally inspectable. The two source callouts remain absent. The map and ledger record this limitation.

### Historical Round 289 — source/build crosswalk, outputs 24–28 (2026-12-15)

The source audit (`round68-source-audit/mutation-builds.csv`) confirms the local map had misassigned Keynote order 21 to output 25. Order 20 / ID 3153455 is a two-event six-chunk min-code slide. Order 21 / ID 3180975 is a separate All-at-Once wipe/question: “What does finding silly bugs really tell us about test suite quality?” Order 22 / ID 3183809 is the Coupling Effect baseline with four events/eight paragraph chunks, including two callout-arrow reveals. Order 23 / ID 3261091 has two All-at-Once wipe chunks that remove those callouts. Order 24 / ID 2838293 begins Uninteresting Mutants with two events/five chunks. Selected Fall pages 17 and 18 match order 22's baseline and final callout frame respectively; output 26 matches the baseline. Output 27's WIP has no blue arrows and has detached checkmark images overlapping test/label text. The temporary arrow images added to output 60 were removed; latest confirmed revision is `AOFYk24XJFy3Ag`, still 115 slides. A Drive export attempt returned a file reference without materializing bytes locally, so fresh post-removal visual verification remains pending. No files or slides were deleted. See the [source map](final-batches/batch-06-wip-source-map.csv), [crosswalk](final-batches/batch-06-source-keynote-crosswalk.csv), and [24–28 ledger](final-batches/batch-06-round202-outputs024-028-visual-review.csv).

### Historical Round 288 — order-32 sequence rebuild and export review (2026-12-15)

Source audit for Keynote order 32 / source ID `2901608` confirms six chunks in event order: M3 panel wipe, M2 code, M2 label, M2 panel wipe, M3 code, M3 label. API-native editable slides now occupy outputs 56–61 in that order. A duplicate of the labeled-M3 slide was made and its two label fragments removed to produce state 5. The clean baseline and labeled-M2 slides were moved into positions 59 and 58, and the M3 states now occupy 60–61. Fresh API readback at revision `d8DPIm5attk4tQ` confirms 115 native slides and an exact 115-row map. The current fetched Drive API PDF has 115 pages, 6,197,541 bytes, SHA256 `a02768a920b0754adc72e98b2e16ee5dc6dff7d5a73e10122ba580913fa61f52`. Pages 56–61 were rendered and inspected at 120 dpi. State 5 is legible/editable but lacks source arrows, which appear embedded in the full-frame final overlay. No slide or files were deleted. The [outputs 56–65 ledger](final-batches/batch-06-round272-outputs056-065-visual-review.csv) and [115-row map](final-batches/batch-06-wip-source-map.csv) record current order and findings.

### Round 286 — recovery of blank order-32 states (2026-12-15; superseded)

Fresh API readback at revision `BpjLYJcHlgjcCw` found the 111-slide deck had blank placeholders at outputs 56–57. Duplicated the editable original baseline and labeled M2 frame through revision-guarded Slides API calls, removed only copied M2 label fragments/frame for the code-only state, and retained the original blank placeholders near the end. Readback later showed 114 slides at revision `jVoUhHwTeYLXSg`. The first recorded PDF appeared to contain 113 pages, but Round 287 confirmed 114 at the same revision; that artifact was inconsistent. Outputs 56–57 show baseline and M2-code-only states. Sequence remains wrong and unresolved. See Round 287 above and the retained earlier export under `../.build/wip-batch-06/round286-restored-order32/`.


### Historical Round 240 checkpoint — superseded by Round 251

**Round 231 API evidence:** Fresh Slides API readback confirms the live native Batch 6 WIP has 106 slides at revision `bukoBsUulHYtkw`. The fresh 106-page PDF is in `../.build/wip-batch-06/round231-underline-verify/presentation.pdf`; outputs 50–52 were rendered at 110 dpi. Output 50 visibly has the restored title with source-matched blue underline, both arithmetic examples, and original code. Its arrows to empty space were removed. Output 51 has the original and M1 panels with stray arrows removed; output 52 has original, M1, and M2 panels with source arrows clearly pointing to the mutants. All three render legibly in bounds. The cumulative sequence remains incomplete: a separate pre-M1 original-only state and a correct M2-added state are absent; do not mark the source/build sequence complete. Output 50’s professor notes already explain both examples. Round 227 findings for outputs 24–28 remain in the review ledger. Full source/build reconciliation, remaining slide-by-slide review, independent pass, notes/order/package checks, and acceptance remain open. See the [106-row source map](final-batches/batch-06-wip-source-map.csv), [Round 231 export](../.build/wip-batch-06/round231-underline-verify/), and [outputs 24–28 ledger](final-batches/batch-06-round202-outputs024-028-visual-review.csv).


**Round 219 visual/source follow-up — outputs 89–106:** The Round 217 API render was inspected full-size at 120 dpi for every output 89–106. Outputs 89–96 visually match the selected F26 PDF pages 8–15; crowded card/code compositions on 90–95 are present in the source and do not warrant visual-only repair. The 106-row source map had an incorrect page offset after output 96. Cross-checking `randomized-builds.csv` and the selected F26 PDF shows that outputs 97–101 are supplemental Keynote orders 17–21 (Hypothesis Strategies and valid-input examples), while 102–106 map to selected source pages 22–25. Their source/build states still need precise reconciliation; outputs 104–105 are the Shrinking frame and a build/question state, and output 106 is the final recap. The screenshot on output 97 appears in the older source/build audit and its precise PDF page/Keynote-state alignment is not yet known. Focused results are in [outputs 89–97](final-batches/batch-06-round217-outputs089-097-visual-review.csv), [98–103](final-batches/batch-06-round217-outputs098-103-visual-review.csv), and [104–106](final-batches/batch-06-round217-outputs104-106-visual-review.csv). This Round 219 checkpoint predates subsequent Batch 6 changes; current native revision and latest repairs are documented in the Round 225 checkpoint at the top of this file.


**Historical Round 217 API checkpoint (current map/render revision is XImc9Xeyx6cWCg):** The active Batch 6 WIP is at revision `69rOK-Z2tzQL6Q`, 106 slides. A fresh full-deck PDF was fetched through Drive API and the documented receiver, has 106 pages, 6,466,409 bytes, SHA256 `fddd0f115c285186eca227bf35ea645b15b4311bcce05f64a2572455b600cd0e`, and is rendered at 120 dpi in `../.build/wip-batch-06/round217-fresh-render/`. This matches Round 216 byte-for-byte. Outputs 50–52 were rechecked then; their state was superseded by the Round 230 repairs documented above. Outputs 65–70 were visually checked at full size; output 66 matches selected Fall page 29 and output 67 page 30; their dense portrait/prompt compositions are source-matched. Outputs 71–76 were visually checked against selected Fall pages 34–39, respectively. The workflow diagrams, meme, PIT overview, mutator list, and Spring Boot log image match; the image text at output 76 is small because the source is a dense screenshot. The separate supplemental Keynote order 44 has a movie-start event, and playback behavior remains unverified. Output 77's divider is centered and in bounds. The 106-row map records the exact reviewed range. Batch 6 remains WIP: outputs 24, 25, and 27 have known layout repairs; current output 50–52 cumulative sequence and full source/build audit, remaining full-deck review, independent pass, notes/order/package checks, and acceptance remain open.

**Round 218 source/build reconciliation — outputs 50–52 (proposal; see current Round 230 checkpoint above):** Keynote order 31 / source ID `2891838` maps to selected Fall page 26 / output 50's topic. The audit in `out/.build/wip-batch-06/round68-source-audit/mutation-builds.csv` has 7 events / 11 chunks: five By Paragraph chunks building the two arithmetic examples, followed by All-at-Once original code, M1, and M2 panels. The intended concise cumulative sequence is four readable states: examples, + original, + M1, + M2. Round 230 has since restored examples/title on output 50, removed bad arrows/underline, and visually confirmed outputs 50–52 via the Slides API PDF; however outputs 50–52 still do not form all four cumulative states. No separate pre-M1 original-only state nor proper M2-added reveal exists yet. See current checkpoint and map rows 50–52. A duplicate pilot once produced extra clones that were removed and verified; connector duplicateObject behavior is unreliable. Avoid duplicateObject for sequence reconstruction until its operation is individually tested and read back.

Outputs 45–49 are readable cumulative states for order 30. Outputs 50–52/order 31 remain incomplete as described above. Outputs 53–58/order 32 are the six intended states; outputs 59–64 are retained diagnostic slides outside that sequence. Outputs 65–76 have fresh full-size visual review; pages 34–39 are exact matches to selected Fall pages 34–39, and the map records where Keynote event mapping remains outstanding. The [106-row map](final-batches/batch-06-wip-source-map.csv) records confirmed and unresolved mappings. The full export is accessible using the official Drive API receiver; never shell-download or use curl.
**Historical Round 197 Batch 6 checkpoint:** The native deck then had 106 slides at revision `CiQ864YwbCLXjw`; the 106-row source map matches live API order. Round 195 repaired order 32 at outputs 53–55; Round 196 replaced the broken randomized-testing cover at output 81 with a full-frame image from exact Fall source page 1. Output 95's clipped question card was repaired via revision-guarded Slides API `updateTextStyle`, reducing its three lines from 48 pt to 35 pt. A fresh API export was fetched through Drive API and materialized in the workspace (106 pages; 6,007,367 bytes; SHA256 `f07a14aeba95d281d61ea25d96b5b9edd36b9a06e1b3a2d04f42d55b576eb27e`). Output 95 was inspected at 120 dpi and its complete wording fits inside the card. Outputs 82–94 and 96–106 received focused visual screening; crowded overlays were compared with exact source, including outputs 99, 101, 103. Evidence: [Round 197 PDF and renders](../.build/wip-batch-06/round197-output95-verify/), [82–92 review ledger](final-batches/batch-06-round196-outputs082-092-review.csv), [93–98 review ledger](final-batches/batch-06-round197-outputs093-098-review.csv), [99–106 review ledger](final-batches/batch-06-round197-outputs099-106-review.csv), and [106-row source map](final-batches/batch-06-wip-source-map.csv). Full source/build reconciliation, full-deck visual review, independent pass, notes/order/package checks, and acceptance remain open.

**Historical Round 181B checkpoint:** The prior 106-slide deck revision and PDF below are superseded by Round 195. Retain their records as diagnostics; use Round 195 for current order/revision and visual evidence.

The Round 195 export was additionally screened at 120 dpi for outputs 65–69; output 69's final Con line is close to but inside the slide edge. See [review ledger](final-batches/batch-06-round195-outputs065-069-review.csv). Round 196 screened 82–92, with source matching on crowded compositions; see [review ledger](final-batches/batch-06-round196-outputs082-092-review.csv). Round 197 screened 93–106 and repaired the overflow on 95; exact-source comparisons confirm crowded overlays on 93, 94, 96, 97, 99, 101, and 103. See [93–98 ledger](final-batches/batch-06-round197-outputs093-098-review.csv) and [99–106 ledger](final-batches/batch-06-round197-outputs099-106-review.csv). Source/build correspondence remains open.

**Round 180 refresh:** Fresh Slides API order readback confirms 102 slides at revision `sX6Y63WY6DyGjQ`; all 102 map IDs and positions match live order. Connected API export produced a 102-page PDF (5,165,397 bytes; SHA256 `877fedc7319beac54f369edf953a3ab4df5f0c9db8b6ae8ffd4b58e8a132704b`) at `out/.build/wip-batch-06/round180-current-export/presentation.pdf`. Official bulk rasterization timed out after producing partial pages; relevant pages were rendered locally at 120 dpi from this exact API PDF. Output 94’s title underline was restored with a revision-guarded API createLine request and visually confirmed. Output 95’s code underline is also present in exact source page 18. Output 96 / source page 19 shows legible explanatory text and a fully visible table with clear separation. Outputs 97–102 were visually inspected against exact source pages 20–25; the question/answer cards, code, diagram, and final recap stay within the slide and follow source composition. Output 89’s resized key-idea banner line now fits in the fresh export and matches source page 12. Outputs 81–82 render as recap-only followed by complete Today content. Outputs 54–56 were visually screened, but exact mapping to intended source build states remains unresolved; do not mark these source overlays passed until their correct source page/build state is established. See current map rows 94–102. Continue resolving order 32 and remaining source/build questions, then review every output, complete independent second pass and notes/order/package audits, and only then consider acceptance. Batch 6 remains WIP.

**Round 180 map correction:** Revalidated the 102-row CSV against fresh live Slides API outline. All 102 ordered IDs match. The row-level revision field is now normalized to the current deck revision. The Randomized PDF output offset was corrected for the inserted divider and page-5 state: outputs 78–102 map to source PDF pages 1–25, while output 77 is the section divider. The earlier `refresh_batch06_source_map.py` generator contains a stale/randomized offset and hard-coded historic ID/revision input; do not rerun it as an authoritative map refresh. Build/source descriptions still require independent reconciliation before acceptance.

Fresh Slides API readback confirms the native WIP at revision `pJex4eM3MxUpnQ` with 102 slides, and the 102-row map matches live native IDs/order. Outputs 45–49 / source page 25 / order 30 remain verified in Round 126. Outputs 50–52 represent source page 26 / order 31 (baseline, M1, full frame). Order 32 / page 27 occupies outputs 53–60 with retained diagnostics; overlays at 54–56 need a fresh post-write render. Outputs 61–62 / Fall pages 28–29 match a prior API PDF at 1.61% and 1.45% MAE. Outputs 63, 64, and 66 have exact source overlays after the prior export exposed clipping, table corruption, and overlap; fresh render verification remains open. Output 71 fits in its existing 120 dpi current-preview render. Output 72 retains a full-slide source crop. Outputs 67–75 have 9 pt professor-ready notes with original suffixes preserved. Round 168 added output 81 (Last Time recap) before output 82 (complete Today frame), matching Randomized PDF page 5 / Keynote order 5 / source ID `1720828`; both note texts and 9 pt runs were read back, but thumbnail verification is pending. The Randomized Keynote audit is at `../.build/wip-batch-06/round68-source-audit/randomized-builds.csv` (225 build-chunk rows). Batch 6 remains WIP; full source/build reconciliation, full visual review, independent pass, notes/order/package checks, and acceptance remain open. Round 171 removed overlapping decorative arrows from output 80 and Round 173 set its long oracle bullet to 32 pt; a fresh 120 dpi API export shows the text and diagram fit. See [Round 171 visual review](final-batches/batch-06-round171-output80-visual-review.csv). Round 170 source review identifies output 83 as page 6 / static Keynote order 6 (zero builds); output 84 is the Property-Based Testing candidate for order 7 / source ID 2143528 (five events, 12 chunks), with meaningful state grouping open. Round 169 resolved the apparent output 79 right-edge crop as a source crosswalk error: its comparison image came from an older 30-page PDF, while the selected Fall 2026 source is the 25-page PDF. The saved output 79 render matches selected Fall page 3 with all diagram elements in frame; no crop repair is warranted. Its source Keynote audit is order 3 / ID 2137805 with 47 builds and 51 chunks; state mapping remains open.

The paragraph above is the earlier Round 171–174 checkpoint, retained as historical context. It is superseded by Round 180 for current deck revision and fresh visual findings.

Output 45 / source page 25 is visually matched to Keynote order 30 / source slide ID `2860744`. The source audit records seven events and nine chunks; its `All at Once` drop-build removes the source professor-photo element while the remaining paragraph reveals form the cumulative sequence. The exact source frame match is recorded in the [source crosswalk](final-batches/batch-06-source-keynote-crosswalk.csv); native expansion and notes are next. Full source/build reconciliation, full-deck visual review, independent second pass, notes/order/package checks, and acceptance remain open.

**Batch 6 Round 83 update:** The native WIP is at revision `c4UpHhf5p4hLzg` and has 72 ordered slides. Outputs 7–9 expand Keynote order 11's events cumulatively (baseline, +M1, +M1+M2), with the complete selected Fall source frame retained at output 10. The fresh 72-page API PDF is 3,671,431 bytes, SHA256 `3ebcc01dc65a3e50028dd2e5a024364b2624bc6d4756f1d5056373b8ab7cbb12`. All pages 7–10 were rendered at 120 dpi and inspected; the sequence is clear and no new clipping appears. Native order readback confirms 72 mapped slides and 72 speaker-note objects. The current source map has 72 rows. Continue at output 11; Batch 6 remains WIP.

**Batch 6 Round 84 update:** The native WIP is now revision `h2_xN1melLrVyw` with 75 slides. Outputs 11–13 expand Keynote order 12 into prompt/T1–T3 input lines, M1 and M2 result groups, then M3 result group; full Fall page 7 remains output 14. Fresh API PDF: 75 pages, 3,695,775 bytes, SHA256 `1897f626355b9cff8aa2cc2b4ac727a1fa23f4bd1e3061a42bc839324fe13e87`. Outputs 11–14 were inspected at 120 dpi, with all text and marks visible and no new clipping. Native readback confirms 75 slides and 75 notes objects. The source map now has 75 ordered rows; full Batch 6 review and acceptance remain open. Current build-state ledger: [Rounds 83–84](final-batches/batch-06-round83-output07-09-build-expansion-review.csv).

### Historical Batch 6 Round 110 — outputs 29–32 review (superseded by Round 216)

Round 110 reviewed an older 78-slide revision and its PASS is not evidence for the current 106-slide deck. Round 216 rechecked current API PDF pages 28–44 individually and visually. Current outputs 28–31 / Mutation Testing pages 19–22 show the full-bullet frame and code states in order: baseline `return head`, `return 0`, `return newNode` plus `return last`, and `null == head` with `return head`. The direct Keynote frames confirm these later code states. The selected Fall static pages do not show intermediate bullet reveals, so the current static-frame treatment is source-faithful to the selected PDF; compare build sequence evidence before deciding whether more static states are required.

For Keynote order 28 / selected Fall page 23, current outputs 32–38 show the baseline followed by five cumulative explanatory bullets and the final diagonal takeaway. The final overlay crosses the mutant code panel in both the source frame and WIP. Outputs 39–44 show the six-state order 29 / page 24 factoids sequence. No deck edit was made during Round 216. Batch 6 remains WIP; the map records page-by-page evidence.

### Batch 6 Round 108 — output 28 callout text repair

Output 28 / native `p19` / Mutation Testing PDF page 18 / candidate Keynote order 23 showed eleven callout word fragments with malformed imported transforms; they overlapped body text and test examples. A revision-guarded Slides API update at revision `2828QxXGwFR31w` removed those malformed text fragments and recreated each callout sentence as editable text inside the existing blue arrow. The callouts are now readable in the fresh 120 dpi output render at `out/.build/wip-batch-06/round108-final-page-28.png`. The fresh API PDF has 78 pages, 4,338,976 bytes, SHA256 `b69aa782bc23672601f48a569bbd56e055f4eec036ec2d75b430993d12e19890`; current deck revision is `0mBbJE1-W2yDuA`. The source frame retains a distinct arrow/text rotation and exact placement; those differences and the source slide’s two decoded build chunks still need careful comparison and mapping. This targeted repair does not pass the full-slide gate. The [live 78-row map](final-batches/batch-06-wip-source-map.csv) records the repair.

### Batch 6 Round 82 — output 7 content repair

The active WIP `p7` maps to `10-408st-mutation-testing.pdf` page 6 / Keynote order 11. Its prior editable mutant definition came from a different source state; the mapped Fall PDF asks how well the three tests detect each mutant. At revision `xd0UkKZYJP5oeA`, a revision-guarded Slides API update removed the obsolete definition and its empty bullet, added an editable 30 pt question/test block, and retained the original program and all three mutant code panels. The write returned revision `CcLYb2Lom6xAQg`. Fresh API PDF: 69 pages, 3,656,962 bytes, SHA256 `d1e601dfe1707c0f21e5616ded6bdd5da1b67675446156cc3c241f6c812dd43a`. Output 7 was rendered at 120 dpi and inspected; the prompt and T1–T3 examples fit clearly in the right-hand area and mutant panels remain visible. Output 8 is the subsequent source page and keeps its Observe callout. Batch 6 remains WIP and unaccepted. Scratch files remain under ignored `out/.build/wip-batch-06/round82-output07-repaired/`.

**File retention rule (user direction, 2026-12-13):** During ordinary work, do not delete files, including temporary, failed, or superseded artifacts. File removal belongs only to a separate, explicitly requested cleanup after preparing and sharing an exact-path manifest and receiving separate approval. Remove only approved paths and verify; preserve the manifest and ledger. A zero-byte placeholder from a failed export was removed during an earlier round before the user clarified the retention rule; no files have been removed since.

All round records below this checkpoint are dated evidence and may describe superseded revisions, queues, or open findings. Batches 1–5 are accepted in the conversion pipeline; Batches 1–3 Pass 2 are complete and further Pass 2 work is deferred. The exact-path cleanup manifest [here](final-batches/cleanup-candidate-file-paths-2026-12-13.txt) recorded 708 workspace files, all user-approved, deleted and verified absent; the manifest remains preserved. Current Batch 6 status: fresh Slides API readback confirms 102 slides at revision `pJex4eM3MxUpnQ`; the 102-row map matches live slide order and unique IDs. Round 168 inserted output 81 as the Last Time recap before output 82’s complete Today frame for Randomized page 5 / Keynote order 5; fresh full-size visual review of these is open. Round 171/173 removed overlapping decorative arrows from output 80 and reduced its long oracle bullet to 32 pt; fresh 120 dpi API PDF confirms the text and diagram fit. Output 83 is a strong candidate match to Keynote order 7 / source ID 2143528 (five events, 12 chunks), with exact frame match/state grouping open. Randomized source audit contains 225 chunks. Fresh export checks for overlays on 54–56, 63–64, and 66 remain open. Continue source/build mapping and page-by-page visual review, then complete independent second pass, native order/notes/package checks, and acceptance. Keep the live STATUS Doc aligned after milestones and about hourly during sustained work. `GOAL.md` remains unchanged.

### Batch 1 Pass 2 — spoken soundtracks and current-render verification

The accepted native deck was reviewed in place and renamed with the `- Pass 2` suffix. Fresh Slides API readback confirms 272 slides at revision `YDEkCIYxF9ajtQ`; 238 instructional slides have natural, longer, professor-ready Soundtrack narration, while original notes remain below `=====`. Notes run metadata is explicitly 9 pt. The [acceptance follow-up](final-batches/batch-01-acceptance.md#batch-1-pass-2-follow-up--2026-12-12-americaindianaindianapolis) records visual results and the few source-level layout dispositions. A fresh 272-page Google API PDF was fetched through the connected Drive API and rendered locally inside `out/.build`; all 272 pages are pixel-identical to the inspected image set. Batch 2 Pass 2 is now complete; Batch 6 is the active audit.

### Batch 2 Pass 2 — spoken soundtracks and current-render verification

The accepted native deck was reviewed in place and renamed with the `- Pass 2` suffix. Fresh Slides API readback confirms 356 slides at revision `BK-Rc4m4MO6rdw`; all 354 instructional slides have professor-ready narration averaging 49 words (range 35–81), with administrative dividers left blank. Original notes are preserved exactly below `=====`, with all note runs explicitly 9 pt. On slide 257, the narration explains interface- and functionality-based partitioning through an array-search example: input types suggest null/empty/nonempty cases, while search behavior distinguishes absent, present once, and repeated targets. The updated note was read back and its original suffix verified. The fresh 356-page API PDF (8,880,202 bytes; SHA256 `ee2f3c0023832766ac9e12212947034c3cb191ef5341fec2ee1a7573735fb3a7`) is pixel-identical to the previously fully reviewed render; the 356-row order and visual/build review remains documented in the [Round 445 tracker](final-batches/batch-02-round445-independent-full-review.csv). See the [speaker-note ledger](final-batches/batch-02-pass2-speaker-notes.csv) and [acceptance follow-up](final-batches/batch-02-acceptance.md#batch-2-pass-2-follow-up-2026-12-12). Next is Batch 6 source/build reconciliation and review.

### Batch 6 source crosswalk checkpoint — 2026-12-13

The text-similarity page map is only a candidate generator. It produced a false candidate for Mutation Testing PDF page 4; visual comparison of the current Fall PDF and original Keynote contact sheet confirms page 4 matches Keynote order 7. The [initial 10-row source-to-Keynote extract](final-batches/batch-06-source-keynote-crosswalk.csv) records only early Mutation Testing candidates; it is not the full 67-page crosswalk. Build and verify the remaining rows before using it to direct edits. Ordered contact sheets have now produced visual correspondence candidates for all 25 Randomized Testing pages and all 42 Mutation Testing pages. That does not complete exact source-version or build-state reconciliation: page-level checks remain open across the crosswalk. Older notes that pages 11–14 and 39 await any visual identification are superseded; the key unresolved gate is exact correspondence and meaningful build-state coverage, not candidate existence. Do not expand builds from unverified candidate rows.

### Batch 6 Round 68 — current API and source audit

The canonical Drive WIP [CS408 Batch 6 - WIP - needs fixes](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) was initially read through the connected Slides API at revision `JqRC3C52HV6E4Q`: 69 native slides in 4:3 format. The initial API PDF had 69 pages, 3,685,035 bytes, SHA256 `a77bb369f13d5e4733162ac745272cbc75de2f68ce94f0001ffb8ed31108b05c`. API metadata confirmed one 9 pt note run per original slide. The initial 69-row map ordered output 1 divider; outputs 2–43, Mutation Testing pages 1–42; output 44 divider; outputs 45–69, Randomized Testing pages 1–25. Round 83 added three cumulative build states and shifted following outputs; the current 72-row map is linked above.

The local source PDFs have 42 and 25 pages. The source Keynote audits identify 37 build-bearing slides in each deck. The current imported WIP map describes source pages as static imports, so it does not yet represent the identified cumulative build states. Comparison contact sheets were generated at 120 dpi for all 69 outputs and screened; this screening is not a slide-by-slide full-size source/build review. Reconcile source builds, add meaningful static cumulative states, then repair and individually review the complete output in exact source order. Batch 6 remains WIP, and no acceptance claim is made. Persistent state: [source map](final-batches/batch-06-wip-source-map.csv), [Mutation audit](../.build/wip-batch-06/round68-source-audit/mutation-builds.csv), [Randomized audit](../.build/wip-batch-06/round68-source-audit/randomized-builds.csv), and API PDF under `out/.build/wip-batch-06/google-export/fresh-current-api-review-20261212/`.

### Batch 6 Round 69 — output 5 / Mutation Testing source page 4 API recheck

At Slides API revision `JqRC3C52HV6E4Q`, native slide `p5` has two page elements, including its full-slide source image; the current 69-page API PDF's page 5 visibly contains the Mutation Testing source page 4 image and its content/composition matches the selected source PDF page. The earlier “empty p5” concern is not a blank-slide defect. Separately, the Mutation source audit has a row for Keynote slide order 5 with one seven-chunk By Paragraph build, but its `source_candidate_alignment` field is `not checked` and its `reference_pdf_page` field is empty. That audit row cannot yet be assigned to WIP p5 or any selected PDF page. First reconcile Keynote slide identities to the selected Fall PDF; then decide which meaningful build states need static outputs and update the map before editing. No Slides API write was made in this check. The [map row](final-batches/batch-06-wip-source-map.csv), source audit, and current API render preserve the evidence.

### Batch 6 Round 74 — full contact-sheet screen and targeted visual repairs

The current live deck was read through the Slides API at revision `3lziM391PWIj6Q`; it has 69 slides. The complete PDF exported by the connected Slides/Drive API has 69 pages, 3,685,109 bytes, SHA256 `e60dd813409e68c2bbe8203d4da026c50cb517abcc111ae996acf968435b8052`. Full-deck contact sheets were rendered locally at 120 dpi and screened. Output 51 / Randomized Testing PDF page 7 / Keynote order 7 received a 0.65 white wash below all duplicated native foreground objects; its source alpha-masked logo was replaced from page-7 PDF image/mask data. The wash improves readability, while the logo's rectangular appearance remains an open source-parity check. Output 52 / PDF page 8 / Keynote order 8 had black text over a dark photo; a 0.65 white wash was added below its 32 preserved foreground objects. A fresh API PDF confirms the text and code remain legible and within the code frame. The [Round 74 ledger](final-batches/batch-06-round74-targeted-visual-repair-review.csv) records both. The full-size review of the other 67 slides, all page/build-state reconciliation, independent second pass, package checks, and Batch 6 acceptance remain open; the deck stays WIP.

### Batch 6 Round 75 — output 16 reference fit

The deck at revision `PRRwkEpaSLfggw` was exported by the connected API to a complete 69-page PDF (3,685,099 bytes; SHA256 `c2e1abeeb2d80284af5ac80a247c5b9c8b26486fe0dc1bbcb7abe635c52e25fc`). Full-size comparison of output 16 / Mutation Testing PDF page 15 / original Keynote order 20 found its final reference DOI clipped at the bottom edge. The ten citation text objects were reduced from 20 pt to 16 pt with their existing bold and link styling preserved. The fresh API PDF page 16 shows all three citations, including the final DOI, inside the slide. The [Round 75 ledger](final-batches/batch-06-round75-targeted-fullsize-review.csv) records the repair. Batch 6 remains WIP; the full-size review of the other slides, source/build reconciliation, independent pass, and acceptance checks continue.

### Batch 6 Round 76 — output 63 table/text clearance

The current deck revision `-VLu-PnT36KrBQ` has a complete 69-page API export (3,685,105 bytes; SHA256 `ea175facea4685ae95a6476361fe02e2ba5345181338d1c43d4ba1a3720ec4cd`). Full-size comparison of output 63 / Randomized Testing PDF page 19 / Keynote order 19 found its first explanatory line encroaching on the adjacent table. The three-line paragraph was reduced from 33 pt to 29 pt, preserving its emphasis. Fresh API page 63 shows a clear gap and all words readable. See the [Round 76 ledger](final-batches/batch-06-round76-targeted-fullsize-review.csv). Batch 6 remains WIP; full-size reviews of the other slides, source/build reconciliation, independent pass, and acceptance checks continue.

### Batch 6 Round 78 — output 25 formula fit

At API revision `ZHwjLTkEMkzYdw`, the complete connected-API PDF has 69 pages, 3,685,161 bytes, and SHA256 `6eaf54bc440395b03c6242492dade34f5f3055d4ce9e4604988868ec50b3e0d7`. Full-size comparison of output 25 / Mutation Testing PDF page 24 / original Keynote order 29 showed two 24 pt imported formula lines wrapping into adjacent expressions and the diagram. Both editable formula text boxes were reduced to 18 pt with colors preserved. The fresh API page 25 render shows each expression on one line, clear spacing, and the diagram intact. See the [Round 78 ledger](final-batches/batch-06-round78-targeted-fullsize-review.csv). Batch 6 remains WIP; full-size review of the remaining slides, source/build reconciliation, independent pass, and acceptance checks continue.

### Batch 6 Round 80 — output 9 callout and answer-row fit

Fresh Slides API readback confirms native Batch 6 revision `5QB6QlrdXSQB4g`, 69 slides. The Drive API PDF export has 69 pages, 3,656,973 bytes, SHA256 `5cd797c177f40a15a19ce18f8baf09a8b9aa4c00817fa02db2f2111f414f90f3`. Full-size 120 dpi review of output 9 found the 20 pt Observe callout overlapping the T1–T3 answer rows. A revision-guarded API update set only those three editable answer lines to 28 pt. The current render shows all three complete expressions on one line, distinct from the blue callout, and readable; this is a real source-size departure from their previous 36 pt. The current render PDF is in `out/.build/wip-batch-06/round80-output09-callout-fit/presentation-r2.pdf`. Batch 6 remains WIP.

### Batch 6 Round 79 — outputs 6–9 source-mapped focused repair review

The canonical native WIP [CS408 Batch 6 - WIP - needs fixes](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) has 69 slides at revision `5QB6QlrdXSQB4g`. A fresh API export rendered locally at 120 dpi has 69 pages, 3,656,973 bytes, SHA256 `5cd797c177f40a15a19ce18f8baf09a8b9aa4c00817fa02db2f2111f414f90f3`.

Output 6 / Fall Mutation PDF page 5 / Keynote order 10 retains its native underline repair. Output 7 / PDF page 6 / order 11 maps to Keynote slide ID 2752267 and has three manual chunks; Round 82 now matches the mapped Fall source frame's test-detection prompt and T1–T3 values in editable text, preserving all three mutant panels. The 120 dpi output render was checked, but cumulative build expansion remains pending. Output 8 / PDF page 7 / order 12 / ID 3140059 has 14 chunks across four events. Three T1–T3 test-case lines were restored as editable 32 pt Source Code Pro text beneath the prompt; all nine mutant-result labels remain in place. The fresh render shows no overlap, but intermediate build states remain to be expanded. Output 9 / PDF page 8 / order 13 / ID 2781519 has one automatic callout build. Its editable blue callout is positioned over the code region as in the source, with the callout text reduced to 20 pt and fitted inside the box; the word “Observe” is natively underlined and the crossing line removed. The latest export shows all callout text legible. Output 10 / PDF page 9 / order 14 / ID 2784334 has 17 chunks across 15 events; state expansion remains pending.

The source map now records these exact page/order/ID/build links and distinguishes reviewed output geometry from unexpanded source animation states. The [Round 79 ledger](final-batches/batch-06-round79-output06-source-review.csv) includes focused evidence for outputs 6–9. This review is not the complete batch source/build review: remaining slides, unresolved crosswalk pages, output 51 logo parity, independent second pass, order/notes/package checks, and acceptance remain open. The displayed revision/export figures in this historical Round 79 entry were superseded by Round 80 above; use the current checkpoint.

### Batch 6 Round 79 — output 6 holiday phrase underline

The live WIP output 6 (`p6`) maps to selected Fall PDF page 5 / Keynote order 10. The original page renders the “must-have toys for this holiday season” bullet with a red underline. API readback found the editable phrase lacked underline and had an unrelated separate red line crossing its text. The repair removed that separate line (`p6_i126`) and applied native text underline to `p6_i127`, with `strikethrough=false`. A fresh connected Drive API PDF at revision `X-nqGXMOuORX9w` contains 69 pages, 3,656,982 bytes, SHA256 `587df47aaeaf15ef90fb593cd3379cbeb9cc982e1f5a6b2bd29cd074a3fd5ef0`; output 6 was rendered at 120 dpi and now matches the source emphasis with readable text. The live source map records outputs 6–10 against source pages 5–9; outputs 7–9 correspond to candidate Keynote orders 11–13 with 3, 14, and 1 decoded chunks, respectively. These are provisional identities pending direct visual/build-state verification and expansion. See [Round 79 review](final-batches/batch-06-round79-output06-source-review.csv) and the corrected [live source map](final-batches/batch-06-wip-source-map.csv). This targeted repair does not complete the full-size batch review or acceptance gate.

### Batch 5 Round 67 — accepted

Batch 5 is accepted in place as [CS408 Batch 5 - accepted - 265 slides (Round 67)](https://docs.google.com/presentation/d/1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo/edit), retaining Drive ID `1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo`, project-root parent, and Slides API revision `qXGxanXmPiZ0Sw`. Fresh post-rename outline readback confirms 265 unique native IDs in exact source-map order. The [acceptance record](final-batches/batch-05-acceptance.md) records source disposition and final checks.

The complete 65-page authoritative Fall Logic Coverage PDF maps one-to-one and in order to outputs 2–66. The exact Fall Keynote event IDs were unavailable; following the accepted Batch 4 method, its complete Fall PDF supplies all rendered source frames. Older Keynotes were excluded as non-authoritative. All 65 positions have individual full-size source comparisons, and the [Round 67 ledger](final-batches/batch-05-round67-logic-coverage-source-disposition.csv) records hashes and PASS results. Five footer-art repairs on outputs 35, 36, 38, 40, and 41 passed targeted source rechecks.

All 265 current renders are pixel-identical to the reviewed Round 49 set. Independent full-size source/build review covers all 265 map IDs: Round 40 covers 245 and Round 50 covers 20, with no missing or extra IDs. Fresh native order matches the 265-row map; notes readback confirms one 9 pt run per slide. All slides pass package validation in 14 contiguous API-exported parts. The fresh PDF has 265 pages, 4,151,192 bytes, SHA256 `05e9812facd870c6d59ef1432c29f6177daf9bccb7e969e018b08958cd6449e4`. Next work is Batch 6.

Usage percentages remain unavailable because the approved reader timed out while reading Codex `/status`.

### Batch 6 Rounds 198–200 — Mutation Testing outputs 17–23 visual review

**Historical Rounds 198–203; output 22 mismatch resolved in Round 213:** The Round 200/201 exports showed four panels despite API image replacement. Output 22's exact Keynote order 18 source is three panels with the lower-right black. Round 213 replaced its stale raster via a revision-guarded Slides API `replaceImage`; the fresh Round 213 PDF now visibly matches the verified source frame. See the [current checkpoint above](#round-213-current-api-checkpoint), [Round 198–200 review ledger](final-batches/batch-06-round198-outputs017-023-visual-review.csv), [Round 213 export/render](../.build/wip-batch-06/round213-output22-verify/), [106-row live source map](final-batches/batch-06-wip-source-map.csv), and [source/Keynote crosswalk](final-batches/batch-06-source-keynote-crosswalk.csv). The other Round 198–200 observations remain: output 19's blue question cards overlap code and mutant panels in both the WIP and Keynote order 15 source; output 20 matches order 16's two-panel frame; outputs 21 and 23 match their four-panel source frames. Batch 6 remains WIP; full source/build and visual review continue.

### Batch 6 Round 203 — order-32 outputs 53–54 API image repair

Using exact selected Mutation PDF page 27, reconstructed a baseline-only frame and a cumulative original-plus-M2 frame. Revision-guarded Slides API image replacements succeeded for outputs 53 and 54, yielding revision `nWtR0Yp69FF5rQ`; the 106-slide count and order remain unchanged. The source-derived candidate images were visually inspected at 1707×1280 and retain all text/code in bounds. Fresh Slides API thumbnails returned 1600×1200 references, but the connector exposed only inaccessible internal image pointers. The fresh PDF export helper failed to materialize its returned file reference, so live-render verification remains open; do not mark the repairs visually verified until a fresh API render is inspected. Outputs 55–64 still require source/build reconciliation and sequence disposition. See the [order-32 audit](final-batches/batch-06-round181-order32-current-state-audit.csv), [state plan](final-batches/batch-06-round181-order32-state-plan.csv), and candidate images in `../.build/wip-batch-06/round203-source-pages/`. Batch 6 remains WIP.

### Batch 6 Round 202 — outputs 24–28 focused appearance review

**Batch 6 outputs 24–28 focused review (Round 213):** The fresh 106-page API export was inspected at 120 dpi alongside original Mutation Testing Keynote orders 20–24 and the selected Fall page for output 28. The [five-row review ledger](final-batches/batch-06-round202-outputs024-028-visual-review.csv) records current evidence at revision `jpF-0cjW-C8x8g`: output 24 has a title line-break mismatch; 25 and 27 have source-present callouts whose WIP geometry covers body/test content and needs repair; 26 passes focused appearance; 28 is legible with its source/build sequence open. Output 22's former export mismatch is resolved in Round 213. Batch 6 remains WIP; continue repairs, source/build reconciliation and slide-by-slide review.

## Historical conversion rounds (dated evidence; current batch status is above)

### Historical Batch 5 Round 49 — opening Active Logic build states and full-deck reconciliation

The fresh Slides API outline confirms 265 ordered slides at revision qXGxanXmPiZ0Sw. Round 49 added 16 editable cumulative states for Active Logic Coverage source pages 5–6: outputs 78–87 reveal the truth table row by row, output 88 is the complete table and observation callout, outputs 89–94 reveal Game Plan paragraphs, and output 95 is complete. All 18 states were inspected full-size against the exact source and ordered Keynote chunks, and native API readback confirmed the new states and 9 pt notes. The fresh API PDF has 265 pages, 4,151,192 bytes, SHA256 05e9812facd870c6d59ef1432c29f6177daf9bccb7e969e018b08958cd6449e4.

The full-deck reconciliation compared all 249 then-existing slides by stable native ID: all were pixel-identical to Round 46, and all 16 newly added frames had focused review evidence. Five source-footer repairs on outputs 35, 36, 38, 40, and 41 were source-checked. At that checkpoint, the open source/build queue was 65 Logic Coverage pages (outputs 2–66). This pre-acceptance checkpoint was superseded by Rounds 50–67 and the accepted Batch 5 record above. See the [Round 49 focused review](final-batches/batch-05-round49-opening-active-build-review.csv), [265-slide reconciliation](final-batches/batch-05-round49-full-deck-render-reconciliation.csv), and [current map](final-batches/batch-05-wip-source-map.csv).

### Historical Batch 5 Round 48 — opening Active Logic source/build queue correction

Round 48 confirmed that Keynote orders 5 and 6 had 11 and 7 ordered chunks and corrected the source/build queue to 67 positions: outputs 2–66 plus outputs 78–79. Round 49 completed the 18 cumulative states and reduced the remaining queue to outputs 2–66.

### Historical Batch 5 Round 47 — static source pages 22–23
Round 47 closed the review flags on outputs 140–141: selected Fall Keynote orders 23–24 have zero decoded builds/chunks, current 120 dpi API renders match exact Fall PDF pages 22–23, and prior independent visual review passed. Its 67-position source/build queue and 249-row map were later superseded. Round 49 completed orders 5–6 at outputs 78–95; only Logic Coverage outputs 2–66 (65 source pages) remain in that queue. See [Round 47 static-page review](final-batches/batch-05-round47-static-pages22-23-review.csv).

### Historical Batch 5 Round 46 — Active Clause pages 11–13 cumulative states and full-deck reconciliation

At revision y2_uC-K_g0EW_A, expanded source order 12 / PDF page 11 to two states around the editable Table 1H appearance; source order 13 / page 12 to three states (before table/banner, table before banner pop, final table plus banner); and source order 14 / page 13 to two states around the editable under-what callout pop. Order 15 / page 14 has no decoded builds and remains one static state. Focused outputs 86–93 passed visual review against exact source pages. This 249-slide checkpoint and its 67-position source/build queue were superseded by Round 49; see the current 265-slide status above. The eight focused states remain part of the 20-frame independent second-pass queue.

### Historical Batch 5 Round 43 — transparent source-footer repairs and full-deck reconciliation (superseded by Rounds 77 and 67)

Replaced the opaque raster strips on outputs 35, 36, 38, 40, and 41 with transparent source-derived footer art through revision-guarded Slides API `replaceImage` requests. Fresh Slides API readback confirms 245 ordered slides at revision `8OmCITQOBE7Zvw`; the connected-API PDF has 245 pages, 4,068,836 bytes, SHA256 `c3f47ddaaca8d3b5a379a590ba658288ad39ca5fc2352bfa32bc3b17193b0867`. Each of the five changed pages was inspected at 120 dpi against its mapped source page. The CC line, code frame and brace, truth-table rows, labels, and footnote remain visible, and the source footer figures match. The other 240 renders are pixel-identical to their Round 40 independently reviewed images. Native order readback matches the 245-row map; every slide has a notes object and the preceding current notes-content audit found one 9 pt run per slide. The five footer defects are closed. The current map still has 79 static-import output positions where meaningful source builds remain unverified (2–66, 68, 76–81, 85–89, 136–137); resolving them may add cumulative states and increase slide count. This Round 43 repair was later replaced by the Round 77 footer correction and the accepted Round 67 deck; see the current result above. See [the five-slide source review](final-batches/batch-05-round43-transparent-footer-repair-review.csv), [245-row render reconciliation](final-batches/batch-05-round43-full-deck-render-reconciliation.csv), and [current source map](final-batches/batch-05-wip-source-map.csv).

### Historical Batch 5 Round 42 — failed layer-order test and restored baseline

Fresh Slides API readback confirms 245 ordered slides at revision `QFZGcRDIF3vvjA`. Current native readback also confirms 245 speaker-notes runs, exactly one per slide and all 9 pt. The connected Drive API export was materialized with the documented receiver: 245 pages, 4,074,359 bytes, SHA256 `26b1f1ec2d5e7c27edfcb2216b639807c7d7d1d02cd85528012ecc29c545517f`, matching the previously reviewed footer-strip baseline byte for byte. I tested moving each footer strip behind the native elements, then bringing native elements forward; output 41 showed duplicated table labels and footnote. That experiment was reverted with revision-guarded `BRING_TO_FRONT` updates. The restored current render was inspected at 120 dpi on outputs 35, 36, 38, 40, and 41 against exact source pages 34, 35, 37, 39, and 40. The content still has the lower-region raster/native editability conflict on outputs 35, 36, 38, and 41; output 41 also shows a small double edge at the C1 label. Output 40 awaits full comparison disposition. These five remain open; the 240/245 Round 40 result is from an older revision and is not a current-revision score. See the [Round 42 focused recheck](final-batches/batch-05-round42-footer-layer-review.csv), [Round 40 full-batch ledger](final-batches/batch-05-round40-independent-second-pass.csv), and [Round 41 source-strip review](final-batches/batch-05-round41-footer-art-review.csv). Next: repair or replace the footer treatment so source art remains without hiding or duplicating native content, then export and compare affected pages against source.

### Historical Batch 5 Round 77 — footer-art correction and region/editability review

Fresh connected Slides API readback at revision `lyatYNTSysgr-g` confirms 245 ordered slides; the exported PDF has 245 pages, 4,074,359 bytes, SHA256 `26b1f1ec2d5e7c27edfcb2216b639807c7d7d1d02cd85528012ecc29c545517f`. Replaced the five previously incorrect footer-art images on outputs 35, 36, 38, 40, and 41 with exact source-derived opaque footer strips, exported again, and visually inspected each updated full-size page against its exact source. The gnome placements now match source. However, the opaque strips rasterize content within their lower bands on outputs 35, 36, 38, and 41; their native text/code/table elements remain underneath, hidden by the raster. Output 40’s text ends above the strip but its full comparison is not yet dispositioned. All five remain open pending a region-level editable repair or justified individual-region fallback and fresh review. See the [Round 41 review](final-batches/batch-05-round41-footer-art-review.csv). The previous 240/245 result remains the last complete full-batch count. Round 42 restored this export byte for byte after the failed layer-order experiment. Rounds 77 and 67 later superseded this footer treatment; see the current accepted status above.

### Historical Batch 5 Round 36 — page 45 build expansion and pages 46–49 source review

Batch 5 is live at 239 ordered Slides API slides, revision `npfKnPNbCkcHPg`. Round 36 expanded source PDF page 45 / Keynote order47 from one static final state into six editable cumulative states at outputs 230–235; each was reviewed against the exact page and decoded chunk sequence at 120 dpi. Output229 / source page 44 was visually checked. Output236 / page46 has a restored editable `a ⇔ (b ∧ c)` header and its truth table is intact. Outputs237–238 / pages47–48 now match the text-only sources after removal of extra imported table elements; explanatory text remains. Output 239 / page49 matches the recap source. The current API PDF is 239 pages, 3,755,800 bytes, SHA256 `04466a36fe982cca28811ddeb6c71b963242c098ef688d8d25f0fd920f32698a`; 9 pt notes were confirmed on all 11 latest slides. See the [page 45 six-state review](final-batches/batch-05-round36-page45-build-review.csv), [pages44 and46–49 visual review](final-batches/batch-05-round36-pages46-49-review.csv), and [239-row live map](final-batches/batch-05-wip-source-map.csv). Remaining: source/build reconciliation and independent full-batch second pass of all 239 slides, followed by native order/notes/package audit and acceptance gates.

### Historical Batch 5 Round32 — page 38 seven-state build and visual review

Outputs 216–222 / `b5p105s1`–`b5p105s6`, `p105` map to Active Logic Coverage source page 38 / Keynote order 40. Seven source chunks map to native objects and were inspected at 120 dpi in order. The connected-API PDF is 234 pages, 3,657,113 bytes, SHA256 `08ac1a9e319325d157f510d4d0094b155c0ce7d4231a47ffa975f0f9a6900518` at revision `-cKQdKcUY1ZbXg`. See the [Round32 ledger](final-batches/batch-05-round32-page38-build-review.csv), [crosswalk](final-batches/batch-05-round32-page38-build-review.csv), and [current map](final-batches/batch-05-wip-source-map.csv). Round34 later repaired and visually reviewed outputs225–227.

### Historical Batch 5 Round33 — page 39 two-state build and visual review

Outputs 223–224 / `b5p106s1`, `p106` map to Active Logic Coverage source page 39 / Keynote order 41. Two source All-at-Once chunks map to the editable CACC values table and oval callout. The first state shows the table and setup; the second adds the callout. The source has no transition. Fresh API readback confirms the sequence before the next source slide and nine-point notes remain on both outputs. The connected-API PDF has 234 pages, 3,657,113 bytes, SHA256 `08ac1a9e319325d157f510d4d0094b155c0ce7d4231a47ffa975f0f9a6900518` at revision `-cKQdKcUY1ZbXg`. Both states were inspected at 120 dpi. The final state matches source content and layout with minor renderer/font metrics. See the [Round33 review ledger](final-batches/batch-05-round33-page39-build-review.csv), [editable-object crosswalk](final-batches/batch-05-round33-page39-build-review.csv), and [current map](final-batches/batch-05-wip-source-map.csv). At that checkpoint, next was output225 / `p107` / source page40 / Keynote order42; Round34 later repaired and reviewed outputs225–227. This historical checkpoint is superseded by Batch 5 acceptance above.

### Historical Batch 5 Round30 — page 35 static review and font-fit repair

Output 208 / native `p102` is Active Logic Coverage source PDF page 35 / Keynote order 37. The source build audit identifies zero decoded builds and zero chunks, so one static state is correct. A fresh Slides API read at revision `Kn9JXsZF2C1UIQ` confirms nine native elements and the question label’s bold styling. The title and callout now use Helvetica Neue, matching the embedded source font. Both question lines are 30 pt, reduced from 36 pt to fit the callout; the `Question` label is bold. The new 120 dpi API render retains the complete wording, keeps both lines within the translucent frame, and has no added clipping or overlap. The fresh 222-page API PDF is 3,612,298 bytes, SHA256 `d79285116b68c869fa1352a29417064b6d9e1388da795ab47dd4e8049aff432b`. Compared with Round28, outputs 1–207 and 209–222 are byte-identical by output order; p102 is the only intended visual difference. See the [static review](final-batches/batch-05-round30-page35-static-review.csv), [222-slide render reconciliation](final-batches/batch-05-round30-output001-222-render-reconciliation.csv), and [source/build sequence audit](../.build/wip-batch-05/round58-source/09-active-logic-build-sequences.csv). Next was output 209 / p103 / source page 36 / Keynote order 38. This historical WIP checkpoint is superseded by the accepted Batch 5 status above.
### Historical Batch 5 Round 22 — 212-slide checkpoint (superseded by Rounds 24 and 26)
At the Round22 checkpoint, Batch 5 had 212 ordered Slides API slides at revision PkFsy8pEXWNFhw and a 212-page PDF of 3,588,441 bytes (SHA256 a64242d209ba15d55c9c506e3832c91a55d466b24dd50de2386e682168ea30fc). Outputs 185–194 / Active Logic Coverage page 31 / order 32 showed nine cumulative states and the complete p98; the missing gnome illustrations were restored. Output 195 / page 32 / order 33 / p99 had only an initial preview at that checkpoint, so its detailed review was still pending then. Round24 later completed the page-32 review and Round26 completed page 33. The [Round22 reconciliation](final-batches/batch-05-round22-output001-212-render-reconciliation.csv), [page 31 crosswalk](final-batches/batch-05-round22-page31-build-object-crosswalk.csv), and [illustration map](final-batches/batch-05-round22-page31-illustration-restoration.csv) preserve that evidence; the current [222-row source map](final-batches/batch-05-wip-source-map.csv) tracks the live deck.

Batches 1–4 are accepted; Batches 5–16 remain WIP. Batch 5 remains WIP with 203 ordered Slides API slides at revision 3ZWZhshi9vPUTA. Its fresh connected-API PDF has 203 pages, 3,538,382 bytes, SHA256 cdf09d4e38e2ce465bbe408963e2be78cd1a03ce5d2d50029c871755f4367d4c. Outputs 138–145 (source page 24/order 25), 146–151 (page 25/order 26), 152–160 (page 26/order 27), static output 161 (page 27/order 28), and page 28 states 162–174 remain checked. Page 29/order 30 outputs 175–183 were individually inspected at 120 dpi: eight By Row clones reveal the table header then C1–C7, and complete p96 at output 183 matches source page 29. Page 30/order 31 output 184 is one static state for its single All at Once / apple:bc-pop chunk; native p97 has 28 editable elements, 9 pt notes, and matches the exact source at 120 dpi. All 195 prior renders match Round20 byte-for-byte by native slide ID; the eight page 29 clones are the only new states, with zero mismatches. Remaining source/build reconciliation, independent full-batch second pass, native-package audit, acceptance, and rename remain open. Next: source page 31/Keynote order 32/output 185/native p98, with ten By Paragraph chunks; omit its source dissolve transition under the project rule. See the [203-row current source map](final-batches/batch-05-wip-source-map.csv), [Round21 reconciliation](final-batches/batch-05-round21-output001-203-render-reconciliation.csv), [page 29 crosswalk](final-batches/batch-05-round21-page29-build-object-crosswalk.csv), and [page 30 crosswalk](final-batches/batch-05-round21-page30-build-object-crosswalk.csv). All slide reads, edits, exports, and downloads use connected Drive/Slides APIs.

### Historical Batch 5 Round 26 — page 33 five-state build and full-render reconciliation

Outputs 196–199 are four native cumulative clones; output 200 / native p100 is the complete state for Active Logic Coverage source page 33 / Keynote order 34. The source audit maps Keynote slide 4425779 / node 4425782 / build 4425781 / drawable 4425827 to five ordered By Paragraph chunks with archive IDs 4425808, 4425797, 4425824, 4425784, and 4425818. The five states were inspected individually at 120 dpi against the exact source page and build order. All source content and bold emphasis appear in order, the final state matches the source, and no added clipping or overlap was observed. Native API readback confirms 5/9/17/28/37 page elements, cumulative content, 9 pt notes, and revision 0fz5GCd9bKPkMQ.

The fresh connected-API PDF has 216 pages, 3,596,861 bytes, SHA256 3dcd4964c11d0ffa2fa131b8c8a799996bdb491e0dcf5bd12fbb175b8ac58265. Compared by native slide ID, all 212 pre-existing PNG renders match the Round25 review byte-for-byte; the four new clones are the only changes. See the [five-row review](final-batches/batch-05-round26-page33-build-review.csv), [source/build crosswalk](final-batches/batch-05-round26-page33-build-object-crosswalk.csv), [216-row render reconciliation](final-batches/batch-05-round26-output001-216-render-reconciliation.csv), and [current source map](final-batches/batch-05-wip-source-map.csv). Next was output 201 / p101 / source page 34 / order 35. This historical checkpoint is superseded by the accepted Batch 5 status above.
### Historical Batch 5 Round 24 — page 32 static review and font repair

Output 195 / native `p99` is Active Logic Coverage source PDF page 32 / Keynote order 33. The source audit has no decoded object builds or transition, so one static state represents the slide. The first API render used Arial, which made the text run wider than the source. A revision-guarded Slides API update set Source Sans Pro on all 20 text elements and restored source bold on “informally,” “Certification tools:,” and “Compilers:.” Native readback confirms the font runs, bold weights, and 9 pt speaker notes. The fresh 212-page connected-API PDF at revision `8FQO6hTan-MSVg` embeds SourceSansPro-Regular and SourceSansPro-Bold. At 120 dpi, output 195 matches the source title, background, panels, text, and line wraps, with no added clipping or overlap. See the [Round24 static review](final-batches/batch-05-round24-page32-static-review.csv) and [current source map](final-batches/batch-05-wip-source-map.csv).

### Historical Batch 5 Round 18 — page 24 heading overlay repair and visual hold (superseded by Round20)

The Round17 contact sheet exposed output 138’s wrong b heading. A revision-guarded Slides API update at lTe_dkzrTcv1Jg masks the heading band and puts duplicates of the native bullet and correctly styled p heading above the source image. Current live readback confirms the 10-inch-wide white band at y=196 pt, its 64.0157 pt height, the p heading text, and the top z-order. The connected Drive export returned a file reference without a workspace path or inline bytes; the renderer could not produce a current-revision PDF. Output 138 remains on visual hold until a fresh API export is rendered. See the [repair API audit](final-batches/batch-05-round18-page24-heading-overlay-api-audit.csv), [corrected page-24 review row](final-batches/batch-05-round17-page24-build-state-review.csv), and [current 170-row map](final-batches/batch-05-wip-source-map.csv).

### Historical Batch 5 Round 17 — page 24 build states and prior full-deck render

The prior API export had 170 pages at revision Zmrjh8_UxoNXmQ and was rendered at 120 dpi. It added seven cumulative static states for active-logic PDF page 24 / Keynote order 25 at outputs 138–144, followed by complete native p91 at 145. The full-size contact sheet is useful for reviewing sequence but its output-138 heading error means this round does not complete visual acceptance of the new states. Outputs 136–137 carry the prior successful static reviews for page22 and page23. See the [Round17 full-batch ledger](final-batches/batch-05-round17-output001-170-full-batch-review.csv), [page-24 state review](final-batches/batch-05-round17-page24-build-state-review.csv), [page-24 object map](final-batches/batch-05-round17-page24-build-object-map.csv), [source comparison](final-batches/batch-05-round17-page24-source-render-comparison.csv), and [contact-sheet review](final-batches/batch-05-round17-contact-sheet-review.csv).

### Historical Batch 5 Round 16 — active page 20 build and page 21 repair

Round16 expanded page20 / order21 into ten cumulative states at outputs 125–134, restored source emphasis on the final table state, and corrected two lattice relations on static page21 / order22 / output135 through the Slides API. Its 163-page render and review remain historical; Round17 added page22, page23, and page24 states. The current independent full-batch second pass, current-revision render, source/build reconciliation, native-package audit, acceptance, and rename remain open.

### Historical Batch 5 Round 14 — active page 18 six-state build and full-deck review

Active-source PDF page 18 / Keynote order 19 contains one By Paragraph event with six chunks. Five revision-guarded native duplicates of `p85` precede the complete source slide: output 109 shows the predicate prompt; output 110 adds the test-set question; output 111 adds an example test set; outputs 112 and 113 add criteria A and B; output 114 / native `p85` adds criterion C and is the complete state. All six were inspected full-size against the exact source and ordered chunks. Each successive state shows the expected additions, with no added clipping or overlap; the final state matches the source layout and content with minor font/rasterization differences.

The live API readback confirms 145 slides at revision `tyxwLbxuTOo-GQ`, outputs 109–114 in the expected order, and one 9 pt speaker-notes run on all 145 slides. The fresh API PDF has 145 pages, 3,302,800 bytes, SHA256 `ae3297aeeae589222516a785bb74de23235a29b0a2e5025d596acacca2d8ba54`. It was rendered at 120 dpi; all 145 slides were screened across 19 contact sheets. All 140 pre-existing native slide IDs match Round13 PNG-byte-for-byte. This was a historical review checkpoint; the later Round 67 acceptance record above documents the completed source/build, second-pass, package, and rename gates.

The PDF was obtained through the connected Slides/Drive API and rendered under ignored workspace `.build`; no curl, shell/network downloader, or `/tmp` file was used. See the [six-state review](final-batches/batch-05-round14-page18-build-state-review.csv), [145-row ledger](final-batches/batch-05-round14-output001-145-full-batch-review.csv), [render delta](../.build/wip-batch-05/round63-page18/render-delta-by-native-slide-id.csv), [native order/notes audit](final-batches/batch-05-round14-native-order-notes-audit.csv), [current source map](final-batches/batch-05-wip-source-map.csv), and [source-page comparison](final-batches/batch-05-round14-native-order-notes-audit.csv).

### Historical Batch 5 Round 13 — active page 17 four-state build and full-deck first pass

Active-source PDF page 17 / Keynote order 18 contains one By Paragraph event with four chunks. Three revision-guarded native duplicates of `p84` precede the complete source slide: output 105 shows the introductory statement; output 106 adds criterion A; output 107 adds criterion B; and output 108 / native `p84` adds criterion C and is the complete state. The source-object groups and order were read from Keynote and confirmed against live Slides API page elements. All four states were inspected full-size at 120 dpi. The final state matches source page 17 in content, emphasis, and layout, with minor font/rasterization differences and no added clipping or overlap.

The live API readback confirms 140 slides at revision `u60giBn-mCcffQ`, outputs 105–108 in the expected order, and one 9 pt speaker-notes run on all 140 slides. The fresh API PDF has 140 pages, 3,292,894 bytes, SHA256 `677ace8d628f618660e48a0f2f4c5802d8be4c9f8a5f177bde2704b80ccbe787`. It was rendered at 120 dpi; all 140 slides were screened in 12 contact sheets. All 137 pre-existing native slide IDs match Round61 PNG-byte-for-byte. The issue checker reports two intentional literal-bullet warnings on output 37. This was a historical review checkpoint; the later Round 67 acceptance record above documents the completed source/build, second-pass, package, and rename gates.

The export helper first received a streamed PDF reference without a workspace path. The connected Drive API fetch used the bounded inline compatibility path and the Slides receiver wrote the PDF under ignored `.build`; a long `pdftoppm` render finished in its workspace command session and was validated as 140 pages. No curl, shell/network downloader, or `/tmp` file was used. See the [four-state review](final-batches/batch-05-round13-page17-build-state-review.csv), [140-row ledger](final-batches/batch-05-round13-output001-140-full-batch-review.csv), [render delta](../.build/wip-batch-05/round62-page17/render-delta-by-native-slide-id.csv), [native order/notes audit](final-batches/batch-05-round13-native-order-notes-audit.csv), [current source map](final-batches/batch-05-wip-source-map.csv), and [source-page comparison](../.build/wip-batch-05/round62-page17/page17-source-render-comparison.csv).

### Historical Batch 5 Round 61 — active page 16, seven-state build and full-deck first pass

The source Keynote order 17 has one All-at-Once Observe callout followed by six By Paragraph chunks. Six editable copies of `p83` precede the complete source slide: output 98 shows the callout, output 99 adds Step 2, output 100 adds the Question 1 prompt, output 101 adds its formula continuation, outputs 102–103 add the two test assignments, and output 104 is the complete state with Question 2. All seven outputs 98–104 were individually inspected at 120 dpi; text and equations are legible, with no added clipping or overlap. The full 137-slide export is 3,286,809 bytes, SHA256 `b2e2cf4f8fec8595fdd28fa343e081fe1cc79007b7e6b65bc64d6482cd0094bd`, at revision `ru9ScPVTYPYcGQ`. Round61 contact sheets cover all outputs; all 131 prior native IDs are byte-identical to Round60. The source map and native order/9 pt notes audit cover all 137 slides. This remains first-pass review only. Next: source PDF page 17 / Keynote order 18 / current output 105; four By Paragraph chunks imply five ordered states. The independent full-batch second pass, native-package audit, and acceptance remain open.


### Historical Batch 5 Round 60 — active page 15, eight-state build and full current-render scan

The native WIP is 131 ordered slides at Slides API revision h1BBE5OaCG_kVg. The connected Slides API PDF contains 131 pages, 3,270,045 bytes, SHA256 f0d0cf1ca48836b6d1c36571ae8394533516078d5584d95c08cf56f4046cbf60. It was rendered at 120 dpi under out/.build/wip-batch-05/round60-google-render. Seven editable copies of native p82 precede the complete source slide, producing outputs 90–97 for active-source PDF page 15 / Keynote source slide order 16: the source All-at-Once blue callout followed by seven cumulative By Paragraph states. Outputs 90–97 were inspected individually against exact page 15 and the decoded event order. The callout overlaps part of the Step 2 paragraph in the authoritative source PDF; the same source-authored overlap remains and is recorded, with no new clipping. The Round 60 contact-sheet pass covers all 131 slides. All 124 pre-existing native slide IDs are PNG-byte-identical to Round 59; outputs 90–96 were individually reviewed and output 97 retains the source final. The checker reported two intentional literal bullet glyphs in output 37's original blue poll callout. See the [Round 11 131-row visual ledger](final-batches/batch-05-round11-output001-131-full-batch-review.csv) and [131-row source map](final-batches/batch-05-wip-source-map.csv). This was first-pass review only; later source/build reconciliation, independent second pass, order/notes/package checks, and acceptance are documented above.
Cleanup completed on 2026-12-11 after explicit approval of the exact-path manifest: all 7,157 listed ignored scratch files (2,070,643,401 bytes) were removed and verified absent. The three scoped roots retain 11,525 files (3,993,653,571 bytes); a sorted workspace-relative survivor path hash reproduces the recorded pre-delete SHA256 `fb33175e460b7f4a4a19281e03b820591f60dcb871bf8d4b6d23bbcebea47758`. Deletion actions were restricted to the manifest paths. The manifest and ledger remain preserved. No source assets or Drive decks were removed. See the [cleanup manifest](final-batches/cleanup-candidate-file-paths-2026-12-11.txt) and [ledger](final-batches/cleanup-candidate-ledger-2026-12-11.csv).

Read, edit, export, and download slides only through connected Drive/Slides APIs; never use curl or shell/network downloaders. If API exports exceed limits, split them into contiguous temporary Drive copies and reconcile each part to the source map. `GOAL.md` remains read-only. Never create or generate any file outside `/home/antoniob/git/cs408` or its descendants, including temporary files in `/tmp`; keep local exports, renders, and scratch in ignored `out/.build/`.

### Historical Batch 3 Round 216 — Coverage Criteria 2.0 page 60 static review

Output 299 / native `p89` is Fall source PDF page 60 / Keynote order 64, source slide 1832070 / node 1832071. The decoded source table identifies a static slide with zero build events and zero chunks. Fresh Slides API readback at revision `4Ii55_oVEy9dMw` confirms 30 editable elements and a single 9 pt notes run. The current 313-page connected-API PDF (2,959,330 bytes, SHA256 `b58aaa88de035b91e36382a46ad0cdcd9d5d59b72764ac3871b7e3c454b6f12b`) was rendered at 120 dpi. Output 299 was inspected against an exact 120 dpi render of Fall page 60; hierarchy, box order, connecting marks, colors, and composition match, with no added clipping or overlap. See the [Round 216 review](final-batches/batch-03-round216-page60-static-review.csv), [review recorder](record_batch03_round216_page60_static_review.py), and [313-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending source/cache reconciliation, remaining exceptions, and full-batch review.

### Historical Batch 3 Round 215 — Recap page 62 nine-chunk build review

Outputs 304–313 represent Fall source PDF page 62 / Keynote order 66, native source `p91` / Keynote slide 1580364 / node 1580367. The decoded source table contains one By Paragraph `apple:bc-appear` event with chunks 1580402, 1580398, 1580370, 1580431, 1580595, 1663495, 1663496, 1663497, and 1798166; the cached node event count is 7, so that discrepancy remains flagged for batch-level source reconciliation. A revision-guarded Slides API update duplicated nine editable states before the complete source slide, revealing Today, the coverage summary, Node/Edge/Edge-Pair, Prime Paths, stronger criteria, syntactic/semantic satisfaction, sidetrips and detours, Next Time, and More semantic coverage criteria in order. Fresh API readback at revision `4Ii55_oVEy9dMw` confirms element counts 3, 6, 8, 11, 14, 17, 19, 21, 24, and 26, with one 9 pt notes run each. The fresh 313-page connected-API PDF is 2,959,330 bytes, SHA256 `b58aaa88de035b91e36382a46ad0cdcd9d5d59b72764ac3871b7e3c454b6f12b`; all ten states were rendered at 120 dpi and inspected against exact Fall page 62 and chunk order. The final state is pixel-identical to the prior reviewed slide; underlines and colored emphasis are retained, with no added clipping or overlap. See the [Round 215 review](final-batches/batch-03-round215-recap-page62-build-review.csv), [revision-guarded request generator](repair_batch03_round215_recap_page62_builds.py), [review recorder](record_batch03_round215_page62_build_review.py), and [313-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 214 — Round-trip coverage page 61 build review

Outputs 300–303 represent Fall source PDF page 61 / Keynote order 65, native source `p90` / Keynote slide 1717712 / node 1717803. The decoded source table contains one By Bullet Group `apple:bc-appear` event with chunks 1717985, 1720839, and 1718992. A revision-guarded Slides API update duplicated three editable states before the original complete slide: title-only baseline, round-trip path definition, simple round-trip coverage definition, then complete round-trip coverage definition. Fresh API readback at revision `syRkau0IguGHFw` confirms element counts 3, 6, 10, and 13, each with one 9 pt notes run. The fresh 304-page connected-API PDF is 2,943,621 bytes, SHA256 `67f33f6feb519df907436d76bc308c213a3e928206b8554ebc47d57acd2cba8e`; all four states were rendered at 120 dpi and inspected against exact Fall page 61 and source chunk order. The final state is pixel-identical to its prior reviewed render, and no added clipping or overlap was observed. See the [Round 214 review](final-batches/batch-03-round214-round-trip-page61-build-review.csv), [revision-guarded request generator](repair_batch03_round214_round_trip_page61_builds.py), [review recorder](record_batch03_round214_page61_build_review.py), and [304-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 213 — Coverage Criteria page 59 build review

Outputs 294–298 represent Fall source PDF page 59 / Keynote order 63, native source `p88` / Keynote slide 1717703 / node 1717794. The decoded source table contains one By Paragraph `apple:bc-appear` event with chunks 1719316, 1830951, 1830952, and 1830953. The cached node event count is 3; the decoded table contains one event, so the discrepancy is recorded for batch-level source reconciliation. A revision-guarded Slides API update duplicated four editable states before the original complete slide, revealing the four paragraphs cumulatively. Fresh API readback at revision `6bl7INNvswFT6g` confirms element counts 5, 9, 11, 14, and 17, with one 9 pt notes run each. The fresh 301-page connected-API PDF is 2,939,798 bytes, SHA256 `6c04ee02860e5f7cfb93c434a7d08e19ce5ef6f21dc2da906a1f82956097d9dc`; all five states were rendered at 120 dpi and inspected against exact Fall page 59 and source chunk order. No added clipping or overlap was observed. See the [Round 213 review](final-batches/batch-03-round213-coverage-criteria-page59-build-review.csv), [revision-guarded request generator](repair_batch03_round213_coverage_criteria_page59_builds.py), [review recorder](record_batch03_round213_page59_build_review.py), and [301-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 212 — Coverage Criteria page 58 build review

Outputs 289–293 represent Fall source PDF page 58 / Keynote order 62, native source `p87` / Keynote slide 1717706 / node 1717798. The decoded source table contains one By Paragraph `apple:bc-appear` event with chunks 1719901, 1719205, 1719375, and 1718650. The cached node event count is 3; the decoded table contains one event, so the discrepancy is recorded for batch-level source reconciliation. A revision-guarded Slides API update duplicated four editable states before the original complete slide, revealing the four paragraphs cumulatively. Fresh API readback at revision `XPLnCWpkmOM6Ug` confirms element counts 31, 33, 37, 39, and 42, with one 9 pt notes run each. The fresh 297-page connected-API PDF is 2,934,058 bytes, SHA256 `0eadb3a3d89157d18191e6a7659aee4b56ade17dba8df7368c1efe482aa89bbf`; all five states were rendered at 120 dpi and inspected against exact Fall page 58 and source chunk order. No added clipping or overlap was observed. See the [Round 212 review](final-batches/batch-03-round212-coverage-criteria-page58-build-review.csv), [revision-guarded request generator](repair_batch03_round212_coverage_criteria_page58_builds.py), [review recorder](record_batch03_round212_page58_build_review.py), and [297-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 211 — Coverage Criteria page 57 build review

Outputs 284–288 represent Fall source PDF page 57 / Keynote order 61, native source `p86` / Keynote slide 1717736 / node 1717800. The decoded source build table contains one By Paragraph `apple:bc-appear` event with chunks 1717876, 1718279, 1719284, and 1718410. The cached node event count is 3; the decoded table contains one event, so the discrepancy is documented for batch-level source reconciliation. A revision-guarded Slides API update duplicated four editable states before the original complete slide, revealing the four paragraphs cumulatively. Fresh API readback at revision `ERnI5kcFV2EpMQ` confirms element counts 31, 33, 37, 40, and 42, with one 9 pt notes run each. The fresh 293-page connected-API PDF is 2,923,842 bytes, SHA256 `584c99725fb0991e181f864e8b213f0c7afc72b92c9fdfc88b36f1676f3e778a`; all five states were rendered at 120 dpi and inspected against exact Fall page 57 and source chunk order. No added clipping or overlap was observed. See the [Round 211 review](final-batches/batch-03-round211-coverage-criteria-page57-build-review.csv), [revision-guarded request generator](repair_batch03_round211_coverage_criteria_page57_builds.py), [review recorder](record_batch03_round211_page57_build_review.py), and [293-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 210 — Coverage Criteria page 56 build review

Outputs 278–283 represent Fall source PDF page 56 / Keynote order 60, native source `p85` / Keynote slide 1717716 / node 1717804. The decoded source table contains one By Paragraph `apple:bc-appear` event with chunks 1719687, 1720326, 1719858, 1718055, and 1720175. The cached node build-event count is 4; no additional events appear in the decoded build table, and this discrepancy is recorded for batch-level source reconciliation. A revision-guarded Slides API update duplicated five editable states before the original complete slide. They reveal the five paragraphs cumulatively, preserving the first paragraph's separate bullet, text lines, and underline. Fresh API readback at revision `hpWaj4IGQFrYAg` confirms element counts 31, 35, 38, 41, 43, and 45, with one 9 pt notes run each. The fresh 289-page connected-API PDF is 2,913,529 bytes, SHA256 `ff5dca2f381957a59c2cf747738b4fc4a881a3ae290383393310ee86a4098b8a`; all six states were rendered at 120 dpi and inspected against exact Fall page 56 and source chunk order. No added clipping or overlap was observed. See the [Round 210 review](final-batches/batch-03-round210-coverage-criteria-page56-build-review.csv), [revision-guarded request generator](repair_batch03_round210_coverage_criteria_page56_builds.py), [review recorder](record_batch03_round210_page56_build_review.py), and [289-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Historical Batch 3 Round 209 — Coverage Criteria page 55 build review

Outputs 274–277 represent Fall source PDF page 55 / Keynote order 59, native source `p84` / Keynote slide 1717732 / node 1717822. The source has a By Paragraph `apple:bc-appear` event with chunks 1829060 and 1829061, followed by an All at Once `apple:bc-appear` event with chunk 1718022. A revision-guarded Slides API update duplicated three editable states before the original complete slide: baseline, question plus its bullet, answer plus its bullet, then the final hierarchy symbol. Fresh API readback at revision `u1sHWt-iLqmVYw` confirms element counts 42, 44, 46, and 47, with one 9 pt notes run each. The fresh 284-page connected-API PDF is 2,900,163 bytes, SHA256 `349c9098dd9d511a5e34f54a654a338059e6915d3b1294ae76318ea0ab9c79dc`; all four states were rendered at 120 dpi and inspected against exact Fall page 55 and source build order. No added clipping or overlap was observed. See the [Round 209 review](final-batches/batch-03-round209-coverage-criteria-page55-build-review.csv), [revision-guarded request generator](repair_batch03_round209_coverage_criteria_page55_builds.py), [review recorder](record_batch03_round209_page55_build_review.py), and [284-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending full-batch acceptance review and independent double-check.

### Batch 3 Round 198 — Prime-Path Coverage page 44 static review

Output 260 / native `p73` is Fall source PDF page 44 / Keynote order 48. The source audit maps Keynote slide 1717714 / node 1717819 to zero build events and zero chunks. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 98 page elements and one 9 pt speaker-notes run. Output 260 was rendered at 120 dpi from the current 278-page connected-API PDF and individually inspected against exact Fall page 44. The CFG, algorithm, Marked Paths panel, and all eleven Length 2 paths fit; no added clipping or overlap. See the [Round 198 review](final-batches/batch-03-round198-prime-path-coverage-page44-static-review.csv), [review recorder](record_batch03_round198_page44_static_review.py), and [281-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 261 / page 45 / Keynote order 49. Batch 3 remains WIP.

### Batch 3 Round 197 — Prime-Path Coverage page 43 single-state review

Output 259 / native `p72` is Fall source PDF page 43 / Keynote order 47. The source audit maps Keynote slide 1717715 / node 1717812 to one `All at Once` `apple:pop` chunk at slide entry (`1717851`), making the retained final slide the sole state. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 130 page elements and one 9 pt speaker-notes run. The current 278-page connected-API PDF was rendered at 120 dpi; output 259 was individually inspected against exact Fall page 43. The CFG, algorithm, and three path panels fit; no added clipping or overlap. See the [Round 197 review](final-batches/batch-03-round197-prime-path-coverage-page43-review.csv), [review recorder](record_batch03_round197_page43_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 260 / page 44 / Keynote order 48. Batch 3 remains WIP.

### Batch 3 Round 196 — Prime-Path Coverage page 42 static review

Output 258 / native `p71` is Fall source PDF page 42 / Keynote order 46. The source audit maps Keynote slide 1717722 / node 1717790 to zero build events and zero chunks. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 93 page elements and one 9 pt speaker-notes run. The current 278-page connected-API PDF was rendered at 120 dpi; output 258 was individually inspected against exact Fall page 42. The CFG, algorithm, Marked Paths list, and all nine Length 1 paths are present; the purple path labels match the source. No added clipping or overlap. See the [Round 196 review](final-batches/batch-03-round196-prime-path-coverage-page42-static-review.csv), [review recorder](record_batch03_round196_page42_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 259 / page 43 / Keynote order 47. Batch 3 remains WIP.

### Batch 3 Round 195 — Prime-Path Coverage page 41 static review

Output 257 / native `p70` is Fall source PDF page 41 / Keynote order 45. The source audit maps Keynote slide 1717734 / node 1717814 to zero build events and zero chunks. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 87 page elements and one 9 pt speaker-notes run. The current 278-page connected-API PDF was rendered at 120 dpi; output 257 was individually inspected against exact Fall page 41. The CFG, algorithm, Marked Paths box, and nine Length 1 paths are present and fit; no added clipping or overlap. See the [Round 195 review](final-batches/batch-03-round195-prime-path-coverage-page41-static-review.csv), [review recorder](record_batch03_round195_page41_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 258 / page 42 / Keynote order 46. Batch 3 remains WIP.

### Batch 3 Round 194 — Prime-Path Coverage page 40 single-state review

Output 256 / native `p69` is Fall source PDF page 40 / Keynote order 44. The source audit maps Keynote slide 1717721 / node 1717815 to one `All at Once` `apple:pop` chunk at slide entry (`1720494`), so the retained complete slide is the sole state. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 106 page elements and one 9 pt speaker-notes run. The 278-page connected-API PDF was rendered at 120 dpi; output 256 was individually inspected against exact Fall page 40. The CFG, algorithm, and all three path panels fit; no added clipping or overlap. See the [Round 194 review](final-batches/batch-03-round194-prime-path-coverage-page40-review.csv), [review recorder](record_batch03_round194_page40_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 257 / page 41 / Keynote order 45. Batch 3 remains WIP.

### Batch 3 Round 193 — Prime-Path Coverage page 39 static review

Output 255 / native `p68` is Fall source PDF page 39 / Keynote order 43. The source audit maps Keynote slide 1717723 / node 1717788 to zero build events and zero chunks. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 74 page elements and one 9 pt speaker-notes run. The 278-page connected-API PDF was rendered at 120 dpi; output 255 was individually inspected against exact Fall page 39. The title, CFG, algorithm, and both path panels are present; the purple path labels match the source. No added clipping or overlap. See the [Round 193 review](final-batches/batch-03-round193-prime-path-coverage-page39-static-review.csv), [review recorder](record_batch03_round193_page39_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 256 / page 40 / Keynote order 44. Batch 3 remains WIP.

### Batch 3 Round 192 — Prime-Path Coverage page 38 static review

Output 254 / native `p67` is Fall source PDF page 38 / Keynote order 42. The source audit maps Keynote slide 1717735 / node 1717805 to zero build events and zero chunks. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 71 page elements and one 9 pt speaker-notes run. The current 278-page connected-API PDF was rendered at 120 dpi; output 254 was individually inspected against exact Fall page 38. The CFG, algorithm, and both Marked Paths / Simple Paths of Length 0 panels are present and fit. The source-native title/panel overlap is preserved; no added clipping or overlap. Small font-metric differences remain. See the [Round 192 review](final-batches/batch-03-round192-prime-path-coverage-page38-static-review.csv), [review recorder](record_batch03_round192_page38_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 255 / page 39 / Keynote order 43. Batch 3 remains WIP.

### Batch 3 Round 191 — Prime-Path Coverage page 37 static review

Output 253 / native `p66` is Fall source PDF page 37 / Keynote order 41. The source audit maps Keynote slide 1717733 / node 1717817 to zero build events and zero build chunks, so the source slide is static. Fresh Slides API readback at revision `r6AhR3fONARjzw` confirms 48 page elements and one 9 pt speaker-notes run. The 278-page connected-API PDF (2,882,293 bytes, SHA256 `b6ebf87b0fcaa7e84a769ffcf70d37f3fd57060f11455c269349c332bd719fd6`) was rendered at 120 dpi; output 253 was individually inspected against exact Fall page 37. The title, CFG, and all nine algorithm lines are present and fit; no added clipping or overlap. Small source-to-WIP font-metric and baseline differences remain. See the [Round 191 review](final-batches/batch-03-round191-prime-path-coverage-page37-static-review.csv), [review recorder](record_batch03_round191_page37_static_review.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 254 / page 38 / Keynote order 42. Batch 3 remains WIP.

### Batch 3 Round 190 — Prime-Path Coverage page 36 two-callout build review

Outputs 250–252 represent Fall source PDF page 36 / Keynote order 40. The source audit maps Keynote slide 1808869 / node 1808874 to an All-at-Once question callout, then a By Paragraph Key assumption panel. The three cumulative states were individually reviewed at 120 dpi against the exact source. A body-fit repair reduced body text from 36 pt to 33 pt and moved body and bullet objects up 12 pt to clear right-edge clipping while preserving rich-text emphasis. The 278-page API PDF at revision `r6AhR3fONARjzw` is 2,882,293 bytes, SHA256 `b6ebf87b0fcaa7e84a769ffcf70d37f3fd57060f11455c269349c332bd719fd6`. All three states have one 9 pt notes run; no added clipping or overlap remains. See the [Round 190 review](final-batches/batch-03-round190-prime-path-coverage-page36-build-review.csv), [revision-guarded generator](repair_batch03_round190_prime_path_coverage_page36_builds.py), and [278-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: output 253 / page 37 / Keynote order 41.

### Batch 3 Round 189 — Prime-Path Coverage page 35 three-state review

Outputs 247–248 / native slides `r189o247`–`r189o248`, followed by output 249 / native `p64`, represent Fall source PDF page 35 / Keynote order 39. The source audit maps Keynote slide 1717730 / node 1717807 to one By Paragraph event with two chunks: the PPC definition (`1720752`) followed by the Intuition paragraph (`1718277`). The tracked [revision-guarded request generator](repair_batch03_round189_prime_path_coverage_page35_builds.py) creates two editable clones and retains the complete source state as the third output. It keeps the blue/bold PPC heading and italic *p*, and the separate underline and bullet with Intuition. The fresh connected-API PDF has 276 pages, 2,876,153 bytes, SHA256 `926cf684a1e9d279681a91708b53ef60d9b318b41cdff8c3cc1f7759ac081d76`, at Slides API revision `EoD-4YYH-e46LA`. Outputs 247–249 were rendered at 120 dpi and individually compared with exact Fall page 35 in cumulative build order; no added clipping or overlap was observed. API-exported PPTX notes XML confirms one whitespace run at 9 pt per state. Native API readback confirms element counts 34, 38, and 42, and the 276-row live map follows the complete API outline order. See the [three-state review](final-batches/batch-03-round189-prime-path-coverage-page35-build-review.csv), [request generator](repair_batch03_round189_prime_path_coverage_page35_builds.py), [map recorder](record_batch03_round189_page35_build_review.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 250 / source page 36 / Keynote order 40. Batch 3 remains WIP.

### Batch 3 Round 188 — Simple versus Prime Paths page 34 three-state review

Outputs 244–245 / native slides `r188o244`–`r188o245`, followed by output 246 / native `p63`, represent Fall source PDF page 34 / Keynote order 38. The source audit maps Keynote slide 1717731 / node 1717791 to two ordered All-at-Once chunks: first the tilted question callout (`1720255`), then the right-hand simple/prime path lists (`1720101`). The revision-guarded [request generator](repair_batch03_round188_simple_vs_prime_paths_page34.py) clones the editable source slide, removes the callout and list groups as needed, and preserves the CFG and entry arrow in every state. The fresh connected-API PDF has 274 pages, 2,871,239 bytes, SHA256 `3611ab53984607924ea7bc992e5198bf3d9559b5c10101a003ac74fbd238ce6f`, at Slides API revision `q8pYvrNupjYAoQ`. Outputs 244–246 were rendered at 120 dpi and individually compared with the exact Fall page in build order; no added clipping or overlap was observed. API-exported PPTX notes XML confirms one whitespace run at 9 pt for each state. API outline order and native element counts are 25, 30, and 45; the live map has 274 contiguous rows. See the [three-state review](final-batches/batch-03-round188-simple-vs-prime-page34-build-review.csv), [map recorder](record_batch03_round188_page34_review.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 247 / source page 35 / Keynote order 39. Batch 3 remains WIP.

### Historical Batch 3 Round 187 — Prime Paths page 33 ten-state build review

Outputs 234–242 / native slides `r187o234`–`r187o242`, followed by output 243 / native `p62`, represent Fall source PDF page 33 / Keynote order 37. The source audit maps Keynote slide 1717724 / node 1717820 to two build events and ten ordered chunks: an All-at-Once CFG/Observe graphic first, then nine By Paragraph text reveals. The tracked [revision-guarded request generator](repair_batch03_round187_prime_paths_page33_builds.py) duplicates the complete native state and retains editable paragraph groups in exact source order; the underline line is grouped with the Intuition paragraph. Each state was individually inspected at 120 dpi in source/build order against the exact Fall page. The source’s tilted Observe callout is cut at the right edge; that existing crop is preserved, with no added clipping or overlap. Native readback at revision `p4pZR1vfQ9MP7Q` confirms element counts 38, 41, 44, 46, 48, 50, 52, 54, 56, 58 and one 9 pt notes run per state. The fresh connected-API PDF has 272 pages, 2,866,773 bytes, SHA256 `7717e42bbb20a19fd9fdea8fbba7058442170aff803ad9f9766daea394096809`; API order matches the 272-row live map. See the [ten-state review](final-batches/batch-03-round187-prime-paths-page33-build-review.csv), [map recorder](record_batch03_round187_prime_paths_page33_build_review.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 244 / source page 34 / Keynote order 38. Batch 3 remains WIP.

### Historical Batch 3 Round 186 — Simple Paths page 32 six-state build review

Outputs 228–232 / native slides `r186o228`–`r186o232`, followed by output 233 / native `p61`, represent Fall source PDF page 32 / Keynote order 36. The source audit maps slide 1717719 / node 1717824 to five cached build events and six ordered manual chunks, all targeting one editable drawable. Each cumulative state was inspected at 120 dpi against the decoded source/build order and exact Fall page; no added clipping or overlap was observed. Native readback confirms element counts 37, 39, 41, 43, 45, and 47, plus one 9 pt speaker-notes run per state. The fresh connected-API PDF has 263 pages, 2,838,161 bytes, SHA256 `27383550872d09da56920eeb5893cb5cd99f4a3de86527c11b152b34d45a7a5c`, revision `rrvEGrp4esY6_g`; API order matches the 263-row live map. See the [six-state review](final-batches/batch-03-round186-simple-paths-page32-build-review.csv), [revision-guarded request generator](repair_batch03_round186_simple_paths_page32_builds.py), [map recorder](record_batch03_round186_simple_paths_page32_build_review.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 234 / source page 33 / Keynote order 37. Batch 3 remains WIP.

### Earlier Batch 3 review evidence (newer Batch 3 reviews and acceptance are recorded above)

### Historical Batch 3 Round 185 — Coverage Criteria 2.0 page 31 six-state build review

Outputs 222–226 / native slides `r185o222`–`r185o226`, followed by output 227 / native `p60`, represent Fall source PDF page 31 / Keynote order 35. The source audit maps slide 1714303 / node 1714305 to two events and six ordered chunks: three containment-arrow/coverage-label pairs for Prime Path, Complete Round Trip, and Simple Round Trip Coverage. Each state was individually inspected at 120 dpi in source/build order against the exact Fall page. The source comparison shows existing text-rendering metric differences; layout and boxes align, with no added clipping or overlap. Native readback confirms element counts 25–30 and one 9 pt notes run on each slide. The fresh connected-API PDF has 258 pages, 2,824,701 bytes, SHA256 `5206bb8471098471d1d34686ebf2c10eb38e1adf45941f6440ac65ac9cc121d1`, revision `o9BReVvpuX9iUg`; API order matches the 258-row live map. See the [six-state review](final-batches/batch-03-round185-coverage-criteria-page31-build-review.csv), [revision-guarded request generator](repair_batch03_round185_page31_builds.py), [map recorder](record_batch03_round185_page31_build_review.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is output 228 / source page 32 / Keynote order 36. Batch 3 remains WIP.

### Historical Batch 3 Round 184 — Coverage Criteria page 30 six-state build review

Outputs 216–220 / native slides `r184o216`–`r184o220`, followed by output 221 / native `p59`, represent Fall source PDF page 30 / Keynote order 34. The source audit maps slide 1805895 / node 1805898 to two build events and six ordered chunks. The first chunk reveals the Key assumption callout; the next five reveal Node Coverage, Edge Coverage, Edge-Pair Coverage, Complete Path Coverage, and the loop limitation. All six states were inspected at 120 dpi in cumulative order; output 221 was compared with exact Fall page 30. The callout overlaps the same top box as in the source, with no added clipping or overlap. Native readback confirms element counts 23, 25, 28, 31, 34, 38 and one explicit 9 pt notes run per state. The fresh API PDF has 253 pages, 2,814,521 bytes, SHA256 `7a6c90c26ac2e7f3363b9dca5bdbaeaa6255dc480f354a3416aae5243bff77b5`, revision `Hy3Oqeikb3_jAg`. The full API order matches the 253-row map. See the [six-state review](final-batches/batch-03-round184-coverage-criteria-page30-build-review.csv), [revision-guarded request generator](repair_batch03_round184_coverage_criteria_page30_builds.py), [map recorder](record_batch03_round184_page30_build_review.py), and [253-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP.

### Historical Batch 3 Round 183 — Coverage Criteria page 29 ten-state build review

Outputs 206–214 / native slides `r183o206`–`r183o214`, followed by output 215 / native `p58`, represent Fall source PDF page 29 / Keynote order 33. The source audit maps slide 1712473 / node 1712474 to seven ordered events and ten chunks. The ten cumulative states alternate four definition paragraphs with three subset symbols and three boxed coverage labels; the Node Coverage label and box remain visible in the initial state. Each output was inspected in order at 120 dpi, and output 215 was compared with the exact Fall page. No added clipping or overlap remains. Fresh native readback confirms the ten new state object counts (8, 9, 12, 15, 16, 19, 22, 23, 26) plus 29 objects on the final slide; all ten notes runs are explicitly 9 pt. The API PDF has 248 pages, 2,802,088 bytes, SHA256 `8e46a29a913d93e949ac2f9bc30a1bc3f045b2f43a84e7aac64b1511ec6aa15c`, revision `RwoODzPibcnVzQ`. The complete 248-row map matched the order at that revision. See the [ten-state review](final-batches/batch-03-round183-coverage-criteria-page29-build-review.csv), [revision-guarded request generator](repair_batch03_round183_coverage_criteria_page29_builds.py), [map recorder](record_batch03_round183_page29_build_review.py), and [current 253-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP.

### Historical Batch 3 Round 182 — Additional Coverages page 28 static review

Output 205 / native slide `p57` is Fall source page 28 / Keynote order 31. Source slide 1575899 / node 1575900 is static, with zero build events and chunks. Source Sans Pro was restored on the title and bold labels; the title was set to 80 pt to match source width and the editable asterisk was aligned to the end of Coverage. Fresh native readback confirms 22 page elements and one 9 pt note run. A fresh 239-page API PDF (2,786,084 bytes, SHA256 `21f7bf647b0ed82144c36c0be31a0841c31bcc99a76026e2718d57ca3f138a85`, revision `1koAeHep9PcNEg`) was rendered at 120 dpi and compared with exact Fall page 28. No clipping or added overlap remains; vertical glyph metrics differ slightly for the title and subset symbols and are recorded for final disposition. This is an individual-slide review only. See the [Round 182 review](final-batches/batch-03-round182-additional-coverages-page28-static-review.csv) and [239-row map](final-batches/batch-03-round34-wip-slide-map.csv).

### Historical Batch 3 Round 181 — Edge-Pair Coverage page 27 static review

Output 204 / native slide `p56` is Fall source PDF page 27 / Keynote order 30. The source audit identifies slide 1645700 / node 1645701 as static, with no build events or chunks. A revision-guarded Slides API update reduced the editable test-path line from 31 pt to 28.8 pt. Fresh API readback confirms the full text including its trailing comma, 52 page elements, and one 9 pt notes run. The fresh 239-page API PDF (2,785,453 bytes, SHA256 `4a3bee1db0a502d87b7c8f12a1ab8b2b2efa91a885ed7f2787657d5115aedb9c`, revision `oEroRdbYiT4lTg`) was rendered at 120 dpi and compared with exact Fall source page 27. The line now fits and matches the source continuation; the neighboring Edge Coverage line's edge reach is source-present and unchanged. Individual-slide PASS only. See the [Round 181 review](final-batches/batch-03-round181-edge-pair-page27-static-review.csv) and [239-row live map](final-batches/batch-03-round34-wip-slide-map.csv).

### Historical Batch 3 Round 180 — Edge-Pair Coverage page 26 static repair review

Output 203 / native slide p55 is Fall source PDF page 26 / Keynote order 29. The source audit identifies slide 1645197 / node 1645198 as static, with no build events or chunks. The fresh 150 dpi API render was compared with the Fall source page. A misplaced [B2, C3, B4] triple was moved to the next line and its overlapping duplicate text object removed. The remaining eight edge-pair triples now fit on two lines; all node tokens remain editable in Source Code Pro at 32 pt. Native readback confirms 55 page elements and one 9 pt speaker-notes run. The 239-page API PDF at revision _uGPWaXlLkDk0Q is 2,785,518 bytes, SHA256 43d6f062d8c06b883e02a71f70cd7a66b8b718990c909cd15217dfdcdf67e6e6; output203 render SHA256 07e93a70c5513aa28887c6a1d583f6435c09ea5a55d634755ba91b1a84535a86. No clipping or added overlap. See the Round180 review and 239-row live map. Next: source PDF page27 / Keynote order30 / output204.

### Batch 3 Round 179 — structural-coverage page 25 static review

Output 202 / native slide `p54` is source PDF page 25 / Keynote order 27. The source audit identifies slide `1642810` / node `1642811` as static, with zero build events or chunks. The fresh 150 dpi API render matches Fall page 25 and Keynote page 27: edge-coverage prompt and all required pairs, both edge paths, and the Edge-Pair Coverage prompt. Slides API readback at revision `D1FHOufj7dUpPA` confirms 50 page elements and one 9 pt speaker-notes run. No clipping or added overlap. See the [Round 179 review](final-batches/batch-03-round179-edge-pair-page25-static-review.csv) and [239-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source page 26 / Keynote order 28 / output 203.

### Batch 3 Round 178 — structural-coverage page 24 static review

Output 201 / native slide `p53` is source PDF page 24 / Keynote order 26. The source audit identifies slide `1640498` / node `1640499` as static, with zero build events or chunks. The fresh 150 dpi API render matches Fall page 24 and Keynote page 26: Edge-Pair Coverage title and CFG, node coverage and test paths, complete edge-coverage pair list, and both edge-coverage paths. Slides API readback at revision `D1FHOufj7dUpPA` confirms 50 page elements and one 9 pt speaker-notes run. No clipping or added overlap. See the [Round 178 review](final-batches/batch-03-round178-edge-pair-page24-static-review.csv) and [239-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source page 25 / Keynote order 27 / output 202.

### Batch 3 Round 177 — structural-coverage page 23 static review

Output 200 / native slide `p52` is source PDF page 23 / Keynote order 25. The source audit identifies slide `1640063` / node `1640065` as static, with zero build events or chunks. The fresh 150 dpi API render matches Fall page 23 and Keynote page 25: Edge-Pair Coverage title and CFG, node coverage and test paths, edge-coverage prompt and list, and the empty Edge Test Paths section. Slides API readback at revision `D1FHOufj7dUpPA` confirms 49 page elements and one 9 pt speaker-notes run. No clipping or added overlap. See the [Round 177 review](final-batches/batch-03-round177-edge-pair-page23-static-review.csv) and [239-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source page 24 / Keynote order 26 / output 201.

### Batch 3 Round 176 — structural-coverage page 22 three-state arrow review

Outputs 197–199 represent source PDF page 22 / Keynote order 24, with source slide `1819810` / node `1819812`. The two automatic All-at-Once Flame chunks are `1829067` then `1829068`. The retained native slide `p51` is the complete final state with both arrows; two copies were inserted before it: output 197 has neither arrow, output 198 has only “Left Half,” and output 199 has both “Left Half” and “Right Half.” The fresh Slides API PDF has 239 pages, 2,785,595 bytes, SHA256 `161ccd9e057fecde10210f5f808ef4e18607600954bfc8119704aa6cb755c03d`, revision `D1FHOufj7dUpPA`. Each state was rendered at 150 dpi and individually inspected against the source final page and build order. Slides API readback confirms 51, 54, and 57 page elements respectively, correct labels per state, and one 9 pt speaker-notes run on each. No clipping or added overlap. The live 239-row map matches API order. See the [three-state review](final-batches/batch-03-round176-coverage-page22-arrow-build-review.csv) and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source page 23 / Keynote order 25 / output 200.

### Batch 3 Round 175 — structural-coverage page 21 static review

Output 196 / native slide `p50` is source PDF page 21 / Keynote order 23. The source audit identifies slide `1638653` / node `1638657` as static, with zero build events and chunks. Fresh Slides API readback at revision `xX1ATu41NjPfBg` contains 45 page elements and one 9 pt speaker-notes run. The 150 dpi API render matches Fall page 21 and Keynote page 23: title and CFG, Node coverage and both paths, followed by the source’s empty Edge coverage / Need to Cover state. The extracted native text corresponds to the visible title and CFG labels. No clipping or added overlap was found. See the [Round 175 review](final-batches/batch-03-round175-edge-pair-page21-static-review.csv) and [237-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source page 22 / Keynote order 24 / output 197; its two automatic All-at-Once Flame builds reveal left and right arrows in order, and the current final slide contains both arrows, so two earlier cumulative states must be inserted ahead of it.

### Batch 3 Round 174 — structural-coverage page 20 static state review

Output 195 / native slide `p49` is the complete static state for Fall source page 20 / Keynote order 22. The source audit reports no reveal events or chunks. The fresh 150 dpi API render contains the Edge-Pair Coverage title, CFG, seven-node coverage list, and both test paths. It matches the source and Keynote page without clipping or added overlap. Slides API readback confirms 41 page elements and one 9 pt notes run. The connected-API PDF has 237 pages, 2,778,263 bytes, SHA256 `e1eb91b30f01f7887a689674ed162e70c45e67e82c455f1067321c4daf15552f`, revision `xX1ATu41NjPfBg`. See the [one-row review](final-batches/batch-03-round174-edge-pair-page20-static-review.csv) and [237-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 21 / Keynote order 23 / output 196.

### Batch 3 Round 173 — structural-coverage page 19 static state review

Output 194 / native slide `p48` is the complete static state for Fall source page 19 / Keynote order 21. The source build audit reports no reveal events or chunks. The fresh 150 dpi API render contains the Edge-Pair Coverage title, CFG, Node coverage prompt, seven-node list under “Need to cover,” and the Test Paths prompt. It matches both Fall page 19 and Keynote order 21 without clipping or added overlap. Slides API readback confirms 41 page elements and one 9 pt notes run. The current connected-API PDF has 237 pages, 2,778,263 bytes, SHA256 `e1eb91b30f01f7887a689674ed162e70c45e67e82c455f1067321c4daf15552f`, revision `xX1ATu41NjPfBg`. See the [one-row review](final-batches/batch-03-round173-node-coverage-page19-static-review.csv) and [237-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 20 / Keynote order 22 / output 195.

### Batch 3 Round 172 — structural-coverage page 18 static state review

Output 193 / native slide `p47` is the complete static state for Fall source page 18 / Keynote order 20. The source build audit reports no reveal events or chunks. The fresh 150 dpi API render contains the Edge-Pair Coverage title, complete CFG, and the three Node coverage / Need to cover / Test Paths prompts. It matches Fall page 18 and Keynote order 20 without clipping or added overlap. Slides API readback confirms 41 page elements and one 9 pt notes run. The fresh connected-API PDF has 237 pages, 2,778,263 bytes, SHA256 `e1eb91b30f01f7887a689674ed162e70c45e67e82c455f1067321c4daf15552f`, revision `xX1ATu41NjPfBg`. See the [one-row review](final-batches/batch-03-round172-edge-pair-page18-static-review.csv) and [237-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 19 / Keynote order 21 / output 194.

### Batch 3 Round 171 — structural-coverage page 17 static state review

Output 192 / native slide `p46` is the complete state for Fall source page 17 / Keynote order 19. Its sole build chunk (`1804495`) is one automatic `apple:bc-pop` at slide entry, so no additional cumulative copy is needed. The fresh 150 dpi API render includes the Edge-Pair Coverage title, CFG, Key assumption callout, full edge-pair explanation and six paths, conclusion, and footnote. It matches the Fall and Keynote references; the callout’s overlap with the CFG is source-native, with no additional clipping or overlap. Slides API readback confirms 47 page elements and one 9 pt speaker-notes run. The fresh connected-API PDF has 237 pages, 2,778,263 bytes, SHA256 `e1eb91b30f01f7887a689674ed162e70c45e67e82c455f1067321c4daf15552f`, revision `xX1ATu41NjPfBg`. See the [one-row review](final-batches/batch-03-round171-key-assumption-page17-review.csv) and [237-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 18 / Keynote order 20 / output 193.

### Batch 3 Round 170 — structural-coverage page 16 four-state review

Outputs 188–191 represent Fall source PDF page 16 / Keynote order 18. Five ordered By Paragraph chunks form four observable states: the initial automatic definition; “Example” followed by the automatic six-path introduction; the six-path list; and “EPC subsumes edge coverage.” The separate underline object for “Example” was removed from output 188 after the first render exposed it before its label; it appears with “Example” starting in output 189. All four final 150 dpi renders were inspected in source/build order against the Fall and Keynote references, with no added clipping or overlap. Slides API readback confirms each state has one 9 pt notes run. The fresh connected-API PDF has 237 pages, 2,778,263 bytes, SHA256 `e1eb91b30f01f7887a689674ed162e70c45e67e82c455f1067321c4daf15552f`, revision `xX1ATu41NjPfBg`. API outline matches the 237-row live map. See the [four-state review](final-batches/batch-03-round170-edge-pair-page16-build-review.csv), [revision-guarded request generator](repair_batch03_round170_edge_pair_page16_builds.py), and [live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 17 / Keynote order 19 / output 192.

### Batch 3 Round 169 — structural-coverage page 15 static state review

Output 187 / native slide `p44` is the complete static state for Fall source PDF page 15 / Keynote order 17. The decoded source audit shows no build events or chunks. The fresh 150 dpi rendering from the current connected-API PDF contains the `edge coverage++` title, all three Node/Edge/Edge-Pair coverage cards, the question, program/test-suite prompt, both test inputs, and colored code. It matches the complete Fall source page without clipping or added overlap. Slides API readback confirms 47 native page elements and one native speaker-notes run at 9 pt. The PDF has 234 pages, 2,769,832 bytes, SHA256 `4028f40eb01b493be5690cb3a8ef79db0845353ecf1d86d59472972f694494d2`, revision `kyQYvRA9xKObTw`. See the [one-row static review](final-batches/batch-03-round169-coverage-page15-static-review.csv) and [234-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 16 / Keynote order 18 / output 188.

### Batch 3 Round 168 — structural-coverage page 14 five-state review

Outputs 182–186 represent source PDF page 14 / Keynote order 16. Four manual By Paragraph chunks reveal the edge-coverage question, program prompt, and two test cases. The automatic All-at-Once code reveal occurs after the program prompt, so outputs 184–186 retain it. Four editable native copies precede retained final slide `p43`. During visual review, two blank-text native objects `p43_i1088` and `p43_i1089` were identified as the blue Node Coverage card outline, not code. The corrected clones preserve both objects in every state. The fresh 234-page Google API PDF is 2,769,832 bytes, SHA256 `4028f40eb01b493be5690cb3a8ef79db0845353ecf1d86d59472972f694494d2`, revision `kyQYvRA9xKObTw`. Each state was rendered at 150 dpi and inspected in source/build order; output 186 matches the complete source page, and no clipping or added overlap remains. Native readback confirms one 9 pt speaker-notes run on each state, and API order matches the live 234-row map. See the [five-state review](final-batches/batch-03-round168-coverage-page14-build-states-review.csv), [native request generator](repair_batch03_round168_coverage_page14_builds.py), and [234-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 15 / Keynote order 17 / output 187.

### Batch 3 Round 167 — structural-coverage page 13 five-state review

Outputs 177–181 represent source PDF page 13 / Keynote order 15. Four ordered By Paragraph chunks reveal the criteria definition, question, answer, and closing guide; the separate automatic footnote chunk appears with the answer, so it does not create an extra manual state. Four editable native copies precede the retained final slide. The fresh 230-page Google API PDF is 2,759,623 bytes, SHA256 `5ac763da238db992e2a74e047db9b3a9938ceefc6a9d0d75ac48405979cd6eef`, revision `6UmTrdfV4Tevig`. All five output pages were rendered at 150 dpi and inspected individually against the source/build order; the retained final page matches the source, and no clipping or new overlap was observed. Native readback confirms each state’s speaker notes contain one 9 pt run and API order matches the live map. See the [five-state review](final-batches/batch-03-round167-coverage-page13-build-states-review.csv), [request generator](repair_batch03_round167_coverage_page13_builds.py), and [230-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 14 / Keynote order 16 / output 182.

### Batch 3 Round 160 — structural-coverage page6 ten-state expansion and QA

The duplicate rendered thumbs-up plus editable 👍 glyph on p35 was resolved by deleting only the glyph through a revision-guarded Slides API update. The fresh 213-page API export has SHA256 `f856da233561d07745477cc191397391297c92a7661a2f6c9c0d66986e4ae4b4`. Outputs 148–157 show the ten Keynote-order-7 additions: first checkmark, Test Runner arrowhead, thumbs-up image, two later checkmarks, checklist panel, red X, document arrowhead, fourth checkmark, and final red X. All ten renders were individually inspected at 120 dpi against Fall source page6 and decoded build order. The final output157 matches the source composition with one thumbs-up; all elements fit without added clipping/overlap. Fresh API outline matches the 213-row live map exactly, and all ten note runs are 9 pt. See the [ten-row review](final-batches/batch-03-round160-coverage-page6-build-states-review.csv), [static repair review](final-batches/batch-03-round160-coverage-page6-static-review.csv), and [213-row map](final-batches/batch-03-round34-wip-slide-map.csv).
See the [Round 141 page13 state review](final-batches/batch-03-round141-cfg-page13-build-states-review.csv), [Round 141 full-batch verification](final-batches/batch-03-round141-final-full-batch-verification.csv), [page13 source/object map](final-batches/batch-03-round141-cfg-page13-build-object-map.csv), and [162-row live map](final-batches/batch-03-round34-wip-slide-map.csv).

### Batch 3 Round 151 — CFG page 24 two-state build

Outputs121–122 of the 188-slide WIP represent CFG page24 / Keynote order25. Chunk `1993752` is a By Paragraph pop of the question text; the panel is present in both states. Both were individually inspected at 120 dpi. The final state matches source page24 and the prior 150 dpi Round44 review; 187 unchanged slides match by native ID. The current API outline exactly matches the 188-row map at revision `rLNUZM_lAt4W6w`; notes are 9 pt throughout. See the [Round151 review](final-batches/batch-03-round151-cfg-page24-build-states-review.csv), [object map](final-batches/batch-03-round151-cfg-page24-build-object-map.csv), and [full-batch verification](final-batches/batch-03-round151-final-full-batch-verification.csv).

### Batch 3 Round 150 — CFG page 23 static review

Output120 is static; source order24 has no builds or transition. Its current API image matches the previous reviewed render and the exact Fall page23 comparison passed at 150 dpi. See the [Round150 review](final-batches/batch-03-round150-cfg-page23-static-review.csv).

### Batch 3 Round 149 — CFG page 22 seven-state expansion and full-batch verification

Expanded the native WIP to 187 slides at Slides API revision `O7TkiVkpJDK_lQ`. Outputs 113–119 are the seven cumulative states from CFG source PDF page 22 / Keynote order 23: Test path pros; enumerable test paths; decidable membership; Test path cons; one test path can correspond to many traces; question callout panel; and the two question lines. Each state was individually inspected at 120 dpi against the exact Fall PDF page and ordered Keynote build chunks. The panel intentionally overlays part of the bullet list, as it does in the source; the panel and question text fit, and no additional clipping or overlap was found. The fresh connected-API PDF has 187 pages, 2,508,497 bytes, SHA256 `725f96ad64a4f1e1d40722d2e1dd48eb31eee3fc3929a3989277d1ebc4eabb32`. The other 180 slide renders are pixel-identical to the Round 148 images by native slide ID. Fresh Slides API order matches the 187-row live map; all 187 notes objects contain a 9 pt run. See the [seven-row state review](final-batches/batch-03-round149-cfg-page22-build-states-review.csv), [187-row full-batch verification](final-batches/batch-03-round149-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round149-cfg-page22-build-object-map.csv), and [187-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 23 / Keynote order 24 / output 120; its source/build mapping needs reconciliation. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.

### Batch 3 Round 148 — CFG page 21 three-state expansion and full-batch verification

Expanded the native WIP to 181 slides at Slides API revision `YB5nZox-kxhVzQ`. Outputs 110–112 are the three cumulative states from CFG source PDF page 21 / Keynote order 22: “Test path pros,” “Set of test paths is enumerable,” then “Membership in the set of test paths is decidable.” All three were individually inspected at 120 dpi against the exact Fall page and ordered By Paragraph chunks; both CFG diagrams remain visible and there is no unintended clipping or overlap. The fresh connected-API PDF has 181 pages, 2,491,664 bytes, SHA256 `512bc0d59e9deede46960e9f6c6558fd19bddce3669e91bcb9befca7d8aaaa30`. The other 178 renders match Round 146 pixel-for-pixel by native slide ID. Fresh API order matches the 181-row map; all 181 notes objects contain one 9 pt run. See the [three-row state review](final-batches/batch-03-round148-cfg-page21-build-states-review.csv), [181-row full-batch verification](final-batches/batch-03-round148-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round148-cfg-page21-build-object-map.csv), and [181-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Batch 3 remains WIP pending subsequent source/build reconciliation and acceptance gates.

### Batch 3 Round 147 — CFG page 20 single automatic static state

Output 109 / native slide `p21` is the complete static state for CFG source PDF page 20 / Keynote order 21. The source build is one automatic `apple:bc-pop` By Paragraph chunk (`1967022`), so its visible final state remains one slide. The current 120 dpi API render matches the prior reviewed page by native ID; the exact Fall page 20 comparison at 150 dpi passes for title, bullets, code, graph and Key Idea callout. The tilted callout overlaps the code, CFG and example in both source and WIP; this source-native overlap is documented, with no additional clipping or overlap. See the [Round 147 one-row review](final-batches/batch-03-round147-cfg-page20-static-build-review.csv).

### Batch 3 Round 146 — CFG page 19 five-state expansion and full-batch verification

Expanded the native WIP to 179 slides at Slides API revision `WX1GbSgtzrvLHA`. Outputs 104–108 are the five cumulative states from CFG source PDF page 19 / Keynote order 20: the opening execution-trace statement; the test-path definition; the x=5 test case; the x=2 test case; and the deterministic-program statement. Each state was individually inspected at 120 dpi against the exact Fall page and ordered build chunks; title, editable code and CFG remain visible without unintended clipping or overlap. The fresh connected-API PDF has 179 pages, 2,485,207 bytes, SHA256 `ec5bc2150cd62aab16a36a3601894fa7dc78e5f207885ef589b8bff58b013ea4`. The other 174 renders match Round 145 pixel-for-pixel by native slide ID. Fresh API order matches the 179-row live map; all 179 notes objects contain one 9 pt run. See the [five-row state review](final-batches/batch-03-round146-cfg-page19-build-states-review.csv), [179-row full-batch verification](final-batches/batch-03-round146-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round146-cfg-page19-build-object-map.csv), and [179-row live map](final-batches/batch-03-round34-wip-slide-map.csv).

### Batch 3 Round 145 — CFG page 18 two-state expansion and full-batch verification

Expanded the native WIP to 175 slides at Slides API revision `R4CRH5DnvV2LyA`. Outputs 102–103 are Recall, then Observe, from CFG source PDF page 18 / Keynote order 19. Both were individually inspected at 120 dpi against the exact Fall page and ordered By Paragraph chunks; Observe is visible only in state 2. The fresh connected-API PDF has 175 pages, 2,469,896 bytes, SHA256 `5594d2a5c573b03dd20b281ec9afa3942ffe9ff2f7b3b3c77aa9360b289efb40`. The other 173 renders match Round 144 pixel-for-pixel by native slide ID. Fresh API order matches the 175-row map; all 175 notes objects contain one 9 pt run. See the [two-row state review](final-batches/batch-03-round145-cfg-page18-build-states-review.csv) and [175-row full-batch verification](final-batches/batch-03-round145-final-full-batch-verification.csv).

### Batch 3 Round 144 — CFG page 17 six-state expansion and full-batch verification

Expanded the native WIP to 174 slides at revision `Qs2I29XhpmUpCw`. Outputs 96–101 are the six cumulative states from CFG source PDF page 17 / Keynote order 18: path definition; subpath definition; test-path definition; the underlined Examples label; the first example path; and the second example path. All six were individually inspected at 120 dpi against the Fall PDF and six ordered By Paragraph chunks. The underline rule first appears with the Examples label; no early state shows it prematurely. The editable CFG diagram remains visible throughout and there is no unintended clipping or overlap. The fresh connected-API PDF has 174 pages, 2,458,321 bytes, SHA256 `9c69fe18bb7870d3d5341ae1261e171c5f0c6143b4550b874e5ab5f8e11585ad`. The other 168 slide renders match the Round 143 images pixel-for-pixel by native slide ID. Fresh API order matches the 174-row map; all 174 notes objects contain one 9 pt run. See the [six-row state review](final-batches/batch-03-round144-cfg-page17-build-states-review.csv), [174-row full-batch ledger](final-batches/batch-03-round144-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round144-cfg-page17-build-object-map.csv), and [174-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 18 / Keynote order 19 / output 102, with two build chunks. Batch 3 remains WIP while later source/build reconciliation and acceptance gates remain open.

### Batch 3 Round 143 — CFG page 16 three-state expansion and full-batch verification

Expanded the native WIP to 169 slides at revision `6p8WoewR7BtlDA`. Outputs 93–95 are the three cumulative states from CFG source PDF page 16 / Keynote slide order 17: path definition, subpath definition, then the worked example. Each was individually inspected at 120 dpi against the Fall PDF and ordered Keynote chunks; all fit with no unintended clipping or overlap. The Fall PDF says `[C2,BB3]`; an older decoded Keynote excerpt says `[C1,BB3]`, so the selected Fall wording remains. The fresh connected-API PDF has 169 pages, 2,444,285 bytes, SHA256 `244f9a3a09f8eef2059cca5c4cf410b1e4ab955572844eb5bbb48d133f56ed89`. The other 166 final renders are pixel-identical to prior reviewed renders by native slide ID. Fresh API order matches the 169-row live map, and all 169 notes objects contain one 9 pt run. See the [three-row state review](final-batches/batch-03-round143-cfg-page16-build-states-review.csv), [169-row full-batch ledger](final-batches/batch-03-round143-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round143-cfg-page16-build-object-map.csv), and [169-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 17 / Keynote order 18 / output 96. Batch 3 remains WIP while later source/build reconciliation and acceptance gates remain open.

### Batch 3 Round 142 — CFG page 15 six-state expansion and full-batch review

Expanded the native WIP from 162 to 167 slides at revision `XluHVS7xwS1VTQ`. Outputs 87–92 are six cumulative states from CFG source PDF page 15 / Keynote slide order 16: definition, Examples, Path X, Path Y, Not a path, then Path length. The source diagram remains visible throughout. All six pages were individually inspected at 120 dpi against the Fall PDF final state and the six ordered Keynote build chunks. The fresh connected-API PDF has 167 pages, 2,439,264 bytes, SHA256 `0c57b31378847f105b92f8fd2cc1a109c94bf54d1a9d98bdf0d5a9297085cda6`. The other 161 renders are pixel-identical to prior reviewed renders by native slide ID. Fresh API slide order matches the 167-row map; all 167 notes objects contain one 9 pt run. See the [six-row state review](final-batches/batch-03-round142-cfg-page15-build-states-review.csv), [167-row full-batch ledger](final-batches/batch-03-round142-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round142-cfg-page15-build-object-map.csv), and [167-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 16 / Keynote order 17 / output 93, with three build chunks. Batch 3 remains WIP while later source/build reconciliation and acceptance gates remain open.

### Batch 3 Round 141 — CFG page 13 build states and full-batch verification

The native WIP was expanded from 158 to 162 slides at Slides API revision VeqxZcA_Mg7vzg. Outputs 81–85 are the five cumulative states from CFG source page 13 and source Keynote slide order 14: lead bullet, Compilers, Program analyses, Verifiers, and Bug Finder. The fresh connected-API Google PDF has 162 pages, 2,425,769 bytes, SHA256 bc521dd16a24d76f007b7375e6c4bf1123d731e8fa24da1d66ce6118c8126c50. Each new state was individually inspected at 120 dpi against the exact Fall source page and ordered build audit. The other 157 rendered slides match the prior individually reviewed images pixel-for-pixel by native slide ID. Fresh Slides API order readback matches the full 162-row live map exactly. The lower CFG touches the source canvas edge as it does in the source, with no additional clipping or overlap. See the [five-row Round 141 page13 state review](final-batches/batch-03-round141-cfg-page13-build-states-review.csv), [Round 141 full-batch verification](final-batches/batch-03-round141-final-full-batch-verification.csv), and [162-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv). The visual gate is complete for this revision; Batch 3 remains WIP while source/build reconciliation and remaining acceptance gates are open.

### Batch 3 Round 140 — final full-batch verification after page12 build expansion

The fresh 158-page Google Slides API PDF at revision `GppUvyqj4pI35Q` is 2,416,503 bytes, SHA256 `02153c8daafdb5630a6d4d083b9551ca944e9a8d761ac5a8f555a8c557c388b6`. Round 140 records PASS for all 158 slides. Outputs 77–80 are the four cumulative CFG page 12 states and were individually inspected at 120 dpi against the exact Fall source page and build order. The final source page itself places code over the right end of hint text; output 80 reproduces this source-level overlap without introducing new visual drift. The other 154 rendered slides match their previously reviewed renders pixel-for-pixel by native slide ID; output 80 also matches the previous final page 12. Fresh native Slides API readback confirms 158 slide IDs, revision `GppUvyqj4pI35Q`, and the expected output 77–81 insertion anchors. See the [four-row Round 140 page12 review](final-batches/batch-03-round140-cfg-page12-build-states-review.csv), [Round 140 full-batch verification](final-batches/batch-03-round140-final-full-batch-verification.csv), and [158-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv). The all-slide visual gate is complete for this revision; Batch 3 remains WIP while source/build reconciliation and the remaining acceptance gates are open.

### Batch 3 Round 137 — final full-batch visual verification after page9 build expansion

The fresh 155-page Google Slides API PDF at revision `HRPbWY-v5jYjbA` is 2,408,864 bytes, SHA256 `1a67f99778112ff2d5bdbb061b4b1ab39a9e6b88eda54edf274d11687a36fa97`. Round 137 records PASS for all 155 slides. Outputs 71–74 are the four ordered source states from CFG page 9 and were individually inspected at 120 dpi; the other 152 final renders are exact pixel matches to previously reviewed slides matched by native slide ID. The 155-row map matches the API slide order exactly. See the [Round 137 tracker](final-batches/batch-03-round137-final-full-batch-verification.csv) and the [155-row live map](final-batches/batch-03-round34-wip-slide-map.csv). The visual gate is complete for this revision, while source/build reconciliation and other acceptance gates remain open.

### Batch 3 Round 136 — CFG page 9, outputs 71–74, four cumulative states

The source/build audit for the high-confidence Fall CFG page 9 ↔ Keynote source slide 10 match records four chronological reveal chunks: first bullet, second bullet, flame illustration, and final bullet. Three editable native Slides copies were created through `duplicateObject`; `deleteObject` requests removed only later-chunk objects from each earlier cumulative state. Fresh API readback confirms outputs 71–74 are ordered `p10`, `SLIDES_API2132524206_140`, `SLIDES_API2132524206_70`, `SLIDES_API2132524206_0`. The four output renders were individually checked against Fall CFG page 9 and the build audit. See the [four-row review](final-batches/batch-03-round136-cfg-page09-build-states-review.csv) and [Round 137 full-batch verification](final-batches/batch-03-round137-final-full-batch-verification.csv).

### Batch 3 Round 133 — pre-repair independent full-batch second pass

The current 152-page API export at revision `uYnQS7e2f0-iJQ` (2,396,045 bytes; SHA256 `d373db452aaad8c2403d04e177c36c19af980c5e486f4c1313a61faa892a7b93`) was inspected one slide at a time at 120 dpi against source/build order and fit. That pre-repair pass recorded its findings in the [152-row tracker](final-batches/batch-03-round133-full-batch-second-pass.csv). Round 137 is the current final visual verification after repair and the page9 build-state expansion; its 155 rows all pass. Batch 3 remains WIP until source/build reconciliation and all remaining acceptance gates pass.

### Batch 3 Round 132 — CFG page 8, outputs 59–70, twelve individual build-state checks

The WIP was expanded from 141 to 152 slides: eleven native copies precede the retained final page. Outputs 59–70 contain the twelve source-ordered states: left x ≤ 0 label; five By Paragraph chunks; right x > 0 label; right CFG; left CFG; left CFG w/o BBs arrow; right CFG w/ BBs arrow; final left x > 0 label. Both condition-label mappings are confirmed visually. A full-deck render showed the left arrow label touched the dashed code-frame border; a local font-size adjustment to 19 pt makes “CFG w/o BBs” fully visible in all three states where the arrow appears. A prior export also exposed premature underline strokes; both were removed from the first two states and the clean result is confirmed in the current export.

All twelve pages were inspected individually at 120 dpi from the fresh 152-page Google Slides API export and compared with exact CFG PDF page 8 and source/build order. The title, bullet sequence, code, condition labels, both editable CFGs, and arrows fit without unintended clipping or overlap. The PDF is 2,396,045 bytes, SHA256 `d373db452aaad8c2403d04e177c36c19af980c5e486f4c1313a61faa892a7b93`. Live Slides API readback at revision `uYnQS7e2f0-iJQ` confirms 152 slides in mapped order; all 152 IDs match the updated live map. See the [12-row review](final-batches/batch-03-round132-cfg-page08-build-states-review.csv), [12-step source/object map](final-batches/batch-03-round132-cfg-page08-build-object-map.csv), [source/build locator crosswalk](final-batches/batch-03-round132-cfg-page08-build-object-map.csv), and [152-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv). This is first-pass review only; the independent full-batch second pass and other Batch 3 acceptance gates remain open.

### Batch 3 Round 131 — CFG page 7, WIP outputs 33–58, 26 individual build-state checks

The 26 cumulative states are ordered by source Keynote build chunks: four text claims, the code-to-CFG arrow, five CFG node/label pairs, the Edges explanation, incoming and branch arrows, four condition labels, the dashed CFG frame, CFG label and underline, the L6 node, and the final L6-to-L10 edge. All 26 output pages were inspected individually at 120 dpi from a fresh Google Slides API export and compared with exact Fall CFG PDF page 7 and the decoded source/build order. Each state shows its expected cumulative additions; the title, editable text/code, and diagram remain in bounds with no unintended clipping or overlap. The final state at output 58 matches the source page's complete diagram and text. The 141-page PDF is 2,349,632 bytes, SHA256 `286ab8de3994b9e7da044f26b654a60e6a1b594ea727451797fd496bcf1f0f27`. At the time of Round 131, live Slides API readback at revision `3kJfE8fnVEjPFw` confirmed the 141-slide order and page-element counts, matching that round’s 141-row map. Round 132 later inserted eleven states, so the current map now has 152 rows; see the [26-row Round 131 review](final-batches/batch-03-round131-cfg-page07-build-states-review.csv) and the [current 152-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv). This is first-pass review only; the independent full-batch second pass and other Batch 3 acceptance gates remain open.

### Batch 3 Round 130 — CFG page 6, WIP outputs 26–32, seven individual build-state checks

Six native copies of source Keynote slide 7 precede the retained final state. Outputs 26–32 show the seven cumulative text states in source build order: the opening trace-set claim; infinite states; long or infinite traces; Rice’s Theorem; Halting Problem; single-trace membership; and the testing-purpose conclusion. Live Slides API readback at revision `v5CkSSWjagdLXA` confirms the seven ordered IDs and element counts; the [116-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv) matches the live slide order.

Every page was inspected individually at 120 dpi from a fresh 116-page Google API export against exact Fall CFG PDF page 6 and the decoded build sequence. All seven states pass; title, orange emphasis, bullet hierarchy, static trace diagram, and page fit are preserved, with no clipping or overlap. The export is 2,237,191 bytes (SHA256 `c3a46c6c778d143e992e8949f2a60ee1b3c6f6aa8673b74d2ec5ef2be6253d9e`). See the [Round 130 seven-row review record](final-batches/batch-03-round130-cfg-page06-build-states-review.csv). This is first-pass coverage only; the independent full-batch second pass and other acceptance checks remain open.

### Batch 3 Round 129 — CFG page 3, WIP outputs 20–23, four individual build-state checks

Three native copies precede the retained final state for the four By Paragraph chunks: Last Time heading, recipe bullet, Today heading, and source-code-access question. Current native readback at revision `SFPv8ON60gSENA` confirms the four slide positions and the [110-row WIP source/build map](final-batches/batch-03-round34-wip-slide-map.csv) matches all live slide IDs in order.

All four output pages were inspected individually at 120 dpi in a fresh 110-page API-exported Google PDF against exact Fall CFG PDF page 3 and the source chunk sequence. Every state passes with source emphasis and line wraps; no added clipping or overlap. The export is 2,180,965 bytes (SHA256 `42b0c19eecf76fe32cf19672cc181910690a8560faba5dec8969b3dbf031d43a`). See the [Round 129 four-row review record](final-batches/batch-03-round129-cfg-page03-build-states-review.csv). The independent full-batch second review and remaining acceptance checks are open.

### Round 128 — CFG page 2, WIP outputs 8–19, twelve individual build-state checks

The live WIP now has 107 slides at revision `BSBDeYjwmsyE_A`. Eleven native copies of CFG source page 2 precede the retained final state. Their twelve ordered states reveal the Black Box SUT label, outer partition boundary, b1 label, three separators and remaining b labels, then the Last Time heading, recipe bullet, and Key Idea bullet. The updated [107-row source/build map](final-batches/batch-03-round34-wip-slide-map.csv) matches live IDs and order.

All twelve output pages were inspected individually at 120 dpi against exact Fall CFG PDF page 2 and the decoded source build sequence. Every state passes; the existing source-matched lower-edge crop remains and no new clipping or overlap was introduced. The fresh API-rendered Google PDF contains 107 pages and is 1,936,100 bytes (SHA256 `fbef2b987e254d1ccdd03cadae61054c7e2acca7bc2b69396584d35399540e36`). The [Round 128 twelve-row review record](final-batches/batch-03-round128-cfg-page02-build-states-review.csv) records each result. This is first-pass coverage only; the independent full-batch second pass and remaining acceptance checks are open.

### Round 127 — CFG page 1, WIP outputs 2–7, six individual build-state checks

Five native copies precede the retained final state for the source’s five By Paragraph chunks and All at Once poll-chart chunk. All six pages were inspected individually at 150 dpi in a fresh 96-page Google export; the final state includes the complete editable poll chart, while earlier states reveal only the cumulative announcement text. All six first-pass checks pass. See the [Round 127 six-row review record](final-batches/batch-03-round127-p2-build-states-review.csv). Its second independent pass remains open.

### Round 125 — CFG page 15, WIP position 16 individual static-page review

WIP position 16 was compared at 150 dpi with exact CFG PDF page 15. The title/rule, CFG, path definition, emphasis, Examples label, and all four examples match without clipping or unintended overlap. Fresh Slides API readback confirms 47 page elements and 21 text elements. Mean absolute RGB difference is 11.2005; luma-difference-above-24 fraction is 0.055319. This completes the individual static-page first review only. The source has one By Paragraph event and six chunks; expansion and build-state review remain open. See the [Round 125 evidence](final-batches/batch-03-round125-cfg-page15-wip-review.csv), [91-position tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [WIP source/build map](final-batches/batch-03-round34-wip-slide-map.csv).

### Round 124 — CFG page 13, WIP position 14 individual static-page review

WIP position 14 was compared at 150 dpi with exact CFG PDF page 13. The title/rule, primary and nested bullet hierarchy, CFG nodes/arrows, and branch labels match. The lower CFG reaches the canvas edge in both source and WIP; no added clipping or overlap was found. Fresh API readback confirms 35 page elements and 17 text elements. Mean absolute RGB difference is 6.7943; luma-difference-above-24 fraction is 0.032695. This is the static-page first review only. The source has one By Paragraph event and five chunks; expansion and build-state review remain open. See the [Round 124 evidence](final-batches/batch-03-round124-cfg-page13-wip-review.csv), [91-position tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [WIP source/build map](final-batches/batch-03-round34-wip-slide-map.csv).

### Round 123 — CFG page 12, WIP position 13 individual static-page review

WIP position 13 was compared at 150 dpi with exact CFG PDF page 12. The title, CFG, prompt, mixed-font hints, and all eleven syntax-colored code rows fit the source layout after Source Sans Pro/Source Code Pro style repairs and wider code text boxes. The first fresh export exposed code comment wrapping; the geometry repair was checked in a second fresh API export, which shows no wrapping collisions, clipping, or overlap. Fresh Slides API readback confirms 66 page elements and 26 text elements. Mean absolute RGB difference is 4.1125; luma-difference-above-24 fraction is 0.028618. This clears the individual static-page review only. The source has two ordered build events and four chunks; expansion and build-state slide review remain open. See the [Round 123 evidence](final-batches/batch-03-round123-cfg-page12-wip-review.csv), [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [WIP source/build map](final-batches/batch-03-round34-wip-slide-map.csv).

### Round 122 — CFG page 11, WIP position 12 individual first review

WIP position 12 was compared at 150 dpi with exact page 11 of `05-408st-cfg.pdf`. A revision-guarded Slides API update fitted the title to source width in Helvetica Neue 54 pt, and code, line numbers, and graph conditions were set to Source Code Pro with widened text boxes to preserve source line breaks. One duplicated `target < a[middle]` condition was removed and a single editable condition label was placed at the source geometry. Fresh Slides API readback confirms 89 elements and one copy of that label. Mean absolute RGB difference is 7.5318; luma-difference-above-24 fraction is 0.050456, improved from 9.4801 and 0.061109 before repair. The static source-page review passes. Source order 12 has one Keynote appear event; build ordering and expansion remain open. See the [Round 122 evidence](final-batches/batch-03-round122-cfg-page11-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 121 — CFG page 10, WIP position 11 individual first review

WIP position 11 was compared at 150 dpi with exact page 10 of `05-408st-cfg.pdf`. Revision-guarded Slides API updates set the title to Helvetica Neue 54 pt and the title width now matches the source; code, number markers, and graph conditions use Source Code Pro. The two longer code text frames were widened to retain all six source code lines, and an extra `false` label absent from source was removed. Fresh API readback confirms these changes and all 59 slide elements. Mean absolute RGB difference is 4.2785; luma-difference-above-24 fraction is 0.026510, improved from 4.7847 and 0.029253 before repair. The static source-page review passes. Source order 11 has one Keynote appear event; build ordering and expansion remain open. See the [Round 121 evidence](final-batches/batch-03-round121-cfg-page10-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 120 — CFG page 9, WIP position 10 individual first review

WIP position 10 was compared at 150 dpi with exact page 9 of `05-408st-cfg.pdf`. Revision-guarded Slides API edits reduced the title from 60 pt to 55 pt and four explanatory text boxes from 36 pt to 33.5 pt. Fresh API readback confirms these sizes; all 67 slide elements, full text, code, image, and CFG are present. Mean absolute RGB difference is 9.4449; luma-difference-above-24 fraction is 0.052527, improved from 11.0255 and 0.058818 before repair. The slide passes its static source-page review. Source order 10 has two Keynote effects across four chunks; build ordering and expansion remain open. See the [Round 120 evidence](final-batches/batch-03-round120-cfg-page09-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 119 — CFG page 8, WIP position 9 individual first review

WIP position 9 was compared at 150 dpi with exact page 8 of `05-408st-cfg.pdf`. A revision-guarded Slides API edit reduced the title from 60 pt to 56 pt so it fits the source-width blue rule. Fresh API readback confirms the title and all 108 slide elements, including five bullets and emphasis, code, both CFGs, and labels. Mean absolute RGB difference is 17.9950; luma-difference-above-24 fraction is 0.094363, improved from 18.2065 and 0.095224 before repair. The slide passes its static source-page review. Source order 9 has 12 Keynote build events across eight chunks; build ordering and expansion remain open. See the [Round 119 evidence](final-batches/batch-03-round119-cfg-page08-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).


### Round 117 — CFG page 6, WIP position 7 individual first review

WIP position 7 was individually compared at 150 dpi with exact page 6 of `05-408st-cfg.pdf`. The source-order audit flags one unclassified Keynote build event (seven chunks), so this record covers the static source-page state; build inspection and expansion remain open. The 60 pt title extended beyond the source blue underline; a revision-guarded Slides API update reduced it to 55.5 pt, aligning the text bounds to the source underline. The right CFG region fill was changed to RGB(156,211,156), and its outer boundary to RGB(156,156,156), 25200 EMU, DOT. Fresh API readback confirms the styles. The title, all six main and nested bullet statements, orange emphasis, CFG nodes and paths match. The fresh 91-page Google Slides export at revision `dVVV7GkmP2cYeQ` gives mean absolute RGB difference 16.3883 and luma-difference-above-24 fraction 0.08418; residuals are minor text rasterization differences. This is the individual static first review only; its build event and independent second review remain before acceptance. See the [Round 117 record](final-batches/batch-03-round117-cfg-page06-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 116 — CFG page 5, WIP position 6 individual first review

WIP position 6 was individually compared at 150 dpi with exact page 5 of `05-408st-cfg.pdf`. The source contains both vertically stacked photos and the CFG diagram, with no Java code. Revision-guarded Slides API updates retained the full photo image, removed the inherited code frame and numbered/code text objects, changed the graph region fill to source RGB(156,211,156), and changed its boundary to source-gray RGB(156,156,156), 25200 EMU, DOT. Fresh API readback confirms the photo is uncropped, code objects are gone, and graph properties match. The fresh 91-page Google Slides export at revision `IlinHB2yIwkxeQ` compares at 150 dpi with mean absolute RGB difference 2.0444 and luma-difference-above-24 fraction 0.01215. This is the individual first review only; position 6 still requires the independent second review before Batch 3 acceptance. See the [Round 116 record](final-batches/batch-03-round116-cfg-page05-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 115 — CFG page 4, WIP position 5 individual first review

WIP position 5 was individually compared at 150 dpi with exact page 4 of `05-408st-cfg.pdf`. Its static source has no build events: one square photo at upper left and the editable `max(int a, int b)` Java code at upper right. The initial WIP showed two vertically stacked photo frames from one oversized image. A revision-guarded Slides API update cropped image `p5_i506` to the source-visible top-left square and halved its transform. Fresh API readback confirms the crop and transform, and the fresh 91-page Google Slides export at revision `KseP5H_sMS3n_g` shows only the intended photo with the code unobscured. Source comparison at 150 dpi gives mean absolute RGB difference 2.7688 and luma-difference-above-24 fraction 0.02074, improved from 41.6497 and 0.19710 before repair. This is the individual first review only; position 5 still requires the independent second review before Batch 3 acceptance. See the [Round 115 record](final-batches/batch-03-round115-cfg-page04-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 114 — CFG page 3, WIP position 4 review

WIP position 4 was reviewed at 150 dpi against exact page 3 of `05-408st-cfg.pdf`. The `Game Plan` title was reduced from 80 to 72 pt; the right CFG region fill was changed from RGB(0,143,0) to source RGB(156,211,156), and the outer boundary was changed to a source-gray dotted outline. Fresh Slides API readback confirms the final 72 pt title and graph properties. The fresh 91-page Google PDF at revision `wuN_tOZkLk8KcQ` was compared with the exact source page. The Last Time/Today hierarchy, bullet wording, emphasis, line breaks, CFG labels, paths, and layout match. Mean absolute RGB difference improved from 16.1426 to 11.5173; fraction with luma difference above 24 improved from 0.08976 to 0.05650. The final PDF is 1,171,148 bytes, SHA256 `66ddd4c7f6ef212a29bb1c045d901ff6631f83902c1d126cb8bd5862d81c81e1`. See the [Round 114 review record](final-batches/batch-03-round114-cfg-page03-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 113 — CFG page 2, WIP position 3 review

WIP position 3 was reviewed at 150 dpi against exact page 2 of `05-408st-cfg.pdf`. The `Game Plan` title was reduced from 80 to 72 pt; the source blue rule was restored with exact source geometry, RGB, and weight; duplicate Black/Box SUT text pairs were replaced with one editable label each; and the green CFG fill and dotted gray boundary were repaired to source colors. Fresh Slides API readback confirms all final properties. The fresh 91-page Google PDF at revision `gntLbWkVk18y6g` was compared with the exact source page. The body text, bullets, emphasis, diagram labels, arrows, four partitions, and layout match; no added clipping or overlap. Mean absolute RGB difference improved from 24.7210 to 21.7172; fraction with luma difference above 24 improved from 0.12967 to 0.10258. The final PDF is 1,171,131 bytes, SHA256 `389aa8843a6bd1bb5abee7df3a3359f3dad034d9381f771f668aacc930e4295b`. See the [Round 113 review record](final-batches/batch-03-round113-cfg-page02-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 112 — CFG page 1, WIP position 2 review

WIP position 2 was reviewed at 150 dpi against exact page 1 of `05-408st-cfg.pdf`. The announcement hierarchy, bold emphasis, text, line breaks, blue title rule, attendance poll labels, bar colors, axes, and proportions match. The initial `Game Plan` title was wider than the source; a revision-guarded Slides API update reduced it from 80 to 72 pt. Fresh API readback confirms the title size, editable text, and native blue rule object. The fresh 91-page Google PDF at revision `AACOtlsu03lMsA` was compared with the exact source render. All content fits without clipping or unintended overlap. Mean absolute RGB difference improved from 11.6939 to 10.9890; fraction with luma difference above 24 improved from 0.05305 to 0.05026. The final PDF is 1,171,042 bytes, SHA256 `69a1734ddeb66b5f7020759d63661197ec7b3492cfb6b4a7ee50d608842557ed`. See the [Round 112 review record](final-batches/batch-03-round112-cfg-page01-wip-review.csv) and [91-slide tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 110 — Graph-Based Coverage page 62 recap review

WIP position 91 (`p91`), Coverage PDF page 62, was reviewed at 150 dpi against its exact source. The “Recap” title, Today/Next Time hierarchy, six recap points, nested indentation, colored semantic terms, bold/underlined headings, wording, and line breaks match. The initial title was wider than the source; a revision-guarded Slides API update reduced it from 80 to 72 pt. Fresh API readback confirms the exact title and size. The 91-page Drive API PDF at revision `7W9ij4kt77uwPw` was compared at 150 dpi with exact source page 62. The title bounds match and all recap content fits. Mean absolute RGB difference is 14.9799; fraction with luma difference above 24 is 0.07316. The PDF is 1,171,040 bytes, SHA256 `2a56aca07b88a19cd86eb3eb109e105dbf78de7374a9ca5c72c6729f236509ec`. See the [Round 110 review record](final-batches/batch-03-round110-gbc-page62-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 109 — Graph-Based Coverage page 61 round-trip criteria review

WIP position 90 (`p90`), Coverage PDF page 61, was reviewed at 150 dpi against its exact source. The heading, round-trip definitions, bullet order, line breaks, bold lead terms, and source wording match. The initial export had an oversized title and long definition lines reaching or crossing the right edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt and the seven long text boxes from 35 to 32 pt. Fresh API readback confirms exact wording and styles. The 91-page Google PDF at revision `6_vl9dvePqQ64w` was compared at 150 dpi with exact source page 61. All definition lines fit. Mean absolute RGB difference is 16.6046; fraction with luma difference above 24 is 0.07712. The PDF is 1,171,044 bytes, SHA256 `ffaeb30e360c0cbc4a0e245a84c82dd03bc8209ecd4d03f20160464fcc6e5513`. See the [Round 109 review record](final-batches/batch-03-round109-gbc-page61-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 108 — Graph-Based Coverage page 60 taxonomy review

WIP position 89 (`p89`), Coverage PDF page 60, was reviewed at 150 dpi against its exact source. The title, blue boxes, taxonomy connectors, seven subset symbols, coverage labels, and Prime Path blue emphasis match. In the initial export, the title was too wide and all six labels exceeded or crowded their boxes. Revision-guarded Slides API updates reduced the title from 80 to 72 pt and the six labels from 29–30 to 24 pt. Fresh API readback confirms exact text and final sizes. The 91-page Drive API PDF at revision `vSq5_AtE5on53g` was compared at 150 dpi with exact source page 60. Every label fits without clipping or unintended overlap. Mean absolute RGB difference is 11.6495; fraction with luma difference above 24 is 0.05341. The PDF is 1,171,045 bytes, SHA256 `9c7e8c57008bbe34d2c630a3f44bdf58e983ff3b51fa3cde8866f6938c194113`. See the [Round 108 review record](final-batches/batch-03-round108-gbc-page60-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 107 — Graph-Based Coverage page 59 refining criteria review

WIP position 88 (`p88`), Coverage PDF page 59, was reviewed at 150 dpi against its exact source. The title, blue rule, four statements, text wrapping, bold/underlined labels, and bullet hierarchy match. The initial title was wider than the source; revision-guarded Slides API updates reduced it from 80 to 68 pt. Fresh API readback confirms the title text and size, and the full 91-page Drive API PDF at revision `hJtuCn-vCfFCkA` was compared at 150 dpi with exact source page 59. The title bounds now match the source and every line fits without clipping or overlap. Mean absolute RGB difference is 17.9491; fraction with luma difference above 24 is 0.08225. The PDF is 1,171,070 bytes, SHA256 `22ab78c640254216b30d31733d714c92c3646358abaa343c1c337f58432427d4`. See the [Round 107 review record](final-batches/batch-03-round107-gbc-page59-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).



### Round 106 — Graph-Based Coverage page 58 detour definition review

WIP position 87 (`p87`), Coverage PDF page 58, was reviewed at 150 dpi against its exact source. The graph, detour definition, highlighted tour example, closing explanation, wording and line breaks match. The initial export clipped the title and long explanation and path lines. Revision-guarded Slides API updates reduced the title from 80 to 72 pt and seven text boxes from 35 to 28 pt. Fresh API readback confirms all source wording, colors and emphasis remain. The 91-page export at revision `UXu9TjrE4bpxbQ` was downloaded through the Drive API and compared at 150 dpi with exact source page 58. Every line now fits. Mean absolute RGB difference is 16.2408; fraction with luma difference above 24 is 0.07880. The PDF is 1,171,067 bytes, SHA256 `1951dc7b10393443265b0c80dce90874d7219fbcc09f7d46553856679a274d89`. See the [Round 106 review record](final-batches/batch-03-round106-gbc-page58-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 105 — Graph-Based Coverage page 57 sidetrip definition review

WIP position 86 (`p86`), Coverage PDF page 57, was reviewed at 150 dpi against its exact source. The CFG, sidetrip definition, color-emphasized tour examples, wording and line breaks match. The initial export clipped the title and several long explanation and path lines at the right edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt and eight text boxes from 35 to 28 pt. Fresh API readback confirms all source wording and emphasis remain. The 91-page export at revision `UXu9TjrE4bpxbQ` was retrieved through the Drive API and compared at 150 dpi with exact source page 57. All explanatory and path lines now fit. Mean absolute RGB difference is 15.9205; fraction with luma difference above 24 is 0.07796. The PDF is 1,171,075 bytes, SHA256 `70f528df9f85c48b119a95d1d8f1c21a996750c23d36dd5b10a21c246ff7b44e`. See the [Round 105 review record](final-batches/batch-03-round105-gbc-page57-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 104 — Graph-Based Coverage page 56 prime-path limitations review

WIP position 85 (`p85`), Coverage PDF page 56, was reviewed at 150 dpi against its exact source. The title, CFG, two limitation points, two loop-exit path examples, wording, line breaks and gray node emphasis match. The initial export clipped the title and several long text lines at the right edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt and limitation/body lines from 32.9 to 28 pt. Fresh API readback confirms all original words and emphasis remain. The 91-page export at revision `UXu9TjrE4bpxbQ` was retrieved through the Drive API and compared at 150 dpi with exact source page 56. All text and path examples fit; graph layout matches. Mean absolute RGB difference is 14.5097; fraction with luma difference above 24 is 0.07564. The PDF is 1,171,085 bytes, SHA256 `2305596e2082af11da82f503d19ad5b799df3d2884217cfa10155f347c914358`. See the [Round 104 review record](final-batches/batch-03-round104-gbc-page56-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 103 — Graph-Based Coverage page 55 criteria relationship review

WIP position 84 (`p84`), Coverage PDF page 55, was reviewed at 150 dpi against its exact source. The coverage hierarchy, subset marks, five labels, PPC/EC question and answer, colors, and CFG match. The initial export had an oversized title and several labels extending past or touching their boxes. Revision-guarded Slides API updates reduced the title from 80 to 64 pt, four labels from 30 to 26 pt, and “Node Coverage” to 24 pt. Fresh API readback confirms the updates. The 91-page export at revision `UXu9TjrE4bpxbQ` was downloaded through the Drive API and compared at 150 dpi with exact source page 55. Labels now fit their boxes; graph and relationship content remain visible. Mean absolute RGB difference is 10.5878; fraction with luma difference above 24 is 0.04880. The PDF is 1,171,077 bytes, SHA256 `527fc3e96d55f5645d9146dfb9c471e532c81c2cd825f0e5b5060a147fba2e0b`. See the [Round 103 review record](final-batches/batch-03-round103-gbc-page55-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 102 — Graph-Based Coverage page 54 criteria relationship review

WIP position 83 (`p83`), Coverage PDF page 54, was reviewed at 150 dpi against its exact source. The coverage hierarchy, subset markers, five coverage labels, question/answer, test tours, colors, and CFG match. The initial export had an oversized title clipped at the right and overlapping the rule, and each label crowded or exceeded its box. Revision-guarded Slides API updates reduced the title from 80 to 64 pt, four coverage labels from 30 to 26 pt, and the long “Node Coverage” label to 24 pt. Fresh API readback confirms the revised sizes. The 91-page export at revision `bknTfyjho_QLSw` was retrieved through the Drive API and compared at 150 dpi with exact source page 54. The title and every box label now fit with clear margins; graph, bullets and colors match. Mean absolute RGB difference is 13.6822; the fraction with luma difference above 24 is 0.06330. The PDF is 1,171,084 bytes, SHA256 `5986114a643b11d734a278255ec90f2cb7d3110515885b7f06515b013eb2e2d3`. See the [Round 102 review record](final-batches/batch-03-round102-gbc-page54-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 101 — Graph-Based Coverage page 53 prime-path list review

WIP position 82 (`p82`), Coverage PDF page 53, was reviewed at 150 dpi against the exact source. Its CFG, five prime paths, and length 0, 1, and 2 path lists match the source, including colors and order. The initial export clipped the “Your Turn:” title at the top; a revision-guarded Slides API update reduced it from 80 to 72 pt. Fresh API readback confirms the title and all path text. The 91-page export at revision `wmdcLsUHadq2eA` was retrieved through the Drive API and compared at 150 dpi with exact source page 53. All content matches; the Prime Paths panel’s lower crop is present in the source and WIP. Mean absolute RGB difference is 6.0589 and the fraction with luma difference above 24 is 0.03183. The PDF is 1,171,084 bytes, SHA256 `348559b820f1bce56b000da9e76a8340cd7c022a710ada4307354fbeaaf8c359`. See the [Round 101 review record](final-batches/batch-03-round101-gbc-page53-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 100 — Graph-Based Coverage page 52 algorithm and graph review

WIP position 81 (`p81`), Coverage PDF page 52, was reviewed at 150 dpi against its exact source. The four-node graph and nine-step prime-path algorithm match. The original graph crop at the left edge is present in the source and WIP. The initial export showed the title clipped at the top and algorithm lines 4 and 7 crossing the right edge of their panel. Revision-guarded Slides API updates reduced the title from 80 to 72 pt, line 4 from 22 to 20 pt, and line 7 from 22 to 18 pt. Fresh API readback confirms the text and styles. The 91-page export at revision `e9rGQ2V1kBg37A` was downloaded through the Drive API and compared at 150 dpi with exact source page 52. All lines fit within the algorithm panel; graph, text order, and emphasis match. Mean absolute RGB difference is 9.7321 and fraction with luma difference above 24 is 0.04821. The PDF is 1,171,087 bytes, SHA256 `02a6184f0cdcf949e283c72cb79330f43f5b5c1ed6f9369d60704dc8d7ca80e5`. See the [Round 100 review record](final-batches/batch-03-round100-gbc-page52-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 99 — Graph-Based Coverage page 51 prime-path review

WIP position 80 (`p80`), Coverage PDF page 51, was reviewed at 150 dpi against its exact source. The CFG, nine prime paths (`a.` through `i.`), and three Observe notes match, including the blue, purple, green, and orange text highlights and source line breaks. The first export showed an oversized title, three long note lines overflowing their text frames, and prime paths `g.`–`i.` touching the panel edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt, the long note lines from 35 to 28 pt, and the three long path values from 22 to 20 pt. Fresh API readback confirms the updates. The 91-page export at revision `eSN5iW9VxRrJMw` was retrieved through the Drive API and compared at 150 dpi with exact source page 51. All text now fits; graph geometry, path order, highlights, and note line breaks match. Mean absolute RGB difference is 14.1875, and the fraction with luma difference above 24 is 0.06902. The PDF is 1,171,016 bytes, SHA256 `398b72bd5830c090758d7bdf86756419a2a1f981ff951589ae4c5a5e96686c6a`. See the [Round 99 review record](final-batches/batch-03-round99-gbc-page51-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 98 — Graph-Based Coverage page 50 prime-path review

WIP position 79 (`p79`), Coverage PDF page 50, was reviewed at 150 dpi against the exact source. The CFG, nine prime paths (`a.` through `i.`), and two Observe notes match, including purple `e`/`g` and green `f` highlights and the note line breaks. The initial export had an oversized title, both long note lines crossing their right text frames, and prime paths `g.`–`i.` tight against the panel edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt, the two long note lines from 35 to 28 pt, and those three path values from 22 to 20 pt. Fresh API readback confirms the updated styles and text. The 91-page export at revision `OrA4VaCxJQp72A` was downloaded through the Drive API and compared at 150 dpi with exact source page 50. Title, notes, list order, colored text, graph geometry, and arrows match; all text fits. Mean absolute RGB difference is 11.6157 and the fraction with luma difference above 24 is 0.05688. The PDF is 1,170,996 bytes, SHA256 `58af0b0d7b4a78013bd49813675af6b040f42033bafe456d19f08bb0fb4ac283`. See the [Round 98 review record](final-batches/batch-03-round98-gbc-page50-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 97 — Graph-Based Coverage page 49 prime-path review

WIP position 78 (`p78`), Coverage PDF page 49, was reviewed at 150 dpi against the exact source. The CFG, nine prime paths (`a.` through `i.`), source color highlights, and “Observe” note match. The first export showed the title too large, the full test-case line beyond its frame, and prime paths `g.`–`i.` extending into the right panel edge. Revision-guarded Slides API updates reduced the title from 80 to 72 pt, the long note line from 35 to 28 pt, and those three path values from 22 to 20 pt. Fresh API readback confirms the revised text and styles. The current 91-page export at revision `gQo1jwNDgyZOQA` was retrieved through the Drive API and compared at 150 dpi with exact source page 49. The title and all text fit; list order, graph geometry, arrows, node outlines, highlights, and line wrapping match. Mean absolute RGB difference is 9.1473; the fraction with luma difference above 24 is 0.04534. The PDF is 1,170,982 bytes, SHA256 `6cd67d0985e0efbd25907d715be8669e51c1db9e959a28a9269eaf97c1cc6d91`. See the [Round 97 review record](final-batches/batch-03-round97-gbc-page49-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 96 — Graph-Based Coverage page 48 prime-path review

WIP position 77 (`p77`), Coverage PDF page 48, was reviewed at 150 dpi against the exact source. It contains the CFG, eighteen marked paths (`a.` through `r.`), nine prime paths, and the nine-step algorithm. Purple/orange marked-path and blue prime-path emphasis match the source. Initial crops showed the last three marked-path and final three prime-path values crossing their respective panel borders. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, headings to 26 pt, and those six long values from 22 to 20 pt. Fresh API readback confirms all content. The current 91-page export at revision `2dr5EP2D1_j7Hg` was retrieved through the Drive API and compared at 150 dpi to exact source page 48. Focused crops confirm the long values now fit. Mean absolute RGB difference is 13.3933 and the fraction with luma difference above 24 is 0.01020. The export is 1,170,963 bytes, SHA256 `cf8b2be96bb04230487cd617334e9e17f01e58362bfd3cf099f7c03cfb628a62`. See the [Round 96 review record](final-batches/batch-03-round96-gbc-page48-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 95 — Graph-Based Coverage page 47 marked-path and length-four review

WIP position 76 (`p76`), Coverage PDF page 47, was reviewed at 150 dpi against the exact source. It contains the CFG, eighteen marked paths (`a.` through `r.`), three simple paths of length four, and the nine-step prime-path algorithm. Purple/orange emphasis matches the source in both path lists. Initial rendering showed the final three marked-path values extending beyond the right panel. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, table headings to 26 pt, and those three long values from 22 to 20 pt. Fresh API readback confirms all paths, colors, and algorithm lines; a focused panel render verifies all values now fit. The current 91-page export at revision `jnAxGdLiBmdHgw` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 47. Mean absolute RGB difference is 13.3830 and the fraction with luma difference above 24 is 0.00970. The export is 1,170,905 bytes, SHA256 `3fd37fc411cbedda1c06bbe75304654182948101b0607fdf08372eed1856bfb6`. See the [Round 95 review record](final-batches/batch-03-round95-gbc-page47-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 94 — Graph-Based Coverage page 46 marked-path and length-three review

WIP position 75 (`p75`), Coverage PDF page 46, was reviewed at 150 dpi against the exact source. It contains the CFG, fifteen marked paths (`a.` through `o.`), eight simple paths of length three, and the nine-step prime-path algorithm. Purple/orange emphasis matches the source in both path lists. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms all paths, colors, and algorithm lines. The current 91-page export at revision `IPRcGJCNb-UNcg` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 46. The full marked list and all eight length-three paths are visible within their boxes. Mean absolute RGB difference is 13.6662 and the fraction with luma difference above 24 is 0.00988. The export is 1,170,821 bytes, SHA256 `fd4c1da20492d5e3c14b853f0146de948e75747b65b8ac507753ca2557bc74ae`. See the [Round 94 review record](final-batches/batch-03-round94-gbc-page46-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Historical Round 93 — Graph-Based Coverage page 45 marked-path and length-two review

WIP position 74 (`p74`), Coverage PDF page 45, was reviewed at 150 dpi against the exact source. It contains the CFG, nine marked-path results, eleven simple paths of length two, and the nine-step prime-path algorithm. Purple/orange emphasis matches the source across both lists. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms all paths, colors, and algorithm lines. The current 91-page export at revision `WdV9u6WhlI0g_Q` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 45. All content fits, including both colored lists. Mean absolute RGB difference is 13.5005 and the fraction with luma difference above 24 is 0.00925. The export is 1,170,759 bytes, SHA256 `5a91554b9aeb20d6d2af0c8130972dd1ddc99e50fedf8f6113613e6a9f6871af`. See the [Round 93 review record](final-batches/batch-03-round93-gbc-page45-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Historical Round 92 — Graph-Based Coverage page 44 length-two paths and algorithm review

WIP position 73 (`p73`), Coverage PDF page 44, was reviewed at 150 dpi against the exact source. It contains the CFG, marked-path results `a. [7]`, `b. [4, 7]`, and `c. [5, 7]`, eleven simple paths of length two, and the nine-step prime-path algorithm. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms all paths and algorithm lines. The current 91-page export at revision `RrnZaFf32-lU1Q` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 44. The eleven paths fit inside the source-positioned table. Mean absolute RGB difference is 13.3796 and the fraction with luma difference above 24 is 0.00815. The export is 1,170,704 bytes, SHA256 `2a83b851bd529c0b95d29b56fee8330d450120229e8dcf5ff94388788afd1e3a`. See the [Round 92 review record](final-batches/batch-03-round92-gbc-page44-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 91 — Graph-Based Coverage page 43 length-two paths and algorithm review

WIP position 72 (`p72`), Coverage PDF page 43, was reviewed at 150 dpi against the exact source. It contains the CFG, marked-path result `a. [7]`, nine simple paths of length one, eleven simple paths of length two, and the nine-step prime-path algorithm. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms every path and algorithm line. The current 91-page export at revision `LAZ8SlJ7OxyDsA` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 43. Both tables and all 20 listed paths fit. Mean absolute RGB difference is 14.7545 and the fraction with luma difference above 24 is 0.00942. The export is 1,170,645 bytes, SHA256 `6b4acdf1ffd7d78fdf12cd0c9129c6395d6e9a37d6d7bb1bddabf2455ebe943d`. See the [Round 91 review record](final-batches/batch-03-round91-gbc-page43-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 90 — Graph-Based Coverage page 42 marked-paths and algorithm review

WIP position 71 (`p71`), Coverage PDF page 42, was reviewed at 150 dpi against the exact source. It contains the CFG, marked-path results `a. [7]`, `b. [4, 7]`, and `c. [5, 7]`, nine simple paths of length one with purple `f. [4, 7]` and `g. [5, 7]`, and the nine-step prime-path algorithm. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms all content and colors. The current 91-page export at revision `DHf890lp4HR8Cw` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 42. All text fits its frames. Mean absolute RGB difference is 12.7284 and the fraction with luma difference above 24 is 0.00783. The export is 1,170,593 bytes, SHA256 `c0a3d1234d6a8b3207b27dffb69762892e37f8d90eedc6abf136cdc3c7b2c01a`. See the [Round 90 review record](final-batches/batch-03-round90-gbc-page42-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 89 — Graph-Based Coverage page 41 revealed-paths and prime-path algorithm review

WIP position 70 (`p70`), Coverage PDF page 41, was reviewed at 150 dpi against the exact source. It contains the CFG, Marked Paths result `a. [7]`, nine simple paths of length one, and the nine-step prime-path algorithm. The copied slide’s 80 pt title overlapped the Marked Paths box, its 22 pt algorithm lines exceeded their frame, and its 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and table headings to 26 pt. Fresh API readback confirms all content. The current 91-page export at revision `9E9BE7axB82E4A` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 41. All content is visible and text fits its frames. Mean absolute RGB difference is 12.6875 and the fraction with luma difference above 24 is 0.00757. The export is 1,170,525 bytes, SHA256 `55ee96ec0b0ca782eff193122a52196ac20b1dfe82cc169ea321443bbc71f8f1`. See the [Round 89 review record](final-batches/batch-03-round89-gbc-page41-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 88 — Graph-Based Coverage page 40 simple-paths and prime-path algorithm review

WIP position 69 (`p69`), Coverage PDF page 40, was reviewed at 150 dpi against the exact source. It contains the CFG, seven simple paths of length zero, the revealed Marked Paths result `a. [7]`, nine simple paths of length one, and the nine-step prime-path algorithm. The 80 pt title overlapped the Marked Paths box, the 22 pt algorithm lines exceeded their frame, and the 28 pt table headings were too large. Revision-guarded Slides API updates reduced the title to 72 pt, algorithm heading/selected lines to 20/18 pt, and headings to 26 pt. Fresh API readback confirms all content and formatting. The current 91-page export at revision `u4pwfhFsb1vFig` was retrieved through the Drive API, rendered at 150 dpi, and compared to exact source page 40. All text fits; no content is hidden. Mean absolute RGB difference is 13.3961 and the fraction with luma difference above 24 is 0.00839. The export is 1,170,468 bytes, SHA256 `f3c0b94790fc37e733e3835f98c8b4b9e0a234337ae2208348e9cc45d5cf51d6`. See the [Round 88 review record](final-batches/batch-03-round88-gbc-page40-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 86 — Graph-Based Coverage page 38 prime-path algorithm and simple-paths review

WIP position 67 (`p67`), Coverage PDF page 38, was reviewed at 150 dpi against the exact source. It contains the CFG, seven simple paths of length zero, the Marked Paths label, and the nine-step prime-path algorithm. The algorithm text overflowed its frame, and the title/table headings were too large. Revision-guarded Slides API updates reduced the title 80→72 pt, the algorithm heading/selected text 22→20/18 pt, and the table headings 28→26 pt. Fresh readback confirms the exact content and bold headings; the new 91-page export shows the text inside its frames. The title’s slight contact with the Marked Paths border is present in the source and preserved. The export at revision `v6oi_nt9VC8b8w` is 91 pages, 1,170,339 bytes, SHA256 `3e973545c77182c1ac89b6bbe7b6a75aeeff61a994ca5735bd1548f53504971c`. See the [Round 86 review record](final-batches/batch-03-round86-gbc-page38-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 85 — Graph-Based Coverage page 37 prime-path algorithm review

WIP position 66 (`p66`), Coverage PDF page 37, was reviewed at 150 dpi against the exact source. It contains the seven-node CFG and a nine-step prime-path algorithm. The source title and several algorithm lines were too wide for their frames; revision-guarded Slides API updates reduced the title from 80 to 72 pt and the algorithm heading/selected text from 22 to 20 or 18 pt. Fresh API readback confirms all steps and preserves bold `while` and `return` emphasis. A new 91-page export confirms that every line now fits in its source frame. The export at revision `a5PdLyqvGUGQFw` is 91 pages, 1,170,264 bytes, SHA256 `da4be24fe9a8984558ff026f0b43986fb24796529a1341946531ed86513d24f9`. See the [Round 85 review record](final-batches/batch-03-round85-gbc-page37-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 84 — Graph-Based Coverage page 36 prime-path coverage question review

WIP position 65 (`p65`), Coverage PDF page 36, was reviewed at 150 dpi against the exact source. It contains the prime-path coverage definition, CFG, loop-boundary assumption, and question callout. The definition lines clip at the right edge and the rotated question callout clips at the lower/right edges in the source; the WIP preserves the same bounds and overlap. Fresh Slides API readback and the current-revision 91-page export confirm the same content and geometry. The export at revision `HzW50mdS_c7PYQ` is 91 pages, 1,170,170 bytes, SHA256 `04cf18b912a776e5603e4d223df4ada9c833539146c41f8b7f50ebcbfb19b350`. See the [Round 84 review record](final-batches/batch-03-round84-gbc-page36-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 83 — Graph-Based Coverage page 35 prime-path coverage review

WIP position 64 (`p64`), Coverage PDF page 35, was reviewed at 150 dpi against the exact source. It contains the prime-path coverage definition, intuition, and CFG. The title and five text objects were wider than their source counterparts; a revision-guarded Slides API update fitted the title from 80 to 72 pt and the explanation text from 36 to 32 pt. Fresh API readback and a new 91-page PDF export confirm the fitted text and unchanged CFG. The export at revision `HzW50mdS_c7PYQ` is 91 pages, 1,170,170 bytes, SHA256 `04cf18b912a776e5603e4d223df4ada9c833539146c41f8b7f50ebcbfb19b350`. See the [Round 83 review record](final-batches/batch-03-round83-gbc-page35-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 82 — Graph-Based Coverage page 34 simple-versus-prime-paths review

WIP position 63 (`p63`), Coverage PDF page 34, was reviewed at 150 dpi against the exact source. It contains the simple-versus-prime-path question, CFG, simple-path examples, and a tilted callout. The source title and text ran slightly wider than the source; a revision-guarded Slides API update fit the title from 78.4 to 72 pt and twelve text objects from 35 to 33 pt. Fresh API readback and a new 91-page PDF export confirm the content and positions. Source-native clipping on the tilted question callout is preserved. The export at revision `tEhaMrSjufdNDw` is 91 pages, 1,170,173 bytes, SHA256 `2fceb2c64bc45560b66d3cb4b4fc31e439c7d87812fbb7da68cf123061672a01`. See the [Round 82 review record](final-batches/batch-03-round82-gbc-page34-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 81 — Graph-Based Coverage page 33 prime-paths review

WIP position 62 (`p62`), Coverage PDF page 33, was reviewed at 150 dpi. It contains a prime-path definition, intuition, three examples, two non-examples, a simple-path CFG, and a tilted “Observe” callout. The title was slightly wider than the source; a revision-guarded Slides API repair reduced it to 76 pt. The source callout is clipped at the right canvas edge, so its geometry remains. Fresh API readback and full-deck export confirm all content. The export at revision `FQhK9ZZq6ZSMCA` is 91 pages, 1,170,162 bytes, SHA256 `b230250d10afbfd6c594e0e20878d256b22d208ff9373204edfa222fee9ed63f`. See the [Round 81 review record](final-batches/batch-03-round81-gbc-page33-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 80 — Graph-Based Coverage page 32 simple-paths review

WIP position 61 (`p61`), Coverage PDF page 32, was reviewed at 150 dpi. It shows the simple-path CFG and defines simple paths and their properties. The WIP title and body copy ran slightly wider than the source. Revision-guarded Slides API updates fitted the title to 76 pt and seven explanatory text objects to 34 pt. Fresh API readback and full-deck export confirm all lines fit and the control-flow graph remains legible. The export at revision `_FkAqmiy8fYbSg` is 91 pages, 1,170,165 bytes, SHA256 `7e9015605acb7c77ed37c3dfe054f115215507e699b4a73833b2e8d59a06cce4`. See the [Round 80 review record](final-batches/batch-03-round80-gbc-page32-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 79 — Graph-Based Coverage page 31 Coverage Criteria 2.0 hierarchy review

WIP position 60 (`p60`), Coverage PDF page 31, was reviewed at 150 dpi. It shows the expanded Coverage Criteria 2.0 hierarchy: Complete Path branches to Edge-Pair/Edge/Node and Prime Path, with Prime Path branching to Complete Round Trip and Simple Round Trip. The starting WIP had text styles wider than their source boxes. Revision-guarded Slides API updates fitted the title to 76 pt, hierarchy labels to 26–27 pt, and subset symbols to 45 pt. Fresh API readback and full-deck export confirm all labels fit. The export at revision `H03pqlQnutZMjQ` is 91 pages, 1,170,167 bytes, SHA256 `22970f42323b434ad71f9181beb2349a5cac175b35d64ca122f26501d2cbb3e7`. See the [Round 79 review record](final-batches/batch-03-round79-gbc-page31-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 78 — Graph-Based Coverage page 30 hierarchy, callout, and limitation review

WIP position 59 (`p59`), Coverage PDF page 30, was reviewed at 150 dpi. It repeats the Complete Path → Edge-Pair → Edge → Node hierarchy, adds the limitation that full path coverage is impossible for programs with loops, and overlays the source-native tilted “Key assumption” callout. The callout overlaps the diagram and first definition in the source; that placement was preserved. A revision-guarded Slides API repair fitted the title to 76 pt, nine explanatory text lines to 31 pt, four hierarchy labels to 26–27 pt, subset symbols to 45 pt, and callout text to 33 pt. Fresh API readback and the full-deck export confirm the text and geometry. The export at revision `T9kFs0oioX4lWQ` is 91 pages, 1,170,168 bytes, SHA256 `a00834921f32a8103790c01750411040b2c9f72c092cf6d0e34cc45507a996b6`. See the [Round 78 review record](final-batches/batch-03-round78-gbc-page30-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 77 — Graph-Based Coverage page 29 hierarchy and definition review

WIP position 58 (`p58`), Coverage PDF page 29, was reviewed at 150 dpi. It shows the Complete Path → Edge-Pair → Edge → Node hierarchy with four definitions. The WIP export had oversized body copy that clipped at the right edge and box labels that overflowed. A revision-guarded Slides API repair fitted the title to 76 pt, seven explanatory text lines to 31 pt, box labels to 26–27 pt, and subset symbols to 45 pt. Fresh API readback and the full-deck render confirm all definitions fit and labels remain inside their boxes. The export at revision `Uhj2zIExIE-6ag` is 91 pages, 1,170,162 bytes, SHA256 `79397ba9f1ed6a357c49fb3d79ceb4cc8c47583fd547d2f6a0ab944322bdb8cd`. See the [Round 77 review record](final-batches/batch-03-round77-gbc-page29-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 76 — Graph-Based Coverage page 28 additional coverage diagram review

WIP position 57 (`p57`), Coverage PDF page 28, was individually reviewed at 150 dpi. The source reveals the Additional Coverages title and a diagram of Node Coverage ⊆ Edge Coverage ⊆ Edge-Pair Coverage ⊆ ? with the footnote marker. A revision-guarded Slides API repair set the title to 72 pt to match the source underline span. Fresh API readback confirms the labels and symbols. The full-deck Google PDF export at revision `UcptKUMmbrknQw` is 91 pages, 1,170,153 bytes, SHA256 `8a19bfade749d6954da177dd3df9955ac357afc462fb6cca05a205ae125786db`. See the [Round 76 review record](final-batches/batch-03-round76-gbc-page28-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 75 — Graph-Based Coverage page 27 expanded EPC list and individual review

WIP position 56 (`p56`), Coverage PDF page 27, was individually reviewed at 150 dpi. It shows the full CFG, edge coverage pairs and tests, then expanded EPC triples and tests. A revision-guarded API repair set the title to 72 pt and reduced several section labels/headings to 28.5–31 pt to match source widths and preserve gaps before adjacent lists. Fresh API readback confirms all content and styles. The fresh full-deck API export at revision `n5xEcxiWKJuNFw` is 91 pages, 1,170,155 bytes, SHA256 `65404e0dbec5539c90a3c9dd395b39fb84deb53995e6aaad53ae300004cbad8c`. See the [Round 75 review record](final-batches/batch-03-round75-gbc-page27-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 74 — Graph-Based Coverage page 26 expanded edge-pair list and individual review

WIP position 55 (`p55`), Coverage PDF page 26, was individually reviewed at 150 dpi. It shows the CFG, required edges, Test Paths, and the expanded EPC required triples. A revision-guarded Slides API repair set the title to 72 pt, Edge coverage to 33 pt, and the Need to Cover labels and EPC heading to 31.5 pt. Fresh API readback confirms the content and styles; the labels now retain source-like separation from adjacent lists. The full-deck Google export at revision `o_mAw_gbi4wncg` is 91 pages, 1,170,109 bytes, SHA256 `53eaabdd0e4b454fac7e91fd447f21738402e4ffffc9c416585240882099679d`. See the [Round 74 review record](final-batches/batch-03-round74-gbc-page26-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 73 — Graph-Based Coverage page 25 edge list and individual review

WIP position 54 (`p54`), Coverage PDF page 25, was individually reviewed at 150 dpi. It reveals the full CFG, required edges over two lines, two Test Paths, and Edge-Pair coverage section. A revision-guarded API repair set the title to 72 pt, Edge coverage to 33 pt, Need to Cover labels to 31 pt, and Test Paths/Edge-Pair text to 34 pt. Fresh API readback confirms the reveal order and styles; the repaired labels have source-like gaps before adjacent lists. The fresh full-deck API export at revision `zQmYJLoycivEbA` is 91 pages, 1,170,084 bytes, SHA256 `4234bd78f3fe624ee692c73898200902b5c6f79c04b35245f3849082d42c097a`. See the [Round 73 review record](final-batches/batch-03-round73-gbc-page25-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 72 — Graph-Based Coverage page 24 expanded edge list and individual review

WIP position 53 (`p53`), Coverage PDF page 24, was individually reviewed at 150 dpi. It reveals the full CFG, both Edge-Pair paths, required edges over two lines, and the next Test Paths heading. A revision-guarded API repair set the title to 72 pt, five main coverage objects and the new Test Paths line to 34 pt, and the Need to Cover label to 31 pt, restoring source-like spacing before the edge list. Fresh API readback confirms text and styles. The fresh full-deck API export at revision `J4EMCe518XXWQw` is 91 pages, 1,170,067 bytes, SHA256 `67605c4bc1b07754d5c8224114785340f13c712546c1017dcd57eba59e80bfab`. See the [Round 72 review record](final-batches/batch-03-round72-gbc-page24-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 71 — Graph-Based Coverage page 23 edge-pair reveal and individual review

WIP position 52 (`p52`), Coverage PDF page 23, was individually reviewed at 150 dpi. It reveals the full CFG, both Edge-Pair paths, and a two-line required-edge list followed by the Test Paths heading. A revision-guarded API repair set the title to 72 pt, six main coverage lines to 34 pt, and the Need to Cover label to 31 pt so it clears the edge list. Fresh API readback confirms the content and styles. The fresh full-deck API export at revision `RzqJ8vinlEQAXg` is 91 pages, 1,170,034 bytes, SHA256 `5d8fa68e30c0b096307781a78fe393cc1c604bf2a5ddfe4b2b85d23736ac241f`. See the [Round 71 review record](final-batches/batch-03-round71-gbc-page23-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 70 — Graph-Based Coverage page 22 Edge-Pair coverage reveal and individual review

WIP position 51 (`p51`), Coverage PDF page 22, was individually reviewed at 150 dpi. The slide reveals the full CFG, node coverage, two test paths, edge coverage, and Edge-Pair coverage with Left Half and Right Half arrows. A revision-guarded API repair reduced the title to 72 pt and eight editable coverage lines from 34.59 to 31 pt, matching source widths and removing the EPC-heading/arrow collision. Fresh API readback confirms the text and styles. The fresh full-deck API export at revision `JjvKN_yV_9u-Ww` is 91 pages, 1,170,012 bytes, SHA256 `62fcd6d0f3dba5ba0f9939c25876306c98ac0713c3914e1aaf00cfa8689b088e`. See the [Round 70 review record](final-batches/batch-03-round70-gbc-page22-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 69 — Graph-Based Coverage page 21 Edge-coverage reveal and individual review

WIP position 50 (`p50`), Coverage PDF page 21, was individually reviewed at 150 dpi. The source reveals the full CFG, two Edge-Pair test paths, and the headings for Edge coverage and Need to Cover. The WIP preserves that build state and order; its title was reduced to 72 pt to match the source underline span. Fresh API readback confirms all text and styles. The fresh full-deck API export at revision `wV9Lx8DB1HX2_A` is 91 pages, 1,170,014 bytes, SHA256 `e94c04eee76dc99c7db385be3aab292fdf74f5f1879dba6f9f9ae3f0f8bc2ac1`. See the [Round 69 review record](final-batches/batch-03-round69-gbc-page21-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 68 — Graph-Based Coverage page 20 path reveal and individual review

WIP position 49 (`p49`), Coverage PDF page 20, was reviewed individually at 150 dpi. It reveals two complete Edge-Pair paths over the same CFG as the source. The title was fitted to 72 pt to match the source underline span, and the long Test Paths line from 36 to 34 pt so it stays on one line with a similar right margin. Fresh API readback confirms both path sequences and style changes. The fresh full-deck API export at revision `jASEyoy0ErKkWg` is 91 pages, 1,170,019 bytes, SHA256 `c381ee4cdcae3e404f08f820c70850725d023aae741e6d07af0e1b45516d825a`. See the [Round 68 review record](final-batches/batch-03-round68-gbc-page20-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 67 — Graph-Based Coverage page 19 partial-build review and title fit

WIP position 48 (`p48`), Coverage PDF page 19, was reviewed individually at 150 dpi. The source has the Edge-Pair Coverage title, complete CFG, and only three headings; no test paths have been revealed yet. A revision-guarded API repair set the title to 72 pt, matching the source title/underline span. Fresh API readback and a new full-deck Google PDF confirm the partial build state and layout. Export revision `6rvI7cLbxGQUBA`: 91 pages, 1,169,975 bytes, SHA256 `c91f5b945420c184bde3bb9ada547218a648d1f40e514cc29747b001b1cd29ec`. See the [Round 67 review record](final-batches/batch-03-round67-gbc-page19-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).



### Round 66 — Graph-Based Coverage page 18 partial build-state review

WIP position 47 (`p47`), Coverage PDF page 18, was individually reviewed at 150 dpi against the exact source. Fresh Slides API readback confirms 41 elements: Edge-Pair Coverage title, CFG labels, and only the three currently revealed headings (“Node coverage,” “Need to cover,” and “Test Paths”). The source page is a partial build state with no path details revealed yet; the WIP preserves it in the correct order. The fresh full-deck API export remains revision `Wbzx5JwdKs1bfw`, 91 pages, 1,169,983 bytes, SHA256 `4e4e21b5f8635ccba21818da800f5f9b5eed7a85ed0277f4887c5ea7184a3248`. No repair was needed. See the [Round 66 review record](final-batches/batch-03-round66-gbc-page18-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 65 — Graph-Based Coverage page 17 definition fit repair and individual review

WIP position 46 (`p46`), Coverage PDF page 17, had its long Edge-Pair Coverage definition clipped at the edge. A revision-guarded Slides API update reduced eight editable definition/example/path/summary text objects from 34.59 to 31 pt. Fresh readback confirms the definition and all six paths remain intact; the intentional tilted Key assumption callout overlap is source-matched. The fresh full-deck API export at revision `Wbzx5JwdKs1bfw` is 91 pages, 1,169,983 bytes, SHA256 `4e4e21b5f8635ccba21818da800f5f9b5eed7a85ed0277f4887c5ea7184a3248`. The 150 dpi comparison confirms the full definition and path list are legible and in source order. See the [Round 65 review record](final-batches/batch-03-round65-gbc-page17-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 64 — Graph-Based Coverage page 16 definition fit repair and individual review

WIP position 45 (`p45`), Coverage PDF page 16, had the long Edge-Pair Coverage definition clipped at the right edge. A revision-guarded Slides API update reduced eight editable definition/example/path/summary text objects from 34.59 to 31 pt. Fresh readback confirms the body styles and full content. The new full-deck API export at revision `MAUQ44WJHz96xQ` is 91 pages, 1,169,965 bytes, SHA256 `9f287aa58e72346a34d10fe5826880ee4a15909f31970dffbc9767af6d8d989d`. The 150 dpi comparison confirms the full definition, six paths, CFG, and footnote remain legible and in source order. See the [Round 64 review record](final-batches/batch-03-round64-gbc-page16-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 63 — Graph-Based Coverage page 15 test-case fit repair and individual review

WIP position 44 (`p44`), Coverage PDF page 15, had test-case lines wrapping and crowding the adjacent code listing. A revision-guarded Slides API update reduced only those two editable lines from 36 to 28 pt. Fresh API readback confirms the complete calls `compute(1, -1)` and `compute(-1, 1)`. The fresh full-deck API export at revision `adxxEG9TceLKcg` is 91 pages, 1,169,947 bytes, SHA256 `dd6532bd4329093ed93dd9dec653308b61c5d7e07d5749e29de9d9f3259fa22a`. The 150 dpi comparison confirms the examples now fit in the left column, while coverage boxes, subset symbols, title and full code listing remain in source order. See the [Round 63 review record](final-batches/batch-03-round63-gbc-page15-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 62 — Graph-Based Coverage page 14 test-case fit repair and individual review

WIP position 43 (`p43`), Coverage PDF page 14, had the two test-case lines wrapping and crowding the adjacent code listing. A revision-guarded Slides API update reduced only those two editable lines from 36 to 28 pt. Fresh API readback confirms the complete calls `compute(1, -1)` and `compute(-1, 1)`. The fresh full-deck API export at revision `oZ6SmvM9RgmlsA` is 91 pages, 1,169,946 bytes, SHA256 `81b079b60ca9471416021ac62dde6cf483be8d4a9dfa14cae6c2184738fd0774`. At 150 dpi, both examples now fit in the left column; title, coverage relation, and complete code listing remain in source order and legible. See the [Round 62 review record](final-batches/batch-03-round62-gbc-page14-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 61 — Graph-Based Coverage page 13 text-fit repair and individual review

WIP position 42 (`p42`), Coverage PDF page 13, had oversized Criteria subsumption, Q/A, and closing-summary text crowded around separately positioned subscript objects. A revision-guarded Slides API update reduced only the ten 35.7 pt body objects to 31 pt; the 80 pt title, CFG, subscript objects, and footnote were left intact. Fresh API readback confirms the body sizes and all 51 elements. The new full-deck API export at revision `4CoyFg1IqTS8Dw` is 91 pages, 1,169,945 bytes, SHA256 `56ae17ab354aeb31a601d4c49d5bff00b7a90c75317fc2d1569aa9fa28a29855`. At 150 dpi, text no longer collides, and the complete statement, examples, question and answer remain legible and in source order. See the [Round 61 review record](final-batches/batch-03-round61-gbc-page13-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 60 — Graph-Based Coverage page 12 question-box repair and individual review

WIP position 41 (`p41`), Coverage PDF page 12, had the lower-right question text spilling past its frame; the title also clipped at the right edge. Revision-guarded Slides API updates reduced the title to 60 pt and the four question lines from 30 to 25 pt. Fresh readback confirms all text, including the complete question, remains editable. The source-native tilted Key assumption callout overlap across the graph is preserved. The fresh full-deck API export at revision `W-8v0TMVHiGBpw` is 91 pages, 1,169,929 bytes, SHA256 `67869e00261411e4cd5bdbb3cacfce4fa9ef9b9ad38a6b1282881c8ca58d8bfe`. At 150 dpi, the title and question fit; the callout, Edge Coverage definition, numbered example, and question match source order. See the [Round 60 review record](final-batches/batch-03-round60-gbc-page12-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 59 — Graph-Based Coverage page 11 title repair and individual review

WIP position 40 (`p40`), Coverage PDF page 11, had the “Graph-Based Coverage Criteria” title clipped at the right edge. A revision-guarded Slides API update reduced it to 60 pt; fresh API readback confirms the title and the 51 page elements. The new full-deck API export at revision `6VciHrGgcyV0bQ` is 91 pages, 1,169,933 bytes, SHA256 `ce5cf1f2ae0310349c398bc5590452e8419b32d59ce6f482d2fe15a202898922`. The 150 dpi comparison confirms the title fits and the CFG, Edge Coverage definition, examples and ordering match the exact source. See the [Round 59 review record](final-batches/batch-03-round59-gbc-page11-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 58 — Graph-Based Coverage page 10 callout repair and individual review

WIP position 39 (`p39`), Coverage PDF page 10, had its tilted Key assumption callout text spilling past the blue frame; the title also clipped at the right edge. Revision-guarded Slides API updates reduced the title to 60 pt and callout text to 33 pt. Fresh readback confirms the full sentence and preserves bold on “Key assumption.” The source intentionally places the tilted callout across the CFG, and that overlap remains unchanged. The fresh full-deck API export at revision `pC1MUU1wM0ex5w` is 91 pages, 1,169,934 bytes, SHA256 `1b502ba78c40cb89dc388d3900451c34647fd6bbb58fb3049fae32c634e2a948`. The 150 dpi comparison confirms the title fits and callout text stays inside its border; graph, definition, and example hierarchy remain in source order. See the [Round 58 review record](final-batches/batch-03-round58-gbc-page10-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 57 — Graph-Based Coverage page 9 title repair and individual review

WIP position 38 (`p38`), Coverage PDF page 9, had its “Graph-Based Coverage Criteria” title clipped at the right edge. A revision-guarded Slides API update reduced the title from 67.19 to 60 pt. Fresh native readback confirms the title and retains editable CFG labels, definition, and example requirements. The new full-deck API export at revision `1IMsqqKQhrnW2w` is 91 pages, 1,169,929 bytes, SHA256 `af8beed17236a9cf59aa9c1e5226ec0887720f4fb5bb375dd7cf446b3b83f5b1`. The 150 dpi comparison confirms the title now fits; the CFG nodes, arrows, labels, definition and example order remain legible and consistent with the exact source. See the [Round 57 review record](final-batches/batch-03-round57-gbc-page09-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 56 — Graph-Based Coverage page 8 repair and individual review

WIP position 37 (`p37`), Coverage PDF page 8, had an oversized test-runner image and title/path text crowded at the slide edge. Revision-guarded Slides API updates replaced the image with a crop matching the screenshot visible in the exact source, set the title to 60 pt and definition lines to 33 pt, and reduced the longest Test Paths entry to 18 pt. Fresh API readback confirms those styles and the image object. The new full-deck API export at revision `xJY_1hC-2wov8A` is 91 pages, 1,169,933 bytes, SHA256 `86066d2c0a0ae3b9fe5967fd783c76afa09b4d43d49db48534c0da20d83dba80`. The 150 dpi comparison confirms the title and path fit, the screenshot matches the visible source crop, and the diagram, text, color, arrows, test cases, and checklist remain legible without new clipping or overlap. See the [Round 56 review record](final-batches/batch-03-round56-gbc-page08-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 55 — Graph-Based Coverage page 7 text repair and individual review

WIP position 36 (`p36`), Coverage PDF page 7, had the final “test case” words reaching the right slide edge and clipping. A revision-guarded Slides API update reduced only the four editable Big Idea line objects from 36 to 33 pt. Fresh API readback at revision `-1CXQa-1aGvN2A` confirms 33 pt and preserves bold on “Big Idea,” “syntactic,” and “semantics.” The fresh full 91-page API export is 1,181,456 bytes, SHA256 `0d8f6e76d5672bfe0095df028ddb31f4c6d78fceffb14316036d0ac96c9c4db5`. At 150 dpi, the complete sentence fits inside its box and matches the exact source line breaks with no clipping or overlap. See the [Round 55 review record](final-batches/batch-03-round55-gbc-page07-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 54 — Graph-Based Coverage page 6 image repair and individual review

WIP position 35 (`p35`), Coverage PDF page 6, had an oversized Java test-runner screenshot extending off the right side. I replaced that object through Slides API with an exact crop of the screenshot visible in the authoritative source PDF and placed it at the source frame; the hand graphic and all other objects remain. Fresh readback confirms the replacement image object at 154.56 × 113.28 pt, translated to 515.04 × 433.44 pt. A fresh 91-page API export at revision `wy3GJSdPPE2unA` (1,181,460 bytes; SHA256 `3c696e7ab9be2a6ea683aa24e7dbbac958c808dd840d818a1f1829351732b21d`) was rendered at 150 dpi. The screenshot crop now matches its source bounds, and the heading, definition, icons, arrows, checklist, and thumbs-up fit without clipping or overlap. See the [Round 54 review record](final-batches/batch-03-round54-gbc-page06-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 53 — Graph-Based Coverage page 5 repair and individual review

WIP position 34 (`p34`), Coverage PDF page 5, showed a bright-green CFG node where the source uses pale green. A revision-guarded Slides API update changed only `p34_i485` to RGB(156,211,156). Fresh API readback at revision `zJwg2qZUsIbE_A` confirms the exact fill. The fresh full API export is 91 pages, 1,192,604 bytes, SHA256 `9c0195125cce1180dc864890ff29b6dff26e845f6a00f2ca78878275530b9b97`. The 150 dpi source comparison confirms the Game Plan heading, Last Time/Today bullets and emphasis, code ordering, CFG paths/labels, and adjacent path diagram remain visible and legible with no clipping or unintended overlap. Small font metric differences remain. See the [Round 53 review record](final-batches/batch-03-round53-gbc-page05-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 52 — Graph-Based Coverage page 4 individual review

WIP position 33 (`p33`), Coverage PDF page 4, was reviewed at 150 dpi against the exact source in the full API export at revision `sG1H5K5YFJdQYQ` (91 pages, 1,192,598 bytes; SHA256 `83b48731187697ea59aff829d27f76c711c03c78e32311fc353f343b62b3fcc2`). Slides API readback confirms the editable “Recap: Reachability” title, complete 19-line `bar` code example, and CFG labels. The heading, all code/comments and line numbers, and graph topology match; all content fits and is legible with no unintended overlap. The title renders slightly larger and code glyph widths narrower than source; documented as minor font metrics. See the [Round 52 review record](final-batches/batch-03-round52-gbc-page04-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 51 — Graph-Based Coverage page 3 individual review

WIP position 32 (`p32`), Coverage PDF page 3, was inspected at 150 dpi against the exact Fall source in the current full 91-page Slides API export at revision `sG1H5K5YFJdQYQ` (1,192,598 bytes; SHA256 `83b48731187697ea59aff829d27f76c711c03c78e32311fc353f343b62b3fcc2`). The Last Time recap, bullet emphasis/colors, complete 17-line Bubble Sort example and numbering, and dashed frame match. Slides API readback confirms the content; all text/code fits and remains legible without clipping or unintended overlap. Minor font metrics do not affect legibility. See the [Round 51 review record](final-batches/batch-03-round51-gbc-page03-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 50 — Graph-Based Coverage page 2 repair and individual review

WIP position 31 (`p31`), Coverage PDF page 2, was inspected against its exact Fall source. The CFG node at `p31_i86` was bright green while the source is pale green. A revision-guarded Slides API update changed only its fill to RGB(156,211,156). Fresh API readback at revision `sG1H5K5YFJdQYQ` confirms the exact fill. The fresh full-deck API export is 91 pages, 1,192,598 bytes, SHA256 `83b48731187697ea59aff829d27f76c711c03c78e32311fc353f343b62b3fcc2`. At 150 dpi, the title, bullet hierarchy, complete ten-line code, CFG labels and paths, and adjacent path graphic are visible and legible; no clipping or unintended overlap. The source and WIP green-node pixel at (2022,1282) is RGB(156,211,156). Minor font sizing/position differences are documented. See the [Round 50 review record](final-batches/batch-03-round50-gbc-page02-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 49 — Graph-Based Coverage page 1 individual review

WIP position 30 (`p30`), Coverage PDF page 1, was inspected at 120 dpi against the exact source. The bird photo, translucent panels, title wording and line breaks match; all content is visible and legible without clipping. Slides API readback confirms the page elements. See the [Round 49 review record](final-batches/batch-03-round49-gbc-page01-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 48 — Graph-Based Coverage divider individual review

WIP position 29 (`p29`) is the Graph-Based Coverage divider; the source map identifies no PDF page for this native divider. It was inspected at 150 dpi in the fresh full 91-page API export at revision `xHXx-m4h2WH7sw` (1,192,592 bytes; SHA256 `91a5964a6b39315ec5e92eff284e542a43de79b1b83f8cf05d097a1888bca701`). Slides API readback confirms exact editable Arial text for the filename “06-408st-structural-coverage.pdf” and topic “Graph-Based Coverage Criteria.” The pale-yellow background and centered two-line layout follow the opening CFG divider; no clipping or visual issue found. See the [Round 48 review record](final-batches/batch-03-round48-gbc-divider-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 47 — CFG page 27 WIP color repair and individual review

WIP position 28 (`p28`), CFG PDF page 27, showed the same bright green CFG highlight mismatch previously found on the preceding recap page. The revision-guarded Slides API update changed only `p28_i2576` to the source-exact RGB(156,211,156). Fresh API readback at revision `xHXx-m4h2WH7sw` confirms the fill, and pixel samples in the fresh 150 dpi WIP render match the source. The recap text, full code sample, CFG, and path graphic are fully visible and legible; minor glyph-position/width differences are documented. The current API export has 91 pages (1,192,592 bytes; SHA256 `91a5964a6b39315ec5e92eff284e542a43de79b1b83f8cf05d097a1888bca701`). See the [Round 47 review record](final-batches/batch-03-round47-cfg-page27-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 46 — CFG page 26 WIP color repair and individual review

WIP position 27 (`p27`), CFG PDF page 26, showed a bright green CFG node where the selected Fall source uses pale green. The revision-guarded Slides API update changed only `p27_i2320` to the source-exact RGB(156,211,156). Fresh API readback at revision `60xTafMCnlv3dQ` confirms the fill, and pixel samples in the fresh 150 dpi WIP render match the source color. The title, recap hierarchy, code, CFG, and path graphic remain fully visible with no clipping; minor glyph-width and vertical-position differences are documented. The current API export has 91 pages (1,192,587 bytes; SHA256 `eac63de7f2c96b37e87d977a47f1db3dd0cdc105a059301699de223d93358c83`). See the [Round 46 review record](final-batches/batch-03-round46-cfg-page26-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 45 — CFG page 25 WIP individual review

WIP position 26 (`p26`), CFG PDF page 25, was inspected at 150 dpi against the exact selected Fall source. The fresh full-deck API export at revision `7z2FXe-OrtJUKQ` contains 91 pages (1,192,582 bytes; SHA256 `6199074df2fdb1e953e0cdf511633eff08210735036e4a9befa6fb7895228ab9`). Title, pros/cons bullets, emphasis, complete 13-line source code, and CFG diagram match in source order; API readback confirms exact text. All text is legible and fits without clipping or unintended overlap. Code glyph sizing and width are slightly smaller/narrower in the WIP, a minor documented font-metric difference. See the [Round 45 review record](final-batches/batch-03-round45-cfg-page25-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 44 — CFG page 24 WIP individual review

WIP position 25 (`p25`), CFG PDF page 24, was inspected at 150 dpi against the exact selected Fall source. The fresh full-deck API export at revision `7z2FXe-OrtJUKQ` contains 91 pages (1,192,582 bytes; SHA256 `6199074df2fdb1e953e0cdf511633eff08210735036e4a9befa6fb7895228ab9`). Title, pros/cons bullets, emphasis, both question lines, and CFG diagram match the source. The tilted question callout overlaps the same bullets and reaches the same near-edge position in source and WIP; no new clipping or overlap was introduced. See the [Round 44 review record](final-batches/batch-03-round44-cfg-page24-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 43 — CFG page 23 WIP repair and individual review

WIP position 24 (`p24`), CFG PDF page 23, had a final narrative bullet clipped at the right edge. A revision-guarded Slides API update reduced only `p24_i2135` from 36 pt to the 33 pt size already validated in the local page-23 pilot. Bold emphasis on “Reaching” and “fault” remains intact. Fresh API readback at revision `7z2FXe-OrtJUKQ` confirms the exact sentence and 33 pt on every run. The complete current 91-page API export (1,192,582 bytes; SHA256 `6199074df2fdb1e953e0cdf511633eff08210735036e4a9befa6fb7895228ab9`) was rendered at 150 dpi and compared with exact Fall CFG PDF page 23. The full “error state” line and 14-line code sample now fit and remain legible. See the [Round 43 review record](final-batches/batch-03-round43-cfg-page23-wip-review.csv), [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [local fit pilot](repair_batch03_cfg_page23_text_fit.py).

### Round 42 — CFG page 22 WIP individual review

WIP position 23 (`p23`), CFG PDF page 22, was inspected at 150 dpi against the exact selected Fall source. The fresh full-deck API export at revision `zXtYOde58scfAA` contains 91 pages (1,192,573 bytes; SHA256 `7d18722b89ad8eb5ff3ece95b766d002b6c32bf46e21e4231d1c5db36cf6babb`). The title, pros/cons bullets, 8-line source code, emphasis, and two question lines match the rendered source. The large tilted question callout covers the same bullets and reaches the same near-edge position in both source and WIP; no extra clipping or content loss was introduced by conversion. See the [Round 42 review record](final-batches/batch-03-round42-cfg-page22-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 41 — CFG page 21 WIP individual review

WIP position 22 (`p22`), CFG PDF page 21, was inspected at 150 dpi against the exact selected Fall source. The fresh full-deck API export at revision `zXtYOde58scfAA` contains 91 pages (1,192,573 bytes; SHA256 `7d18722b89ad8eb5ff3ece95b766d002b6c32bf46e21e4231d1c5db36cf6babb`). Title, two-level bullet hierarchy, blue and bold emphasis, and both test-path diagrams match the source in order and position; the editable API readback confirms the exact text and styling. No clipping or unintended overlap was found. See the [Round 41 review record](final-batches/batch-03-round41-cfg-page21-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 40 — CFG page 20 WIP repair and individual review

At WIP position 21 (`p21`), CFG PDF page 20 was individually checked at 150 dpi against the exact selected Fall source. A revision-guarded Slides API update corrected the editable sentence from `so"ware` to `software`; PDF text extraction mis-maps the visible source glyph, while the rendered source clearly reads “software.” API readback at revision `zXtYOde58scfAA` confirms the corrected sentence and preserved bold on “deterministic.” The previous font-fit and tilted Key Idea callout repairs were retained. The callout obscures parts of the source code, CFG, and an example in both the source and WIP; this source-native overlap is documented and introduces no additional hiding or clipping. The fresh API export is a complete 91-page PDF (1,192,573 bytes; SHA256 `7d18722b89ad8eb5ff3ece95b766d002b6c32bf46e21e4231d1c5db36cf6babb`). See the [Round 40 review record](final-batches/batch-03-round40-cfg-page20-wip-review.csv) and [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv).

### Round 39 — CFG page 19 WIP repair and individual review

At WIP position 20 (`p20`), CFG PDF page 19 contained a text-conversion typo and two example paths that ran beyond the slide edge. A revision-guarded Slides API update corrected `so\"ware` to `software` in the editable “If software…” sentence and set only the two editable test-case path boxes to 29 pt. Fresh API readback at revision `_wFf8NuKd5S5_g` confirms exact wording, preserved bold formatting on “deterministic,” and both full paths at 29 pt. The fresh Slides API PDF export was materialized through the documented receiver workflow and validated as a complete 91-page PDF (1,192,548 bytes; SHA256 `697af9e06d636051531e219cc867bdcaa619ae924c8608c9e9b70b9e0819ffa8`). The current page 20 render was inspected at 150 dpi against exact Fall CFG PDF page 19: title, bullet hierarchy, source code, CFG diagram, and both test paths match; all content fits with no clipping or unintended overlap. See the [Round 39 review record](final-batches/batch-03-round39-cfg-page19-wip-review.csv), [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [validated focused pilot v9](final-batches/batch-03-round01-cfg-page2-repair-review.csv).

### Round 38 — CFG page 18 WIP repair and individual review

At WIP position 19 (`p19`), CFG PDF page 18 had overflowing narrative text, cramped state-card text, and a dark graph highlight. A focused Slides API repair reduced the title to 56 pt and three editable narrative objects to 32 pt, widened 20 editable state-row text boxes to their tested card boundaries, and set editable graph highlight `p19_i1662` to RGB(156,211,156). API readback at revision `Bxot-qXDcv4KJg` confirms exact text, sizes, row geometry, and fill color. The fresh Slides API PDF export was materialized through the documented receiver workflow and validated as a complete 91-page PDF (1,192,553 bytes; SHA256 `b86decece6bf20a5ce3749da20e403a9ad8c431d74aa6c8caa1b989c4b5362e7`). The current page 19 render was inspected at 150 dpi against exact Fall CFG PDF page 18: narrative and all four state cards fit, the CFG highlight matches source color, and no clipping or unintended overlap remains. The retained editable `↦` characters have a minor documented font-metric rendering difference. This is one detailed review within the WIP, not batch acceptance. See the [Round 38 review record](final-batches/batch-03-round38-cfg-page18-wip-review.csv), [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [validated focused pilots](final-batches/batch-03-round01-cfg-page2-repair-review.csv).

### Round 37 — CFG page 17 WIP repair and individual review

At WIP position 18 (`p18`), CFG PDF page 17's three long editable definition lines were set to 28 pt using Slides API `updateTextStyle`, guarded by the pre-write revision. The API readback at revision `ucDKVwONguAzFA` confirms the exact text is intact, all three boxes are 28 pt, and blue/bold emphasis remains. A fresh Slides API PDF export was materialized through the documented receiver workflow and validated as a complete 91-page PDF (1,192,583 bytes; SHA256 `a699c65c320c05ab8b2e7627b2b6f4d3958ea1a50030b728eb2df6848c9e9f40`). The current page 18 render was inspected at 150 dpi against exact Fall CFG PDF page 17: title, graph, definitions, and both example paths match in order; all content fits with no clipping or unintended overlap. A focused lower-page crop confirms both examples are fully visible. This is one detailed PASS within the WIP, not batch acceptance. See the [Round 37 review record](final-batches/batch-03-round37-cfg-page17-wip-review.csv), [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [validated focused pilot v18](final-batches/batch-03-round01-cfg-page2-repair-review.csv).

### Round 36 — CFG page 16 WIP repair and individual review

At WIP position 17 (`p17`), CFG PDF page 16's three long editable definition/example lines were reduced from 36 pt to 30 pt using Slides API `updateTextStyle`, guarded by the pre-write revision. The API readback at revision `bgxWgSfGcjFrRg` confirms the exact text is intact, all three boxes are 30 pt, and blue/bold emphasis is preserved. A fresh Slides API PDF export was materialized through the documented receiver workflow and validated as a complete 91-page PDF (1,192,573 bytes; SHA256 `da6817b840a41ebb481a04759b7b8c20003ffe16d6b517f22aec47fac2fbd897`). The current page 17 render was inspected at 150 dpi against exact Fall CFG PDF page 16: title, graph, definitions, example order and hierarchy match; all text fits with no clipping or unintended overlap. This is one detailed PASS within the WIP, not batch acceptance. See the [Round 36 review record](final-batches/batch-03-round36-cfg-page16-wip-review.csv), [91-slide review tracker](final-batches/batch-03-round35-wip-static-baseline-review.csv), and [validated focused pilot v17](final-batches/batch-03-round01-cfg-page2-repair-review.csv).

### Round 34 — Batch 3 native Google Slides WIP created

The selected-Fall editable static candidate was imported through the Drive API into the shared CS 408 project root as [CS408 Batch 3 - WIP - Fall static baseline - builds pending](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit?usp=drivesdk). Slides API readback at revision `efpxYSb99maHRw` confirms 91 ordered slide IDs and nonempty text on all 91: CFG divider at p1; CFG source PDF pages 1–27 at p2–p28; Graph-Based Coverage divider at p29; and source pages 1–62 at p30–p91. Topic boundaries and the final page were read back explicitly. This establishes the static WIP baseline only; animation/build classification and expansion, import/repair residual integration, full visual review, and batch acceptance remain pending. See the [91-row Round 34 mapping](final-batches/batch-03-round34-wip-slide-map.csv).

### Round 33 — CFG page 18 mapsto glyph rendering and editable vector trial

The source code on exact Fall PDF page 18 contains 20 editable U+21A6 `↦` glyphs across four displayed execution states. Fresh Slides API reads of CFG repair pilot v28 confirmed those characters were still present in Arial, while its connected Google PDF rendered them as ordinary right arrows. The first v30 trial changed the code points to U+2192 `→`; it was rejected because that changes the symbol's meaning. Three font-only trials (Noto Sans Symbols 2, Source Code Pro, and Noto Sans Math) retained the exact code points in API readback but rendered square placeholders in the connected PDFs.

Pilot v35, [Batch 3 CFG repair pilot v35](https://docs.google.com/presentation/d/1LziEEDfriKhPGTnxkLXJhbqVDKWZTiwH11k3bptqVaM), copied the unchanged v28 source into Pilots. A revision-guarded API update set only the 20 source glyph runs to white and placed two native straight-line elements over each position: a vertical bar and a horizontal shaft with a filled arrowhead. Final readback at revision `9IPEA-CzyTP_pw` confirms all 20 U+21A6 characters remain in editable text, all 40 vector line elements are native/editable, and the 27-slide deck's other positions remain present. The fresh connected PDF is `out/.build/batch-03/round38-v35-p18-vector-overlays/presentation-refined.pdf` (655,528 bytes; SHA256 `b43cdc938d5e36805e9b52a5c33e307554b7eb4bd9747e5ccb839e8f2e3d3226`). At 120 dpi, the 20 visible symbols closely match the source mapsto shape with no clipping or overlap. The green region's light dotted boundary still renders as a dark dashed outline. This is a focused pilot result only; it is not integrated into an assembled Batch 3 candidate. Full trial IDs, revisions, hashes, and dispositions are in the [Round 33 review CSV](final-batches/batch-03-round33-cfg-page18-mapsto-glyph-review.csv).

### Round 443 — API split export and package validation

Drive `files.export` and inline fetch of the full 356-slide WIP returned 403; the API-only split route now exports all 356 slides in sixteen contiguous parts. Aggregate checks confirm 356 slides and 356 notes, exact source-ID order, passing ZIP CRC, and zero missing internal relationship targets. The 001–040 package was re-fetched through Drive API after its local copy was missing; the latest byte count/hash is documented in the [Round 443 CSV](final-batches/batch-02-round443-api-split-export-and-package-validation.csv). The 081–120 40-slide intermediate was 11,849,400 bytes and was split into two 20-slide copies. The canonical WIP remains unchanged; output 298’s exact combined source reference is still open.

### Round 442 — Batch 2 inline PPTX export recheck

The connected Google Drive raw export fetch was retried with download_raw_file and inline bytes enabled for the native 356-slide WIP. The files.export endpoint returned HTTP 403 before any local package bytes were received. The package validation gate remains open; see the [Round 442 evidence](final-batches/batch-02-round442-inline-export-recheck.csv).

### Round 32 — CFG page 2 editable label geometry pilot

A copy of CFG repair pilot v28, [pilot v29](https://docs.google.com/presentation/d/1TS8uc12lG1Zo4nZn2zG8Sm-VroFBrnvXO_pYMfWdOqA), was repaired through the connected Slides API. The original 106 pt labels were split into three editable white Arial labels: Black at 100 pt, Box at 96 pt, and SUT at 91 pt. Native readback confirms their positions; a connected API PDF paired with exact Fall page 2 at 120 dpi shows source/output right-edge differences of 0.80 pt, 0.045 pt, and 0.028 pt, respectively. No clipping was found. The source hollow-outline effect remains an approximation, and the focused pilot is not integrated into the assembled candidate. See the [CFG page 2 review record](final-batches/batch-03-round01-cfg-page2-repair-review.csv).

### Round 31 — Graph-Based Coverage pages 39–48 source-font title repair

At native revision xQWuTOYVy6QoZA, the connected Google Slides API export is out/.build/batch-03/round31-p39-48-source-font-trial/presentation.pdf (62 pages, 621,323 bytes, SHA256 926a3de3b4f091f8df3fd04f185e852acc2d6fc434d0b9bfbedfbfa5a2744fb4). Native readback confirms the Prime-Path Coverage titles on pages 39–48 use Source Sans Pro at 80 pt. Paired 100 dpi source/output page review found that the title/card overlap follows the Fall layout and the content/build order remains visible without clipping. Page 48 was also checked full-size. See the [updated GBC page-review CSV](final-batches/batch-03-round01-gbc-page-review.csv).

### Round 30 — Graph-Based Coverage page 38 source-font title repair

At native revision QFHgVMvjdVUKew, the connected Google Slides API export is out/.build/batch-03/round30-p38-source-font-trial/presentation.pdf (62 pages, 620,673 bytes, SHA256 f5e7a215b5b427e605d81f7b0611c0936dba4493cdc618dfadfd92aa44e1673c). The Prime-Path Coverage title on page 38 now uses Source Sans Pro at 80 pt. Its right edge is 863.153 pt versus 863.240 pt in the Fall PDF. A fresh 170 dpi comparison found no clipping; the source overlap with the Marked Paths card is preserved.

### Round 441 — Batch 2 package and output 298 source recheck

The direct native WIP export through the connected Drive API again returned HTTP 403, so no local PPTX package is available for ZIP, relationship, notes-part, editable-content, or order validation. Three fresh Drive searches for Triangle IDM Functionality, 04-408st-input-space-partitioning, and Triangle examples complete triangle table returned only repair/validation pilots, not the exact combined-layout source export. Batch 2 remains active and unaccepted with both gates open; see the [Round 441 evidence](final-batches/batch-02-round441-source-and-package-recheck.csv) and [acceptance checklist](final-batches/batch-02-acceptance.md).

### Round 29 — Graph-Based Coverage pages 28 and 35 source-font title repair — 2026-12-05 19:56 EST Indianapolis time

At native revision `tWWGUdieFxjmgA`, the connected Google Slides API export is `out/.build/batch-03/round29-p28-35-source-font-trial/presentation.pdf` (62 pages, 620,604 bytes, SHA256 `aa8d62ac345a21b0ce821054e0215d521175a21faea71d1a2d901855cad0dd60`). The titles “Additional Coverages” (page 28) and “Prime-Path Coverage” (page 35) now use their Fall source family, Source Sans Pro, at 80 pt; both had been reduced to compensate for wider Arial metrics. Native readback confirms family and size. Page 28’s rendered right edge is 865.272 pt versus 865.280 pt in the source; its slight overlap with the blue underline also matches the source. Page 35’s right edge is 863.153 pt versus 863.240 pt. A fresh 170 dpi comparison shows no clipping or unintended overlap. The complete 62-page export was rendered.

### Round 28 — Graph-Based Coverage pages 32–34 title font repair — 2026-12-05 19:53 EST Indianapolis time

At native revision `HwSO7iMgreV-YQ`, the connected Google Slides API export is `out/.build/batch-03/round28-p32-34-source-font-trial/presentation.pdf` (62 pages, 620,321 bytes, SHA256 `f613dfc91d60499da6204f5de37f03217b351fbd15c1062856d8c5f36e0b1d25`). The editable titles “Simple paths,” “Prime paths,” and “Simple versus Prime Paths” now use the Fall source font, Source Sans Pro. Their rendered right edges match the source within 0.02 pt. Native readback confirms Source Sans Pro at 80 pt on pages 32–33 and 78.4 pt on page 34. A 170 dpi comparison shows the body text and graph remain visible and in source order; small font-metric line-break differences remain, with no clipping or overlap. The complete 62-page export was rendered. See the [page review CSV](final-batches/batch-03-round01-gbc-page-review.csv).

### Round 27 — Graph-Based Coverage pages 36–37 title font repair — 2026-12-05 19:49 EST Indianapolis time

At native revision `T2x94SAWrEbdSg`, the connected Google Slides API export is `out/.build/batch-03/round27-p36-37-source-font-trial/presentation.pdf` (62 pages, 619,782 bytes, SHA256 `60cb09f13ee0b179e1e796b3067d71d8e3f481d21492fcc51e02ec49cc462ced`). The editable `Prime-Path Coverage` titles on pages 36–37 were 80 pt Arial and about 9.4% wider than Fall. Changing only their font family to Source Sans Pro at 80 pt brings the right edge to 863.15 pt versus 863.24 pt in the source (0.09 pt difference). Native readback confirms both titles use Source Sans Pro at 80 pt. A fresh 170 dpi comparison shows no clipping or overlap; the source-style overlap on page 36 and the diagram/code layout on page 37 remain intact. The complete 62-page export was rendered. See the [page review CSV](final-batches/batch-03-round01-gbc-page-review.csv).

### Round 26 — Graph-Based Coverage page 31 title font repair — 2026-12-05 19:42 EST Indianapolis time

At native revision `C51didBXcrA9eg`, the connected Google Slides API export is `out/.build/batch-03/round26-p31-source-font-trial/presentation.pdf` (62 pages, 619,374 bytes, SHA256 `b2b107da0219abab26b96e896c936150da9a89825e248467bc10cdcefe5d4d84`). Page 31’s title was 80 pt Arial and its rendered width was 9.4% wider than the source. The Fall PDF identifies Source Sans Pro; changing only the editable title’s family to Source Sans Pro at 80 pt brings its measured right edge to 856.21 pt, within 0.02 pt of the source’s 856.20 pt. Native readback confirms both title runs use Source Sans Pro at 80 pt. A fresh 170 dpi comparison shows no clipping or overlap and the diagram spacing remains intact. The complete 62-page export was rendered. See the [page review CSV](final-batches/batch-03-round01-gbc-page-review.csv).

### Round 25 — Graph-Based Coverage page 28 title-width repair — 2026-12-05 19:34 EST Indianapolis time

At native revision `O3Fr4oAZw_tWag`, the connected Google Slides API export is `out/.build/batch-03/round25-p28-title-width-final/presentation.pdf` (62 pages, 614,356 bytes, SHA256 `3576361c995fc1f3de55cedbc90cb2cd0986ca92b64db5e406d2bd848e91475c`). Page 28's editable “Additional Coverages” title was 80 pt and about 9.4% wider than the Fall source. A 73 pt trial left its right edge 13 pt short, so the native title was set to 74.4 pt. Fresh API readback confirms the size; 120 dpi visual review and PDF text bounds put its right edge at 865.59 pt versus 865.28 pt in the source, a 0.31 pt difference. The diagram and symbols remain visible without clipping or overlap. See the [GBC page review CSV](final-batches/batch-03-round01-gbc-page-review.csv). This remains pilot work pending source/build reconciliation and batch acceptance.

### Round 23 — Graph-Based Coverage page 35 title-width repair — 2026-12-05 19:29 EST Indianapolis time

At native revision `mMeCdYtDA9OXrQ`, the connected Google Slides API export is `out/.build/batch-03/round23-p35-title-width-final/presentation.pdf` (62 pages, 614,358 bytes, SHA256 `e1caa536aaa4860d037f7406ed1446bc094a5b446042c8f7447a05b8a1f1c9cc`). Page 35's editable `Prime-Path Coverage` title was 80 pt and rendered about 9.4% wider than the Fall source. A revision-guarded API update reduced it to 73 pt. Fresh API readback confirms 73 pt, and a 120 dpi comparison plus PDF text bounding boxes measure the output title's right edge at 862.28 pt versus 863.24 pt in the source (0.96 pt difference). The graph, narrative, and callout remain visible with no clipping or overlap. See the [GBC page review CSV](final-batches/batch-03-round01-gbc-page-review.csv). This is pilot work pending source/build reconciliation and batch acceptance.

### Round 22 — Graph-Based Coverage pages 38–48 title/source fit — 2026-12-05 19:27 EST Indianapolis time

At native revision `p7RNVKdPlC05sw`, the connected Google Slides API export is `out/.build/batch-03/round22-p38-48-title-fit-final/presentation.pdf` (62 pages, 614,361 bytes, SHA256 `761f73163ff928da75eb9d7ae612dbef3b846ce821411393d2501d4694cc13e1`). The 73 pt title slightly overran the source overlap into the Marked Paths card on pages 38–48. A 70 pt trial left too much white space compared with the source. Titles on pages 38–48 are now 72.5 pt. The fresh 38–48 contact sheet shows the slight overlap follows the Fall design closely; page 48's title endpoint is 5.8 pt left of the source endpoint. All content and build order remain visible. API readback confirms all eleven title runs are 72.5 pt. This is pilot work; source/build reconciliation, integration, and Batch 3 acceptance remain open.

### Round 19 — Graph-Based Coverage page 13 subscript-line spacing — 2026-12-05 19:14 EST Indianapolis time

At native revision `0nXz0Rg3PbMtPQ`, the connected Google Slides API export is `out/.build/batch-03/round19-p13-subscript-spacing-final/presentation.pdf` (62 pages, 614,331 bytes, SHA256 `e66d9b198d87ee2bfa6f098e1924908ad0f9108bf8d86e81cb53b26db3d35131`). Native text readback showed the word “if” in a separate editable text frame immediately after `TC₂`; the fresh PDF extraction rendered these as `TC₂if` despite the leading space in the text run. A revision-guarded API transform moved that frame 7 pt right while preserving its scale and vertical position. Fresh API readback confirms the requested transform, and the page 13 render plus text extraction now show `TC₂ if` with the line within the canvas. Source and current page 14 were checked at 120 dpi as context; no additional repair was needed there. Page 13 retains minor typography/line-spacing differences recorded in the [GBC review CSV](final-batches/batch-03-round01-gbc-page-review.csv). This remains pilot work pending full Batch 3 source/build reconciliation and acceptance.

### Round 18 — Graph-Based Coverage pages 23–25 label spacing — 2026-12-05 19:02 EST Indianapolis time

At native revision `chAXq7r_pSRXrg`, the latest connected-API export is `out/.build/batch-03/round18-p23-25-label-spacing-final/presentation.pdf` (62 pages, 614,331 bytes, SHA256 `0ceed4c99a324bb0171364919c356abe5db871db4c9f17c57e4093f6e8c7547d`). Pages 21–25 were compared at 120 dpi against exact Fall pages. Page 23’s first edge-pair value collided with “Need to Cover”; the editable value row was shifted right by 18 pt. Page 24 had the same collision and its Test Paths label lacked a space after the colon; page 25 had the missing space. The API repair shifted all three value rows and inserted the two spaces, preserving mixed-color node runs. The fresh render shows clear labels and visible path values. Page-level records for pages 21–62 now cite this export in the [GBC review CSV](final-batches/batch-03-round01-gbc-page-review.csv). This is pilot work; Batch 3 source/build reconciliation, other page reviews, repair integration, and acceptance remain open.

### Superseded Round 17 — Graph-Based Coverage pages 52–62 label-fit review — 2026-12-05 18:54 EST Indianapolis time

At native revision `QTJFoc1CHIld-Q`, the latest connected-API export is `out/.build/batch-03/round17-p54-60-label-fit-final/presentation.pdf` (62 pages, 614,486 bytes, SHA256 `cdf16e61be96087d4c325aa984fd6aa3508425c7282a7987a79d6b77ccb0b8db`). Pages 52–62 were compared at 120 dpi against exact Fall source pages. “Complete Path Coverage” exceeded its box on pages 54–55, and both round-trip coverage labels exceeded their boxes on page 60. A revision-guarded Slides API update reduced those four labels from 30 to 28 pt; the fresh export confirms they fit. Pages 52–62 now have current page-level findings in the [GBC review CSV](final-batches/batch-03-round01-gbc-page-review.csv). This remains pilot work. Pages 1–37, source/build reconciliation, repair integration, and Batch 3 acceptance remain open.

### Superseded Round 16 — Graph-Based Coverage pages 38–51 native fit review — 2026-12-05 18:48 EST Indianapolis time

At native revision `MLdjUAq9vca-2Q`, the latest connected-API export is `out/.build/batch-03/round16-p49-51-list-fit-final/presentation.pdf` (62 pages, 614,432 bytes, SHA256 `b0b673f4da1f36f2a6c3e2c4c2e44ef5aababe9d5e38ae50613bb8aeed8b3eef`). Pages 38–51 were paired at 120 dpi against the exact Fall source pages. On pages 38–43, the clipped narrow Simple Paths “Paths of” and length headings were reduced from 28 to 24 pt. On pages 47–48, the longest Marked/Simple/Prime Paths values were reduced to 19 pt. On pages 49–51, the longest Prime Paths values were reduced to 19 pt; 30 pt Observe examples were retained. All contents and source ordering are visible, and the adjusted text fits. Pages 38–48 keep a small title overlap into the Marked Paths card due to Google font metrics; this is recorded as a visual residual in the [page review CSV](final-batches/batch-03-round01-gbc-page-review.csv). The repairs remain in the pilot; review of the other GBC pages, source/build reconciliation, integration, and Batch 3 acceptance remain open.

### Superseded Round 15 — Graph-Based Coverage pages 38–51 title and algorithm fit refinement — 2026-12-05

At native revision `3240Am-sPmeoDw`, pages 38–48 use 73 pt titles, original-width algorithm frames (scaleX 14.4), and 20 pt text on long algorithm lines 4 and 7. Pages 49–51 use 73 pt titles. The connected Slides API export is `out/.build/batch-03/round15-p38-titlefit/current-google-p38-48-fit-final.pdf` (62 pages, 614,266 bytes, SHA256 `7a10d6403722adc2d5eabe9a87d818abddff742c07e545655d4d9854bfe07625`). Page 41 was visually checked after these edits: the long lines fit inside the original-width algorithm frame and it remains separate from the adjacent Simple Paths box. The PDF's other changed pages, 38–40 and 42–51, still require visual review. These repairs remain in a pilot; do not propagate them as accepted without that review.

### Batch 3 Graph-Based Coverage page 38 algorithm-frame repair and review — 2026-12-05

**Superseded export checkpoint:** At native revision `2Yls8ThvyWjtdQ`, the page 38 algorithm frame was temporarily widened through the Slides API from scaleX 14.4 to 15.84. The title used 73 pt text. That connected API export was `out/.build/batch-03/round15-p38-titlefit/current-google-framefix.pdf` (62 pages, 613,702 bytes, SHA256 `95241864fec85031a83fd60155c9dfcf51d0d09c613df3bd21a0bb9148f2225d`). It was compared at 170 dpi against Fall page 38, but the frame expansion was later rolled back to avoid crowding the adjacent Simple Paths box; this older review does not assess the current frame/line-size combination. See the current refinement entry above.


### Batch 3 Graph-Based Coverage pages 28 and 31–34 visual review and native repair — 2026-12-05

The fresh 62-page Google PDF after the page-31 repair is `out/.build/batch-03/round14-gbc-p26/p31-reviewed-google.pdf` (613,700 bytes, SHA256 `ffedf0aadd49b00b1074d84fe022de956fa58ae6356d95192f2ca75bfc7b4f0b`). Page 28’s labels, subset relations, and boxes fit with no clipping or overlap; its title is about 7.6% wider than the Fall PDF at similar height but remains within canvas. On page 31, seven editable category labels overflowed their frames in the prior Google render. A revision-guarded Slides API update reduced those labels to 27 pt at revision `i8N4LaLugZl0Iw`; native readback and the fresh PDF confirm they now fit without clipping or overlap. The title retains a Google Arial width residual. Pages 32–34 were compared against their exact Fall PDF pages at 170 dpi; graphs, text, emphasis, and order are visible, with minor font-metric/line-break differences and no clipping or overlap. The [page review CSV](final-batches/batch-03-round01-gbc-page-review.csv) records evidence per page. This remains pilot review, not Batch 3 acceptance.
### Round 437 — output 298 current-page visual and source-PDF check

Output 298 / source Keynote slide 37 was rendered from the current Google PDF at 150 dpi. The native example box position, size, 36 pt text, and 45% bullet styling match the current-Keynote conversion. The WIP's populated editable table and examples fit without visible clipping or overlap. However, the converted source table is empty and 122.83 pt narrower than the WIP table; Fall page 36 shows the populated table without examples. Exact current Keynote table content/geometry and the combined layout remain unverified. Keep the complete Keynote-app PDF request open. See the [R437 review record](final-batches/batch-02-round437-output298-local-pdf-review.csv).

### Round 436 — current native-order and notes audit

At live revision `Uw2Gm_M8NFm6Yw`, all 356 native slide IDs match the expanded map in order. All 356 slides have speaker-notes objects and all 1,441 note text runs are 9 pt. See the [R436 audit](final-batches/batch-02-round436-current-order-notes-recheck.csv).

### Round 435 — Batch 2 exception disposition

See the current [R435 disposition record](final-batches/batch-02-round435-exception-disposition.csv). Outputs 29, 107, and 320 retain documented visual residuals with editable content and no clipping; output 334's formula difference is cleared. Output 298's exact combined-layout visual reference and local PPTX package validation remain open.

### Round 428 — outputs 31–35 code marker color repair

At revision `RgMkIYpEoJR1VA`, outputs 31–35 / Test Anatomy source slide 10 / exact Fall PDF page 9 were compared with the fresh 356-page Google PDF (8,878,777 bytes, SHA256 `47b51f6e0a39de12204715ef6d99e5bdebce8d22782bd6336cbb107d30e12320`). R427–428 recolored each full numbered paragraph so the native bullet glyphs match the source gray (RGB 0.60), then restored the original syntax-token colors. All five cumulative static states retain their code text, line numbers, geometry, notes, and source order. All 356 pages rendered at 60 dpi; outputs 31–35 were checked at 120 dpi. No clipping or overlap; the black marker exception is cleared. See the [R428 review map](final-batches/batch-02-round428-outputs31-35-marker-color-review.csv), [R427 output 31 repair generator](repair_batch02_test_anatomy_output31_marker_color_round427.py), and [R428 outputs 32–35 repair generator](repair_batch02_test_anatomy_outputs32_35_marker_color_round428.py).

### Round 426 — output 107 residual baseline repair

At revision `K7HGhOsYGKEpcA`, output 107 / Test Anatomy source slide 38 / exact Fall PDF page 37 was compared against the fresh 356-page Google PDF (8,878,777 bytes, SHA256 `47b51f6e0a39de12204715ef6d99e5bdebce8d22782bd6336cbb107d30e12320`). R426 moved the editable `Recap` title up 7.44 pt, bringing its measured top exactly to the source, and moved the body/list up 5.75 pt. The maximum absolute body baseline difference fell from 8.11 pt to 3.96 pt. All 356 pages rendered at 60 dpi; output 107 was checked at 150 dpi. No clipping or overlap; text, bullets, and underline rule remain editable. Body paragraph baseline residuals up to 3.96 pt remain from paragraph/font metrics. See the [R426 review map](final-batches/batch-02-round426-output107-baseline-review.csv) and [repair generator](repair_batch02_test_anatomy_output107_baseline_round426.py).

### Round 425 — output 68 arrowhead geometry repair

At revision `d-_c_MIxru_zNg`, output 68 / Test Anatomy source slide 24 / exact Fall PDF page 23 was compared with a fresh 356-page Google PDF (8,878,754 bytes, SHA256 `57f90c851f1955c75738cef93c0616c8e281cf809d988f5c4b94ae3db314dd40`). Two editable native `TRIANGLE` shapes were added over the dashed connectors to match the source filled-arrowhead scale and location. Their tips and base anchors match the source PDF vector points within 0.01 pt. The dashed shafts, direction, text, boxes, and notes remain intact. All 356 pages rendered at 60 dpi; output 68 was checked at 150 dpi. No clipping or overlap; output 68’s arrowhead-size exception is cleared. See the [R425 review map](final-batches/batch-02-round425-output68-arrowhead-repair-review.csv) and [repair generator](repair_batch02_test_anatomy_output68_arrowheads_round425.py).

### Round 423 — output 42 code geometry repair

At revision `kUiuAbJZYlRyUg`, output 42 / Test Anatomy source slide 12 / exact Fall PDF page 11 was compared with the fresh 356-page Google PDF (8,878,753 bytes, SHA256 `f9a6ce9fad79ecd3e53f6b2e55cc7790ac342c075d5d3fe7cdbb61d66ec94276`). R422 corrected continuation indentation and paragraph line spacing; R423 aligned the first code start. All measured code starts now match the Fall page at 0.001 pt, and the seven code baselines differ by at most 0.8 pt. All 356 pages rendered at 60 dpi; output 42 was checked at 150 dpi. The text remains editable in `p13_i424`; no clipping or overlap. The remaining visual difference is darker line-number glyphs. See the [R423 review map](final-batches/batch-02-round423-output42-firstline-review.csv), [R422 repair generator](repair_batch02_test_anatomy_output42_code_geometry_round422.py), and [R423 repair generator](repair_batch02_test_anatomy_output42_firstline_round423.py).

### Round 421 — output 29 horizontal placement repair

Output 29 / Test Anatomy source slide 8 / exact Fall PDF page 7 had editable code beginning 2.5 pt to the right of source. A revision-guarded transform shifted only code object `p9_i402` left 31,750 EMU at revision `lFmVx1SnDlRs4A`. The fresh 356-page Google PDF has 8,878,660 bytes, SHA256 `8d195fa3083ff485de68746d22051f35cbb15ce2c8c02b23e615ba948973774c`; all pages rendered at 60 dpi and page 29 was compared at 150 dpi with exact Fall page 7. The first code start now differs by 0.25 pt and nested starts by 0.002 pt; baselines align within 0.1 pt. The remaining top-bound difference is from Source Code Pro versus Menlo glyph metrics. No clipping or overlap. See the [R421 review map](final-batches/batch-02-round421-output29-horizontal-repair-review.csv) and [repair request generator](repair_batch02_test_anatomy_output29_geometry_round421.py).

### Round 420 — output 110 current-PDF baseline reconciliation

Output 110 / source slide 2 / exact Fall page 2 was compared at 120 dpi with page 110 from the R419 Google PDF. The “Game Plan” heading and announcement baselines align within a few points; text, inline emphasis, two-level bullets, and composition match, with no clipping or overlap. This confirms the Round 366 repair. R421 changed only output 29, so the output 110 comparison remains current. See the [R420 review map](final-batches/batch-02-round420-output110-baseline-reconciliation.csv).

### Round 417 — output 298 source-build content reconciliation

At revision `4BPq5gGtEkWb9w`, native readback of output 298 / p76 finds six editable page elements and 25 text runs. Its four examples — scalene (3, 4, 5), isosceles, not equilateral (3,3,4), equilateral (3,3,3), and impossible (-1, 0, 12) — match source All-at-Once build chunk 2021847 exactly. The available Fall and LibreOffice PDFs omit those examples, so exact visual comparison of the combined table-plus-examples layout remains an acceptance exception. See the [Round 417 map](final-batches/batch-02-round417-output298-source-content-review.csv) and the [expanded source/build map](final-batches/batch-02-expanded-slide-map.csv).

### Round 416 — current native order and speaker-notes audit

At revision `4BPq5gGtEkWb9w`, native readback confirms all 356 slide object IDs match the 356-row source/build map in order. Every slide has a speaker-notes text object; all 1,441 speaker-notes text runs have explicit 9 pt font size. See the [356-row audit](final-batches/batch-02-round416-native-order-notes-audit.csv) and [expanded source/build map](final-batches/batch-02-expanded-slide-map.csv).

### Round 415 — Input Space outputs 321–356 current-export review

Outputs 321–356 were screened in cumulative source order. Output 356 was compared at 120 dpi with exact Fall PDF page 52; text, emphasis, line breaks, and hierarchy match closely, with no clipping or overlap. This completes the current-export sequence screen of all 356 WIP pages. The 356-row source/build map has unique contiguous output/WIP positions and 47 complete cumulative sequences; see [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). See the [Round 415 map](final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv) and [fresh renders](final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv).

### Round 414 — Input Space outputs 295–320 current-export review

Outputs 295–320 were screened in cumulative source order. Output 320 was compared at 120 dpi with exact Fall PDF page 46; text and values match, with the previously documented minor table-column proportion difference and no clipping. See the [Round 414 map](final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv) and [fresh renders](final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv).

### Round 413 — Input Space outputs 268–294 current-export review

Outputs 268–294 were screened in cumulative source order. Output 294 was compared at 120 dpi with exact Fall PDF page 34; the title, editable text, triangle diagram, and completed four-column table match closely, with no clipping or overlap. See the [Round 413 map](final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv) and [fresh renders](final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv).

### Round 412 — Input Space outputs 240–267 current-export review

Outputs 240–267 were rendered from the fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` and screened in cumulative source order across Input Space source slides 22–30. Output 267 was compared at 120 dpi with exact Fall PDF page 30; title, text hierarchy, emphasis, and line breaks match closely, with no clipping or overlap. See the [Round 412 map](final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv) and [fresh renders](final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv).

### Round 411 — Input Space outputs 225–239 current-export review

Outputs 225–239 were screened in cumulative order across source slides 18–21. Output 239 was compared at 120 dpi with exact Fall PDF page 21; content, emphasis, layout, and line breaks match without clipping or overlap. See the [Round 411 map](final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv) and [fresh renders](final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv).

### Round 402 — Test Anatomy outputs 102–107 current-export screen

Outputs 102–107 / source slide 38 / exact Fall page 37 were rendered from the fresh 356-page Google export at revision `4BPq5gGtEkWb9w` and screened in cumulative build order. The six states and editable hierarchy match. Output 107 retains a documented 11–18 pt lower placement across parts of the title/body layout; no clipping or overlap. See the [Round 402 map](final-batches/batch-02-round402-test-anatomy-outputs102-107-current-review.csv). The next slide is output 108, the Input Space Partitioning divider.

### Round 401 — Test Anatomy outputs 99–101 wrap repair and review

Outputs 99–101 / source slide 37 / exact Fall page 36 were reviewed from the fresh PDF. Output 101’s editable second-paragraph indent now keeps “checkable” on the source line; its 36 pt Source Sans Pro text, position, and paragraph content remain intact. Output 100’s body frame was restored and checked. All three cumulative states match their source build state, with no clipping or overlap. See the [Round 401 map](final-batches/batch-02-round401-test-anatomy-outputs099-101-wrap-review.csv) and [indent repair record](repair_batch02_test_anatomy_slide36_round401_paragraph_indent.py).

### Round 405 — Input Space source slide 3, outputs 111–161 current-export review

The fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` was rendered at 60 dpi and screened across all 51 cumulative states. The reveal sequence remains in order. Output 161 was rendered at 120 dpi and compared with exact Fall page 3; the final diagram, legend, text and hierarchy match with no clipping or overlap. See the [Round 405 map](final-batches/batch-02-round405-inputspace-slide03-current-export-review.csv). Next is output 162.

### Round 410 — Input Space outputs 217–224 current-export review

Outputs 217–224 / source slide 17 were screened in cumulative order from the fresh export. The repaired editable portrait is present from the first state. Output 224 matches exact Fall page 17; the Key Idea callout covers the same lower content region as in the source. See the [Round 410 map](final-batches/batch-02-round410-inputspace-outputs217-224-current-export-review.csv). Next is output 225.

### Round 409 — Input Space outputs 212–216 current-export review

Outputs 212–216 / source slide 16 were screened in cumulative order. Output 216 matches exact Fall page 16; the final Key Idea callout intentionally overlaps the same table/image region in the source. See the [Round 409 map](final-batches/batch-02-round409-inputspace-outputs212-216-current-review.csv).

### Round 408 — Input Space outputs 209–211 current-export review

Output 209 matches the static source page; outputs 210–211 preserve the two-step red X sequence in the order shown by the decoded source build. Full-size review of output 211 against exact Fall page 15 shows no clipping or overlap. See the [Round 408 map](final-batches/batch-02-round408-inputspace-outputs209-211-current-review.csv).

### Round 407 — Input Space outputs 198–208 current-export review

Outputs 198–208 / source slides 12–13 were screened from the fresh Google export in cumulative order. Outputs 202 and 208 were rendered at 120 dpi and compared with exact Fall pages 12–13. Output 208 retains the previously measured table-column proportion difference; the final sequence and content are intact without clipping. See the [Round 407 map](final-batches/batch-02-round407-inputspace-outputs198-208-current-export-review.csv). Next is output 209.

### Round 406 — Input Space outputs 162–197 current-export review

Outputs 162–197 / source slides 4–11 were screened from the fresh Google export at 60 dpi. Output 162 and the final state output 197 were rendered at 120 dpi and compared with exact Fall pages 4 and 11. The cumulative states remain ordered; those full-size comparisons show no clipping or overlap. See the [Round 406 map](final-batches/batch-02-round406-inputspace-outputs162-197-current-export-review.csv). Next is output 198.

### Round 404 — Input Space output 110 current-export review

Output 110 / source slide 2 / exact Fall page 2 was rendered from the fresh Google export and compared at 120 dpi. The text, inline emphasis, bullet hierarchy and composition match. The heading remains about 12 pt above the source baseline and later lines about 3–6 pt above it; no clipping or overlap. See the [Round 404 map](final-batches/batch-02-round404-inputspace-slide02-current-review.csv). Next is output 111 / Input Space source slide 3.

### Round 403 — Input Space divider and output 109 review

Output 108’s native divider has the required exact deck filename/topic, centered Arial text and pale-yellow background. Output 109 was compared at 120 dpi with exact Fall page 1; the title card, heron crop and three body lines match closely, with body baselines within about 1.5 pt. A small title-glyph font-metric difference remains documented. See the [Round 403 map](final-batches/batch-02-round403-inputspace-divider-and-slide01-review.csv).

### Round 395 — Test Anatomy outputs 82–91 current-export review and callout repair

The current 356-page Google PDF at revision `8-zvzIT_Li97Ig` is 8,878,656 bytes, SHA256 `40b9474862ef0b0e7de6a8441589cc0c36bd3e91182c0b70ba21f535ab6f3a53`. Outputs 82–90 were reviewed in source order; the eight cumulative states remain correct. Output 91’s editable callout had differed from exact Fall page 30; the native text was restored to “of faults are / integration-related!” with no extra strikethrough or superscript. A fresh export confirms the callout and page composition match without clipping. See the [Round 395 map](final-batches/batch-02-round395-test-anatomy-outputs082-091-current-review.csv) and [repair generator](repair_batch02_test_anatomy_slide31_round395_callout.py). Next is output 92 / source slide 32 / Fall page 31.

### Round 394 — Test Anatomy output 81 current-export review

Output 81 / Test Anatomy source slide 28 / exact Fall page 27 was rendered from the current WIP Google PDF at revision `JfSLZ5UrYRWuPA` and compared full-size. The spacecraft image composition and crop match, with native image/title objects and no clipping. See the [Round 394 map](final-batches/batch-02-round394-test-anatomy-output081-current-review.csv). The current WIP has since advanced; output 81 was unchanged.

### Round 393 — Test Anatomy outputs 77–80 current-export review

Outputs 77–80 / Test Anatomy source slides 26–27 / exact Fall PDF pages 25–26 were rendered from the latest complete Google PDF at revision `JfSLZ5UrYRWuPA`. Output 77’s editable title, body, faded anatomy image, wash and rotated blue callout match page 25 at full size. Outputs 78–80 show the expected three cumulative paragraph states; output 80 matches page 26 at full size with no clipping or overlap. The callout’s extracted PDF text is garbled because it is rotated, but the visual rendering matches. See the [Round 393 map](final-batches/batch-02-round393-test-anatomy-outputs077-080-current-review.csv). Next is output 81 / source slide 28 / Fall page 27.

### Round 392 — Test Anatomy outputs 69–76 empty-bullet repair

Current-export inspection found an empty trailing bullet on each of outputs 69–74, the first six cumulative states for source slide 25 / Fall page 24. A revision-guarded native repair removed only those six blank bullet markers; all visible paragraphs remain editable and in source order. Native readback confirms the expected visible paragraph counts. The fresh complete Google PDF at revision `JfSLZ5UrYRWuPA` has 356 pages, 8,878,752 bytes, SHA256 `5fe0e2bbad03eae46bffb4a13391680953a816357488904186b3e2954dcb1f28`. Outputs 69–76 were rendered in sequence; the empty bullets are gone, and output 76 matches exact Fall page 24 without clipping or overlap. See the [Round 392 map](final-batches/batch-02-round392-test-anatomy-outputs069-076-empty-bullet-repair-review.csv) and [repair generator](repair_batch02_test_anatomy_slide25_empty_bullets_round392.py). Next is output 77 / source slide 26 / Fall page 25.

### Round 391 — Test Anatomy outputs 67–68 current-export review

Outputs 67–68 / Test Anatomy source slides 23–24 / exact Fall PDF pages 22–23 were rendered from the latest complete Google PDF at revision `z5DgTNEYUwyz1Q` and compared full-size with their sources. Output 67’s three-line takeaway, blue emphasis and poster placement match without clipping. Output 68’s editable title, bullets, diagram and citation fit in source order with no clipping or overlap; arrow direction and dashed-line styling match, while arrowheads are slightly larger than the source. Native Drive metadata verifies the WIP and current revision. See the [Round 391 review map](final-batches/batch-02-round391-test-anatomy-outputs067-068-current-review.csv). Next is output 69 / source slide 25 / Fall page 24.

### Round 390 — Test Anatomy outputs 57–66 current-export review

Outputs 57–66 / Test Anatomy source slides 19–22 / exact Fall PDF pages 18–21 were checked against the fresh complete Google PDF at revision `z5DgTNEYUwyz1Q`. The text extraction confirms source/build order, including the seven cumulative states across outputs 60–66. Outputs 57 and 66 were rendered full-size against exact Fall pages 18 and 21; outputs 58–65 were screened in the current export and retain their Round 344 exact-source visual reviews. Text, code, diagram and poster placement pass without clipping or overlap. Source gray line numbers render darker/black in Google. See the [Round 390 review map](final-batches/batch-02-round390-test-anatomy-outputs057-066-current-review.csv). Next is output 67 / Test Anatomy source slide 23 / Fall page 22.

### Round 388 — Test Anatomy outputs 52–56 body and code alignment

Outputs 52–56 / Test Anatomy source slide 18 / exact Fall PDF page 17 form five cumulative states. A revision-guarded repair corrected the editable body objects’ heading, first-level and deeper bullet indents; lineSpacing is 115.74 and the body transform ends at 1722325 EMU. The editable code objects now use Source Code Pro 16 pt and a source-matched continuation indent. Native readback at `z5DgTNEYUwyz1Q` confirms the styles and 9 pt speaker notes. The fresh complete Google PDF has 356 pages, 8,878,903 bytes, SHA256 `6398111e3ffe66f6b107b0a9e43b5a729bf928a7a84601359dc11c0b92a17d61`. PDF text confirms the build order; output 56 was rendered full-size and compared with exact Fall page 17. Body positions match within 0.05 pt, line spacing matches 45 pt, and code continuation starts are within 5 pt. Source gray code line numbers remain darker/black. No clipping or overlap. See the [Round 388 review map](final-batches/batch-02-round388-test-anatomy-outputs052-056-alignment-review.csv) and [repair generator](repair_batch02_test_anatomy_slide18_reveals.py). Next is output 57 / source slide 19 / Fall page 18.

### Round 386 — Test Anatomy outputs 47–51 body alignment and code font

Outputs 47–51 / Test Anatomy source slide 17 / exact Fall PDF page 16 are the five cumulative states: heading only; Set up; Run; Check; Cleanup. A fresh native repair set the editable code objects to Source Code Pro 18 pt and aligned the shared body objects with heading indent 21.24 pt, nested indent 37.24 pt, lineSpacing 113.2, and translateY 5080045 EMU. Readback at revision `cVyUw-O-jH7tdQ` confirms the styles. The fresh complete Google PDF has 356 pages, 8,880,135 bytes, SHA256 `9e951ba08fd4ff95c098e64bf1471c113810cab7c7c14d129dbf506a17b4a554`. PDF text confirms cumulative reveal order; the final render matches Fall page 16, with x/y starts within 0.001 pt and line-spacing drift under 0.02 pt per row. Source gray code line numbers remain darker/black, and Source Code Pro is a close substitute for Menlo. No clipping or overlap. See the [Round 386 review map](final-batches/batch-02-round386-test-anatomy-outputs047-051-body-alignment-review.csv) and [repair generator](repair_batch02_test_anatomy_slide17_reveals.py). Next is output 52 / source slide 18 / Fall page 17.

### Round 385 — Test Anatomy outputs 43–46 current-export review

Outputs 43–46 / Test Anatomy source slides 13–16 / exact Fall PDF pages 12–15 were rendered from the fresh 356-page Google export at revision `qkPyBFnm_AJyhQ` and inspected in source order. Output 45 retains the single All-at-Once brainstorm callout state. Titles, code panels, body text, citations, background, wraps and state order visually match the source; no clipping or overlap was seen. Existing native readback confirms editable text and 9 pt speaker notes. See the [Round 385 review map](final-batches/batch-02-round385-test-anatomy-outputs043-046-current-review.csv). Next is output 47 / source slide 17 / Fall page 16, the first of five cumulative build states.

### Round 384 — Test Anatomy output 42 code font and indentation

Output 42 / Test Anatomy source slide 12 / exact Fall PDF page 11 remains one complete static state. A fresh full-size comparison found that its editable code object had Arial text and continuation lines about 37 pt left of source. A revision-guarded native repair changed the code text to Source Code Pro 23 pt and adjusted continuation indentation, preserving colors and the first line. Readback at revision `qkPyBFnm_AJyhQ` confirms the font and 50.2 pt continuation indent on paragraphs 2–7; speaker notes remain 9 pt. The final 356-page Google PDF is 8,880,302 bytes, SHA256 `9ff19fb259e9b47719f6ac412c7b66ee6420adcb27eeb6230b8fffa0ca602971`; output 42 was rendered at 144 dpi and compared with exact Fall page 11. Code continuation starts are within about 8 pt, first-line/baseline offsets are 5–8 pt, line numbers remain black/darker than source, and no clipping is visible. See the [Round 384 review map](final-batches/batch-02-round384-test-anatomy-output042-code-review.csv) and [repair generator](repair_batch02_test_anatomy_slide12_code_indent.py).

### Round 383 — Test Anatomy outputs 37–41 body alignment

Outputs 37–41 / Test Anatomy source slide 11 / exact Fall PDF page 10 preserve five cumulative paragraph states. Their editable body text was shifted to the measured source x-coordinates, the block moved up, and lineSpacing was raised to 104.2. A revision-guarded batch updated all five native text objects. Readback at revision `7i9yOGEWTL4lJg` confirms heading and nested-bullet indents, body transform translateY 5080045 EMU, and 9 pt notes. The fresh complete Google PDF has 356 pages, 8,880,315 bytes, SHA256 `bf4f17ca19bd572a13ed5586e052c6791ff1126c457a0e5d5f3055c8c5b992d5`. Pages 37–41 were checked in order; page 37 shows only the heading and pages 38–41 reveal the four bullets cumulatively. The final state’s xMin/yMin values match source within 0.001 pt; 45 pt baselines drift by about 0.014 pt per line. No clipping or overlap. Source gray code line numbers still render black; Source Code Pro remains a close visual substitute for Menlo. See the [Round 383 review map](final-batches/batch-02-round383-test-anatomy-outputs037-041-body-alignment-review.csv) and [repair generator](repair_batch02_test_anatomy_slide11_bullet_indent.py).

### Round 377 — Test Anatomy output 36 code spacing and body wrap

Output 36 / Test Anatomy source slide 10 / exact Fall PDF page 9 retained editable code and text, but the seven code baselines drifted down by about 9 pt and one long body line wrapped the final word `its` early. A guarded native repair set the code paragraphs to 94.2 line spacing and adjusted the long paragraph's font size and indent; the remaining body paragraphs were restored to their original styles. Readback at revision `-GvEdDQl43yNZg` confirms editable Source Code Pro 23 pt code, editable Times New Roman body text, and 9 pt speaker notes. The fresh Google PDF has 356 pages, 8,880,306 bytes, SHA256 `bdacf99245707516ddc6f25aa20eaacfef0f4fc6276ed70a8860d8bb2fc85c45`. Page 36 was compared at 120 dpi with exact Fall page 9: code line spacing matches the 26 pt source baselines; the long paragraph now wraps `its` on the same line; no clipping or overlap. The first line of that paragraph remains about 9.7 pt left of source, and the source's gray markers render black. See the [Round 377 review map](final-batches/batch-02-round377-test-anatomy-output036-spacing-review.csv) and [repair generator](repair_batch02_test_anatomy_slide10_spacing.py).

### Round 376 — Test Anatomy output 30 vertical alignment

Output 30 / Test Anatomy source slide 9 / exact Fall PDF page 8 had an editable code overlay and translucent panel sitting low. A guarded native repair at revision `Z2OtXGRN7_-mzQ` shifted both editable objects upward while preserving their scale and -9.3 degree tilt. Readback at revision `lijTrNfVBz8hKw` confirms the code and panel remain separate native objects and speaker notes remain 9 pt. The fresh Google PDF has 356 pages, 8,886,548 bytes, SHA256 `40169f7c04fc4ff67733afea56f9aac6f030882fb1ce9acf5f1d46b4f6e2e658`. Page 30 was compared at 150 dpi with exact Fall PDF page 8: first code word yMin is 91.775233 pt vs 91.775224 pt in source; panel and tilt visually align with no clipping. The Google text uses Arial instead of Menlo, leaving a 3.21 pt left offset and tighter line spacing. See the [Round 376 review map](final-batches/batch-02-round376-test-anatomy-output030-vertical-review.csv) and [repair generator](repair_batch02_test_anatomy_slide9_vertical.py).


Output 29 / Test Anatomy source slide 8 / exact Fall PDF page 7 had six code rows indented three spaces instead of four, and Google line spacing accumulated about 1.6 pt of downward drift per row. A revision-guarded native repair added the missing editable space on each row and set code paragraph lineSpacing to 94.2. Native readback at revision `7O2RdLqyHwnlpA` confirms an editable Source Sans Pro 60 pt title, Source Code Pro 23 pt code, six four-space indents, 94.2 line spacing, and 9 pt notes. The latest full Google PDF has 356 pages, 8,886,547 bytes, SHA256 `39bd59c83f28d158bc417a89e2d8ee20159666d180c9c91e0e47e7046f1921ee`; page 29 was compared at 150 dpi with exact Fall page 7. Line starts and 26 pt baselines align closely; the code remains about 2.5 pt right and 2 pt high, and Source Code Pro is a close visual substitute for source Menlo. No clipping or overlap. See [R375 review map](final-batches/batch-02-round375-test-anatomy-output029-indentation-review.csv) and [repair generator](repair_batch02_test_anatomy_slide8_indentation.py).

### Round 374 — Test Anatomy output 8 numbering and source-font repair

Output 8 / Test Anatomy source slide 3 had eleven visible line numbers although exact Fall PDF page 3 has twelve, including marker 5 on an intentionally blank code paragraph. The guarded native repair created one continuous numbered list, restored marker 5 and its blank-line leading, set the editable title to Source Sans Pro 60 pt and code to Source Code Pro 18 pt, and inserted one missing indentation space on each indented code row. Readback at revision `BAX0oVmHZCeKYA` confirms markers 1–12 and 9 pt speaker-note runs. The fresh 356-page Google PDF (8,886,385 bytes; SHA256 `c0decef24c811b2e2a2db31da538c976ce94987bd75a6dacf81278c28c209dfc`) was rendered at 150 dpi for page 8 and compared full-size with exact Fall page 3. The title, code widths/indentation, list order, and panel match closely without clipping; marker 5 remains a few points high. See the [Round 374 review map](final-batches/batch-02-round374-test-anatomy-output008-numbering-font-review.csv) and [native repair generator](repair_batch02_test_anatomy_slide3_blank_number.py).

### Rounds 353–358 — current-export follow-up for outputs 162–239

The latest complete 356-page Google PDF at revision `OzU2qvBfCzj2DA` is 8,876,889 bytes (SHA256 `af30b2e0c7d23d88fa25b2908d7c16ad2dd853783ade616a425579e732a61fff`). Outputs 162–239 were screened in source/build order. Final states were rendered at 120 dpi and compared with exact Fall pages 4–21; no new missing state or clipping was found. Existing table proportion, baseline/font-metric, and source-matched Key Idea overlap differences remain documented. See R353–R358 maps in the current Batch 2 review index. Next: output 240.

### Rounds 359–362 — current-export follow-up, outputs 240–356

The latest complete Google PDF at revision `OzU2qvBfCzj2DA` has 356 pages, 8,876,889 bytes, SHA256 `af30b2e0c7d23d88fa25b2908d7c16ad2dd853783ade616a425579e732a61fff`. R359 screened outputs 240–267 in source/build order; the ten states at 240–249, two callout states at 251–252, four table states at 256–259, and seven text states at 261–267 follow their mapped progression. Final states were compared with exact Fall PDF pages 22, 24, 28, 29, and 30; static slides 250 and 253–255 were checked against their mapped source pages. R360 screened outputs 268–294: the seven states at 268–274, static composite output 275, nine states at 276–284, and ten states at 285–294 follow their mapped progression. Final outputs 274, 275, 284, and 294 were compared with exact Fall pages 31–34. No new clipping, missing reveal, or out-of-order state was observed. Existing row-specific conversion exceptions remain open. See the [R359 map](final-batches/batch-02-round359-inputspace-outputs240-267-current-export-review.csv) and [R360 map](final-batches/batch-02-round360-inputspace-outputs268-294-current-export-review.csv). Next: output 295 / Input Space source slide 35.

### Round 365 — output 249 editable label color

The native “Black Box / SUT” label on output 249 was white, while exact Fall PDF page 22 uses white-outline letters with a dark-gray interior. A revision-guarded update changed only the editable text foreground to the documented dark-gray approximation. The fresh export at revision `yxYv83kUuzdScQ` has 356 pages, 8,876,847 bytes, SHA256 `3874aa4946816347ffca5c1dee7592f2857d2aa9198d5bc8e4efe8ae6c64b620`. Focused 150 dpi review confirms the closer contrast and retains the editable diagram plus the existing arrow overlay. See the [Round 365 map](final-batches/batch-02-round365-inputspace-output249-blackbox-label-review.csv) and [repair generator](repair_batch02_inputspace_slide22_blackbox_label.py).

### Round 366 — output 110 announcement baseline repair

Exact Fall PDF page 2 shows output 110’s “Announcements” heading about 12 pt too high and later lines about 4 pt too high. A revision-guarded repair moved editable text `p42_i163` down 12 pt and reduced the first announcement paragraph’s `spaceAbove` from about 10 pt to 1 pt. Fresh export at revision `SG3G_fuIpiEUOg`: 356 pages, 8,876,846 bytes, SHA256 `6b72a9a6f5e996e300eda840afad66d12500a0d3a35b858a74fec3c57fb77ff0`. Page 110 was compared at 150 dpi with exact Fall page 2; the heading aligns, and later lines are within a few points. See the [Round 366 map](final-batches/batch-02-round366-inputspace-output110-baseline-review.csv) and [repair generator](repair_batch02_inputspace_slide02_vertical_alignment.py).

### Rounds 361–362 — current-export review, outputs 295–356

R361 screened outputs 295–320 in source/build order from the complete current 356-page Google PDF at revision `OzU2qvBfCzj2DA`; final states were compared with exact Fall pages 35–46. Output 298's four decoded examples remain in the editable WIP although the current-Keynote LibreOffice source PDF omits them. R362 screened outputs 321–356; final states 327, 334, 339, 347, 350, and 356 were compared with exact Fall pages 47–52. No missing/out-of-order state or clipping was found in the sequence. Output 334’s formula is confirmed by current Keynote chunk 1681622 and embedded `Data/equation-7555.pdf`; exact Fall PDF page 48 is incomplete for this source revision, so the editable formula is correct. This supersedes the earlier Round 165/226/308 exact-match claims with the more precise source-version finding. See the [R361 map](final-batches/batch-02-round361-inputspace-outputs295-320-current-export-review.csv), [R362 map](final-batches/batch-02-round362-inputspace-outputs321-356-current-export-review.csv), and the Round 362 focused renders in ignored `.build`.

### Round 352 — current-export screen for outputs 111–161

The current 356-page Google PDF at revision `OzU2qvBfCzj2DA` was rendered for a 60 dpi sequence screen of all 51 mapped states. The five text reveals and 46 ordered object reveals appear in sequence, without an obvious missing/out-of-order state or clipping. Output 161 was rendered at 120 dpi and compared with exact Fall PDF page 3; its final diagram and state set match closely. The prior R271 full-size review and native readback remain applicable because no slide 3 edit followed. See the [R352 map](final-batches/batch-02-round352-inputspace-slide03-current-export-screen.csv).

### Round 351 — current-export review for output 110

Output 110 matches exact Fall PDF page 2 in content, hierarchy, emphasis, and bullet layout. The known difference remains: the heading baseline is about 12 pt and subsequent lines about 3–6 pt above the source. No clipping or overlap. See the [R351 map](final-batches/batch-02-round351-inputspace-slide02-current-review.csv).

### Round 350 — current-export review for output 109

Output 109 matches exact Fall PDF page 1 in two-line title, card geometry, heron crop, three centered body lines, and translucent card. Body baselines are within about 1.5 pt. The enlarged initial-cap glyph tops remain about 8 pt higher in Google due to font metrics; editable text is visible without clipping/overlap. See the [R350 map](final-batches/batch-02-round350-inputspace-slide01-current-review.csv).

### Round 349 — Test Anatomy outputs 102–107 spacing repair and current-export review

The current 356-page Google PDF at revision `OzU2qvBfCzj2DA` is 8,876,889 bytes (SHA256 `af30b2e0c7d23d88fa25b2908d7c16ad2dd853783ade616a425579e732a61fff`). Pages 102–107 were rendered from it at 120 dpi and checked against exact Fall PDF page 37 and the decoded six-chunk Keynote sequence. Removing empty bulleted paragraphs and moving the shared body down 11 pt improved the title/list spacing; the final question needed a second spacing adjustment. All six cumulative states now show the expected content and no clipping. A small remaining vertical difference on the final question is documented after the two allowed repair passes. Output 108 / p40 was natively read and visually checked from the same fresh PDF. See the [six-row R349 review map](final-batches/batch-02-round349-test-anatomy-slide38-current-review.csv) and [spacing repair requests](repair_batch02_test_anatomy_slide38_round349_spacing.py), [final question repair](repair_batch02_test_anatomy_slide38_round349_question_spacing.py). Next: output 109.

### Round 348 — Test Anatomy outputs 95–101 baseline repair and current-export review

At native revision `TfvUFQ2da0vxYQ`, the connected Google PDF has 356 pages, 8,877,025 bytes, SHA256 `c2cfa32e3dae448c3b57dbeed4e022cbbfe25b159b3b20858030ac9da467be39`. Comparing 120 dpi renders with the available Fall PDF showed the output 95 title/body and outputs 96–98 body baselines were high. A revision-guarded request moved output 95's editable title down 6 pt, its six editable narrative boxes down 10 pt, and the shared body boxes on outputs 96–98 down 10 pt. Fresh PDF pages 95–98 now align the available baselines. Outputs 99–101 were freshly checked against exact Fall page 36 in their three decoded cumulative states; their title, emphasis, wraps, logos, and layout match without clipping or overlap. Native readback of `p36`, `r266o96`, `r266o97`, `p37`, `r267o99`, `r267o100`, and `p38` confirms editable text and 9 pt notes at this revision. The exact current Test Anatomy `.key` was converted through LibreOffice: it confirms current black bullet markers on output 95, but wraps the subtitle and changes a small diagram label; it also flattens the output 99–101 build states. See the [outputs 95–98 map](final-batches/batch-02-round348-test-anatomy-outputs095-098-current-review.csv), [outputs 99–101 map](final-batches/batch-02-round348-test-anatomy-outputs099-101-current-review.csv), [repair request generator](repair_batch02_test_anatomy_outputs095_098_round348_baselines.py), and focused renders in `out/.build/batch-02/round348-output95-98-baseline-verification/`. Next: output 102.

### Round 347 — output 91 citation and body follow-up

Fresh output 91 / native `p32` was rendered at 120 dpi and compared with exact Fall PDF page 30. Source Sans Pro, source bolding and body indents were restored; the Contract mismatch paragraph now fits one line. The citation was moved to the source baseline, its editable `3.` was aligned, and the exact two-line break after “Proceedings” was matched without changing the citation wording or callout. The callout retains “of faults are were integration-related³,” with “are” struck through. Native readback at revision `09UwfdenwLTZug` confirms the body and citation are editable and note text remains 9 pt. The current 356-page PDF has 8,877,027 bytes and SHA256 `e995875dd4919658b71d494a1c52582ac642614a4d946bfbc82a69c685fdf61d`. See the [R347 review row](final-batches/batch-02-round347-test-anatomy-outputs082-091-current-review.csv) and [typography](repair_batch02_test_anatomy_slide31_round346_typography.py), [citation geometry](repair_batch02_test_anatomy_slide31_round347_citation.py), and [citation line-break](repair_batch02_test_anatomy_slide31_round347_citation_linebreak.py) request generators.

### Round 347 — output 92 current-export visual review

Output 92 / source order 32 / native `p33` was rendered at 120 dpi from the current 356-page PDF and compared with exact Fall page 31. The separate comic picture intentionally covers part of the title, body and callout in both source and WIP; its crop, overlap, text and citation match. Native readback confirms 12 page elements and 9 pt notes. No new repair was needed. See the [one-row review map](final-batches/batch-02-round347-test-anatomy-output092-current-review.csv).

### Round 347 — output 93 current-export visual review

Output 93 / source order 33 / native `p34` was rendered at 120 dpi from the current export and compared with exact Fall page 32. Title/body copy, four bullet lines and wraps, blue rule, and bottom-up integration diagrams align. Native readback confirms editable title/bullets, diagram assets and 9 pt notes. No repair was needed. See the [one-row review map](final-batches/batch-02-round347-test-anatomy-output093-current-review.csv).

### Round 347 — output 94 current-export visual review

Output 94 / source order 34 / native `p35` was rendered at 120 dpi from the current export and compared with exact Fall page 33. The title/subtitle, four bullet paragraphs and wraps, blue rule, and top-down integration diagrams align. Native readback confirms editable title/bullets, diagram assets and 9 pt notes. No repair was needed. See the [one-row review map](final-batches/batch-02-round347-test-anatomy-output094-current-review.csv).

### Round 346 — Test Anatomy outputs 77–81

Output 77 / source order 26 was repaired and compared at 120 dpi with exact Fall page 25; source code font, indents, blank line and line numbering, body and callout now match closely. Outputs 78–80 / source order 27 were compared with exact page 26 in cumulative order and their source font metrics/indents repaired. Output 81 / source order 28 matches exact page 27 in image composition and crop. Review evidence: [output 77](final-batches/batch-02-round346-test-anatomy-output077-current-review.csv), [outputs 78–80](final-batches/batch-02-round346-test-anatomy-outputs078-080-current-review.csv), [output 81](final-batches/batch-02-round346-test-anatomy-output081-current-review.csv), and [output 77 repair generator](repair_batch02_test_anatomy_slide26_round346.py).

### Historical checkpoint — 2026-12-04 10:19 EST Indianapolis time, superseded by the current checkpoint above

**Historical checkpoint — 2026-12-03 22:58 EST Indianapolis time, superseded by the 2026-12-05 checkpoint above:** Batch 1 is accepted. Batch 2 remains active and unaccepted; the root WIP has 356 slides at live revision `NNErz4ev_xrAwg`. Its fresh Google PDF has 356 pages, 8,876,430 bytes, SHA256 `657cb3df2c8578d91159f4461136a23595520f4b283f53be6e7de7b8abeb58b6`. Round 342 restored Source Sans Pro title/body and Source Code Pro code on outputs 37–41 and reviewed them against exact Fall PDF page 10. Outputs 42–51 were checked on the same current export; output 51 was compared with exact Fall page 16. Round 343 reviewed outputs 52–56 in source/build order and compared output 56 with exact Fall page 17. Round 344 reviewed current-export outputs 57–66 and compared outputs 57 and 66 full-size with exact Fall pages 18 and 21. The connected helper saved the complete PDF and stopped its raster step after page 56; outputs 37–66 and 298 were rendered locally from the verified PDF. The exact current Input Space Keynote was converted via authorized LibreOffice to a 57-page PDF (5,444,570 bytes; SHA256 `2819aef426c9fffb0773b9363211396e10cd86f88157bfa0694b093461646900`); page 37 omits the four values included in decoded All-at-Once chunk `2021847` and the editable WIP, so output 298 still needs a complete Keynote-app PDF or documented source/build exception. Continue current-export follow-up from output 67, source/build-map reconciliation, and final acceptance checks. Batch 3 stays on hold until Batch 1 and Batch 2 are double-checked and Batch 2 passes. Drive file create, rename, and delete were verified on a disposable native Slides file in the project folder; the production WIP was not renamed or moved. See the [R344 map](final-batches/batch-02-round344-test-anatomy-outputs057-066-current-review.csv), [R343 map](final-batches/batch-02-round343-test-anatomy-outputs052-056-current-review.csv), [R342 map](final-batches/batch-02-round342-test-anatomy-outputs037-051-current-review.csv), [R342 font repair generator](repair_batch02_test_anatomy_slide11_fonts.py), the [active diagnostic](final-batches/batch-02-diagnostic.md), and the [ordered plan](../PLAN.md).

### Round 344 — Test Anatomy outputs 57–66 current-export review

Outputs 57–59 were rendered at 120 dpi from the latest 356-page Google PDF and compared in source order with exact Fall PDF pages 18–20. Outputs 60–66 are the seven cumulative states for source slide 22 / Fall page 21; the contact sheet confirms the expected reveal order. Output 57 and final output 66 were compared full-size with their exact source pages. The title/body hierarchy, code panels, arrow and labels fit; no clipping or unintended overlap was found. Native output 57 (`p20`) remains live at the mapped WIP page with six editable page elements and its notes object. See the [10-row R344 map](final-batches/batch-02-round344-test-anatomy-outputs057-066-current-review.csv).

### Round 343 — Test Anatomy outputs 52–56 current-export review

Outputs 52–56 / Test Anatomy source slide 18 / exact Fall PDF page 17 were rendered at 120 dpi from the fresh 356-page Google PDF at revision `NNErz4ev_xrAwg` (8,876,430 bytes; SHA256 `657cb3df2c8578d91159f4461136a23595520f4b283f53be6e7de7b8abeb58b6`). The five cumulative states reveal the three setups/test-double explanation and both Pros sub-bullets in source order. Output 56 was compared full-size with the exact Fall PDF. Editable title/body/code/poster content fits; no clipping or unintended overlap was seen. See the [five-row review map](final-batches/batch-02-round343-test-anatomy-outputs052-056-current-review.csv).

### Round 342 — Test Anatomy outputs 37–51 native font repair and current-export review

Native style readback at revision `NNErz4ev_xrAwg` confirms outputs 37–41 use Source Sans Pro 60 pt for the title, Source Code Pro 23 pt for code, and Source Sans Pro 36 pt for body text. The revision-guarded repair preserves editable text and emphasis. The fresh Google PDF embeds Source Sans Pro and Source Code Pro. Outputs 37–41 were rendered at 120 dpi and reviewed in five-state order against exact Fall page 10; title, code, body, image wash, and state progression fit without clipping. Outputs 42–51 were also rendered from this current PDF and checked in order; output 51 was compared full-size against exact Fall page 16. See the [15-row review map](final-batches/batch-02-round342-test-anatomy-outputs037-051-current-review.csv) and [repair generator](repair_batch02_test_anatomy_slide11_fonts.py).

### Round 341 — current Input Space Keynote PDF limitation for output 298

Authorized LibreOffice conversion of `slides/04-408st-input-space-partitioning.key` produced a 57-page PDF (5,444,570 bytes; SHA256 `2819aef426c9fffb0773b9363211396e10cd86f88157bfa0694b093461646900`) under ignored `out/.build/batch-02/round341-inputspace-keynote-pdf/`. Comparing its page 37 with the current Google WIP output 298 shows that the PDF renders the 3×5 table but omits the four examples. Decoded source object `1354112` and the one All-at-Once build chunk `2021847` include scalene `(3,4,5)`, isosceles `(3,3,4)`, equilateral `(3,3,3)`, and impossible `(-1,0,12)`, matching the editable WIP. This current-source LibreOffice PDF does not render the animated build content and therefore does not provide the needed exact visual reference. Keep the complete Keynote-app export request in [MANUALLYCONVERT.md](../MANUALLYCONVERT.md); preserve the editable WIP values and document the visual-reference limitation until that export is available.

### Round 340 — generated source-deck divider verification

The two generated divider rows are outputs 1 (`p1`, `03-408st-Test-Anatomy.key`) and 108 (`p40`, `04-408st-input-space-partitioning.key`). Native readback confirms the exact filename and following topic, centered Arial 24 pt bold filename text and centered Arial 28 pt regular topic. Fresh Google PDF pages 1 and 108 were rendered at 120 dpi; sampled background pixels are RGB(255,242,204), exactly `#FFF2CC`. Both lines remain editable and unclipped. The tracked divider builder emits explicit `a:prstGeom prst="rect"` geometry for each text box. Evidence: [Round 340 divider map](final-batches/batch-02-round340-divider-review.csv).

### Round 339 lesson — preserve the actual cumulative build-state boundaries

When repairing duplicated static builds, use a fresh native read for each text object and derive each valid paragraph range from that state's actual text length. Shared object names do not mean identical content length: outputs 31–35 progressively expose dictionary paragraphs, and the `(2)` marker belongs only in output 35, where the second entry first appears. Guard the request batch with the live revision. If Google rejects a range at the terminal boundary, confirm that the revision is unchanged, correct the index, and retry; the rejected batch did not partially apply. Read the edited text and paragraph styles back, export the whole Google deck once, then render only the affected pages locally from the saved complete PDF if the helper's bulk raster step fails. Keep the states editable and in source order; record any small remaining color differences rather than flattening good text.

### Round 333 lesson — use the exported PDF to confirm font fallback and paired transforms

Native readback showed Menlo after the R330 output 29 repair, but the Google PDF embedded Times New Roman. A fresh export exposed that mismatch. Switching only the editable code runs to Source Code Pro produced a Google PDF that embeds Source Code Pro and preserved the source-like line layout. For output 30, the translucent panel and code were separate elements; rotating only the text or only the panel would leave a visible mismatch. Read both object transforms, rotate each around its own existing center by the same measured angle, then inspect a fresh Google PDF against the exact source. Output 30's text remains editable; the source's Menlo versus Google's Arial is documented as a font difference. The tracked [R333 generator](repair_batch02_test_anatomy_round333.py) records the revision-guarded requests and resulting revision.

### Round 325 lesson — keep blank code lines numbered and confirm text indices

Google Slides does not emit a numbered marker for a paragraph containing only whitespace. On outputs 19–20, a zero-width space inserted before the blank paragraph's terminator kept the code visually blank while making the numbered list render marker 5. Derive the insertion index from current native text readback, then immediately read the code string back and verify surrounding identifiers; a wrong index can silently insert the character into an adjacent identifier. Keep this insertion as a small, revision-guarded request and export a fresh Google PDF before marking it complete. For caption wraps, read back the font and transform, widen only the editable text frame, and inspect the rendered page: the original 0.52 transform still wrapped 14 pt Source Sans Pro, so the frame was increased to 0.8. `indentFirstLine` was raised while retaining `indentStart` to move list markers inside the dashed code panel without shifting code text. The final PDF shows source-order markers 1–12, one-line labels, the correct build visibility, and no clipping. See the [R325 review map](final-batches/batch-02-round325-test-anatomy-outputs019-020-current-review.csv) and its three revision-specific scripts.

### Round 324 lesson — repair imported code slides without flattening

For Google-import font substitution, restore the source font family and point size before changing geometry. Here the title needed Source Sans Pro 60 pt, code needed Source Code Pro 18 pt, and captions needed Source Sans Pro 14 pt. Read paragraph marker formatting separately from text runs: the intentional blank code paragraph still carries a numbered marker even though it has no visible text. Restore every marker, including that blank-line marker, and compare code indentation in a fresh Google PDF because monospaced spacing can shift after import. Widen editable caption frames only enough to preserve the source's one-line captions. Verify each cumulative static build in order and inspect the full final state; retain editable text and diagram shapes whenever they render correctly. The tracked generator separates font styling, visual geometry, and blank-line marker repair. Its visual repair phase inserts code spaces and is one-time; do not rerun it on a deck already repaired by that phase.

### Round 323 lesson — restore font family without changing source sizes

The exact Fall PDF uses Source Sans Pro for the Game Plan title and body. Google import changed the family to Arial while preserving point sizes, making lines visibly wider. Read back the runs and source PDF font family before adjusting size or text-box geometry. Restoring Source Sans Pro on the five states brought the source widths and wraps back into alignment; reapply exact bold/underline ranges after font-family updates because a family change can normalize inline emphasis. Keep all five native states and their build order intact. Verify them in a fresh Google PDF against the exact source page.

### Round 322 lesson — generate a precise source view when the course PDF predates its Keynote

The Fall Test Anatomy PDF has 37 pages, while the exact current Keynote converts through authorized LibreOffice to 38 pages; the latter reveals current source slide 6 at page 6, which Fall lacks. LibreOffice font/build rendering differs on other pages, so use the Fall PDF wherever it covers the source and the current-Keynote PDF only for this missing page. For Google export, the Slides render helper initially received an unmounted `file_uri` from `include_base64:false`; its bounded compatibility path with `include_base64:true` materialized the connected PDF. The helper’s all-pages raster stage timed out after the PDF was safely written, leaving partial images. Check PDF page count/hash with local tools, then render only the required page ranges from that saved PDF instead of repeating the Drive export. Never use `curl` or another network downloader. The focused page comparison caught output 21’s quote wrap; its native editable text was repaired to the exact seven-line source layout and read back before the fresh export was visually checked.

### Round 312 lessons — repair live native objects, then verify the export

- Inspect the exact current Google PDF and exact-revision source side by side at page scale before changing a slide. A contact sheet is for screening, not acceptance.
- For text-import drift, first fix editable object geometry, font, explicit line breaks, alignment, and z-order in the live native deck. For the output 45 tilted callout, a native text shape retained the three exact source lines, 34 pt Arial, and a readable source-like angle and placement without flattening the panel or neighboring content.
- A short display such as `fontSize` alone does not establish visual equivalence. Read back the text content, style, object transform, and placement, then export a fresh Google PDF and inspect the affected page at full size.
- For meaningful Keynote builds, map each static output to its source slide and state. Compare the sequence in order and ensure every meaningful reveal appears once; outputs 47–51 retained Setup, Run, Check, and Clean up progression.
- Keep the native WIP as the live repair surface for visual/import differences. Use a local PPTX rebuild only when source content, build states, or structure needs changing or when import proves a local repair is necessary.
- After review evidence is recorded in tracked maps and diagnostics, keep Google exports, render PNGs, and scratch PPTX files under ignored `out/.build/` and inside the project workspace until explicitly approved cleanup. For this project, never create or generate any file outside `/home/antoniob/git/cs408` or its descendants—not even a temporary file in `/tmp`; this includes `/var/tmp` and home directories. Preserve all tracked scripts, source/build maps, and review records; regenerate scratch artifacts from source and connected Drive only when needed. Older `.build` paths in this runbook are historical provenance, not expected local files.
## Workspace-only files and cleanup

During ordinary work, do not delete any files, including temporary, failed, superseded, or generated files. File removal belongs only to a separate, explicitly requested cleanup. First measure the project and scratch directories; check candidate files are ignored, unreferenced, and safe to remove; then create an exact-path manifest with reasons. Present the manifest and do not remove files at this stage. Preparing a list is not removal approval. Wait for separate, explicit user approval, and remove only the exact approved paths. Use one narrowly scoped removal action at a time. Verify every manifest path is absent and no unlisted path was removed; preserve the manifest and ledger. Check project size, free space, `git status`, and `git diff --check` after approved cleanup. Preserve source/course assets, tracked maps/scripts, review records, and Drive decks. Historical `.build` paths remain provenance and do not imply that local artifacts must be deleted.

### 2026-12-06 cleanup — completed after user approval

The user approved deleting every file in the exact file-path list. The [cleanup ledger](final-batches/cleanup-candidate-ledger-2026-12-06.csv) identifies the six ignored scratch roots and their recorded byte/file totals; the [file-path manifest](final-batches/cleanup-candidate-file-paths-2026-12-06.txt) preserves each of the 1,844 exact paths. A pre-delete check confirmed the manifest exactly matched the files under those six roots. The 1,844 files (713,310,453 bytes, about 680 MiB) were removed. A separate post-delete check confirmed every listed path is gone and no unlisted file remains in those roots; the six now-empty directories were left in place because the approved list covered files. The ignored `.build` tree decreased from 5,828,096 KB (about 5.6 GiB) to 4.9 GiB. `df -h` and Git checks were run; `git diff --check` passed. No source/course files, tracked conversion assets, or Drive decks were removed.

Preserved the documented Round 325–327 output 19/20 comparison evidence, recent Batch 2 Round 444–446 closeout artifacts, active Batch 3 output 204 review workspace, current Batch 14–16 API PDF baselines, and all referenced source/component files. The referenced Batch 13 `direct-pptx-test` folder was not touched. The manifest is an audit record of removed paths, not a list of files still awaiting deletion.

### 2026-12-09 cleanup — completed after explicit user approval

The [exact-path manifest](final-batches/cleanup-candidate-file-paths-2026-12-09.txt) and [ledger](final-batches/cleanup-candidate-ledger-2026-12-09.csv) were prepared before deletion. After the user explicitly instructed deletion, all 14,042 unique listed ignored scratch files (3,460,301,256 bytes) were removed. Pre-delete validation found every path present and no `/tmp` entries; post-delete validation found zero listed files remaining, with no unlisted path removed. The manifest and ledger remain preserved. `du -sh out/.build` reports 2.4G. No source/course files or Drive decks were removed.

### Round 324 cleanup lesson

Once the ten-row current-review map, native readback details, source/PDF hashes, and diagnostic are durable, render PNGs and contact sheets are disposable. Preserve the final complete Google PDF under `out/.build/` when it is the current reviewed export; intermediate PDFs from before the last repair, extracted XML/HTML, and generated color maps can be regenerated and may be removed after confirming no active script depends on them. Delete those classes in separate, narrowly scoped commands, not together with inventory or documentation edits. Never remove the entire `.build` tree when it contains the final verified export or any output still being compared. Leave source/course assets outside `.build` untouched.

For Batch 2 Round 324, the review PDF is `out/.build/batch-02/round324-slide04-verified/presentation.pdf` (8,876,191 bytes; SHA256 `819d178c0fecf778148599945fa32e103b9c5e2f8cb4efb4834cd690b1edb5b0`). The user explicitly started cleanup at about 19:04 Indianapolis time on 2026-12-03. That cleanup removed the documented obsolete scratch files and empty directories, reducing `.build` to 8.5 MB at completion. Later R325–327 review passes regenerated fresh ignored PDFs, PNGs, and helper request JSON under `out/.build/batch-02/round325-output19-review/`, `round326-output19-review/`, and `round327-output19-review/`; these came after cleanup and contain the current page-19/20 comparison evidence. All original source PDFs and Keynotes were intact at cleanup completion. For future cleanup, wait for the user to start it, then inventory and record candidates, use separate scoped removals, verify files/disk/Git, and tell the user when done. The roughly 15-minute duration is indicative, not a hard cutoff.

## Round 310 — Test Anatomy source slide 1 / output 2 repair

Round 310 split the editable headline from its source-colored rectangle after finding that Google’s imported text box rendered 350.39 pt high versus the 182 pt exact-source panel. A fresh PDF showed the 3-line headline now fits the panel. Native readback confirms the fill rectangle and headline are separate editable objects with centered text and 104% line spacing. The lower banner had been covered by the imported image; native z-order now matches source. Its title is editable Bebas Neue with explicit 97 pt caps and 78 pt small-cap letters, matching the source bbox height to within 0.4 pt. The width is about 2% narrower than the Fall PDF and is recorded as a low-impact visual exception. A current 356-page PDF at revision `sTPlwCN5ZubEPA` (8,875,051 bytes, SHA256 `4fda58e00aaabe7e017f1a0bcd61e577f40380fcf7044ce9c149af2118699eae`) was rendered at 150 dpi for comparison with exact Fall PDF page 1. See the [Round 310 review map](final-batches/batch-02-round310-test-anatomy-slide01-current-review.csv) and [diagnostic](final-batches/batch-02-diagnostic.md#round-310--output-2--test-anatomy-source-slide-1-repair-and-review).

## Round 309 — current-export screen outputs 1–267

The current 356-page Google PDF at WIP revision `H2Ce-u2B9Z-R4A` (SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) was paired with the available Fall PDFs for Test Anatomy and Input Space and screened page by page in 34 contact sheets. Outputs 1–267 show the expected content and build progression; no new obvious clipping, overlap, or missing-content issue was seen at contact-sheet scale. The complete native presentation readback confirms 356 slides and exactly 9 pt across all 1,441 speaker-note text runs, with a note body on every slide. This is a current-export screening pass, not Batch 2 acceptance: full-size follow-up, live source/build-map reconciliation, divider native-style checks, and documented exception disposition remain open. Output 298 still awaits the requested complete Keynote PDF for exact-revision comparison. At the time of Round 309, Batch 3 work was held pending Batch 2 acceptance; the later 2026-12-05 direction permits local preparation while preserving acceptance order. See the [267-row Round 309 current-export review map](final-batches/batch-02-round309-outputs001-267-current-export-screen.csv).

## Round 308 — Input Space slides 53–57, outputs 328–356

Outputs 328–356 were rendered in source order, with full-size comparison of the final states against exact Fall PDF pages 48–52. Seven BCC states, five ECC states, eight comparison-graph states, three Recap states, and six final recap states match their decoded Keynote build sequences. The diagram pictures remain limited to their source regions; labels, text, bullets, formulas and connectors remain editable where practical. Current native readback confirms all 29 note bodies at 9 pt. No clipping or unintended overlap. See the [Round 308 current-WIP review map](final-batches/batch-02-round308-inputspace-slides53-57-current-review.csv).

## Round 307 — Input Space slides 51–52, outputs 320–327

Output 320 matches exact Fall page 46. Outputs 321–327 match the seven ordered Keynote states for source slide 52 / Fall page 47, ending with constraints, weights and higher-order coverage. Current native readback confirms the table/text/markers and 9 pt notes; all items remain editable, with no clipping. See the [Round 307 current-WIP review map](final-batches/batch-02-round307-inputspace-slides51-52-current-review.csv).

## Round 306 — Input Space slide 50, outputs 314–319

The six Pairwise Coverage builds preserve decoded source order and end at the exact Fall page 45 state. Text, progressive bullet markers and citation remain native; every note is 9 pt. See the [Round 306 current-WIP review map](final-batches/batch-02-round306-inputspace-slide50-current-review.csv).

## Round 305 — Input Space slides 48–49, outputs 310–313

Outputs 310–312 preserve the three All Combinations states; output 313 matches the formula and table on exact Fall page 44. Live outline positions 310–313 and native IDs were read back at the current revision. The final formula and table are editable, and all notes are 9 pt. See the [Round 305 current-WIP review map](final-batches/batch-02-round305-inputspace-slides48-49-current-review.csv).

## Live-position verification lesson

After adding slides, a historical WIP page number may be stale even when a source/output ordinal has not changed. Before rendering or recording a review, use the live presentation outline and current source/build map to resolve the native slide ID and current WIP position, then confirm that position in the fresh Google PDF. Keep historical position references labeled with their revision; never treat them as current page numbers.

## Round 304 — Input Space source slides 43 and 47, outputs 303–309 (current-WIP visual double-check passed)

Current Google PDF page 303 was rendered at 120 dpi and compared with exact Fall page 41. Its prompt, code, rotated banner, and 3×9 table match the source; the intentional banner overlay appears in both. Outputs 304–309 were rendered at 120 dpi and compared in cumulative order with decoded Keynote chunks and exact Fall PDF page 42. Six meaningful states are produced from seven chunks; chunks 6 and 7 reveal the same completed final paragraph. The source’s repeated `p2` label is preserved. No clipping or overlap was found. Native readbacks at revision `H2Ce-u2B9Z-R4A` confirm editable text/table and 9 pt notes, with no full-slide fallback. See [Round 304 review map](final-batches/batch-02-round304-inputspace-slides43-47-current-review.csv).

## Round 303 — Input Space source slides 40–42, outputs 300–302 (current-WIP visual double-check passed)

The current Google PDF pages 300–302 were rendered at 120 dpi and compared in source order with exact Fall PDF pages 38–40 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Output 300 / `p78` shows the prompt and code; output 301 / `p79` adds the combining question and two native 2×4 tables; output 302 / `p80` expands the price table to 2×9. Current native readbacks confirm editable text and tables with 9 pt notes and no full-slide image fallback. All content and sequence match, with no clipping or overlap. The lower price table at output 302 is 49.14 pt wider and shifted left by the same amount to preserve its right edge and prevent import wrapping/clipping; this tracked editable adjustment is the sole visual geometry exception for the group. See the [three-row current-WIP review map](final-batches/batch-02-round303-inputspace-slides40-42-current-review.csv) and [repair generator](repair_batch02_round154_slide40_native.py).

## Round 302 — Input Space source slide 38, output 299 (current-WIP visual double-check passed)

Current Google PDF page 299 was rendered at 150 dpi and compared with exact Fall PDF page 37 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The seven ordered examples, title, logos, list spacing and wraps match; no clipping or overlap was found. Native readback of `p77` at revision `H2Ce-u2B9Z-R4A` confirms 12 page elements, editable text, the two source logo pictures, and 9 pt speaker notes; no full-slide fallback. No repair required. See [Round 302 review map](final-batches/batch-02-round302-inputspace-slide38-current-review.csv).

## Round 301 — Input Space source slide 35, outputs 295–297 (current-WIP visual double-check passed)

Current Google PDF pages 295–297 were rendered at 150 dpi and compared with exact Fall PDF page 35 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and decoded Keynote build order. Output 295 / `p75` retains the table-only state; 296 / `b2r148s2_slide` adds the question; 297 / `b2r148s3_slide` adds the answer. The cumulative sequence, text, title/logos, code, table geometry, and layout match. No clipping, overlap, or repair need was found. Native readback of output 297 at revision `H2Ce-u2B9Z-R4A` confirms editable title/code/list/table and two source pictures, plus 9 pt notes. See [Round 301 review map](final-batches/batch-02-round301-inputspace-slide35-current-review.csv). Continue at output 298 / source page 36.

## Round 300 — Input Space source slide 34, outputs 285–294 (current-WIP visual double-check passed)

The ten outputs were rendered from the current 356-page Google PDF at revision `H2Ce-u2B9Z-R4A` (8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) and compared in cumulative order with exact Fall PDF page 34 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`) and decoded Keynote chunks. Output 285 is state 1/10; outputs 286–291 add the four-block paragraph and X/Y/Z partitions followed by Steps 2–3; outputs 292–294 progressively reveal the native table header, first row, and representative-value row. Native slide IDs are `p74` and `b2r147s02slide`–`b2r147s10slide`. The source/build order, text emphasis, layout, and table progression match; no clipping or overlap was found. Native readback at revision `H2Ce-u2B9Z-R4A` confirms output 294 has two editable text boxes, three source pictures, one native 3-row table (six top-level elements), and 9 pt speaker notes. No repair was required. See the [10-row current-WIP review map](final-batches/batch-02-round300-inputspace-slide34-current-review.csv).

## Round 299 — Input Space source slides 32–33, outputs 275–284 (current-WIP visual double-check passed)

Outputs 275–284 were rendered from the fresh current Google PDF at revision `H2Ce-u2B9Z-R4A` (356 pages, 8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`) and compared in source/build order with exact Fall PDF pages 32 and 33 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). Output 275 / `p72` is the single static All-at-Once Triangle Example; the three recorded chunks compose the poster/movie content and do not require additional reveal states. Outputs 276–284 / `p73`, `r146slide2`–`r146slide9` are nine cumulative paragraph states: Step 1, three-block heading and X/Y/Z partitions, four-block refinement heading and X/Y/Z partitions. The visual review confirms text order, title/logos, code panel, emphasis, wraps, and page fit; no clipping or overlap was found. Native readback of final state `r146slide9` confirms editable title/body and source picture objects, five top-level elements, and 9 pt speaker notes. No repair was required. See the [10-row current-WIP review map](final-batches/batch-02-round299-inputspace-slides32-33-current-review.csv).

## Round 298 — source-calibrated native bullet marker correction (outputs 268–274)

Native readback on output 274 (`r140s7`) confirms title/body/list/blue-rule plus seven white mask rectangles and seven black ellipse markers, 17 top-level editable page elements total, no full-slide image, and 9 pt notes. A first version used `2134/1280` px/pt from the rendered PNG width but the Google page is 1024 pt wide. This placed the marker overlays outside their target. Use `2134/1024 = 2.083984375` px/pt (and confirm the page-size ratio from the PDF metadata) for rendered-to-native geometry. The old 56 overlay objects were deleted, then the seven states were rebuilt with precisely measured source marker positions, masks above the native body, and dots above masks. The fresh connected Google export is a 356-page PDF, 8,875,101 bytes, SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`; despite the helper’s bulk raster failure, the full PDF was retained and pages 268–274 were rendered directly at 150 dpi. They were inspected against exact Fall PDF page 31, source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`, and decoded chunk order. All seven source/build states now pass. See [Round 298 review map](final-batches/batch-02-round298-inputspace-slide31-current-review.csv) and [tracked generator](repair_batch02_inputspace_slide31_bullet_markers.py).


## Round 296 — Input Space source slide 29, output 260

Google import had reduced the editable body from source PPTX 36 pt to 32 pt and dropped its bold runs. The first native repair restored 36 pt and emphasis, but a 125% line-spacing setting pushed later paragraphs into the native table. Round 296 re-rendered after each change. Final native body uses 104.1667% line spacing, `indentStart` 21.2803/37.2795 pt, `indentFirstLine` 16.6/36.6 pt, and the body frame translated up 86614 EMU (6.82 pt). This matches exact PDF page 29 at 150 dpi, including all paragraph wraps and text bounding-box x/y positions. Source bold blue emphasis, underlined bold labels, and `types` emphasis are restored as native text; the native 4×5 table remains editable. Native `p69` has 4 top-level elements, zero images, and 9 pt notes. Fresh connected Google PDF revision `OKuhxARAFD3DBg`: 356 pages, 8,871,185 bytes, SHA256 `d85e16114ecae4667ef7d263451420ceec0acbbb8826c0fc360b2f170d7835f3`. The bounded inline fetch recovery materialized the PDF; bulk rasterization failed, and page 260 was rendered locally from the saved export. See the [one-row review map](final-batches/batch-02-round296-inputspace-slide29-current-review.csv) and [repair generator](repair_batch02_inputspace_slide29_native.py). Continue at outputs 261–267 / source slide 30 / Fall PDF page 30.

## Round 295 — Input Space source slide 28, outputs 256–259

The 356-slide current WIP at revision `ihgjNUdKSyVtaA` was re-read and outputs 256–259 were visually double-checked against exact Fall PDF page 28 (source SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The fresh Google PDF is 356 pages, 8,871,142 bytes, SHA256 `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`. Native IDs `r194o256`–`r194o258` and `p68` are in source order. The four states show cumulative body content and then the editable final table; readback found 3/3/3/4 top-level elements and zero images. The PDF pages were rendered at 150 dpi. All four matched the source/build sequence without text/layout mismatch, clipping, or overlap. See the [Round 295 map](final-batches/batch-02-round295-inputspace-slide28-current-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Continue at output 260 / source slide 29 / Fall PDF page 29.

## Round 294 — Input Space slides 26–27 body geometry and wrap repair

Round 293 corrected the left body starts on output 254 but did not fix line wraps: decreasing `indentStart` alone widened the usable text region. On outputs 254–255 / native `p67` and `r193o255`, compare both glyph bounding-box starts and right-edge wraps against the exact PDF using `pdftotext -bbox`. Round 294 sets source-calibrated `indentStart` plus a 42 pt `indentEnd` on all six paragraphs while preserving `indentFirstLine`, list markers, text, emphasis, diagrams, notes, and order. The fresh Google PDF at revision `ihgjNUdKSyVtaA` is 356 pages, 8,871,142 bytes, SHA256 `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`. Both affected pages were rendered at 150 dpi and compared with exact Fall PDF pages 26–27; body starts and wraps match. The connected exporter saved the complete PDF but stopped during bulk rasterization; local focused renders from that PDF are valid review evidence. The tracked [repair generator](repair_batch02_inputspace_slide26_27_bullet_geometry.py) and [two-row review map](final-batches/batch-02-round294-inputspace-slides26-27-current-review.csv) record the work. Round 295 later reviewed outputs 256–259; next is output 260 / source slide 29 / Fall page 29.

## Historical Round 293 — Input Space slide 26 interim bullet-indent repair (superseded by Round 294)

The first R293 pass aligned paragraph-body starts but left wraps incorrect because it changed `indentStart` without setting the source-calibrated right indent. Round 294 supersedes the visual-pass claim below and corrects outputs 254–255. On current WIP output 254 / native `p67`, native text formatting showed that bullets were already source-aligned but paragraph bodies were shifted right. Use exact PDF text bounding boxes (`pdftotext -bbox`) to distinguish marker x positions from body-text starts before changing a bullet layout. Here, source/current body starts were 90/105.4 pt for the first item and 106/125.3 pt for nested items; marker starts were already 66/67 and 86/87 pt. The revision-guarded [repair generator](repair_batch02_inputspace_slide26_bullet_indent.py) reduced only `indentStart` and preserved `indentFirstLine`, list markers, all text runs, emphasis, notes, and slide structure. Native readback confirmed 21.2803/37.2795/37.2795 pt body indents and the unchanged first-line indents. The fresh Google export at revision `qsClQdTVAOU8Ew` has 356 pages, 8,871,147 bytes, SHA256 `90e647c145901595f3f44e10044172db9d3300716766b73d6bc058e274992e34`. Page 254 was rendered locally at 150 dpi after the helper's full-deck raster pass stopped and visually compared with exact Fall PDF page 26. Body starts now align at 90/106 pt; focused review passes. Current evidence is in the [Round 293 review map](final-batches/batch-02-round293-inputspace-slide26-current-review.csv).

The visual exception record remains: source white-outline text effects and rough hand-drawn diagram strokes are not fully reproduced by Google import; keep the text and diagram editable and describe the readable/vector approximation explicitly. At the time of this dated Round 294 record, Batch 3 local work was held until Batch 2 acceptance. That sequencing was superseded by the user's 2026-12-05 direction to continue Batch 3 local preparation while keeping full-batch acceptance in numerical order. The accepted Batch 1 deck has now been rechecked: fresh Drive metadata and native readback match its accepted project-root file, 272-slide count, and exact accepted revision, so its recorded 272-page visual review still applies. Full Batch 3 upload and acceptance remain sequenced after Batch 2 passes its current-WIP visual double-check and acceptance gate; local preparation proceeds under the later 2026-12-05 direction.

## Historical Round 292 — Input Space source slide 25, output 253 (focused review passed; superseded by later WIP revisions)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 292 reviewed output 253 / Input Space source slide 25 / exact Fall PDF page 25 in the existing 356-slide native WIP. The fresh Google PDF at revision `ageLQzevTijbbg` has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. Output 253 / native `p66` was rendered at 150 dpi and compared with exact Fall PDF page 25 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The static slide content, editable text, rotated question callout, four partition labels, diagram, and 19 editable arrowheads pass focused review. Native readback confirms 37 top-level elements, zero image fallbacks, the 19 native arrowhead shapes, and 9 pt speaker notes. Two import-specific text-effect approximations remain: editable dark-gray/black text for source white-outline effects on “Black Box / SUT” and “one.” They remain visible and editable. Continue at output 254 / source order 26 / exact Fall PDF page 26. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Native readback confirms slide `p66` at position 253 with 37 top-level elements, no images, 19 editable arrowhead triangles from the Round 191 repair, and 9 pt speaker notes. The import-specific white-outline approximations on editable “Black Box / SUT” and “one” remain documented. The [current review map](final-batches/batch-02-round292-inputspace-slide25-current-review.csv) records the Google export and exact source evidence. Continue at output 254 / source order 26 / exact Fall page 26.

## Historical Round 291 — Input Space source slide 24, outputs 251–252 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 291 repaired and reviewed outputs 251–252 / Input Space source slide 24 / exact Fall PDF page 24 in the existing 356-slide native WIP. Output 251 is build state 1/2 and was compared with the R129 pilot state; output 252 is state 2/2 and was compared with the exact Fall source. The repair restored and resized editable Source Sans Pro callout text and added the missing editable Goal card and text to output 252. Native readback confirms the restored text and 9 pt notes. The fresh Google PDF has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`; the current native revision is `ageLQzevTijbbg`. Both output pages were rendered at 150 dpi and visually reviewed in build order. Round 292 later reviewed output 253; Round 293 then repaired and reviewed output 254. Output 255 / source order 27 / exact Fall PDF page 27 is now next. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Output 251 / native `p64` is build state 1/2 and was checked against the first-state R129 pilot. Output 252 / native `p65` is build state 2/2 and was checked against exact Fall PDF page 24. Native readback confirms editable Source Sans Pro callout text and the restored native Goal card/text on output 252; both slides have 9 pt notes. The fresh 356-page Google PDF is 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. See the [two-row review map](final-batches/batch-02-round291-inputspace-slide24-current-review.csv), [source/build map](final-batches/batch-02-expanded-slide-map.csv), and [native repair generator](repair_batch02_inputspace_slide24_native.py). Round 292 later reviewed output 253; the current next review is output 254 / source order 26 / exact Fall page 26.

## Historical Round 290 — Input Space source slide 23, output 250 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 290 repaired and reviewed output 250 / Input Space source order 23 / exact Fall PDF page 23 in the existing 356-slide native WIP. Google import rendered the source's 19 curved arrow paths incorrectly and omitted their arrowheads. The repair hides native paths p63_i862–p63_i880 and adds a transparent source-derived overlay containing only the 19 strokes and 19 arrowheads. Text, labels, the four class partitions, nodes, and black-box panel remain editable. Native readback at revision `xVPiRmLXQhWbGA` confirms all 19 paths hidden and the overlay layered above the panel, below its text and the native diagram group. The fresh Google PDF has 356 pages, 8,870,826 bytes, SHA256 `2bce8c9088a9b1fd6573370dfb014cc5a80f9d81c39446101a8e04553ad3b79e`. The helper saved the complete PDF but failed during bulk rasterization; output 250 was rendered locally at 150 dpi and compared with exact Fall PDF page 23. The documented exception remains the imported white-outline effect on “one”; its text remains editable and readable. Round 291 later reviewed outputs 251–252; continue at output 253 / source order 25 / exact Fall page 25. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the all-slide 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The approved usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged. Evidence: [one-row review map](final-batches/batch-02-round290-inputspace-slide23-current-review.csv), [updated 356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and [tracked native arrow-overlay generator](repair_batch02_inputspace_slide23_arrows.py).

Native readback confirms `p63` at position 250, 19 hidden malformed arrow paths (`p63_i862`–`p63_i880`), and the 960 × 270 pt transparent image at top-level index 3, above the black-box panel but below the box text and native diagram group. Speaker notes remain 9 pt. The repair does not replace text or nodes with pixels.

The Google export helper saved the complete 356-page PDF, 8,870,826 bytes, SHA256 `2bce8c9088a9b1fd6573370dfb014cc5a80f9d81c39446101a8e04553ad3b79e`, but stopped during bulk rasterization. The affected Google PDF page was rendered locally at 150 dpi and inspected against exact Fall PDF page 23 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). No additional export or shell/network download was used. The focused page review passes. Round 291 later reviewed outputs 251–252; the current next review is output 253 / source order 25 / exact Fall page 25.

## Historical Round 289 — Input Space source slide 22, outputs 240–249 (focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 289 repaired and reviewed outputs 240–249 / Input Space source slide 22 in the existing 356-slide native WIP. Google import had changed 23 source arrow paths into unusable geometry; the repair hides those paths natively and adds a transparent exact-Fall-PDF overlay containing only the 23 curved/straight strokes and 23 arrowheads. Diagram nodes, text, partitions, labels, and panel remain editable. Native readback for all ten states at revision `5DC8m9Ccqq2VFA` confirms 23 hidden paths and the correctly layered overlay per state. The fresh Google PDF has 356 pages, 8,825,496 bytes, SHA256 `e4d281a0f34224c0ba21eaca634e74487552e92a47b86b166e538e5b2db79a1e`. All ten pages were inspected at 150 dpi in cumulative order; output 249 was compared with exact Fall PDF page 22. The helper saved the complete PDF, but its full-deck raster stage stopped; the ten review pages were rendered locally from that saved PDF. See the 10-row Round 289 review map and the current 356-row source/build map. Round 290 later reviewed output 250 and Round 291 reviewed outputs 251–252; output 253 / source order 25 / exact Fall page 25 is the current next review. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval is pending and no 404 is open. The usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged.

The Google importer turned the source's 23 paths into malformed custom shapes. Native `updateShapeProperties` can target nested group children directly. Round 289 set `outline.propertyState=NOT_RENDERED` on those 23 shapes per state and layered a transparent image containing only the exact Fall page 22 arrow strokes and heads at source geometry. The SVG selection validated 23 strokes and 23 heads; all other diagram objects remain native. One image was positioned immediately after the box panel and before editable labels, text, and nodes. Readback confirms this order and all 23 hidden paths across outputs 240–249.

The fresh Google PDF at revision `5DC8m9Ccqq2VFA` is 356 pages, 8,825,496 bytes, SHA256 `e4d281a0f34224c0ba21eaca634e74487552e92a47b86b166e538e5b2db79a1e`. The helper saved it before its all-pages `pdftoppm` phase failed; the ten affected pages were rendered locally at 150 dpi. All ten states were reviewed in order and final output 249 compared with exact Fall PDF page 22. See the [Round 289 review map](final-batches/batch-02-round289-inputspace-slide22-current-review.csv), [native repair generator](repair_batch02_inputspace_slide22_arrows.py), and [updated source/build map](final-batches/batch-02-expanded-slide-map.csv). Round 290 later completed focused review of output 250. Continue at output 251; full Batch 2 review and acceptance remain open.

## Round 288 — Input Space source slides 18–21, outputs 225–239 (focused review passed)

The final Google export at revision `2mumkrZu10ORxg` has 356 pages, is 8,309,754 bytes, and has SHA256 `3b2a09fbf9e35d8ba6e6f503380ecb69a49d813afd944832e5c173393002c56e`. Output 225 / source 18 / exact Fall page 18 and output 232 / source 20 / exact Fall page 20 pass focused comparison. Outputs 226–231 / source 19 are six cumulative states. The repair removed imported native bullets, restored source-measured paragraph indents, and added editable ellipse markers; text and table content remain editable. Native readback found an unintended bullet on output 231's formula paragraph. It was removed in a revision-guarded write, and current readback confirms all six body paragraphs lack bullet formatting, five editable markers remain, the formula is preserved, and notes are 9 pt. The fresh PDF pages 226–231 were reviewed in order; output 231 was compared with exact Fall page 19. Outputs 233–239 / source 21 were reviewed in cumulative order, and output 239 was compared with exact Fall page 21. The 15-row [review map](final-batches/batch-02-round288-inputspace-slides18-21-current-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record the result. The [tracked repair generator](repair_batch02_inputspace_slide19_bullets_native.py) is a one-time request set and must not be rerun against the repaired slides. Continue at output 240. Output 298 still needs exact-revision source comparison; Batch 2 remains unaccepted.

## Historical Round 287 — Input Space source slide 17, outputs 217–224 (focused review passed)

The eight outputs were rendered from the fresh Google export at 120 dpi and inspected in cumulative source-build order. Output 224 matches exact Fall PDF page 17 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Native readback at revision `EWkPaIvan8PFWA` confirms the 356-slide WIP and repaired output 217 picture `r182o217_portrait_repaired` with 9 pt notes. The earlier native picture object did not paint in the Google PDF; an attempted `BRING_TO_FRONT` request did not change it. Recreating the same editable picture from a fresh Slides image reference at its original frame restored it in the export. All states now show the portrait, the signature begins at state 2, the table builds through state 7, and the final Key Idea appears in state 8. The pale-blue static panel overlaps body text in the source as well, so the overlap is preserved. See the [eight-row review map](final-batches/batch-02-round287-inputspace-slide17-current-review.csv), [native request generator](repair_batch02_inputspace_slide17_output217_portrait_native.py), and [source/build map](final-batches/batch-02-expanded-slide-map.csv). The focused group passes; Batch 2 remains unaccepted. Next is output 225.


## Historical Round 286 — Input Space source slide 16, outputs 212–216 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide16_native.py) repaired output 216 in place, preserving the photo and Key Idea text as editable native objects. Readback at revision `000Uwi0PTRs3rw` confirms 356 slides, picture `p56_i633` crop/transform, 36 pt text in `p56_i637`, and 9 pt notes. The fresh Google PDF has 356 pages, 8,291,859 bytes, SHA256 `3377e7083f93be2017552cab6584d71ced044075a12cd8ed407211868baeb757`. The fresh PDF's pages 212–216 were rendered at 150 dpi and inspected in cumulative order against exact Fall PDF page 16 and decoded build order. All five states pass focused review; output 216's source-aligned portrait crop and three-line callout pass. The existing editable table-width redistribution remains documented. See the [five-row review map](final-batches/batch-02-round286-inputspace-slide16-current-review.csv). At this checkpoint, output 217 was next; Round 287 later reviewed outputs 217–224, and output 225 is now next. Batch 2 remains unaccepted.

## Historical Round 284 — Input Space source slide 15, outputs 210–211

Outputs 210–211 are the two cumulative states for `04-408st-input-space-partitioning.key`, source order 15 / exact Fall PDF page 15. Native readback at current revision `JXFwTOq9372CFw` confirms 22/23 editable elements and 9 pt notes. The current Google PDF was reused because no edit followed export: 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`. Both pages were rendered at 150 dpi and inspected in sequence; output 211 was compared with exact Fall PDF page 15 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). First red diagonal then completed X matches decoded Keynote order and the earlier pilot; final content and overall placement pass. The native table keeps the documented proportion adjustment, column 0 +30 pt and remaining columns each −7.5 pt compared with source. See the [current review map](final-batches/batch-02-round284-inputspace-slide15-current-review.csv). Batch 2 remains unaccepted. Continue at outputs 212–216 / source order 16 / exact Fall PDF page 16, five states.

## Historical Round 283 — Input Space source slide 14, output 209

Output 209 is the single static state for `04-408st-input-space-partitioning.key`, source order 14 / exact Fall PDF page 14. Native readback at current revision `JXFwTOq9372CFw` confirms 21 editable elements, a 3×5 table and 9 pt notes. The current Google PDF was reused because no edit followed export: 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`. Output 209 was rendered at 150 dpi and compared with exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Content and overall placement pass; the existing editable repair leaves the table's first column +30 pt and each remaining column −7.5 pt relative to source. This is documented. See the [current review map](final-batches/batch-02-round283-inputspace-slide14-current-review.csv). Batch 2 remains unaccepted. Continue at outputs 210–211 / source order 15 / exact Fall PDF page 15, two ordered states.

## Historical Round 282 — Input Space source slide 13, outputs 203–208

Outputs 203–208 are the six ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 13 / exact Fall PDF page 13. Native readback at current revision `JXFwTOq9372CFw` confirms table progression from one to five columns, 20/21 editable elements, and 9 pt speaker-note text on all six slides. The current Google PDF was reused because no edit followed its export: 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`. Pages 203–208 were rendered at 150 dpi and inspected in order; output 208 was compared with exact Fall PDF page 13 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The build progression, final content, and overall placement pass. A known visual difference remains from the existing editable table repair: column 0 is 30 pt wider and each of the other four columns 7.5 pt narrower than source. See the [six-row current review map](final-batches/batch-02-round282-inputspace-slide13-current-review.csv). Batch 2 remains unaccepted. Continue at output 209 / source order 14 / exact Fall PDF page 14, one static state.

## Historical Round 281 — Input Space source slide 12, outputs 198–202

Outputs 198–202 are the five ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 12 / exact Fall PDF page 12. The tracked [native generator](repair_batch02_round177_slide12_native.py) calibrates paragraph and bullet starts from exact PDF word coordinates while preserving editable Source Sans Pro body text, the bold phrase, and the nested line wrap. Native readback at revision `JXFwTOq9372CFw` confirms consistent geometry on all five states. The fresh Google PDF has 356 pages, 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`. Pages 198–202 were inspected at 150 dpi; output 202 was compared with exact Fall PDF page 12. Text positions, build order, and final layout pass; the bullet marker remains slightly larger than the source. See the [five-row review map](final-batches/batch-02-round281-inputspace-slide12-current-review.csv). Batch 2 remains unaccepted. Continue at output 203 / source order 13 / exact Fall PDF page 13, six states.

## Historical Round 280 — Input Space source slide 11, outputs 180–197

Outputs 180–197 are the 18 ordered cumulative states for `04-408st-input-space-partitioning.key`, source order 11 / exact Fall PDF page 11. The tracked [native repair generator](repair_batch02_inputspace_slide11_native.py) sets the title/body to Source Sans Pro 59/36 pt and body paragraph indents to 21/11.4 pt. Native readback at revision `uqSebrNSO2wZJA` confirms the styles and positions of all 18 slides. The fresh Google PDF has 356 pages, 8,291,840 bytes, SHA256 `6955b3aa24159a965d62c0a1d0ed676c456c2b154ba27924ba181e2e7f9ce70b`. The current pages were inspected for progression; output 197 was compared with exact Fall PDF page 11 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text and layout pass focused review. A small bullet-glyph size/left-position discrepancy remains documented. See the [18-row review map](final-batches/batch-02-round280-inputspace-slide11-current-review.csv), [source/build map](final-batches/batch-02-expanded-slide-map.csv), and [generator](repair_batch02_inputspace_slide11_native.py). Batch 2 is not accepted. At the Round 280 checkpoint, output 198 was next; Round 281 reviewed outputs 198–202.

## Historical Round 279 — Input Space source slide 10, output 179

Output 179 / native `p50` is the single static final state of Input Space Keynote source order 10 / exact Fall PDF page 10. The [tracked native generator](repair_batch02_inputspace_slide10_body_font.py) restores Source Sans Pro at the source 59 pt title, 36 pt body, and 32 pt callout sizes, reapplies emphasis/colors, and independently sets paragraph `indentStart` and `indentFirstLine` so both list text and bullet positions match. Native readback at revision `wKfi-QMudtNzZQ` confirms 12 editable page elements and 9 pt notes. The fresh connected Google export has 356 pages, 8,292,978 bytes, SHA256 `d3b85ec2b5cf1bf1b751f5740eacc0cd586c49df692e093a7072950a12ef3e70`. Page 179 was rendered at 150 dpi and compared with exact Fall PDF page 10; source wrapping, text alignment, emphasis, callouts, and the intentional Key Idea overlap match closely. Straight editable arrow strokes remain the documented texture approximation. Batch 2 remains unaccepted. See the [Round 279 review map](final-batches/batch-02-round279-inputspace-slide10-current-review.csv). At the Round 279 checkpoint, output 180 was next; Round 280 reviewed outputs 180–197.

## Historical Round 278 — Input Space source slide 9, outputs 170–178

The current 356-page Google PDF at revision `kamQ2zpk7TqJ5g` was reused because no edits followed the Round 276 export (8,292,972 bytes; SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`). All nine cumulative pages were rendered at 90 dpi and matched the fixed Round 112 pilot state-by-state. Page 178 was rendered at 120 dpi and checked against exact Fall PDF page 9. The sequence, cumulative text, callout visibility and editable-arrow visibility are correct. The source's hand-drawn arrow texture is still approximated by straight editable native arrows, a documented visual exception. See the [Round 278 review map](final-batches/batch-02-round278-inputspace-slide09-current-review.csv). Continue at output 179 / source order 10 / exact Fall PDF page 10; Batch 2 remains unaccepted.


## Historical Round 277 — Input Space source slide 8, outputs 167–169

Outputs 167–169 are the three decoded cumulative states: portrait only, portrait plus the first sentence, and the completed narrative/code. Current WIP readback at revision `kamQ2zpk7TqJ5g` confirms the ordered positions, 7/8/8 elements, two pictures per state, and 9 pt speaker-note runs. The current 356-page Google PDF was exported after the previous repair at this same revision (8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`); pages 167–169 were rendered locally at 120 dpi and compared with the fixed Round 109 pilot. The final state also matches exact Fall PDF page 8. Focused review passed for all three states. See the [Round 277 review map](final-batches/batch-02-round277-inputspace-slide08-build-review.csv). Continue at output 170 / source order 9 / Fall PDF page 9. Batch 2 remains unaccepted.


## Historical Round 276 — outputs 165–166 source font repair and build-state review

Input Space source slide 7 expands to two ordered cumulative states. Native revision-guarded edits restored Source Sans Pro 36 pt to the leading prose phrase on both outputs 165 and 166; previously, import had left that phrase in Arial while later prose already used Source Sans Pro. The orange `Saturday` run and Source Code Pro 29 pt code remain intact. Readback at revision `kamQ2zpk7TqJ5g` confirms seven top-level elements per state and 9 pt speaker notes. The fresh 356-page Google PDF (8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`) was received through the documented bounded connected export helper; its full-deck raster pass failed, but pages 165–166 rendered locally from the saved PDF. The first state matches the fixed Round 108 state-1 pilot; the completed state matches exact Fall PDF page 7 and the fixed final-state pilot. Focused review passed. See the [Round 276 review map](final-batches/batch-02-round276-inputspace-slide07-font-review.csv) and [tracked generator](repair_batch02_inputspace_slide07_source_font.py). Continue at output 167 / source order 8 / exact Fall PDF page 8; Batch 2 remains unaccepted.

## Historical Round 275 — output 164 source typography and bullet-indent repair

Output 164 / native `p46` / Input Space Partitioning source slide 6 is one static state. Exact Fall PDF page 6 uses Source Sans Pro; the Google import substituted Arial and wrapped the final question one line early. The [tracked native generator](repair_batch02_inputspace_slide06_font.py) sets the title/body to Source Sans Pro, then restores source-confirmed bold and blue runs because changing the font family resets bold styles in Google Slides. Comparing rendered text coordinates also found the bullet paragraph text 20–22 pt too far right, while bullet glyphs were already at the correct x positions. The generator adjusts only each paragraph's `indentStart`, preserving bullet glyph positions and native editability.

Native readback at revision `sLgtJlc4phuOHQ` confirms 3 page elements on `p46`, Source Sans Pro title/body, 41/37 pt hierarchy, bold/blue emphasis, source-matched indents, and 9 pt notes. The fresh Google PDF has 356 pages, 8,292,923 bytes, SHA256 `e2fcb41c4d92f3b0b4e0ee9758999ca67fa381805e3fed1adfb176b54a103f46`. The export helper's bulk raster stage stopped, but the saved PDF was complete; page 164 was rendered locally at 120 dpi and compared with exact Fall PDF page 6. Text bounds, bullet positions, line wraps and emphasis match closely without clipping or overlap. This is a focused pass, not a full-deck review or Batch 2 acceptance. See the [Round 275 review row](final-batches/batch-02-round275-inputspace-slide06-review.csv).

## Historical Round 274 — output 163 editable connector repair and focused review

Output 163 / native `p45` / Input Space Partitioning source slide 5 is one static state. The [tracked generator](repair_batch02_inputspace_slide05_connectors.py) replaced five damaged imported custom paths with 37 editable line segments plus five editable arrowhead triangles. Native readback at revision `Jvpcpysb1COADQ` confirms 356 slides, 93 top-level elements on `p45`, and 9 pt notes. The fresh Google PDF has 356 pages, 8,292,841 bytes, SHA256 `b5932b29d1180855e22d99e28faac711508526f9d9ba4c56f9288bf2cea9ca5d`. Page 163 was rendered at 120 dpi and compared with exact Fall PDF page 5; all five connectors and arrowheads are visible, with no new overlap or clipping. See the [Round 274 review row](final-batches/batch-02-round274-inputspace-slide05-review.csv).

## Historical Round 273 — output 163 connector-path audit and cleanup

Round 273 identified five missing source arrowheads and malformed imported connector paths. Its temporary overlays were misaligned and removed; Round 274 supersedes the open repair with the editable reconstruction above. See the [Round 273 review row](final-batches/batch-02-round273-inputspace-slide05-review.csv).

## Round 272 — output 162 full-WIP verification

Native `p44` at output 162 / Input Space slide 4 was read at revision `6EjxXjWAbA5FtA`. Its body has exactly six visible paragraphs, no whitespace-only bullet paragraphs, and 9 pt speaker notes. The page from the current 356-slide Google PDF was compared at 120 dpi with exact Fall PDF page 4 and passed. The Round 106 one-slide cleanup pilot did not need integration. See the [Round 272 review map](final-batches/batch-02-round272-inputspace-slide04-review.csv).

## Historical Round 271 — expand and integrate Input Space Partitioning source slide 3 (outputs 111–161)

The source build audit maps 51 cumulative states: five text-paragraph states followed by 46 ordered object reveals. The tracked [native repair generator](repair_batch02_inputspace_slide03_native.py) recursively remaps the 49 top-level objects and 51 grouped descendants, creates outputs 111–160 as editable clones `r271o111`–`r271o160`, and retains `p43` as the final 51/51 state at output 161. Native readback at revision `6EjxXjWAbA5FtA` confirms 356 ordered slides, the clone sequence before `p43`, cumulative text/object progression, and 9 pt speaker notes.

The fresh connected Google export is 356 pages, 8,292,020 bytes, SHA256 `dd30a6b8c851a39d76f45ba419f99f69057d594f4936403e337b41d0089e05d5`. The bulk raster helper saved the full PDF but stopped after 131 pages; the 51 target pages were then rendered locally from that saved PDF at 120 dpi and reviewed in order. Output 161 matches exact Fall PDF page 3; all 51 pages show the expected cumulative progression, with no out-of-order reveal, clipping, or overlap observed. See the [51-row review map](final-batches/batch-02-round271-inputspace-slide03-review.csv), [356-row live source/build map](final-batches/batch-02-expanded-slide-map.csv), and [source build audit](final-batches/batch-02-build-expansion.json). Full Batch 2 review and acceptance remain open.

### Round 271 export/raster recovery

When the connected export helper returns a valid full PDF but the whole-deck `pdftoppm` stage stops early, keep the PDF, confirm its page count, and render only the affected range locally from that saved PDF. This avoids another Drive export for the unchanged revision. Record the PDF hash and each reviewed page range in the durable review map.

## Historical Round 271 checkpoint — 2026-12-03 03:52 EST Indianapolis time (superseded by the Round 288 checkpoint above)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 271 expanded Input Space Partitioning Keynote source order 3 / exact Fall PDF page 3 into 51 ordered, animation-free states at outputs 111–161 in the same root WIP. Native clones `r271o111`–`r271o160` precede retained final state `p43`; the generator recursively remapped grouped objects, retained editable content, and kept notes at 9 pt. The fresh Google PDF has 356 pages, 8,292,020 bytes, SHA256 `dd30a6b8c851a39d76f45ba419f99f69057d594f4936403e337b41d0089e05d5`, at revision `6EjxXjWAbA5FtA`. All 51 pages were rendered at 120 dpi and reviewed in sequence against decoded build order; page 161 matches exact Fall PDF page 3, with no out-of-order reveal, clipping, or overlap observed. The 356-row map now has 356 unique contiguous WIP positions; output 298 is WIP page 298. Its exact-revision source-PDF comparison remains open. Next: continue full-page review from output 162, map each repair and source/build state, then run package/order and deckwide 9 pt notes audits, disposition exceptions, and complete Batch 2 acceptance. Drive and LibreOffice permissions are active; no approval or 404 is pending. The usage helper last timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` is unchanged.

This Round 289 paragraph is a historical checkpoint and its next pointer is superseded. Older round entries preserve their contemporaneous state; use the current Batch 4 checkpoint at the top of this runbook, the ordered queue in `out/PLAN.md`, and the [current Drive inventory](GOOGLE_DRIVE_ACCESS.md#verified-16-batch-drive-inventory) for present work. Batch 2 is accepted; its [diagnostic](final-batches/batch-02-diagnostic.md) remains historical evidence.


## Historical Round 269 — title, card, and body geometry repair

Output 109 / native `p41` was visually incomplete after import: the title sat behind the photo, its brown panel was absent, it lacked the source line break, and the body text/card were too low with excess leading. The five-phase [tracked generator](repair_batch02_inputspace_slide01_visual.py) restored a translucent editable title rectangle, brought the title forward, inserted the source line break, aligned each title paragraph to exact PDF text bounds, separated the lower translucent card from body text, shifted body text and adjusted line spacing, then positioned the title text over its own card. The source photo remains a native picture; all narrative text and rectangles remain editable. Readback confirms 9 pt notes. The fresh 306-page Google PDF has 7,972,051 bytes, SHA256 `8e08a0b4d265eade425cbe548ed43af5385943cd137b8ca7a638db51df37776f`; output 109 was inspected against exact Fall PDF page 1 at 120 dpi and passes without clipping/overlap. See the [review row](final-batches/batch-02-round269-inputspace-slide01-review.csv).

### Repair lessons

- Use PDF text bounding boxes to measure title/body positions and line spacing when a rendered defect is concrete. Keep panel geometry separate from editable text when import insets or auto-fit cannot match the source.
- Verify z-order in the fresh PDF. Native object order alone does not prove that a background, picture, title, and card render in the intended sequence.
- Preserve narrative editability by separating editable rectangle panels and text when needed; retain source photography as a picture instead of flattening the slide.

**Historical checkpoint:** 2026-12-03 03:18 EST Indianapolis time; Round 270 output 110 focused review. Superseded by Round 271 above.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 270 repaired and focused-reviewed output 110 / Input Space Partitioning Keynote source order 2 / exact Fall PDF page 2 in the same native root WIP. The source audit confirms one static state with zero build events/chunks and no transition. Native slide `p42` at revision `BaMq4HFJ2e5JVw` has editable heading/list content and source-sized editable bullet glyphs (41 pt heading, 37 pt nested); inline bold/underline and 9 pt notes remain. The fresh Google PDF has 306 pages, 7,972,039 bytes, SHA256 `6c7855d2087492f6ec281ec5f3283402a1949dac7570669a29edad403055aac4`; page 110 was rendered at 120 dpi against exact Fall PDF page 2. Text, emphasis, hierarchy, and layout match closely without clipping or overlap; the heading sits about 12 pt and later lines about 3–6 pt above the source. Record this small difference for acceptance review. The 356-row map has 306 contiguous live positions and 50 outputs awaiting integration. Next: expand source order 3 / Fall page 3 into 51 cumulative states at outputs 111–161, preserving native `p43` as the final state after inserting 50 earlier states. Output 298 is WIP page 248; exact-revision source reconciliation remains open. Full-deck visual review, 9 pt note audit, local package validation, exception log, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. Codex usage percentages remain unavailable after the usage helper timed out reading `/status`; 97%/100% is historical. STATUS and PLAN are the current live status sources; `GOAL.md` is unchanged.

Round 270's next action was completed in Round 271; both checkpoints are historical. Use the Round 289 checkpoint at the top and the ordered queue in `out/PLAN.md` for live work.

## Historical Round 268 — six-state source slide expansion and review

Outputs 102–107 expand Test Anatomy source order 38 into six cumulative, animation-free native slides. The full WIP remains one editable Google Slides deck at 306 pages; revision `7HZuMouqKGJUNQ`. Exact Fall PDF page 37 was rendered alongside the six Google PDF pages at 120 dpi. Title/body typography, cumulative order, bullet hierarchy, blank-line spacing, heading emphasis, the blue `arrange` run, and 9 pt speaker notes were checked. All six pass focused review without clipping or overlap. See the [Round 268 review map](final-batches/batch-02-round268-test-anatomy-slide38-review.csv) and [tracked generator](repair_batch02_test_anatomy_slide38_native.py).

### Reusable repair observations

- When duplicating a complete source slide to create build states, delete from the end toward the beginning, then trim clones at exact text paragraph boundaries; read back both text and indexes before formatting.
- Imported text boxes may contain duplicate blank paragraphs between sections. Compare their geometry with the exact source and remove only redundant spacer paragraphs; update following indexes after each deletion.
- Changing a Google text range’s font family can reset bold, underline, or color runs. Reapply only source-confirmed emphasis after setting the family and verify native readback and rendered PDF.
- Measure primary and nested bullet indents independently. Font metrics and Google import can shift rendered text even when shape transforms match; review the exported PDF against the source.
- After a multi-slide insertion, refresh the full native outline and shift source-map positions using current slide order. Keep the retained final source slide after all generated builds.




**Drive 404 rule:** if any Drive/Slides request returns 404, double-check the exact ID against fresh metadata from the CS 408 project root or the canonical saved link, correct any copied-ID error, and retry a read before diagnosing access or connector failure. Keep making independent local progress while resolving it. Continue independent local work and observe the documented serial call interval.

**Historical Round 268 checkpoint:** 2026-12-03 01:50 EST Indianapolis time; outputs 102–107 passed focused review. Superseded by the Round 288 checkpoint above.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 268 expanded Test Anatomy Keynote source order 38 / exact available Fall PDF page 37 into six cumulative states at WIP pages 102–107. Native readback at revision `7HZuMouqKGJUNQ` confirms order `r268o102`–`r268o106`, `p39`; each slide has editable Source Sans Pro text, and all speaker notes read 9 pt. The fresh 306-page Google PDF is 7,971,931 bytes, SHA256 `8e31eb8c48e4db22b3b6ec4e0868ce9394b91b20c7cdfd294a1d01b358dd9fe7`; pages 102–107 were rendered at 120 dpi and compared against Fall PDF page 37. Cumulative text and bullet order, wrapping, spacing, heading emphasis, and final question pass without clipping or overlap. The 356-row map has 306 contiguous live WIP positions and 50 outputs awaiting integration. The next target is output 109 / Input Space Partitioning source order 1 / PDF page 1; output 108 is its divider. Output 298 is WIP page 248; exact-revision source reconciliation remains open. Full-deck visual review, 9 pt note audit, local package validation, exception log, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval or 404 is pending. The sandboxed and authorized elevated `python3 codex_usage.py read` attempts both timed out while reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. STATUS and PLAN are the current live status sources; `GOAL.md` is unchanged.

## Historical Round 267 — outputs 99–101 Google export evidence

The final Google export at revision `U16Bk27o1OUmlA` has 301 pages, 7,965,362 bytes, SHA256 `097372499b19827fae5489466936f96cc76cd856defefc771b472847d74eb2fb`. It was materialized through the connected Drive tool’s bounded `include_base64: true` path; no shell/network downloader was used. Pages99–101 were rendered locally at120 dpi and compared with Fall PDF page36; focused visual review passed. The complete export is fresh evidence; no full-deck raster sweep has been claimed for this round.

## Historical Round 266 — Test Anatomy source slide 36, outputs 96–98

The source audit records one `By Paragraph` event with three ordered chunks. The [tracked generator](repair_batch02_test_anatomy_slide36_native.py) duplicates the full native state, trims only at confirmed paragraph boundaries, removes inherited empty bullets, restores 60/36 pt Source Sans Pro with bold source words and measured list indents, restores the 0.80-alpha white wash, replaces the chain logo with its transparent source crop, and adds the two logos omitted by import as a separate source-exact picture region. Native readback confirms the three states in WIP pages 96–98, revision `4YN4r870m8fQcQ`; each has nine elements and 9 pt note text. The fresh 299-page Google PDF has 7,962,161 bytes and SHA256 `d3ec9a8904146d3bb568cc6ca1d3c901b51547902cf78e947f185da385cad288`. The helper rendered all pages at 36 dpi; target pages 96–98 were rendered at 120 dpi and compared with Fall PDF page 35. Text/emphasis order, wraps, faded illustration, and logo layout pass without clipping/overlap. The picture region is the only source-reconstruction image fallback; all narrative text remains native. See the [review map](final-batches/batch-02-round266-test-anatomy-slide36-review.csv). Round 267 subsequently integrated outputs 99–101 / source order 37.

## Historical Round 265 — Test Anatomy source slide 35, output 95 (focused visual review passed)

Output 95 is one static state for source order 35 / available Fall PDF page 34. The tracked [native repair generator](repair_batch02_test_anatomy_slide35_native.py) removes only the full-slide narrative raster, rebuilds the title and six lines as editable text with native paragraph bullets, and retains the Source Sans Pro suffix, blue rule, and separate diagram picture. The speaker-note runs were set to 9 pt. The latest WIP revision is `VEB9f-y6IFj6yQ`; the final geometry adjustment widened the title text frame. The fresh Google PDF is 297 pages, 7,868,814 bytes, SHA256 `985e6c04f39e1698f0050accc6952b59dbe689165d8a19ca267abb47144515cb`. Focused page 95 was compared at full-slide scale with the available Fall PDF page 34: title/suffix, wording, line wraps, vertical layout, and diagram placement match without clipping or overlap. Google renders native bullet markers black, unlike the source’s olive nested markers; the editable native lists are retained and this remains an import-style exception. The available Fall PDF predates the current Keynote revision. Final native readback at revision `VEB9f-y6IFj6yQ` confirms the title-width adjustment, all 10 elements, six native paragraph-bullet text boxes, separate diagram picture, and 9 pt notes. See the [Round 265 review row](final-batches/batch-02-round265-test-anatomy-slide35-review.csv). Continue at output 96 / source order 36 / available Fall PDF page 35.
## Historical Round 264 — Test Anatomy source slide 34, output 94

The source audit records zero decoded build events/chunks and no transition, so output 94 remains one static state. The tracked [native repair generator](repair_batch02_test_anatomy_slide34_native.py) removes the full-slide narrative raster and restores editable title and bullet text while retaining the Source Sans Pro subtitle, blue rule, and separate diagram picture. The first Google export showed long bullets wrapping a word early and excess vertical spacing. Narrowing the text frame from 900 to 865 pt and setting line spacing to 90% corrected both. Native readback at `X3KrXwxVyustow` confirms `p35` at output 94, no narrative bitmap, retained diagram, and 9 pt notes. The fresh 297-page Google PDF is 7,935,130 bytes, SHA256 `d4440865012255d832fdeb2e45b7b5e3ef770fab5cea4a1530e14d6b185d769d`. Focused page 94 at 150 dpi matches the available Fall PDF page 33 in text, wraps, geometry, and diagram visibility. The helper bulk raster stopped after page 48, but the full PDF saved and focused rendering passed. See the [Round 264 review map](final-batches/batch-02-round264-test-anatomy-slide34-review.csv). Continue at output 95.

## Historical Round 263 — Test Anatomy source slide 33, output 93

The source audit records zero decoded build events/chunks and no transition, so output 93 is a single static state. The imported slide had narrative content baked into full-slide raster `p34_i565`, even though the source PPTX separates the narrative (`image35`) from diagram (`image36`). The tracked [native repair generator](repair_batch02_test_anatomy_slide33_native.py) removes only the narrative raster and restores an editable Century Gothic title, four Gill Sans paragraph bullets, Source Sans Pro color-run subtitle, and blue rule, retaining the diagram as a separate picture. This targeted repair preserves practical editability without forcing the diagram into a less faithful reconstruction. Native readback confirms slide `p34` at WIP page 93, note anchor 9 pt, at revision `p1wMUqHgVFVygQ`. Focused 150 dpi Google PDF page 93 compares with available Fall PDF page 32; text bounds and wraps align closely, and the diagram is visible without clipping or overlap. The full Google PDF is 297 pages/8,012,120 bytes, SHA256 `8109dc047ff69db393bc5ee4be47e17a7797292e5a7d951c4b3ad5271f6b9fc5`. The helper raster stage stopped after page 52; a direct focused render succeeded. The Fall PDF predates the latest Keynote, so record newer content/build differences during the deckwide comparison. See the [Round 263 review map](final-batches/batch-02-round263-test-anatomy-slide33-review.csv). Continue at output 94.

## Round 262 — Test Anatomy source slide 31, output 91 source-wording correction

The exact Fall source shows “of faults are were integration-related³,” with “are” struck through and “were” retained. Round 261 had dropped “were” and its strike-through; Round 262 repaired native `p32_i549` in place using the tracked [repair generator](repair_batch02_test_anatomy_slide31_native.py), preserving editable text and styling only `are` with strikethrough. Native readback at revision `UQseosHev_Xl9w` confirms the exact wording/format and 9 pt notes. The fresh Google export is 297 pages, 8,069,295 bytes, SHA256 `b583ee885042a3f1f854914cac3d3e595b00af02e09876c034741c3acdcd38c9`; the saved PDF was inspected at 150 dpi on page 91 against Fall PDF page 30. The helper’s whole-deck raster stage failed after producing a valid PDF; a focused Poppler render verified page 91. See the [Round 262 correction review](final-batches/batch-02-round262-test-anatomy-slide31-correction-review.csv). This correction supersedes Round 261’s preliminary PASS; no slide-specific exception remains. Continue at output 92 / source order 32 / exact Fall PDF page 31.


Round-specific sections below preserve evidence from those rounds. Treat their next-step pointers as historical; use the opening checkpoint and `out/PLAN.md` for live status and current work.

## Round 262 — Test Anatomy source slide 32, output 92

Round 262 repaired and reviewed output 92 / Test Anatomy source slide 32 / exact Fall PDF page 31. The source audit records zero decoded build events/chunks and no transition, so this is one static state. Native `p33` retains the editable title, body, callout text/card, percentage, and citation, plus separate editable anatomy and comic pictures and a 0.80-alpha wash. Google import had lost the wash, substituted Arial, wrapped the callout, split the percentage, and generated citation marker `1.`; the native repair restores the wash and Source Sans Pro styles, source-matched callout with editable struck-through “are” and retained “were,” fit for `25%`, and explicit editable citation number `3.`. Native readback at revision `1Y7-W5FRl6TzHw` confirms the exact callout run formatting and 9 pt notes. The latest 297-page Google PDF is 8,066,648 bytes, SHA256 `ed84b074e1a18ab68a394e1f4ed3e179b7eac9aa963dad260ec9e9cad4d20d16`; page 92 was rendered at 150 dpi and compared with exact Fall PDF page 31. The helper’s bulk raster step failed after saving the PDF; the focused page render verified it. See the [Round 262 output 92 review](final-batches/batch-02-round262-test-anatomy-slide32-review.csv) and [tracked native repair generator](repair_batch02_test_anatomy_slide32_native.py). Continue at output 93 / source order 33 / exact Fall PDF page 32.

## Round 261 — Test Anatomy source slide 31, output 91

Output 91 is one static state for Test Anatomy source order 31 / exact Fall PDF page 30; the Keynote records zero build events/chunks and a 2-second Magic Move transition, which is removed from the static Google output. The [tracked native repair generator](repair_batch02_test_anatomy_slide31_native.py) repairs editable image layering, the faded anatomy background, title/body/callout placement, citation layout, and the imported citation number. Google’s automatic list marker rendered `1.` although the exact source says `3.`; the native repair removes the generated bullet and adds an editable `3.` text object. Native readback at revision `b69oZQrIFR7FcA` confirms 297 ordered slides, native `p32` at WIP page 91, and all note runs at 9 pt. The fresh 297-page Google PDF is 8,069,197 bytes, SHA256 `e410544fdd69dc7cc06077de8aa40ab8e05cf0acf2e210644a19a8d7beeeefca`; page 91 was rendered at 150 dpi and inspected against exact Fall PDF page 30 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The [one-row review map](final-batches/batch-02-round261-test-anatomy-slide31-review.csv) and [356-row live map](final-batches/batch-02-expanded-slide-map.csv) record source/native alignment and evidence. This preliminary pass was superseded after a closer source check found the struck “are” and retained “were”; Round 262 repaired and verified that wording. See the Round 262 correction review above. Continue at output 92 / source order 32 / exact Fall PDF page 31; Batch 2 remains unaccepted.

## Round 260 — Test Anatomy source slide 30, outputs 83–90

The source build sequence is eight ordered cumulative states: the initial `25%` callout followed by seven body-paragraph reveals. The tracked [native repair generator](repair_batch02_test_anatomy_slide30_native.py) inserted seven editable clones before retained `p31`, repaired callout wording/geometry and paragraph line fit, and preserved editable source objects. Google Slides normalized the requested full-slide wash to its 3,000,000-EMU base geometry; the generator applies the measured transform scale and the fresh export confirms the wash size. Native readback confirms outputs 83–90 in order at revision `0i912R7PZDWh3g`; all note runs are 9 pt. The fresh 297-page Google PDF (8,063,726 bytes, SHA256 `7d490ccc1d08c8d93e1a16d71b14763806a7ac88dc07d4cc88b1aba874516b23`) was rendered at 150 dpi on pages 83–90 and compared with exact Fall PDF page 29 and decoded build order; all eight pass focused review. The [review map](final-batches/batch-02-round260-test-anatomy-slide30-review.csv) records source/build state, native ID, and evidence. Continue at output 91 / source order 31 / exact Fall PDF page 30; full-batch review, output 298 source-revision reconciliation, the full notes audit, exception log, and Batch 2 acceptance remain open.

## Round 259 — Test Anatomy source slide 29, output 82

Source order 29 is a single static state (zero builds/chunks and no transition). The full-WIP native read confirms `p30` at page 82, with source title/picture objects and speaker-note runs at 9 pt. Google PDF page 82 visually matches exact Fall PDF page 28, so no repair was needed. The [review map](final-batches/batch-02-round259-test-anatomy-slide29-review.csv) records the map and review result; the WIP revision and PDF remain unchanged from Round 257. Continue at output 83 / source order 30.

## Round 258 — Test Anatomy source slide 28, output 81

Source order 28 is a single static state (zero builds/chunks and no transition). The full-WIP native read confirms `p29` at page 81, with source title/picture objects and speaker-note runs at 9 pt. Google PDF page 81 visually matches exact Fall PDF page 27, so no repair was needed. The [review map](final-batches/batch-02-round258-test-anatomy-slide28-review.csv) records the map and review result; the WIP revision and PDF remain unchanged from Round 257. Continue at output 82 / source order 29.

## Round 257 — Test Anatomy source slide 27, outputs 78–80

The source has three ordered cumulative paragraph states. The [tracked native repair generator](repair_batch02_test_anatomy_slide27_native.py) repairs image/title layering, creates the first two editable states, and removes trailing empty bullets. Native readback confirms outputs 78–80 are `r257o78`, `r257o79`, and retained `p28`, with exact cumulative paragraph counts and 9 pt speaker notes. The [Round 257 review map](final-batches/batch-02-round257-test-anatomy-slide27-review.csv) records source/build IDs, native positions, and focused Google-PDF comparison against exact Fall page 26. The Round 257 export remains the latest checked 290-page PDF; page count and hash are in the current checkpoint above. Continue at output 81 / source order 28 / Fall page 27.

## Round 256 — Test Anatomy static source slide 26, output 77

Output 77 is Test Anatomy Keynote source order 26 / exact Fall PDF page 25. The source inventory records one `All at Once` chunk and no meaningful intermediate state, so the source remains one complete static slide. Repair generator: [editable native repair](repair_batch02_test_anatomy_static_slide26_visual.py). Review record: [one-row map](final-batches/batch-02-round256-test-anatomy-slide26-review.csv).

Fresh native readback confirms output/WIP page 77 is `p27`, the deck remains 288 slides at revision `f9hdxmSvX7Gd2g`, and the speaker note runs are 9 pt. The title, body, syntax-highlighted code, callout polygon, and callout text are editable. The anatomy poster remains an editable picture behind an editable 0.80-alpha white rectangle; the whole slide is not flattened. Google import had reduced the source callout to 15.91 pt and removed its line tilt. The repair restores 34 pt Arial, bold `Observe:`, the source break after “only,” and a transform aligned to the banner. Focused Google PDF page 77 matches the callout angle, width, line positions, and source layout.

The fresh Google export is 288 pages, 8,047,679 bytes, SHA256 `d0b61069ce8f3be830820d2938f5845f9731bc86cf5d4bb411880196e48391c6`. It was materialized using the connected Drive fetch with bounded `include_base64: true`, then page 77 was rendered locally and inspected against `slides/f26-pdfs/03-408st-Test-Anatomy.pdf`, page 25 (37 pages, SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The source/build map now records the native position and review evidence; 288 of 356 output rows have live positions and 68 remain to integrate. No Drive call returned 404. Fresh metadata confirms the canonical WIP ID and its project-root parent. Continue at output 78 / source order 27 / exact Fall PDF page 26; expand its three paragraph states in order, then continue source order. Batch 2 remains unaccepted. The full-batch review, output 298 source-revision reconciliation, notes audit, exception log, and acceptance gate remain open.


## Round 255 — Test Anatomy source slide 25, outputs 69–76

The source-node audit records two build events and eight chunks: seven ordered `By Paragraph` reveals in body shape 508, followed by one `All at Once` code-group reveal 509. The tracked [native repair generator](repair_batch02_test_anatomy_slide25_native.py) duplicated editable native `p26` into outputs 69–75, trimmed future body paragraphs at verified character indices, removed the code group from those seven states, and retained `p26` as output 76 / 8/8. Native order and text readback confirm all cumulative body states. Every state retains the anatomy image, editable title/body/blue rule, and an editable 0.80-alpha white wash behind the text; no full-slide fallback was used.

Output 76 initially rendered the imported image above the title and the code list without the blank row shown in the source. The repair moved the editable anatomy image behind a white wash, brought the title/body/code to the front, and inserted the missing newline so the code frame divider falls between the comment and `__init__`. Slides renumbered the blank line as `3.`; a small editable white rectangle covers only that generated number on the white code-frame area, preserving the visible sequence 1, 2, 4, 5. A first content write was rejected atomically with HTTP 400: native paragraph metadata ended at index 280, but `deleteText` rejected end index 280 because its effective text length is 279. Correcting the range to end at 279 preserved the terminal newline; readback of all clones confirmed the intended cumulative text. A first mask export exposed that `createShape` normalized the native size to 3,000,000 EMU, regardless of requested size; derive the transform scale from the returned native size, then inspect a fresh Google PDF to ensure the editable shape covers only the intended region.

Fresh native readback at revision `DDXJxgO1frelQw` confirms 288 ordered slides; outputs 69–76 are `r255o69`–`r255o75`, then `p26`. The eight states all retain 9 pt speaker-note runs. The exact Fall reference `slides/f26-pdfs/03-408st-Test-Anatomy.pdf` is 37 pages (SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The fresh Google export is 288 pages, 8,047,574 bytes, SHA256 `9ac9a09750264e956a935d9323f76cc049641fc5adc8fc613d481d9af247ac43`. The helper saved the full PDF but its bulk `pdftoppm` stage failed; local focused renders of pages 69–76 were inspected against exact PDF page 24 and the ordered source build sequence. All eight pass. See the [eight-row review map](final-batches/batch-02-round255-test-anatomy-slide25-review.csv), [356-row live map](final-batches/batch-02-expanded-slide-map.csv), and [repair generator](repair_batch02_test_anatomy_slide25_native.py). There are 288 contiguous mapped positions and 68 output rows without live WIP positions. Continue at output 77 / source order 26 / exact Fall page 25; Batch 2 remains unaccepted.

## Round 254 — Test Anatomy static source slide 24, output 68

Output 68 / native `p25` is Test Anatomy Keynote source order 24 / exact Fall PDF page 23. The source-node audit confirms zero build events, chunks, or transitions, so preserve one static state. The tracked [title fit](repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](repair_batch02_test_anatomy_slide24_bullet_colors.py), and [source-aligned bullet text](repair_batch02_test_anatomy_slide24_bullet_alignment.py) repair the existing WIP in place. The two-line headline overflow was corrected while preserving separate editable title, suffix, and superscript number. Source-green second-level bullets were rebuilt as five editable `#4D6600` circles; their text paragraphs have no list glyph and align at the source x=122.6 pt column. The primary Driver/Stub bullets remain native list paragraphs. The footer citation, body text, 3 component boxes, labels, and dashed arrows remain native; no slide image fallback was used.

Fresh native readback confirms 281 WIP slides at revision `eGpJyi6IoVLjAw`, output/page 68 is `p25`, the slide has 29 editable elements and zero image elements, and speaker notes are 9 pt. The fresh Google PDF has 281 pages, 8,037,237 bytes, SHA256 `b389cb68cf41907481ddadf987cddedba737ac9a58ae6d198408d341db2bf0c8`. The export helper saved the PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered page 68, then it was inspected against exact Fall PDF page 23 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). Title and subtitle one-line wraps, body line breaks and indents, bullet colors, citation, component boxes, labels, and dashed-arrow direction pass focused review. See the [review row](final-batches/batch-02-round254-test-anatomy-slide24-review.csv) and the [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). The WIP has 281 ordered slides; 75 map rows still lack a live position. Continue at output 69 / source order 25 / exact Fall PDF page 24, with eight cumulative build states. Batch 2 remains unaccepted.

## Round 253 — Test Anatomy static source slide 23, output 67

Output 67 / native `p24` is Test Anatomy Keynote source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero build chunks, and no transition, so preserve one static state. The [tracked visual repair generator](repair_batch02_test_anatomy_static_slide23_visual.py) removes the import-only blank paragraph and bullet indent, restores 36 pt Source Sans Pro with the source blue/bold “Doubles” run, and aligns a transparent editable text box to the source. A first export revealed that the 450 pt imported box still wrapped “choose”; widening to 480 pt restored the exact three-line headline without moving the editable poster image. Native readback at revision `lCLL2S5MClSgyw` confirms the 2-element slide: editable poster `p24_i497` plus headline `p24_i498`; speaker notes read 9 pt. The fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered after the full-deck helper raster step stopped, then compared to exact Fall page 22. Poster brightness/crop and headline placement align closely, with no clipping or overlap. See the [review row](final-batches/batch-02-round253-test-anatomy-slide23-review.csv). The live map remains 281 unique contiguous positions, with 75 of 356 output rows unmapped. Continue at output 68 / source order 24 / exact Fall PDF page 23.

## Round 252 — Test Anatomy source slide 22, outputs 60–66

Outputs 60–66 are the seven ordered cumulative states for Keynote source order 22 / exact Fall PDF page 21. The [tracked native repair generator](repair_batch02_test_anatomy_slide22_native.py) duplicates the full final state, removes future list content at exact paragraph boundaries, and repairs the two editable list-box widths after export showed “Easier fault isolation” and “No false negatives” wrapping. State order is arrow, three right-side list paragraphs, then three left-side list paragraphs. Native readback at revision `RQiPY6Q2Y7_XrA` confirms the six clones and retained final slide in WIP pages 60–66, editable title/body/list/arrow/rule, 0.80-alpha editable image wash, and 9 pt notes on every state. The fresh Google PDF has 281 pages, 8,093,493 bytes, SHA256 `83176b49e911e5254184d6c23822fff14198fc872c9348f0f36dd932bed532ff`. The Slides helper saved the valid PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered pages 60–66, which were inspected against the exact Fall PDF. The list widths now keep both longest phrases on one source-like line. See the [seven-row review map](final-batches/batch-02-round252-test-anatomy-slide22-review.csv). The 356-row live map now has 281 unique contiguous WIP positions and 75 unmapped rows. No Drive calls returned 404; the current project-root, Slides, and Docs reads succeed. Continue at output 67 / source order 23 / Fall PDF page 22.

## Round 251 — Test Anatomy static source slide 21, output 59

Output 59 / native `p22` is Test Anatomy Keynote source order 21 / exact Fall PDF page 20. The source sequence and node audits report zero build events, chunks, or transitions, so retain one complete static slide. The [tracked repair generator](repair_batch02_test_anatomy_static_slide21_visual.py) restores editable title/image layering and the 0.80-alpha wash; title/body use Source Sans Pro, code uses Source Code Pro 21 pt. The source-measured code frame is x=46.5 pt/right=936.2 pt/top=527.5 pt/bottom=634.5 pt. Source line starts were aligned separately: set paragraph indents to 27.7/7.5 pt and restore one missing monospaced leading space on each indented line. Native readback at revision `7v4GirVcHJhUbQ` confirms the 275-slide order, editable source objects, and 9 pt notes. The fresh 275-page Google PDF is 8,078,834 bytes, SHA256 `e2f7ba37686f865f79cc98ab955a4006d7357dab2d1424b1095b9e479f4f7c03`; page 59 closely matches exact Fall page 20. See the [review row](final-batches/batch-02-round251-test-anatomy-slide21-review.csv). Continue at output 60 / source order 22.

## Round 250 — Test Anatomy static source slide 20, output 58

Output 58 / native `p21` is Test Anatomy Keynote source order 20, converted slide 20, and exact Fall PDF page 19. The source sequence inventory and source-node audit report zero build events, chunks, and transitions, so retain one complete static state. The tracked [native visual repair generator](repair_batch02_test_anatomy_static_slide20_visual.py) restores image/title layering with a 0.80-alpha editable wash, Source Sans Pro title/body, bold topic labels, and Source Code Pro 21 pt code. Measure the editable code frame from the rendered exact PDF; then align code text with paragraph indents separately. When setting the body font, explicitly restore the bold ranges because changing weighted font family to regular can remove imported bold emphasis. Native readback at revision `JRMrRdPlC8nzSw` confirms 275 ordered slides, output 58, editable text and images, measured code geometry, bold labels, and 9 pt notes. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against exact Fall PDF page 19 and matches closely. See the [review row](final-batches/batch-02-round250-test-anatomy-slide20-review.csv). Continue at output 59 / source order 21.

## Round 249 — Test Anatomy static source slide 19, output 57

Output 57 / native `p20` is Test Anatomy Keynote source order 19, converted slide 19, and exact Fall PDF page 18. The sequence inventory and source-node audit agree: zero build events, zero chunks, and zero transitions, so retain one complete static state. The tracked [native visual repair generator](repair_batch02_test_anatomy_static_slide19_visual.py) restores image/title layering with the 0.80-alpha editable wash, Source Sans Pro title/body, and Source Code Pro 21 pt code. Measure the code frame using the exact PDF page render: the initial left-edge estimate was wrong. Match all four edges and compare code line starts separately; adjust native paragraph indents rather than moving a frame that already matches. Keep edits to code strings precisely range-scoped so syntax highlighting and adjacent content remain intact. Native readback at revision `A-s-TXDQwhjdWg` confirms output order, frame, 28.4/10.7 pt paragraph indents, editable content, and 9 pt notes. The 275-page Google PDF is 8,078,558 bytes, SHA256 `1a27017c3b76148f1da315f36200a352e227117d57ac258620ed3665df7c686e`; page 57 was inspected against exact Fall PDF page 18 and is visually aligned. See the [review row](final-batches/batch-02-round249-test-anatomy-slide19-review.csv). Continue at output 58 / source order 20.

## Round 248 — Test Anatomy source slide 18, outputs 52–56

Outputs 52–55 are inserted cumulative states 1/5–4/5; retained native `p19` is output 56 / 5/5. The [tracked generator](repair_batch02_test_anatomy_slide18_native.py) trims the editable body at the five verified Keynote paragraph boundaries, removes empty terminal bullets, and places a 0.80-alpha white wash over the faded anatomy background while preserving the title, code, body, rules, and separate movie poster. Native readback at revision `0J1DPENMxTP74w` confirms the 275-slide order, paragraph counts, editable source elements, and 9 pt notes. The fresh Google PDF is 275 pages, 8,078,009 bytes, SHA256 `17bff04443545aae9f762d994f974617007fb9619d97fca17d355fe945948e2c`; pages 52–56 were inspected against exact Fall PDF page 17 and all five decoded Keynote chunks. All five states pass focused visual review. The [five-row review map](final-batches/batch-02-round248-test-anatomy-slide18-review.csv) records each state. The 356-row map now has 275 unique contiguous live positions and 81 unmapped outputs. Continue at output 57.
## Round 247 — Test Anatomy outputs 47–51, source slide 17

Outputs 47–50 are four inserted cumulative states before retained final `p18` at output 51. The [native generator](repair_batch02_test_anatomy_slide17_native.py) cloned the live source slide, trimmed the editable body at source paragraph boundaries, removed empty trailing bullets, and applied the 0.80-alpha background wash while restoring title/content z-order. Native readback at revision `K7t2tXo2KwBuUA` confirms all five states in order, all 271 slides, and 9 pt notes. The fresh 271-page Google PDF is 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`; pages 47–51 were reviewed against exact Fall PDF page 16 and the decoded five-chunk sequence. The helper stopped after 58 PNGs, but every target page was produced and inspected. Round 247 also corrected the mapped position for output 9 / `p4` from page 8 to page 9 using native order evidence; the 271 live positions are now unique and contiguous. See the [build review map](final-batches/batch-02-round247-test-anatomy-slide17-review.csv) and [live-order reconciliation](final-batches/batch-02-round247-live-order-reconciliation.csv). Continue at output 52.

## Round 246 — Test Anatomy output 46, source slide 16

Source sequence inventory confirms no build event, explicit build marker, or transition; output 46 is one full static slide. The [tracked repair generator](repair_batch02_test_anatomy_static_slide16_visual.py) fixes the imported image/title z-order with an 0.80-alpha full-slide white wash while retaining editable title, code, and body. The same project-root WIP now has 267 ordered slides at revision `6AR-e78IPZ06Hg`; `p17` is still page 46 and notes read at 9 pt. The fresh Google PDF is 267 pages, 8,036,380 bytes, SHA256 `c19734c64c6c469ef59dec00b6c790d6cd7f2f19354ee263622c64219212b8fc`. Its bulk render stopped after 58 PNGs; the valid PDF's page 46 render was inspected against exact Fall PDF page 15 and passed. See the [one-row review map](final-batches/batch-02-round246-test-anatomy-slide16-review.csv). Next is output 47 / source slide order 17, a five-state paragraph build.

## Round 245 — Test Anatomy outputs 42–45 visual/source alignment

The build inventory identifies source slide orders 12–14 as static, with no build events or transitions; source slide order 15 has one All-at-Once event represented by existing output 45. The tracked [visual repair generator](repair_batch02_test_anatomy_static_slides12_15_visual.py) places each background image behind a 0.80-alpha white wash and brings mapped editable objects forward. Readback at revision `VzQEExqA9eE5Kg` confirms 267 slides, all source title/code/body/citations/rules and the output45 blue callout retained, and 9 pt notes. The latest Google PDF (267 pages, 8,036,340 bytes, SHA256 `38fc1f38eb649542f17b3bf56f4f93da9160d9ecaf99938407086523993fddd9`) was inspected on pages 42–45 against exact Fall pages 11–14. The helper saved the valid PDF but its whole-deck rendering failed; focused local rendering succeeded. See the [four-output review map](final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv).

## Round 243 — Test Anatomy source slide 10 cumulative definition states

Outputs 31–35 are five inserted states before retained output 36 (6/6), all derived from the editable dictionary shape on native `p11`. The [tracked native generator](repair_batch02_test_anatomy_slide10_native.py) clones the actual live element IDs, moves clones individually to preserve source order, trims at verified paragraph boundaries, and restores image/title layering with a white wash over the background and editable content in front. Native readback confirms the six cumulative paragraphs, 9 pt note runs, pages 31–36, and source order. The fresh 267-page Google PDF (8,036,227 bytes; SHA256 `5cd455f32faec02da412418fa3be4e4377ffd1fd049daa4e92988857ff058847`) was inspected on pages 31–36 against exact Fall PDF page 9. The retained final state matches the source. See the [six-output review map](final-batches/batch-02-round243-test-anatomy-slide10-review.csv).

## Round 244 — Test Anatomy source slide 11 cumulative case-anatomy states

Outputs 37–40 are four inserted cumulative states before retained output 41 (5/5), cloned from native `p12` using the freshly enumerated title, image, code, body, and rule IDs. The [tracked generator](repair_batch02_test_anatomy_slide11_native.py) trims the editable five-paragraph text at verified boundaries, removes each empty terminal bullet with `deleteParagraphBullets`, moves the anatomy image behind a pale wash, and brings editable title/code/body/rule to the front. Native readback confirms outputs 37–41 are ordered, all note runs are 9 pt, and the wash has 0.80 alpha. The fresh 267-page PDF listed above was inspected on pages 37–41 against exact Fall PDF page 10; all five states progress title, setup, run, check, cleanup, and final output 41 matches the source. See the [five-output review map](final-batches/batch-02-round244-test-anatomy-slide11-review.csv). The export helper saved the valid PDF but its full-deck `pdftoppm` phase failed; `pdfinfo` confirmed 267 pages and focused local renders of pages 31–41 succeeded.

## Round 242 — Test Anatomy source slide 7 cumulative paragraph states

The tracked [native generator](repair_batch02_test_anatomy_slide7_native.py) duplicated `p8` six times, moved each clone separately into forward source order before the retained seventh state, and trimmed the body at verified paragraph boundaries. The WIP now has 258 slides at revision `1RuIjKjzYzw8oQ`; outputs 22–28 occupy pages 22–28. Native reads confirm cumulative paragraphs 1–7 and 9 pt speaker-note runs. The first partial state left an empty trailing bullet in Google rendering; `deleteParagraphBullets` removed the stray bullet, and a new full Google export confirmed the repair. Pages 22–28 were inspected at 120 dpi; page 28 matches exact Fall PDF page 6. The PDF has 258 pages, 8,000,896 bytes, SHA256 `23a9d17d766ce6f4602158a2ed418cc248cfb43d9ac4adc5fcd1ba24b2063d13`. See the [review map](final-batches/batch-02-round242-test-anatomy-slide7-review.csv).

## Round 241 — Test Anatomy source slide 5 editable repair
For native duplication, enumerate actual page-element IDs from a fresh slide read, recurse into groups, and map all copied source plus previously generated objects; never synthesize a continuous numeric range. A nonexistent mapped ID fails the entire Slides batch with HTTP 400. The corrected Round 241 map used all 222 live child IDs.


WIP page 20/source slide 5 state 2/2 had 23 malformed connector objects. The tracked [source-page-based generator](repair_batch02_test_anatomy_slide5_diagram.py) uses the exact Fall PDF to replace them with 140 editable line segments along 20 curves, six segments along three straight connectors, and 23 editable arrowhead triangles. The first build state is output 19, inserted before output 20; it hides the future legend group 388 while preserving the repaired diagram. Readback confirms both states, 9 pt notes, and the 252-slide revision `kjixf79Il24qEA`. Fresh Google PDF page 19 and 20 comparisons to exact Fall page 5 passed; PDF SHA256 `70da1a66a0729c87a79d25b45a7dd04c6c09fc7ca227d80fc24f72cc0ee86243`. Full Batch 2 review remains open. See [review map](final-batches/batch-02-round241-test-anatomy-slide5-review.csv).

## Round 233 — Test Anatomy build integration and Google readback recovery
### Access recheck — 2026-12-02 10:41 Indianapolis

Round 238 established that the previous 404 responses used a malformed saved ID containing an extra hyphen. Metadata and native Slides `get_presentation` succeed on the canonical ID. No file-level access problem or pending permission is currently indicated. Continue with fresh revision-guarded writes and 5.5-second spacing between Drive calls.

Round 236 compared Google PDF page 8 with exact Fall PDF page 3 and found a visual/text match. The prior native readback identifies page 8 as slide `p4`, source slide 4 state 1/10 (output 9), so this similarity does not establish that static source slide 3 / output 8 is present. Output 8 remains absent and must be inserted before `p4` after fresh native readback returns.

Round 237 rebuilt the ignored 356-slide local candidate with the tracked Test Anatomy overlay repair. The package passed ZIP CRC and slide-count checks; 80 stale prompt objects were removed, 30 background placements restored, and output 8/source slide 3 is present at candidate position 8 with the expected title and no copied prompt. The earlier Round 103 count of 59 prompt objects was measured on a prior candidate revision; Round 237 scanned the later R119 candidate. A local note-package audit confirms 356/356 notes pages, all at 9 pt; 100 blank pages contain a 9 pt anchor run. Native WIP note readback remains pending. The [Round 237 record](final-batches/batch-02-round237-output08-local-candidate.csv) preserves the local candidate fingerprint. This repair does not change live WIP order or status: the 250-slide WIP still lacks output 8, and no Drive mutation occurred. After file-level Editor access returns, read the current native revision and insert output 8 before `p4` in place.


Round 233 integrated outputs 10–17 as ordered editable clones. Its 250-page export is 7,945,372 bytes (SHA256 `a007efc7788bd553da58f4d677480796fe374d6169cf53c56e8bc586e8b4896c`). Later inspection found malformed custom paths on page 17/output 18. The initial repair generator omitted three straight connectors and did not remove imported stray object 306. Round 239 corrected the generator and repaired outputs 10–18 in place. Readback confirms 140 editable curve segments, six straight segments, and 23 arrowheads per slide. The [Round 233 review map](final-batches/batch-02-round233-test-anatomy-build-review.csv), [Round 239 repair map](final-batches/batch-02-round239-test-anatomy-path-repair.csv), [repair script](repair_batch02_test_anatomy_slide4_diagram.py), [output 19 generator](repair_batch02_test_anatomy_slide5_first_state.py), and [active diagnostic](final-batches/batch-02-diagnostic.md) record the sequence and repairs.

The Round 239 generator rebuilds 20 lower-diagram curves as 140 editable line segments, adds all three source straight connectors as six editable segments, and adds 23 editable arrowhead triangles. It removes source objects 283–304 plus stray malformed object 306 on outputs 10–18; nodes, labels, code, title, legend, and target region remain native. The source PDF SHA256 is `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`. Always verify the canonical WIP ID, current revision, and target slide IDs before a revision-guarded write. Earlier 404 errors came from the malformed saved ID.

## Rounds 232–233 — first native build-state integration and order-map correction

Round 232 cloned native slide `p3` four times, moved the editable clones before the retained final state, and trimmed each body at exact paragraph boundaries. It preserved title/body/rule as native elements, kept the source paragraph styling, and removed bullet formatting from the empty terminal paragraph. The first-state clones had native readback showing one, two, three, and four cumulative announcement paragraphs in order; pages 3–7 were visually inspected against exact Fall PDF page 2. The [Round 232 map](final-batches/batch-02-round232-gameplan-build-review.csv) records the positions and states.

Round 233 uses native final slide `p5` as the source for the ten-state diagram. Its 70 live page elements map to the source shape IDs; the nine hidden-object lists in the build manifest cover only IDs 308–316 and all map to existing editable objects. Duplicate the slide with an explicit ID mapping for every element, move the clones before the retained final state, then delete only the future shapes prescribed for each partial state. Preserve slide 1/10 already present on `p4`; a structural readback after duplication revealed the existing state before text/visibility edits. The first duplicate attempt created one extra copy of 1/10; it was removed in the same revision-guarded content batch before visual review. Final native readback confirmed eight inserted 2/10–9/10 clones, 62–69 elements, retained state 10/10, and the correct adjacent order.

A text-only monotonic map can confuse a static source slide and a build state when both share the same title/body. Here the static source slide 3 (output 8) is absent. Google PDF page 8 visually resembles it, but the prior native readback identifies that page as `p4`, source slide 4 state 1/10 (output 9). Round 236 documents this text/visual ambiguity; the Round 233 native identity controls the map. Keep the text-alignment file as a diagnostic only; reconcile through native slide IDs, object/content readback, exact source page imagery, and build sequence. The corrected post-Round236 map reports 250 Google PDF pages, 356 outputs, and 106 missing outputs without duplicate positions; native readback for the current WIP remains unavailable.

The connected PDF export after Round 233 still needs local materialization. Its first helper run returned a streamed-reference copy path; an added generic `exec_command` poll wrapper then blocked the helper's TTY receiver before it could transfer the PDF. That run was terminated without a local PDF. Do not wrap the helper's `exec_command`: its file receiver must return a session immediately to accept data frames. Use the documented fetch-only bounded `include_base64: true` wrapper, removing stale `file_uri`/`download_url` references only when a valid inline PDF payload is present. After materialization, let the helper's 30-second `pdftoppm` wait return; verify the saved PDF with `pdfinfo` and check the renderer's completion locally instead of issuing another Drive fetch.


## Round 231 — stale prompt removal and missing-state reconciliation

The live Batch 2 WIP remains the same project-root native presentation, ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`. Round 231 found 27 unmapped copies of “When to stop testing? How much testing is necessary?” across WIP pages 4–38. The exact Fall PDF contains no such prompt. Revision-guarded `deleteObject` requests removed the 27 shapes from the existing WIP. A fresh 238-page Google PDF (7,862,536 bytes, SHA256 `b51a381ff51aed07f9074355ff9fe9393535a4d46ed17e54e385103cb12a4d84`) and native readback at revision `UAu5yGStq9Hgpg` confirm removal and all 1,017 speaker-note runs at 9 pt. The [repair map](final-batches/batch-02-round231-stale-prompt-repair-review.csv) records the affected pages; the 120 dpi early-page contact sheet is under ignored `out/.build/`.

Round 231 compared the live WIP PDF with the full 356-slide local R119 candidate and found 118 mapped states absent from the 238-slide live deck. The [alignment CSV](final-batches/batch-02-round231-live-wip-alignment.csv) is a monotonic text-match diagnostic only; verify native content and order while integrating each missing state into the same deck. Continue from output 3 in source order. The stale-prompt fix does not close the missing-state gap, output 298's source exception, or Batch 2's full visual and acceptance gates.

## Rounds 222–230 — Input Space slides 49–57, outputs 313–356 (focused reviews passed)

R222 output 313 is one static state for Keynote slide 49 / exact Fall PDF page 44: editable title/body, formula text, a 5×3 native table, two blue lines, two editable bullets, and 9 pt notes. R223 outputs 314–319 are six cumulative states for slide 50 / Fall page 45; all six were inspected in order and the final state matches.

R224 output 320 / slide 51 / Fall page 46 retains an editable 5×4 table. R225 outputs 321–327 / slide 52 / Fall page 47 and R226 outputs 328–334 / slide 53 / Fall page 48 each contain seven cumulative text states; the slide 53 formula is editable. R227 outputs 335–339 / slide 54 / Fall page 49 contains five editable text states. R228 outputs 340–347 / slide 55 / Fall page 50 contains eight cumulative diagram states; boxes, text and curved relation connectors remain native, while one source-derived image per state contains only unsupported AppleSymbols marks.

R229 repaired outputs 348–350 / slide 56 / Fall page 51 after the current WIP render showed malformed imported nested diagram paths. The tracked [repair generator](repair_batch02_inputspace_slide56_diagram.py) crops only the lower diagram region from the exact Fall PDF, inserts it, and removes the broken imported diagram objects. The recap title/body remain editable. All three pages were checked in a fresh Google PDF; notes read 9 pt. This supersedes the historical Round 168 visual claim for its 160-slide revision.

R230 outputs 351–356 / slide 57 / Fall page 52 contains six cumulative editable text states. All six Google pages were checked in source order, with the final state compared to exact page 52. The latest Google PDF at revision `U7VtyfQIdGrbyw` has 238 pages, 7,866,836 bytes, SHA256 `ff628d7888eec767cc8c3a0fcdd55af25abfb45bb1a487f1866d29b88d51cdaa`. See [R222–R230 review maps](../../README.md#final-batch-workspace-and-acceptance-records). Continue full-deck review from page 1; the output 298 source-revision discrepancy and Batch 2 acceptance gate remain open.

## Round 220 — Input Space slide 47, outputs 304–309 (focused review passed)

The six outputs occupy WIP pages 186–191 and map seven source chunks in order: the last two chunks reveal the same complete final paragraph and therefore share state 6/6. All six pages were checked against build order and Google export; the final state was compared with exact Fall PDF page 42. Text/rule remain editable, all notes read 9 pt, and no slide-specific exception remains. See the [six-row review map](final-batches/batch-02-round220-slide47-review.csv). Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43.

## Round 219 — Input Space slide 43, output 303 (focused review passed)

Output 303 / WIP page 185 / Keynote slide 43 / Fall PDF page 41 is one complete static state. The editable prompt, code, rotated blue card and 3×9 table match the exact PDF. Native notes are 9 pt. See the [review map](final-batches/batch-02-round219-slide43-review.csv).

## Round 218 — Input Space slides 41–42, outputs 301–302 (focused review passed)

Both static outputs match exact Fall PDF pages 39–40. Native tables, code, prompt and 9 pt notes were read back; see the [two-row review map](final-batches/batch-02-round218-slides41-42-review.csv).

## Round 217 — Input Space slide 40, output 300 (focused review passed)

Output 300 / WIP page 182 matches exact Fall PDF page 38: editable discount-code example and prompt, with 9 pt notes. See the [review map](final-batches/batch-02-round217-slide40-review.csv).

## Round 216 — Input Space slide 38, output 299 (focused review passed)

Output 299 / WIP page 181 matches exact Fall PDF page 37: title and all seven editable example bullets in order; 9 pt notes. The source/build map now records it as one static state with no animation builds. See the [review map](final-batches/batch-02-round216-slide38-review.csv).

## Round 215 — Input Space Keynote slide 37, output 298 (best-available-source review)

Output 298 is WIP page 180 / source Keynote slide 37 / Fall PDF page 36, one All-at-Once state. Native readback confirms editable source text, a native 3×5 table, four example values, two triangle pictures, a rule, and 9 pt notes. The current WIP is readable and follows the selected Keynote content. Fall PDF page 36 has the table without examples; page 37 has a separate seven-item list. These pages do not provide an exact same-slide reference for the combined Keynote layout. Keep the complete-deck manual export request in [MANUALLYCONVERT.md](../MANUALLYCONVERT.md); this documented source exception remains open for final acceptance. See the [one-row review map](final-batches/batch-02-round215-slide37-review.csv).

## Round 214 — Input Space Keynote slide 36, outputs 295–297 (focused review passed)

The three cumulative states occupy WIP pages 177–179 / Fall PDF page 35. At revision `RgXSo9Y7ZzvrZQ`, native IDs `p75`, `b2r148s2_slide`, and `b2r148s3_slide` are ordered and editable; all have 2×5 tables and 9 pt notes. Pages were rendered at 150 dpi and reviewed against the exact PDF. No slide-specific exception remains. See the [three-row review map](final-batches/batch-02-round214-slide35-review.csv). Continue to output 298.

## Round 213 — Input Space slide 34, outputs 285–294 (focused review passed)

Outputs 285–294 occupy WIP pages 167–176 and represent seven cumulative paragraph states followed by the header, first-row, and second-row table states for Keynote slide 34 / Fall PDF page 34. The ten-slide group was already in the native WIP; no rebuild or re-import was needed. Readback at revision `RgXSo9Y7ZzvrZQ` confirms all ten ordered IDs, editable Source Sans Pro text and native tables, and 9 pt notes. A current Google PDF export was rendered at 150 dpi and compared with the exact Fall page. The final table values and progression match; no slide-specific exception remains. See the [ten-row review map](final-batches/batch-02-round213-slide34-review.csv). This was the next group at Round 213; Round 214 reviewed outputs 295–297, then Round 215 reviewed output 298. These were the next rows at Round 215; R216–R220 have since reviewed outputs 299–309. Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43.

## Round 212 — Input Space slide 33, outputs 276–284 (focused review passed)

Outputs 276–284 occupy WIP pages 158–166 and represent all nine ordered cumulative paragraph states from Keynote slide 33 / Fall PDF page 33. The tracked [native repair generator](repair_batch02_inputspace_slide33_native.py) restores bold Step 1, source list indents, line spacing, and the final sentence width on the existing slides. A fresh 238-page Google PDF at revision `RgXSo9Y7ZzvrZQ` was visually checked at 150 dpi against the exact Fall PDF. The final export is 7,451,997 bytes, SHA256 `8267700b7fa876834ea72d9a2f6dc6634dc8ec3d6e8ab87a92ceb3ddcfc1d3e9`. Native readback confirmed order, editable Source Sans Pro text, title/icons/rule, and 9 pt notes. No slide-specific exception remains. Continue at output 285 / WIP page 167 / source slide 34. See the [nine-row review map](final-batches/batch-02-round212-slide33-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv).

## Round 209 — Input Space slide 32, output 275 (focused review passed)

Output 275 is WIP page 157 / existing native slide `p72`, representing one complete static state for source Keynote slide 32 / exact Fall PDF page 32. The tracked [native repair generator](repair_batch02_inputspace_slide32_native.py) restores Source Sans Pro title/body styles and keeps the code editable in the project-verified Source Code Pro 21 pt. Google accepted the native `Menlo` family in readback but exported it as Times New Roman, visibly compressing the code; inspect the Google PDF's embedded font list, not native family metadata alone. Source Code Pro embeds and reproduces the Menlo line widths.

The imported code text-box outline was 27 px too wide and 53 px too tall. Its text remains in the original editable object; the repair hides only the defective outline and adds a separate editable dashed rectangle measured against the exact source page. Measure frame bounds on all four sides, as well as text baselines, before concluding geometry matches. The poster image, code, syntax colors, title, and body remain editable native objects. Native readback confirms eight page elements and 9 pt speaker-note runs.

The fresh connected Google PDF is 238 pages, 7,451,870 bytes, SHA256 `12c8c5cb656be8d16e3899ab3c425097d945aca42a3441f4f6cc5c18864d3b5c`; deck revision `pn2_2cLrzsH4dA`. WIP page 157 was rendered at 150 dpi and compared with exact Fall PDF page 32 (source SHA256 `e910f209459127af4b79c1fe4378af48b9d8fa0e917c60c6`). Text baselines align within two PDF points and frame bounds within four pixels on the 2134×1600 render. The [review map](final-batches/batch-02-round209-slide32-review.csv) records source chunks, native objects, notes, PDF evidence, and repairs. No slide-specific exception remains. This was the next group at the Round 209 checkpoint; Round 212 has since reviewed outputs 276–284. Continue at output 285 / WIP page 167 / source slide 34.

## Round 204 — Input Space slide 31, outputs 268–274 (focused review passed)

The same project-root native WIP has 238 slides at revision `cv8OCIXYgVcfkg`. Outputs 268–274 occupy WIP pages 150–156 and represent the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 31 / exact Fall PDF page 31. The tracked [repair generator](repair_batch02_inputspace_slide31_native.py) restores editable title/body/rule geometry, Source Sans Pro styling, emphasis, nesting, and spacing on the existing slides. A negative 85 pt `indentEnd` on the longest nested paragraph keeps its final “and” on the source line without resizing the font or stretching the text. Native readback confirms all seven text objects, zero image fallbacks, and 9 pt notes at revision `cv8OCIXYgVcfkg`.

The fresh Google PDF has 238 pages, 7,451,218 bytes, SHA256 `9f24a98e25df43519d65cd99ccfd45f006537ded9154f246f3200f82cfc5f2b5`. Pages 150–156 were rendered at 150 dpi and reviewed against exact Fall PDF page 31 (source SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The whole-deck renderer stopped after page 26, so the seven affected pages were rendered directly from the already complete Google PDF. The [seven-row review map](final-batches/batch-02-round204-slide31-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record each state, native slide, page, notes, and evidence. No slide-specific exception remains. Batch 2 is unaccepted; continue at output 275 / WIP page 157 / source slide 32.

## Round 203 — Input Space slide 30, outputs 261–267 (focused review passed)

The same project-root native WIP now has 238 slides at revision `h5sD44oCvD4S7Q`. Outputs 261–267 are the seven cumulative paragraph states for `04-408st-input-space-partitioning.key`, source Keynote slide 30 / Fall PDF page 30, at WIP pages 143–149. Existing slides `r137s1`–`r137s7` were repaired in place; no duplicate final-batch deck or image fallback was created.

The tracked [native repair generator](repair_batch02_inputspace_slide30_native.py) restores the editable 67 pt Arial centered title, the missing blue underline as a native rectangle, and editable 36 pt Arial body text. It restores the source bold and blue runs, widens the text frame to keep “knowledge” on one line, and aligns first-line and text indents separately. Set paragraph `spacingMode` to `NEVER_COLLAPSE` before relying on `spaceAbove`; Google collapsed those values under `COLLAPSE_LISTS`. The final WIP’s 150 dpi page projections closely match the exact source, with paragraph rows within a few pixels. Native readback confirms three editable objects per state (title, body/list, rule), cumulative text in source order, zero image objects, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,220 bytes, SHA256 `186d5ad1336d19645eb89edd6b2fb11b3fc38ebfc1317d713be4585f579851f5`. It was exported through the connected no-curl helper. The helper saved the complete valid PDF but its whole-deck `pdftoppm` run failed after page 35; pages 143–149 were rendered directly at 150 dpi and all seven were inspected against the exact Fall PDF page 30 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The [seven-row review map](final-batches/batch-02-round203-slide30-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) preserve source chunk IDs, build state, native readback, PDF evidence, and repair route. No slide-specific exception remains. Batch 2 is unaccepted; continue at output 268 / WIP page 150 / source slide 31.

## Historical Round 195 — Input Space slide 29, output 260 (focused review at prior WIP revision; superseded by Round 296)

The existing native slide `p69` is output 260 / WIP page 142. It represents the one-chunk All-at-Once source build, so it remains one static output. The fresh 238-page Google PDF at revision `yhYuS-FtsR_2dQ` was rendered at 150 dpi and compared with exact Fall PDF page 29 (SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). The title, body text and wraps, blue emphasis, underlined labels, 4×5 editable table, cell values, borders, and overall layout match. Native readback confirms four editable top-level objects, zero images, and 9 pt notes at that prior WIP revision. The later Round 296 current-WIP review found that Google import had reduced body text from 36 to 32 pt, dropped bold runs, and changed bullet/text geometry; Round 296 repaired and rechecked the current output 260.

The [Round 195 map](final-batches/batch-02-round195-slide29-review.csv) records source chunk `2250874`, the final build state, native readback, and PDF evidence. Batch 2 remains unaccepted. Continue at output 261 / WIP page 143 / source slide 30, which expands into seven ordered paragraph states. See the [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv).

## Round 194 — Input Space slide 28, outputs 256–259 (focused review passed)

The tracked [native generator](repair_batch02_inputspace_slide28_native.py) duplicated the live final slide `p68` with unique slide and element IDs, ordered the clones before the retained final state, then removed the editable table from the first three and trimmed future body paragraphs. Outputs 256–258 show paragraph 1, paragraphs 1–2, and paragraphs 1–3; output 259 retains the populated 3×4 table. Native readback confirms 238 slides at revision `yhYuS-FtsR_2dQ`, pages 138–141 in source order, no image fallbacks, and 9 pt speaker-note runs.

The fresh Google PDF has 238 pages, 7,450,137 bytes, SHA256 `df2221bb5888d3c416bc53ec3da3ece7d7fab0d1a18f433325bc4d8a8795a32d`. Pages 138–141 were rendered at 150 dpi; all four were reviewed against exact Fall PDF page 28 and the four-state source/build map. Progressive paragraph visibility, emphasis, final table contents, and geometry pass. The R133 pilot provided the prior state map; its exact-revision PDF remains a reference if a later visual question arises. No image fallback was needed.

One ordering detail is now reproducible: chained `duplicateObject` requests preserve clone order, but the final clone must be moved before the retained source slide. After reading the resulting outline, moving clone `r194o258` to insertion index 139 produces `r194o256`, `r194o257`, `r194o258`, then `p68`. Verify the live outline after every structural write. Batch 2 remains unaccepted; continue at output 260 / WIP page 142 / source slide 29. See the [four-row review map](final-batches/batch-02-round194-slide28-review.csv) and [native request generator](repair_batch02_inputspace_slide28_native.py).

## Round 193 — Input Space slide 27, output 255 (focused review passed)

The exact source sequence audit found that source slide 27 / Fall PDF page 27 was missing between source slide 26 and slide 28. The live 234-slide WIP had source slide 28 at page 137. Round 193 duplicated the repaired page 136 in place as `r193o255`, removed the 11 editable line segments and one editable triangle representing source26's clip57 lower-left connector, and retained the rest of the native diagram. The same project-root WIP now has 235 ordered slides at revision `onMexxUwqeFVtA`; output 255 is WIP page 137 and slide28 begins at page 138.

Native readback confirms 215 page elements, including 183 editable lines and 18 editable triangles, zero images, and a blank notes body with its ordinary-space run at 9 pt. The fresh full Google PDF has 235 pages, 7,445,927 bytes, SHA256 `e9fe586f81e0a49226ab8cb00668be380afa9c997d04542f8c42f5bd55ef8311`. Output 255 passed focused review at 150 dpi against exact Fall PDF page 27. The next group is outputs 256–259 / WIP pages 138–141: four ordered states for source slide 28. See the [Round 193 map](final-batches/batch-02-round193-slide27-review.csv) and [native request generator](repair_batch02_inputspace_slide27_native.py). Batch 2 remains unaccepted; full-deck review, map/order reconciliation, all-slide 9 pt note audit, exceptions, and acceptance remain open.

## Round 192 — Input Space slide 26, output 254 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide26_native.py) reads the exact Fall PDF page 26 vector SVG and repairs the existing `p67` in place. Google had imported 18 custom connector curves with malformed bounds and omitted one of the 19 source paths. The repair removes only those broken custom paths and recreates the 19 curves from PDF Béziers as 191 editable 2 pt straight-line segments, then adds all 19 source arrowheads as editable triangles. It widens and recenters the three `b1`–`b3` boxes to 72 pt so their subscript digits do not wrap, and applies the source-matched -13 degree transform to the callout text while keeping `not` bold. The R131 body width and dark-gray editable “one” remain. No slide was flattened; slide count/order remain 234, and the note reads at 9 pt. The source PDF checksum is `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.

The fresh full Google PDF has 234 pages, 7,432,466 bytes, SHA256 `e96771302e0092774839ac85baca7ddc5fadf795f4152198327414d363071084`. WIP page 136 was rendered at 120 dpi and compared with exact Fall PDF page 26. The callout, text wraps, labels, connector paths, arrow directions, input partitions, and diagram regions pass focused review; there is no image fallback. The source white-outline effects on “Black Box / SUT” and “one” remain documented readable editable approximations. See the [Round 192 review map](final-batches/batch-02-round192-slide26-review.csv) and the [356-row map](final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 255 / WIP page 137 / Fall page 27 / Input Space slide 27.

## Round 191 — Input Space slide 25, output 253 (focused review passed)

The [native repair generator](repair_batch02_inputspace_slide25_native.py) integrates the R130 pilot repairs into existing slide `p66`, recreates the missing `b4` text box, and restores 19 black connector arrowheads as editable native triangles. The arrowhead vertices were measured from a PDF-to-SVG vector rendering; identify each tip from the adjacent connector direction before building triangles, then compare at full size. Native readback confirms slide position 135, 37 top-level page elements, zero images, editable Source Sans Pro text, four 28 pt bold subscript labels in 72 pt boxes, and a 9 pt note.

The fresh Google PDF has 234 pages, 7,428,335 bytes, SHA256 `c733f987d6fada7a86093fe8a8926ebc70f708605b69da450995df56b65c9d61`. WIP page 135 was rendered at 150 dpi and reviewed against exact Fall PDF page 25 (source PDF SHA256 `e910f209459127af4b79c1fe43778af48b9d8fa0e917c60c6`). Focused review passes with no image fallback. Google import does not preserve the source white-outline effects around “Black Box / SUT” and “one”; readable editable dark-gray/black text remains the recorded approximation. The [Round 191 review map](final-batches/batch-02-round191-slide25-review.csv) records native readback and PDF evidence. Continue at output 254 / WIP page 136 / Fall page 26.

## Round 190 — Input Space slide 24, outputs 251–252 (focused review passed)

The same project-root WIP now has 234 ordered slides at revision `WGLDQIp84JVf_A`. The two states at pages 133–134 passed focused review against the R129 native pilot and exact Fall PDF page 24. Native title/body, emphasis, bullet markers, diagram, callout text and shapes remain editable; both notes read back at 9 pt and neither slide uses an image fallback. The question text is Source Sans Pro 32 pt and rotated -13 degrees to match the source callout. The fresh 234-page Google PDF is 7,427,586 bytes, SHA256 `d906e9d8c15244c096e89835279b2fbdc92ffad926c83b3a883577680e6ffaf5`. Continue at output 253 / WIP page 135 / Fall page 25 / Input Space slide 25; 104 outputs remain.

## Round 189 — Input Space slide 23, output 250 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide23_native.py) repaired the existing static source slide `p63` in place at WIP page 132; order and slide count did not change. The R128 pilot established Source Sans Pro 59 pt title, body sizes 36/34/34 pt, 72 pt label boxes, and 9 pt notes. Full WIP text and label readback confirms those styles, four bold/color ranges, subscript digits, 23 native page elements after repair (17 source elements plus six marker overlays), and 9 pt speaker notes. Google import enlarged native bullet glyphs when restoring body text. Three small editable white masks and black ellipse markers measured from source/WIP render centers restore source bullet scale without rasterizing text or diagram. The word “one” was set to editable black because the source’s outlined white effect imported invisible.

The fresh full Google PDF has 234 pages, 7,427,624 bytes, SHA256 `19d460819d2a7e12eaf1044ab79ad20005c172794289ea49664a82fd3dd4ff3f`. WIP page 132 was rendered at 150 dpi and inspected against exact Fall PDF page 23 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Title, line wraps, body spacing, source emphasis, editable marker placement, labels, and diagram match. One difference remains: native black “one” replaces the source white outline effect that Google Slides does not retain. See the [Round 189 review map](final-batches/batch-02-round189-slide23-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Continue at output 251 / WIP page 133 / Fall page 24 / Input Space slide 24.

## Round 187 — Input Space slide 21, outputs 233–239 (focused review passed)

The tracked [native request generator](repair_batch02_inputspace_slide21_native.py) created six ordered copies of `p61`, retained `p61` as the seventh state, and restored Source Sans Pro title/body styling, bold emphasis, paragraph indents, and 9 pt notes. Native readback confirms outputs 233–239 at WIP pages 115–121, with 2/4/6/8/10/12/14 editable marker overlay objects respectively and all seven notes at 9 pt. The native outline confirms the seven content states remain in source order.

The first R186 marker pass used a 720 pt page width; it was visibly displaced because this deck's live page size is 1024×768 pt. R187 removed those misplaced shapes and added corrected editable white masks and ellipse markers measured from the 2134×1600 px Google/source renders using the actual page width. The underlying list paragraphs and all content remain editable; no page was rasterized. Reuse the live `pageSize` from `get_presentation` for future pixel-to-point conversions; do not assume a 720 pt widescreen page.

The fresh Google PDF has 225 pages, 7,339,379 bytes, SHA256 `303037227ee0414eab5b9c3b4dfd6e38f541725b5843e8b7fcb64f0a546292d3`. All seven WIP pages were rendered at 150 dpi and inspected against exact Fall PDF page 21 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Cumulative text/build order, title and body typography, emphasis, bullet scale/position, and wraps pass focused review. See the [seven-row review map](final-batches/batch-02-round187-slide21-review.csv) and updated [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 240 / WIP page 122 / Fall page 22 / Input Space Keynote slide 22.

## Round 185 — Input Space slide 20, output 232 (focused review passed)

Round 185 repaired native slide `p60` in place at WIP page 114. The tracked [native request generator](repair_batch02_inputspace_slide20_native.py) restores Source Sans Pro and bold emphasis, widens four tree labels while preserving their centers, and reconstructs all seven decision-tree branches as editable native lines. Google imported the source freeform strokes without arrowheads and changed the shallow rightmost curve into a straight line. Six branches use one native line each; the source Bézier uses 24 short editable line segments, with the arrowhead only on its first segment. The former preset curve was deleted, and all seven imported custom outlines were set `NOT_RENDERED` so they remain recoverable. Native readback confirms the 24 segment objects, their 2 pt black strokes, arrow placement, and the speaker-note text at 9 pt. A first replacement request batch was atomically rejected because it attempted to recreate six already existing line IDs; re-read the slide and revision after a rejected update, then target only the objects needing repair.

The WIP remains 219 ordered slides at revision `-JAQkk34rJcs7w`. The fresh Google PDF is 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`. Output page 114 was rendered at 150 dpi and inspected against exact Fall PDF page 20 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); title, text, formulas, label geometry, arrows, and curve match. See the [one-row review map](final-batches/batch-02-round185-slide20-review.csv) and [updated 356-row map](final-batches/batch-02-expanded-slide-map.csv). Focused review passes; Batch 2 remains unaccepted.

## Round 184 — Input Space slide 19, outputs 226–231 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide19_native.py) duplicated the live `p59` slide five times, placed the retained `p59` last, and trimmed later paragraphs to make six ordered static states. Outputs 226–231 occupy WIP pages 108–113 as `r184o226`–`r184o230` and `p59`; the deck has 219 slides at final revision `hvyZ-ixAgCRxNg`. The [six-row review map](final-batches/batch-02-round184-slide19-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) map each output to its source build chunk, native slide, page position, editability, notes, and evidence.

Native readback confirms the six cumulative states in source order; the title, narrative, code, formula, and 3×4 table remain editable, all 12 table values remain present, and every note reads back at 9 pt. Two import mismatches were repaired in place across all six states: `predicate` now keeps its purple color and bold emphasis, and table separators use the source PDF's vector stroke widths (6 pt blue frame, 3 pt header and first-column separators, 2 pt remaining inner verticals, 1 pt body-row separator). For Google Slides table borders, a `RIGHT` update over a multi-column range changed only the range's outside edge; each distinct inner edge needs its own one-column range request.

The first delete-text request used end index 273 and was atomically rejected because Google Slides reserves the final paragraph newline and reported the editable text length as 272. The corrected range ends at 272. Trimming also left inherited bullets on blank terminal paragraphs in partial states; `deleteParagraphBullets` removed those markers, and all six readbacks now contain no empty bullet. Preserve the final newline, inspect every partial state after trimming, and remove inherited bullet formatting from any empty terminal paragraph.

The fresh Google PDF has 219 pages, 7,324,246 bytes, SHA256 `03b70bb368dc5eda7530a97f9dbb4407451ac4916cc93278cdd61ccace27fdc2`. The helper saved the complete PDF but stopped its whole-deck raster at page 47; pages 108–113 were rendered directly at 150 dpi and inspected. Outputs 226–230 follow the decoded Keynote paragraph order; output 231 matches exact Fall PDF page 19 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The [review map](final-batches/batch-02-round184-slide19-review.csv) records the evidence and no slide-specific exception remains. The complete Batch 2 visual review is still open. Continue at output 232 / WIP page 114 / Fall page 20 / Input Space Keynote slide 20.

## Round 183 — Input Space slide 18, output 225 (focused review passed)

The tracked [native repair generator](repair_batch02_inputspace_slide18_native.py) applied 72 revision-guarded style/layout updates to existing source slide `p58`; this single All-at-Once state did not change slide count or order. Output 225 remains WIP page 107, followed by output 226 / `p59` at page 108. Native readback confirms the editable 4×5 table contains all 20 expected values, with Source Sans Pro styling, centered paragraphs, and MIDDLE cell alignment. The title and body use Source Sans Pro; the slanted banner is Source Sans Pro 30 pt bold white; code remains Source Code Pro 25 pt. The existing `p58_source_portrait` already matched the exact source crop and was preserved without image requests. The speaker-note text and newline runs remain 9 pt.

The fresh Google PDF has 214 pages, 7,313,211 bytes, SHA256 `02cc75a406f3760e07e66fdadf2589e74a09e963f0a8f14d31300a1c59c23926`. Page 107 was rendered at 150 dpi and visually compared with exact Fall PDF page 18 (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); line wraps, mixed emphasis, code bubble, slanted banner, table, and portrait match. The [one-row review map](final-batches/batch-02-round183-slide18-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record the repair, readback, and evidence. At the Round 183 checkpoint, work continued at output 232 / WIP page 114 / Fall page 20 / Keynote slide 20. Batch 2 remains unaccepted; use the current queue above.

## Historical Round 182 — Input Space slide 17, outputs 217–224 (focused review passed)

The tracked [native request generator](repair_batch02_round182_slide17_native.py) expanded source slide `p57` into eight states. Native readback confirms revision `Nn-MqqcCTm7mmA`, 214 ordered slides, outputs 217–224 at WIP pages 99–106, the portrait on all states, signature from state 2, table columns increasing from one through five in states 3–7, and Key Idea text only in state 8. All eight notes read back at 9 pt. Text, table, and picture objects remain native/editable. The pale-blue rectangle is a static source object and stays visible before the Key Idea text; its overlap with body text is a source-layering limitation, so do not turn it into an invented build. The fresh Google PDF is 7,313,279 bytes, SHA256 `e9eacb3573628556a998a3d126add3ead348ea4ef515c8be8ae7d4ae533cfe04`; pages 99–106 passed 150 dpi focused review and state 8 matches exact Fall PDF page 17. See the [Round 182 review map](final-batches/batch-02-round182-slide17-review.csv), [source/build map](final-batches/batch-02-expanded-slide-map.csv), and [generator](repair_batch02_round182_slide17_native.py). At the Round 182 checkpoint, output 225 was next; Rounds 183–184 later passed. Subsequent checkpoints supersede that pointer; use the current queue above. Batch 2 remains unaccepted.

## Historical Round 181 — Input Space slide 16, outputs 212–216 (focused review passed)

## Historical Round 180 — Input Space slide 15, outputs 210–211 (focused review passed)

Round 180 integrated the first-diagonal and completed-X states into the same root WIP. Native readback confirms 203 slides at revision `9LYIMh9mkhQ_LA`, with output 210 at WIP page 92 (`r179o210`) and output 211 at page 93 (`p55`). Text/table/diagram content remains native and editable; the source-matched photo crop is the only image-backed region. Labels are 22 pt, table widths and the null box were repaired. On output 211, replacing the image in place rendered it too small; recreating that image with explicit size/position and sending it behind other objects fixed the import. Both 9 pt speaker notes were previously read back and were not changed. The fresh Google PDF has 203 pages, 7,286,508 bytes, SHA256 `841c1fde524ffa5e0a2e6d5a80aa7475008ef6db10d926c05ec7b5c789cb9ca1`. Pages 92–93 passed 150 dpi visual review against exact Fall PDF page 15. See the [Round 180 review map](final-batches/batch-02-round180-slide15-review.csv) and [updated 356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 212 / WIP page 94 / Fall PDF page 16 / Input Space Keynote slide 16.

## Historical Round 179 — Input Space slide 14, output 209

Round 179 applied the tracked Round 116 repair to output 209 / WIP page 91 / native slide `p54`, preserving the same full WIP. The [review map](final-batches/batch-02-round179-slide14-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record the static source state, native object, correction, readback, and source comparison. The fresh 202-page Google PDF is 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`.

At revision `pM0riyLU2eCeGg`, native readback confirms 21 page elements, an editable 3×5 table, twelve example/value and membership labels at 22 pt, widened null box geometry, and a 9 pt speaker note. Page 91 was inspected at 150 dpi against exact Fall PDF page 14 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Focused review passed at that historical checkpoint. At the later Round 184 checkpoint, the pointer had advanced to output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Later checkpoints supersede it; use the active queue above. Output 298's exact-revision discrepancy, full-deck sweep, map/order validation, note audit, and acceptance remain open.

## Historical Round 178 — Input Space slide 13, outputs 203–208 (superseded by Round 179)

Round 178 expanded live source slide `p53` into six ordered static states. Outputs 203–207 reveal the editable table columns from one to five; output 208 adds the final `∈b4` label. The [six-row review map](final-batches/batch-02-round178-slide13-review.csv), [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round178_slide13_native.py) record source/build identities, native IDs, order, repairs, readback, and review evidence. The same WIP is now 202 slides at revision `XqIo36AWp4tutw`; the fresh 202-page Google PDF is 7,414,808 bytes, SHA256 `1c21940465b40b02415ecdaef61bbddf73c5e9a11296df1d0580f211de60ff2b`.

All six pages (WIP 85–90) were inspected at 150 dpi against exact Fall PDF page 13. Native readback confirms five progressive table columns, the final label only in state six, 22 pt editable examples, and 9 pt speaker notes on every state. The six-state local package passes ZIP integrity and contains six slide and six notes parts. Focused review passed at the Round 178 checkpoint; Batch 2 remains unaccepted. At the later Round 184 checkpoint, the pointer had advanced to output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Later checkpoints supersede it; use the active queue above.

## Historical Round 177 — Input Space slide 12, outputs 198–202 (superseded by Round 178)

Round 177 expanded the existing native source slide `p52` into five ordered static build states by duplicating it four times, then applying native content and typography repairs to the same full WIP. The [five-row review map](final-batches/batch-02-round177-slide12-review.csv), [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round177_slide12_native.py) preserve source/build IDs, output/WIP positions, repairs, native readback, and PDF evidence.

Outputs 198–202 show Test Set 1, OR 1, Test Set 2, OR 2, then Test Set 3 in order. All five progressive states retain editable text, groups, table, diagram, separators, and example blocks. Import-specific typography repair restores Source Sans Pro, 34 pt body text, bold “Step 2:”, and the source-matched line break in the nested second bullet by setting its right indent to 24 pt. Native readback confirms all five speaker-note bodies are 9 pt.

The fresh Google PDF has 197 pages, 7,381,687 bytes, SHA256 `bc647a60d96faadfdcba60777e0a2dfab425d583f1c0b385561e65cf19f690b1`. Output pages 80–84 were rendered at 150 dpi and compared with exact Fall PDF page 12 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). State order, emphasis, line wrapping, table, partition diagram, and progressive example blocks match. Focused review passed at the Round 177 checkpoint; Batch 2 remains active and unaccepted. Its next pointer to output 203 was superseded by Round 178 above. Output 298's exact-revision source discrepancy, remaining full-deck sweep, map/order validation, and acceptance remain open.

### Historical ordered work and rough estimates — Round 220 (superseded by the current checkpoint and PLAN.md)

1. These were the next rows at Round 215; R216–R220 have since reviewed outputs 299–309. Continue at output 310 / WIP page 192 / Keynote slide 48 / Fall PDF page 43. Read the live outline/source map and inspect the complete source group before applying any repair. (~1 active hour)
2. Continue in source order through output 356, keeping each source deck/topic/build sequence whole. Resolve output 298’s four editable examples absent from the available PDF against the exact Keynote/build evidence. (~10–20 active hours; recalibrate after each grouped review)
3. Finish the Batch 2 full-deck visual review, source/build and native-order reconciliation, complete 9 pt notes audit, local package validation, exception log, and acceptance record before beginning Batch 3. (~3–6 active hours)
4. Maintain the current root WIP in place. Export one fresh Google PDF after each repair set, read back native objects, and inspect the affected pages at the same resolution as the best exact source. Refresh STATUS and PLAN at milestones and at least hourly during sustained work.

Refresh PLAN and STATUS at milestones and at least hourly during sustained work. These active-work estimates exclude serialized Drive pacing and external wait time. At the Round 220 checkpoint, Batch 2 was still unaccepted; it was accepted later in Round 447. Current status and next steps are in the checkpoint at the top of this runbook.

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
[R120 review map](final-batches/batch-02-round120-slide18-review.csv).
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
recorded in the [R121 review map](final-batches/batch-02-round121-slide19-review.csv).
Round 122 reviews output 232 / Input Space slide 20 against exact Fall PDF
page 20. Native Source Sans Pro / Source Code Pro, bold emphasis, and the
single-line decision-tree labels now match the source; four editable text
boxes were widened with their centers and 28 pt size preserved. Native
readback confirms 9 pt notes. The one-page Google PDF is 68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`. See the
[R122 review map](final-batches/batch-02-round122-slide20-review.csv).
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
[R126 review map](final-batches/batch-02-round126-slide21-review.csv).
Carry the local and native repairs into the same full WIP after source review;
no full-WIP write has occurred.
The tracked [`batch-02-expanded-slide-map.csv`](final-batches/batch-02-expanded-slide-map.csv)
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
[R127 review map](final-batches/batch-02-round127-slide22-review.csv).
Pilot evidence only; integrate outputs 240–249 into the same full WIP after
source review. Continue at output 250 / Input Space slide 23.

Round 128 reviews output 250 / Input Space slide 23 against exact Fall PDF
page 23. The pilot restores Source Sans Pro, keeps all three bullets at 16.2 pt,
and widens the four editable subscript-label boxes to 72 pt while preserving
their centers. All 17 native page elements remain editable; no image fallback
is used. Its one-page Google PDF is 41,504 bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`; native
readback confirms 9 pt notes and revision `pS1DIjzyyyeChg`. See the [R128
review map](final-batches/batch-02-round128-slide23-review.csv).
Pilot evidence only; integrate the repairs into the same root WIP after source
review. Continue at output 251 / Input Space slide 24.

Round 129 reviews outputs 251–252 / Input Space slide 24 against exact Fall
PDF page 24. The ordered pop/appear states remain editable. Source Sans Pro
restores title/body metrics; the first paragraph remains 36 pt and paragraphs
2–3 are 34 pt to keep the final bullet above the diagram. The two-page Google
PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; native
readback confirms revision `43cN0nvRGPnUAA`, 20/21 editable page elements, and
no image elements. See the [R129 review map](final-batches/batch-02-round129-slide24-review.csv). Pilot evidence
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
editable text is the documented approximation. See the [R130 review map](final-batches/batch-02-round130-slide25-review.csv). Integrate the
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
[`repair_batch02_round73_table_headers.py`](repair_batch02_round73_table_headers.py).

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

Round 105 verified the final state of Input Space source slide 3 in Google. Restoring Source Sans Pro 14 pt to seven editable labels corrected three import-induced wraps. Round 271 applied those updates across all 51 integrated states at outputs 111–161 and reviewed the full Google export; see the Round 271 review map. Round 106 is a pilot that removes four whitespace-only bullet paragraphs from output 162 / Input Space slide 4. Round 272 verified that the live `p44` already has exactly six visible paragraphs and no empty bullets, so the pilot change was unnecessary in the full WIP. See the [R106 repair](repair_batch02_inputspace_slide04_empty_bullets.py) and [review map](final-batches/batch-02-round106-slide04-review.csv).

Round 108 repairs the cumulative Input Space slide 7 at outputs 165–166. The
tracked PPTX repair merges the continuation into one editable text box; a
native Source Sans Pro 36 pt update restores source wraps, while Source Code
Pro 29 pt code stays editable. Both pages of the fixed two-slide Google pilot
were visually compared with exact Fall PDF page 7 (240,106 bytes; SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`). Apply
the local repair and native font correction after full-WIP reconciliation; see
[the R108 script](repair_batch02_inputspace_slide07_build_text.py)
and [review map](final-batches/batch-02-round108-slide07-review.csv).

Round 109 repairs Input Space slide 8's three cumulative states at outputs
167–169. The tracked source repair replaces the rectangular poster in each
state with the exact clipped Fall portrait and merges the final overlapping
continuation into editable text. The three-slide Google pilot restores Source
Sans Pro 36 pt natively on outputs 168–169; code stays editable in Source Code
Pro. Its 459,132-byte Google PDF (SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`) was
inspected against exact Fall page 8, and native readback confirms 9 pt notes.
Pilot evidence is recorded in the [R109 map](final-batches/batch-02-round109-slide08-builds-review.csv).
These fixes are not integrated into the full WIP.

Round 112 verifies all nine Input Space slide 9 states at outputs 170–178.
The tracked editable-path repair reverses the imported arrow directions on
outputs 174–178 so arrow 438 points from the Partition callout to “Choose” and
arrow 443 points from the Blocks callout to “block,” matching Fall PDF page 9.
Native readback confirms both arrows remain editable and every note is 9 pt.
The fresh nine-page Google pilot PDF is 65,218 bytes, SHA256
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`.
Pilot evidence is in the [R112 map](final-batches/batch-02-round112-slide09-review.csv).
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
generator](repair_batch02_inputspace_slide12_build_groups.py) and
[review map](final-batches/batch-02-round114-slide12-review.csv).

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
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](final-batches/batch-02-round115-slide13-review.csv).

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
See the [R116 repair generator](repair_batch02_inputspace_slide14_table_examples.py) and [review
map](final-batches/batch-02-round116-slide14-review.csv).

Round 117 rechecks outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Full-WIP integration and full-export review
remain open. See the [R117 review map](final-batches/batch-02-round117-slide15-review.csv).



Round 104 repairs the title stack on expanded output 109 (Input Space slide 1).
The editable title box has its translucent brown panel, is layered above the
photo and gradient, and preserves the source Bebas Neue 97 pt title. A small
exact-Fall-PDF crop restores the text-free missing photo region between the
title and lower callout panels. Native Google readback confirms the editable
title and added picture. The fresh one-page Google PDF (462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`) was
inspected against exact Fall PDF page 1. R104 remains pilot-verified and is not
integrated into the 92-slide full WIP. See the
[Round 104 diagnostic and output map](final-batches/batch-02-diagnostic.md#round-104--input-space-cover-title-and-gradient-repair).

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
[`repair_batch02_inputspace_page8_portrait.py`](repair_batch02_inputspace_page8_portrait.py).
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
[312-cell table map](final-batches/batch-02-input-space-table-map.csv)
records exact text, styling, PDF-measured geometry, and editable row/column
sizes. The generator is
[`repair_batch02_inputspace_tables.py`](repair_batch02_inputspace_tables.py).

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
[conversion runbook](SLIDE_CONVERSION.md#round-57--local-package-notes-and-live-order-reconciliation).

All 52 Batch 1 build-bearing slides were classified: 37 expand into 198
cumulative states and 15 remain static. The verified visible comment workflow
and the prior repair routes remain in the runbook. Older checkpoints below are
historical and are superseded by the acceptance record above.

Round 44 refreshed the native WIP order at revision `9XZgOPRlL04Qkg` and
confirmed 272 unique IDs match the expected candidate set. The tracked
[live-order planner](plan_batch01_wip_reorder.py) simulated 129 moves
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
in [the native notes audit](final-batches/batch-01-round45-native-note-audit.csv).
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
49–58 and the [Batch 1 acceptance record](final-batches/batch-01-acceptance.md);
these findings do not reopen Batch 1. Batch 2 is now active as recorded in the
current status above and its [diagnostic](final-batches/batch-02-diagnostic.md).

Round 39 adds a source repair for Fault/Error PDF page 24 (candidate output
130), retaining the title as editable text and replacing only its image
region. It also restores the exact Fall wording and a fitted editable body on
Fault/Error page 61 (candidate output 202); LibreOffice's substituted font
wraps the first bullet one line more than the reference, without overlapping
the state cards. Fault/Error page 69's four-state layout is also repaired in
the local candidate (outputs 224–225). The current map is
[`batch-01-round39-expanded-map.csv`](final-batches/batch-01-round39-expanded-map.csv).
Before Round 43, the 142 original WIP slides mapped in order to 142 candidate
rows. The tracked correspondence map preserves that pre-integration alignment;
the companion insertion-gap map records 130 build-state rows at 31 anchors.
Together the maps cover all 272 candidate rows, now all present in the WIP.
A full native page-element readback, including recursively collected group
text and object IDs, and the tracked
[reconciler](reconcile_batch01_wip_candidate.py) corrected 28
mappings relative to the initial Round 39 alignment; exact-source visual
review corrected two image-mask ties, for 30 total. The current gap map has
130 `source_build_state` rows at 31 insertion anchors. Every original source PDF page is represented in the current WIP. Before
Round 43, Introduction page 26 was at state 8/9 and Fault/Error pages 65 and
73 were at 7/7; Round 43 inserted the missing states, including the repaired
page 26 diagram image. The overrides are recorded in
[`batch-01-wip-visual-alignment-overrides.json`](final-batches/batch-01-wip-visual-alignment-overrides.json).
These mappings define structural integration, not visual repairs; the
full-page repair count is still unknown.

Round 40 set the existing WIP's speaker-note text to 9 pt on all 142 slides.
Native readback confirmed 339 runs at 9 pt, including an ordinary-space run
on each of the 66 previously empty notes pages. The notes-only write changed
the revision to `81I4pqOtZCYd2A` without changing visible slide content or
order; as of Round 40, the Round 34 PDF was the latest slide export. The tracked
[`speaker_notes.py`](speaker_notes.py) helper and both local builders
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
page 2–3 and page 27 states. See the [Round 39 update](SLIDE_CONVERSION.md#round-39--source-page-24-and-page-61-repairs).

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
repair. See [Round 25](SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).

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
[Round 16 record](SLIDE_CONVERSION.md#round-16--test-anatomy-repairs-and-google-review-complete),
[Round 17 record](SLIDE_CONVERSION.md#round-17--introduction-page-17-repair-pilot),
[Round 18 record](SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot),
[Round 19 record](SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot),
[Round 20 record](SLIDE_CONVERSION.md#round-20--batch-1-course-objectives-paragraph-build-pilot),
[Round 21 record](SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22 record](SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Batch 1 diagnostic](final-batches/batch-01-diagnostic.md).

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
[Drive guide](GOOGLE_DRIVE_ACCESS.md#pilot-and-final-batch-folder-organization).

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
[`README.md`](../../README.md), this plan, the Drive guide, and the conversion
runbook; both were retired on 2026-11-29. Recreate handoff files only when the
project is moving to another machine, using these maintained docs and the
current STATUS as sources. `GOAL.md` is user-owned and must not be changed
unless the user explicitly asks.

The main project README was moved from `out/README.md` to the repository-root
[`README.md`](../../README.md) on 2026-11-29. The user has updated `GOAL.md` and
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
  Tools. Their decisions are in the [selection audit](older-topic-selection-audit.csv).
  Do not append isolated older examples or criteria to Fall-covered topics.
- Use existing full-deck PDFs first and verify that they match the selected
  Keynote revision. Manual PDF export by the user is a last resort. The current
  [request list](../MANUALLYCONVERT.md) has one open request for a complete
  exact-revision PDF of Input Space Partitioning source slide 37; use the
  documented full-deck procedure and clear the entry when fulfilled.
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
  [conversion runbook](SLIDE_CONVERSION.md#full-batch-working-deck-workflow).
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
- Keep this plan, the root [README](../../README.md), and the runbook aligned with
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
  [Round 14 runbook record](SLIDE_CONVERSION.md#round-14--older-concurrency-testing-lab-introduction)
  and [older-topic decisions](older-topic-selection-audit.csv).
- Round 4 remains the full 260-slide Part 1 comparison baseline.
- Rounds 5–11 tested image recovery, code and text fit, arrows, CFG diagrams,
  subset relations, and font-fit repairs with small Google imports.
- Round 11 revision 4 covers combined slides 114–116. It keeps slide 114 as
  an unchanged control and repairs the `Program Text`, `CFG`, `true`, and
  `false` labels on slides 115–116. Google's export matches the Round 4
  control at 120 dpi; text and slide order checks passed. The final native
  deck, PDF, and page map are recorded in the
  [Round 11 runbook entry](SLIDE_CONVERSION.md#round-11--cfg-label-fit-with-original-fonts).
- The Round 11 repairs preserve the original label fonts. Removing
  unnecessary horizontal insets and disabling wrapping solved the split
  labels. A local LibreOffice check substituted a wider font because Bebas
  Neue was unavailable, so LibreOffice is an optional diagnostic renderer;
  Google's PDF is the visual acceptance render.
- The local [pilot audit script](google-slides-pilot/audit_conversion_pilot.py)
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
  [Google API evidence](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).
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
  month. See the [Round 15 record](SLIDE_CONVERSION.md#round-15--fall-test-anatomy-linux-keynote-diagnostic).
- The nine local editable batch PowerPoints now sit directly in
  `out/combined/`, with ranges in `editable-parts-manifest.json`. All 17
  Google presentations formerly at the shared folder root were confirmed by
  metadata as pilots or disposable tests and moved into its `Pilots`
  subfolder. The shared folder root is reserved for final batches. The local
  and Drive locations are described in the
  [pilot folder guide](google-slides-pilot/README.md).
- All project Markdown files, every relevant conversion/repair/audit script,
  source map, manifest, and working folder are linked from the
  [root README](../../README.md).
- The initial source crosswalk is at
  [source-version-crosswalk.csv](source-version-crosswalk.csv). It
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
  [fall-source-metadata.csv](fall-source-metadata.csv). All 57
  candidate rows now have recorded use/exclude outcomes; exact source/build
  mapping and conversion remain open.

## Historical planned work and estimates

This older roadmap preserves earlier estimates and checkpoints; it is not the live queue. Use the Round 289 checkpoint above and the ordered work in `out/PLAN.md`.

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
time. At that historical planning checkpoint, Batch 2 was unaccepted; current status is in the checkpoint at the top of this runbook.

These estimates exclude waiting time between API calls and assume each pilot
needs no unexpected repair cycle. Confidence is lower for untested Google
behavior and for full-deck visual review.

| Order | Work | Estimate | Exit condition |
| ---: | --- | --- | --- |
| 1 | **Complete 2026-11-25.** Record content-selection outcomes for all 57 source-deck candidates and the older-only topics. | 2–4 hours · medium | Every candidate has a use/exclude decision. Six complete older-only units are selected: archived Concurrency Testing Lab Introduction, Verified Distributed Systems, Semantic/Latent Concurrency Bug Detection, Record and Replay, Deterministic Execution, and Static Testing Tools. The mixed Regression/Integration and stale Fall 2025 Review decks are excluded whole. Do not repeat selection; exact source/build mapping is a batch conversion task. See the [source-deck audit](source-deck-topic-audit.csv) and [older-topic audit](older-topic-selection-audit.csv). |
| 2 | **Complete 2026-11-25.** Resolve the concurrency build around combined slides 205–206 using the latest Keynote export and the existing Round 4 Google PDF. | 45–90 min · medium | Confirmed: Keynote export pages 19–20 and Google PDF pages 205–206 show the first comic panel followed by the complete comic. Two distinct picture/crop objects preserve the ordered build; no new import is needed. See the [build audit](SLIDE_CONVERSION.md#animationbuild-audit-combined-slides-205206). |
| 3 | **Complete 2026-11-25 (technical pilot only).** Reconstruct four older Test Case Minimization pages to test editable math and Google font rendering. | 45–90 min active · medium | Rev2 readback confirmed four ordered editable slides with no images; all four Google PDF pages were inspected. Round 12 is a conversion-method sample, not final content; Fall is the selected complete TCM source. |
| 4 | **Complete 2026-11-25 (diagnostic only).** Test the explicit Linux LibreOffice `.key`-to-PPTX route using Fall Test Anatomy, then import into Google Slides. | 1–3 hours active · medium | Round 15 identified the repeated question, slide 9 overlay, and valid newer quote/build page; Round 16 applies targeted repairs. See [Round 15](SLIDE_CONVERSION.md#round-15--fall-test-anatomy-linux-keynote-diagnostic). |
| 5 | **Removed as a separate gate.** Do not build and measure an integrated legacy Part 1 before the final batch sequence. Use existing scale evidence and measure the actual Batch 1 workflow instead. | 0 min | No standalone Part 1 import is required to begin Batch 1. |
| 6 | **Complete 2026-11-25.** Verify Part 2 rev3: 232-slide native readback, Google PDF, and full-page regression comparison against rev2. | 30–90 min · low | 232 slides/pages confirmed. Only the intentional fixes on slides 214 and 216 changed; both rendered panels and editable text were reviewed. Evidence is linked from the [Drive guide](GOOGLE_DRIVE_ACCESS.md#part-2-scale-import-and-pdf-transfer). |
| 7 | **Complete 2026-11-25 (source/conversion pilot).** Import the complete Fall Lab 1 tutorial, expand and map its builds, verify native order/notes, and inspect the Google PDF. | 45–90 min active · medium | Complete: 40 source slides became 62 ordered slides; paragraph states 8/6/11 and the AFL screenshot zoom pair are mapped. All 62 Google PDF pages were inspected. Spring Lab 2 tutorial is comparison-only. The Oct 30 handout vs Nov 3 syllabus deadline conflict remains open. See [Round 13](SLIDE_CONVERSION.md#round-13--fall-lab-1-fuzzing-source-and-build-mapping). |
| 8 | **Complete 2026-11-25 (older-topic import pilot).** Import the complete archived concurrency-testing lab introduction, map it, and compare every Google-rendered page with the PPTX source. | 45–90 min active · medium | Complete: 28 ordered slides and 28 Google PDF pages; all pages visually reviewed against the source's local diagnostic PDF. No layout repair needed. The source has no notes or timed animation. See [Round 14](SLIDE_CONVERSION.md#round-14--older-concurrency-testing-lab-introduction). |
| 9 | **Complete 2026-11-26.** Review all 38 pages of the Round 16 Google export against the current Keynote-derived deck and September PDF where applicable; repair verified defects. | Complete · 0 min remaining | All 38 map rows have close review. Repairs cover slide 1's banner, slide 2's empty bullets and line fit, diagram regions on slides 4–5, agenda bullets on 7 and 38, and the blank code row on 25. Google shows `3.` on the restored blank row; source PDF leaves it unnumbered. The audit passes page order/count, requested text, and slide 6's unchanged XML/pixel control. See [Round 16](SLIDE_CONVERSION.md#round-16--test-anatomy-repairs-and-google-review-complete). |
| 10 | **Complete 2026-11-26.** Set the 16 conceptual boundaries from the closed selection audit and Fall syllabus. | Complete · 0 min remaining | [BATCH_BOUNDARIES.md](BATCH_BOUNDARIES.md) records the ordered groups, complete source topics, Week 12 Midterm 2 review and Week 15 Floyd/Dafny source gaps, and six older-only units. Confirm those source gaps before the affected batches; do not substitute an unrelated topic. Every final batch gets a full-slide, solid pale-yellow (`#FFF2CC`) editable divider before each original deck. Center the exact filename in 24 pt bold Arial and the following topic in 28 pt regular Arial; map each divider separately. |
| 11 | **Complete 2026-11-29.** Accept Batch 1 and update the in-place native deck title and records. | Complete · 0 min remaining | The 272-slide native deck is accepted in the project root. The user confirmed output 29 / `p26` is fine; no correction was needed. See the [acceptance record](final-batches/batch-01-acceptance.md). |
| 12 | **In progress.** Batches 1–5 accepted. Continue conversion, repair, upload, and acceptance with Batch 6, then Batches 7–16 in order. | Batch 6: estimate not recalibrated | Each batch requires a complete source/build map, package checks, native order and notes readback, full Google PDF review, documented repair/exception dispositions, independent second pass, and acceptance before its name changes. Finish all 16 batches. |
| 13 | Use the no-curl large-PDF fallback only if a real batch export exceeds the direct response limit. | Conditional: 30–90 min if needed | Try the documented `files.download` LRO or authenticated browser route for that batch. Do not run a standalone size test and do not split a whole deck/topic just to fit the limit. |

## Historical open issues snapshot — Round 185

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 247 inserted outputs 47–50 as cumulative states 1/5–4/5 and retained native p18 at output 51 as 5/5; pages 47–51 were reviewed against exact Fall Test Anatomy PDF page 16. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 271 ordered slides at revision `K7t2tXo2KwBuUA`. The fresh Google PDF has 271 pages, 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`; pages 47–51 are visually reviewed, notes read at 9 pt, and source objects remain editable. The helper stopped bulk rendering after 58 PNGs, but all five target page images were produced and inspected. Native readback confirms their order. The map now has 271 unique, contiguous live positions; 85 of 356 output rows still lack live WIP positions. Round 247 also corrected output 9 / p4 from a duplicate page-8 assignment to page 9, based on fresh native order readback. No Drive or LibreOffice permission is pending; the sandbox usage run failed at 14:47 while loading Codex `/status`, and the platform-escalated retry at 14:58 timed out; current percentages are unavailable (last successful 97%/100% is historical). Recent canonical Drive reads, writes, and exports succeeded; no recent request returned 404. Continue at output 52. Full-batch review, output 298 exact-source comparison, notes audit, exceptions, and acceptance remain open.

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

## Archived link aliases

Earlier project notes linked to round-specific headings that were later consolidated. These explicit anchors keep those references working and direct readers to the current authoritative batch record or workflow guide. Historical next-step notes remain historical; use the current checkpoint at the top of this runbook and `out/PLAN.md` for active work.

<a id="2026-12-01-png-review-render-cleanup"></a> **Archived reference `2026-12-01-png-review-render-cleanup`:** [project navigation and current guidance](../../README.md).
<a id="animationbuild-audit-combined-slides-205206"></a> **Archived reference `animationbuild-audit-combined-slides-205206`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="batch-1-reusable-conversion-and-repair-method"></a> **Archived reference `batch-1-reusable-conversion-and-repair-method`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="fall-pdf-coverage-and-keynote-preview-limits"></a> **Archived reference `fall-pdf-coverage-and-keynote-preview-limits`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="full-batch-working-deck-workflow"></a> **Archived reference `full-batch-working-deck-workflow`:** [project workflow and repair guidance](../../README.md).
<a id="input-space-partitioning-source-review"></a> **Archived reference `input-space-partitioning-source-review`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="repair-route-decision-local-source-repairs-in-place-google-wip-edits"></a> **Archived reference `repair-route-decision-local-source-repairs-in-place-google-wip-edits`:** [project workflow and repair guidance](../../README.md).
<a id="round-10--coverage-diagrams-and-typography"></a> **Archived reference `round-10--coverage-diagrams-and-typography`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-11--cfg-label-fit-with-original-fonts"></a> **Archived reference `round-11--cfg-label-fit-with-original-fonts`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-12--editable-test-case-minimization-supplement"></a> **Archived reference `round-12--editable-test-case-minimization-supplement`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-13--fall-lab-1-fuzzing-source-and-build-mapping"></a> **Archived reference `round-13--fall-lab-1-fuzzing-source-and-build-mapping`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-14--older-concurrency-testing-lab-introduction"></a> **Archived reference `round-14--older-concurrency-testing-lab-introduction`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-147--input-space-slide-34-build-integration"></a> **Archived reference `round-147--input-space-slide-34-build-integration`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-148--input-space-pdf-page-35-three-state-repair-and-wip-integration"></a> **Archived reference `round-148--input-space-pdf-page-35-three-state-repair-and-wip-integration`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-15--fall-test-anatomy-linux-keynote-diagnostic"></a> **Archived reference `round-15--fall-test-anatomy-linux-keynote-diagnostic`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-16--test-anatomy-repairs-and-google-review-complete"></a> **Archived reference `round-16--test-anatomy-repairs-and-google-review-complete`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-17--introduction-page-17-repair-pilot"></a> **Archived reference `round-17--introduction-page-17-repair-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-18--batch-1-introduction-paragraph-build-pilot"></a> **Archived reference `round-18--batch-1-introduction-paragraph-build-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-180--input-space-slide-15-outputs-210211-focused-review-passed"></a> **Archived reference `round-180--input-space-slide-15-outputs-210211-focused-review-passed`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-19--batch-1-course-grading-paragraph-build-pilot"></a> **Archived reference `round-19--batch-1-course-grading-paragraph-build-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-20--batch-1-course-objectives-paragraph-build-pilot"></a> **Archived reference `round-20--batch-1-course-objectives-paragraph-build-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-21--batch-1-introduction-mixed-bannerquestion-build"></a> **Archived reference `round-21--batch-1-introduction-mixed-bannerquestion-build`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-22--batch-1-introduction-page-18-imageheadline-build"></a> **Archived reference `round-22--batch-1-introduction-page-18-imageheadline-build`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-23--batch-1-introduction-page-12-ai-policy-build"></a> **Archived reference `round-23--batch-1-introduction-page-12-ai-policy-build`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-24--batch-1-divider-import-and-visual-standard"></a> **Archived reference `round-24--batch-1-divider-import-and-visual-standard`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-25--batch-1-course-grading-table-typography"></a> **Archived reference `round-25--batch-1-course-grading-table-typography`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-28--batch-1-google-verification-pilot-for-build-states"></a> **Archived reference `round-28--batch-1-google-verification-pilot-for-build-states`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-29--batch-1-cover-photo-and-panels-in-full-wip"></a> **Archived reference `round-29--batch-1-cover-photo-and-panels-in-full-wip`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-39--source-page-24-and-page-61-repairs"></a> **Archived reference `round-39--source-page-24-and-page-61-repairs`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-4--checked"></a> **Archived reference `round-4--checked`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-40--9-pt-notes-on-every-slide-and-structural-insertion-pilot"></a> **Archived reference `round-40--9-pt-notes-on-every-slide-and-structural-insertion-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-41--full-native-map-reconciliation-and-state-edit-pilot"></a> **Archived reference `round-41--full-native-map-reconciliation-and-state-edit-pilot`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-42--build-operation-classification-and-api-operation-tests"></a> **Archived reference `round-42--build-operation-classification-and-api-operation-tests`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-45--full-wip-final-order-write-and-readback"></a> **Archived reference `round-45--full-wip-final-order-write-and-readback`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-46--native-speaker-notes-verification"></a> **Archived reference `round-46--native-speaker-notes-verification`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-47--full-wip-google-export-and-visual-scan"></a> **Archived reference `round-47--full-wip-google-export-and-visual-scan`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-48--visible-native-slides-comment-workflow"></a> **Archived reference `round-48--visible-native-slides-comment-workflow`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-49--full-wip-google-export-and-visual-scan"></a> **Archived reference `round-49--full-wip-google-export-and-visual-scan`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-51--introduction-page-26-build-sequence-and-arrow-repair"></a> **Archived reference `round-51--introduction-page-26-build-sequence-and-arrow-repair`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-54--faulterror-page-69-body-alignment"></a> **Archived reference `round-54--faulterror-page-69-body-alignment`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-57--local-package-notes-and-live-order-reconciliation"></a> **Archived reference `round-57--local-package-notes-and-live-order-reconciliation`:** [Batch 1 diagnostic and repair record](final-batches/batch-01-diagnostic.md).
<a id="round-59--batch-2-input-space-page-8-portrait-and-text-repair"></a> **Archived reference `round-59--batch-2-input-space-page-8-portrait-and-text-repair`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-60--batch-2-input-space-page-2-native-bullet-repair"></a> **Archived reference `round-60--batch-2-input-space-page-2-native-bullet-repair`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-61--batch-2-input-space-page-3-graph-repair-and-static-candidate-rebuild"></a> **Archived reference `round-61--batch-2-input-space-page-3-graph-repair-and-static-candidate-rebuild`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="round-9--control-flow-graphs"></a> **Archived reference `round-9--control-flow-graphs`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="round-94--batch-2-slide-17-source-matched-layout-repair-pilot"></a> **Archived reference `round-94--batch-2-slide-17-source-matched-layout-repair-pilot`:** [Batch 2 diagnostic and source/build record](final-batches/batch-02-diagnostic.md).
<a id="run-and-evaluate-a-google-roundtrip"></a> **Archived reference `run-and-evaluate-a-google-roundtrip`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="static-analysis-and-coding-standards-source-review"></a> **Archived reference `static-analysis-and-coding-standards-source-review`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="symbolic-execution-and-concolic-source-review"></a> **Archived reference `symbolic-execution-and-concolic-source-review`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).
<a id="test-case-minimization-source-review"></a> **Archived reference `test-case-minimization-source-review`:** [Google Drive access and conversion evidence](GOOGLE_DRIVE_ACCESS.md).

## Batch 6 Round 105 — outputs 24–27 source cross-check

Fresh Google Slides API outline and PDF export confirmed a 78-slide Batch 6 WIP at revision `Q-1IoHsuHCr9OA`. Exact Mutation PDF source pages 15, 16, and 17 were compared with outputs 24, 25, and 27 respectively. Output 26 is an added full-slide visual reference copied from exact source page 16, immediately after output 25. The reference render is page 26 of the API PDF; its 4:3 source image shows the three mutant panels and coupling-effect text without the blue callout. The original native output 25 was intact at that checkpoint. Output 27 was editable source page 17 and showed overlapping test expressions and displaced panel labels. Output 25 also showed title/citation fit problems. This dated checkpoint was superseded by Round 107 below. The API PDF at `out/.build/wip-batch-06/round105-output25-clean-build/sourcefinal.pdf` is 3,841,977 bytes, SHA256 `143ba33af51a8b284846c27157ba2c2fa66b6a9cd2dfb734513ca97c78d0afff`.

## Batch 6 Round 107 — outputs 25 and 27 targeted repair

Fresh Slides API readback confirmed the 78-slide live WIP. Output 27 (native `p18`, source PDF page 17) had severe import defects: code text and mutant labels overlapped. Its visual layer is now a full-slide source-matched PNG, with the editable text/code objects retained under the overlay. A fresh Google PDF frame compares with the exact source raster at 1.1% MAE. This is an individual-slide image fallback after native repair proved unreliable; builds 7–9 remain separate progression slides.

Output 25 (`p17`, source page 16) also had malformed heading, callout, and leader imports. The faulty native callout shape and leader were removed; an exact source-frame image was placed full-bleed above the retained editable title/body/code/citation text and test-result icons. Fresh API readback confirms 70 page elements, all text objects still present, the three result-icon images, and the 9 pt notes run. The fresh 78-page API PDF is 4,338,976 bytes, SHA256 `b69aa782bc23672601f48a569bbd56e055f4eec036ec2d75b430993d12e19890`. At 120 dpi, output 25 compares to exact source page 16 at MAE 294.9/65535 (0.45% of the 8-bit range); content fills the slide and has no clipping. The rendered frame verifies appearance; the underlying native text remains available but may still need transform/style cleanup for practical editing. This fallback preserves fidelity while conversion continues. Batch 6 remains WIP pending full source/build reconciliation and page-by-page review.


### Batch 6 Round 126 — output 45 / page 25 cumulative build expansion

Fresh API readback before the geometry repair confirmed 92 slides. Four native copies of `p26` were inserted before its complete final frame. Outputs 45–48 progressively add the question, professor-mistake example, effective-test objective, then the mutation strategy/examples/type-safety rationale; output 49 is the complete original frame. The source audit records Keynote order 30 / slide ID `2860744`, nine chunks, seven events, including an automatic professor-image drop-build. API note readback confirms 9 pt `Soundtrack:` scripts on all five instructional states, each followed by `=====` and the original blank note suffix. The 92-row source map and 13-row crosswalk record the current order and source correspondence. A fresh 92-page Slides API PDF at revision `j37xbfDIwvWVoA` (4,320,532 bytes; SHA256 `801c309a7c58f7e60b5a6134d06a4d0549964fd6e17310551d51893256114feb`) was rendered and checked at 120 dpi; outputs 45–49 pass after the final phrase and professor photo repairs. See the [five-row visual ledger](final-batches/batch-06-round126-page25-visual-review.csv).

Historical checkpoint (superseded): Outputs 50–51 were the complete source frames for pages 26–27 before build states were added. The 92-page PDF at revision `BTknY34W9oosFg` is not the current deck or full acceptance evidence.

### Batch 6 Round 139–141 — orders 31–32 build-state work

**Round 151 correction (2026-12-14):** Direct inspection of outputs 53–60 from the post-overlay export corrected the earlier baseline claim. Output 55 contains only the two blue arrows; the title, guard examples, and original program do not render. Their text objects remain in API readback, so this is a rendering defect, not missing source text. Output 54 and 56 are blank; outputs 53, 57, and 60 show the full composition, while outputs 58–59 show M2-only. The source audit specifies six ordered changes: (1) wipe the M3 code panel; (2) reveal the baseline min program; (3) reveal M2; (4) wipe M2; (5) reveal M3; (6) reveal its label. Output 55 is not a valid baseline. Rebuild order 32 from the complete source while preserving the editable elements, then render and review all states in order.

**Round 152 API repair:** Added full-frame source-derived image overlays to outputs 54–56 through one revision-guarded Slides API update. The prepared frames show baseline (both mutants masked), M2-only (M3 masked), and M3-only (M2 masked), respectively; all imported native objects remain underneath. Fresh API readback confirms the three image objects on their intended slides and the 101-slide order is unchanged. The post-write PDF file reference repeatedly stalled during local transfer; pre-repair visual inspection remains the last reliable visual evidence. Do not treat the mask write as passed until a fresh render is inspected.

**Adjacent source/build mapping:** Keynote order 33 / source page 28 / native `p29` has five All-at-Once chunks: hide the existing M2 panel, reveal the first two variable-substitution examples, reveal the next two examples, wipe the last example group, then show the variable-substitution mutant panel. The current final-frame API readback contains the full selected source content and its full-frame overlay is verified against the Fall page. Ordered intermediate states are still pending. Order 34 / page 29 / `p30` has six All-at-Once chunks for the crashing-operator examples; its complete source overlay is verified against the Fall page, while the intermediate sequence remains pending.

The Round 150 post-overlay PDF was fetched through Drive API at 04:07 Indianapolis after the 04:03 live revision (101 pages, 4,526,468 bytes, SHA256 `0b9a1a6d4ca3698b0e42197cb29d06b60d68d0c88a48aa1c754c389f1df92efd`). Outputs 61–62 (`round150-061.png`, `round150-062.png`) were visually inspected at 120 dpi against exact Fall pages 28–29 and measure 1.61% and 1.45% MAE. Those overlays pass visual comparison; order 32 and remaining deck review stay open.

At the beginning of this work, the deck had 96 slides at revision `YERBhtfOQHWYgw`; output 53 baseline failed visual rendering at that checkpoint. Order 31 / page 26 is outputs 50–52: baseline `b6p27clean_base`, M1 state `b6p27clean_m1`, and full editable frame `p27`. Outputs 50–51 were visually inspected in the earlier 120 dpi API export; `p27`’s M2 panel was restored as native editable shapes/text and fits the lower-right frame. Notes on both generated states retain 9 pt narration, `=====`, and the original blank suffix. The complete frame is legible, with a remaining font/style difference in M2 code noted for later comparison.

Order 32 / page 27 had an iterative recovery with retained diagnostic copies. The current live revision is `N-c72xYF1u-D0g`; the 101-row map matches every native slide ID and position. Outputs 53–60 are: `SLIDES_API377795233_0` (full composition duplicate), `SLIDES_API2140914604_0` (intended M2-only), `b6p28round139_base` (intended baseline), `SLIDES_API1673608130_0` (intended M3-only), `SLIDES_API156206953_0` (full-composition diagnostic), `p28` (complete original), and two failed clones. Round 151 inspected all eight renders from the post-recovery 101-page API PDF at 120 dpi: output 55 renders only the two blue arrows; outputs 54 and 56 are blank; outputs 53, 57, and 60 show full composition; outputs 58–59 show M2-only. The source audit specifies six ordered changes: wipe M3, reveal the original min program, reveal M2, wipe M2, reveal M3, and reveal its label. This sequence is not currently represented reliably and needs a native rebuild. The M2 slide’s notes retain the original suffix after `=====` and three explicit 9 pt runs. Do not accept order 32 until every repaired state is verified from a fresh API export.

Output 61 / Fall source page 28 (`p29`) had overlapping fragments that made the left examples and bottom code regions collide. A full-slide exact source-frame image overlay was successfully added through Slides API as `b6p29sourceframe`; native editable elements and notes remain underneath. The subsequent 101-page PDF fetched through Drive API at 04:07 Indianapolis was generated after the 04:03 live revision. Its output 61 render matches the exact source frame with a 1.61% mean absolute pixel difference at 120 dpi.

Output 62 / Fall source page 29 (`p30`) also had code/explanation overlap. Exact source-frame image overlay `b6p30sourceframe` was successfully added through Slides API; original elements and notes remain. The same post-overlay PDF render matches the exact source frame with a 1.45% mean absolute pixel difference at 120 dpi. Batch 6 remains WIP; the full source/build, visual, notes/order/package, and acceptance gates remain open.

### Batch 6 Round 153–156 — source/build map and layout repairs

The live API source map contains 101 unique native slide IDs in the exact current order. Outputs 63–66 map to Keynote orders 35–38: source IDs `2936710` (5 chunks), `2956210` (5 By-Row builds), `2692282` (6 By-Paragraph builds), and `2692294` (8 chunks). A local 90 dpi render of outputs 63–66 from the Round 150 API PDF was visually inspected. Output 63 clips its mutant examples at the lower edge; output 64 has a malformed table with entries wrapping through cells; output 65 is legible without visible overlap; output 66 has colliding explanation phrases. Exact selected Fall source pages 30–33 were rendered at 120 dpi and show the intended layouts clearly.

Output 66’s three phrases `Inevitable`, `Requires b != a`, and `Requires b > a` were moved into separate rows and resized from 32 pt to 26 pt through a revision-guarded Slides API update. Fresh API readback confirms the new positions and styles at revision `gGoggJx7WO1Gyg`; rendered verification remains pending because current Drive export references stall during local transfer. Output 63–64 repairs and progression-state expansions remain open. The 101-row source map records the four mappings and visual findings. Batch 6 has not passed full visual review or acceptance.


### Batch 6 Round 211 — order 32 partial native-layer repair and verification (2026-12-14)

Round 211 removed the two full-slide images and M3 panel objects from output 55, the full-slide image and both mutant panels from output 56, and the M2 panel plus its full-slide image from output 58. It also removed the three premature M3 label objects from output 57. The fresh Round 211 API PDF had 106 pages, 6,505,921 bytes, SHA256 `258e28b46bf3f8ebb412fd7086d9c825cbeffd7a568ff7d3d6330580d600e01e`. Round 212's fresh 120 dpi render at revision `aVd0kNVlGCNYLw` corrects the earlier visual assessment: outputs 53–58 each match their expected source state, in order (baseline; M2 code; labeled M2; baseline after M2 wipe; M3 code; labeled M3). Output 57 now correctly has M3 code without its label. Round 212 evidence is in `.build/wip-batch-06/round212-live-order32/`; the [six-state review](final-batches/batch-06-round210-order32-visual-review.csv) and [106-row source map](final-batches/batch-06-wip-source-map.csv) are current. Outputs 59–64 remain retained diagnostics. Batch 6 still needs source/build reconciliation, whole-deck visual review, independent pass, notes/order/package checks, and acceptance.

### Batch 6 Round 210 — order 32 export and review correction (2026-12-14)

The live deck was read through Slides API at revision `P0oOYD_5lhfq5A` before Round 211 (details above). The Round 210 API PDF is 106 pages, 7,292,339 bytes, SHA256 `20011bbd2d3357c9ecde14029540a2b2af7e48ea108e31a42c06dc2bee08f222`; later inspection established that outputs 53–55 fail their intended cumulative states, and none of the six outputs passed at that checkpoint. The [Round 210 visual review](final-batches/batch-06-round210-order32-visual-review.csv), [106-row source map](final-batches/batch-06-wip-source-map.csv), and [six-state plan](final-batches/batch-06-round181-order32-state-plan.csv) record those findings. The source audit confirms the event order: wipe M3, reveal M2 code, reveal M2 label, wipe M2, reveal M3 code, reveal M3 label. Round 211 then changed outputs 55, 56, and 58; see the current revision, export, and exact findings above. Do not use this historical Round 210 render as evidence that later states passed.

Outputs 59–64 remain retained diagnostics/partial reconstructions outside the six-event sequence; output 62 is malformed. Round 212 verified outputs 53–58, and Round 213 verified the corrected order-32 state sequence again; all six focused checks pass. They remain WIP until full Batch 6 review and acceptance. No diagnostics were deleted. Output 22's API render mismatch is resolved in Round 213. Layout defects at 24, 25, and 27, complete Batch 6 review, independent pass, and notes/order/package audit remain open. Round 210 artifacts are in `.build/wip-batch-06/round210-live-fresh-export/`; Round 211 artifacts are in `.build/wip-batch-06/round211-live-repair-export/`; Round 212 artifacts are in `.build/wip-batch-06/round212-live-order32/`; Round 213 artifacts are in `.build/wip-batch-06/round213-output22-verify/`.
