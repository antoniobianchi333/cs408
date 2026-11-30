# Batch 2 diagnostic — active, not accepted

**Updated:** 2026-11-30 00:52 EST (`America/Indiana/Indianapolis`).

Batch 1 is accepted. Batch 2 is active and not accepted. Continue through all
16 batches in order; a pilot or a partial batch is not completion. No reason is
a good reason to stop before every batch passes its full acceptance gate.

## Source group and maps

Batch 2 covers the complete Fall 2026 Test Anatomy deck and the complete Fall
2026 Input Space Partitioning deck. The source maps contain 38 unskipped Test
Anatomy nodes and 52 unskipped Input Space nodes. One newer Test Anatomy
Keynote slide has no corresponding page in the September PDF. Preserve it in
the candidate and document that comparison-reference gap; do not invent an
exact PDF match. Input Space's five skipped show-tree nodes remain excluded.

Durable source, build-sequence, and object-crosswalk files:

- [`batch-02-inputs.json`](batch-02-inputs.json)
- [`batch-02-test-anatomy-page-map.csv`](batch-02-test-anatomy-page-map.csv)
- [`batch-02-input-space-page-map.csv`](batch-02-input-space-page-map.csv)
- [`batch-02-test-anatomy-build-sequences.csv`](batch-02-test-anatomy-build-sequences.csv)
- [`batch-02-input-space-build-sequences.csv`](batch-02-input-space-build-sequences.csv)
- [`batch-02-source-node-audit.csv`](batch-02-source-node-audit.csv)
- [`batch-02-test-anatomy-build-object-crosswalk.csv`](batch-02-test-anatomy-build-object-crosswalk.csv)
- [`batch-02-input-space-build-object-crosswalk.csv`](batch-02-input-space-build-object-crosswalk.csv)
- [`batch-02-input-space-table-map.csv`](batch-02-input-space-table-map.csv)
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
skipped and excluded. The 356-slide Round 94 candidate and map contain 308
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

The Round 94 PPTX, 356-row expanded map, and local renders are ignored artifacts
under `out/.build/batch-02/`; the tracked manifest, crosswalks, repair scripts,
and this diagnostic make the decisions reproducible. The latest
[`audit_keynote_build_objects.py`](../audit_keynote_build_objects.py) uses
Keynote chunk order as playback order; `slide_build_order` is not playback
order.

The latest full Google PDF is Round 74 at revision
`l-oeZoiXRn3Mfg`: 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, in
`out/.build/batch-02/full-wip-google-round74-table-header-repair/`. It confirms
the exact Fall portrait crop and source placement on outputs 51, 53, and 54,
the Round 72 text/formula repairs on outputs 74 and 84, and Round 73 table
headers on outputs 84 and 86. All 92 pages were rendered at 120 dpi; after the
helper's 30-second wait stopped at page 43, the remainder was rendered locally
in bounded chunks from the same PDF.

Round 94 made no full-WIP write or fresh full-deck export. The existing native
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
with the source. The nine-page pilot PDF has been rendered; inspect its latest
contact sheet to confirm the progression across all eight states. This pilot
does not pass the full-batch gate.

## Open repairs and work

| Area | Current evidence | Required next work |
| --- | --- | --- |
| Input Space slide 9 | Exact Fall PDF page 9 shows two arrows from “blocks” and “Partition” to their matching callouts. Round 74's Google output 49 shows the blue arrow starting at “Choose.” The tracked source repair restores editable custom paths 438 and 443 from exact Fall bounds and is in the Round 94 candidate. | After reconciling into the existing WIP, inspect the native arrows and compare the mapped page against Fall page 9 in the fresh Google PDF. |
| Input Space slide 8 | Exact Fall PDF page 8 and the isolated repair pilot show the portrait drop-build followed by two text reveals. Editable picture 433 and text shapes 431/432 map to Round 94 states 167–169. | Reconcile, read back all three native states, and compare them against the source and page 8 pilot evidence. |
| Input Space slide 3 | The 23 malformed imported arrows were replaced by the exact Fall arrow-only overlay; seven legend labels fit, both headings are bold, and the repair was visually confirmed in the pilot and earlier WIP output 44. | Keep the exact-source path overlay as the limited image fallback; retain editable nodes, labels, and all text. Recheck its shifted Round 94 location after reconciliation. |
| Build mappings and crosswalks | All 17 Test Anatomy builds and all 38 selected, unskipped Input Space builds are classified. There are 44 expanded sequences / 308 cumulative states and 11 static single-event builds. All 85 Test Anatomy and 238 selected Input Space targets resolve. Input Space source order 35 is skipped and excluded. | Preserve the Round 94 source order and generated map through repair/rebuild. Keep source slide 32 as one poster-composite state because no playable movie asset exists. |
| Input Space slide 11, 15, and 17 layouts | Their meaningful builds map to outputs 180–197, 210–211, and 217–224. The page 17 pilot replaces the obscuring poster with the exact clipped portrait and retains the editable table, text, and code. Native font styling and a 920 pt body width resolve the wrap and code collision; the 36 pt Key Idea now has the source-matched three-line wrap in the fresh PDF. Slide 11 table wrapping/overlap and slide 15 surrounding geometry remain open. | Inspect all eight pilot states, integrate the portrait/body repair into the 356-slide source candidate, and repair/review slides 11 and 15. Use the full WIP export for acceptance. |
| Input Space tables and photos | The local PPTX repair restores 21 editable table frames with all 312 mapped cells. The existing native WIP previously read back 21 populated tables. Round 69 confirms exact Fall photo crops and source placement on outputs 51, 53, and 54; output 75's 24 pt “Equalateral” cell fits. | Inspect every mapped table state and photo in a fresh post-reconciliation Google export, including source slide 40's two tables and the output 52 `OR` spacing repair. |
| Existing native visual repairs | Round 72 repaired old WIP output 74's editable body width and output 84's formula; Round 73 widened headers on outputs 84 and 86 while preserving table width and 28 pt text. Round 74 verifies these against Fall pages 34, 44, and 46. | Keep these repairs in the same live deck and recheck their new mapped positions in the expanded Google PDF. |
| Full batch structure and acceptance | The last fully logged Drive metadata/readback confirms the root WIP title, project-root parent, and 92 ordered slides. The last fully logged revision is `l-oeZoiXRn3Mfg`; Round 74 is the latest full Google PDF. Round 94 remains a local 356-slide candidate plus a nine-slide pilot in `Pilots`; no full WIP write or fresh full export occurred. | Finish local visual repairs, re-read exact Drive metadata/revision immediately before a write, reconcile into the same WIP, verify native order/objects and 9 pt notes, export and inspect every Google PDF page, close exceptions, and accept only when all gates pass. |

Keep speaker-note text at 9 pt on every slide, including empty note bodies, and
verify only through native note metadata. Keep full-size PPTX/PDF/renders in
ignored `out/.build/`; keep the full working deck in the shared Drive root and
small pilots only in `Pilots`. Do not use shell or network downloaders for
Drive files. Continue until all 16 batches are converted, uploaded, and
verified; no reason is a good reason to stop early.
