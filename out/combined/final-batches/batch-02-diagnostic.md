# Batch 2 diagnostic — active, not accepted

**Updated:** 2026-11-29 22:40 EST (`America/Indiana/Indianapolis`).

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

The rebuilt 92-slide local static candidate has two dividers, 38 Test Anatomy
source slides, and 52 Input Space source slides. It includes the source
repairs for Input Space slides 2, 3, and 8, mapped to outputs 42, 43, and 48.
The full native 92-slide WIP is in the project root as
[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, current revision
`l-oeZoiXRn3Mfg`. Live metadata confirms the exact title
`CS408 Batch 2 - WIP - needs fixes`, the project-root parent, and 92 ordered
slide IDs. All full-batch WIPs use `CS408 Batch <n> - WIP - needs fixes` and
are renamed in place only after acceptance; do not create duplicate full-batch
decks.

The manifest classifies all 17 Test Anatomy build slides: 15 expand to 83
cumulative states and two single-event builds remain static. Input Space has 25
meaningful sequences expanded to 194 cumulative states, including the 51-chunk
diagram sequence on source slide 3. Eight one-chunk Input Space builds remain
complete static states. Thirty-three of 39 Input Space build-bearing slides are
classified; six remain (slides 11, 15, 17, 32, 35, and 36). The Round 91 local
candidate has 329 ordered slides and 277 generated build-state rows; its map
also has 50 other source-slide rows and two divider rows. Crosswalks resolve
all 85 Test Anatomy chunks and 231/238 Input Space chunks. Seven targets remain
unmatched on source slides 11, 17, 29, 32, 36, 37, and 49.

Input Space source slide 8 is now classified as three cumulative states in
Keynote playback order. Its drop-build portrait maps to editable picture 433;
the next reveals map to editable text shapes 431 and 432. Outputs 167–169 cover
these states. Source slide 22 remains ten cumulative states at outputs 215–224;
its three LineDrawForLine targets map to editable purple partition lines
806–808 within 0.02 pt. All 329 notes in Round 91 carry 9 pt formatting. The
existing Google WIP is still 92 slides; the expanded candidate has not yet been
reconciled into it. The tracked page 9 arrow repair is included in the local
candidate but awaits native Google verification.

The Round 91 PPTX, expanded map, and renders are ignored artifacts under
`out/.build/batch-02/`; the tracked manifest, crosswalks, repair scripts, and
this diagnostic make the state decisions reproducible. The latest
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

## Open repairs and work

| Area | Current evidence | Required next work |
| --- | --- | --- |
| Input Space slide 9 | Exact Fall PDF page 9 shows two arrows from the “blocks” and “Partition” terms to their matching callouts. The Round 74 Google render at output 49 shows the blue arrow starting at “Choose,” not at “blocks.” Tracked source repair `repair_batch02_inputspace_page9_arrows.py` restores editable custom paths 438 and 443 from the exact Fall bounds; the repair is integrated in the Round 91 local candidate. | Reconcile that candidate into the existing WIP, inspect the changed native arrow objects, export a fresh Google PDF, and verify output 49 against Fall page 9. |
| Input Space slide 8 | Exact Fall PDF page 8 and the isolated repair pilot show the portrait drop-build followed by two text reveals. The tracked page repair identifies editable picture 433; shapes 431 and 432 hold the ordered text content. Round 91 maps all three events to outputs 167–169. | Reconcile into the existing WIP, inspect the three native states, and compare them against the source and the page 8 pilot evidence. |
| Input Space slide 3 | The 23 malformed imported arrows were replaced by the exact Fall arrow-only overlay; seven legend labels fit, both headings are bold, and the repair is integrated and visually confirmed at output 44. | Keep the exact-source path overlay as the limited image fallback; retain editable nodes, labels, and all text. |
| Input Space tables and photos | All 21 native tables contain all 312 mapped cells; readback found no empty cells. Source/build-map reconciliation confirms the 21 selected PPTX frames match the 21 native tables. Round 69 confirms exact Fall photo crops and source placement at outputs 51, 53, and 54. Output 75's 24 pt “Equalateral” cell fits. | Visually compare all 21 table pages in a fresh current export, including the repaired output 52 `OR` positions. |
| Outputs 74, 84, and 86 | Round 72 repaired output 74's editable body width and output 84's editable formula; Round 73 widened long-header columns on outputs 84 and 86 while preserving total table widths and 28 pt text. Round 74 visually confirms output 74 against Fall page 34 and the one-line formula/header labels on outputs 84 and 86 against Fall pages 44 and 46. | Keep these targeted repairs; include all three in the final full-deck review and source/build map. Continue checking the remaining table pages against their exact Fall references. |
| Outputs 76 and 78–81 | Output 76 has source build content to classify. Round 70 removed non-source presenter-note spill objects on outputs 78–81 and adjusted the rotated callout on 81; Round 72 contains the latest native geometry, but the newest PDF has not been reviewed. | Compare outputs 76 and 78–81 in the fresh export; preserve meaningful reveals and confirm the overlay, text-spill, and callout fixes visually. |
| Build states and map | Round 91 locally expands 15 Test Anatomy sequences into 83 states and retains two static builds; all 17 are classified. Input Space has 25 expansions / 194 states and eight static builds, with six build slides (11, 15, 17, 32, 35, 36) still unclassified. Crosswalks resolve 85/85 Test Anatomy and 231/238 Input Space chunks. | Classify the six remaining slides, resolve the seven unmatched targets on slides 11, 17, 29, 32, 36, 37, and 49, and keep the generated map synchronized. |
| Full batch structure and acceptance | The live 92-slide WIP remains at revision `l-oeZoiXRn3Mfg`; Round 74 is its latest Google PDF. The Round 91 local candidate has 329 ordered slides and is locally mapped/validated, but has not been reconciled into the WIP. Native readback and full-page review of the expanded result remain open. | Keep the same root deck. Reconcile the candidate in place, read back native order and objects, export and inspect every page, validate the final map/package, and accept only when every gate passes. |

Keep speaker-note text at 9 pt on every slide, including empty note bodies, and
verify only through native note metadata. Keep full-size PPTX/PDF/renders in
ignored `out/.build/`; keep the full working deck in the shared Drive root and
small pilots only in `Pilots`. Do not use shell or network downloaders for
Drive files. Continue until all 16 batches are converted, uploaded, and
verified; no reason is a good reason to stop early.
