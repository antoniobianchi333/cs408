# CS 408 slide conversion plan

**Updated:** 2026-11-30 15:53 EST (`America/Indiana/Indianapolis`)

## Current status

**Batch 1 is accepted; Batch 2 is active.** The existing native Google Slides
deck remains in the CS 408 Drive project root as [CS408 Batch 1 - accepted -
272 slides (Round 57)](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit).
Its native readback has 272 slides at revision `LKa7qE7SnaYQHQ`, and the same
Google file ID was renamed in place. The 272-page Google PDF, full-page review,
native order/readback, note audit, and local package validation pass the
acceptance gate. The user confirmed output 29 / native object `p26` is fine;
it remains unchanged and is no longer an exception. See the
[acceptance record](combined/final-batches/batch-01-acceptance.md).

**Continuation rule:** keep converting, repairing, uploading, and verifying
the final course set in conceptual order through Batch 16. Do not end the work
at planning, documentation, pilots, partial batches, or a successful import.
If an approval, source, or external operation is delayed, record the exact
dependency in STATUS and continue independent batch work. Close the project
only after all 16 batches have passed their acceptance gates.

**No reason is a good reason to stop before all 16 batches are accepted.**
Treat every temporary failure as a dependency: continue independent work and
resume the blocked step when it is available.

Batch 2 covers Week 2's complete Fall Test Anatomy and Input Space Partitioning
decks. Its 92-slide native Google WIP is in the project root as [CS408 Batch 2
- WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
last verified at revision `j6nkMOOhGPh8GQ`; Round 134 exported its 92 pages
(6,747,393 bytes, SHA256 `835fff6c3b636d4fa21d995d04b03224642e92c103e2d8447c9c34fe1e762d8b`).
Outputs 66–68 were rendered and inspected after Round 131–133 repairs. That existing deck has the exact
title `CS408 Batch 2 - WIP - needs fixes` and belongs directly in the project
root. Before the next write, re-read its metadata and revision. Use
`CS408 Batch <n> - WIP - needs fixes` for each active full-batch deck; rename
that same deck in place to
`CS408 Batch <n> - accepted - <descriptor>` only after acceptance. Do not
create a second full-batch deck. Batch 2 has two dividers, 38 Test Anatomy
slides, and 52 Input Space slides.

The latest fresh Google PDF is Round 74 at revision `l-oeZoiXRn3Mfg`: 92 pages,
6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, stored
under ignored `out/.build/batch-02/full-wip-google-round74-table-header-repair/`.
All 92 pages are rendered at 120 dpi. The helper's 30-second render wait ended
after 43 pages; the remaining pages were rendered from this same PDF in bounded
local chunks, without another Drive export.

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
Continue at output 233 / slide 21; integrate reviewed outputs 180–232 into the
same root WIP after the remaining source review.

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
no image elements. See the [R129 review map]
(combined/final-batches/batch-02-round129-slide24-review.csv). Pilot evidence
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
editable text is the documented approximation. See the [R130 review map]
(combined/final-batches/batch-02-round130-slide25-review.csv). Integrate the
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
change layout. The 92-slide root WIP remains unreconciled.

Round 101 repairs Test Anatomy source slide 10 outputs 31–36. A small Google pilot confirms the title is visible above the 15%-opacity background illustration and the definition builds in order; all pilot notes read back at 9 pt. Full-batch reconciliation remains pending.

R102 repairs Test Anatomy source slide 11 outputs 37–41. Its six-slide Google pilot confirms the pale image is behind the title and editable bullets; all 6 notes are 9 pt and the five builds match Fall PDF page 10. Full-batch review remains open.

Round 103 repairs the repeated Test Anatomy import overlay across the expanded candidate. The exact Fall PDF has no “When to stop testing?” prompt on any of its 37 pages; the local candidate had 59 copied prompt objects. The tracked global repair removes all 59, fades the repeated anatomy illustration to 15% against white, and sends all 30 matching picture placements behind editable text. Package validation passes at 356 slides with no prompt remaining. The seven-slide Google pilot is in `Pilots`, ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, revision `g8ZEv-MWfeslXg`; native readback and all seven rendered PDF pages confirm the divider, pale backgrounds, editable text and pictures, and removal of the prompt. Its Google PDF is 521,902 bytes, SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. The exact source page 31 itself places the digital-infrastructure picture over part of its bullet text; the pilot preserves that source composition. This repair remains pilot-verified, not integrated into the full WIP. Full 356-slide source review and remaining page-fit repairs stay open.

Round 105 verified the final state of Input Space source slide 3 in Google. Restoring Source Sans Pro 14 pt to seven editable labels corrected three import-induced wraps; apply those same updates across outputs 111–161 after full-WIP reconciliation. Round 106 removes four whitespace-only bullet paragraphs from output 162 / Input Space slide 4. Its six visible paragraphs remain editable, and the one-slide Google PDF was inspected against exact Fall page 4 (38,206 bytes; SHA256 `d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`). R106 is pilot-verified and must be carried into the full WIP. See the [R106 repair](combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [review map](combined/final-batches/batch-02-round106-slide04-review.csv).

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
WIP and inspect the complete 356-slide deck. See the [R115 repair generator]
(combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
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
See the [R116 repair generator]
(combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](combined/final-batches/batch-02-round116-slide14-review.csv).

Round 117 rechecks outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Full-WIP integration and full-export review
remain open. See the [R117 review map]
(combined/final-batches/batch-02-round117-slide15-review.csv).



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
read-only Drive root listing returned only `Pilots`. The current 142-slide
WIP deck is now in the root; its placement is documented in the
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
  Keynote revision. Manual PDF export by the user is a last resort; the
  [request list](MANUALLYCONVERT.md) currently has no entries.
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

## Planned work and estimates

### Batch 2 next steps, in order

1. Finish R133 review of outputs 256–259 / Input Space slide 28. Its local
   table repair is tracked and the native pilot confirms all four states and
   the editable final table. Restore the bold ranges cleared by Source Sans Pro
   updates after the Google Slides write-quota 429 clears, then export and
   inspect the four pilot pages. Continue source review at output 260 / slide
   29. Outputs 254–255 / slides 26–27 have Round 131–132 pilot review;
   outputs 217–224 / slide 17 have Round 94 review, outputs 212–216 / slide 16
   have Round 118 review, and outputs 225–253 have R120–R130 reviews. Carry
   each group's repairs into the same full WIP after source review and verify
   them in its full export. Estimate: 1–2 active hours for the next source
   group.
2. Rebuild and validate the complete candidate (including R106 output 162 and the R108 output-166 merge), map, source/build
   order, and 9 pt note metadata. Re-read exact metadata/revision for the existing root
   WIP, reconcile into that same deck, then read back native order and relevant
   objects. Apply the seven native Source Sans Pro label fixes across Input
   Space slide 3 outputs 111–161 and the R108 native font repair on outputs
   165–166. Estimate: 3–6 active hours.
3. Export a fresh Google PDF, inspect every page against the best available
   source, repair and recheck affected pages in place, reconcile the map and
   exception log, and accept only after every gate passes. Estimate: 5–9 active
   hours for export/review and 2–4 active hours for final reconciliation.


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

## Current open issues

Batch 1 is accepted; the full-page outcome is recorded in [the Round 56b review CSV](combined/final-batches/batch-01-round56b-full-page-review.csv). Do not infer a repaired-slide percentage from its review count. Batch 2 is active. Its Test Anatomy PDF predates the latest Keynote revision, so document the source delta and use the complete PDF as the best available baseline; the full Input Space Partitioning PDF is available. Other source-reference gaps below are deferred until their batches become active, not global blockers. The retained diagnostic bullets are historical pilot findings or future-batch checks; they do not reopen accepted Batch 1 or block work outside the active batch.

- Round 16 is accepted as a diagnostic pilot: all 38 pages have close review,
  and the final 5,101,352-byte Google PDF, page map, contact sheets, and
  slide 25 comparison are saved in the review folder. Known conversion rules
  and accepted differences are recorded in the map and runbook. The audit
  passes page order/count and text checks; slide 6 is byte-identical to the
  Round 15 PPTX and pixel-identical to its Google PDF at 120 dpi.
- Selected Fall Keynotes lack full-deck PDFs in `slides/f26-pdfs/` for
  Concurrency 06/07/10, Bug Reports and Triage 13, Static Analysis 22, Final
  Review 23, and Testing AI/ML 28/29/29b/30. Older PDFs exist for some and
  require revision/page-map checks; the AI/ML sources have no complete PDF in
  either local PDF folder. Resolve each reference gap when that source reaches
  the active batch; do not create a global preconversion gate. Manual PDF
  export remains the last resort. See the
  [coverage audit](combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).
- Carry forward Round 11's CFG-label repair only when the same object/layout
  appears in a selected batch. Other legacy Part 1 visual issues are not a
  separate pre-batch gate; check relevant layouts during that batch and use
  the [route decision and repair evidence](combined/SLIDE_CONVERSION.md#repair-route-decision-local-source-repairs-in-place-google-wip-edits).
- Before integrating the Round 14 older concurrency-lab unit, update or mark
  the `CS503 Spring 2021` screenshots on slides 4–6 as archival. Its full
  Spring 2026 handout is already in the study guide; the date and Classroom
  link match, so avoid duplicating the handout in slide form.
- Slide 153's unchanged Round 10 control retains visible markers from empty
  bullet paragraphs. Inspect related list layouts before applying a general
  cleanup.
- Other layout work remains on slides 70, 117–125, 128, 176–182, 186,
  238, 244, and 253. The 205–206 concurrency build is verified and removed
  from the open queue; see the [runbook audit](combined/SLIDE_CONVERSION.md#animationbuild-audit-combined-slides-205206).
- Source selection is closed for all 57 candidate rows. The selected older-only
  units are the archived concurrency-testing lab introduction, Verified
  Distributed Systems, Semantic/Latent Concurrency Bug Detection, Record and
  Replay, Deterministic Execution, and Static Testing Tools. Map and convert
  them as complete topics when their sequential batch is reached. Update the
  selected Final Review source's May 8/HW3–5 administration from the Fall
  syllabus during that batch. See the
  [selection audit](combined/older-topic-selection-audit.csv).
- The 31-slide older Regression/Integration deck is excluded because the
  complete Fall Test Anatomy and Regression Testing sources cover its topics.
  The separate 17-page Integration Testing Bad draft is also excluded: Fall
  Test Anatomy labels its older integration strategies as old/broken and
  replaces them with explicit contracts.
- Round 15 established an explicit Linux `.key`-to-PPTX import route; Round 16's
  38-slide diagnostic and review are complete. Round 17 tested one Introduction
  page repair through native Google Slides. No Apple account or separate
  iCloud route is planned.
- Native text replacement, the line-position transform, and a native outline
  dash-style update (`DOT`) are verified on pilots. Other diagram types,
  freeform path edits, image crops, tables, equations, and speaker-note edits
  need separate tests on disposable copies.
- The official Drive docs distinguish direct `files.export` (10 MB response
  cap) from `files.download` (LRO, supports Workspace export including Slides
  PDF). The connected fetch tool says `include_base64: false` uses the LRO
  route and returns a user-scoped `file_uri`; Google returns a download URI,
  and the connector does not promise that it will also appear as a local
  `workspace_path`. That explains the missing local path: it is the connector
  materialization boundary, not PDF size. This path returned a reference for
  both the 74,585-byte Round 12 PDF and the 9.9 MB Part 2 PDF. One bounded
  `include_base64: true` compatibility fetch was materialized and rendered for
  each. A >10 MB LRO through this connector and local materializer remains
  untested, but a standalone test is not required. Aim for small batch PDFs
  when complete-topic boundaries allow; if a real batch exceeds the direct
  limit, use the documented fallback. Never split a whole deck/topic for
  size, and never use `curl` or another shell/network downloader. See the
  [Drive transfer guide](combined/GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).
- The November 27 read-only listing of the designated Drive folder succeeded
  before the Round 23 full-batch upload: the visible root then contained only
  the `Pilots` subfolder, and the nested listing included the Round 17
  Introduction page 17 pilot. The Batch 1 WIP deck was uploaded to the shared root before this checkpoint;
  Round 43 has since integrated all 272 planned slides into the same deck. Calls were serialized with at least 5.5 seconds between them.
  This supersedes the earlier transient connector failure. See
  the [Drive guide](combined/GOOGLE_DRIVE_ACCESS.md#share-and-connect-the-folder).
- The nine legacy editable files are only comparison material; do not assume
  their boundaries match the new 16 conceptual batches.
- The final source-selection decisions and 16-batch boundary outline are
  recorded. Batch 1's source/build map, build expansion, visual review, native
  readback, local package validation, and acceptance are complete. Batch 2 is
  active; create its durable map and manifest before assembling the candidate.
- The [Fall source crosswalk](combined/source-version-crosswalk.csv) references
  20 PDFs under `slides/f26-pdfs/`. They are present on
  the current checkout because `spring+2027+bianchi` is based on the Fall
  branch. All 20 PDFs (956 pages) and 57 Keynote decks (824.8 MiB total) are
  directly available under `slides/`; the small Keynote inventory and PDF
  metadata/page-count audit are recorded in
  [fall-keynote-inventory.csv](combined/fall-keynote-inventory.csv) and
  [fall-source-metadata.csv](combined/fall-source-metadata.csv). All 956 pages
  matched the expected counts. The source-deck audit records a use/exclude
  outcome for each of the 57 Spring-centered candidates; page/build mapping
  and conversion remain open. No source PDF or Keynote is missing from the
  active tree.
- An inventory-level audit maps all 57 Spring candidate source-deck entries
  to current Fall source candidates: 44 have exact basenames, 12 use explicit
  topic/renumbering mappings, and the Spring Lab 2 tutorial maps to Fall Lab 1
  plus the current fuzzing lecture sources. Every mapped local path exists.
  The Fall Lab 1 assignment covers the same black-box, grey-box,
  grammar-generation, and AFL workflow described in that 43-page Spring PDF.
  This does not prove slide/build equivalence. The older-topic audit selects
  six complete older additions: concurrency lab introduction, Verified
  Distributed Systems, Semantic/Latent Concurrency Bug Detection, Record and
  Replay, Deterministic Execution, and Static Testing Tools.
  The 97-slide syntax-based-testing unit is now excluded after content review:
  Fall Fuzzing covers grammar-based input generation and invalid-input grammar
  mutation, while Fall Mutation Testing covers program mutants and test-suite
  effectiveness. Its TSC/PDC/DC grammar-coverage criteria are isolated older
  additions within these Fall-covered topics, so they do not justify carrying
  forward the three old decks. Round 14 has tested the separate concurrency-
  lab introduction as a complete native Slides import.
  See the [audit table](combined/source-deck-topic-audit.csv) and its
  [generator](combined/audit_source_deck_topics.py).
- The first-pass audit now marks the Spring candidate's
  `03-408st-fault-error-failure` deck as superseded by the complete Fall 2026
  source. The Spring Lab 2 tutorial is likewise excluded in favor of the
  complete Fall Lab 1/fuzzing sources. Rows 31–33 now exclude the old
  syntax-based-testing decks after comparison with Fall Fuzzing and Mutation
  Testing. The two older bug-reporting decks are now marked comparison-only
  in favor of the October 25 Fall source; its stale February Project 1 and
  March midterm announcements need correction before conversion. The Fall
  Static Analysis deck is selected because it is scheduled in Fall and is
  byte-identical to its mapped Spring candidate. The three Fall concurrency
  decks at rows 6, 7, and 29 are also selected whole; they match their Spring
  blobs and together cover the scheduled Fall concurrency topic. The complete
  Fall Data-Flow source is selected for the two older mapped decks. All 57
  source-deck rows now have explicit use/exclude outcomes. The later Fall
  Final Review source is selected with schedule repairs; the full older
  Verification and Semantic Checker topics are selected as older supplements;
  the mixed Regression/Integration deck and stale 2025 Review deck are
  excluded whole.
  Older ISP source decks at rows 49–50 are excluded whole in favor of Fall's
  complete ISP topic. The concurrency-lab introduction is a separate supplemental source outside
  that 57-deck inventory. See the
  [older-topic audit](combined/older-topic-selection-audit.csv) and the
  [source-deck audit](combined/source-deck-topic-audit.csv).
- A branch-tip blob audit compares the mapped Spring source paths at
  `spring+2026` with the Fall candidate paths at `fall+2026`: 61 mapped path
  pairs comprise 36 byte-identical pairs and 25 changed pairs. The Spring Lab 2
  PDF maps to four separate Fall sources, and the fuzzing topic maps to two
  Fall decks. This is provenance evidence only; byte changes do not prove
  semantic changes, and identical blobs do not prove that a topic was taught
  in Fall. Content review remains the selection authority. See the
  [comparison](combined/source-branch-diff-audit.csv) and
  [generator](combined/audit_source_branch_diffs.py).
- Two preliminary text-overlap reports cover all 956 Fall PDF pages and the
  reverse view of 1,388 candidate current slides. Candidate ranges may overlap,
  so the reverse-row count is not a unique-slide count. The forward report
  compares editable PPTX text and the combined reference PDF; the reverse
  report ranks current candidates against their Fall topic PDFs to surface
  possible older-only content. They confirm that 32 of 49 Fall Test Case
  Minimization pages have strong matches in the existing PDF but no PPTX text
  matches, so the Fall source still needs an editable conversion. Round 12
  tested reconstruction of four older pages but does not select them for the
  final content; Fall is the complete TCM topic source under the updated
  preference. Symbolic execution has strong PDF matches on 34/47 pages
  and partial PPTX text overlap, but no PPTX page reaches the report's strong
  threshold; inspect object types before deciding which pages need rebuilding.
  The [per-topic overlap summary](combined/fall-topic-overlap-summary.csv)
  reports the same coverage counts for all 20 sources and ranks topics for
  follow-up; its thresholds are heuristic, not keep/drop decisions.
- A visual comparison now covers every page of the 49-page Fall Test Case
  Minimization PDF and its 52-page older counterpart. Fall is the complete
  selected topic source. Older PDF pages 38–41 (combined slides 840–843) were
  reconstructed in Round 12 rev2 as a technical conversion pilot, but are not
  selected as an isolated supplement. The Spring branch contains only the
  older PDF, not its Keynote, so there is no original note/build metadata to
  inspect. The rest of the older administration, algorithm, and GCC case
  study is superseded or duplicated. The four-page pilot is not yet merged
  into a final full-course batch.
  Details are in the
  [runbook](combined/SLIDE_CONVERSION.md#test-case-minimization-source-review)
  and [crosswalk](combined/source-version-crosswalk.csv).
- Fall Introduction pages 18–23 use a rocket launch, a power-grid outage, and
  a cloud outage as testing-motivation examples. The Spring Keynote source says
  `Therac-35`, while its paired PDF page 27 scans Nancy Leveson's Therac-25
  article; Fall's PDF and Keynote contain no Therac example. Since this is an
  isolated example inside the Fall-covered Introduction topic, omit it. Keep
  the source mismatch in the crosswalk for provenance only.
- The first visual pass on the older symbolic material corrected a misleading
  1545–1660 mapping: pages 1545–1559 are logic/CACC, 1560–1589 and 1617–1620
  are symbolic execution, 1590–1616 and 1621–1645 are concolic execution, and
  1646–1660 are a MultiNyx hypervisor case study. Fall covers these topics, so
  older sections are comparison/provenance only and are not selected as
  supplements. Preserve each original source deck intact at batch boundaries.
  See the [crosswalk](combined/source-version-crosswalk.csv) and
  [runbook](combined/SLIDE_CONVERSION.md#symbolic-execution-and-concolic-source-review).
- Visual review of all 52 Fall Input Space Partitioning pages and the older
  candidate ranges corrected the 1829–1916 map. Slides 1831–1838 are JPL
  LOC-1–LOC-6 coding standards for Mars Science Laboratory flight software;
  slides 1839–1840 are Clang/cppcheck examples. Both belong to Static Analysis,
  not Test Anatomy or ISP. The current source includes Fall
  `22-408st-static-analysis.key` and the syllabus schedules two lectures.
  There is no matching Fall PDF in `f26-pdfs/`; an older May 4 PDF exists in
  `slides/pdfs/` and needs revision/page mapping before use. The direct
  LibreOffice `.key`-to-PDF attempt produced no PDF. Map the complete Fall
  deck and replace its stale April 24 Project 2/HW5 announcements with Fall
  values (HW6 due Dec 4 at 6 PM; Project 2 due Dec 6). Do not append older
  slides 1831–1840 as isolated supplements.
  ISP starts at 1841 and Fall covers the topic; older slides 1889–1890 and
  1896–1916 are comparison evidence only, not selected content.
  Keep source decks 32 and 33 whole at eventual block boundaries. See the
  [crosswalk](combined/source-version-crosswalk.csv) and
  [runbook](combined/SLIDE_CONVERSION.md#input-space-partitioning-source-review).
  Test Anatomy has weak matches against both and needs direct mapping review;
  its older-source map no longer includes the JPL coding-standard excerpts.
  A visual/text check of Fall PDF pages 26–31 confirms the later lecture has
  detailed integration-testing rationale, contract/representation/protocol/
  error-handling/resource-management fault categories, the Mars Climate
  Orbiter example, and incremental evidence/citation builds. The only clear
  older overlap is a general “Testing in the real-world” / “Integration
  Testing” title and overview at current slides 1979–1980 in
  `36-408st-regression-integration-testing.key`; slides 855–884 are Regression
  Testing and are not Test Anatomy. Do not append the isolated older overview;
  use the complete Fall lesson.
  The Fall Introduction comparison confirms that course-specific values must
  come from Fall: its attendance policy, two grading options, midterm dates,
  and weekly schedule differ from the Spring-centered slides. Fall also adds a
  Coding Agent question and updates the learning objectives. Current Spring
  slide 10's Two-Step Submission instructions are absent from Fall and appear
  obsolete. The older Therac-25 scan and slides 29–34's reliability/failure
  examples remain provenance/comparison evidence; none are selected within
  Fall-covered topics.
  The Fall Fault/Error/Failure PDF contains 79 pages. The visual audit of its
  pages 31–62 shows a substantial ordered analogy and program-state modeling
  sequence, including stepwise execution-state builds that must remain
  separate static slides. The current reference has strong text matches for
  40/79 Fall pages and the editable PPTX for 39/79. Its 2025 candidate section
  around slides 1069–1087 mostly repeats definitions, RIPR, debugging, exercise,
  and recap content now present in Fall 2026; do not append it wholesale.
  Fall pages 63–78 also include the fourth RIPR condition (revealability), a
  staged debugging sequence, the expanded fault/error/failure possibility
  table, and a second exercise. These are part of the selected Fall deck and
  must remain in order; map each reveal/build separately.
  The report is heuristic; human page/build comparison remains required.
- Local LibreOffice exports from the Fall Introduction and Fault/Error/Failure
  Keynotes yielded 92 and 108 pages, versus 30 and 79 pages in the original
  Fall PDFs. The Keynote show tree marks exactly 62 and 29 nodes skipped;
  every unskipped slide maps in order to a current PDF page and the LO
  candidate. LO also rendered skipped material, including an Introduction
  submission slide and old Admin/Teaching Staff pages, plus an Admin/review
  block before Fault/Error/Failure's Game Plan. Do not add skipped records to
  the current show without evidence that a complete selected topic needs them.
  Active build chunks still need review for meaningful static states. LO damaged the schedule and grading tables, so its
  PDF is not acceptance visual evidence. Round 15 later proved an explicit
  `.key`-to-PPTX export can import into Google Slides, but its visible defects
  and unmatched page mean the route remains diagnostic, not accepted.
- The complete Fall `Test Anatomy` source supersedes the older mixed
  Regression/Integration deck's integration portion. The separate 17-page
  `Integration Testing Bad` draft is also excluded after comparison: Fall Test
  Anatomy pages 32–34 label its traditional strategies old/broken and pages
  35–36 teach explicit component contracts.
- Part 2 rev3 passed visual scale review: 232-slide order/readback, 232-page
  Google PDF, and page comparison. The fix and evidence are recorded in the
  [runbook](combined/SLIDE_CONVERSION.md#part-2-scale-validation-revision-3).

## Round 118 — Input Space slide 16, outputs 212–216

The source build map now hides editable Key Idea panel shape 636 together with
text shape 637 until the final state. The regenerated local R118 candidate has
356 slides; the five state rows and all five 9 pt note parts were checked.
The small native Google pilot is in `Pilots`, ID
`1e2VlZeTSbTSEnBRSA_-8D1VPBQBysj27CXiAgFADtd0`, revision
`H34F5-9Gpxti6A`. Readback confirms the panel is absent in states 1–4 and
present with editable text in state 5. Source Sans Pro 36 pt reproduces the
exact Fall PDF page 16 callout's three-line wrap while preserving its bold,
blue, and green runs. The fresh five-page Google PDF is 283,754 bytes,
SHA256 `73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`;
all five pages were inspected against the exact Fall page. This is pilot
evidence, not full-WIP integration. See the
[R118 review map](combined/final-batches/batch-02-round118-slide16-review.csv)
and [Batch 2 diagnostic](combined/final-batches/batch-02-diagnostic.md).

## Next action

1. Continue source review at output 260 / Input Space slide 29. R133 pilot
   repair, emphasis readback, and four-page source comparison are complete.
   Round 134 exported the current 92-slide WIP and inspected outputs 66–68;
   PDF evidence is under ignored `out/.build/batch-02/round134-wip-r131-133-integration/`.
   Outputs 254–255 have Round 131–132 pilot review; outputs 217–224
   have Round 94 review, outputs 212–216 have Round 118 review, output 225 has
   Round 120 review, outputs 226–231 have Round 121 review, and output 232 has
   Round 122 review; outputs 233–239 have Round 126 review, and outputs
   240–249 have Round 127 review, output 250 has Round 128 review, and outputs
   251–252 have Round 129 review, output 253 has Round 130 review, and output
   254 has Round 131 review, and output 255 has Round 132 review. Carry these
   reviewed repairs into the same full WIP after source review. The latest
   assembled candidate is `out/.build/batch-02/round133-slide28/batch-02-r133-slide28-full-repaired.pptx` (356 slides); rebuild it from tracked scripts if source changes. **Estimate:
   1–2 active hours.**
2. Review the remaining 356-slide candidate and maps, reconcile repairs and
   note exceptions, then validate package order and 9 pt notes.
   **Estimate: 3–6 active hours.**
3. Re-read exact WIP metadata/revision, reconcile into the same root deck, and
   read back native order and objects. **Estimate: 3–6 active hours.**
4. Export and inspect a fresh full Google PDF page by page, repair/recheck
   affected pages, reconcile evidence and exceptions, and accept only when all
   gates pass. **Estimate: 5–9 active hours plus 2–4 for final reconciliation.**
5. Continue to Batch 3 and then Batch 16 in order. Keep Drive calls at least
   5.5 seconds apart, never use a shell/network downloader, and refresh this
   plan and STATUS after major changes and about hourly.

These active-time estimates exclude Drive pacing and external wait time. Batch
2 remains unaccepted until its full completion gate passes.

When a batch needs a visual reference, first use a matching existing PDF or
inspect the Keynote/source package and its builds. The PDF coverage audit
records sources with no exact full-deck PDF. Request a manual export only as
the final fallback, through [`MANUALLYCONVERT.md`](MANUALLYCONVERT.md). Keep
each conceptual batch PDF below 10 MB when natural topic/deck boundaries allow;
use the documented no-curl LRO or authenticated browser path only if an actual
complete batch exceeds the direct export limit. Do not run a separate >10 MB
transfer test or split a deck/topic to meet the limit.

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
