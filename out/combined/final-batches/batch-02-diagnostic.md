# Batch 2 diagnostic — active, not accepted

**Updated:** 2026-11-30 18:40 Indianapolis time (`America/Indiana/Indianapolis`), Round 151 slide 37 review. Batch 2 is active and not accepted; the latest WIP has 123 slides at revision `mFFs3B0UYqh35w`, with a 123-page Round 151 Google PDF.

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
code, line, and image elements. The [Round 150 review map]
(batch-02-round150-poster-review.csv) records the page-level result. Full-deck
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
1412. Code styling remains separate. The connector does not expose notes-page
metadata, so 9 pt native note verification for duplicated states remains open.
The [Round 148 review map](batch-02-round148-slide35-review.csv) records the
source/build and WIP page mapping. This does not complete the full-batch review.

See the [Round 148 conversion notes](../SLIDE_CONVERSION.md#round-148--input-space-pdf-page-35-three-state-pilot).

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
records the native operation batch. The connected Slides response does not
expose notes pages; the notes body was copied by `duplicateObject`, but native
9 pt metadata for these ten states is still an open check. Batch 2 remains
unaccepted; 235 of 356 mapped rows remained to integrate, the slide 32 poster at
page 84 remains undersized, and full-deck review is pending.

See the [R147 review map](batch-02-round147-slide34-review.csv) and the
[Round 147 conversion notes](../SLIDE_CONVERSION.md#round-147--input-space-slide-34-build-integration).

**Historical-entry note:** Every section below Round 148 records the state at
its own round. Earlier instructions and WIP counts are superseded by the
current Round 151 checkpoint and ordered queue at the top of this diagnostic.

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
effect. The local note part is 9 pt; the Slides get-presentation response
does not expose notes, so do not claim a native note readback.

The fresh one-page Google PDF is 55,587 bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`; it was
visually inspected against exact Fall PDF page 26. See the [R131 review map]
(batch-02-round131-slide26-review.csv). This is pilot evidence only. Apply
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
The local PPTX notes part is 9 pt, but `get_presentation` does not expose
notes, so native note readback is unavailable for this pilot.

The fresh one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; it was
visually inspected against exact Fall PDF page 27. See the [R132 review map]
(batch-02-round132-slide27-review.csv). Pilot evidence only. Apply the native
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
WIP and inspect the complete 356-slide deck. See the [R115 repair generator]
(combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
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
See the [R116 repair generator]
(combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](batch-02-round116-slide14-review.csv).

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

## Round 118 — Input Space slide 16, outputs 212–216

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
pages were visually inspected. This is pilot evidence only; the 92-slide root
WIP remains unchanged, and these outputs still require full-WIP integration
and full-deck export review. See the [R118 review map]
(final-batches/batch-02-round118-slide16-review.csv).

Round 121 has since reviewed outputs 226–231; continue at output 232 / Input
Space source slide 20. Source slide 17 at
outputs 217–224 already has full eight-state review from Round 94; its repair
and review evidence still need integration into the full WIP. Outputs 180–197
and 210–225 all require full-WIP integration and full-export confirmation.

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
was inspected against exact Fall page 18. See the [R120 review map]
(`batch-02-round120-slide18-review.csv`) and [native request generator]
(`../repair_batch02_inputspace_slide18_native.py`).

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

## Open repairs and work

| Area | Current evidence | Required next work |
| --- | --- | --- |
| Input Space slide 9 | Round 112 verifies all nine build states at outputs 170–178 against exact Fall PDF page 9. Editable arrow 438 points from the Partition callout to “Choose”; editable arrow 443 points from the Blocks callout to “block.” Native readback confirms the correct reveal states and 9 pt notes; the fresh nine-page Google PDF SHA256 is `3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. | Carry the tracked path repair into the full candidate/WIP and verify all nine outputs in its fresh Google PDF. |
| Input Space slide 10 | Round 113 verifies output 179 against exact Fall PDF page 10. The source's rotated Key Idea overlay and mixed emphasis remain editable; native Source Sans Pro 32 pt restores the exact three-line wrap. The final one-page Google PDF SHA256 is `310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`; notes read back at 9 pt. | Apply the native repair using the live Key Idea object ID in the full WIP and recheck output 179 in the full export. |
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
visually inspected against exact Fall PDF page 20. See the [R122 review map]
(batch-02-round122-slide20-review.csv).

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
`pS1DIjzyyyeChg` reads back with a 9 pt note. See the [R128 review map]
(batch-02-round128-slide23-review.csv). Apply the repair in the same root WIP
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
pages were inspected against the exact source. See the [R129 review map]
(batch-02-round129-slide24-review.csv). This remains pilot-only. Apply the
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
`dAzwimti2_3Z7Q`; local note part is 9 pt. See the [R130 review map]
(batch-02-round130-slide25-review.csv). This remains pilot-only. Integrate its
repair into output 253 in the same root WIP after rechecking the live revision,
then inspect a fresh full-deck PDF. Continue at output 254 / slide 26.
