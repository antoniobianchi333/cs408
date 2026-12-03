THE MOST IMPORTANT THING IS THAT I NEVER STOP UNTIL ALL THE SLIDES ARE CONVERTED AND TESTED!!!!!!!!!!!!!

If a Drive/Slides call returns 404, double-check and correct the exact ID against fresh CS 408 project-root metadata or the canonical link, then retry a read before diagnosing access. Keep working on independent tasks while resolving it. See [Google Drive access](out/combined/GOOGLE_DRIVE_ACCESS.md).

# COMPLETION REQUIREMENT — DO NOT STOP EARLY

**Keep working until all slides in the final reconciled course set—including
every complete older topic absent from Fall and every meaningful animation
state—have been converted to Google Slides and verified against their
sources and Google exports. Do not stop after documentation, planning,
pilots, or partial batches.**

**Never stop before all 16 batches are accepted. No reason is a good reason to
stop early; record a blocked dependency, continue independent work, and resume
the dependent step as soon as it is available.**

The final delivery target is **16 conceptual batches**, roughly one lecture
week each. Keep every original source deck and topic whole; adjust batch slide
counts to preserve those boundaries.

**Finish batches in order.** Complete each batch end to end—source/build map,
conversion, repairs, local checks, Google import, native readback, Google PDF,
page-by-page review, and documentation—before beginning the next batch. Apply
the same gate to all 16 batches. Every full batch deck, including its WIP
working copy, belongs directly in the shared Google Drive folder root, one
level above `Pilots`. Use `CS408 Batch <n> - WIP - needs fixes` for an active
full-batch deck; rename that same file only after acceptance, using
`CS408 Batch <n> - accepted - <descriptor>`. Use `Pilots` only for small
isolated test decks.

**Google file-transfer rule:** Never use `curl` or another shell/network
downloader for Drive files or signed references. Use the connected Drive
stream, authenticated browser download, or paced native thumbnails. Keep Drive
requests paced and cut batches only between complete source decks and topics.
The exact cause and recovery steps are in
[the Drive access guide](out/combined/GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

**Required separator-slide style:** Put one editable separator before every
original source deck in a final batch. Give it a full-slide, solid pale-yellow
`#FFF2CC` background, a centered exact source filename in 24 pt bold Arial,
and the following topic in centered 28 pt regular Arial. Keep both text boxes
editable and give them explicit rectangle geometry so Google Slides retains
them. This larger, high-contrast style makes deck boundaries easy to spot.
The [batch boundary rules](out/combined/BATCH_BOUNDARIES.md) and
[conversion runbook](out/combined/SLIDE_CONVERSION.md#round-24--batch-1-divider-import-and-visual-standard)
record the implementation and import check.

## Slide-conversion project navigation

This top-level README is the single project-wide navigation hub. Nested
`README.md` files remain only as focused instructions for their batch, pilot, or
course-material folders.

- [Current plan, checkpoint, estimates, and open issues](out/PLAN.md)
- [Live project STATUS Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)

**Current checkpoint — 2026-12-02 20:35 EST Indianapolis time; Round 259 focused review completed for the unchanged 290-slide WIP.**
`GOAL.md` remains unchanged as instructed. Its dated “Current starting point” and manual-export-list statement describe an earlier Batch 1 snapshot; the live status, current batch, and next action are maintained here and in `out/PLAN.md`. The current [`MANUALLYCONVERT.md`](out/MANUALLYCONVERT.md) has one open Batch 2 request for a complete exact-revision Input Space PDF.
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 257 expanded Test Anatomy Keynote source order 27 / exact Fall PDF page 26 into outputs 78–80 as three ordered cumulative paragraph states. Rounds 258–259 reviewed outputs 81–82 / source orders 28–29 / exact Fall PDF pages 27–28 as static slides: both source sequence rows have zero builds/chunks and no transition; native `p29`/`p30` are in order with source picture/title objects and 9 pt notes; Google PDF pages 81–82 visually match the exact Fall pages. No repair or export was needed. Native readback remains at revision `je_Fbhs539Wopw`, with 290 ordered slides. The latest checked Google PDF remains the Round 257 290-page export (8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`). The source/build map has 290 contiguous live positions and 66 outputs awaiting integration. Recent Drive listing, metadata, Slides reads, and exports succeeded with no 404; no Drive or LibreOffice permission is pending. If a 404 recurs, verify the exact ID against fresh project-root metadata or its canonical link, correct any copied-ID error, and retry a read before diagnosing access. At 20:13 Indianapolis time, `python3 codex_usage.py read` exited with `TimeoutError`; current percentages are unavailable and 97%/100% is historical. Continue at output 83 / source order 30 / exact Fall PDF page 29. Full-batch page review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open.
- [Final 16 batch boundaries](out/combined/BATCH_BOUNDARIES.md)
- [Batch 2 Round 257 outputs 78–80 review](out/combined/final-batches/batch-02-round257-test-anatomy-slide27-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide27_native.py)
- [Batch 2 Round 258 output 81 review](out/combined/final-batches/batch-02-round258-test-anatomy-slide28-review.csv)
- [Batch 2 Round 259 output 82 review](out/combined/final-batches/batch-02-round259-test-anatomy-slide29-review.csv)
- [Batch 2 Round 256 output 77 review](out/combined/final-batches/batch-02-round256-test-anatomy-slide26-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide26_visual.py)
- [Batch 2 Round 255 eight-state review](out/combined/final-batches/batch-02-round255-test-anatomy-slide25-review.csv) · [native build/visual repair generator](out/combined/repair_batch02_test_anatomy_slide25_native.py)
- [Batch 2 Round 254 static-slide review](out/combined/final-batches/batch-02-round254-test-anatomy-slide24-review.csv) · [title fit repair](out/combined/repair_batch02_test_anatomy_slide24_titles.py) · [editable green-bullet repair](out/combined/repair_batch02_test_anatomy_slide24_bullet_colors.py) · [bullet alignment repair](out/combined/repair_batch02_test_anatomy_slide24_bullet_alignment.py)
- [Batch 2 Round 253 static-slide review](out/combined/final-batches/batch-02-round253-test-anatomy-slide23-review.csv) · [native headline repair generator](out/combined/repair_batch02_test_anatomy_static_slide23_visual.py)
- [Batch 2 Round 252 seven-state review](out/combined/final-batches/batch-02-round252-test-anatomy-slide22-review.csv) · [native geometry/build repair generator](out/combined/repair_batch02_test_anatomy_slide22_native.py)
- [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md) · [Round 251 static-slide review](out/combined/final-batches/batch-02-round251-test-anatomy-slide21-review.csv) · [Round 251 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide21_visual.py) · [Round 250 static-slide review](out/combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv) · [Round 250 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide20_visual.py) · [Round 249 static-slide review](out/combined/final-batches/batch-02-round249-test-anatomy-slide19-review.csv) · [Round 249 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide19_visual.py) · [Round 248 five-state review](out/combined/final-batches/batch-02-round248-test-anatomy-slide18-review.csv) · [Round 248 generator](out/combined/repair_batch02_test_anatomy_slide18_native.py) · [356-row live map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
- [Conversion and repair runbook](out/combined/SLIDE_CONVERSION.md)
- [Google Drive access and export procedure](out/combined/GOOGLE_DRIVE_ACCESS.md)
- [Google Slides pilot folder guide](out/combined/google-slides-pilot/README.md)
- [Combined source collection maps and audits](#source-and-slide-mapping)
- [Final batch maps and records](out/combined/final-batches/README.md)
- [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md) · [acceptance record](out/combined/final-batches/batch-01-acceptance.md)
- [Batch 2 Round 180 build and repair generator](out/combined/repair_batch02_round179_slide15_builds.py) · [Round 180 review map](out/combined/final-batches/batch-02-round180-slide15-review.csv) · [Round 179 review map](out/combined/final-batches/batch-02-round179-slide14-review.csv)
- [Batch 2 Round 204 slide 31 review map](out/combined/final-batches/batch-02-round204-slide31-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide31_native.py)
- [Batch 2 Round 209 slide 32 review map](out/combined/final-batches/batch-02-round209-slide32-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide32_native.py)
- [Batch 2 Round 212 slide 33 review map](out/combined/final-batches/batch-02-round212-slide33-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide33_native.py)
- [Batch 2 Round 213 slide 34 review map](out/combined/final-batches/batch-02-round213-slide34-review.csv)
- [Batch 2 Round 214 slide 35 review map](out/combined/final-batches/batch-02-round214-slide35-review.csv) · [Round 215 source discrepancy review](out/combined/final-batches/batch-02-round215-slide37-review.csv)
- [Batch 2 Round 222–230 review maps](out/combined/final-batches/README.md#active-batch-2-checkpoint) · [Round 229 diagram repair generator](out/combined/repair_batch02_inputspace_slide56_diagram.py) · [Round 222 review map](out/combined/final-batches/batch-02-round222-slide49-review.csv) · [Round 223 review map](out/combined/final-batches/batch-02-round223-slide50-review.csv) · [Round 224](out/combined/final-batches/batch-02-round224-slide51-review.csv) · [Round 225](out/combined/final-batches/batch-02-round225-slide52-review.csv) · [Round 226](out/combined/final-batches/batch-02-round226-slide53-review.csv) · [Round 227](out/combined/final-batches/batch-02-round227-slide54-review.csv) · [Round 228](out/combined/final-batches/batch-02-round228-slide55-review.csv) · [Round 229](out/combined/final-batches/batch-02-round229-slide56-review.csv) · [Round 230](out/combined/final-batches/batch-02-round230-slide57-review.csv) · [Round 216–220 review maps](out/combined/final-batches/batch-02-round216-slide38-review.csv) · [Round 217](out/combined/final-batches/batch-02-round217-slide40-review.csv) · [Round 218](out/combined/final-batches/batch-02-round218-slides41-42-review.csv) · [Round 219](out/combined/final-batches/batch-02-round219-slide43-review.csv) · [Round 220](out/combined/final-batches/batch-02-round220-slide47-review.csv)
- [Batch 2 active diagnostic](out/combined/final-batches/batch-02-diagnostic.md) · [356-row source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv) · [Round 147 review map](out/combined/final-batches/batch-02-round147-slide34-review.csv) · [Round 148 review map](out/combined/final-batches/batch-02-round148-slide35-review.csv) · [Round 149 source/build review](out/combined/final-batches/batch-02-round149-slide36-review.csv) · [Round 150 poster review](out/combined/final-batches/batch-02-round150-poster-review.csv) · [Round 151 slide 37 review](out/combined/final-batches/batch-02-round151-slide37-review.csv) · [Round 152 slide 38 review](out/combined/final-batches/batch-02-round152-slide38-review.csv) · [Round 153 slide 39 review](out/combined/final-batches/batch-02-round153-slide39-review.csv) · [Round 154 slide 40 review](out/combined/final-batches/batch-02-round154-slide40-review.csv) · [Round 155 slide 41 review](out/combined/final-batches/batch-02-round155-slide41-review.csv) · [Round 156 slide 42 review](out/combined/final-batches/batch-02-round156-slide42-review.csv) · [Round 157 slide 43 review](out/combined/final-batches/batch-02-round157-slide43-review.csv) · [Round 158 slide 44 review](out/combined/final-batches/batch-02-round158-slide44-review.csv) · [Round 159 slide 45 review](out/combined/final-batches/batch-02-round159-slide45-review.csv) · [Round 160 slide 45 repair review](out/combined/final-batches/batch-02-round160-slide45-review.csv) · [Round 161 slide 46 font review (superseded)](out/combined/final-batches/batch-02-round161-slide46-review.csv) · [Round 162 slide 46 bullet review](out/combined/final-batches/batch-02-round162-slide46-review.csv) · [Round 163 slide 46 review](out/combined/final-batches/batch-02-round163-slide46-review.csv) · [Round 164 historical slide 47 review](out/combined/final-batches/batch-02-round164-slide47-review.csv) · [Round 165 review for outputs 321–334](out/combined/final-batches/batch-02-round165-slide48-review.csv) · [Round 166 review for outputs 335–339](out/combined/final-batches/batch-02-round166-slide49-review.csv) · [Round 167 review for outputs 340–347](out/combined/final-batches/batch-02-round167-slide50-review.csv) · [Round 168 review for outputs 348–350](out/combined/final-batches/batch-02-round168-slide51-review.csv) · [Round 169 review for outputs 351–356](out/combined/final-batches/batch-02-round169-slide52-review.csv) · [Round 170 review for outputs 162–163](out/combined/final-batches/batch-02-round170-slides04-05-review.csv) · [Round 171 review for output 164](out/combined/final-batches/batch-02-round171-slide06-review.csv)
- [Batch 2 Round 231 repair map](out/combined/final-batches/batch-02-round231-stale-prompt-repair-review.csv) · [Batch 2 356-output live-WIP alignment](out/combined/final-batches/batch-02-round231-live-wip-alignment.csv) · [Round 231 diagnostic](out/combined/final-batches/batch-02-diagnostic.md)
- [Batch 2 Round 235 output 19 first-state generator](out/combined/repair_batch02_test_anatomy_slide5_first_state.py)
- [Batch 2 Round 236 source slide 3 mapping review](out/combined/final-batches/batch-02-round236-slide03-review.csv) · [Batch 2 Round 233 review map](out/combined/final-batches/batch-02-round233-test-anatomy-build-review.csv) · [Round 234 editable diagram-path repair generator](out/combined/repair_batch02_test_anatomy_slide4_diagram.py)
- [Batch 2 Round 194 native generator](out/combined/repair_batch02_inputspace_slide28_native.py) · [Round 194 review map](out/combined/final-batches/batch-02-round194-slide28-review.csv)
- [Batch 2 Round 193 slide 27 native generator](out/combined/repair_batch02_inputspace_slide27_native.py) · [Round 193 review map](out/combined/final-batches/batch-02-round193-slide27-review.csv)
- [Batch 2 Round 192 slide 26 native generator](out/combined/repair_batch02_inputspace_slide26_native.py) · [Round 192 review map](out/combined/final-batches/batch-02-round192-slide26-review.csv)
- [Batch 2 Round 191 slide 25 native generator](out/combined/repair_batch02_inputspace_slide25_native.py) · [Round 191 review map](out/combined/final-batches/batch-02-round191-slide25-review.csv) · [Round 190 generator and review map](out/combined/repair_batch02_inputspace_slide24_native.py) / [review CSV](out/combined/final-batches/batch-02-round190-slide24-review.csv) · [Round 189 generator and review map](out/combined/repair_batch02_inputspace_slide23_native.py) / [review CSV](out/combined/final-batches/batch-02-round189-slide23-review.csv) · [Round 188 generator and review map](out/combined/repair_batch02_inputspace_slide22_native.py) / [review CSV](out/combined/final-batches/batch-02-round188-slide22-review.csv) · [356-row source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
- [Batch 2 Round 181 slide 16 native generator](out/combined/repair_batch02_round181_slide16_native.py) · [Round 181 full-WIP review map](out/combined/final-batches/batch-02-round181-slide16-review.csv)
- [Batch 2 Round 183 slide 18 native generator](out/combined/repair_batch02_inputspace_slide18_native.py) · [Round 183 full-WIP review map](out/combined/final-batches/batch-02-round183-slide18-review.csv)
- [Batch 2 Round 184 slide 19 native generator](out/combined/repair_batch02_inputspace_slide19_native.py) · [Round 184 full-WIP review map](out/combined/final-batches/batch-02-round184-slide19-review.csv)
- [Batch 2 Round 182 slide 17 native generator](out/combined/repair_batch02_round182_slide17_native.py) · [Round 182 full-WIP review map](out/combined/final-batches/batch-02-round182-slide17-review.csv)
- [Batch 2 Round 147 native repair request generator](out/combined/repair_batch02_round147_slide34_native.py)
- [Batch 2 Round 151 slide 37 native repair generator](out/combined/repair_batch02_round151_slide37_native.py)
- [Batch 2 Round 152 slide 38 native repair generator](out/combined/repair_batch02_round152_slide38_native.py)
- [Batch 2 Round 170 agenda and legend native repair generator](out/combined/repair_batch02_round170_agenda_legend_native.py)
- [Batch 2 Round 171 page 6 agenda repair generator](out/combined/repair_batch02_round171_slide06_agenda.py)
- [Batch 2 Round 180 slide 15 build-state and repair generator](out/combined/repair_batch02_round179_slide15_builds.py) · [Round 172 page 7 native build-state repair generator](out/combined/repair_batch02_round172_inputspace_slide07_native.py)
- [Batch 2 Round 173 page 8 native build-state repair generator](out/combined/repair_batch02_round173_slide08_native.py)
- [Batch 2 Round 174 page 9 native build-state repair generator](out/combined/repair_batch02_round174_slide09_native.py)
- [Batch 2 Round 175 page 10 Key Idea line-wrap repair generator](out/combined/repair_batch02_round175_slide10_wrap.py) · [Round 176 page 11 native build-state generator](out/combined/repair_batch02_round176_slide11_native.py) · [Round 177 page 12 native repair generator](out/combined/repair_batch02_round177_slide12_native.py) · [Round 178 page 13 native repair generator](out/combined/repair_batch02_round178_slide13_native.py)
- [Batch 2 Round 172 page 7 source/build review map](out/combined/final-batches/batch-02-round172-slide07-review.csv) · [Round 173 page 8 review map](out/combined/final-batches/batch-02-round173-slide08-review.csv)
- [Batch 2 Round 177 page 12 full-WIP review map](out/combined/final-batches/batch-02-round177-slide12-review.csv) · [Round 178 page 13 full-WIP review map](out/combined/final-batches/batch-02-round178-slide13-review.csv)
- [Batch 2 Round 174 page 9 review map](out/combined/final-batches/batch-02-round174-slide09-review.csv) · [Round 175 page 10 full-WIP review map](out/combined/final-batches/batch-02-round175-slide10-review.csv) · [Round 176 page 11 full-WIP review map](out/combined/final-batches/batch-02-round176-slide11-review.csv)
- [Batch 2 Round 153 slide 39 native repair generator](out/combined/repair_batch02_round153_slide39_native.py)
- [Batch 2 Round 154 slide 40 native repair generator](out/combined/repair_batch02_round154_slide40_native.py)
- [Batch 2 Round 155 slide 41 native repair generator](out/combined/repair_batch02_round155_slide41_native.py)
- [Batch 2 Round 156 slide 42 native repair generator](out/combined/repair_batch02_round156_slide42_native.py)
- [Batch 2 Round 157 slide 43 native repair generator](out/combined/repair_batch02_round157_slide43_native.py)
- [Batch 2 Round 158 slide 44 native repair generator](out/combined/repair_batch02_round158_slide44_native.py)
- [Batch 2 Round 159 slide 45 native build generator](out/combined/repair_batch02_round159_slide45_native.py)
- [Batch 2 Round 160 slide 45 bullet repair generator](out/combined/repair_batch02_round160_slide45_bullets.py)
- [Batch 2 Round 161 slide 46 font repair generator](out/combined/repair_batch02_round161_slide46_native.py)
- [Batch 2 Round 162 slide 46 bullet and text-inset repair generator](out/combined/repair_batch02_round162_slide46_bullet.py)
- [Batch 2 Round 163 slide 46 table-width assessment and restore generator](out/combined/repair_batch02_round163_slide46_table_columns.py)
- [Batch 2 Round 164 slide 47 build expansion and repair generator](out/combined/repair_batch02_round164_slide47_builds.py)
- [Batch 2 Round 165 note-size and empty-note repair generator](out/combined/repair_batch02_round165_note_sizes.py)
- [Batch 2 Round 165 slide 48 build, formula, title, and geometry repair generator](out/combined/repair_batch02_round165_slide48_builds.py)
- [Batch 2 Round 166 slide 49 build-state and typography repair generator](out/combined/repair_batch02_round166_slide49_builds.py)
- [Batch 2 Round 167 slide 50 build and native repair generator](out/combined/repair_batch02_round167_slide50_builds.py)
- [Batch 2 Round 167 source-derived symbol asset builder](out/combined/prepare_batch02_round167_symbol_assets.py)
- [Batch 2 Round 168 slide 51 build and text-wrap repair generator](out/combined/repair_batch02_round168_slide51_builds.py)
- [Batch 2 Round 169 slide 52 build and bullet-geometry repair generator](out/combined/repair_batch02_round169_slide52_builds.py)
- Artifact locations: [`out/combined/`](out/combined/) for durable sources, maps and scripts; [`out/combined/final-batches/`](out/combined/final-batches/) for batch records; ignored [`out/.build/`](out/.build/) for rebuildable PPTX, PDFs, renders, and temporary files.

This top-level README is the single project-wide index for source-selection audits, inventories, conversion scripts, maps, and per-round review records. Historical round entries preserve their recorded state; use the dated current checkpoint at the top of this README and `out/PLAN.md` for live status.

## Batch 1 acceptance milestone — 2026-11-29, Round 58

Batch 1 is accepted; Batch 2 is active. The same native Google Slides deck was
renamed in the shared project root to [CS408 Batch 1 - accepted - 272 slides
(Round 57)](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit).
Its readback has 272 slides at revision `LKa7qE7SnaYQHQ`. The 272-page
Round 56b Google PDF, full-page review, Round 57 local package/order
validation, and native notes audit pass. The user confirmed output 29 / object
`p26` is fine; it remains unchanged and is no longer an exception. See the
[Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md).

**Keep working through all 16 batches in order.** Do not end at planning,
documentation, a pilot, a partial batch, or a successful import. When an
approval or source is delayed, record the exact dependency in STATUS and keep
advancing independent work. Close the project only after every batch passes
the full acceptance gate. See the [current plan](out/PLAN.md), [conversion
runbook](out/combined/SLIDE_CONVERSION.md#batch-1-reusable-conversion-and-repair-method),
and [final-batch workspace](out/combined/final-batches/README.md).

## Historical progress checkpoints — Batch 2 (superseded by the current checkpoint above)
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 253 repaired and reviewed output 67 / native `p24` for Test Anatomy source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero chunks, and no transition, so this remains one complete static state. A fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered from the connected PDF after the helper stopped during full-deck rasterization, then compared with the exact source. Native title `p24_i498` is editable 36 pt Source Sans Pro with “Doubles” bold and blue; poster `p24_i497` remains an editable picture. Removing the import-only blank paragraph/bullet indent and widening the transparent text box restores the source three-line wrap. Notes read 9 pt. WIP `[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit)` has 281 ordered slides at revision `lCLL2S5MClSgyw`; the 356-row live map has 281 unique contiguous positions and 75 unmapped outputs. At 17:29 Indianapolis time, a fresh WIP metadata read and project-root listing both succeeded and confirmed the canonical WIP ID/title and STATUS document; no current Drive connection errors or 404s were observed. If a future call returns 404, verify its exact ID against fresh project-root metadata or the canonical link, correct copied-ID errors, and retry a read before diagnosing access. No Drive or LibreOffice permission is pending. `python3 codex_usage.py read` timed out at 17:26 Indianapolis time while opening Codex `/status`, so current usage percentages are unavailable; 97%/100% is historical. Continue at output 68 / source order 24 / exact Fall PDF page 23. Full-batch review, output 298 source-revision discrepancy, deckwide note audit, exception log, and Batch 2 acceptance remain open.

**Historical Round 250 checkpoint (superseded by Round 252).** At that checkpoint, output 58 / native `p21` had passed review against exact Fall PDF page 19; notes were 9 pt and native objects editable. Its 275-page PDF SHA256 was `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`. See the [Round 250 review map](out/combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv) and [repair generator](out/combined/repair_batch02_test_anatomy_static_slide20_visual.py).

The current repair maps are [Round 245 source slides 12–15](out/combined/final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv), [Round 243 source slide 10](out/combined/final-batches/batch-02-round243-test-anatomy-slide10-review.csv), and [Round 244 source slide 11](out/combined/final-batches/batch-02-round244-test-anatomy-slide11-review.csv); see the native generators [for source slide 10](out/combined/repair_batch02_test_anatomy_slide10_native.py) and [source slide 11](out/combined/repair_batch02_test_anatomy_slide11_native.py). Rounds 241–242 are documented in the [conversion and repair runbook](out/combined/SLIDE_CONVERSION.md).

Earlier round entries are historical evidence; use the current checkpoint at the top, the active diagnostic, and `out/PLAN.md` for live status.


The Round 126 local expanded-candidate snapshot had 356 ordered slides: 308 generated
build-state rows, 46 other source-slide rows, and two dividers. All 356 slides
have 9 pt speaker-note metadata. Test Anatomy’s 17 build-bearing slides are
classified (15 expansions into 83 states and two static builds). Input Space’s
38 selected, unskipped build-bearing slides are classified (29 expansions into
225 cumulative states and nine static builds). Input Space source order 35 is
a skipped show-tree node and is excluded. The 85 Test Anatomy and 238 selected
Input Space build targets all resolve in the crosswalks.

Round 118 verifies outputs 212–216 / Input Space slide 16. Round 120 reviews
output 225 / source slide 18 against exact Fall PDF page 18. The editable 4×5
table now has all 20 source values, the exact portrait crop is restored, and
native Source Sans Pro / Source Code Pro styles plus the slanted banner have
been repaired. The final one-page pilot PDF is 51,653 bytes, SHA256
`33517f5e5dde253c7bc5a881fe7af752f8105433b0d987374e427b90f97268d`; native
readback confirms the cell values, styles, image, and 9 pt note. Pilot evidence
is in the [R120 review map](out/combined/final-batches/batch-02-round120-slide18-review.csv).

Round 121 reviews outputs 226–231 / Input Space slide 19 against exact Fall
PDF page 19. The local repair restores the 3×4 editable table and bullet
glyphs; the six ordered build states remain separate. The native pilot restores
Source Sans Pro and Source Code Pro, reads back all 12 table values and 9 pt
notes, and its six-page Google PDF (83,674 bytes; SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`) matches
the source progression. See the [R121 review map](out/combined/final-batches/batch-02-round121-slide19-review.csv)
and [repair script](out/combined/repair_batch02_inputspace_slide19.py).

Round 122 reviews output 232 / Input Space slide 20 against exact Fall PDF
page 20. The native pilot restores Source Sans Pro / Source Code Pro,
source-bold emphasis, and single-line tree labels by widening four editable
text boxes while keeping their centers and 28 pt size. Its one-page Google PDF
is 68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`; the
page matches the exact source and the note remains 9 pt. See the [R122 review
map](out/combined/final-batches/batch-02-round122-slide20-review.csv).

Round 126 reviews outputs 233–239 / Input Space slide 21 against exact Fall
PDF page 21. The tracked repair restores all 28 editable bullet glyphs at 100%
scale after the 80% pilot still appeared too small. The native pilot restores
Source Sans Pro, bold emphasis, and source indents. Native readback confirms
seven ordered states, 33.12 pt body and Arial bullets, and 9 pt notes. Its
final seven-page Google PDF is 39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`; all
pages match the exact source progression. See the [R126 review map](out/combined/final-batches/batch-02-round126-slide21-review.csv) and [repair
script](out/combined/repair_batch02_inputspace_slide21_bullets.py).
Round 127 reviews outputs 240–249 / Input Space slide 22 against exact Fall
PDF page 22. The ten ordered states retain editable text and diagram objects.
Native Source Sans Pro restoration exposed an import-specific wrap difference;
34 pt on the affected paragraphs keeps the final bullet above the diagram, and
the white “one” run was made visible. All ten final Google pages were inspected.
The PDF is 142,335 bytes, SHA256
`38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`; native
readback confirms revision `f73lLy8CHYPOMw` and 9 pt notes. See the [R127
review map](out/combined/final-batches/batch-02-round127-slide22-review.csv).
Round 128 reviews output 250 / Input Space slide 23 against exact Fall PDF
page 23. Source Sans Pro, 34 pt affected paragraphs, 16.2 pt bullets, and
widened subscript labels keep all text above the diagram; all 17 native page
objects remain editable, with no image fallback. The one-page Google PDF is
41,504 bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`; native
readback confirms 9 pt notes and revision `pS1DIjzyyyeChg`. See the [R128
review map](out/combined/final-batches/batch-02-round128-slide23-review.csv).
Round 129 reviews outputs 251–252 / Input Space slide 24 against exact Fall
PDF page 24. Both states remain editable; restoring Source Sans Pro and 34 pt
on paragraphs 2–3 keeps the final bullet above the diagram. The two-page
Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; native
readback confirms revision `43cN0nvRGPnUAA`, 20/21 editable page elements, and
zero image elements. See the [R129 review map](out/combined/final-batches/batch-02-round129-slide24-review.csv).
Round 130 reviews output 253 / Input Space slide 25 against exact Fall PDF
page 25. The native repair restores source font metrics, bullets and emphasis,
widens the `b1`–`b4` labels, and rotates the question text with its editable
callout. All 19 page elements remain editable; no image fallback is used. The
one-page Google PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`; native
readback confirms revision `dAzwimti2_3Z7Q` and 16.2 pt bullet glyphs. The
“Black Box / SUT” outline is approximated by editable dark-gray text because
Google Slides does not preserve that source text-outline effect. See the
[R130 review map](out/combined/final-batches/batch-02-round130-slide25-review.csv).
The tracked [356-row output map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
links every source/build row to its latest pilot review record, where available.

The 356-slide local R126 candidate includes the slide 21 bullet repair. Reviewed
pilot repairs for outputs 180–255 remain to be reconciled into the same 92-slide
root WIP after source review; the latest full Google export is still Round 74.
Round 131 reviews output 254 / Input Space slide 26. The native pilot widens
the editable body box to restore source-like wraps and uses dark-gray editable
text for the otherwise invisible white outlined word “one”. All 17 page
elements remain editable with zero images; the one-page Google PDF is 55,587
bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`, and was
inspected against exact Fall PDF page 26. See the [R131 review map](out/combined/final-batches/batch-02-round131-slide26-review.csv).
Round 132 reviews output 255 / Input Space slide 27. Widening the native body
box restores source-like wrapping and keeps the last bullet above the diagram;
the dark-gray “one” remains editable. The 17-element slide has no image
fallback. Its one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; it was
inspected against exact Fall PDF page 27. See the [R132 review map](out/combined/final-batches/batch-02-round132-slide27-review.csv).
Round 133 completed pilot review for outputs 256–259 / Input Space slide 28,
then its native table, font, and emphasis repairs were integrated into the
same root WIP. The four-state pilot PDF has 4 pages, 42,103 bytes, SHA256
`9e761c4fc534eaf216af63155e4a8c09c21d4f0fec10a4c1e737065be3ad3779`; all
pages were checked against exact Fall PDF page 28. Outputs 66–68 now also have
the verified native repairs for source slides 26–28. Historical Round 133 checkpoint: the 356-slide candidate
had not yet been reconciled into the then-92-slide root WIP. See the [R133 review map](out/combined/final-batches/batch-02-round133-slide28-review.csv) and [local
table repair](out/combined/repair_batch02_inputspace_slide28_table.py). Its
next-export instruction was superseded by the current Round 175 checkpoint. See
[Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md),
[PPTX repair](out/combined/repair_batch02_inputspace_slide18.py), and
[native Slides repair request builder](out/combined/repair_batch02_inputspace_slide18_native.py).

Round 103 removes 59 copied, unprinted prompt objects and restores the pale
anatomy image on 30 candidate placements. A seven-slide Google pilot in
`Pilots` (ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, revision
`g8ZEv-MWfeslXg`) confirms the prompt is absent and the background art is
behind editable text. Its seven-page Google PDF SHA256 is
`cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`.
At this Round 103 checkpoint, the 92-slide root WIP had not yet been reconciled;
full candidate review and repair were still underway.

Round 104 repairs expanded output 109 / Input Space source slide 1 locally:
the editable title panel and source Bebas Neue 97 pt title are layered above
the photo/gradient, and a small source-PDF crop restores the missing text-free
photo region at the left. The one-slide Google pilot readback confirms the
editable title and picture patch; its fresh one-page PDF (462,850 bytes,
SHA256 `37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`)
was inspected against exact Fall PDF page 1. This repair is pilot-verified,
not merged into the 92-slide WIP. See the
[repair script](out/combined/repair_batch02_inputspace_cover.py),
[output review row](out/combined/final-batches/batch-02-round104-cover-review.csv),
and [diagnostic](out/combined/final-batches/batch-02-diagnostic.md#round-104--input-space-cover-title-and-gradient-repair).

Round 105 reviewed the 51-state Input Space source slide 3 build at outputs
111–161. The final-state Google pilot showed three Source Sans Pro 14 pt legend
labels wrapped after import substituted Arial. A native font-family repair on
the seven editable labels fixes the wrapping; its one-page Google PDF was
checked against exact Fall page 3 (91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`). Apply
the same seven updates to all 51 states after full-WIP reconciliation. See the
[Round 105 review map](out/combined/final-batches/batch-02-round105-slide03-review.csv).

Round 106 removes four empty bullet paragraphs from output 162 / Input Space slide 4 while preserving its six visible editable paragraphs. The fixed one-slide Google pilot matches exact Fall page 4 (38,206 bytes; SHA256 `d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`). This repair still needs integration in the full native WIP. See the [R106 repair script](out/combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [review map](out/combined/final-batches/batch-02-round106-slide04-review.csv).

Round 108 repairs outputs 165–166 / Input Space slide 7 by merging the final continuation into one editable text box and restoring Source Sans Pro 36 pt after Google substituted Arial. The two-page Google PDF matches Fall page 7; apply both repairs to the full WIP.

Round 109 repairs outputs 167–169 / Input Space slide 8: the exact clipped portrait is restored in all three states, and the final overlapping continuation is merged into one editable box. Native Source Sans Pro 36 pt fixes the Google import overflow on outputs 168–169. All three Google PDF pages match exact Fall page 8, and native readback confirms 9 pt notes. The [R109 repair script](out/combined/repair_batch02_inputspace_slide08_builds.py) and [review map](out/combined/final-batches/batch-02-round109-slide08-builds-review.csv) record the pilot; it is not integrated into the full WIP.

Round 112 repairs and verifies all nine cumulative states of Input Space slide 9 at outputs 170–178. It restores editable arrows 438 and 443 in the Google-import direction so they point from their callouts to “Choose” and “block,” matching exact Fall PDF page 9. Native readback confirms editable arrows and 9 pt notes on all states. The nine-page Google PDF is 65,218 bytes, SHA256 `3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. The [R112 repair](out/combined/repair_batch02_inputspace_slide09_build_arrows.py) and [review map](out/combined/final-batches/batch-02-round112-slide09-review.csv) record the evidence. This is historical pilot evidence; the current full-WIP status is in the Round 175 checkpoint.

Round 113 verifies output 179 / Input Space slide 10 against exact Fall PDF page 10. Its rotated Key Idea banner intentionally overlaps the underlying paragraph and arrows; the Google import also changed its mixed-style text wrap. A native Source Sans Pro 32 pt update restores the source's three-line wrap, and readback confirms bold, underline, color, and 9 pt speaker notes. The final one-page Google PDF is 61,506 bytes, SHA256 `310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`. The [native repair request generator](out/combined/repair_batch02_inputspace_slide10_keyidea.py) and [R113 review map](out/combined/final-batches/batch-02-round113-slide10-review.csv) record the pilot process. Round 175 integrated the repair into the full WIP and verified output 179 in the fresh full export. Outputs 180–197 and 210–224 still need full-WIP integration and full-export confirmation.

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
generator](out/combined/repair_batch02_inputspace_slide12_build_groups.py) and
[review map](out/combined/final-batches/batch-02-round114-slide12-review.csv).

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
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](out/combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](out/combined/final-batches/batch-02-round115-slide13-review.csv).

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
See the [R116 repair generator](out/combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](out/combined/final-batches/batch-02-round116-slide14-review.csv).

### Historical pilot notes — Round 117–118 (current WIP work is above)

Round 117 rechecked outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Round 180 later integrated and reviewed
outputs 210–211 in the full WIP; the R117 map is retained as pilot evidence.
See the [R117 review map](out/combined/final-batches/batch-02-round117-slide15-review.csv).

Round 118 verifies outputs 212–216 / Input Space source slide 16. The build map
hides editable Key Idea panel shape 636 and text shape 637 until the fifth
state, fixing the panel that covered the first four states. Native readback
confirms Source Sans Pro 36 pt with the original bold, blue, and green runs
restores the exact Fall PDF page 16 callout wrap. All five pilot pages match
the source. The Google PDF is 283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. This
small pilot was not full-WIP integration at that checkpoint. The current next
step is output 212 / WIP page 94: integrate this five-state group, then outputs
217–224 for slide 17. See the [R118 review map](out/combined/final-batches/batch-02-round118-slide16-review.csv).



The candidate retains the three-state Input Space slide 8 and ten-state slide
22 sequences, and now includes all other classified sequences. The build map
records the movie-start target on source slide 32 as its complete static poster
composite: the Keynote package contains poster PNG assets but no playable movie
file. The local editable-table repair restores 21 tables and all 312 mapped
cells. Round 101 package order, map rows, ZIP integrity, and notes were checked
locally; the 356-page LibreOffice PDF is diagnostic only. A nine-slide
[Google pilot for Input Space slide 17](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit)
contains the divider and all eight ordered states. It replaces the poster with
the exact clipped portrait, restores editable table and text styling, and
widens the body to 920 pt. Native readback at revision `1pLsxVTH4MD9DQ`
confirms the 59 pt title, 36 pt body and Key Idea, 4×5 editable table,
preserved bold/underline runs, portrait, code, and 9 pt notes. After the
Key Idea was raised from 27 pt to the source-matched 36 pt, a fresh nine-page
Google PDF (139,266 bytes, SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`)
visually matched the exact Fall PDF page 17's three-line Key Idea wrap.

At the historical Round 98 checkpoint, the existing native Google WIP had 92
slides and Round 74 was its latest full-deck Google PDF; no full-batch write
or fresh full export had occurred at that time. Round 98 removes an unmapped prompt from Test Anatomy slide 4 states
at outputs 9–18. The tracked repair and an 11-slide Google pilot verify the
clean title, ordered diagram sequence, and 9 pt notes; the 11-page PDF is
157,649 bytes, SHA256
`320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`. Round 97
repaired slides 11 and 15 in the local candidate while
preserving the original table grid. Its 21-slide Google pilot confirms 19
editable tables with all 216 populated cells in Source Sans Pro 28 pt, correct
ordered line builds, the original table geometry, the editable source divider,
and 9 pt notes on all slides. Its 21-page Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`; all
pages were inspected, including full pages 19 and 21. The R97 candidate is
ready for comprehensive review, not acceptance. Next: finish full candidate
review, reconcile into the same native WIP after re-reading exact metadata and
revision, read back all native order/objects/9 pt notes, export and inspect a
fresh Google PDF page by page, and close the acceptance record before Batch 3.
The active [plan](out/PLAN.md), [STATUS
Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit),
[Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md),
[build manifest](out/combined/final-batches/batch-02-build-expansion.json),
[Input Space table map](out/combined/final-batches/batch-02-input-space-table-map.csv),
[runbook](out/combined/SLIDE_CONVERSION.md), [batch workspace](out/combined/final-batches/README.md),
and [Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) contain the current
procedures and evidence. Continue through all 16 batches in order.

# CS 408 Software Testing materials

This directory holds two CS 408 resources:

- The Fall 2026 study guide is a reading PDF with lectures, exercises, and
  course maps.
- The editable Slides project starts from a 2,235-slide candidate collection
  built around the Spring 2026 sequence and earlier material. Source selection
  is complete: use the full Fall 2026 source wherever it covers a topic, and
  add only complete older topics absent from Fall. The 57-deck decisions and
  six older-only topics are recorded in the [source-deck audit](out/combined/source-deck-topic-audit.csv)
  and [older-topic audit](out/combined/older-topic-selection-audit.csv). The
  2,235 slides are a comparison baseline, not the final selected output.

The conversion goal is to preserve lesson content, slide order, and notes
while keeping text, code, diagrams, and pictures usable as separate objects
in Google Slides. Meaningful instructional animation builds should become
sequential static slides in build order, with each generated slide mapped to
its source slide and build state. The delivered slide count may therefore
exceed the 2,235-slide source count.

For `.key` source files on Linux, use a matching full-deck PDF as the main
visual reference wherever one exists. The 57 Keynote packages include a
single-slide `preview.jpg`, not a full-deck PDF; PDFs embedded under `Data/`
are individual placed assets. The 20 files in `slides/f26-pdfs/` include 19
lesson PDFs and the excluded `Integration+Testing+Bad` draft. They do not cover
every selected Fall Keynote, and the Test Anatomy PDF predates the latest
Keynote. The exact gaps and the Round 15–17 diagnostics and repairs are in the
[runbook](out/combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Source and slide mapping

The older combined slide collection is a provenance and comparison baseline; its
2,235 slides are not the final selected course set. Final source choices are
recorded in the [57-deck source audit](out/combined/source-deck-topic-audit.csv),
[older-topic selection audit](out/combined/older-topic-selection-audit.csv),
and [Fall source-version crosswalk](out/combined/source-version-crosswalk.csv).
Use the complete Fall source wherever Fall covers the topic, and include only
complete selected older-only topics. Do not redo the content-selection audit.

For a legacy combined-slide number, find the containing row in
[out/combined/sources.csv](out/combined/sources.csv) or
[out/combined/sources.json](out/combined/sources.json). The row's
`first_slide`/`last_slide` gives the source range; subtract `first_slide` and
add one to get the visible page within that source deck. When present,
`visible_indices` maps that visible page to its saved Keynote slide/build, and
`original_pdf_page_flags` records whether the combined page reused the paired
PDF export. Use the [editable-parts manifest](out/combined/editable-parts-manifest.json)
to locate the legacy PowerPoint part. These legacy maps help trace provenance;
for active work, the batch's source/build map and native readback are
authoritative.

From the repository root, this lookup maps legacy combined slide 230 to its
source deck and editable part:

```sh
slide=230
jq --argjson slide "$slide" '
  .[] | select(.first_slide <= $slide and $slide <= .last_slide)
  | ($slide - .first_slide) as $offset
  | {source, source_kind, paired_pdf, visible_page: ($offset + 1),
     keynote_index: .visible_indices[$offset],
     reused_original_pdf: .original_pdf_page_flags[$offset]}
' out/combined/sources.json
jq --argjson slide "$slide" '
  .[] | select(.first_slide <= $slide and $slide <= .last_slide)
  | {file, first_slide, last_slide}
' out/combined/editable-parts-manifest.json
```

For final deliverables, follow [the 16 batch boundaries](out/combined/BATCH_BOUNDARIES.md)
and the [final-batch workspace and records](out/combined/final-batches/README.md).
Keep each source deck, topic, and meaningful build sequence whole and ordered.
Keep reproducible scripts, maps, manifests, and concise evidence in Git; put
rebuildable PPTX/PDF/render files in ignored `out/.build/`; put full-batch
Google Slides decks in the shared project root and small isolated test decks
in `Pilots`. The [runbook](out/combined/SLIDE_CONVERSION.md) and
[Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) give the conversion and
round-trip procedures.

## Documentation and workflow

| Step | Instructions | What to keep |
| --- | --- | --- |
| 1. Locate the source | Use the [source and slide mapping guide](#source-and-slide-mapping), then follow the active batch map and the [completed content audits](#project-documents). | The exact source deck/revision, source slide, build state, and current batch output position. |
| 2. Build and diagnose the current batch | Follow the [conversion runbook](out/combined/SLIDE_CONVERSION.md). Reuse verified rules; create only small pilots for unfamiliar slide families. Add one full-slide solid pale-yellow (`#FFF2CC`) editable divider before every original source deck. Center the exact source filename in 24 pt bold Arial and the following topic in 28 pt regular Arial. Map each divider separately. Build and repair the reproducible PPTX locally before import. | The current batch PPTX, its ordered source/build map, divider rows, and local diagnostics. |
| 3. Upload and verify in Google | Use the [Google Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) for paced imports, native readback, PDF export, and the browser fallback. Put every full-batch WIP or accepted deck directly in the shared folder root; put only small isolated tests in `Pilots`. | The batch's native deck URL, structural readback, Google PDF, and page-by-page review. |
| 4. Compare and improve | Follow the [roundtrip checks](out/combined/SLIDE_CONVERSION.md#run-and-evaluate-a-google-roundtrip) and run the [local audit script](out/combined/google-slides-pilot/audit_conversion_pilot.py). Check page order, content and code, image crops, graph endpoints, and actual editability. Record where each defect first appeared and retest the smallest repair. After recording findings and hashes in durable records, delete disposable render PNGs and contact sheets when useful; keep source or repair images only while an active script or unresolved review needs them. | The comparison result, a reusable repair rule, any exceptions, and what remains open. |
| 5. Apply verified repairs to the batch | Keep one full-batch WIP deck in the shared Drive root and apply confirmed visual fixes in that same native deck. Keep the local PPTX and maps as the reproducible source; use local rebuilds when a structural or content change requires them, then reconcile the WIP deck and verify the affected order/pages. | A versioned WIP deck, its PDF comparison, and an updated runbook. |

## Project documents

- [Overall completion goal and project rules](GOAL.md) — read this file, but
  do not edit it unless the user explicitly asks.
- [Live plan and time estimates](out/PLAN.md)
- [Last-resort manual Keynote-to-PDF request list](out/MANUALLYCONVERT.md)
- [Codex usage reader for the live status report](codex_usage.py)
- [Live Google Drive `STATUS` document](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
  — native Google Doc, verified directly in the CS 408 project folder root
  above `Pilots`; refresh it hourly using the ordered fields in
  [the live plan](out/PLAN.md#required-live-status-document). Every character
  in STATUS must be Arial 8 pt; headings may be bold or italic but stay at 8 pt.
- [Combined slide maps, manifests, and source audits](#source-and-slide-mapping)
- [Final 16-batch boundaries and deck/topic sequence](out/combined/BATCH_BOUNDARIES.md)
- [Final batch workspace and acceptance records](out/combined/final-batches/README.md)
- [Batch 1 diagnostic, historical findings, and accepted status](out/combined/final-batches/batch-01-diagnostic.md)
- [Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md)
- [Batch 2 current diagnostic and remaining work](out/combined/final-batches/batch-02-diagnostic.md)
- [Batch 2 global Test Anatomy prompt/background repair](out/combined/repair_batch02_test_anatomy_global_overlay.py) and [Round 103 affected-output review map](out/combined/final-batches/batch-02-round103-overlay-review.csv)
- [Batch 2 Input Space cover repair](out/combined/repair_batch02_inputspace_cover.py) and [Round 104 output review map](out/combined/final-batches/batch-02-round104-cover-review.csv)
- [Batch 2 Input Space slide 3 expanded-build review](out/combined/final-batches/batch-02-round105-slide03-review.csv)
- [Batch 2 Input Space slide 4 empty-bullet repair](out/combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [Round 106 review map](out/combined/final-batches/batch-02-round106-slide04-review.csv)
- [Batch 2 Input Space slide 7 build-text repair](out/combined/repair_batch02_inputspace_slide07_build_text.py) and [Round 108 review map](out/combined/final-batches/batch-02-round108-slide07-review.csv)
- [Batch 2 Input Space slide 8 three-state repair](out/combined/repair_batch02_inputspace_slide08_builds.py) and [Round 109 review map](out/combined/final-batches/batch-02-round109-slide08-builds-review.csv)
- [Batch 2 Input Space slide 9 editable-arrow repair](out/combined/repair_batch02_inputspace_slide09_build_arrows.py) and [Round 112 review map](out/combined/final-batches/batch-02-round112-slide09-review.csv)
- [Batch 2 Input Space slide 10 native Key Idea repair](out/combined/repair_batch02_inputspace_slide10_keyidea.py) and [Round 113 review map](out/combined/final-batches/batch-02-round113-slide10-review.csv)
- [Batch 2 Input Space slide 12 grouped-text/table repair](out/combined/repair_batch02_inputspace_slide12_build_groups.py) and [Round 114 review map](out/combined/final-batches/batch-02-round114-slide12-review.csv)
- [Batch 2 Input Space slide 13 table/examples repair](out/combined/repair_batch02_inputspace_slide13_build_table_examples.py) and [Round 115 review map](out/combined/final-batches/batch-02-round115-slide13-review.csv)
- [Batch 2 Input Space page 2 native-bullet repair](out/combined/repair_batch02_inputspace_page2_bullets.py)
- [Batch 2 Input Space page 3 graph repair](out/combined/repair_batch02_inputspace_page3_graph.py)
- [Batch 2 Input Space page 8 portrait and text repair](out/combined/repair_batch02_inputspace_page8_portrait.py)
- [Batch 2 Input Space page 9 editable-arrow repair](out/combined/repair_batch02_inputspace_page9_arrows.py)
- [Batch 2 Input Space page 17 exact portrait repair](out/combined/repair_batch02_inputspace_page17_portrait.py)
- [Batch 2 editable-table map](out/combined/final-batches/batch-02-input-space-table-map.csv)
  and [local PPTX table repair](out/combined/repair_batch02_inputspace_tables.py),
  which restores the 312 mapped cells across 21 tables
- [Batch 2 Input Space source-photo crop for partition slides](out/combined/prepare_batch02_inputspace_partition_portraits.py)
- [Batch 2 source inputs, page maps, build sequences, and object crosswalks](out/combined/final-batches/README.md)
- [Batch 2 page 8 portrait and editable-text repair script](out/combined/repair_batch02_inputspace_page8_portrait.py)
- [Local and Drive pilot artifact organization](out/combined/google-slides-pilot/README.md)
- [Batch 1 Keynote order/build decoder](out/combined/audit_keynote_build_sequences.py),
  with [Introduction sequence audit](out/combined/final-batches/batch-01-introduction-build-sequences.csv)
  and [Fault/Error sequence audit](out/combined/final-batches/batch-01-fault-error-build-sequences.csv)
- [Build-state expander](out/combined/expand_batch_build_states.py),
  [small-pilot PPTX slide/package pruner](out/combined/prune_pptx_slides.py), and
  [Batch 1 build-state decisions and chunk map](out/combined/final-batches/batch-01-build-expansion.json)
- [Batch 1 Round 30 repair-asset builder](out/combined/build_batch01_round30_repair_assets.py)
- [Batch 1 live-order reorder planner](out/combined/plan_batch01_wip_reorder.py) — dry-run from a fresh 272-slide native readback; does not call Drive or edit Slides
- [Conversion runbook, pilot logs, and reusable repair rules](out/combined/SLIDE_CONVERSION.md)
- [Google Drive access, paced upload/export workflow, and visible Slides comment method](out/combined/GOOGLE_DRIVE_ACCESS.md)

## Branch, restart, and publishing policy

The intended working branch is `spring+2027+bianchi`, based on the Fall 2026
source branch at commit `900304aa`. Check the actual branch and worktree at the
start of a new session. Do not change Git remotes or config. **The user handles
staging, commits, and pushes; never commit or push unless explicitly told.**

Keep this branch as a reproducible project record, not an archive of large
rendered slide files. Track Markdown, scripts, maps, manifests, compact
reports, and small evidence. Keep rebuildable full-size PPTX/PDF/render files
in ignored `out/.build/`; keep full native batch decks in the shared Drive
project root and only small test decks in `Pilots`. Verify file ID, type,
parent, and size before relying on a Drive artifact; never assume an untracked
local file has been uploaded.

The temporary root `PROMPT.md` and `out/BRANCH_AND_HANDOFF.md` machine-handoff
files were consolidated into this README, the live [plan](out/PLAN.md), the
[Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md), and the
[conversion runbook](out/combined/SLIDE_CONVERSION.md), then retired on
2026-11-29. Recreate a concise machine handoff only when the project actually
moves to another machine; use these maintained docs as its source. `GOAL.md`
remains user-owned and must not be edited unless the user says to do so.

## Working artifacts, scripts, and folders

- [Combined collection folder](out/combined),
  [source map CSV](out/combined/sources.csv), [source map JSON](out/combined/sources.json),
  [Fall 2026 source-version crosswalk](out/combined/source-version-crosswalk.csv),
  [Fall PDF metadata/page-count audit](out/combined/fall-source-metadata.csv), and
  [Fall Keynote source inventory](out/combined/fall-keynote-inventory.csv),
  [57-deck Fall/Spring topic audit](out/combined/source-deck-topic-audit.csv), and
  [branch-level source blob comparison](out/combined/source-branch-diff-audit.csv),
  generated by
  [audit_source_branch_diffs.py](out/combined/audit_source_branch_diffs.py), plus
  [Fall-page-to-current-slide report](out/combined/fall-current-text-overlap.csv),
  [current-slide-to-Fall-page report](out/combined/current-fall-text-overlap.csv),
  and [per-topic overlap summary](out/combined/fall-topic-overlap-summary.csv)
- [Final batch workspace](out/combined/final-batches), including the
  [Batch 1 diagnostic findings](out/combined/final-batches/batch-01-diagnostic.md),
  [Batch 2 diagnostic findings](out/combined/final-batches/batch-02-diagnostic.md),
  [Batch 2 input manifest](out/combined/final-batches/batch-02-inputs.json),
  [Test Anatomy page map](out/combined/final-batches/batch-02-test-anatomy-page-map.csv),
  [Test Anatomy build sequence](out/combined/final-batches/batch-02-test-anatomy-build-sequences.csv),
  [Test Anatomy build-object crosswalk](out/combined/final-batches/batch-02-test-anatomy-build-object-crosswalk.csv),
  [Input Space page map](out/combined/final-batches/batch-02-input-space-page-map.csv),
  [Input Space build sequence](out/combined/final-batches/batch-02-input-space-build-sequences.csv),
  [Input Space build-object crosswalk](out/combined/final-batches/batch-02-input-space-build-object-crosswalk.csv),
  [Batch 2 source-node audit](out/combined/final-batches/batch-02-source-node-audit.csv),
  [Batch 2 Keynote build-object audit script](out/combined/audit_keynote_build_objects.py),
  [Batch 2 page 2 native-bullet repair script](out/combined/repair_batch02_inputspace_page2_bullets.py),
  [Batch 2 page 8 repair script](out/combined/repair_batch02_inputspace_page8_portrait.py),
  [Round 39 expanded source/build map](out/combined/final-batches/batch-01-round39-expanded-map.csv),
  [WIP-to-candidate correspondence map (Round 41 contents)](out/combined/final-batches/batch-01-wip-round39-correspondence.csv),
  [WIP expansion-gap map (Round 41 contents)](out/combined/final-batches/batch-01-round39-wip-expansion-gaps.csv),
  [native speaker-note audit](out/combined/final-batches/batch-01-round45-native-note-audit.csv),
  [native source/build alignment overrides](out/combined/final-batches/batch-01-wip-visual-alignment-overrides.json),
  [full native WIP correspondence reconciler](out/combined/reconcile_batch01_wip_candidate.py),
  [dry-run native state-operation planner](out/combined/prepare_batch01_wip_state_plan.py),
  [speaker-note 9 pt and blank-note helper](out/combined/speaker_notes.py),
  [historical Round 37 source/build map](out/combined/final-batches/batch-01-round37-expanded-map.csv),
  Introduction [provisional page map](out/combined/final-batches/batch-01-introduction-provisional-page-map.csv),
  [candidate audit](out/combined/final-batches/batch-01-introduction-candidate-audit.csv),
  and [build-marker audit](out/combined/final-batches/batch-01-introduction-build-marker-audit.csv),
  Fault/Error [provisional page map](out/combined/final-batches/batch-01-fault-error-provisional-page-map.csv),
  [candidate audit](out/combined/final-batches/batch-01-fault-error-candidate-audit.csv),
  and [build-marker audit](out/combined/final-batches/batch-01-fault-error-build-marker-audit.csv),
  durable sequence/build maps, plus the
  [alignment audit script](out/combined/audit_batch_source_alignment.py) and
  [unmatched-slide contact-sheet script](out/combined/render_unmatched_contact_sheets.py),
  [mapped source/output review-sheet script](out/combined/render_batch_review_contact_sheets.py),
  [Keynote build-marker audit](out/combined/audit_keynote_build_markers.py), and
  [batch-candidate builder](out/combined/build_batch_candidate.py) with its
  [Batch 1 input manifest](out/combined/final-batches/batch-01-inputs.json), plus
  [Batch 1 Introduction text repair](out/combined/repair_batch01_introduction.py),
  [Batch 1 Fault/Error repairs](out/combined/repair_batch01_fault_error.py),
  [Round 53 vector-layer build repair](out/combined/repair_batch01_fault_error_page65_states.py),
  [Round 55 page-73 vector-layer build repair](out/combined/repair_batch01_fault_error_page73_states.py),
  [Round 56b full-page review record](out/combined/final-batches/batch-01-round56b-full-page-review.csv), and
  [Round 30 source-picture repair assets](out/combined/build_batch01_round30_repair_assets.py),
  [page 18 image/build reconstruction](out/combined/prepare_intro_page18_build.py),
  [current WIP order planner](out/combined/plan_batch01_wip_reorder.py), and
  [Round 49 source/output comparison renderer](out/combined/render_batch_review_contact_sheets.py)
- [Legacy editable batch baselines](out/combined) and their
  [batch manifest](out/combined/editable-parts-manifest.json). The manifest keeps
  the nine-part comparison mapping; generated PPTX/PDF inputs are rebuildable
  artifacts and belong under ignored `.build/` when present. They are not the
  final 16 Google Drive batches.
- [Pilot artifacts folder](out/combined/google-slides-pilot), including the
  [pilot folder guide](out/combined/google-slides-pilot/README.md),
  [Round 2 rebuild](out/combined/google-slides-pilot/rebuild_round2.py),
  [Round 4 rebuild/helpers](out/combined/google-slides-pilot/rebuild_round4.py),
  [pilot rebuild script](out/combined/google-slides-pilot/rebuild_conversion_pilots.py),
  [Part 2 panel repair script](out/combined/google-slides-pilot/repair_part02_contrast_panels.py),
  [Part 2 media/z-order repair script](out/combined/google-slides-pilot/repair_part02_media_and_zorder.py),
  [Round 12 editable-supplement builder](out/combined/google-slides-pilot/rebuild_tcm_supplement_round12.py),
  [Round 13 Fall Lab 1 builder](out/combined/google-slides-pilot/build_fall_lab1_pilot_round13.py)
  and [Round 13 slide/build map](out/combined/google-slides-pilot/cs408-fall-project-1-pilot-round13-map.csv),
  [Round 14 older-topic map](out/combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-map.csv)
  and [Round 14 review folder](out/combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-review),
  [Round 14 rev2 builder](out/combined/google-slides-pilot/build_concurrency_lab_round14_rev2.py),
  and [Round 14 rev3 builder](out/combined/google-slides-pilot/build_concurrency_lab_round14_rev3.py),
  [Round 15-to-16 repair script](out/combined/google-slides-pilot/repair_round15_keynote_layout.py)
  and the [Round 16 page map](out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv),
  and [Round 16 review folder](out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review),
  [Fall text-overlap audit script](out/combined/audit_fall_text_overlap.py),
  [source-deck topic audit script](out/combined/audit_source_deck_topics.py), and
  [older-topic selection audit](out/combined/older-topic-selection-audit.csv), plus
  [local conversion audit script](out/combined/google-slides-pilot/audit_conversion_pilot.py)
- [Legacy combined-slide manifest and mapping](out/combined/editable-parts-manifest.json)
  and [image-based part manifest](out/combined/import-parts.json). The generated
  combined PPTX/PDF files are not in this checkout; keep rebuildable binaries
  in ignored `.build/` rather than `out/combined/`.
- [Google Drive Pilots folder](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj)
  contains the historical pilot and disposable decks. The shared Drive
  folder root is reserved for final batch decks.
- [Temporary local render and audit work](out/.build). Keep rebuildable PPTX,
  PDF, render, and transfer files here, ignored by Git. Keep durable scripts,
  maps, manifests, and compact reports in `combined/`; keep only small live
  test decks in Drive `Pilots` and full-batch WIP/accepted native decks in the
  shared Drive root.
- [Current Round 51 Google export and page-review artifacts](out/.build/batch-01/round51d-google-export)
  are ignored and regenerable from the documented Drive export workflow.
- [Round 52 review images](out/.build/batch-01/round52-review) are historical
  ignored scratch for outputs 210–216 and exact Fall Fault/Error PDF page 65.
- [Round 54–56b Google export and review artifacts](out/.build/batch-01) are
  ignored scratch. The latest PDF is in
  `round56b-posttransform-google-export/`; the 34 full-deck contact sheets are
  in `round56b-full-review/`. See the durable [Round 56b page-review CSV](out/combined/final-batches/batch-01-round56b-full-page-review.csv).

## Live STATUS and Batch 1 acceptance evidence

The current Batch 2 checkpoint is above and in the [live plan](out/PLAN.md);
the following acceptance details are retained for completed Batch 1.

**Required live status document:** keep the single editable Google Doc titled
`STATUS` directly in the CS 408 project Drive root, above `Pilots`. Refresh
it about hourly during sustained work and after major milestones. Keep sections
in this order: approvals needed; current code-usage percentages from
[`codex_usage.py`](codex_usage.py); current work and near-term plan; complete
[manual-conversion list](out/MANUALLYCONVERT.md); complete [PLAN](out/PLAN.md). Use the
connected Drive tools only within the documented project folder. Write the
STATUS `Updated:` timestamp in current Indianapolis local time
(`America/Indiana/Indianapolis`) and label the timezone explicitly. The existing
[STATUS Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
(ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`) is a native Google Doc in
the project root. Before requesting any permission, first try to update STATUS
with the exact blocked action and scope; if the write is itself blocked, use
the platform approval flow.

**Batch 1 acceptance — 2026-11-29, Round 58:** the same native deck remains in
the project root with 272 slides at revision `LKa7qE7SnaYQHQ`. Drive metadata
verified its accepted title and project-root parent. The latest Google PDF is
272 pages, 8,082,562 bytes, SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`.

Rounds 54–56 repaired the final focused follow-up: outputs 224–225 body
alignment, outputs 240–246 vector-layer builds from exact Fall Fault/Error PDF
page 73, output 165's thought-cloud image region from PDF page 36, and title fit
across outputs 166–192. The diagram repairs keep titles and surrounding
objects editable; only the diagram/image region is raster-backed where needed.
Round 56b visually inspected all 272 mapped pages in 34 contact sheets against
the exact Fall Introduction/Fault/Error PDFs and decoded build order. No new
visual defect was identified in that sweep. The updated [page-level review
record](out/combined/final-batches/batch-01-round56b-full-page-review.csv) and the
`round56b_visual_review` column in the [272-row source/build map](out/combined/final-batches/batch-01-round39-expanded-map.csv) record all outcomes.
Intermediate builds are compared in cumulative decoded order when the source
PDF contains only the final state.

Output 29, native slide object `p26`, is the user-owned course schedule. The
user confirmed it is fine; it remains unchanged and no exception is open. All
52 build-bearing slides are classified: 37 expand into 198 cumulative states
and 15 remain static. Round 46's native metadata
audit records 689 speaker-note runs at 9 pt across all 272 slides, including
411 blank-note anchors; do not inspect notes visually.

The user confirmed that native Slides `insertComment` with the target page
object ID created visible “my test comment 3” on slide 1. Drive file-level
comments did not appear as slide comments; this annotation method is not a
slide repair. See the [Round 48 comment workflow](out/combined/SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).

At the Batch 1 acceptance checkpoint on 2026-11-29 19:14 UTC, Google Drive
“Allow all tools” and the session-wide project `libreoffice --headless`
authorization were active, no approval was pending, and the usage helper
returned `5h 88% left · weekly 61% left`. That usage reading is historical;
the live STATUS Doc is the source for current permissions and usage. The earlier
sandbox attempt exited while the Codex CLI loaded its status screen; STATUS
was updated before the successful escalation.

For details, see the [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md),
[Round 54–56 runbook](out/combined/SLIDE_CONVERSION.md#round-54--faulterror-page-69-body-alignment),
[current plan](out/PLAN.md), and [Drive access guide](out/combined/GOOGLE_DRIVE_ACCESS.md).
All 16 batches remain the required course sequence. Keep working through all
16; no approval delay or failed intermediate operation ends the project.

## Fall 2026 study guide

The historical study guide has 1,838 pages. Its generated PDF is not in this
checkout and is separate from the active slide-conversion inputs. It opens with a
six-page quick review and linked contents. Nine course maps highlight the
current section and link to its lectures and exercises.

### Recommended four-part split

| Part | Pages in the full guide | Content |
| --- | ---: | --- |
| 1. Foundations and coverage (recorded local artifact: `cs408-study-guide-1.pdf`; may be absent from this checkout) | 1–485 (485 pages) | Quick review, contents, syllabus, test design, input space partitioning, control flow, data flow, and logic coverage. |
| 2. Mutation, oracles, fuzzing, and minimization (recorded local artifact: `cs408-study-guide-2.pdf`; may be absent from this checkout) | 486–974 (489 pages) | Mutation testing, test oracles, property-based testing, Midterm 1 practice, fuzzing, Project 1, and delta debugging. |
| 3. Symbolic execution, regression, and advanced topics (recorded local artifact: `cs408-study-guide-3.pdf`; may be absent from this checkout) | 975–1489 (515 pages) | Symbolic and concolic execution, regression and integration testing, Midterm 2 practice, concurrency, static analysis, verification, and Project 2. |
| 4. Final review and supplemental topics (recorded local artifact: `cs408-study-guide-4.pdf`; may be absent from this checkout) | 1490–1838 (349 pages) | Course review, a practice final with worked solutions, and earlier material on bug reporting, production coverage, concurrency testing, record and replay, deterministic execution, and static testing tools. |

Parts 2–4 begin on existing course maps at natural changes of topic. The first
part builds the vocabulary and coverage criteria. The second pairs automated
test generation with the fuzzing project. The third keeps the remainder of
the main course sequence together. The fourth starts with the final review
and groups the optional older material behind it.

The parts preserve the original page order, course maps, and bookmarks for
their sections. PDF page labels keep the full guide's numbering. Keep the four
files together for links between parts. Some browser PDF viewers block links
to sibling files. The full guide provides continuous navigation in those
viewers.

### Course sources

The branch check at build time found four GitHub branches. The guide uses
`fall+2026` as its primary source. Both development branches,
`new-lab2-dev` and `project1-ai-policy`, were already merged into Fall.
The older Spring-centered collection is a candidate inventory, not a final
selection. Check Fall's complete Keynote inventory before calling any older
topic absent: Fall has Keynotes for concurrency, Static Analysis, verification,
and final review even where a matching PDF export is missing.

The main sequence includes all 19 numbered Fall lecture PDF exports, the
syllabus, six numbered homework sets including the Homework 6 draft, 13
quizzes, two lab handouts, and both Fall midterms with their practice versions.
The Fall lecture PDFs were exported from August through November 2026, later
than the January–August 2026 Spring-centered Keynote candidates. Treat Fall
content as authoritative for every topic it covers; include older material
only as a complete topic Fall does not cover, with its source and rationale
recorded in the [crosswalk](out/combined/source-version-crosswalk.csv). The
active branch already contains the Fall PDFs and 57 Keynote decks in
`slides/`; see the [PDF audit](out/combined/fall-source-metadata.csv) and
[Keynote inventory](out/combined/fall-keynote-inventory.csv).
Exercises and readings appear near the corresponding topics.

The selection rule is topic-level: use the complete Fall source for every
topic Fall covers; add Spring material only for a complete topic absent from
Fall. Do not cherry-pick older slides, examples, or subtopic supplements from
within a Fall-covered topic. Keep older sources in the crosswalk as comparison
and provenance evidence. Fall updates Introduction administration and uses
rocket, power-grid, and cloud-outage examples. The Spring Keynote has the
incorrect label “Therac-35,” while its paired PDF page 27 scans Nancy
Leveson's Therac-25 article; the isolated older page and generic casualty
transition are excluded because Fall supplies the complete Introduction
topic. Older failure examples are not added to Fall Fault/Error/Failure or
Regression Testing. The older integration-testing overview is not appended to
Fall Test Anatomy. The syllabus has no dedicated bug-reporting lecture, but
the Fall branch retains a complete newer Bug Reports and Triage deck updated
October 25, 2026; the two older Spring decks are comparison-only against it.
The newer deck retains February Project 1 and March midterm announcements that
must be corrected before conversion. Older slides 1831–1840 contain JPL coding standards and
Clang/cppcheck examples, while Fall has a current Static Analysis Keynote but
no PDF export in the 20-PDF set. Export and inspect that complete Fall source;
do not append selected older examples to it. See the
[crosswalk](out/combined/source-version-crosswalk.csv) and [current plan](out/PLAN.md)
for evidence and remaining checks. The Fall Static Analysis Keynote itself
still contains April 24 Project 2/HW5 announcements in three agenda-slide
variants; replace them with the current syllabus dates (HW6: Dec 4 at 6 PM;
Project 2: Dec 6). See the
[conversion runbook](out/combined/SLIDE_CONVERSION.md#static-analysis-and-coding-standards-source-review).
The older three-deck syntax-based-testing unit (combined slides 1222–1318) is
excluded: Fall Fuzzing and Mutation Testing cover its main grammar-based
input-generation, invalid-input mutation, and program-mutant lessons. Its
TSC/PDC/DC grammar-coverage criteria are isolated additions within those
Fall-covered topics, so they do not justify bringing the older 97 slides
forward. This content comparison is recorded in the
[older-topic audit](out/combined/older-topic-selection-audit.csv) and
[source-deck audit](out/combined/source-deck-topic-audit.csv).
The Fall Fault/Error/Failure deck's pages 31–62 include ordered execution-state
builds, followed by updated RIPR/revealability, a possibility table, and a
second exercise. Its older 2025 candidate section is mostly superseded.
Fall is the complete selected source for Test Case Minimization. Round 12
revision 2 reconstructed four older pages as a technical conversion pilot;
those pages are not selected for final content because they are an isolated
supplement inside a Fall-covered topic. The 49-page Fall lecture still needs
its own editable conversion. See the
[crosswalk](out/combined/source-version-crosswalk.csv) and
[detailed review](out/combined/SLIDE_CONVERSION.md#test-case-minimization-source-review).
The first symbolic-execution visual audit also corrected a misleading old
candidate range that mixed logic/CACC, symbolic execution, concolic execution,
and a MultiNyx hypervisor case study; those parts are now mapped to their
respective Fall topics while older-content decisions remain open. See the
[revised crosswalk](out/combined/source-version-crosswalk.csv) and
[review notes](out/combined/SLIDE_CONVERSION.md#symbolic-execution-and-concolic-source-review).
The older ISP map was also corrected: source slides 1831–1840 are Mars code
and static-analysis material, not ISP; the topic starts at 1841. Fall is the
selected complete ISP topic; older Multiple Base Choice and Iterator exercise
slides are not added as isolated supplements. See the
[ISP review](out/combined/SLIDE_CONVERSION.md#input-space-partitioning-source-review).



R101 also repairs Test Anatomy source slide 10, outputs 31–36: the unmapped prompt is removed, the image is faded to 15%, and the picture is placed behind editable text. The seven-slide Google pilot contact sheet was reviewed and matches exact Fall PDF page 9. Its PDF is 194,869 bytes, SHA256 `f993803d78422a0ecaa0b54d0a2fe07bfaa0acc05911674a9c9d1c5952a1d5bf`; the full batch remains under review.


R102 repairs Test Anatomy source slide 11 outputs 37–41 using the same source-matched pale image treatment and text stacking. The six-slide pilot contact sheet is visually checked against Fall PDF page 10; its PDF SHA256 is `f9611b7598d14f286fd66f36ef9ee22213985beed070ed37b3293c90a1413392`. Full candidate review remains open.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
