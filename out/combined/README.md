# CS 408 combined slide collection

[Output index](../../README.md) · [Conversion runbook](SLIDE_CONVERSION.md) ·
[Google Drive access](GOOGLE_DRIVE_ACCESS.md) ·
[Pilot folder guide](google-slides-pilot/README.md)

**Drive 404 rule:** if any Drive/Slides request returns 404, double-check the exact ID against fresh metadata from the CS 408 project root or the canonical saved link, correct any copied-ID error, and retry a read before diagnosing access or connector failure. Keep making independent local progress while resolving it.

**Current checkpoint — 2026-12-02 20:06 EST Indianapolis time, Round 257 reviewed outputs 78–80.**

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 257 expanded Test Anatomy Keynote source order 27 / exact Fall PDF page 26 into outputs 78–80, three ordered cumulative paragraph states. Native order confirms editable slides r257o78, r257o79, and retained p28 at WIP pages 78, 79, and 80; the full WIP has 290 slides at revision je_Fbhs539Wopw. The title, body, blue rule, and picture remain editable, with the anatomy image behind an editable 0.80-alpha white wash. The first two states contain one and two paragraphs with no empty trailing bullet; all three have 9 pt notes. The fresh Google PDF has 290 pages, 8,050,311 bytes, SHA256 1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe; pages 78–80 passed focused comparison with exact Fall page 26 from slides/f26-pdfs/03-408st-Test-Anatomy.pdf (37 pages, SHA256 1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8). The source/build map has 290 contiguous live positions and 66 outputs still awaiting integration. Fresh project-root and WIP metadata are correct; native reads, writes, and export succeeded, with no 404. If a 404 recurs, verify the exact ID against its canonical link and fresh project-root metadata before diagnosing access. No Drive or LibreOffice permission is pending. At 20:06 Indianapolis time, python3 codex_usage.py read timed out opening Codex /status; percentages are unavailable, and 97%/100% is historical. Continue at output 81 / source order 28 / exact Fall PDF page 27. Full-batch page review, output 298 source-revision reconciliation, deckwide notes audit, exception log, and Batch 2 acceptance remain open.
Historical Round 237 local output 8 source candidate: [record](final-batches/batch-02-round237-output08-local-candidate.csv); output 8 was inserted and reviewed in Round 239.

Current Round 233 evidence and repair entry points: [ten-state build review](final-batches/batch-02-round233-test-anatomy-build-review.csv), [editable diagram path repair generator](repair_batch02_test_anatomy_slide4_diagram.py), [356-output map](final-batches/batch-02-expanded-slide-map.csv), and [active diagnostic](final-batches/batch-02-diagnostic.md).
Current Batch 2 repair entry points: [Round 256 static output 77 repair](repair_batch02_test_anatomy_static_slide26_visual.py) with [review map](final-batches/batch-02-round256-test-anatomy-slide26-review.csv); [Round 255 eight-state build and code repair](repair_batch02_test_anatomy_slide25_native.py) with [review map](final-batches/batch-02-round255-test-anatomy-slide25-review.csv); [Round 254 title fit](repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](repair_batch02_test_anatomy_slide24_bullet_colors.py), [bullet alignment](repair_batch02_test_anatomy_slide24_bullet_alignment.py), and [review map](final-batches/batch-02-round254-test-anatomy-slide24-review.csv); [Round 253 static headline repair](repair_batch02_test_anatomy_static_slide23_visual.py) and [review map](final-batches/batch-02-round253-test-anatomy-slide23-review.csv); [Round 252 seven-state native build/geometry repair](repair_batch02_test_anatomy_slide22_native.py) and [review map](final-batches/batch-02-round252-test-anatomy-slide22-review.csv); [Round 251 static source-slide visual repair](repair_batch02_test_anatomy_static_slide21_visual.py) and [review map](final-batches/batch-02-round251-test-anatomy-slide21-review.csv); [Round 250 static source-slide visual repair](repair_batch02_test_anatomy_static_slide20_visual.py) and [review map](final-batches/batch-02-round250-test-anatomy-slide20-review.csv); [Round 249 static-slide repair](repair_batch02_test_anatomy_static_slide19_visual.py) and [review map](final-batches/batch-02-round249-test-anatomy-slide19-review.csv); [Round 248 slide-18 build generator](repair_batch02_test_anatomy_slide18_native.py) and [review map](final-batches/batch-02-round248-test-anatomy-slide18-review.csv); [356-output map](final-batches/batch-02-expanded-slide-map.csv).

## Round 254 — Test Anatomy static source slide 24, output 68

Output 68 / native `p25` is Test Anatomy Keynote source order 24 / exact Fall PDF page 23. The source-node audit confirms zero build events, chunks, or transitions, so preserve one static state. The tracked [title fit](repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](repair_batch02_test_anatomy_slide24_bullet_colors.py), and [source-aligned bullet text](repair_batch02_test_anatomy_slide24_bullet_alignment.py) repair the existing WIP in place. The two-line headline overflow was corrected while preserving separate editable title, suffix, and superscript number. Source-green second-level bullets were rebuilt as five editable `#4D6600` circles; their text paragraphs have no list glyph and align at the source x=122.6 pt column. The primary Driver/Stub bullets remain native list paragraphs. The footer citation, body text, 3 component boxes, labels, and dashed arrows remain native; no slide image fallback was used.

Fresh native readback confirms 281 WIP slides at revision `eGpJyi6IoVLjAw`, output/page 68 is `p25`, the slide has 29 editable elements and zero image elements, and speaker notes are 9 pt. The fresh Google PDF has 281 pages, 8,037,237 bytes, SHA256 `b389cb68cf41907481ddadf987cddedba737ac9a58ae6d198408d341db2bf0c8`. The export helper saved the PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered page 68, then it was inspected against exact Fall PDF page 23 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). Title and subtitle one-line wraps, body line breaks and indents, bullet colors, citation, component boxes, labels, and dashed-arrow direction pass focused review. See the [review row](final-batches/batch-02-round254-test-anatomy-slide24-review.csv) and the [356-row source/build map](batch-02-expanded-slide-map.csv). The WIP has 281 ordered slides; 75 map rows still lack a live position. Continue at output 69 / source order 25 / exact Fall PDF page 24, with eight cumulative build states. Batch 2 remains unaccepted.

The source inventory contains 2,235 visible slides from 57 Spring-centered
candidate decks. It is the comparison baseline, not the final selection.
Content selection is closed for all 57 candidates: use Fall's complete source
wherever Fall covers a topic and include older material only as a complete
topic absent from Fall. Keep older material within a Fall-covered topic as
comparison/provenance evidence, not as isolated supplements. Final source/build
maps are being made batch by batch.
Keep durable scripts, manifests, maps, and compact QA reports in this folder.
Generated PPTX/PDF/render files belong under ignored `out/.build/`; older
round logs may record local artifact paths that are not present in a fresh
checkout. Full-batch native Google Slides decks belong in the shared Drive
root, and small live tests belong in `Pilots`.
For the newer reading and exercise sequence, see the
[Fall 2026 study guide](../../README.md#fall-2026-study-guide).

Current older-topic decisions and their evidence are recorded in the
[older-topic selection audit](older-topic-selection-audit.csv). The audit
records final whole-topic choices and exclusions. Six older-only slide units
are selected: the concurrency-testing lab introduction, Verified Distributed
Systems, Semantic/Latent Concurrency Bug Detection, Record and Replay,
Deterministic Execution, and Static Testing Tools. Conversion and source/build
mapping remain to be completed in their assigned batches.

## Current final-batch status — 2026-12-02 17:32 Indianapolis time (EST), Round 253 reviewed output 67

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 253 repaired and reviewed output 67 / native `p24` for Test Anatomy source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero chunks, and no transition, so this remains one complete static state. A fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered from the connected PDF after the helper stopped during full-deck rasterization, then compared with the exact source. Native title `p24_i498` is editable 36 pt Source Sans Pro with “Doubles” bold and blue; poster `p24_i497` remains an editable picture. Removing the import-only blank paragraph/bullet indent and widening the transparent text box restores the source three-line wrap. Notes read 9 pt. WIP `[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit)` has 281 ordered slides at revision `lCLL2S5MClSgyw`; the 356-row live map has 281 unique contiguous positions and 75 unmapped outputs. At 17:29 Indianapolis time, a fresh WIP metadata read and project-root listing both succeeded and confirmed the canonical WIP ID/title and STATUS document; no current Drive connection errors or 404s were observed. If a future call returns 404, verify its exact ID against fresh project-root metadata or the canonical link, correct copied-ID errors, and retry a read before diagnosing access. No Drive or LibreOffice permission is pending. `python3 codex_usage.py read` timed out at 17:26 Indianapolis time while opening Codex `/status`, so current usage percentages are unavailable; 97%/100% is historical. Continue at output 68 / source order 24 / exact Fall PDF page 23. Full-batch review, output 298 source-revision discrepancy, deckwide note audit, exception log, and Batch 2 acceptance remain open.
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 252 integrated outputs 60–66 / native `r252o60`–`r252o65`, `p23` for Test Anatomy source order 22 / exact Fall PDF page 21. Seven ordered cumulative states show the central arrow first, then the three right-side list paragraphs, then the three left-side paragraphs. A fresh Google PDF has 281 pages, 8,093,493 bytes, SHA256 `83176b49e911e5254184d6c23822fff14198fc872c9348f0f36dd932bed532ff`; pages 60–66 were locally rendered from the connected PDF after the Slides helper stopped during full-deck rasterization, and all seven were compared with exact Fall page 21. Native editable title/body/list/arrow/rule and image wash are retained; widened editable text boxes keep “Easier fault isolation” and “No false negatives” on one line. Notes read 9 pt on all seven states. WIP `[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit)` has 281 ordered slides at revision `RQiPY6Q2Y7_XrA`; the live map has 281 unique contiguous positions and 75 of 356 outputs remain unmapped. A project-root listing, Slides read, and Docs read all succeeded; no current Drive connection errors or 404s were observed. If a later request returns 404, verify the exact ID against fresh project-root metadata or the canonical saved link, correct it, and retry a read before diagnosing access. No Drive or LibreOffice permission is pending. `python3 codex_usage.py read` timed out at 17:06 Indianapolis time while reading Codex `/status`; current usage percentages are unavailable and 97%/100% remains historical. Continue at output 67 / source order 23 / exact Fall PDF page 22. Full-batch review, output 298 source-revision discrepancy, deckwide note audit, exception log, and Batch 2 acceptance remain open.
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 247 inserted outputs 47–50 as cumulative states 1/5–4/5 and retained native p18 at output 51 as 5/5; pages 47–51 were reviewed against exact Fall Test Anatomy PDF page 16. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 271 ordered slides at revision `K7t2tXo2KwBuUA`. The fresh Google PDF has 271 pages, 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`; pages 47–51 are visually reviewed, notes read at 9 pt, and source objects remain editable. The helper stopped bulk rendering after 58 PNGs, but all five target page images were produced and inspected. Native readback confirms their order. The map now has 271 unique, contiguous live positions; 85 of 356 output rows still lack live WIP positions. Round 247 also corrected output 9 / p4 from a duplicate page-8 assignment to page 9, based on fresh native order readback. No Drive or LibreOffice permission is pending; the sandbox usage run failed at 14:47 while loading Codex `/status`, and the platform-escalated retry at 14:58 timed out; current percentages are unavailable (last successful 97%/100% is historical). Recent canonical Drive reads, writes, and exports succeeded; no recent request returned 404. Continue at output 52. Full-batch review, output 298 exact-source comparison, notes audit, exceptions, and acceptance remain open.

The [Round 192 review map](final-batches/batch-02-round192-slide26-review.csv), [native repair generator](repair_batch02_inputspace_slide26_native.py), [Round 191 review map](final-batches/batch-02-round191-slide25-review.csv), and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) preserve current repair evidence.

### Historical Round 167 focused review — outputs 340–347

Outputs 340–347 / exact Fall page 50 / Keynote slide 55 passed focused review.
The map and review record preserve each source/build state, WIP position,
native ID, editable objects, notes, and visual evidence. Editable
text/shapes/arrows remain native; only a four-glyph AppleSymbols group is an
image fallback. The Fall PDF omits connector arrows that the later Keynote
build encodes; the visual source/build delta is documented. Use the current
Round 185 checkpoint and [active diagnostic](final-batches/batch-02-diagnostic.md)
for live status.

The dated pilot and integration notes below are historical checkpoints. Use
the Round 185 checkpoint above, the active diagnostic, and [plan](../PLAN.md).


## Test the editable import first

The Round 4 PPTX is the historical full Part 1 comparison baseline; its local
PPTX/PDF artifacts may be absent from a fresh checkout. The recorded Google
export had 260 pages. Rounds 5–11 tested targeted repairs in smaller native
decks. Round 11 revision 4 is the latest label-fit repair:
Round 11 PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round11-rev4.pptx`; may be absent from this checkout),
with its Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round11-rev4-google.pdf`; may be absent from this checkout)
and [three-page map](google-slides-pilot/cs408-conversion-pilot-round11-rev4-map.csv).
It repairs the split `Program Text`, `CFG`, `true`, and `false` labels on
combined slides 115–116 while preserving their original fonts and editable
objects. Slide 114 is an unchanged control and matches the Round 4 Google
export pixel for pixel at 120 dpi. The [native Google deck](https://docs.google.com/presentation/d/1iov7hGZMI1BnyVNWcwwvG-XxcslA4qJCMzatqMORMSA/edit)
has the three mapped slides in order. The
[conversion runbook](SLIDE_CONVERSION.md#round-11--cfg-label-fit-with-original-fonts)
records the revisions, local font-substitution caveat, repair rule, API
readback, and remaining work.

Round 16 completed its diagnostic `.key` repair pilot. Google readback confirms
38 ordered native slides, editable objects, and notes on every page. All 38
pages have close visual review; the final 38-page Google PDF is 5,101,352
bytes and is saved with refreshed contact sheets, the page map, and a slide
25 comparison. Repairs preserve native content except for diagram-only image
patches on slides 4–5. The local audit passes package/order/PDF/text checks
and confirms slide 6 is unchanged against the Round 15 baseline. The September
PDF predates the October Keynote revision; newer content on slides 6 and 21 is
kept. See the
[Round 15 baseline](SLIDE_CONVERSION.md#round-15--fall-test-anatomy-linux-keynote-diagnostic),
[Round 16 review](SLIDE_CONVERSION.md#round-16--test-anatomy-repairs-and-google-review-complete),
and [PDF coverage audit](SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

Round 14 is the latest older-topic conversion pilot: it imports the complete
28-slide archived concurrency-testing lab introduction. The [native deck](https://docs.google.com/presentation/d/1tAObwDTGc_EJ6aD4nXIceRTPjc3vF63hOPDdxFdZ0WE/edit),
[Google PDF and contact sheets](google-slides-pilot/cs408-concurrency-lab-intro-round14-review/),
and [slide map](google-slides-pilot/cs408-concurrency-lab-intro-round14-map.csv)
record the result. Google readback found 28 slides in order; all 28 rendered
pages were visually reviewed against a diagnostic render of the source PPTX.
The source has no speaker-note parts or timed animation. It is an older
supplemental topic, separate from the current Fall fuzzing project. Content
review found the screenshots on slides 4–6 still show a `CS503 Spring 2021`
context; update or clearly label them as archival in the final selected copy.

Round 13 remains the latest Fall source-selection/conversion pilot: it imports the
complete Fall Lab 1 tutorial (40 source slides) into a 62-slide native Google
deck. The [native presentation](https://docs.google.com/presentation/d/1wHRFaaLfwfrOnY_fKJbG69xQf9x0Yql47D6ZFCoZb7g/edit),
PPTX (recorded local artifact: `google-slides-pilot/cs408-fall-project-1-pilot-round13.pptx`; may be absent from this checkout),
62-page Google PDF (recorded local artifact: `google-slides-pilot/cs408-fall-project-1-round13-review/presentation.pdf`; may be absent from this checkout),
[source/build map](google-slides-pilot/cs408-fall-project-1-pilot-round13-map.csv),
and [builder](google-slides-pilot/build_fall_lab1_pilot_round13.py) are kept
in the pilot folder. Native readback confirmed 62 ordered slides. Speaker
notes were cloned in the local package and read back from one static slide and
one expanded-state slide. All 62 Google-rendered pages were inspected. The
map expands 8/6/11 paragraph-reveal states and identifies the separate AFL
screenshot zoom sequence on source slides 35–36. Slide 2 follows the Fall
handout's Oct 30 date; the syllabus table says Nov 3, so retain that conflict
for resolution before final integration.

Round 12 revision 2 remains a technical conversion pilot: it reconstructs
four older Test Case Minimization pages (combined slides 840–843) as editable
text and equations. These pages are not selected for final content because
Fall supplies the complete topic. Its PPTX (recorded local artifact: `google-slides-pilot/cs408-tcm-supplement-round12-rev2.pptx`; may be absent from this checkout),
Google PDF (recorded local artifact: `google-slides-pilot/cs408-tcm-supplement-round12-rev2-google.pdf`; may be absent from this checkout),
[page map](google-slides-pilot/cs408-tcm-supplement-round12-rev2-map.csv),
[builder](google-slides-pilot/rebuild_tcm_supplement_round12.py), and
[native Google deck](https://docs.google.com/presentation/d/1QBFgfPtlkF_UIgBuuiFzmf12lk3Kg3CJ8GheASBtBdM/edit)
are documented in the [Round 12 log](SLIDE_CONVERSION.md#round-12--editable-test-case-minimization-supplement).
Readback confirmed four slides with native shape text and no images. The PDF
review caught and fixed missing Unicode letter subscripts before acceptance.

Native text edit/readback has been verified on a disposable Round 10 copy and
on the requested Round 4 deck. A reversible line-position edit/readback also
passed on a disposable copy of Round 11 revision 4; Google's line-style
update was rejected for that imported arrow. These results are object- and
operation-specific. See the Google Drive guide's records for
[text edits](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits) and
[native vector edits](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).

Run the [local pilot audit script](google-slides-pilot/audit_conversion_pilot.py)
after each round. It verifies ZIP relationships, map/order agreement, control
XML, PDF page counts, requested text, and optional baseline pixel equality.
It is local-only; manually inspect every repaired slide in the Google PDF.

The Part 2 scale pilot contains combined slides 261–492 in order. The
[rev3 native Google deck](https://docs.google.com/presentation/d/1OTrLWNKqwFOokESPsZuoBoqWI6Qjm-7IxiSmsa0f50I/edit)
passed 232-slide order readback. Its Google PDF (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3-google.pdf`; may be absent from this checkout)
was exported and materialized without curl; page-by-page comparison shows
only the intended repairs on local slides 214 and 216 differ from rev2.
Their editable text shapes now restore the source's translucent white panels.
The [rev3 map](google-slides-pilot/cs408-editable-part-02-scale-rev3-map.csv)
and [visual-diff report](google-slides-pilot/cs408-editable-part-02-scale-rev3-visual-diff.csv)
are preserved with the pilot. See the
[Drive transfer guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf)
for the no-curl method. This and all other pilot decks live in the Drive
`Pilots` subfolder; final batch decks belong at the shared folder root. See
the [pilot folder guide](google-slides-pilot/README.md).

The [first pilot's slide map](google-slides-pilot/slide-map.csv) identifies
the original 16 selected pages and their lecture sources. The runbook
records where the user inserted a slide in Round 1 and the page maps for
later pilots. Round 9's [map](google-slides-pilot/cs408-conversion-pilot-round9-map.csv)
identifies its two controls and four repaired diagrams. Use those maps
whenever the Google export has a different slide range from the collection.
Round 10's original three-page map applies to revision 2; its
[revision 6 map](google-slides-pilot/cs408-conversion-pilot-round10-rev6-map.csv)
adds slide 153 as the unchanged control. Round 11 revision 4's map covers
slides 114–116; earlier revision maps remain beside their diagnostic PPTX and
PDFs. Use the map for the exact revision being inspected.

## Map a slide to its source and artifacts

1. Use the combined slide number as the stable reference. One-based page
   230 of the combined PDF (recorded local artifact: `cs408-all-slides.pdf`; may be absent from this checkout) is combined slide 230.
   In a pilot with gaps, look up the combined number in that round's
   ordered page map before comparing renders.
2. Find the row with `first_slide <= number <= last_slide` in
   [sources.csv](sources.csv) or [sources.json](sources.json). The position
   within the visible source deck is `number - first_slide + 1`.
   Use that position to look up the saved build in `visible_indices`
   when present. The corresponding `original_pdf_page_flags` value
   indicates whether the combined page reused the paired PDF's original
   export. Open the matching reference slide to confirm the build,
   especially if the combined PDF already shows an issue.
3. For a legacy combined-slide mapping, find the parent part in the
   [editable manifest](editable-parts-manifest.json). The Round 4 PPTX is the
   old Part 1 comparison baseline; it is not the current Batch 1 candidate.
   For the 16-batch project, use
   [BATCH_BOUNDARIES.md](BATCH_BOUNDARIES.md) and
   [final-batches/README.md](final-batches/README.md). Keep temporary local
   batch PPTX candidates and renders in ignored `out/.build/batch-NN/`;
   persistent scripts, maps, and repair rules belong in Git. The full native
   WIP or accepted batch deck belongs in the shared Google Drive root above
   `Pilots`.

From the repository root, the following lookup returns the original
source and batch for combined slide 230.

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

Keep each pilot's PPTX, available local render, Google PDF, and page map together.
Rounds 5–7 use the stem `cs408-conversion-pilot-roundN` with the PDF
suffixes `-linux.pdf` and `-google.pdf`. Keep older filenames as written
in the logs so their links resolve. Round 8 keeps both the first Google
render, which exposed two repair issues, and the corrected `-rev2` files.
Its [page map](google-slides-pilot/cs408-conversion-pilot-round8-map.csv)
applies to both revisions. Round 9 retains its first failing import and the
revised `-rev4` PPTX and Google PDF. Its page map applies to every revision.
Round 10 keeps maps for its three-page diagnostic and the final four-page
revision because the control selection changed. The
[rebuild script](google-slides-pilot/rebuild_conversion_pilots.py) reproduces
the selected slides and prints their combined numbers in order.
Use the [conversion and comparison instructions](SLIDE_CONVERSION.md)
when adding a new test and the [Drive guide](GOOGLE_DRIVE_ACCESS.md)
to create its native deck and download its Google render.

## Available PowerPoints

- This `combined/` folder contains nine editable PowerPoints in course order,
  split at lecture boundaries. The [manifest](editable-parts-manifest.json)
  maps each file to its original slide range. These are the baseline batches,
  each with at most 275 slides. The Round 3 and Round 4 repairs are in their
  own Part 1 files under `google-slides-pilot/`, alongside the smaller
  tests for Rounds 5–11. Each existing boundary falls after a complete source
  deck; future upload blocks must also keep complete topics together, so the
  final block sizes may differ from these baseline files.
- The full editable PowerPoint (recorded local artifact: `cs408-all-slides-editable.pptx`; may be absent from this checkout) contains
  the same 2,235 slides in one file.
  Text and shapes from Keynote are editable. The three PDF-supplied decks use
  page images. The combined file is about 87 MB, but each smaller batch is
  easier to check and retry.
- The image-based Part 1 (recorded local artifact: `cs408-google-slides-part-1.pptx`; may be absent from this checkout) and
  Part 2 (recorded local artifact: `cs408-google-slides-part-2.pptx`; may be absent from this checkout) use a single image per slide. Import them
  separately if the task calls for the image-based edition. For editable
  conversion, use the runbook's object-level repair and fallback process.
  [The image-based manifest](import-parts.json) records the ranges and sizes. The
  single image-based `cs408-all-slides.pptx` is about 117 MB, above Google's
  [100 MB conversion limit](https://support.google.com/drive/answer/37603?hl=en).
- The combined PDF (recorded local artifact: `cs408-all-slides.pdf`; may be absent from this checkout) is the full visual reference
  with 57 deck bookmarks. The source manifests above record the
  corresponding files and slide ranges.

Google's [PowerPoint-to-Slides guide](https://support.google.com/docs/answer/9310378)
describes importing and converting PowerPoint files.

## Source selection and conversion

Use the newest available version of each topic as the primary source. Apply a
whole-topic rule: use the complete Fall source for every topic Fall covers,
and add a complete older topic only when Fall does not cover it. Do not append
isolated older slides, examples, criteria, or case studies to a Fall-covered
topic. Record older sources in the crosswalk as provenance and comparison
evidence. Content selection is complete; do not redo it. The current 2,235-
slide map is Spring-centered, but the 57-row audit records final use/exclude
decisions. The initial pass maps all 57 candidate deck entries to Fall sources
in the
[source-deck topic audit](source-deck-topic-audit.csv): 44 by exact basename,
12 by topic/renumbering, and the remaining 43-page Spring Lab 2 tutorial to
Fall Lab 1 plus Fall fuzzing sources. The Fall Lab 1 tutorial is now imported
and visually reviewed; its expanded builds, notes, and screenshot zoom are
mapped in the Round 13 source map. Treat the Spring tutorial as superseded and
comparison-only. The older syntax-based-testing decks (combined slides
1222–1318) are now excluded after review: Fall Fuzzing and Mutation Testing
cover their main grammar and program-mutation lessons; older grammar-coverage
criteria are isolated additions. The source-deck audit now records use/exclude
outcomes for all 57 entries. It selects the latest available Final Review
deck with Fall-syllabus repairs; includes full older Verified Distributed
Systems and Semantic/Latent Concurrency Bug Detection units; and excludes the
older mixed Regression/Integration and Fall 2025 Review decks whole. Exact
source/build maps and conversion remain open. The separate
[older-topic selection audit](older-topic-selection-audit.csv) now records
candidate complete older units and their current decisions; Round 14 tested
the concurrency-testing lab introduction as a complete 28-slide import.
Record/replay, deterministic execution, static-testing tools, verified
distributed systems, semantic/latent concurrency-bug detection, and the
archived concurrency lab are selected as complete older-only units. The Fall
Final Review still needs its May 8 and HW3–5 administrative details replaced
using the current syllabus. The mixed Regression/Integration deck and its
17-page `Integration Testing Bad` draft are excluded in favor of the complete
Fall Test Anatomy and Regression Testing sources. The reproducible first-pass mapper is
[audit_source_deck_topics.py](audit_source_deck_topics.py).
The initial pass
identifies Fall-specific changes to Introduction policies, grading, schedule,
and learning objectives. The Spring Keynote source has the incorrect label
“Therac-35,” while its paired PDF page 27 scans Nancy Leveson's Therac-25
article; Fall's complete Introduction contains no Therac example. Omit the
isolated scan and generic casualty transition, keeping the mismatch as
provenance only. Older slides 29–34 are not added to Fall Fault/Error/Failure
or Regression Testing. Fall Test Anatomy is the complete selected source; do
not append the older 1979–1980 overview. Older slides 1831–1838 are JPL
LOC-1–LOC-6 coding-standard excerpts for Mars Science Laboratory flight
software, not Mars Climate Orbiter code; slides 1839–1840 show Clang/cppcheck.
Fall also has a current Static Analysis Keynote. The Fall
`22-408st-static-analysis.key` exists, but its PDF export is absent from the
20-PDF set; three agenda-slide variants still mention April 24 Project 2/HW5
deadlines. Replace them with Fall values (HW6: Dec 4 at 6 PM; Project 2: Dec
6). Export and inspect the complete Fall Static Analysis source; do not append
older examples individually. The candidate audit explicitly excludes row 24,
`03-408st-fault-error-failure`: it is an older Fall 2025 version superseded
by the complete Fall 2026 source in `02-408st-fault-error-failure.key` and
its PDF. See the
[Static Analysis review](SLIDE_CONVERSION.md#static-analysis-and-coding-standards-source-review).
Fault/Error/Failure adds an ordered program-state
modeling sequence in Fall PDF pages 31–62, then updated RIPR/revealability and
other builds through page 78; its older 2025 candidate section mostly repeats
material present in Fall 2026. The selected source decisions are recorded in
the [source-deck audit](source-deck-topic-audit.csv) and
[older-topic audit](older-topic-selection-audit.csv). Use the candidate
[Fall 2026 crosswalk](source-version-crosswalk.csv) for page-level provenance
and source mapping; slide/build reconciliation is still open. The 20
referenced PDFs (956 pages) are present in the current
checkout at `slides/f26-pdfs/`, because this branch is based on Fall 2026. The
matching Keynote decks are under `slides/`; 57 Keynote files are listed in
[fall-keynote-inventory.csv](fall-keynote-inventory.csv). The PDFs' validated
page counts and metadata are in
[fall-source-metadata.csv](fall-source-metadata.csv). If a future checkout
does not contain the source branch files directly, extract only the required
sources from the current Fall base with:

```sh
git archive --format=tar HEAD slides/f26-pdfs slides/01-408st-introduction.key | tar -xf - -C out/.build/fall-source
```

The [branch blob comparison](source-branch-diff-audit.csv), generated by
[audit_source_branch_diffs.py](audit_source_branch_diffs.py), compares each
candidate's recorded Spring source with its mapped Fall source at the two
branch tips. It found 36 byte-identical source pairs and 25 changed pairs
across 61 mapped paths. The four Fall sources mapped to the older Lab 2 PDF
are separate files, and the fuzzing topic maps to two Fall decks. Blob identity
is provenance evidence only: it does not establish topic equivalence, current
course relevance, or a keep/replace decision. Use the content crosswalk and
source review for those decisions.

The Fall Test Case Minimization PDF/Keynote is the primary lesson. A visual
review of all 49 Fall pages against the 52-page older PDF found four
consecutive older slides (source pages 38–41, combined slides 840–843) with a
useful formal model of edits and failing-input construction that Fall omits.
The equations have been visually checked for the conversion pilot. The pages
are not selected as an isolated supplement inside Fall's complete TCM topic.
The Spring branch has no old Keynote, so the pilot mapped each source PDF page
one-to-one to an editable static slide;
the old pages in the combined deck are raster images. Round 12 revision 2
reconstructs only the four selected older pages; it is not the full Fall
lecture conversion. The pilot demonstrated the editable reconstruction in
Google Slides: subscripted labels render legibly and each page is mapped
one-to-one. The older Spring Keynote remains unavailable, so notes and
animation build states cannot be recovered from the older PDF. The rest of
the old deck is superseded or duplicated. See the
[crosswalk](source-version-crosswalk.csv) and
[runbook findings](SLIDE_CONVERSION.md#test-case-minimization-source-review)
and [Round 12 conversion log](SLIDE_CONVERSION.md#round-12--editable-test-case-minimization-supplement).

The older symbolic-execution candidate includes three additional Keynotes
whose combined slides cross topic boundaries. Their 1545–1660 span is not all
symbolic execution: pages 1545–1559 cover logic/CACC, 1560–1589 and 1617–1620
cover symbolic execution, 1590–1616 and 1621–1645 cover concolic execution,
and 1646–1660 contain a MultiNyx hypervisor case study. These ranges have
been corrected in the [crosswalk](source-version-crosswalk.csv). Since Fall
covers both topics, these older candidate sections are comparison/provenance
only and are not selected. See the
[runbook review](SLIDE_CONVERSION.md#symbolic-execution-and-concolic-source-review).

The older ISP material contains Multiple Base Choice Coverage (slides
1889–1890) and an Iterator characteristics/test-generation exercise (slides
1896–1916), but these are isolated additions inside the Fall-covered topic.
They are comparison/provenance only and are not selected. The broad old
range also contains JPL coding-standard and Clang/cppcheck material before ISP
actually begins at 1841. See the
[corrected crosswalk](source-version-crosswalk.csv) and
[detailed review](SLIDE_CONVERSION.md#input-space-partitioning-source-review).

Use the slide-level source maps below to preserve provenance, and check the
current syllabus and course order when placing complete older topics absent
from Fall. Do not switch branches just to inspect Fall sources; the archive
command keeps the working branch intact.

**Source-version rule:** use the complete Fall source wherever Fall covers a
topic. When an exact-revision Fall PDF exists, use it for page-by-page visual
comparison; use the Keynote for editable objects, notes, visibility, and
build order. Not every selected Fall Keynote has a paired PDF, and Test
Anatomy's available PDF predates its latest Keynote revision. Check the
[PDF coverage audit](SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits)
before assuming a pair is complete or current. Use older PDFs and
Spring-centered Keynote/PPTX sources only as revision-checked reconstruction
references; they must not override newer Fall content. Compare each page and
meaningful build state for source QA, but select older material only as a
complete topic when Fall does not cover it. The 17-page `Integration Testing Bad` draft has been compared and excluded whole:
Fall Test Anatomy pages 32–34 mark the traditional strategies as old/broken,
and pages 35–36 replace them with explicit contracts.

For reproducible page-level triage, see the [Fall-to-current report](fall-current-text-overlap.csv),
the [current-to-Fall report](current-fall-text-overlap.csv), and the
[per-topic summary](fall-topic-overlap-summary.csv), generated by
[audit_fall_text_overlap.py](audit_fall_text_overlap.py). These lexical
matches identify candidates for review; they do not decide whether a page is
equivalent, superseded, unique, or image-only. The [conversion runbook](SLIDE_CONVERSION.md#fall-2026-source-audit-and-first-text-crosswalk)
records the command and current findings.

The Spring-centered candidate's source inventory uses save/export dates
embedded inside the Keynote archives and PDF metadata; PDF UTC dates were
converted to the local time zone. Those dates describe that candidate only
and do not supersede the later Fall 2026 PDF exports. Modern Keynote slide
order and skip flags were read directly from the IWA archives; the flags match
the existing PDF slide counts for the corresponding unchanged decks.

Within this Spring-centered candidate set, the latest saved Keynote supplies
each deck, except symbolic execution (`17`), whose March 26 PDF is newer and
more complete than its March 18 Keynote.
Test-case minimization (`20`) and the lab tutorial are supplied only as PDFs.
The older 37-page structural-coverage PDF in the top-level directory is
superseded by the later version in `pdfs/` and its current Keynote.

The 398 slides marked skipped in Keynote were excluded from the combined
collection. These include archived material and unused template slides.
The original files are unchanged. A separate editable build-state conversion
may produce more than 2,235 output slides when meaningful animation states are
expanded.

Keynote was converted with LibreOffice, retaining editable text, shapes, and
available speaker notes. Font names were normalized and available open fonts
were used to reduce text wrapping. Original Apple-exported PDF pages were
reused where the corresponding Keynote slide predates that export and its
text, including code operators, matches. Other pages were rendered from the
selected Keynote slides. Third-party conversion can change typography and
some diagram formatting; these files are not a native Apple Keynote export.
The source PDFs and image-based PowerPoint parts flatten animation builds.
For the editable conversion, meaningful instructional build states should
become sequential static slides in original build order, with a map from each
output page to its source slide and build state. Keep the resulting sequence
inside its complete source deck and topic.

The first checked example is combined slides 205–206 from
`06-408st-concurrency.key`: the Round 4 Google PDF preserves the first comic
panel followed by the completed comic. The paired static PDF repeats the
completed comic, so it cannot validate this animation order. See the detailed
[build audit](SLIDE_CONVERSION.md#animationbuild-audit-combined-slides-205206).

The two image-based import parts render the final PDF, using slide images up
to 1,100 pixels wide and extracted slide text in the speaker notes. The lab's
widescreen pages are centered without distortion on the 4:3 PowerPoint canvas.
The PDF retains its original page dimensions and vector text where available.

## Current status and batch order

The source-selection gate and all 16 conceptual boundaries are complete. Batch
1 is accepted. Its same native Google Slides deck remains in the shared Drive
root as [CS408 Batch 1 - accepted - 272 slides (Round
57)](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit),
with 272 slides in candidate order at revision `LKa7qE7SnaYQHQ`. The user
confirmed schedule object `p26` at output 29 is fine; it remains unchanged.
The latest Google PDF is 272 pages, 8,082,562 bytes, SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`.

Round 56b visually inspected all 272 mapped output pages across 34 contact
sheets against the exact Fall PDFs and decoded build order. No new visual
defect was found. Rounds 54–56 closed the focused output 224–225, 240–246,
165, and 166–192 follow-up. The page-by-page statuses are in the
[Round 56b review record](final-batches/batch-01-round56b-full-page-review.csv)
and the current-review column of the
[272-row source/build map](final-batches/batch-01-round39-expanded-map.csv).
Intermediate animation states are checked against decoded Keynote order when
the exact Fall PDF shows only the final state. The user confirmed the schedule
slide is fine, so no exception remains; see the [Batch 1 acceptance
record](final-batches/batch-01-acceptance.md).

This is a historical checkpoint: the WIP then had 202 slides at revision `pM0riyLU2eCeGg`, and Round 179 reviewed output 209. The 147-slide Round 165 and 151-slide Round 166 snapshots below are historical too. Outputs 210–211 have since passed focused Round 180 review. Use the current status at the top and the active queue in `out/PLAN.md`; the historical next pointer to output 225 is superseded. Output 298's exact-revision reference, full-deck review, deckwide note audit, map/order validation, and Batch 2 gate remain open. See the [current Batch 2 diagnostic](final-batches/batch-02-diagnostic.md) and [plan](../PLAN.md).

## Verification

The dated Batch 2 records below are historical checkpoints. Use the current status at the top and the linked active plan/diagnostic for the current WIP state and next steps.

### Historical Batch 2 checkpoint — 2026-11-30 07:06 Indianapolis time (Round 118; superseded by Round 152)

The existing native Batch 2 WIP is still the 92-slide project-root deck
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, last verified at revision
`l-oeZoiXRn3Mfg`. Round 74 remains the latest full Google PDF at that revision:
92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`.

At that checkpoint, the Round 118 local candidate had 356 ordered slides: 308 source-build states,
46 other source-slide rows, and two dividers. All 17 Test Anatomy builds are
classified (15 expansions / 83 states and two static builds). All 38 selected,
unskipped Input Space builds are classified (29 expansions / 225 states and
nine static builds); source order 35 is skipped and excluded. The 85 Test
Anatomy and 238 selected Input Space build targets all resolve. All 356 notes
carry 9 pt metadata.

Input Space slide 8 has three ordered states at outputs 167–169, with portrait
and text reveals mapped to editable objects 433, 431, and 432. Slide 22 remains
ten states at outputs 215–224, with editable partition lines 806–808. Source
slide 32's movie-start event maps to one static poster composite because there
is no playable movie asset. The local PPTX repair restores 312 cells across 21
editable tables. A nine-slide
[Google pilot](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit)
contains the divider and all eight ordered Input Space slide 17 states. It uses
the exact clipped portrait from Fall PDF page 17 and keeps the table, text, and
code editable. Native readback at revision `1pLsxVTH4MD9DQ` confirms Source Sans
Pro styling, preserved bold/underline runs, a 4×5 table, a 920 pt body width,
and 9 pt notes. The Key Idea is 36 pt; a fresh Google PDF after that change
matches the source's three-line wrap on page 17. The PDF has nine pages, is
139,266 bytes, and has SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`.
Pilot metadata confirms it is in `Pilots`; neither the pilot nor local
candidate replaces the existing 92-slide project-root WIP. Round 74 remains
the latest full-batch Google PDF. No full-batch WIP write or fresh full export
occurred in Round 98. The slide-17, slide-11/15, and Test Anatomy slide-4 pilot states have been inspected. Round 97 confirms 19 editable tables with 216
populated cells in Source Sans Pro 28 pt while preserving the source table
grid. Review all 356 candidate slides, reconcile into the same WIP, read back
native order and objects, export and inspect a fresh full Google PDF page by
page, and complete the full acceptance gate before Batch 3. See the [current
plan](../PLAN.md), [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md),
and [Round 98 runbook entry](SLIDE_CONVERSION.md#round-98--test-anatomy-source-slide-4-prompt-overlap-repair).

Round 112 reviews outputs 170–178 / Input Space slide 9. The tracked repair
restores editable arrow paths 438 and 443 in the direction that points from
the callout boxes to “Choose” and “block,” matching exact Fall PDF page 9.
Native readback confirms the nine-slide order, editable arrows, and 9 pt notes;
the fresh Google PDF has nine pages and SHA256
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. This is
pilot evidence; carry it into the full candidate/WIP. See the [R112 script](repair_batch02_inputspace_slide09_build_arrows.py)
and [review map](final-batches/batch-02-round112-slide09-review.csv). Round 113
has since reviewed output 179 / Input Space slide 10.

Round 113 reviews output 179 / Input Space slide 10. It preserves the source's
intentionally overlapping Key Idea banner and keeps the text editable. Native
Source Sans Pro 32 pt restores the exact three-line wrap with bold, underline,
and color emphasis preserved; the one-page Google PDF matches exact Fall page
10 and native notes read back at 9 pt. The final PDF is 61,506 bytes; SHA256
`310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`. This is
pilot evidence was integrated into the full WIP and superseded by Round 175.
See the [R113 request generator](repair_batch02_inputspace_slide10_keyidea.py),
[R113 pilot review map](final-batches/batch-02-round113-slide10-review.csv),
and [R175 full-WIP review map](final-batches/batch-02-round175-slide10-review.csv).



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
and crossed table remain editable. At that pilot checkpoint, full-WIP
integration and full-export review remained open; Round 180 later integrated
outputs 210–211 and reviewed the fresh full export. See the [R117 review
map](final-batches/batch-02-round117-slide15-review.csv) and the current
Round 184 checkpoint above.



Round 118 verifies outputs 212–216 / Input Space slide 16 in a five-page Google pilot against exact Fall PDF page 16. The editable Key Idea panel and text appear only in the final state; Source Sans Pro 36 pt restores the exact three-line wrap while preserving mixed emphasis. The PDF has 283,754 bytes and SHA256 `73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. This is historical pilot evidence, not the current integration state: outputs 180–231 have since been integrated, and outputs 226–231 passed focused full-WIP review in Round 184. Continue at output 232 / WIP page 114 / Fall PDF page 20; the full Batch 2 acceptance review remains open.

Round 104 repairs expanded output 109 / Input Space source slide 1. The editable
title panel and source Bebas Neue 97 pt title are layered above the photo and
gradient. A small exact-source crop restores the text-free left photo region
between panels. The one-slide Google pilot's fresh PDF is 462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`; it was
visually inspected against exact Fall PDF page 1. No R104 write to the full WIP
has occurred. See the
[R104 repair script](repair_batch02_inputspace_cover.py) and
[output review map](final-batches/batch-02-round104-cover-review.csv).

Round 105 reviewed Input Space slide 3's 51 cumulative states at expanded
outputs 111–161. The final-state Google pilot exposed an import-specific font
substitution on its seven editable Source Sans Pro legend labels. A native
Source Sans Pro 14 pt repair fixed all three wraps; the fresh Google PDF is
91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`, and was
visually checked against exact Fall page 3. Apply the same seven style updates
to all 51 states after full-WIP reconciliation. See the
[Round 105 review map](final-batches/batch-02-round105-slide03-review.csv).

Round 106 removes four whitespace-only agenda paragraphs from output 162 / Input
Space slide 4. The six visible paragraphs remain editable. Native readback of
the fixed one-slide pilot confirms no empty paragraphs; its one-page Google PDF
(38,206 bytes, SHA256
`d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`) matches
exact Fall page 4. Apply the tracked repair during full-candidate rebuild and
verify output 162 in the full Google export. See the [repair
script](repair_batch02_inputspace_slide04_empty_bullets.py) and [R106 review
map](final-batches/batch-02-round106-slide04-review.csv).

The editable decks now use one notes master per file. The repair preserved all
2,235 slide XML parts, 805 note pages, and 694 images byte for byte. The
image-based decks now declare their existing notes master in the presentation
XML. ZIP integrity, internal relationships, slide order, and the import
sizes were checked after repair.

LibreOffice rendered the 16-slide pilot and the 275-slide third editable batch.
In the pilot, the photo backgrounds and image-only pages rendered, while some
editable titles wrapped differently and some code or diagram elements shifted.
For example, compare pilot slides 7 and 12 with the reference. Linux font
substitution can account for some of these differences. Rounds 1 and 2 kept
all 16 original pilot slides in order. Rounds 3 and 4 each kept all 260
slides in Part 1 in order. Rounds 5–11 completed connector imports and PDF
exports on small, source-mapped test decks. Round 9 revision 4 verified
editable CFG arrows and matched both unchanged controls pixel for pixel.
Round 10 revision 6 verified a font-and-inset repair, moved subset symbols,
and matched its unchanged control pixel for pixel. It also surfaced empty
bullet paragraphs on control slide 153; they are preserved as an open repair
example. Round 11 revision 4 disabled wrapping and removed excess horizontal
insets on the affected CFG labels while retaining their original font sizes.
Its Google PDF control matches the Round 4 export pixel for pixel. A local
LibreOffice render substituted a wider font for Bebas Neue; use Google's PDF
to judge the import and do not reduce a font solely to compensate for that
local substitution. See the runbook for reusable rules and current open work.


Current Batch 2 work is recorded in the [Round 242 Test Anatomy slide 7 review map](final-batches/batch-02-round242-test-anatomy-slide7-review.csv), the [Round 242 native build generator](repair_batch02_test_anatomy_slide7_native.py), the [Round 241 source slide 5 review map](final-batches/batch-02-round241-test-anatomy-slide5-review.csv), the [Round 241 diagram repair generator](repair_batch02_test_anatomy_slide5_diagram.py), the [356-output source/build map](final-batches/batch-02-expanded-slide-map.csv), and the [active diagnostic](final-batches/batch-02-diagnostic.md). The canonical WIP has 258 pages at revision `1RuIjKjzYzw8oQ`; the map has 98 outputs without live positions. Outputs 22–28 are integrated and source-checked; next are outputs 31–35 before existing output 36. Drive calls on the canonical ID succeed.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
