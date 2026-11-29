# Batch 1 diagnostic: Week 1

**Updated:** 2026-11-29
**Status:** The Keynote show order and active-slide sequence are decoded.
Introduction has 92 ordered nodes, 62 marked skipped, and 30 active;
Fault/Error has 108 nodes, 29 skipped, and 79 active. Each active sequence
matches its Fall PDF page map and LibreOffice candidate in order. All 52 of
52 build-bearing slides are classified: 37 expand into 198 cumulative states,
and 15 no-expansion decisions retain one final static slide. The Round 39
local candidate has a 272-row source/build map. Its latest additions include
the Fault/Error page 24 image-region repair (output 130), exact Fall text and
layout repair on page 61 (output 202), and a repaired four-state page 69
(outputs 224–225). The page 77 By Row
sequence retains two synchronized editable tables and expands through nine
row states. Round 36 added the Introduction reveals on PDF pages 25 and 28–30;
Fault/Error reveals on pages 2, 19, 23, 27, 30, 33, 35, 64, 70–72, 75, 77,
and 79. The 15 no-expansion decisions include Introduction pages 5, 14, and 16
and Fault/Error pages 5, 14, 32, 42, 50, 59, and 76. Round 28
verified the five page 2–3 states and three page 27 states in an 8-slide native
Google pilot. Rounds 30–34 repaired
selected pages in the same full WIP, including output pages 42–50, 64, 70,
87–90, 123–125, 132, and 139. The final page 42 heading adjustment was
compared with exact Fall Introduction PDF page 16 in the Round 34 export. The
Google PDF review has not yet counted all remaining repairs, so no current
percentage or remaining-defect count is reported; the flagged pages are a
review queue. Round 43 integrated the 272-slide candidate into the same WIP.
Round 45 reordered it at native revision `iFundVtnBZdjXg`; a fresh readback
matches all 272 IDs in candidate order. Round 47 exported the current WIP to a
272-page Google PDF and compared every page against the mapped Fall sources.
Round 48 verified native Slides `insertComment` for visible slide-anchored
comments; the user confirmed the test comment appeared on slide 1. This did
not change slide content, repair status, or the latest visual-review PDF. See
the [Round 48 comment workflow](../SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).
The user reconfirmed on 2026-11-29 that “my test comment 3” is visible in the
Slides UI; no additional comment write was needed.
Round 49 established the pre-repair visual baseline. Round 50 applied and
verified the repairs on outputs 35, 97, and 130 in the same native WIP; output
131 remains correct. Round 51 repaired and reviewed outputs 64–72 in that
same WIP. The latest export and native readback are recorded in
[Round 51](#round-51-introduction-page-26-build-sequence-and-arrow-repair).
Round 52 found crop-mask gaps on outputs 210–211. Round 53 repaired outputs
210–216 in the same native WIP, now at revision `7O2Fd3sWfHQUYA`. Native
readback confirmed all seven image replacements, editable titles, and the
272-slide order. The fresh Google PDF has 272 pages, is 7,959,011 bytes, and
has SHA256 `82e17f3d9b483814bd691242279222263dae879b3def427eb199e0c5447d996c`.
Outputs 209–217 were rendered at 120 dpi. The seven states match decoded
Keynote progression with no mask gaps or clipped labels; output 216 matches
exact Fall Fault/Error PDF page 65. The helper's full-deck PNG render timed
out after 137 of 272 pages, but the saved PDF is intact and the affected
pages were rendered from it. Outputs 240–246, title fit across 166–192, the
full post-repair page sweep, and acceptance evidence remain open. Do not start
Batch 2.
Earlier fixes on outputs 2, 30, 58, and 59 and 276 blank-bullet removals
across 132 slides remain confirmed.
Round 40's native notes readback confirmed 339 runs at 9 pt on
all 142 slides. The 66 formerly empty note pages now each contain one
ordinary-space run. The Round 40 local package check confirmed 272 notes pages
at 9 pt, including 117 blank-note anchors; the builder and expander create
these automatically. Do not visually inspect notes.

## Round 51 Introduction page 26 build sequence and arrow repair

**Recorded:** 2026-11-29. The existing unaccepted 272-slide WIP remained in
the project root. A fresh native readback before writing returned 272 ordered
slides; the schedule object `p26` remained at output 29. The repair set was
applied in place, then native readback confirmed final revision
`YbHUrFZtRmlgDw` and unchanged slide order.

Outputs 64–72 are the nine cumulative static states for source
`01-408st-introduction.key`, Fall Introduction PDF page 26. In outputs 66–71,
twelve editable test-oracle labels were set to 36 pt, horizontally centered,
and vertically middle-aligned in 79 pt text boxes. Outputs 64–71 each had two
off-slide custom paths removed (16 total). The custom feedback-loop arrow was
imported at the wrong scale and crossed the “intent” bullet. On outputs 64–71,
only that arrow was replaced with an RGBA crop derived from the exact source
PDF; all surrounding text, labels, and diagram objects remain editable.
Output 72 retains its full final diagram crop and was not changed.

The first crop attempt was mistakenly saved as RGB after alpha assignments,
which produced an opaque black patch. A fresh export exposed it; the repair
was corrected to RGBA, with the crop excluding the nearby black-box edge, and
each replacement was read back. For future alpha masking, convert to RGBA
before assigning alpha values and inspect the resulting crop against the
source before replacing native images.

The fresh Google PDF at revision `YbHUrFZtRmlgDw` has 272 pages, is
7,960,165 bytes, and has SHA256
`38141d264aa98137f2591955bcdca7a6c8b4c3612850c763edfec117968200bb`. The
documented export helper rendered all 272 pages at 36 dpi. Outputs 64–72 were
also rendered at 120 dpi and reviewed against the exact Fall Introduction
PDF page 26. The source PDF shows the completed diagram only, not the eight
intermediate animation states; those states were reviewed for decoded Keynote
event order and cumulative progression. The output 72 final state matches
the source diagram. Detailed evidence and renders are under ignored
`out/.build/batch-01/round51d-google-export/`.

Outputs 64–72 are closed from the focused build-state repair queue. The next
items are outputs 210–216, outputs 240–246, and title fit across 166–192.
Finish those checks, then perform the final full-deck review, exception log,
native readback, and acceptance record. The complete defect count and fixed
slide percentage remain unknown; Batch 1 is not accepted. Preserve schedule
object `p26` at output 29 and do not start Batch 2 yet.

## Round 52 Fault/Error page 65 mask defects (historical; superseded by Round 53)

Fresh Drive metadata/readback on 2026-11-29 confirmed the same project-root
WIP at revision `YbHUrFZtRmlgDw`, still 272 slides in candidate order. The
Round 51 PDF was rendered at 120 dpi for outputs 210–216 and compared with
the exact Fall Fault/Error PDF page 65. No native write or new full export was
made in Round 52.

Outputs 210 and 211 have visible white gaps through overlapping diagram
outlines and clipped “Infects”/“Propagates” label fragments. Native readback
shows an editable title plus one full-width diagram image on each slide, so
the defect is localized to the source-PDF crop and its rectangular build-state
masks. The current mask method can remove underlying strokes when future
object bounds overlap earlier visible diagram objects, and decoded bounds may
not cover all rendered text. Outputs 212–216 look progressively more complete;
output 216 matches the final source diagram. The exact PDF contains no
intermediate states, so their content is assessed against the decoded Keynote
event order and cumulative progression.

Additional local diagnosis: rendering the unrepaired source PPTX slide 90 with
LibreOffice also produces severe connector/text overlap, so reusing that
imported shape stack is not a reliable visual repair route. Keep the repaired
source-PDF diagram crop and editable title. A local shape-aware mask preview
still had gaps and was not uploaded or treated as a repair. The mask bounds
include zero-size and rotated objects whose stored rectangles do not cover
their rendered extents; derive masks from the visible footprint and preserve
intersecting static strokes before replacing the two live images.

At the end of Round 52, the next work was to repair and recheck the seven
states. Round 53 completed that focused repair and review. Its detailed record
follows.

## Round 53 Fault/Error page 65 vector-layer repair

**Recorded:** 2026-11-29. The same unaccepted full-batch WIP remained in the
project root. A guarded native Slides write replaced only the diagram image
region on outputs 210–216, returning revision `7O2Fd3sWfHQUYA`. Native readback
confirmed the 272-slide order, the seven updated image objects, and editable
RIPR title text. The user-owned schedule object `p26` at output 29 remained
unchanged.

The tracked [`repair_batch01_fault_error_page65_states.py`](../repair_batch01_fault_error_page65_states.py)
reproduces the diagram states from the exact Fall PDF
`slides/f26-pdfs/02-408st-fault-error-failure.pdf`, SHA256
`8926277856f81e65f5d6793af3b6ee24b39f4f9ffa01528b84c3ceebf0ed4412`. It
validates 1024-by-768 point SVG geometry and all 127 top-level vector layers,
then filters only future layers according to decoded Keynote build groups.
The diagram crop starts 160 pt below the top; the title and remaining slide
objects stay native/editable. This avoids rectangular masks that erased
overlapping static strokes. The diagram region itself is image-backed as the
smallest reliable repair surface. The local script verifies output package
order and image readback, then sets the local map to native-review-pending.
After live Google readback and PDF review, Round 53 updated all seven map rows
and build dispositions with the focused results.

The native Slides readback and the fresh Google PDF confirm the full repair.
The PDF is saved at ignored
`out/.build/batch-01/round53-page65-google-export/presentation.pdf`: 272 pages,
7,959,011 bytes, SHA256
`82e17f3d9b483814bd691242279222263dae879b3def427eb199e0c5447d996c`. The
connected helper used one bounded `include_base64: true` fetch. Its local
whole-deck renderer timed out after 137 PNGs; `pdfinfo` confirmed all 272 PDF
pages were present. Outputs 209–217 were rendered directly from this saved PDF
at 120 dpi, without another Drive call. Review confirmed outputs 210–211 have
no crop gaps or label fragments, all states 210–216 follow the decoded
cumulative order, and output 216 matches exact Fall PDF page 65. The updated
[CSV source/build map](batch-01-round39-expanded-map.csv) and
[build decisions](batch-01-build-expansion.json) mark the focused native
review.

The helper timeout concerns local image rendering only. When it occurs,
inspect the saved PDF's page count and render needed/remaining page ranges
from it; do not repeat the Drive export unless the deck has changed. The
remaining Batch 1 queue is outputs 240–246, title fit across 166–192, the
complete post-repair page sweep, exception logging, and acceptance. Batch 1
is unaccepted; the fixed-slide percentage and final defect count remain
unknown.

## Round 50 native WIP repairs and post-repair Google export (historical)

**Recorded:** 2026-11-29. Before writing, Drive metadata confirmed the same
unaccepted 272-slide native WIP in the project root. The fresh native readback
was revision `qVgcaeWdTHOQnw`; the user-owned schedule object `p26` remained at
output 29. One revision-guarded five-request native Slides write returned
revision `HN0_zciX8nlxsw`. It repaired the three reversed arrows on output 35,
moved the nested editable figures on output 97, and replaced only the image on
output 130. The page 24 heading remains editable; output 131 was not changed.

The exact object changes were read back from the live WIP. Shapes
`p32_i240`, `p32_i241`, and `p32_i242` now have negative horizontal scale and
their adjusted translations preserve their original bounds. Nested text
`p67_i302` moved down 457,200 EMU while preserving its text and scale. Image
`p87_i394` was replaced with the source crop built by the tracked
`repair_batch01_fault_error.py`; `p87_i393` remains the editable heading. The
first two attempted writes were rejected without changing the deck. A fresh
read confirmed the original revision before the successful retry. For native
`replaceImage`, use `imageObjectId`, `url`, and `imageReplaceMethod`, and pass
the same single local image file in the connector's `image_uris` sidecar. See
the official [Google Slides request schema](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request).

The single fresh Google PDF export contains 272 pages, is 7,896,566 bytes,
and has SHA256
`c1bc2219ade2e5503921308ccd168f17f3c7a2a4702baa703aa525b16207357f`. The
documented helper saved the PDF, then its local 30-second render wait expired;
the remaining pages were rendered from that same PDF, producing all 272 page
images without a second Drive export. Artifacts are in ignored
`out/.build/batch-01/round50-google-export/`.

Outputs 35, 97, 130, and 131 were inspected at high resolution against exact
Fall PDF pages 14, 4, 24, and 25. All three repair targets now match the
source; page 131's two-frame sequence remains correct. Neighbor outputs
34–36, 96–98, and 129–132 were reviewed for continuity. Exact Fall-page
comparisons also confirmed outputs 34, 96, 98, 129, and 132 against pages 13,
3, 5, 23, and 26 respectively. Output 36 is state 1/9; its ordered reveal
family was previously checked in the Round 18 native pilot. The expanded map's
review entries were updated for outputs 34–36, 96–98, and 129–132.

At the Round 50 checkpoint, the detailed queue included outputs 64–72,
210–216, and 240–246, plus title fit across 166–192. Round 51 closed outputs
64–72; the remaining queue is outputs 210–216, 240–246, and title fit across
166–192. The full Batch 1 defect count and fixed-slide percentage remain
unreported until that queue and the final exception review are complete. Keep
the user-owned schedule object `p26` at output 29 unchanged. Do not start
Batch 2 before Batch 1 passes every gate.

## Round 49 full WIP scan (historical pre-repair baseline)

**Round 49 native readback:** 272 slides at revision `qVgcaeWdTHOQnw`; the
schedule object `p26` is output 29, `p32` is output 35, `p67` is output 97,
and `p87` is output 130. Do not edit the schedule. The Round 49 Google PDF is
272 pages, 7,882,102 bytes, SHA256
`c6ce4c168b8b129318f186120fadff01a2ae8e22352480df03acc17e98701051`. All 272
pages were compared on 34 mapped source/output contact sheets against the
Fall Introduction and Fault/Error PDFs. High-resolution comparisons were
made for outputs 35, 97, 130, and 131; renders and pairs are in ignored
`out/.build/batch-01/round49-google-export/`.

The earlier repairs on outputs 2, 30, 58, and 59 render as intended. Native
readback confirms 276 whitespace-only bullet paragraphs are no longer
bulleted across 132 slides. High-resolution review confirms these remaining
defects:

- Output 35, Introduction PDF page 14 (`p32`): arrows `p32_i240`,
  `p32_i241`, and `p32_i242` point opposite to the exact source. Reverse each
  horizontally without changing its bounding box; preserve the photos and
  editable title/credits.
- Output 97, Fault/Error PDF page 4 (`p67`): the two editable human figures in
  nested text object `p67_i302` are clipped at the top of the thought bubble.
  Move that child text object down into the bubble while leaving the photo,
  bubble, and other shapes in place.
- Output 130, Fault/Error PDF page 24 (`p87`): image object `p87_i394` shows
  three stacked frames; the exact Fall page shows one frame. The tracked
  `repair_batch01_fault_error.py` already makes this exact image-region crop.
  Replace only the native image and retain editable title `p87_i393`.
- Output 131, Fault/Error PDF page 25, matches the exact source at high
  resolution and needs no repair.

At the Round 49 checkpoint, continue build-state diagnosis on outputs 64–72,
210–216, and 240–246, plus title fit across outputs 166–192. Round 51 later
closed outputs 64–72; the current detailed review queue is outputs 210–216
(Fault/Error PDF page 65), 240–246 (Fault/Error PDF page 73), and title fit
across outputs 166–192. Keep meaningful state order and preserve editable
objects. A repaired-slide percentage and final defect count remain unreported
until the queue is resolved and every output page passes review.

After the consolidated native repair, read back the changed objects, export
one fresh Google PDF, inspect repaired pages and neighboring states against
the exact PDFs, and record the repair route and exceptions. Keep the same
full WIP in the project root. Batch 1 remains unaccepted.

## Round 47 visual scan (historical first pass)

The current Google export is 272 pages, 7,810,323 bytes, SHA256
`194c88d6041aa3c52823ffadd16cb3e25f80809a71ea4ad8d784237bd27f3ecf`. It was
rendered at 72 dpi and compared on 34 contact sheets against the matching Fall
Introduction and Fault/Error PDFs through the Round 39 source/build map. This
is a full-deck first-pass scan; high-resolution follow-up and repairs remain
open. Most pages look acceptable at contact-sheet scale; the repair queue is
concentrated in a smaller set of titles, image/content anomalies, recurring
empty bullets, and three build-diagram sequences. This is not a fixed-slide
percentage.

The scan confirmed a brown overlay behind two lines of cover text at output 2;
the source places all three lines directly over its cover image. Output 30's
title wraps although the source keeps it on one line. Output 58 is blank while
Introduction PDF page 23 contains a webpage screenshot. Output 59 includes
“Why test?” and extra “That’s how” text, although Introduction PDF page 24 has
only the heading; verify the source build chronology before changing that
slide. Empty bullet markers recur across many build states. Build diagrams
show missing, displaced, or oversized lines/components at outputs 64–72
(Introduction page 26), 210–216 (Fault/Error page 65), and 240–246
(Fault/Error page 73). Modeling Computations titles wrap across outputs
166–192. Output 35's arrow direction needs a high-resolution comparison and
is not yet a confirmed defect. Output 29 is user-owned schedule object `p26`;
preserve it unchanged.

The export/render helper reported that its local render wait exceeded the
30-second limit after the PDF and all 272 PNGs had been produced. The PDF and
renders are saved under ignored `out/.build/batch-01/round47-google-export/`;
do not repeat the Google export for this unchanged revision merely to recover
from the helper's render-wait message. The export hash identifies the current
QA baseline. Do not infer a repaired-slide percentage from source/map
realignments or contact-sheet review; count visual repairs only after a defect
is verified and fixed.

Round 41 reconciled the full WIP against the complete candidate using
recursive grouped-object text, native element IDs, and a global ordered
alignment. It confirmed that every original source page was represented
before integration; the 130 gap rows were build states, not missing source
pages. Round 43 has since integrated those states. Round 45 completed final
ordering; visual review remains open. Mapping here means matching each native
slide to its source/build row. It repairs provenance, not slide appearance, so
it is not counted as visual repair.

Round 42 classified the operation data for every gap row. The 130 rows use
editable paragraph trimming, shape or drawing-object deletion, progressive
picture masks, and visible table-row prefixes; some states combine operations.
Small native pilots confirmed `deleteTableRow`, `replaceImage`, and
`createImage` with local image sidecars, in addition to duplicate/child-ID
mapping, group deletion, editable `deleteText`, and slide positioning. Round
43 applied all 130 duplicates and 617 phase-one edits to the same full WIP.
Native readback confirms all 272 expected slide IDs exactly once at revision
`9XZgOPRlL04Qkg`, including the locally repaired page 26 diagram on state 9/9.
The user-owned schedule slide, object `p26`, was not targeted.

The tracked [planner](../prepare_batch01_wip_state_plan.py) emits a separate
272-request order set with each final slide ID exactly once: 129 moves followed
by 143 same-position no-ops. Round 44 sent a same-position request for Pilot
slide `p1` at index 0; the API accepted it. Readback at revision
`mwVhbcO6V10VyA` confirmed the exact same 11 slide IDs in their original
order. The no-op behavior is now verified for this position. A fresh 272-ID
WIP readback at revision `9XZgOPRlL04Qkg` matches the candidate ID set. The
[live-order planner](../plan_batch01_wip_reorder.py) simulated 129 moves and
143 no-ops; input SHA256 is
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`. Round 45
applied 129 moves and 143 same-position no-ops to the full WIP. Native
readback at `iFundVtnBZdjXg` matches all 272 planned IDs in candidate order;
schedule object `p26` is at output 29 and its content was not changed. At
Round 47, the Google PDF had 272 pages, was 7,810,323 bytes, and had SHA256
`194c88d6041aa3c52823ffadd16cb3e25f80809a71ea4ad8d784237bd27f3ecf`; Round
49 superseded that historical export with the newer full-deck review above.
Round 46's full native metadata readback verified all 689 speaker-note runs at
9 pt across 272 slides, including 411 blank-note anchors. The per-slide results
are in [the audit CSV](batch-01-round45-native-note-audit.csv). Post-repair
export, inspection of changed pages and adjacent states, and acceptance remain
open. Batch 1 is not accepted.

At the Round 45 checkpoint, the same native WIP was in the shared Drive root as
[CS408 Batch 1 - WIP - needs fixes](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit);
its revision was `iFundVtnBZdjXg`, its slide count was 272, and its order
matched the candidate. Round 49 is a historical pre-repair baseline; Round 50
was superseded by Round 51. Round 51 is the latest post-repair visual review,
not acceptance evidence because the repair queue remains open.

The separate [Round 28 build-state pilot](https://docs.google.com/presentation/d/1yVQs-RXPXoLUeMr8nnDLEsn-9jj6tHp7IW-tjVj_GuQ/edit)
contains eight small test slides, not a second full-batch deck. Its native
readback confirmed p1–p8 in order with editable text. The Google PDF has eight
pages, is 591,184 bytes, and has SHA256
`9f79d475cfb53ef87443b4b5430140b16abf876997f969bb1ea90f30fdafe397`; every
page was inspected against the exact Fall Introduction references. The
[tracked source/build map](batch-01-round28-google-pilot-map.csv) maps each
pilot page to its local candidate slide, source page, state, and chunk.

The current local slide content is in the ignored Round 39 candidate. Round 40
copied it to `out/.build/batch-01/round40-notes-9pt/expander-check.pptx` and
added notes metadata without changing slide content or order. It has 272
consecutive map rows, 272 ordered slide references resolving to existing
parts, valid ZIP integrity, and one notes page for every slide. The source
PPTX is 41,741,711 bytes, SHA256
`3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`; its
diagnostic PDF is 5,228,469 bytes, SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. Linux
font substitutions make that PDF diagnostic only. The source/build map places
the Fault/Error divider at page 77; the current Google WIP retains its divider
at page 63 until structural changes are integrated. The candidate has 198
states across 37 expanded
source slides and 15 single-state no-expansion dispositions. Local visual
review, full WIP integration, and Google acceptance remain open. The user set
the Google Drive plugin to “Allow
all tools”; no approval is pending, and project work stays within the CS 408
folder.

The durable 272-row candidate map is
[batch-01-round39-expanded-map.csv](batch-01-round39-expanded-map.csv). It is a
provisional output map until structural integration, native Google readback,
and full Google PDF review are complete.

### Round 41 structural correspondence (supersedes the provisional Round 39 map)

At Round 41, before Round 43 integration, the 142-slide native WIP was an in-order subsequence of the 272-row candidate.
The tracked
[batch-01-wip-round39-correspondence.csv](batch-01-wip-round39-correspondence.csv)
maps every WIP slide to one candidate output row. It uses full native
`get_presentation` page-element readback, recursively includes text nested in
groups, and records native element IDs. The compact text endpoint alone can
omit grouped child text, so it is insufficient for exact state matching. The
[reconciler](../reconcile_batch01_wip_candidate.py) aligns the complete WIP
sequence against candidate rows, primarily by text and supplemented by
native object-ID overlap. It corrected 28 mappings relative to the initial
Round 39 correspondence, then exact-source visual review supplied two
overrides, for 30 corrected mappings total. WIP slide 90 is the final 4/4
state of Fault/Error PDF page 27, and WIP slide 137 is the final static slide
for page 74. WIP slide 58 is state 8/9 for Introduction page 26; WIP slides
128 and 136 are the final 7/7 states for Fault/Error pages 65 and 73. Their
image masks retain the same native IDs and text, so this visual evidence was
required. The companion
[batch-01-round39-wip-expansion-gaps.csv](batch-01-round39-wip-expansion-gaps.csv)
records the remaining 130 candidate rows and their before/after WIP anchors,
grouped at 31 insertion points. Every gap row is `source_build_state`; there
are no missing source-page slides. The two maps together cover all 272
candidate rows. Before Round 43, one expanded source group was partial:
Introduction page 26 lacked states 1–7 and 9/9. Fault/Error pages 65 and 73
already had their final 7/7 states in the WIP; states 1–6 on each were added
in Round 43. At the end of Round 41, the maps defined structural correspondence
and insertion order. Round 43 has since inserted all 130 build-state rows into
the same Google deck. This paragraph records the pre-integration map; it is not
a current outstanding task. Final order, full native review, and visual
acceptance checks remain open.

Round 41's 11-slide [Slides API pilot](https://docs.google.com/presentation/d/1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0/edit)
confirmed that a cloned slide's grouped object can be removed and that
`deleteText` can trim an editable text box to the requested paragraph while
preserving its surviving text. Pilot revision was
`OrbahhG7xWvjMw`; verify the current revision before using it again. These are
operation checks, not full-batch integration. This was Round 41's next step;
Round 43 has completed that structural integration. Round 44 verified a
same-position request in the small Pilot without changing its order. Next,
simulate and apply the separate 272-slide final reorder to the same WIP. Keep the source-deck
boundaries and user-owned schedule unchanged. After structural readback,
export a fresh Google PDF and review all pages.
The two deck-divider slides initially imported blank because the builder
omitted explicit DrawingML rectangle geometry on their text boxes. A two-slide
pilot confirmed that `a:prstGeom` preserves their editable labels. The current
WIP now uses solid pale-yellow `#FFF2CC` dividers with 24 pt bold Arial
filenames and 28 pt regular Arial topics.
Round 25 corrected the grading tables on output pages 24–25: native Google
readback confirms 80 pt Source Sans Pro titles, 66 pt Bebas Neue cells, and
middle alignment; the latest 142-page PDF matches the Fall references on both
pages. The two-slide import pilot rev2 confirms those table styles survive a
fresh PPTX import. Its title family maps to Arial, so the full WIP uses a
native Source Sans Pro repair. The current local candidate and exact evidence
are recorded in the [conversion runbook](../SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).
Keep the local PPTX and maps as the reproducible source; use the full native
Google deck as the working surface for iterative visual fixes. Apply confirmed
repairs in that deck, rebuilding locally only when a content or structural
change requires it. See the [route decision](../SLIDE_CONVERSION.md#repair-route-decision-local-source-repairs-in-place-google-wip-edits),
[Round 17 repair pilot](../SLIDE_CONVERSION.md#round-17--introduction-page-17-repair-pilot),
[Round 21 build pilot](../SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22 build pilot](../SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Round 23 build pilot](../SLIDE_CONVERSION.md#round-23--batch-1-introduction-page-12-ai-policy-build).

**User-owned exception:** Do not edit or repair the Introduction course
schedule slide. The user will correct that slide directly; it is outside the
agent's repair scope and is not a reason to delay the other Batch 1 work.

## Scope and source of truth

Batch 1 follows the current Fall syllabus and keeps both Week 1 topics whole:

1. `01-408st-introduction.key` — Introduction and administrivia.
2. `02-408st-fault-error-failure.key` — Faults, Errors, and Failures.

The matching current Fall references are
[`01-408st-introduction.pdf`](../../../slides/f26-pdfs/01-408st-introduction.pdf)
(30 pages) and
[`02-408st-fault-error-failure.pdf`](../../../slides/f26-pdfs/02-408st-fault-error-failure.pdf)
(79 pages). The source packages' unskipped Keynote nodes match those PDF pages
in order; visual checks remain required to confirm page-level fidelity.
Preserve the newest Fall content and use the source package to resolve content
absent from an older PDF.

## Conversion and alignment evidence

On Linux, LibreOffice converted the two selected `.key` packages to PPTX.
The candidates are ignored work files:

- `out/.build/batch-01/source-pptx/01-408st-introduction.pptx`
- `out/.build/batch-01/source-pptx/02-408st-fault-error-failure.pptx`

The generated PPTX files contain 92 and 108 slides, while the corresponding
current Fall PDFs contain 30 and 79 pages. A structural decoder now reads the
Keynote show tree and `isSkipped` values directly. The 62 skipped Introduction
nodes and 29 skipped Fault/Error nodes account for the count difference; the
remaining 30 and 79 nodes match every PDF page-map candidate in order. This
settles which slide records are in the active show. Animation states still
need a separate review because one active slide can have many build chunks.

[`audit_batch_source_alignment.py`](../audit_batch_source_alignment.py)
produced an ordered text-based page alignment. It proposes 30 Introduction
and 79 Fault/Error candidate slide matches. The four CSVs linked from the
[batch workspace index](README.md) preserve both the page proposals and the
audit of unmatched candidate slides. Alignment scores are triage evidence;
they do not prove visual correctness or source visibility.

Current visual work files, including local PDF renders and side-by-side
contact sheets, are under ignored `out/.build/batch-01/`. They are diagnostic
and must be regenerated if absent. The Fault/Error sheets covering reference
pages 33–79 and contact sheets of every unmatched candidate have now been
generated and inspected. The source-order/skip audit resolves active versus
skipped records; unmatched visual candidates still need comparison with the
current source to decide whether any unique instructional content is retained.

## Decoded Keynote order and build metadata

[`audit_keynote_build_sequences.py`](../audit_keynote_build_sequences.py)
reads the ordered slide tree, each slide node's skip flag, the slide's build
archives, and its build chunks. It uses the system Snappy library through
Python `ctypes`; it does not install a Python package or edit a source file.
The two source packages record Keynote 14.4 and 15.3.1 in their build history.
The audit's relevant type and field numbers match the reverse-engineered
[Keynote archive map and build-order notes](https://docs.rs/iwork/latest/src/iwork/keynote.rs.html).

| Source deck | Ordered Keynote nodes | Skipped | Active | Fall PDF pages | Page-map sequence | Active slides with builds | Active build archives / chunks |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Introduction | 92 | 62 | 30 | 30 | 30/30 match candidate order | 17 | 74 / 113 |
| Fault/Error/Failure | 108 | 29 | 79 | 79 | 79/79 match candidate order | 35 | 92 / 185 |

The full ordered records are in the [Introduction build-sequence audit](batch-01-introduction-build-sequences.csv)
and [Fault/Error build-sequence audit](batch-01-fault-error-build-sequences.csv).
The page-map check assigns each unskipped source slide to the same-numbered
LibreOffice candidate slide, and the source-order audit confirms every mapped
PDF page. This explains the prior 92/108 versus 30/79 count difference.

**Do not use cached node counters as the build map.** In these packages,
`hasBuilds` remains false even on slides with decoded builds, and cached
`buildEventCount` often differs from the number of chunks. The ordered
`SlideArchive.buildChunks` references are the sequence signal. The audit
records each chunk's build, delivery/effect, order, automatic flag, and source
slide; it does not render the intermediate states or prove that every chunk
changes meaningful instructional content. Review those states and retain
separate slides only for meaningful visible changes.

## Confirmed findings so far

### Introduction

- Candidate slide 1 is marked skipped in the Keynote show tree. The current
  Fall PDF page 1 maps to active candidate slide 2.
- The current 30-page PDF maps in order to all 30 unskipped slides. The other
  62 candidate records are marked skipped; do not carry them over merely
  because LibreOffice rendered them.
- The provisional map flags low-text or image-heavy reference pages 7–9,
  13, 20, and 23 for direct visual/source-package review.
- Initial comparison found empty grading tables where the Fall PDF has values,
  a stale `Two-Step Submission` overlay, a clipped objectives callout, and a
  distorted diagram. Rebuild these as native text, tables, and shapes where
  practical. The course schedule slide is user-owned: leave it unchanged and
  do not count its schedule content as an agent repair or acceptance blocker.
- The current Introduction source page 2 still says `Now - Depths of Winter`
  in both the Keynote-derived slide and the reference PDF. The current syllabus
  identifies Fall 2026; the batch repair replaces that stale seasonal phrase
  with `Fall 2026` and fixes the overlapping WHO/WHERE/WHEN labels, portrait
  collision, and body-text width while keeping the text and photos editable.
  This is an intentional content correction based on the syllabus, not a claim
  that the source PDF already has the repaired wording.
- The editable repair has now been applied to source page 2 and included in a
  provisional batch assembly. Its local LibreOffice page 3 render was checked:
  instructor and TA text fits in the center column, WHERE/WHEN labels and
  values occupy separate aligned rows, and the portraits remain visible. The
  imported 34 pt body text was reduced to 28 pt to fit. A separate one-slide
  Google Pilot confirms the local repair survived import and the Google PDF
  renders all these rows cleanly. The final two-pass native Google repair is
  also readable but renders Fall 2026 in black instead of the local repair's
  orange; see the
  [route decision record](../SLIDE_CONVERSION.md#repair-route-decision-local-source-repairs-in-place-google-wip-edits).
- Source page 17 is now repaired locally with editable text and shapes. The
  blue response banner's text was below the canvas and horizontal; the repair
  positions and rotates it over the existing native blue freeform, uses an
  explicit two-line break, and corrects its dotted outline for the local PDF.
  The question list now uses a visible native bullet, a font size that matches
  the reference wrapping, and measured 112% line spacing. Arial at 91% of the
  imported mixed title sizes closely matches the reference width while keeping
  its separate blue, bold, and regular text runs. The full local candidate's
  output page 18 visually matches reference PDF page 17. The Google pilot was
  first imported before the local title adjustment; native text-size and
  `DOT` outline updates then corrected that pilot. It has one editable slide
  and a one-page 39,981-byte Google PDF. The pilot is
  [in the shared Pilots folder](https://docs.google.com/presentation/d/1Gat0ZLl5w5iSrU4tDtZOgEEwQnvEIANW3pUV2vsqw48/edit).
  This proves the native fallback for the tested title and outline, not that
  the final local title change has survived a full-batch import; verify it in
  the integrated Batch 1 Google PDF.
- One current Fall screenshot/image page is absent or materially different
  in the `.key` conversion. Check the exact source revision and embedded media
  before deciding whether a small image crop is required.

### Faults, Errors, and Failures

- Candidate slide 1 and slides 3–19 are marked skipped in the Keynote show
  tree. Current PDF page 1 aligns to active candidate slide 2; the current PDF
  page sequence then resumes at candidate slide 20.
- The 79 current PDF pages map in order to the 79 unskipped slides. The other
  29 candidate records are skipped slides; active-slide build chunks are
  recorded separately in the sequence audit.
- Pages 33–43 (modeling computations and number-state examples) mostly retain
  their content. Check code/table legibility at full size and preserve any
  meaningful state sequence.
- Reference page 68 (candidate slide 94) has a correct underlying photo, but
  the editable `Testing`/`Debugging` labels wrapped and lost the source
  lettering. A 40 pt local repair still wrapped the final G in `DEBUGGING`.
  Reducing that label to 36 pt produced a Google-exported page with the photo
  visible and both underlined, rotated labels on one line. The corresponding
  Google-first PDF instead has a black field where the photo belongs. Keep the
  36 pt local rule and verify it again in the integrated batch.
- Reference page 65 (candidate slide 90) and pages 73–74 (candidate slides
  101–102) have connector geometry extending far beyond the 1024 pt slide
  canvas, causing arrows to cross diagram text. The local repair replaces only
  each diagram region with a 150 dpi crop from its matching Fall PDF page; the
  titles remain editable. This is a last-resort, diagram-only image fallback
  because the converted connector paths are corrupted. Latest local renders
  visually match the references; verify these crops in Google.
- Reference page 76 (candidate slide 104) and page 77 (candidate slide 105)
  were separate teaching states: the first shows the three input columns and
  asks which combinations are possible; the next adds the `Possible?` answer
  column. Their blank 9-row tables have been restored as native editable table
  cells with the reference Yes/No values and colors. The local renders match
  the PDF; keep both pages and verify Google's table import.
- Reference page 75 (candidate slide 103) is the text-only Bugs-versus-Faults
  definitions page; it has no diagram arrows. Review its typography at full
  size alongside the remaining code/example pages before acceptance.
- Several code/example pages near the end need full-size inspection for text
  collisions and clipping. Adjust text boxes or font sizes before considering
  image fallback.

## Visual triage of unmatched candidates

The reusable
[`render_unmatched_contact_sheets.py`](../render_unmatched_contact_sheets.py)
script generated contact sheets for all 62 unmatched Introduction candidates
and all 29 unmatched Fault/Error candidates. They are in ignored
`out/.build/batch-01/unmatched-review/` and can be regenerated from the local
PDFs and candidate-audit CSVs.

- **Introduction:** candidate 1 is the Fall 2025 title and is obsolete.
  Candidates 18–19 add objective/interactivity content around the selected
  `Who` pages; their relation to current builds is unresolved. Candidates
  34–70 are a mixture of polls, `When to test?`, reliability images,
  duplicate teaching content, and images/text that resemble current reference
  pages. The focused review below shows why they cannot be bulk classified as
  either current builds or stale records. Candidates 71–90 include a prior
  recap and old admin, staffing, policy, and schedule pages. Candidates 91–92 are image-only
  records. Do not bulk-delete these ranges until each potentially current
  build/image state is reconciled with the Keynote slide order and PDF.
- **Fault/Error:** candidates 1 and 3–19 are clearly a Fall 2025 title and
  outdated admin/review material. Candidate 40 (`Defect, incorrect`) and
  candidates 45, 84–86 are alternate/duplicate teaching pages; compare with
  the selected current Fall pages before exclusion. Candidates 92 (`Exercise
  (cont.)`) and 98 (`Finding Faults`) have substantial content overlap with
  current PDF pages 63–64, so they need source/build review rather than
  automatic exclusion. Candidate 87 overlaps the selected crash/failure
  discussion. Candidate 99 is an alternate RIRP diagram. Candidate 108 is an
  unselected summary after the current PDF recap. The selected Fall PDF remains
  the content baseline; preserve only verified current content/build states.

The full numbered inventory and text scores are in the linked candidate-audit
CSVs. An image-only candidate can have a zero text score, and a high text
score can describe an obsolete duplicate; both require visual/source evidence.
The earlier raw-byte `.key` IWA locator found explicit effect markers, including
`apple:bc-appear`, `apple:appear`, `apple:dissolve`, and `apple:dropbuild`; the
Introduction package also contains an `apple:magic-move-implied-motion-path`
marker. In contrast, both generated PPTX files contain zero `<p:timing>` slide
records. LibreOffice therefore does not preserve those Keynote effects in the
current candidates. The [Introduction audit](batch-01-introduction-build-marker-audit.csv)
and [Fault/Error audit](batch-01-fault-error-build-marker-audit.csv) found 32
and 37 slide records with effect markers, respectively. These counts include
transition effects and do **not** equal the number of additional static
slides required. The structural audit now resolves Keynote slide and chunk
order; the raw-marker audits remain useful locators only. Inspect affected
source slides and reconstruct meaningful animation states as separate static
slides in build order. Do not claim the effects were preserved just because
their slide text was converted.

The locator currently links effect-marked records to these reference pages:

- Introduction: 2–6, 12, 14–17, and 25–30.
- Fault/Error: 2, 7, 12, 14, 19–21, 23, 26–27, 30, 32–33, 35, 37, 42, 60,
  64–65, 69–73, 75–77, and 79.

These are **review targets, not an expansion count or a final animation map**.
Some markers describe slide transitions; multiple records can point to the
same page; low lexical scores and image-heavy slides make some matches weak.
Use the new sequence CSVs for active source order and review each chunk's
visible effect before creating cumulative static states.

### Focused Introduction review: reference pages 16–23

The current 30-page Fall PDF maps monotonically to unskipped candidates
2–17 and 20–33. The review below compares skipped candidate records 18–19 and
42–53 with nearby PDF pages. Their skip status is now established by the
Keynote show tree; these whole-slide records are not active build states. Any
additional states must come from the build chunks attached to an active slide.

| Fall PDF page | Provisional candidate | Unmatched records visually checked | Observation and disposition |
| ---: | ---: | --- | --- |
| 16 | 17 | 18 | Candidate 18 combines older learning objectives with the previous class-prompt banner. It is marked skipped in the Keynote show tree and is not a current-page build state. |
| 17 | 20 | 19 | Candidate 19 shows an incomplete poll list under the previous prompt banner and is marked skipped. Candidate 20 is active and matches the reference. Its clipped banner, font substitution, question wrapping, and empty bullet glyphs are repaired locally; output page 18 now matches reference page 17. The Google pilot exposed a wide title and coarse custom border, both corrected with native fallback edits. Verify the integrated local title repair in the final batch import. |
| 18 | 21 | 42–43 | Candidate 42 shows the rocket image with a short claim; candidate 43 shows a separate quote-only state. Both whole-slide records are skipped in the Keynote show tree. Active candidate 21 contains the full image and article excerpt. |
| 19 | 22 | 44 | Candidate 44 repeats the “What if I don’t care about rockets?” question. It is visually redundant with the selected PDF page; do not add it without evidence of a distinct intended teaching state. |
| 20 | 23 | 45 | Candidate 45 is the same satellite image as the image-only PDF page and selected candidate 23; it is a skipped whole-slide record, not an active build state. |
| 21 | 24 | 46–48 | These show an annotated blackout map, a text-led blackout summary, and two satellite maps. Candidate 24 matches the current PDF page. The other whole-slide records are marked skipped. |
| 22 | 25 | 49 | Candidate 49 repeats the “What if I don’t care about the power grid?” question and is visually redundant with the selected page. |
| 23 | 26 | 50–53 | Candidate 50 is blank; 51 is a server-room photo; 52 is a casualty statement; 53 says “Therac-35.” They are marked skipped; the active candidate 26 is the AWS outage article screenshot in the current PDF. |

The active Keynote order confirms the current 30-page reference sequence.
Skipped records are outside the show; active-slide build chunks are the path
for any additional static states. Keep the Introduction image discrepancy
and any page-level differences open for visual/source review. Do not use the
raw 92-slide LibreOffice count as the final output count. Meaningful build
expansion raises the 111-page baseline. Six build expansions and one
no-expansion decision are now classified:

- Introduction PDF page 4 has 11 chunks and 11 cumulative states at output
  pages 5–15. Every local and Google state was reviewed; the final state
  matches reference page 4. The 27.5 pt Arial text and native bullets preserve
  editable emphasis while fixing missing bullets and line fit.
- Introduction PDF page 6, Course Grading, has 7 ordered chunks and 7
  cumulative states at output pages 17–23. Every local and Google state was
  reviewed; the final state matches reference page 6. The repair sets the
  heading/body box sizes and visible native bullets; the long `~24` line stays
  on one line after Google import. Bold/color emphasis and the source's bullet
  hierarchy remain editable.
- Introduction PDF page 12 has two ordered `All at Once` builds: first the
  subtitle “Only when explicitly permitted,” then the AI-policy list. Its two
  cumulative states occupy output pages 29–30. The local repair sets explicit
  Arial sizes and native bullet indentation; both native Google pages retained
  the line breaks and editable text without further correction.
- Introduction PDF page 15, Course Objectives, has 9 ordered chunks and 9
  cumulative states at output pages 33–41. Every local and Google state was
  reviewed; the final state matches reference page 15. Explicit Arial fonts,
  native bullets, and paragraph spacing preserve hierarchy, emphasis, and line
  fit through the Google import.
- Introduction PDF page 16 has one `All at Once` pop chunk. It remains one
  static slide, with no additional output state.
- Introduction PDF page 17, the mixed response-banner and question build, has
  six ordered states at output pages 43–48: banner first, then five cumulative
  question reveals. All local and Google states were reviewed. A native Google
  `DOT` outline update fixes the coarse dashed border that appeared after
  import; text, title, and banner stay as native elements.
- Introduction PDF page 18 has two ordered `All at Once` builds: first the
  scanned article excerpt from `Data/pasted-image-4629.tiff`, then the
  separate editable headline. The page 18 reconstruction script restores the
  Keynote image and editable text rather than flattening both into a PDF crop.
  Both local states and both Google PDF pages passed review. Google required
  a 31 pt headline and a 75,000 EMU upward position adjustment; it remains
  editable and one line, with a small residual glyph-height difference.

The 11-slide page 4, 7-slide page 6, 2-slide page 12, 9-slide page 15,
6-slide page 17, and 2-slide page 18 subsets passed native Google readback and
page-by-page PDF review. The corresponding 142-slide full WIP is already
uploaded in the shared Drive root and remains the active Google repair surface.
The [build-expansion manifest](batch-01-build-expansion.json) records
all six expansions, the page 16 no-expansion decision, and their chunk IDs; the
[`expand_batch_build_states.py`](../expand_batch_build_states.py) creates the
cumulative states, and [`prune_pptx_slides.py`](../prune_pptx_slides.py)
creates compact package-preserving pilot subsets. See the [Round 18](../SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot),
[Round 19](../SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot),
 [Round 20](../SLIDE_CONVERSION.md#round-20--batch-1-course-objectives-paragraph-build-pilot),
[Round 21](../SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22](../SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Round 23](../SLIDE_CONVERSION.md#round-23--batch-1-introduction-page-12-ai-policy-build)
records for the native Google links and PDF renders.

## Next actions for this batch

1. Before each native write, re-read current WIP metadata and revision; keep
   the same native deck and use fresh slide and page-element IDs.
2. Round 50 repairs on outputs 35, 97, and 130, Round 51 repairs on outputs
   64–72, and Round 53 repairs on outputs 210–216 are read back and focused-
   reviewed. Preserve them in place.
   Do not edit schedule object `p26` at output 29.
3. Continue detailed build/title follow-up for outputs 240–246 and 166–192.
   The current 272-page Google PDF is already saved locally; resume the full
   page sweep from that PDF and do not re-export unless the WIP changes.
   Collect defects before another repair set, then read back changed objects,
   export one fresh Google PDF, and inspect repaired pages and adjacent states.
4. Keep notes verification metadata-only. Finish the source/build map,
   exception log, PDF evidence, and acceptance record. Do not start Batch 2
   until every check passes.

## Open questions and acceptance blockers

- Round 50 verified outputs 35, 97, and 130; Round 51 verified outputs 64–72
  against the exact Fall Introduction PDF page 26; Round 53 verified outputs
  210–216 against the exact Fall Fault/Error PDF page 65 and decoded build
  sequence. Detailed review of outputs 240–246 and title fit across 166–192
  remains open, as do the final full-deck sweep, exception log, and acceptance
  review. A repaired-slide
  percentage and final defect count are not yet established.
- The user-owned schedule slide is object `p26`, now output 29. Do not edit its
  content; record the user-owned exception as such in the acceptance report.
- The 28 algorithmic and two image-mask source/map alignments are provenance
  corrections, not visual repairs.
- Output 58's screenshot, output 59's extra text, and blank bullet markers
  were repaired and verified in Round 49; outputs 35, 97, and 130 were
  repaired and verified in Round 50; outputs 64–72 were repaired and
  reviewed in Round 51. Keep all repairs in place.
- Missing exact-reference PDFs must be recorded when they affect the active
  batch. `MANUALLYCONVERT.md` remains empty; Round 49 revealed no missing
  source-page slide requiring a manual export.
