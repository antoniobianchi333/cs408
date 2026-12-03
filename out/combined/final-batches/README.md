# Final batch workspace

This folder holds the durable, compact maps and acceptance records for the
16 final course batches. If a Drive/Slides call returns 404, double-check and
correct the exact ID from fresh project-root metadata or its canonical link,
retry a read, and continue independent work while resolving it. The complete batch and topic boundaries are in
[`../BATCH_BOUNDARIES.md`](../BATCH_BOUNDARIES.md). Full-size working PPTX,
rendered PDFs, and disposable images stay in ignored `out/.build/` while a
batch is under construction. Every full-size native Google Slides batch deck,
including a WIP deck that still needs fixes, belongs in the shared Drive root
above `Pilots`. Use `CS408 Batch <n> - WIP - needs fixes` for an active
full-batch title, then rename that same file in place after acceptance to
`CS408 Batch <n> - accepted - <descriptor>`. Reserve `Pilots` for small
isolated test decks.

- [Round 257 outputs 78–80 review map](batch-02-round257-test-anatomy-slide27-review.csv) · [native repair generator](../repair_batch02_test_anatomy_slide27_native.py)
- [Round 256 output 77 review map](batch-02-round256-test-anatomy-slide26-review.csv) · [editable native repair generator](../repair_batch02_test_anatomy_static_slide26_visual.py)
- [Round 255 outputs 69–76 review map](batch-02-round255-test-anatomy-slide25-review.csv) · [native repair generator](../repair_batch02_test_anatomy_slide25_native.py)
- [Round 254 output 68 review map](batch-02-round254-test-anatomy-slide24-review.csv) · [title fit](../repair_batch02_test_anatomy_slide24_titles.py) · [editable green bullets](../repair_batch02_test_anatomy_slide24_bullet_colors.py) · [bullet alignment](../repair_batch02_test_anatomy_slide24_bullet_alignment.py)

## Current Batch 2 checkpoint — 2026-12-02 20:14 EST Indianapolis time; latest live Drive read verified the Round 257 WIP (290 slides)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 257 expanded Test Anatomy Keynote source order 27 / exact Fall PDF page 26 into outputs 78–80 as three ordered cumulative paragraph states. The latest verified native order has editable slides r257o78, r257o79, and retained p28 at WIP pages 78–80. Fresh project-folder listing and exact metadata confirm the same native Google Slides WIP, ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, directly in the project root; fresh Slides readback confirms 290 ordered slides at revision `je_Fbhs539Wopw`. The latest checked Google PDF is still the Round 257 290-page export (8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`); pages 78–80 passed focused review against exact Fall PDF page 26. The source/build map has 290 contiguous live positions and 66 outputs awaiting integration. Recent Drive listing, metadata, and Slides reads succeeded with no 404; no Drive or LibreOffice permission is pending. If a 404 recurs, verify the exact ID against fresh project-root metadata or its canonical link, correct any copied-ID error, and retry a read before diagnosing access. At 20:13 Indianapolis time, `python3 codex_usage.py read` exited with `TimeoutError`; current percentages are unavailable and 97%/100% is historical. Continue at output 81 / source order 28 / exact Fall PDF page 27. Full-batch page review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open.

All round-specific entries and queue notes below preserve their recorded historical state. Use this current checkpoint and `out/PLAN.md` for the active next action.

Round 253 evidence: [static-slide review map](batch-02-round253-test-anatomy-slide23-review.csv), [native headline repair generator](../repair_batch02_test_anatomy_static_slide23_visual.py), and [diagnostic](batch-02-diagnostic.md).

Round 252 evidence: [seven-state review map](batch-02-round252-test-anatomy-slide22-review.csv), [native build/geometry repair generator](../repair_batch02_test_anatomy_slide22_native.py), and [diagnostic](batch-02-diagnostic.md).

Round 251 evidence: [static slide review map](batch-02-round251-test-anatomy-slide21-review.csv) and [native repair generator](../repair_batch02_test_anatomy_static_slide21_visual.py).
Round 250 evidence: [static slide review map](batch-02-round250-test-anatomy-slide20-review.csv) and [native repair generator](../repair_batch02_test_anatomy_static_slide20_visual.py).
Round 249 evidence: [static slide review map](batch-02-round249-test-anatomy-slide19-review.csv) and [native repair generator](../repair_batch02_test_anatomy_static_slide19_visual.py).
Round 248 evidence: [five-state source/build review](batch-02-round248-test-anatomy-slide18-review.csv) and [generator](../repair_batch02_test_anatomy_slide18_native.py). Round 247 evidence: [five-state source/build review](batch-02-round247-test-anatomy-slide17-review.csv), [live-order reconciliation](batch-02-round247-live-order-reconciliation.csv), and [native generator](../repair_batch02_test_anatomy_slide17_native.py). Round 246 evidence: [output 46 visual/source review](batch-02-round246-test-anatomy-slide16-review.csv) and [native repair generator](../repair_batch02_test_anatomy_static_slide16_visual.py). Round 245 evidence: [four-slide visual/source review](batch-02-round245-test-anatomy-slides12-15-visual-review.csv) and [visual repair generator](../repair_batch02_test_anatomy_static_slides12_15_visual.py). Round 244 evidence: [five-output source/build review](batch-02-round244-test-anatomy-slide11-review.csv) and [native paragraph-build generator](../repair_batch02_test_anatomy_slide11_native.py). Round 243 evidence: [six-output source/build review](batch-02-round243-test-anatomy-slide10-review.csv) and [native paragraph-build generator](../repair_batch02_test_anatomy_slide10_native.py). Round 242 evidence: [seven-output source/build review](batch-02-round242-test-anatomy-slide7-review.csv) and [native paragraph-build generator](../repair_batch02_test_anatomy_slide7_native.py). Round 241 evidence: [two-output source/build review](batch-02-round241-test-anatomy-slide5-review.csv), [source slide 5 editable diagram repair generator](../repair_batch02_test_anatomy_slide5_diagram.py), and [first-build insertion generator](../repair_batch02_test_anatomy_slide5_first_state.py).

Disposable render PNGs and contact sheets may be deleted after their findings
and hashes are recorded in the durable maps/runbooks. Keep any source or repair
PNG that an active rebuild script still consumes until it is regenerated or
no longer needed.
The 2026-12-01 cleanup removed 1,022 Round 153–157 PNGs (319,941,780 bytes) and 677 disposable Round 161–163 low-resolution/intermediate PNGs (56,812,042 bytes); these are historical cleanup counts. The former 234-slide Round 191 checkpoint is superseded by the active Batch 2 checkpoint above. Its focused evidence remains in the [Round 191 review map](batch-02-round191-slide25-review.csv).
Rebuildable PDFs and focused renders remain under ignored `out/.build/` and may
be absent from a fresh checkout. The Round 167 source-derived AppleSymbols
image is rebuildable from the tracked asset builder. After durable review
evidence is recorded, remove disposable renders; retain source or repair assets
only while an active script needs them. The cleanup paths and render-recovery
lesson are in the [conversion runbook](../SLIDE_CONVERSION.md#2026-12-01-png-review-render-cleanup).

**Historical Batch 2 checkpoint — Round 248 (superseded by the Round 257 checkpoint above):** the root WIP has 275 slides at revision `0J1DPENMxTP74w`; the 356-output map has 275 unique, contiguous live positions and 81 outputs without live positions. Outputs 31–56 are integrated and focused-reviewed against exact Fall pages 9–17. Round 247 reconciled output 9 / native p4 at page 9. Continue at output 57. Output 298 exact-source comparison, full-deck review, notes audit, exceptions, and acceptance remain open. See the [diagnostic](batch-02-diagnostic.md), [Round 248 build review](batch-02-round248-test-anatomy-slide18-review.csv), [Round 248 native generator](../repair_batch02_test_anatomy_slide18_native.py), [Round 247 build review](batch-02-round247-test-anatomy-slide17-review.csv), [Round 247 order reconciliation](batch-02-round247-live-order-reconciliation.csv), [Round 247 native generator](../repair_batch02_test_anatomy_slide17_native.py), and [356-output map](batch-02-expanded-slide-map.csv).

## Required batch artifacts

Before a batch is accepted, its record must link to:

1. An ordered source/build map covering every source slide, every meaningful
   animation state, every generated static slide, and every required divider.
2. A final PPTX candidate and its local package/order diagnostics.
3. The final native Google Slides URL and structural readback.
4. The Google-exported PDF and a page-by-page visual review against the best
   available exact-revision source.
5. A concise repair log, open exceptions, and acceptance date.

Every original source deck in a final batch starts with one full-slide, solid
pale-yellow (`#FFF2CC`) editable divider. Center the exact source filename in
24 pt bold Arial and the following topic in 28 pt regular Arial. Include
explicit rectangle geometry for the generated text boxes so Google Slides
retains them. The divider gets its own generated row in the map.
Do not split source decks, topics, or meaningful build sequences at batch
boundaries.

**Superseded Round 230 checkpoint — 2026-12-02 07:05 Indianapolis time (America/Indiana/Indianapolis):** R222–R230 passed focused review for outputs 313–356. R229 repaired the malformed imported diagram in outputs 348–350 using a source-exact lower-region image while preserving editable recap text. Output 298 remains a source-revision discrepancy with an open exact-revision PDF request. The project-root WIP has 238 slides at revision `U7VtyfQIdGrbyw`; its fresh Google PDF is 7,866,836 bytes, SHA256 `ff628d7888eec767cc8c3a0fcdd55af25abfb45bb1a487f1866d29b88d51cdaa`. All 356 output/source-state rows are accounted for. Continue the full 238-page review from WIP page 1, then reconcile maps, notes and local package before acceptance. See [R230](batch-02-round230-slide57-review.csv), [R229](batch-02-round229-slide56-review.csv), [R228](batch-02-round228-slide55-review.csv), the [diagnostic](batch-02-diagnostic.md), and the [plan](../../PLAN.md). Batch 2 remains unaccepted.

Batch 2's current 356-row output map is tracked as
[`batch-02-expanded-slide-map.csv`](batch-02-expanded-slide-map.csv). It records
source deck/page, generated build state, and the latest review-map link for
each reviewed output. A pilot review does not mark the full-WIP check complete.

## Batch 1 accepted; Batch 2 active

**Batch 1 acceptance snapshot — 2026-11-29, Round 58:** Batch 1 is accepted. The same
native deck remains in the project root at 272 slides and revision
`LKa7qE7SnaYQHQ`, titled `CS408 Batch 1 - accepted - 272 slides (Round 57)`.
Its latest Google PDF has 272 pages, is 8,082,562 bytes, and has SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. The
user confirmed that schedule object `p26` at output 29 is fine; it remains
unchanged and no exception is open.
The current divider map rows are outputs 1 and 85. Output 63 is an
Introduction build state; page 63 was the divider position only in the
pre-expansion WIP.

Rounds 54 and 55 reviewed/repaired Fault/Error outputs 224–225 and 240–246.
Round 55 uses exact Fall PDF page 73 vector-layer filtering for the seven
cumulative states, preserving overlapping static vector lines; only the diagram
region is image-backed and titles remain editable. Round 56 repaired the image
region on output 165 from Fall PDF page 36 and adjusted the Modeling
Computations title run on outputs 166–192 to fit on one line. Round 56b
visually inspected all 272 mapped pages across 34 contact sheets. No new
visual defect was identified. Intermediate build states were checked in
decoded Keynote order where the source PDF shows only the completed state.

Page-level outcomes are in the [Round 56b full-page review
CSV](batch-01-round56b-full-page-review.csv); the same statuses are linked in
the `round56b_visual_review` column of the [272-row source/build
map](batch-01-round39-expanded-map.csv). The user confirmed the only remaining
page disposition, and the [acceptance record](batch-01-acceptance.md) records
the passed gate. Batch 2 is active. Continue through Batch 16 in order. No
reason is a good reason to stop before all 16 batches pass acceptance; keep
advancing independent work and resume delayed operations.

### Historical Round 190 checkpoint — 2026-12-02 02:24 Indianapolis (America/Indiana/Indianapolis)

### Historical checkpoint — 2026-12-02 13:36 Indianapolis time (EST), Round 241 integrated outputs 19–20 (superseded by Round 242)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 250 repaired and reviewed output 58 / native `p21` for Test Anatomy source order 20 / exact Fall PDF page 19. The source inventory records zero build events, zero build chunks, and zero transitions, so this remains one complete static slide. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 275 ordered slides at revision `JRMrRdPlC8nzSw`. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against the exact Fall PDF. The title and body use Source Sans Pro with bold topic labels, code remains editable in Source Code Pro 21 pt, and the anatomy image, rule, wash, and measured code frame remain editable/native. All speaker-note runs read at 9 pt. The live map has 275 unique contiguous positions; 81 of 356 outputs remain unmapped. No Drive or LibreOffice approval is pending. The usage helper was retried at 16:12 Indianapolis time and exited 1 with `TimeoutError` while opening Codex `/status`; current percentages are unavailable and 97%/100% is historical. Fresh project-root metadata confirmed the canonical WIP ID and parent; native reads, revision-guarded writes, and Google PDF exports succeeded, and no call returned 404. Continue at output 59 / source order 21 / Fall PDF page 20. Full-batch review, output 298 source comparison, notes audit, exceptions, and acceptance remain open.

Round 239 applied the [editable diagram-path repair generator](../repair_batch02_test_anatomy_slide4_diagram.py) to outputs 10–18. The [Round 239 repair map](batch-02-round239-test-anatomy-path-repair.csv) records native IDs, build states, object counts, revision, and Google PDF evidence.

The prepared [Round 235 output 19 state generator](../repair_batch02_test_anatomy_slide5_first_state.py) duplicates the retained final `p6` slide and removes only future group 388; run it after inserting output 8, then read back position and objects.

The [Round 192 review map](batch-02-round192-slide26-review.csv) and [native repair generator](../repair_batch02_inputspace_slide26_native.py) preserve the current evidence. See the [Round 191 review map](batch-02-round191-slide25-review.csv) and [356-row source/build map](batch-02-expanded-slide-map.csv).

The earlier Round 191 and Round 190 checkpoints below are historical.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 250 repaired and reviewed output 58 / native `p21` for Test Anatomy source order 20 / exact Fall PDF page 19. The source inventory records zero build events, zero build chunks, and zero transitions, so this remains one complete static slide. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 275 ordered slides at revision `JRMrRdPlC8nzSw`. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against the exact Fall PDF. The title and body use Source Sans Pro with bold topic labels, code remains editable in Source Code Pro 21 pt, and the anatomy image, rule, wash, and measured code frame remain editable/native. All speaker-note runs read at 9 pt. The live map has 275 unique contiguous positions; 81 of 356 outputs remain unmapped. No Drive or LibreOffice approval is pending. The usage helper was retried at 16:12 Indianapolis time and exited 1 with `TimeoutError` while opening Codex `/status`; current percentages are unavailable and 97%/100% is historical. Fresh project-root metadata confirmed the canonical WIP ID and parent; native reads, revision-guarded writes, and Google PDF exports succeeded, and no call returned 404. Continue at output 59 / source order 21 / Fall PDF page 20. Full-batch review, output 298 source comparison, notes audit, exceptions, and acceptance remain open.

## Round 129 — Input Space slide 24

The two-slide pilot is
[`CS408 Batch 2 R129 - Input Space slide 24 outputs 251-252 - Pilot`](https://docs.google.com/presentation/d/1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA/edit),
ID `1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA`, in `Pilots`, final
revision `43cN0nvRGPnUAA`. Readback confirms the pop and text-appearance states
in order, with 20 and 21 editable page elements and no image elements. Source
Sans Pro restores title/body metrics; the first body paragraph is 36 pt and
paragraphs 2–3 are 34 pt so the final bullet stays above the diagram. The
two-page Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; both
pages were inspected against exact Fall PDF page 24. See the [R129 review map](batch-02-round129-slide24-review.csv). Pilot evidence only. Integrate both
states into the existing root WIP after rechecking its revision, then verify
them in a fresh full-deck PDF.

## Round 130 — Input Space slide 25, output 253

The one-slide pilot is
[`CS408 Batch 2 R130 - Input Space slide 25 output 253 - Pilot`](https://docs.google.com/presentation/d/1ZbwZW3Nm-Ic5XD-JL-YucRwmKMBQoeGMI4R6OoxkXuc/edit),
ID `1ZbwZW3Nm-Ic5XD-JL-YucRwmKMBQoeGMI4R6OoxkXuc`, in `Pilots`, final
revision `dAzwimti2_3Z7Q`. Against exact Fall PDF page 25, native Source Sans
Pro plus 34 pt on paragraphs 2–3 keeps the final bullet above the diagram.
Style whole paragraphs at 16.2 pt first, then restore each separate narrative
run; this preserves the bullet glyph size. Restore bold/color ranges after font
updates. Widen the four editable labels to 72 pt about their original centers,
and use subscript on each digit. Rotate the question text box -13 degrees to
match its callout. All 19 page elements remain editable, with no image
fallback. The source outline treatment on “Black Box / SUT” is represented by
dark-gray editable text because Google Slides does not retain text outline
effects. The one-page Google PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`; the
page was visually inspected. See the [R130 review map](batch-02-round130-slide25-review.csv). This is pilot evidence only. Apply the
repairs in the same root WIP after checking its live revision.

## Round 131 — Input Space slide 26, output 254

The one-slide pilot is
[`CS408 Batch 2 R131 - Input Space slide 26 output 254 - Pilot`](https://docs.google.com/presentation/d/1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to/edit),
ID `1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to`, revision
`HfUgJBFxEz2gJw`, in `Pilots`. Against exact Fall PDF page 26, native widening
of the editable body box restores source-like wraps and moves the final bullet
above the diagram. The blue angled callout still covers the same first/second
bullet area as in the source. The word “one” is dark gray and editable because
Google Slides does not retain its white text outline. Readback confirms 17
editable elements and zero images. The one-page PDF is 55,587 bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`; it was
visually compared with the exact source. The speaker-note part in the local
PPTX is 9 pt. The compact `get_presentation` response used in R131 omitted
notes; a follow-up native note audit can use `get_slide`, which exposes
`slideProperties.notesPage`. See the [R131 review map](batch-02-round131-slide26-review.csv). Pilot evidence only;
apply both native repairs to output 254 in the same root WIP after reading its
live revision.

## Round 132 — Input Space slide 27, output 255

The one-slide pilot is
[`CS408 Batch 2 R132 - Input Space slide 27 output 255 - Pilot`](https://docs.google.com/presentation/d/1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo/edit),
ID `1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo`, revision
`mWrVeq4gyHlILA`, in `Pilots`. Against exact Fall PDF page 27, widening the
editable body box restores source-like wrapping and keeps the last bullet
above the diagram. The angled callout overlap matches the source. Dark-gray
editable text keeps “one” visible because Slides does not retain its outline
effect. Native readback confirms 17 editable page elements and zero images.
The one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; visual
inspection against the exact source is complete. The local PPTX notes part is
9 pt. The compact `get_presentation` response used in R132 omitted notes, so
that pilot did not verify native note runs; a follow-up can use `get_slide`,
which exposes `slideProperties.notesPage`. See the [R132 review map](batch-02-round132-slide27-review.csv). Pilot evidence only; apply the same
geometry and color repair to output 255 in the root WIP after checking its
live revision.

## Round 133 — Input Space slide 28, outputs 256–259

The repaired four-slide pilot is
[`CS408 Batch 2 R133 - Input Space slide 28 outputs 256-259 - Repaired pilot`](https://docs.google.com/presentation/d/1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM/edit),
ID `1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM`. Native readback confirms
the three text reveals followed by an editable populated 3×4 table; zero image
fallbacks. The tracked [local table repair](../repair_batch02_inputspace_slide28_table.py)
fills the final state and validates the 356-slide package. Source Sans Pro is
restored, but native readback found that bold formatting was cleared on four
body ranges and on table headers/row labels. Two write attempts received
project quota 429; the latest read confirms revision `J8RRYzkGi3f7-A` is
unchanged. The consolidated bold repair and final PDF/source review are
pending. See the [R133 review map](batch-02-round133-slide28-review.csv).

Input Space slide 8 maps to three ordered states at outputs 167–169; portrait
picture 433 precedes text shapes 431 and 432. Slide 22 has ten states at
outputs 240–249, with editable partition lines 806–808. The newly mapped slide
11, 15, 17, and 36 states occupy outputs 180–197, 210–211, 217–224, and
295–297. Slide 32's unavailable movie is represented by its source poster
composite as one static slide. The local table repair restores all 312 cells
in 21 editable tables. These package/map/note checks and the 356-page local
LibreOffice PDF are diagnostic only; the local PDF is not Google acceptance
evidence.

The exact Fall portrait and table-overlap repair for Input Space slide 17 has
passed a small [nine-slide Google pilot](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit).
It contains one divider and all eight ordered states. Its editable table and
text remain native; readback at revision `1pLsxVTH4MD9DQ` confirms Source Sans
Pro, preserved bold/underline runs, 9 pt notes, and a 920 pt body box. The Key
Idea was increased from 27 pt to 36 pt to match the exact Fall source's
three-line wrap. A fresh nine-page Google PDF after that change has 139,266
bytes and SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`; its last
page was visually compared with exact Fall PDF page 17. The full nine-page
pilot contact sheet was reviewed across all eight states; the table builds by
column and the Key Idea text appears only in the final state, as mapped. The
current repair script is
[`repair_batch02_inputspace_page17_portrait.py`](../repair_batch02_inputspace_page17_portrait.py).

Round 98 removes the unmapped stale prompt from Test Anatomy source slide 4 outputs 9–18. The repair is tracked and verified in an 11-slide Google pilot; the 11-page PDF SHA256 is `320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`.

Round 101 also repairs Test Anatomy source slide 10 outputs 31–36. Its seven-slide Google pilot confirms the 15% pale image is behind the title and editable definition text; full-deck validation remains open.

Round 102 also repairs Test Anatomy source slide 11 outputs 37–41; the six-slide Google pilot confirms the title, faded image, and ordered bullets against Fall PDF page 10.

Round 103 removes 59 copied, unprinted prompt objects from the candidate and fades/reorders the repeated anatomy illustration on 30 placements. The exact 37-page Fall PDF contains no prompt. The 356-slide local package passes validation; the seven-slide [Google pilot](https://docs.google.com/presentation/d/1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw/edit) has revision `g8ZEv-MWfeslXg`, and its seven-page Google PDF has SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. All pages were inspected. Full candidate review and full-WIP integration remain open. The exact-source overlap on Fall page 31 is preserved and recorded in the diagnostic.

Round 104 restores the editable title panel and source Bebas Neue 97 pt title
on output 109 / Input Space source slide 1, and adds a text-free exact-source
photo patch between the panels. Its 356-page local PDF is 35,669,884 bytes,
SHA256 `7a1c0eac0f187898c7910176b2e042bb65f54de67247489daf66072d1e430a2b`.
The one-slide Google pilot is ID
`1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`; readback confirms editable
Bebas Neue title and picture. Its fresh one-page Google PDF is 462,850 bytes,
SHA256 `37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`, and
was inspected against exact Fall page 1. The full candidate remains
unreconciled with the 92-slide root WIP. See the [Round 104 review row](batch-02-round104-cover-review.csv).

Round 105 reviewed all 51 cumulative states of Input Space source slide 3 at
expanded outputs 111–161. The final-state native Google pilot exposed Source
Sans Pro-to-Arial substitution that wrapped three legend labels. Applying
Source Sans Pro 14 pt to the seven editable label shapes fixed the wraps; the
one-page Google PDF is 91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`, and was
visually checked against exact Fall PDF page 3. Apply the same updates to all
51 states after full-WIP reconciliation. See the
[Round 105 review row](batch-02-round105-slide03-review.csv).

Round 106 removes four whitespace-only paragraphs from candidate output 162 /
Input Space source slide 4. The fixed one-slide Google pilot reads back six
meaningful editable paragraphs and no empty bullets; its one-page PDF (38,206
bytes, SHA256
`d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`) matches
exact Fall page 4. Apply the local repair during candidate rebuild and verify
it again in the full WIP. See the [repair
script](../repair_batch02_inputspace_slide04_empty_bullets.py) and [R106 review
row](batch-02-round106-slide04-review.csv).

Round 108 reviews the two builds of Input Space source slide 7 at outputs
165–166. The local repair merges the continuation into the existing editable
text box; native Source Sans Pro 36 pt preserves the source wrap after Google
import. Native readback confirms 29 pt Source Code Pro remains on the code.
Both Google PDF pages match exact Fall page 7 (240,106 bytes, SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`). This
pilot repair is not yet integrated into the full WIP. See the [repair
script](../repair_batch02_inputspace_slide07_build_text.py) and [R108 review
row](batch-02-round108-slide07-review.csv).

Round 109 reviews the three builds of Input Space source slide 8 at outputs
167–169. The local repair replaces the full poster rectangle with the clipped
Fall portrait in all states and merges the final continuation into one
editable text box. Native Source Sans Pro 36 pt restores the source fit after
Google import; Source Code Pro code remains editable. Native readback confirms
9 pt notes, and the three-page Google PDF matches exact Fall page 8 (459,132
bytes; SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`). This is
pilot evidence only. See the [repair script](../repair_batch02_inputspace_slide08_builds.py)
and [R109 map](batch-02-round109-slide08-builds-review.csv).

Round 112 reviews all nine Input Space slide 9 states at outputs 170–178. Its
tracked repair reverses editable custom paths 438/443 so the arrowheads point
from the callouts to “Choose” and “block,” matching exact Fall PDF page 9. The
native Google pilot has nine ordered slides at revision `g43vHpzaBTi7Lg`, with
editable arrows and 9 pt notes throughout. All nine pages were inspected; the
fresh PDF SHA256 is
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. The
repair is not integrated into the full WIP. See the [R112 repair](../repair_batch02_inputspace_slide09_build_arrows.py)
and [review map](batch-02-round112-slide09-review.csv). Continue from output
179 / Input Space slide 10.

Round 113 verifies output 179 / Input Space slide 10 against exact Fall PDF
page 10. Its rotated Key Idea banner intentionally overlaps the original
paragraph and arrows; the objects remain editable. Native Source Sans Pro 32 pt
restores the source's three-line wrap and mixed emphasis; the one-page Google
PDF SHA256 is
`310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2` (61,506
bytes), and
native notes read back at 9 pt. This is pilot-only evidence. See the [R113
repair generator](../repair_batch02_inputspace_slide10_keyidea.py) and [review
map](batch-02-round113-slide10-review.csv). Apply it to the full WIP with the
live object ID and verify output 179 in the full Google PDF.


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

Round 117 rechecks outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Full-WIP integration and full-export review
remain open. See the [R117 review map](batch-02-round117-slide15-review.csv).

Round 118 verifies all five Input Space slide 16 states at outputs 212–216
against exact Fall PDF page 16. The build map hides the editable Key Idea panel
and text until state 5. A five-page Google pilot matches the source's callout
wrap using Source Sans Pro 36 pt and preserves its mixed emphasis. The PDF is
283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. Pilot
review is complete; full-WIP integration remains open. Continue at output 232 /
slide 19 after using the existing full review of slide 17.



Continue at output 233 / Input Space slide 21. Outputs 180–232 have pilot reviews, but still need full-WIP integration and full-export confirmation.

The existing native WIP remains the 92-slide project-root deck at the last
fully logged revision `l-oeZoiXRn3Mfg`, with Round 74 as its latest full Google
PDF. Rounds 97–98 made no full-WIP write or fresh full-deck export, and the
356-slide candidate has not been reconciled. Round 97's 21-slide Google pilot
confirms 19 editable tables and all 216 populated cells in Source Sans Pro 28 pt
on the original table grid, with the crossed-line builds and source divider in
order. Inspect all 356 candidate slides,
re-read the WIP metadata and revision immediately before a write, reconcile
into the same deck, read back native order/objects, and complete full Google
PDF review before acceptance and Batch 3.


The exact Fall references, visual repairs, and reference gap remain documented
in the [diagnostic](batch-02-diagnostic.md) and
[conversion runbook](../SLIDE_CONVERSION.md#round-94--batch-2-slide-17-source-matched-layout-repair-pilot).

### Historical Batch 2 checkpoint — 2026-11-29 19:42 EST (superseded by Round 72)

Batch 2 is active and not accepted. The full 92-slide native Google WIP is in
the project root as [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
at current revision `7ccoMWkQBSbc_g`. Live metadata confirms the exact title
`CS408 Batch 2 - WIP - needs fixes` and project-root location. The deck has
two dividers, 38 unskipped Fall Test
Anatomy slides, and 52 unskipped Fall Input Space slides. Keep this one WIP;
repair it in place and do not create another full-batch deck.

Round 69 exported 92 Google PDF pages at revision `D8n9wFBGSiVqZA`, 6,806,325
bytes, SHA256
`123b1e92accc42f10cd9a424e36cb4aa4fdd36ad5e8a7aa0d71cf13ce3c3ea86`. The
PDF predates the output 52 `OR` label spacing update and needs a fresh export.
The photo objects on outputs 51, 53, and 54 now use the exact Fall crop and
source placement; all three were visually compared. All 21 native tables are
populated with the 312 mapped cells, and readback reports no empty cells.
Output 75's 24 pt “Equalateral” cell fits. The latest native write moved the
two output 52 `OR` labels to measured source positions at revision
`7ccoMWkQBSbc_g`, after the Round 69 export. The next repair set must be
followed by a fresh full Google PDF. Visual review of all 21 table pages and
the full 92-page deck is still open.

Outputs 2–3 remain repaired and checked against exact Fall PDF pages 1–2. The
page 2, page 3, and page 8 Input Space source repairs are integrated into the
local candidate. Remaining issues include wrapped body/table overlap at 74,
source build content at 76, non-source overlays at 79–80, a clipped rotated
callout at 81, and an `OBJ` formula placeholder at 84. Meaningful builds still
need classification/expansion and a complete generated-state map. Crosswalks
resolve 84/85 Test Anatomy and 230/238 Input Space build chunks; one Test
Anatomy and 8 Input Space object targets remain unresolved. The older Test
Anatomy PDF has no exact page for one newer Keynote slide; retain that gap.

The page 8 portrait/text source repair is in
[`repair_batch02_inputspace_page8_portrait.py`](../repair_batch02_inputspace_page8_portrait.py)

The Input Space page 9 editable-arrow repair is in
[`repair_batch02_inputspace_page9_arrows.py`](../repair_batch02_inputspace_page9_arrows.py). It restores both custom paths from the exact source bounds before the expanded candidate is rebuilt.
and verified in its small Google pilot. Google needed a native Source Sans Pro
font/spacing repair after import. The page 2 bullet repair is in
[`repair_batch02_inputspace_page2_bullets.py`](../repair_batch02_inputspace_page2_bullets.py);
its small Google pilot confirms the editable two-level bullets and removal of
empty paragraphs. These source repairs are integrated into the rebuilt local
candidate.

Round 61 repairs the page 3 graph with
[`repair_batch02_inputspace_page3_graph.py`](../repair_batch02_inputspace_page3_graph.py).
The exact Fall PDF arrow paths and arrowheads replace 23 malformed imported
custom-arrow shapes as a transparent overlay; state nodes and all labels remain
editable. Seven 14 pt legend labels now fit one line, and “Last Time” and
“Today” are bold as in the source. The small native Google pilot is revision
`gGykbex72iHF7A`; its two-page PDF is 100,642 bytes, SHA256
`22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`. Both
pages were inspected. The only image fallback on this slide is the arrow
region.

The tracked candidate builder reports 92 ordered static slides and 9 pt
speaker notes on every slide. Full native table readback found 21 empty table
objects across 19 output slides: 51–59, 68–69, 74–76, 79–81, 84, and 86.
They map to Input Space source slides 11–19, 28–29, 34–36, 39–41, 44, and 46;
source slides 39 and 40 each have two tables. Source/build-map reconciliation
confirms 21 selected source PPTX graphic-frame tables match the 21 native
Google tables by source page and row/column dimensions. The earlier report of
15 source frames was a provisional count and is corrected. The tracked
[312-cell map](batch-02-input-space-table-map.csv) records source text, font
styling, alignment, and PDF-measured geometry; the request generator is
[`repair_batch02_inputspace_tables.py`](../repair_batch02_inputspace_tables.py).
Local reconciliation verified all mapped cell counts and table dimensions.
Build classification, editable table repairs, the completed generated-slide
map, and all full-batch Google acceptance checks remain open. Continue
repairing this same native WIP in place. See the detailed
[Batch 2 diagnostic](batch-02-diagnostic.md),
[Round 59 page 8 repair](../SLIDE_CONVERSION.md#round-59--batch-2-input-space-page-8-portrait-and-text-repair),
[Round 60 page 2 repair](../SLIDE_CONVERSION.md#round-60--batch-2-input-space-page-2-native-bullet-repair), and
[Round 61 page 3 repair](../SLIDE_CONVERSION.md#round-61--batch-2-input-space-page-3-graph-repair-and-static-candidate-rebuild).

The notes audit still records 689 native speaker-note runs at 9 pt across 272 slides, including blank-note anchors; notes are confirmed by metadata only, never visually.

Round 57 passed local package and source/order reconciliation. The temporary
validation copy has 272 ordered slides, 272 unique linked 9 pt notes pages,
and 405 explicitly sized note-body runs (284 nonblank, 121 blank). All 155
populated note bodies match the Round 40 comparison package; the 117 missing
relationships were blank. It has valid ZIP integrity and no unresolved
internal relationships. The fresh native readback reconciled to all 272 map
rows with zero changed mappings and zero gaps. See the [Round 57 runbook
entry](../SLIDE_CONVERSION.md#round-57--local-package-notes-and-live-order-reconciliation)
and [Batch 1 acceptance record](batch-01-acceptance.md). The local check does
not alter the Drive WIP or its visual repairs.

The chronological Round 48–57 records below retain their then-current findings. Their open queues and pending statuses are historical and are superseded by Round 58 above.

### Historical pre-acceptance checkpoints (superseded by Round 58)

Round 48 verified the visible comment workflow on slide 1: use native Slides
`insertComment` with the page object ID, then read the comment thread back.
The user confirmed “my test comment 3” appeared on the slide and reconfirmed
on 2026-11-29 that it is visible in the Slides UI. Drive-level file comments
did not appear there. This was annotation-only and did not change slide
content or count as a repair. See the
[Round 48 runbook](../SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).
On 2026-11-29, the user reconfirmed they can see that comment in the Slides UI.

All 52 build-bearing slides are classified: 37 expand into 198 cumulative
states and 15 remain a single static slide. The local candidate has 272
ordered rows, valid package/order checks, and a diagnostic PDF, but its
LibreOffice rendering substitutes some fonts. Use the Google PDF for
font-sensitive review. Round 39 repaired Fault/Error pages 24, 61, and 69 in
the local candidate. Round 40 confirmed 9 pt speaker-note runs on the original
142 WIP slides and the local package has notes pages for all 272 slides. Round
46's native metadata readback verified every note page and object: all 689
speaker-note runs across the 272 slides are explicitly 9 pt, including 411
blank-note anchors. See the per-slide
[native note audit](batch-01-round45-native-note-audit.csv). Notes were not
inspected visually.

Round 41's full native readback recursively included grouped text and native
element IDs. It corrected 28 algorithmic map alignments and two image-mask
ties confirmed against exact source pages. These 30 source/map alignments are
not visual repairs. The correspondence map and insertion-gap map were the
pre-integration structural plan; after Round 43 all planned build-state slide
IDs are now in the deck. See the visual overrides in
[batch-01-wip-visual-alignment-overrides.json](batch-01-wip-visual-alignment-overrides.json).

The tracked [planner](../prepare_batch01_wip_state_plan.py) emits a separate
272-request order set with every final slide ID listed once: 129 actual moves
and 143 same-position no-ops. Round 44 sent a same-position request for Pilot
slide `p1` at index 0, and the API accepted it. Readback at revision
`mwVhbcO6V10VyA` confirmed all 11 Pilot slide IDs stayed in their original
order. A fresh 272-ID WIP readback at revision `9XZgOPRlL04Qkg` was checked
against the candidate maps. The new
[live-order planner](../plan_batch01_wip_reorder.py) simulated its final order
and produced 129 moves plus 143 no-ops; the readback SHA256 is
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`, and its
ignored output is `out/.build/batch-01/round44-reorder-plan.json`. Round 45
applied that plan at revision `iFundVtnBZdjXg`; the fresh readback matches all
272 IDs in candidate order. Round 46 verified the native note metadata at 9 pt;
see the [per-slide note audit](batch-01-round45-native-note-audit.csv). Round
49's historical baseline is superseded by the
[Round 51 diagnostic](batch-01-diagnostic.md)
and [runbook](../SLIDE_CONVERSION.md#round-51--introduction-page-26-build-sequence-and-arrow-repair).
Continue repairing the same WIP and inspect changed pages and neighboring
states before acceptance. See the [Round 45 order record](../SLIDE_CONVERSION.md#round-45--full-wip-final-order-write-and-readback),
[Round 46 notes record](../SLIDE_CONVERSION.md#round-46--native-speaker-notes-verification),
and the [current Batch 1 diagnostic](batch-01-diagnostic.md).

Batch 1 covers Week 1: Introduction and administrivia, followed by Faults,
Errors, and Failures. The current 272-row source/build map links selected
source PDF pages to candidate outputs and static build states. The native WIP
contains all mapped slides in candidate order: Round 45's readback at revision
`iFundVtnBZdjXg` verified all 272 final positions. Keynote order/skip decoding shows the
30 and 79 unskipped slides map one-to-one, in order, to the two reference PDFs
and candidate slides. Other candidates are skipped in the Keynote slide tree.
The active slides' build chunks are decoded. All 52 build-bearing slides are
classified: 37 expanded source slides account for 198 cumulative states, and
15 no-expansion decisions keep one final static slide. Round 37 adds the
Introduction PDF page 26 reveal sequence (outputs 64–72) and editable text
layout repairs on Introduction page 26 and Fault/Error pages 12 and 69. Round
36 added Introduction PDF page 25 and pages 28–30, plus Fault/Error pages 2,
19, 23, 27, 30, 33, 35, 64, 70–72, 75, 77, and 79. Page 77 grows two
synchronized editable tables through nine row states. The no-expansion builds
include Introduction pages 5, 14, and 16 and Fault/Error pages 5, 14, 32, 42,
50, 59, and 76. The original 37 states across six Introduction slides passed
local review, native Google readback, and page-by-page PDF review. The five
states on pages 2–3 and three states on page 27 passed the Round 28 native
Google pilot.

- [Batch 1 diagnostic and visual findings](batch-01-diagnostic.md)
- [Introduction reference-page candidates](batch-01-introduction-provisional-page-map.csv)
- [Introduction converted-slide audit](batch-01-introduction-candidate-audit.csv)
- [Introduction Keynote effect/build-marker audit](batch-01-introduction-build-marker-audit.csv)
- [Introduction Keynote slide/build sequence](batch-01-introduction-build-sequences.csv)
- [Fault/Error reference-page candidates](batch-01-fault-error-provisional-page-map.csv)
- [Fault/Error converted-slide audit](batch-01-fault-error-candidate-audit.csv)
- [Fault/Error Keynote effect/build-marker audit](batch-01-fault-error-build-marker-audit.csv)
- [Fault/Error Keynote slide/build sequence](batch-01-fault-error-build-sequences.csv)
- [Batch 1 input manifest](batch-01-inputs.json)
- [Build-state decisions and chunk map](batch-01-build-expansion.json)
- [Round 45 native note metadata audit](batch-01-round45-native-note-audit.csv)
- [Round 39 expanded source/build map](batch-01-round39-expanded-map.csv) (current local candidate map; phase-one structure is integrated and Round 45 native order matches it; review pending)
- [WIP-to-candidate correspondence map](batch-01-wip-round39-correspondence.csv) (Round 41 content; all 142 WIP slides mapped in order)
- [WIP expansion-gap map](batch-01-round39-wip-expansion-gaps.csv) (Round 41 content; 130 build-state rows at 31 WIP anchors)
- [WIP correspondence reconciler](../reconcile_batch01_wip_candidate.py) (aligns full native text and object-ID readback to candidate build states)
- [WIP state-operation planner](../prepare_batch01_wip_state_plan.py) (dry-run only; builds duplicate/edit/position requests and local image sidecars from native readback, maps, manifest, and candidate PPTX)
- [Live-order reorder planner](../plan_batch01_wip_reorder.py) (dry-run only; validates a fresh 272-slide native sequence against the candidate maps and simulates each one-slide move)
- [WIP visual-alignment overrides](batch-01-wip-visual-alignment-overrides.json) (records the two image-mask ties resolved by exact-source visual review)
- [Round 37 expanded source/build map](batch-01-round37-expanded-map.csv) (historical candidate)
- [Round 28 native Google pilot source/build map](batch-01-round28-google-pilot-map.csv)

The corresponding PDFs are `slides/f26-pdfs/01-408st-introduction.pdf` and
`slides/f26-pdfs/02-408st-fault-error-failure.pdf`. Diagnostic PPTX files,
PDFs, and contact sheets are under ignored `out/.build/batch-01/` and must be
regenerated if that directory is cleared. The reusable
[`expand_batch_build_states.py`](../expand_batch_build_states.py) creates
cumulative paragraph or object-visibility states from the manifest above.
The current ignored local candidate is
`out/.build/batch-01/round39-page24-repair/batch-01-expanded-candidate.pptx`;
its 272-row output map is in the same directory. It is built from the repaired
111-page base and has 272 ordered slide references, valid ZIP integrity, and
SHA256 `3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`.
The local diagnostic PDF has 272 pages, is 5,228,469 bytes, and has SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. The
Fault/Error divider is at local output page 77. Before Round 43, the 142-slide
WIP placed it at page 63; Round 45 reordered the expanded WIP to match the
local candidate's 272-slide order.
The page 77 By Row sequence retains both tables as editable and grows them in
synchrony; local PDF states 1, 2, 5, and 9 were inspected. Linux
LibreOffice font substitutions limit its use as an acceptance reference.
The builder and expander apply 9 pt to every slide's notes. Their shared
[`speaker_notes.py`](../speaker_notes.py) helper adds an editable notes page
with a single whitespace run when a slide has no source notes. The
Round 40's native notes-only checkpoint and Round 34 export below are
historical evidence from before Round 43. Round 43 integrated all 130 generated
states and 617 phase-one edits into the same root WIP. Its last confirmed
readback has 272 unique planned slide IDs at revision `iFundVtnBZdjXg`, now in
candidate order. The Round 34 PDF remains a 142-page pre-integration export,
not a current visual check. Round 46 verified all 689 native note runs at 9 pt
across the 272 slides, including 411 blank-note anchors; see the linked
per-slide audit CSV. Use the runbook's current Batch 1 checkpoint before
continuing. Rounds 30–34 repaired selected pages, including page 42 after the
final heading edit; the page was compared with exact Fall Introduction PDF
page 16. At that checkpoint, full-size Google review had not established a
repaired-slide count and Batch 1 remained unaccepted. Round 56b later completed
the full review and Round 58 accepted the batch. The user set the Google Drive plugin to
“Allow all tools”; no approval is pending, and project operations remain
limited to the CS 408 folder. The two source-deck dividers were blank on the first import
because their generated DrawingML text boxes lacked explicit rectangle
geometry. A two-slide Google pilot confirmed that adding `a:prstGeom` retains
both editable labels. The WIP now uses a solid pale-yellow `#FFF2CC`
background, 24 pt bold Arial filenames, and 28 pt regular Arial topics.
Output pages 24–25 (Introduction PDF pages 7–8) now use the source's 80 pt
Source Sans Pro title and 66 pt Bebas Neue table text, centered vertically.
Page 24 uses corrected 92/92/77/92/92 pt rows. A two-slide PPTX import pilot
rev2 confirmed the table font, sizes, row heights, and MIDDLE cell alignment;
the title maps to Arial on import, so the full WIP received a native
Source Sans Pro edit. See the [Round 25 log](../SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).
The latest full Google PDF from Round 25 is saved under
`out/.build/batch-01/round24-grading-cell-style/`; regenerate it from Google
Drive if the ignored `.build` directory is absent. The newly regenerated local
diagnostic PDF is `out/.build/batch-01/assembled/batch-01-expanded-candidate.pdf`.
Pruned
11-slide,
7-slide, 2-slide, 9-slide, 6-slide, and two 2-slide state subsets were imported
as native Google pilots and verified; see the [Round 18](../SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot),
[Round 19](../SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot),
[Round 20](../SLIDE_CONVERSION.md#round-20--batch-1-course-objectives-paragraph-build-pilot),
 [Round 21](../SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22](../SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Round 23](../SLIDE_CONVERSION.md#round-23--batch-1-introduction-page-12-ai-policy-build)
records. The
[`prune_pptx_slides.py`](../prune_pptx_slides.py) utility creates compact
editable pilot packages from selected slide ranges while retaining referenced
layouts, media, notes, and other package relationships.
The page 18 asset reconstruction is reproducible with
[`prepare_intro_page18_build.py`](../prepare_intro_page18_build.py); it uses
the TIFF stored in the Keynote package and restores the headline as editable
text before the two slide states are pruned.
The unmatched candidate contact
sheets are under `out/.build/batch-01/unmatched-review/`; the
[`render_unmatched_contact_sheets.py`](../render_unmatched_contact_sheets.py)
script regenerates them from the local diagnostic PDF and slide-audit CSV.
The raw effect-marker locator can be regenerated with
[`audit_keynote_build_markers.py`](../audit_keynote_build_markers.py); it is
only a locator and does not decode complete build order. The structural slide
order, skip flags, build archives, and playback-ordered build chunks can be
regenerated with
[`audit_keynote_build_sequences.py`](../audit_keynote_build_sequences.py),
using the page maps in ignored `.build/batch-01/` to check sequence alignment.
The provisional editable package can be assembled with
[`build_batch_candidate.py`](../build_batch_candidate.py), which adds the
required pale-yellow editable dividers with explicit text-box geometry,
selects mapped reference-page candidates, and records
notes and build-marker hints. It explicitly leaves animation expansion and
remaining visual repair pending. The current ignored local candidate is
`out/.build/batch-01/assembled/batch-01-static-candidate.pptx`; its output map
and a local PDF render are in the same `out/.build/batch-01/` workspace. It has
111 baseline pages before build expansion. The editable repair
for Introduction source page 2 is
[`repair_batch01_introduction.py`](../repair_batch01_introduction.py); it fixes
overlapping labels and the portrait collision and replaces a stale winter
phrase using the Fall 2026 syllabus. Its latest local render has readable body
text, aligned labels and values, and clear space around the portraits. A
separate one-slide Google Pilot confirms this local repair survives import and
renders cleanly. The same repair script now fixes Introduction source page 17:
the editable poll banner and title, question wrapping, visible bullets, and
line spacing. In the rebuilt candidate, source PDF page 17 is output page 18;
output page 18 was visually compared with the reference and matches closely.
A one-slide Google pilot confirmed the local question list/banner import and
editable text, then native fallback edits corrected the title sizing and the
custom border's dotted style. That pilot's final Google PDF is one page and
39,981 bytes; the integrated title fix was later verified in the full-batch
import and reviewed before acceptance. The pilot is
[in the shared Pilots folder](https://docs.google.com/presentation/d/1Gat0ZLl5w5iSrU4tDtZOgEEwQnvEIANW3pUV2vsqw48/edit).
The following repair details record local checks on the pre-expansion
111-page baseline; the active full-size Google WIP is the 142-slide deck
summarized above. The source-specific Fault/Error repair
is [`repair_batch01_fault_error.py`](../repair_batch01_fault_error.py). It
restores two pages of native table cells, repairs two editable video labels,
and uses diagram-only crops from the matching Fall PDF for three corrupted
connector diagrams. At that stage, the 111-page pre-expansion baseline was
rendered and these repairs matched the references locally. The Introduction page 2 local
repair and the Fault/Error page 68, 36 pt label repair have also passed Google
PDF checks. Page 68's local import preserves the photo and fits both labels on
one line; the Google-first PDF loses the photo. These paired trials support
local source repairs for these specific content and media defects. The full
native Google WIP is the live surface for confirmed visual-only fixes after
upload; make those fixes in the same presentation. Rebuild and reconcile the
local PPTX when content, media, build states, order, or structure changes, or
when a local repair is needed to preserve the intended result through import.
See the tested evidence in the
[conversion runbook](../SLIDE_CONVERSION.md#repair-route-decision-local-source-repairs-in-place-google-wip-edits).
The 111-page baseline candidate was rebuilt after this 36 pt update, and
its local output page 100 in the pre-Round27 candidate (now page 102) was
reviewed with the photo and both labels visible. Output page 18 (Introduction
page 17) and page 102 have both been checked in the rebuilt local PDF. These
were checks of the reproducible source candidate.
The same full-size WIP was uploaded to the shared Drive root as a 142-slide deck; Round 43 later integrated its 130 build states, bringing it to 272 slides. Round 58 accepted that same deck in place after the full review. The Introduction course schedule slide is user-owned; the user confirmed output 29 / `p26` is fine, so it remains unchanged and is not an open exception.

## Acceptance tracking

The [Batch 1 acceptance record](batch-01-acceptance.md) documents every passed gate and the user's disposition of output 29. Batch 2 is active; add a record for it after its acceptance gate passes.

Add one record per batch here as it is completed. Do not label a batch
complete based only on a successful import, matching page count, or a text
alignment score. Acceptance requires visual inspection of every exported
Google PDF page and documented resolution of every flagged mismatch.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
