# Batch 2 diagnostic — active, not accepted

**Updated:** 2026-11-29 20:50 EST (`America/Indiana/Indianapolis`).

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
`MMdHUtNxe-uXjg`. Live metadata confirms the exact title
`CS408 Batch 2 - WIP - needs fixes`, the project-root parent, and 92 ordered
slide IDs. All full-batch WIPs use `CS408 Batch <n> - WIP - needs fixes` and
are renamed in place only after acceptance; do not create duplicate full-batch
decks.

Meaningful builds still need classification and expansion, and the complete
generated-slide map with every build-state and divider row is still open.
Current object matching resolves 84 of 85 Test Anatomy build chunks and 229 of
238 Input Space chunks. Ten object targets remain unresolved: nine Input Space
targets, primarily picture, movie, group, and line elements, and one Test
Anatomy target. The latest
[`audit_keynote_build_objects.py`](../audit_keynote_build_objects.py) uses
Keynote chunk order as playback order; `slide_build_order` is not playback
order.

The full candidate, its 92-row static map, and render files are in ignored
`out/.build/batch-02/` and can be regenerated from the source Keynotes and
tracked scripts. The latest full Google PDF is Round 71 at revision
`bXmJRE-iSYnQEA`: 92 pages, 6,746,929 bytes, SHA256
`617487afab9ede686d8bc8d8ddfe21feaa313daa018c868eddb80a6452f4a8e3`, in
`out/.build/batch-02/full-wip-google-round71-native-visual/`. It confirms the
exact Fall portrait crop and source placement on outputs 51, 53, and 54.
Round 72 then changed outputs 74 and 84 in the same native WIP, so the Round 71
PDF is stale for those pages. A fresh PDF for revision `MMdHUtNxe-uXjg` is the
next render task.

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
| Input Space slide 3 | The 23 malformed imported arrows were replaced by the exact Fall arrow-only overlay; seven legend labels fit, both headings are bold, and the repair is integrated and visually confirmed at output 44. | Keep the exact-source path overlay as the limited image fallback; retain editable nodes, labels, and all text. |
| Input Space tables and photos | All 21 native tables contain all 312 mapped cells; readback found no empty cells. Source/build-map reconciliation confirms the 21 selected PPTX frames match the 21 native tables. Round 69 confirms exact Fall photo crops and source placement at outputs 51, 53, and 54. Output 75's 24 pt “Equalateral” cell fits. | Visually compare all 21 table pages in a fresh current export, including the repaired output 52 `OR` positions. |
| Outputs 74 and 84 | Round 72 native repairs at revision `MMdHUtNxe-uXjg` widened output 74's editable body and removed the table collision. Output 84 now has editable Times New Roman formula text, a one-line `#Partitions` numerator, and source-aligned formula components instead of an `OBJ` placeholder. Native readback confirms the geometry and text objects. | Export a fresh Google PDF for `MMdHUtNxe-uXjg`; compare outputs 74 and 84 against Fall PDF pages 34 and 44 and refine only if the rendered evidence shows a defect. |
| Outputs 76 and 78–81 | Output 76 has source build content to classify. Round 70 removed non-source presenter-note spill objects on outputs 78–81 and adjusted the rotated callout on 81; Round 72 contains the latest native geometry, but the newest PDF has not been reviewed. | Compare outputs 76 and 78–81 in the fresh export; preserve meaningful reveals and confirm the overlay, text-spill, and callout fixes visually. |
| Build states and map | Build-bearing slides remain unclassified and the generated-state map is incomplete. 84/85 Test Anatomy chunks and 229/238 Input Space chunks are matched; one Test Anatomy target and nine Input Space targets remain unresolved. | Resolve all 10 targets, classify static and meaningful states in playback order, expand every reveal into mapped animation-free slides, and map each divider and generated state. |
| Full batch structure and acceptance | The 92-slide native WIP is a static baseline at revision `MMdHUtNxe-uXjg`, titled exactly `CS408 Batch 2 - WIP - needs fixes`. Round 71 is stale for Round 72's output 74/84 writes. Full page-by-page review, generated-state structure, native note readback, and the final map remain open. | Keep this root deck in place. Expand and map all meaningful build states, read back order and objects, export after the current repair set, inspect every page, validate the local package/map, and accept only when every gate passes. |

Keep speaker-note text at 9 pt on every slide, including empty note bodies, and
verify only through native note metadata. Keep full-size PPTX/PDF/renders in
ignored `out/.build/`; keep the full working deck in the shared Drive root and
small pilots only in `Pilots`. Do not use shell or network downloaders for
Drive files. Continue until all 16 batches are converted, uploaded, and
verified; no reason is a good reason to stop early.
