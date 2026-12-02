# CS 408 slide conversion runbook

[Output index](../../README.md) · [Combined collection](README.md) ·
[Google Drive access](GOOGLE_DRIVE_ACCESS.md)

**Artifact placement:** durable scripts, maps, manifests, and compact evidence
belong in Git. Rebuildable PPTX/PDF/render files and transfer scratch belong in
ignored `out/.build/`. Round entries record the local paths used when evidence
was created; those generated files may be absent from a fresh checkout. After
recording a repair outcome and checksums in durable maps/runbooks, remove
disposable PNG renders/contact sheets from `.build`; retain repair/source PNGs
that an active script still consumes until they are regenerated or no longer
needed. Preserve source/build lessons and evidence in Git before cleanup.

Use this file as the handoff for an agent working on editable Google Slides
imports. The goal is a repeatable workflow for any slide in the collection,
including slides the pilots have never covered. Preserve content, order,
dimensions, and meaningful layout while keeping text, code, and ordinary
shapes editable. Update the roundtrip log after each test.

[Round 4](#round-4--checked) is the complete Part 1 comparison baseline.
[Round 16](#round-16--test-anatomy-repairs-and-google-review-complete) completed the
38-slide Test Anatomy diagnostic. [Round 23](#round-23--batch-1-introduction-page-12-ai-policy-build)
records a Batch 1 paragraph-build pilot; [Round 94](#round-94--batch-2-slide-17-source-matched-layout-repair-pilot)
records an earlier native build-state repair pilot for Batch 2 Input Space slide
17. The latest active Batch 2 page repair is [Round 185](#round-185--input-space-slide-20-output-232-focused-review-passed); [Round 184](#round-184--input-space-slide-19-outputs-226231-focused-review-passed) records the preceding focused review.
Rounds 30–34 record WIP visual repairs;
[Round 37](#round-37--complete-build-dispositions-and-local-repair-set)
records the completed build classifications; [Round 39](#round-39--source-page-24-and-page-61-repairs)
records the local candidate and repair set; [Round 45](#round-45--full-wip-final-order-write-and-readback)
records the completed native reorder; [Round 46](#round-46--native-speaker-notes-verification)
records the complete native 9 pt notes check; [Round 47](#round-47--full-wip-google-export-and-visual-scan)
records the historical first-pass scan; [Round 48](#round-48--visible-native-slides-comment-workflow)
records the verified method for visible slide-anchored comments; [Round 49](#round-49--full-wip-google-export-and-visual-scan)
records the pre-repair full-deck comparison; [Round 50](#round-50--native-wip-repairs-and-post-repair-google-export)
records the prior native repairs; [Round 51](#round-51--introduction-page-26-build-sequence-and-arrow-repair)
records the nine-state Introduction page 26 repair and fresh Google PDF;
[Round 52](#round-52--faulterror-page-65-build-mask-review-historical-superseded-by-round-53) records the
original page 65 mask defects; [Round 53](#round-53--faulterror-page-65-vector-layer-repair-historical-superseded-by-round-56b)
records their vector-layer repair, live WIP readback, fresh Google PDF, and
focused review. Round 58 records Batch 1 acceptance; Batch 2 is active. The
rounds below are evidence and historical checkpoints, not current blockers.
[Round 14](#round-14--older-concurrency-testing-lab-introduction) is the
latest older-topic import pilot; [Round 13](#round-13--fall-lab-1-fuzzing-source-and-build-mapping)
is the latest accepted Fall source-selection pilot.
[Round 12 revision 2](#round-12--editable-test-case-minimization-supplement)
is the previous math/editability pilot. Rounds 5–14 imported through the connector and
exported Google PDFs for local review. Native text editing/readback passed
on a disposable Round 10 copy and the requested Round 4 deck. A reversible
line-position edit/readback passed on a disposable Round 11 copy; a line
style update was rejected for its imported arrow. See the
[Google API records](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits) and
[vector edit record](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).
Use the [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md) for the
active source/build, repair, and acceptance work. The [Batch 1 diagnostic](final-batches/batch-01-diagnostic.md)
is a historical record; its acceptance status is final in the
[Batch 1 acceptance record](final-batches/batch-01-acceptance.md). The archived
[post-Round-16 snapshot](#open-work-after-round-16-superseded-by-round-17) is superseded by Round 17.

## Current conversion checkpoint — 2026-12-02 00:16 Indianapolis (America/Indiana/Indianapolis) (Round 185 focused review passed)

Batch 1 is accepted; Batch 2 remains active and unaccepted. The same project-root WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 219 ordered slides at revision `-JAQkk34rJcs7w`. Round 185 repaired output 232 / WIP page 114 / native slide `p60`, the single static state for Input Space slide 20 / exact Fall PDF page 20. Native title, prose, formula, and labels remain editable; six branches are native straight lines and the shallow source Bézier is represented by 24 editable line segments. The imported custom strokes are hidden, not deleted; the inaccurate Google preset curve was removed. Native readback confirms the 9 pt speaker note. The fresh Google PDF has 219 pages, 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`; page 114 passed focused 150 dpi source comparison. See the [Round 185 review map](final-batches/batch-02-round185-slide20-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Continue at output 233 / WIP page 115 / Fall page 21 / Keynote slide 21. Output 298's exact-revision reference, full-deck review, map/order validation, note audit, exceptions, and Batch 2 acceptance remain open.

## Batch 1 reusable conversion and repair method

Use this short route for every batch; the dated rounds below hold the detailed
evidence and exceptions. Keep working through all 16 accepted batches in order.
A failed command, pending approval, or missing reference does not end the
project: record the exact dependency in STATUS and continue independent work.
No reason is a good reason to stop before all 16 batches pass acceptance.

1. **Lock the complete source set and order.** Follow the completed source and
   older-topic audits. Use Fall 2026 wherever it covers a topic; add only the
   six selected complete older-only units. Keep each source deck, topic, and
   meaningful build sequence whole and ordered. Read available PDFs and verify
   revision differences before treating an older PDF as exact. Keep
   source-selection decisions out of batch conversion.
2. **Inventory source slides and builds before assembly.** Use the decoded
   Keynote show tree to distinguish skipped slides from active slides; map each
   active slide to its PDF page/candidate and inspect effect/build markers.
   Expand only content-bearing cumulative states. Keep static/All-at-Once
   slides as one output. Map every output to filename, source slide/page, and
   build state; add a generated divider row per deck. When a source PDF shows
   only the final animation state, verify intermediate states against decoded
   Keynote event order and visible cumulative progression.
   Distinguish animated build targets from static objects on that slide. A
   static panel or border may remain visible across every generated state,
   even when it overlaps underlying text; retain its source layer/order unless
   the source build map or exact reference proves it animates. Record such
   source-design limitations instead of inventing a build to hide them.
3. **Convert to editable PPTX, then assemble and validate locally.** On Linux,
   the successful `.key` path used LibreOffice with an explicit PPTX filter and
   isolated profile; default conversion and direct `.key`-to-PDF attempts
   failed. Treat that route as diagnostic until each source is repaired and
   checked against its best PDF. Use the tracked source maps, batch builder,
   build expander, and speaker-notes helper. Run package ZIP/relationship,
   slide count/order, map coverage, notes, and PDF-page checks before import.
   Local LibreOffice PDFs can mislead when fonts are absent; for Source Sans
   Pro and Bebas Neue, Google output is the authoritative visual check.
4. **Choose the least disruptive repair surface.** Repair the source PPTX and
   rebuild when source content, media, build states, slide order, or structure
   must change or survive reimport. Use native edits on the existing Google
   WIP for import-specific typography, object styling, or visual differences.
   After upload, do not reimport the full deck for each visual correction;
   keep one WIP in the project root and repair it in place. Rebuild only when
   source structure/order/content requires it. Use a revision-guarded Slides
   write based on fresh native metadata and object readback.
5. **Repair for editability before using images.** First correct font, text-box
   geometry, size, alignment, order, and object transforms. Keep titles, labels,
   code, ordinary shapes, and diagrams editable. If needed, replace only the
   individual broken object or diagram region with a source-derived image;
   preserve editable surrounding text and lines. Do not flatten a whole slide
   when a local region repair works. After `replaceImage`, read the new native
   intrinsic dimensions before calculating transforms. For transparency masks,
   use RGBA before writing alpha; an RGB output can turn the patch black.
6. **Apply the import lessons.** Generated divider labels need explicit
   DrawingML `a:prstGeom prst="rect"`; without it Google may import text boxes
   blank even when Arial exists. Style dividers with solid `#FFF2CC`, exact
   filename at centered 24 pt bold Arial, and centered following topic at
   28 pt regular Arial. PPTX table import may lose cell font size or vertical
   anchoring; set `a:tcPr anchor="ctr"`, verify native cell metadata, and use
   a native Google style repair when import maps Source Sans Pro to Arial. For
   SVG/page-derived build repairs, remove only later build layers; preserve
   overlapping static vectors. Restore the page 18 image asset before replacing
   a clean candidate if assembly omits it.
7. **Set notes and finish the batch gate.** Every slide, even one with no
   authored notes, gets a 9 pt speaker-note run. Preserve authored note text;
   verify note font through native metadata only and never inspect notes
   visually. For native verification, read each target with `get_slide`, find
   `slideProperties.notesPage.notesProperties.speakerNotesObjectId`, resolve
   that element in `notesPage.pageElements`, and inspect every text-run size.
   A compact `get_presentation` response may omit note-page details; that does
   not mean the connector cannot read them. A sample of a few slides does not
   establish a deckwide audit. Upload one full `WIP - needs fixes` deck directly to the project
   root. Keep Google calls serial with at least 5.5 seconds between calls.
   Read back native slide order and relevant objects, export one fresh Google
   PDF after a repair set, and inspect every page against the best source
   reference. Record maps, repairs, limits, links, PDF evidence, and acceptance
   date. Rename only after every gate passes, then begin the next batch.

**Small isolated API tests only:** use `Pilots` for uncertain operations such
as grouped child mapping, `deleteText`, table-row deletion, `replaceImage`, and
image creation. Never put a full batch there. For visible comments, the tested
method is native Slides `insertComment` using the slide page object ID; a Drive
file-level comment may not appear as a slide-anchored comment.

**Batch 1 accepted:** Round 58 accepted the 272-slide native deck on
2026-11-29 after the user confirmed output 29 / `p26` was fine. The same deck
was renamed in place to `CS408 Batch 1 - accepted - 272 slides (Round 57)`;
see the [acceptance record](final-batches/batch-01-acceptance.md). Batch 2 is
active. Do not stop at the completed Batch 1 milestone; finish all 16 batches.

## File-transfer invariant (current)

Never use `curl` or another shell/network client to download a Drive file or
connector-supplied signed URL. `include_base64: false` intentionally uses the
Drive `files.download` long-running operation and returns a user-scoped
`file_uri`; this response is not itself a local path. Google's direct
`files.export` response is limited to 10 MB, while `files.download` supports
Workspace export (including Slides PDF) through an operation that returns a
download URI. The >10 MB LRO handoff remains untested, but a standalone test
is not required. For PDFs below 10 MB, one bounded `include_base64: true`
compatibility fetch has been verified; write its bytes through the helper's
chunk receiver without printing them. Aim for small batch PDFs when whole
topic/deck boundaries allow; if an actual batch exceeds the direct export
limit, use the documented LRO or authenticated-browser fallback. Never split
a deck/topic to meet the cap. The final delivery target is 16 ordered
conceptual batches, roughly one lecture week each, cut only at complete
source-deck and topic boundaries. Native slide thumbnails are another visual
fallback if local materialization fails.
The current connector result and detailed recovery order are recorded in the
[Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

## Speaker-note size rule

Set speaker-note text to 9 pt on every slide in every batch, including slides
without authored notes. Preserve existing note content. In native Slides, add
one ordinary-space run to an empty notes body before `updateTextStyle`; this
gives the blank placeholder a real run that can carry 9 pt styling. In PPTX,
create a notes page with one whitespace run for each slide that lacks a notes
page. Native single-slide `get_slide` readback exposes
`slideProperties.notesPage.pageElements` and
`notesProperties.speakerNotesObjectId`; resolve the speaker-note body and
inspect its text-run sizes. Compact `get_presentation` reads may omit notes.
Verify size by native metadata only and never inspect notes visually. A
deckwide audit must cover every slide, including empty-note anchors. As of
Round 40, Batch 1's 142-slide WIP had 339 runs at 9 pt, including 66 blank-note
anchors.

## Convert and verify an unfamiliar slide

1. Find the matching source slide and intended build. Identify the
   content and relationships that must survive, including exact code
   tokens, formula symbols, graph endpoints, crops, and layer order.
   Check links, notes, and reveal sequences where the source uses them.
2. Inspect the editable PPTX and source locally. A Linux render is optional;
   if its typography differs, check font substitution before using it to
   diagnose the deck. Compare the source with the Google export, which is the
   acceptance render. Inspect the PPTX slide and its dependencies when a
   layer is missing, transformed, or covered. Work out whether the
   discrepancy starts in the source reference, the editable PPTX, or Google.
   Record uncertainty when the available sources disagree. Read native Google
   Slides elements recursively: text can be inside `elementGroup.children`,
   and its absence from the top-level text list does not mean it is visually
   absent. Inspect the Google render before creating replacement objects.
3. Repair the smallest affected object using the rules below. Start with
   the existing editable object, then reconstruct it from the source if
   needed. For unfamiliar objects such as tables, charts, or equations,
   keep their underlying values or symbols and prefer editable
   representations. Use raster fallback only after the editable repair
   sequence below, and record any resulting loss of editability.
4. Check the repaired slide in Google presentation view at normal size.
   Verify content, layout, and meaning against the source. In a disposable
   copy of the native deck, verify that each repaired object type can still
   be edited as intended. Report visual fidelity and live editability
   separately. Check the neighboring builds and confirm page order when
   returning the slide to a batch.

For a full batch review, use
[`render_batch_review_contact_sheets.py`](render_batch_review_contact_sheets.py)
with the ordered output map, the candidate or Google-exported PDF, and exact
source PDFs for each source filename. Its contact sheets pair every mapped
output with the corresponding completed source page; earlier animation states
may intentionally omit later content. Divider rows show the required divider
specification as their comparison panel. Keep generated renders and sheets in
ignored `out/.build/`, then record page-level findings in the map and batch
diagnostic.

## Repair route decision: local source repairs; in-place Google WIP edits

**Decision (November 27, 2026):** use local-first repair as the default. Make
the local PPTX repair, import it as native Google Slides, and accept it only
after the Google-exported PDF confirms the repair survived. Use native
Google-first repair as the fallback when a local patch fails the Google
roundtrip, when the affected object cannot be repaired reliably in the PPTX,
or when a specific slide family has stronger Google-first evidence. Keep
object-specific exceptions; this is an operational default based on tested
families, not a claim that every PowerPoint feature behaves the same.

**Full-batch WIP scope:** this local-first decision describes how to prepare
reproducible source repairs and new candidate slide content. It does not mean
re-importing the full deck after every visual adjustment. Once a full native
Google WIP is uploaded, make confirmed visual-only repairs directly in that
same presentation and export a fresh PDF to verify them. Rebuild/reconcile
locally when source content, media, build states, slide order, or structure
changes, or when evidence shows a local change is needed to preserve the
intended result through import. This keeps the tested local-source route for
content/media defects while reducing unnecessary full-deck conversions and
Drive writes.

**Why this route won:** the paired page 2 text-fit trial showed that the
local-first version cleanly aligned the WHO/WHERE/WHEN content and retained
the orange Fall 2026 value. The final two-pass Google-first repair is also
readable, but the value is black and its positioning is slightly different.
Native readback must descend into elementGroup children; a top-level-only
text read missed the bottom rows, and an early replacement briefly made
duplicate text. Thus page 2 favors local-first for styling fidelity and
simpler repair.

The stronger deciding evidence is Fault/Error reference page 68. The
Google-first native repair produced one-line rotated labels, but the Google
PDF shows a black field where the source photo should be. The local-first
PPTX repair restored that photo after Google import. Its first 40 pt version
still wrapped the last G in DEBUGGING. A bounded 36 pt local adjustment was
then imported as a new native Google Slides pilot; the Google-created PDF is
104,569 bytes and shows the photo, both underlined rotated labels, and both
words on one line. The same 36 pt rule is now in
repair_batch01_fault_error.py.

Round 17 adds a narrower exception, not a route change. The Introduction page
17 local repair keeps the poll list, title, blue banner, and banner text as
editable objects and visually matches the reference locally. Its first
one-slide import confirmed that the question list and banner geometry survived,
but Google mapped the source font to Arial and interpreted the custom dotted
outline as coarse dashes. A targeted native title-size adjustment and
`outline.dashStyle = DOT` made the Google PDF closely match the source. This is
evidence for native fallback on Google-only font/line-style conversion defects;
the corresponding local title repair is still included in the batch candidate
and must be checked in the integrated batch PDF.

The first three paragraph-build pilots reinforced local-first: locally
repaired editable paragraph states imported as native Google decks with the
progressive order, text, bullet hierarchy, emphasis, and line fit intact. The
11-state homework, seven-state Course Grading, and nine-state Course Objectives
pilots all passed page-by-page Google PDF review, and each final state matches
its Fall reference. The Course Grading pilot also kept the `~24` line unwrapped.
Round 21 tested a mixed banner-plus-bullet build: the local-first import kept
all six states and their order, but Google changed the banner border from fine
dots to coarse dashes. One targeted native `DOT` outline update on each of the
six duplicated banner shapes repaired the Google-only difference; the final
PDF then matched the Fall reference closely. This supports local-first for
these content-build families while showing why native Google repair remains a
per-slide backup for import-only defects. The route is an evidence-based
default; it does not require every defect to be repaired locally.

**Paired pilot evidence**

- Introduction page 2, Google-first: [native repair trial](https://docs.google.com/presentation/d/1yhrGmrHhiEwHjgbCooEVu9yCuAEi1iGiqf8WZfwlvIk/edit).
- Introduction page 2, local-first: [imported repair pilot](https://docs.google.com/presentation/d/1rl6eUwRK5sLYTXqKEhrqGSMr5xYM53t240ixyzO9_M0/edit).
- Fault/Error page 68, Google-first: [native repair trial](https://docs.google.com/presentation/d/1qwyDAAGXg6MQ-AayhuXGvphtgcVT8nXpqFFIa5vT6WI/edit).
- Fault/Error page 68, local-first at 36 pt: [imported repair pilot](https://docs.google.com/presentation/d/1oDK5YbmbDGM3L8oX4-y8g_lTOq9sgsXWsmL2y5JqSkU/edit).
- Introduction page 17, local banner/list import plus native title/outline fallback: [single-slide Google pilot](https://docs.google.com/presentation/d/1Gat0ZLl5w5iSrU4tDtZOgEEwQnvEIANW3pUV2vsqw48/edit).
- Introduction page 4, local paragraph-state repair: [11-slide native Google pilot](https://docs.google.com/presentation/d/1mCf3kvK2-08EIXOmxRONiD6JmH27N35ykvc8XwqXtoI/edit).
- Introduction page 6, local paragraph-state repair: [7-slide native Google pilot](https://docs.google.com/presentation/d/1GXnEv1AfcqdL2rVJEqtDkvLmh0SCdVXOi0CzmePTstI/edit).
- Introduction page 15, local paragraph-state repair: [9-slide native Google pilot](https://docs.google.com/presentation/d/1V61ibVuXM_6DQyQHDUjWUC1i701EVe63yDTBlHejBho/edit).
- Introduction page 17, mixed banner/question build: [6-slide native Google pilot with dotted-outline fallback](https://docs.google.com/presentation/d/1-5fHYWt5-CrwBGVkAwGXopHCW09CvbwHtjs3ZyyL3xE/edit).
- Google-created PDFs, renders, and one-slide PPTX samples are under `out/.build/repair-route-pilot/`.

For each new defect family, keep the local repair as the first candidate and
inspect its native Google objects and Google PDF. If the roundtrip exposes a
new defect, try a small local adjustment first; use the Google-first fallback
when the local change cannot preserve the intended result. Compare against
the exact source PDF and keep the smallest reliable repair editable. Pace
Drive operations by at least 5.5 seconds. Never treat a local render alone
as acceptance: only the final Google PDF is the visual acceptance render.

## Turn each round into a reusable rule

- Record the object type and failure symptom, how to recognize it, where
  the failure first appears, the exact repair, the check that proves it
  worked, and any exceptions. Put the rule in this runbook and link to the
  example slides and reference artifacts in the roundtrip log.
- Before applying a rule across the collection, try it on an affected
  slide from another lecture or layout that was outside the pilot used to
  design the repair. Include an unaffected example to check that the rule
  leaves sound content alone. Run those slides through Google. Record
  which kinds of objects and builds passed and where judgment is still
  needed.
- Automate a repair once its applicability can be checked reliably.
  Identify the target from its content, geometry, or relationships. Treat
  slide numbers, fixed shape IDs, and PDF resource names in pilot scripts
  as example-specific. Send ambiguous cases to visual review and record
  any unverified behavior before declaring a batch ready.

## Reusable repair rules learned so far

Apply these as starting points, not blind global substitutions. For each
new layout, verify the repair against its source and Google render. Use a
local render as diagnostic evidence when available, and test the repair on
another example before using it across a batch.

| Failure family | Repeatable approach | Evidence and limits |
| --- | --- | --- |
| A short editable label wraps or clips | Inspect the label's font, shape width, and internal margins. Remove excessive left/right insets first; if needed, reduce only that label's font. Preserve the existing family, weight, color, alignment, and editable text. Do not shrink the whole slide or use auto-fit as a substitute for measured geometry. | On slide 154, the 46 pt `CFG` label wrapped in the source PDF and both Linux and Google imports. Reducing it to 24 pt alone still wrapped; setting its 90,000-EMU side insets to zero let 24 pt fit in both Linux and Google. This shows why insets should be checked before making text much smaller. The setting is local to this text box; other fonts and layouts need their own check. |
| A label splits inside a word even though the original font is available in Google | Check the source geometry, side insets, and wrapping mode before changing font size. Disable wrapping for a short one-line label and remove only unnecessary side insets; reduce font size only if those changes still do not fit. | In Round 11, slides 115–116 kept their original 46 pt Bebas Neue CFG labels and 20 pt branch labels. Disabling wrapping and clearing side insets fixed the splits. This followed Round 10, where its different label still needed a size reduction after the insets were removed. |
| A local LibreOffice render disagrees with Google on font width | Check which font each renderer actually used with `pdffonts` and Fontconfig. Treat LibreOffice as an optional diagnostic; use the Google-generated PDF for acceptance and compare it with the source reference. | In Round 11 rev1, local Fontconfig resolved Bebas Neue to wider DejaVu Sans while the Google PDF embedded Bebas Neue. Shrinking labels to compensate for the local substitution would have damaged the Google result. |
| A relationship symbol overlaps a box or label | Give each relation its own editable symbol in the open space between the related boxes. Preserve the direction, hierarchy, and association; verify every branch and row, not just one example. | Slides 155–156 now use editable `⊆` text boxes placed in the gaps. Their labels, outlines, and symbols survived the Google roundtrip. The positions are specific to these diagrams. |
| A full-page preview appears to omit or hide an object | Check the page at presentation size and crop the relevant region before diagnosing loss. Cross-check extracted PDF text and native object readback. A small or scaled preview alone is insufficient evidence that a diagram or border is absent. | The initial Round 10 full-page preview made the slide 155 diagram look absent. A crop and text extraction confirmed all boxes and labels were present in the Google PDF. |
| A Google repair is visually correct but editability is uncertain | Read back native object types and representative text. For a claim that an object can be edited, separately make one reversible edit on a disposable copy and read it back. | Native text replacement and readback passed on a disposable Round 10 copy and on the requested Round 4 deck. A line-position change and restoration passed on a disposable Round 11 copy; the corresponding line-style update was rejected. See the [text edit record](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits) and [vector edit record](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit). |
| A diagram is intrinsically visual or survives no reliable native repair | First try rebuilding the affected lines, labels, or symbols as native editable objects. If that still fails, rasterize only the smallest meaning-bearing region and retain nearby text and labels as editable objects. | Rounds 8–10 recovered arrows and relation labels as native shapes/text. No whole-slide raster fallback was needed in these rounds. |
| A diagram build has overlapping static and animated vectors | When native objects and rectangular masks cannot preserve the overlaps, inspect an exact-revision source-PDF SVG. Confirm its layer/group order against decoded animation events, remove only future layers for each static state, and keep the crop local to the complex diagram region; preserve surrounding editable text. Validate the source PDF hash, geometry, layer counts, decoded order, local previews, native readback, and fresh Google PDF. | Round 53 filtered 127 top-level SVG layers from exact Fall Fault/Error PDF page 65 to render seven RIPR states. This resolved gaps from rectangular masks while retaining each native title. This technique is source/revision-specific; do not infer build groups from SVG order without checking Keynote events. |
| A clipped source picture imports as an oversized poster that covers editable content | Inspect the exact source PDF's SVG and identify the individual `<use>` image plus its ancestor clip/mask chain. Render only that object to a transparent cutout, retain its source placement, and replace only the mapped picture; keep nearby tables and text editable. | Rounds 93–94 used Fall Input Space page 17 `#image5` to replace the poster on shape 643. The crop exposed the editable table in Google Slides. This is tied to that PDF resource and shape map; verify bounds and source revision before reuse. |
| Google font restoration changes mixed emphasis | Apply the intended weighted font family to each native paragraph or cell while explicitly preserving bold, italic, underline, and other mixed runs. Read back representative ranges and every table cell before relying on the style change. | Round 93 corrected Source Sans Pro in the slide 17 pilot; a family-only table update had reset bold. Applying font family and weight together restored the source styles. Round 94 raised Key Idea text from 27 pt to the source-matched 36 pt and inspected a fresh Google PDF, restoring the exact three-line wrap. |
| An animated callout has a separate background panel and text | Treat the background and text as separate build objects. For every state before the callout appears, hide or remove both objects; leaving only the text hidden creates an empty panel that obscures content. Keep both editable in the final state. For mixed-emphasis text, repair the font family/size while retaining bold and color runs. | Round 118's five-state Input Space slide 16 pilot found shape 636 (panel) and 637 (text); both are absent from states 1–4 and both remain on state 5. Source Sans Pro 36 pt restored exact final line endings and emphasis. Native pilot evidence is recorded in `batch-02-round118-slide16-review.csv`; integration into the full WIP remains pending. |
| Google PDF shows an image at the wrong size although its transform reads correctly | Compare the rendered Google PDF with the exact source and native frame. If `replaceImage` leaves a bad effective frame, delete and recreate only that picture with explicit intrinsic size and position, then set its z-order. Re-export the Google PDF before accepting; retain the surrounding editable objects. | Round 180's output 211 photo rendered too small after `replaceImage` despite matching transform readback. Recreating only the native image with explicit 2,480,699 × 3,404,881 EMU size, position `(2,551, 6,347,880)`, and `SEND_TO_BACK` fixed it. See [Round 180](#round-180--input-space-slide-15-outputs-210211-focused-review-passed). This is a per-object recovery, not a general transform rule. |
| A visible object has no source build event, or a picture already matches after import | Reconcile animation targets against the decoded Keynote event/crosswalk before hiding, moving, or duplicating objects. Preserve static layers even when they overlap a text build. Compare an imported picture's crop and placement against the exact source; if it already matches, leave it in place and omit replace/delete/create requests. | Round 182 kept the static pale-blue panel visible before its text reveal because the panel was not an animated target. Round 183 preserved the already matching slide-18 portrait and repaired only text, banner, and table; the fresh Google PDF confirmed the crop stayed correct. See the dated rounds below. |
| Google import drops custom-path arrowheads or substitutes a different curve | Compare the exact source PDF's vector path and the native import. Recreate each arrow as an editable Google line with a measured endpoint and arrowhead. For a custom Bézier that does not match Google's preset `CURVED` line, sample its source control points into short editable line segments; apply the arrowhead only to the segment at the source arrow tip. Keep the imported custom strokes hidden rather than deleting them, place repaired lines behind nodes/text, read back line properties, and inspect a fresh Google PDF. If a batch update fails on duplicate IDs, reread the live slide and submit only the missing/replacement objects; the rejected update is atomic. | Round 185 found that Google dropped all seven arrowheads and changed the shallow Input Space slide 20 curve into a straight line. Six source branches were restored as native lines; the remaining branch uses 24 editable segments sampled from the exact Fall PDF path. An initial request set was rejected because six line IDs already existed, and a fresh read confirmed no partial changes. See [Round 185](#round-185--input-space-slide-20-output-232-focused-review-passed). |

For scale, group slides by recurring failure family and source layout, then
apply the verified repair by a structural selector such as text, font,
geometry, or relationships. Keep fixed shape IDs in pilot scripts as
diagnostic examples, not as a collection-wide mapping. Review edge cases and
controls after each family-level pass.

## Preserve meaningful animation builds

Static PDF export and image-based conversion flatten Keynote animation
builds. For an instructional reveal, inspect the source build order and notes,
then represent each meaningful teaching state as a separate static slide in
that order. Do not create a page for a purely decorative transition that
does not change the information students need to see. Map each output slide
to its source deck, source slide, and build state; keep the generated sequence
inside that source deck and topic. The output count may exceed the 2,235 input
slides. Verify the sequence and its neighboring slides in Google Slides.

The verified example on combined slides 205–206 is already documented below.
The latest Keynote export and Round 4 Google PDF show the first comic panel,
then the complete comic. Do not spend another round on this sequence; find a
different meaningful animation family during source reconciliation.

**Batch 1 conversion finding (November 27, 2026):** the two current `.key`
packages contain Apple effect markers such as `apple:bc-appear`,
`apple:appear`, `apple:dissolve`, and `apple:dropbuild`; some identify grouping
such as `By Paragraph` or `By Bullet Group`. Their LibreOffice-generated PPTX
candidates contain no `p:timing` elements, so the local PPTX route does not
preserve those Keynote effects as PowerPoint timing. The
[`audit_keynote_build_markers.py`](audit_keynote_build_markers.py) remains a
text-based locator only. The new
[`audit_keynote_build_sequences.py`](audit_keynote_build_sequences.py) decodes
the Keynote show-tree order, slide skip flags, `KN.BuildArchive` records, and
the ordered `KN.BuildChunkArchive` references. The two `.key` packages record
Keynote 14.4 and 15.3.1 in their build history; the field map used by the
decoder is cross-checked against this
[reverse-engineered Keynote archive implementation](https://docs.rs/iwork/latest/src/iwork/keynote.rs.html).

For Batch 1, the 92 Introduction nodes contain 62 skipped nodes and 30 active
slides; the 108 Fault/Error nodes contain 29 skipped and 79 active slides. The
unskipped sequence exactly matches all 30 and 79 current PDF pages and the
candidate-slide maps in order. That explains the earlier count discrepancy.
The local candidate's baseline count is 111 pages including its two required
dividers; meaningful static build states may increase it.

The sequence CSVs are linked from the
[Batch 1 workspace index](final-batches/README.md). They
record 113 build chunks across 17 active Introduction slides and 185 across 35
active Fault/Error slides. These are not expansion counts: a slide can have
many chunks for one animation, and some chunk effects may be automatic or
decorative. The Keynote nodes' cached `hasBuilds` and `buildEventCount` fields
are stale or inconsistent in these packages; do not treat them as the build
map. Read `SlideArchive.buildChunks` in order, then inspect the visible change
of each chunk and keep separate static slides only for meaningful instructional
states. The audit does not render intermediate states or establish their
meaning by itself.

#### First Batch 1 build family: Introduction PDF page 4

The active source slide has one `By Paragraph` text build: its 11 ordered
chunks correspond to the 11 visible bullet paragraphs. Keep 11 cumulative
static states in source order, following the already reviewed [Round 13
paragraph-state method](#round-13--fall-lab-1-fuzzing-source-and-build-mapping).
Apple's [Keynote build-order guide](https://support.apple.com/en-ie/guide/keynote/tan3ad5f8d82/mac)
describes paragraph delivery and the order/timing of builds. The exact
Batch 1 decision and chunk IDs are in
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json).

The [reusable PPTX expander](expand_batch_build_states.py) creates cumulative
paragraph and object-visibility states and writes an output map. For this
slide, output pages 5–15 are states 1/11 through 11/11; each cumulative text
state was reviewed in the LibreOffice PDF, and output page 15 matches Fall PDF
page 4. The source text and emphasis remain editable. LibreOffice had imported
empty bullet-font/character attributes, which appeared as hollow boxes, and
used variable auto-fit that changed the typography between states. The local
repair sets native Arial bullets, uses explicit 27.5 pt text with auto-fit
disabled, and preserves the original bold/italic/color runs; this fixes the
bullet glyph and keeps the longest lines on one line across all states. The
intermediate candidate had 121 pages (111 baseline pages plus ten added
states). After the page 6 expansion below, the current partial candidate has
127 pages. A pruned 11-slide PPTX containing only output pages 5–15 was imported
as a native Google pilot. Structural readback returned 11 ordered slides with
editable cumulative text. The Google PDF contains 11 pages; all were inspected
and show the intended progressive reveal with consistent typography, bullet
hierarchy, emphasis, and line fit. Its final page matches Fall reference page
4. The full 127-page candidate and integrated Batch 1 repairs have not yet been
imported or reviewed. Local pilot PDF and page renders are under
`out/.build/batch-01/pilots/google-render-2026-11-27/`; the Drive deck is linked
in [Round 18](#round-18--batch-1-introduction-paragraph-build-pilot). The
output map is generated at
`out/.build/batch-01/assembled/batch-01-expanded-map.csv`.

#### Second Batch 1 build family: Introduction PDF page 6, Course Grading

The active source slide at Keynote order 7 has one `By Paragraph` text build
with seven ordered chunks matching its seven attendance-policy paragraphs.
Keep the seven cumulative states adjacent to the source page, at expanded
output pages 17–23. The 111-page baseline becomes 121 pages after the page 4
states, then 127 after this six-slide addition. These are cumulative reveal
states, not seven unrelated slides.

The converted heading had auto-fit scaling, empty bullet formatting, and
missing source fonts. The local repair explicitly sizes the title and body,
restores native bullets and paragraph geometry, and preserves colored/bold
`opts in` and `opts out` runs as editable text. The long “Attending a lecture
nets you one point, up to a total of ~24” item fits on one line. All seven
local states were inspected. A compact 7-slide subset was created with
[`prune_pptx_slides.py`](prune_pptx_slides.py), imported as native Google
Slides, and verified by an ordered outline readback. The 65,752-byte Google PDF
has seven pages; each page was inspected for cumulative progression, bullet
hierarchy, emphasis, clipping, and line fit. Its final state matches Fall PDF
page 6. The native pilot is
[in Drive Pilots](https://docs.google.com/presentation/d/1GXnEv1AfcqdL2rVJEqtDkvLmh0SCdVXOi0CzmePTstI/edit).
The local Google PDF and seven page renders are under
`out/.build/batch-01/pilots/course-grading-google-render/`.

This second paragraph example reinforces the reusable method: inspect actual
ordered chunks, repair the editable slide before expansion, create cumulative
static states, then verify every page of a compact native Google pilot. It
does not classify the other 50 build-containing slides. The full 127-page
candidate and integrated repairs still need final-batch Google verification.

**Batch 1 visual repairs (November 26, 2026):** Introduction page 2 had a
34 pt imported text block that collided with portraits and wrapped into the
WHERE/WHEN rows. A 475 pt center-column box, zero horizontal insets, aligned
label/value rows, and a local reduction to 28 pt now render cleanly in
LibreOffice while keeping text and photos editable. The source says
`Now - Depths of Winter`; the visible value is changed to `Fall 2026` from the
current syllabus. A one-slide Google Pilot confirms the local repair survives
import and its PDF has clean text fit. The full assembled batch remains
unverified.

Fault/Error page 68 had a correct image but two overlay labels split across
lines. The editable labels now use wider centered boxes, a 36 pt Arial fallback,
uppercase text, underlining, and 15-degree rotation to follow the photographed
signs. The Google-exported local-first pilot confirms that the photo remains
visible and both labels fit on one line. Correct an overlay before replacing
an image when the underlying picture already matches the reference.

Fault/Error pages 76–77 show two successive teaching states. The blank imported
9-row tables are rebuilt as native editable cells: page 76 presents the three
input columns and question; page 77 adds the `Possible?` answer column. The
reference values are restored with green `#1DB100` No cells, coral `#FF644E`
Yes cells, and yellow `#F8BA00` possible-Yes cells. Keep both pages in order;
the second page adds an answer state instead of duplicating the first.

**User-owned schedule edit (November 26, 2026):** leave the Introduction
course schedule slide unchanged during conversion and repair. The user will
make that edit directly; it is not an agent repair task or a blocker for the
other Batch 1 work. This exception concerns the slide's schedule content only;
the syllabus/course sequence remains useful for grouping whole topics into
conceptual batches.

For Fault/Error pages 65, 73, and 74, LibreOffice converted connector paths
with coordinates outside the 1024 pt slide (for example, a path starting at
negative x and extending beyond 1,800 pt). Repositioning those paths by eye
would risk changing the graph meaning. The local repair therefore uses only
the diagram region from each exact Fall reference PDF page at 150 dpi and keeps
the title editable; it does not rasterize the whole slide. This is a documented
last-resort fallback for these diagrams. Check the image regions after Google
import/export before accepting the batch. The reusable implementation is
[`repair_batch01_fault_error.py`](repair_batch01_fault_error.py).

## Pick the source and define the scope

1. Confirm which offering and slide range the user wants. This pilot is
   from the 2,235-slide collection built around the Spring 2026 sequence.
   The Fall 2026 study guide in `out/` is a separate artifact. For a Fall
   conversion on `spring+2027+bianchi`, use the Fall Keynote and PDF sources
   already present under `slides/` and `slides/f26-pdfs/`. On a different
   base branch, first obtain the Fall source tree from the configured source
   remote or an archive of the Fall base commit.
2. Use [sources.csv](sources.csv) and [sources.json](sources.json) to map a
   slide in the combined collection to its source deck. Use the combined
   PDF as the current visual baseline. If the baseline itself has a defect
   or differs from an original native export, consult the exact source
   slide and record the difference. Keep slide order and exclude slides
   marked skipped. Speaker notes can explain intended builds or overlays.
   For repeated topics, use the newest available source as authoritative.
   Apply the whole-topic selection rule: use the complete Fall source when
   Fall covers the topic; include a complete older Spring topic only when
   Fall does not cover it. Do not append isolated old slides, examples,
   criteria, or case studies to an overlapping Fall topic. Keep older sources
   in the crosswalk for comparison and provenance.
   The Fall 2026 PDFs generally postdate Spring-centered Keynote candidates,
   but not every selected Fall Keynote has a PDF and some available pairs may
   differ by revision. Use the complete Fall Keynote for editable source
   objects, notes, visibility, and build order. Use a Fall PDF for appearance
   only after checking its revision and page mapping; use it as a comparison
   baseline and record deltas when it predates the Keynote. Use older Spring
   Keynotes only as reconstruction references, never to restore superseded
   content. Treat the separately named `Integration Testing Bad` file as an
   untrusted draft until its content is reviewed.
   Use the current syllabus and source dates to place complete older-only
   topics. Never keep a superseded duplicate or an isolated older supplement.
3. Preserve the original files. Write new tests to
   `out/combined/google-slides-pilot/`. Keep the source reference, input
   PowerPoint, local PDF, Google PDF, and page map separately identifiable.
   Apply widely recurring repairs to import batches only after a Google
   roundtrip confirms the behavior.

### Fall 2026 source audit and first text crosswalk

The `spring+2027+bianchi` working tree is based on Fall commit `900304aa` and
already contains the current source tree: 57 Keynote packages under `slides/`
and 20 Fall PDFs under `slides/f26-pdfs/`. The PDFs total 956 pages. Their
export dates run from August through November 2026; the older Spring-centered
candidate sources in `sources.csv` were saved or exported from January through
August 2026. Therefore, use the complete Fall source for every topic Fall
covers. Use Fall Keynotes for source objects, notes, visibility, and build
order; use their PDFs for the selected Fall appearance. The older
Spring-centered editable decks can guide reconstruction, but do not append
isolated older material to a Fall-covered topic. Include a complete Spring
topic only when Fall does not cover it, and record it in the crosswalk.

The [Fall Keynote inventory](fall-keynote-inventory.csv) records each package's
Git blob and size. The [PDF metadata audit](fall-source-metadata.csv) confirms
all 20 expected page counts. The two heuristic reports, [Fall page to current
slide](fall-current-text-overlap.csv) and [current slide to Fall
page](current-fall-text-overlap.csv), plus the [per-topic
summary](fall-topic-overlap-summary.csv), were generated by
[audit_fall_text_overlap.py](audit_fall_text_overlap.py):

### Fall PDF coverage and Keynote preview limits

There are 20 files under `slides/f26-pdfs/`: 19 lesson PDFs and the
untrusted, excluded `Integration+Testing+Bad.pdf` draft. The 57 `.key`
packages are not all paired with a Fall PDF. Among the selected Fall sources,
there is no full-deck PDF in `f26-pdfs/` for these Keynote files:

- Concurrency: `06-408st-concurrency.key`, `07-408st-concurrency.key`, and
  `10-408st-concurrency.key`.
- `13-408st-bug-reports.key` (Fall Bug Reports and Triage, updated October
  25, 2026).
- `22-408st-static-analysis.key`.
- `23-408st-final-review.key` (the August 31, 2026 latest review source).
- Testing AI / ML for bug detection: `28-408st-ml.key`, `29-408st-ml.key`,
  `29b-408st-ml.key`, and `30-408st-ml.key`.

Older full-deck PDFs do exist for some gaps under `slides/pdfs/`: Concurrency
06 and 07 (February 3 and 5), Bug Reports (February 26), Static Analysis
(May 4), and Final Review (May 2). Treat them as comparison candidates, not
automatic visual authorities: confirm that each PDF matches the selected
Keynote revision and map pages before relying on it. No complete deck PDF for
the four AI / ML Keynotes was found in either PDF folder. Several complete
older-only supplemental Keynote topics also have no Fall PDF because they
were not part of the Fall export set; track those separately in the topic
crosswalk.

The Fall Test Anatomy PDF is present and useful as a full-deck baseline, but
its metadata date is September 1, 2026, while the latest Keynote package
contains an October 6 member. Both have 37 slides/pages, but matching counts
do not establish an exact revision match. Use the PDF for page-by-page visual
comparison and mark any content/build state that exists only in the later
Keynote as a source delta; do not discard the whole PDF because of the date.

All 57 local `.key` archives contain `preview.jpg` and smaller preview
variants. In the Test Anatomy package, `preview.jpg` is a 1024×768 image of
the title slide. It is a useful single-slide checkpoint, not a deck reference.
PDF files under a Keynote archive's `Data/` directory are placed PDF assets,
not a rendered export of all slides. Do not count either resource as a
complete visual reference. A full-deck PDF also shows only the exported
static pages: inspect Keynote visibility, notes, skipped-slide metadata, and
builds separately.

```sh
python3 out/combined/audit_fall_text_overlap.py \
  --pdf-dir slides/f26-pdfs \
  --pptx out/combined/cs408-all-slides-editable.pptx \
  --reference-pdf out/combined/cs408-all-slides.pdf \
  --crosswalk out/combined/source-version-crosswalk.csv \
  --output out/combined/fall-current-text-overlap.csv \
  --reverse-output out/combined/current-fall-text-overlap.csv \
  --summary-output out/combined/fall-topic-overlap-summary.csv
```

This report is only a triage aid. It tokenizes PDF page text and ranks existing
combined slides within the candidate ranges; it does not identify semantic
equivalence or prove that a slide is absent. “Strong” below means token
coverage of at least 0.70; the cutoff is only a convenient way to sort pages.
A zero or low score can mean the
current slide is image-only, a build differs visually while reusing similar
text, or the candidate range is wrong. The two-output comparison helps
distinguish these cases: test-case minimization has strong matches on 32 of 49
pages in the current reference PDF and no text matches in the PPTX, so that
material is present as pages but image-only in the editable deck. Symbolic
execution has strong matches on 34 of 47 pages in the reference PDF and partial
text overlap in the PPTX, but no PPTX page reaches the strong-match cutoff.
Check object types and the Fall source before deciding which pages need
reconstruction. Test Anatomy has weak matches in both outputs, indicating its
current candidate mapping needs direct review. A visual/text check of Fall
pages 26–31 shows detailed integration-testing rationale, fault categories,
the Mars Climate Orbiter example, and incremental evidence/citation builds;
the only clear older overlap is a general real-world testing and
integration-testing title/overview at current slides 1979–1980 in
`36-408st-regression-integration-testing.key`. The Fall treatment appears
largely unique and should be preserved in order. Slides 855–884 are Regression
Testing, not Test Anatomy. Map the small title/overview overlap and verify the
incremental states against the Keynote before finalizing. Inspect source
objects before deciding to retain, replace, or add individual pages.

The per-topic summary counts forward matches with coverage at least 0.70,
zero PPTX text overlap, and reference-PDF coverage below 0.35. It prioritizes
visual and editability review but makes no content decisions. Current results:
Test Case Minimization has strong reference-PDF matches on 32/49 pages and
zero PPTX text matches; Symbolic Execution has 34/47 strong reference-PDF
matches, with partial but no strong PPTX text matches; Fault/Error/Failure has
40/79 strong reference-PDF matches and 39/79 strong PPTX text matches.

The Fall Introduction source crosswalk now distinguishes changed course
administration from potentially useful older teaching content. Fall replaces
Spring-specific attendance, grading, midterm dates, and schedule; it adds a
Coding Agent question and revises learning objectives. Fall pages 18–23 use a
rocket launch, power-grid outage, and cloud outage to motivate testing. A text
search across all 20 Fall PDFs and the Fall Introduction Keynote found no
Therac example. The source mismatch is resolved: the Spring Keynote's source
slide contains the incorrect `Therac-35` text, while its paired PDF page 27 is
a scan of the first page of Nancy Leveson's *Medical Devices: The Therac-25*.
Because Fall supplies the complete Introduction topic, the isolated scan and
generic casualty-transition page 26 are excluded; record the discrepancy as
provenance only and do not use the incorrect Keynote text. Older slides 29–34
are not appended to Fall Fault/Error/Failure or Regression Testing. The
older “Why test?” quote, meme, goal, topic list, schedule, and recap are
repeated, obsolete, or superseded candidates. The old Two-Step Submission
slide is absent from Fall and appears obsolete.
Both text-overlap reports were regenerated after narrowing Test Anatomy's
candidate overlap to slides 1979–1980. The Fault/Error/Failure PDF has 79
pages; 40 have strong lexical matches in the current reference PDF and 39 in
editable PPTX text. Visual inspection of Fall pages 31–62 shows the ordered
analogy and program-state modeling sequence: conceptual modeling, two
step-by-step `numZero` executions, and the start of the error-state example.
Treat these pages as meaningful static build states and map them individually;
do not collapse repeated titles or code panels. The older 2025 candidate
slides 1069–1087 mostly repeat topics now covered by the Fall 2026 deck and
should not be appended as a block. Review any purported distinct exercise
detail before excluding it.

### Test Case Minimization source review

Visual comparison of all 49 pages in the Fall PDF and all 52 pages in the
older Spring-centered PDF confirms the Fall 2026 source is the authoritative
lesson. The current candidate section, combined slides 803–854, comes from
the older PDF and is image-only in the editable collection. Fall pages 24–25
cover minimality and naive 1-minimization; pages 26–34 teach faster and better
shrinking; pages 35–42 show ordered delta-debugging builds and the `ddmin`
algorithm; pages 43–49 use GCC and fuzzing examples and recap the topic.
Preserve every selected Fall page/build in order.

Older PDF pages 38–41 (combined slides 840–843) contain a formal edit model:
the set of possible inputs, edits as input transformations, composition and
decomposition into elementary edits, and how edits transform a passing input
into the failing input being minimized. The Fall lecture teaches delta
debugging through newer visual examples and its algorithm. Round 12 rebuilt
these four pages as a technical conversion pilot; under the whole-topic
selection rule, they are not selected as an isolated supplement to Fall's
complete TCM topic.

The four equations and examples have now been visually checked. Preserve the
source's composition convention exactly: `δ = δ₁ ∘ δ₂ ∘ … ∘ δₙ` and
`(δᵢ ∘ δⱼ)(r) = δⱼ(δᵢ(r))`, so the left edit is applied first. The example
inserts `ME="priori` at position 10 to repair `<SELECT NAty" MULTIPLE SIZE=7>`
into `<SELECT NAME="priority" MULTIPLE SIZE=7>`; its decomposition inserts
one character at a time, beginning with `M` at position 10 and `E` at 11. The
last page defines a passing input `tP`, failing input `tF`, edit set
`cF = {δ₁, …, δₙ}`, and `rF = (δ₁ ∘ … ∘ δₙ)(tP)`, then asks which subsets of
edits preserve the failure. Rebuild these as editable text/math; do not use a
slide image for the equations.

The Spring branch contains only the older PDF, not its original Keynote, so
there are no older notes, object visibility, or build metadata to inspect.
Map each retained PDF page one-to-one to a reconstructed static slide; the
four consecutive pages already show the entire sequence. The newer Fall
Keynote still needs its own notes/build check for the page-35 insertion point.
The older source's administration, unrelated algorithm material, and GCC
case-study pages are not selected. Record source PDF pages in the pilot map
for traceability, and note that the four rebuilt pages are excluded from final
content. The existing combined pages are raster images. See the
[crosswalk row](source-version-crosswalk.csv) for the selection status.

### Symbolic Execution and Concolic source review

The overlap report's broad Symbolic Execution candidate range was wrong: it
combined the Spring-centered PDF section 657–702 with three older Keynote
decks whose pages cross topic boundaries. Visual inspection of the combined
reference corrected the candidate map. In the extra material, slides
1545–1559 are a logic-expression/CACC review; 1560–1589 cover symbolic
execution; 1590–1616 switch to concolic execution; 1617–1620 return to
symbolic execution; 1621–1645 are concolic examples and exercises; and
1646–1660 present a MultiNyx hypervisor case study. The new ranges are
recorded in the [crosswalk](source-version-crosswalk.csv); do not treat
1545–1660 as one Symbolic Execution section.

The Fall Symbolic Execution PDF has 47 pages, with detailed ordered builds
for a new execution-tree example, path constraints, a second example, the
algorithm, and SMT solving. Fall also has a separate Concolic Execution
source. The older main PDF and its other Keynotes add a truth-table/
satisfiability primer, extra symbolic/concolic examples, exercises, and the
MultiNyx application. These are comparison/provenance evidence only: both
topics are covered by Fall, so do not append the older sections as isolated
supplements. The corrected ranges and source deck boundaries remain useful
for traceability and packaging. Keep complete source decks within one upload
block and keep topic groups together.

### Input Space Partitioning source review

Visual review of the 52-page Fall Input Space Partitioning PDF and the two
older candidate sections corrected another overly broad topic map. Fall is
primary for input-domain modeling, partition properties, characteristics and
blocks, the triangle example, discount example, and the standard All
Combinations, Each Choice, Pair-Wise, and Base Choice criteria. The older
sections repeat much of that material. Older slides 1889–1890 add Multiple
Base Choice Coverage, and slides 1896–1916 contain an Iterator exercise.
These are isolated additions inside the Fall-covered ISP topic, so they are
comparison/provenance only and are not selected. No reconstruction of these
older ISP supplements is planned.

The old combined span 1829–1916 is not all Input Space Partitioning:
1829–1830 are a Fall 2025 course title/admin, 1831–1838 are excerpts about
JPL's LOC-1 through LOC-6 coding standards for Mars Science Laboratory flight
software, 1839–1840 are Clang/cppcheck static-analysis examples, and ISP
resumes at 1841. The JPL standards are not the Mars Climate Orbiter case in
Fall Test Anatomy; classify both older sections as Static Analysis/coding
standards provenance. The Fall Keynote `slides/22-408st-static-analysis.key`
is present and the Fall syllabus schedules two Static Analysis lectures, but
there is no PDF export for that deck in the current 20-PDF set. A diagnostic
LibreOffice export produced no PDF. Do not append older coding standards or
tools as selected slides within Fall's Static Analysis topic; do not treat
absence from the PDF set as evidence the topic is missing from Fall. The older
main Static Analysis lecture around combined slides 885–986 is comparison
evidence, not a substitute for the newer Fall Keynote. The Iterator and
Multiple Base Choice additions are comparison evidence only; they are not
selected within the complete Fall ISP topic.
Keep source decks 32 and 33 intact inside one future upload block despite
their mixed-topic openings. The corrected slide ranges and selection decisions
are in the [crosswalk](source-version-crosswalk.csv).

### Static Analysis and coding standards source review

Fall's current source is `slides/22-408st-static-analysis.key`; the Fall
syllabus schedules Static Analysis on November 19 and 24. There is no PDF
export for this deck among the 20 Fall PDFs. Its Git history labels the
August 7, 2026 update as lingering Spring updates, and the slide data contains
visible April 24 Project 2 / Homework 5 announcements in three versions of
the agenda slide. Those dates are stale for Fall. Use the current syllabus:
Homework 6 is due December 4 at 6 PM, and Project 2 is due December 6. Remove
the Spring announcement copies and show only the Fall announcements relevant
to each lecture date.

A diagnostic `libreoffice --headless --convert-to pdf` attempt produced no
file for this `.key`, consistent with the failed direct `.key`-to-PDF
conversions recorded above. The explicit `.key`-to-PPTX route was later
tested in Round 15; it produced an importable deck but is not yet accepted.
Do not treat the lack of a PDF as evidence that Fall omitted the lesson.
The local Keynote slide data contains no JPL/LOC/MISRA or Clang/cppcheck
references, while older combined slides 1831–1838 contain JPL's LOC-1 through
LOC-6 standards for Mars Science Laboratory flight software and slides
1839–1840 show Clang/cppcheck. These pages are comparison/provenance only;
do not append them individually to the Fall Static Analysis topic. Export and
inspect the complete Fall source before converting it. The
older main Static Analysis lecture around combined slides 885–986 is also a
comparison source; Fall's Keynote remains authoritative where it covers the
same material.

The Test Anatomy crosswalk previously misclassified slides 1831–1838 as Mars
Climate Orbiter code. The Fall Test Anatomy example is Mars Climate Orbiter;
the older pages are about JPL coding standards for Mars Science Laboratory.
They are different missions and topics. Only slides 1979–1980 currently map
to the older integration-testing overview for Test Anatomy.

Fall pages 63–78 continue the same lesson: they add the four-part RIPR model
including revealability, sequence the “observe / use error states / fix faults”
diagram, expand the fault/error/failure table to show which combinations are
possible, and include a second `index_even` exercise. Preserve those pages in
source order and map each intermediate state. The Fall 2025 section around
current slides 1069–1087 contains older versions of these concepts and is not
an extra lesson to append.

For two sample Fall Keynotes, LibreOffice 7.3.7.2 exported 92 Introduction
slides and 108 Fault/Error/Failure slides, versus 30 and 79 active pages in the
current Fall PDFs. The Keynote show-tree decoder explains the count: 62 and 29
nodes are marked skipped, and every unskipped node maps in order to the PDF
page map and candidate slide. This identifies whole-slide records outside the
current show, including the Introduction submission/Admin material and the
Fault/Error Admin/review block. Do not append those skipped records as builds.
Animation build chunks attached to active slides remain a separate review;
repeated “Who” or “Modeling Computations” text alone does not establish an
additional meaningful state.

The initial LibreOffice Keynote attempts used the default filter and failed;
Round 15 later established that an explicit PPTX filter and isolated
LibreOffice profile can convert a `.key` file on Linux. The resulting PPTX
imports into Google Slides with native editable objects, but Round 15 has
layout defects and an unmatched build/quote page, so it is a diagnostic route,
not a production rule. Keep LibreOffice's local render diagnostic only; it
can damage layouts. Use the matching full-deck source PDF for appearance when
available, and verify exact revisions before treating it as authoritative.
Where no matching PDF exists, test an older PDF against the exact Keynote or
find a renderer that can be compared to an independent Keynote-generated
reference. Google Drive stores `.key` files but does not convert `.key`
directly to Slides; its import formats include PowerPoint and OpenDocument
Presentation. See [Google Drive stored file types](https://support.google.com/drive/answer/37603)
and the [Drive API import formats](https://developers.google.com/workspace/drive/api/guides/manage-uploads).

## Prepare a reproducible pilot on Linux

Use Poppler for PDF inspection. A LibreOffice Impress render is optional
local diagnostic evidence, not the acceptance render; compare the Google PDF
with the source reference. Check the fonts embedded by each renderer before
attributing a wrapping difference to the imported deck. The pilot scripts
use Python with Pillow, lxml, and pikepdf.
Recovering clipped pictures in Rounds 5–7 also uses `pdftocairo`.
The versioned PPTX, source page map, and paired PDFs are the durable
record. Use a temporary directory for rendered images and raw connector
responses.

Select pages that expose the specific failures you are trying to repair.
Include a control from the same source deck and, when verifying a reusable
repair, a matching symptom from another lecture or layout. Include adjacent
builds when a slide changes the set of displayed edges, labels, or examples.
Save a one-based map from pilot page to combined slide and record each page's
role as a repair or control. For the existing pilots, the rebuild scripts and
roundtrip entries already provide the mapping.

This example rebuilds Round 7 in temporary storage and optionally renders its
PPTX with a separate LibreOffice profile. Run from the repository root.

```sh
pilot_stage=$(mktemp -d "${TMPDIR:-/tmp}/cs408-pilot.XXXXXX")
python3 out/combined/google-slides-pilot/rebuild_conversion_pilots.py 7 \
  --output "$pilot_stage/round7-rebuilt.pptx"
python3 -m zipfile -t "$pilot_stage/round7-rebuilt.pptx"
libreoffice --headless --convert-to pdf \
  "-env:UserInstallation=file://$pilot_stage/lo" \
  --outdir "$pilot_stage" "$pilot_stage/round7-rebuilt.pptx"
pdfinfo "$pilot_stage/round7-rebuilt.pdf"
```

The original Round 7 build has 11 pages on a 4:3 canvas. The record below
gives the exact order. Treat a LibreOffice PDF as optional local diagnostics;
the Google PDF is the import acceptance render. If LibreOffice fails to start in the Codex sandbox,
request approval for the headless PDF render. The existing reusable
approval in this environment uses the prefix
`libreoffice --headless --convert-to pdf`. Give Keynote-to-PowerPoint
conversion its own approval if the environment requires one.

When developing a new repair, keep the selected slide list, input deck
revision, and output filenames with the repair script or the written
procedure. Render the new PPTX locally and inspect the intended changes
before sending it to the shared folder.

## Produce an editable PowerPoint on Linux

1. Use the matching editable Keynote source when available. On Linux, Round 15
   proved that LibreOffice 7.3.7.2 with an explicit `.key`-to-PPTX export
   filter and isolated profile can produce an importable editable deck. This
   is not accepted for scale yet: the Test Anatomy pilot has visible defects
   and an unmatched page. Google Drive can store `.key` files but cannot
   directly convert them to Slides. Compare every candidate with the exact
   Fall PDF when one exists; use older PDFs only after matching revisions and
   page order. Google Slides import and its PDF determine acceptance; a local
   render is diagnostic and may substitute fonts unavailable on Linux. Keep
   existing good slide XML and assets when a tested editable package is
   available.
2. Keep editable text in text boxes with explicit sizes, paragraph breaks,
   and room for the longest line. Preserve bold, italics, links, and code
   formatting where they carry meaning. Google used Bebas Neue,
   Roboto Condensed, Source Sans 3, Arial, Roboto Mono, and Source Code Pro in
   this pilot. Keep those families when they fit the original. Local
   Fontconfig fallback is a different rendering path. Avoid changing fonts
   across the course based on a Linux-only discrepancy.
3. Use explicit geometry for images. If an implicit background fill changes
   the crop, crop the source photo to the reference framing and insert it as
   a full-slide picture. Keep titles and captions as editable objects above
   it. Avoid applying a new crop to every image. The first cover stretched in
   Google while other photos rendered acceptably.
4. Inspect clipped or overlapping text in presentation view. Replace
   duplicated content from earlier builds with one readable layout. For
   tight boxes, prefer explicit line breaks, a fixed font size, and padding
   over relying on auto-fit. Remove old template shapes only after matching
   them to the visual source and confirming that they are decorative ghosts.
   Keep a record of substantive rewrites.
5. Check arrows against the reference and the lecture semantics. Replace
   drifting imported curves with simple editable lines and arrowheads when
   feasible. Trace each source and destination node. Keep labels editable.
   Record which edges are present in each build, including entry edges,
   loopbacks, and insets. Round 4's lines are independently editable.
   If you move a node, reposition the segments that meet it.
   Treat raster conversion as a last resort. First try rebuilding the
   object in editable form and verify the result in a Google roundtrip.
   If that still fails, rasterize only the smallest affected object and
   keep its surrounding labels and text editable. Use a whole-slide image
   only when the source is a PDF without an editable original, or when
   object-level repair has failed and a whole-slide image is the only
   reliable way to preserve the content. Record the slide, failed
   approaches, and reason for the exception.
6. Maintain one notes master per PowerPoint. Repoint notes slide relationships
   to that master and retain the notes slide XML and notes text. Check
   `ppt/presentation.xml`, its relationships, and every notes slide
   relationship. When splitting a package, preserve the presentation's
   ordered slide list and copy the slide layouts, slide masters, media,
   themes, and notes each selected slide needs. Run a ZIP integrity check,
   parse the XML, and verify all internal relationship targets and slide
   counts.
7. Keep each **original source deck** and each **topic** whole. A batch cut
   is allowed only where a source deck ends and a topic ends. If one topic
   spans several adjacent source decks, keep all of those decks together. If
   one source deck spans multiple topics, keep the deck intact and combine
   those topics with adjacent material as needed. Never split either unit to
   make batches equal or satisfy a guessed size limit. Use the previous
   offering's syllabus and schedule only to guide week groupings after these
   boundaries are established. For meaningful animation builds, map each
   generated slide to its source slide and build state, and keep the whole
   sequence in the same deck/topic group; output count may grow. The existing
   [editable batch manifest](editable-parts-manifest.json) covers all 2,235
   candidate slides in nine legacy files of at most 275 slides and under the
   Google Slides 100 MB conversion limit. The batch packages were checked
   locally, and their boundaries align with complete source decks. These nine
   files are baselines, not the final 16 conceptual batches. Rebuild the
   selected Fall-plus-older-only content into 16 roughly weekly groups without
   splitting topics or decks. A pilot import does not establish that a full
   batch will import.

### Repair by symptom

| Symptom | What to inspect | Repair and evidence |
| --- | --- | --- |
| Image missing, stretched, or obscuring text | Check the original clip and transformation, the PPTX picture relationship, and the layer order in the shape tree. | Put the original image back at the intended crop. For an irregular clip, isolate the source PDF image draw and graphics state, recover it with transparency, and insert the cropped picture separately. Keep the title and callouts editable above it. Rounds 4 and 5 verify both kinds of recovery. |
| Code or dense text fits in Linux but clips in Google | Inspect the last visible token, long-line wrap, and border in the Google PDF. Compare the extracted code and symbols with the exact source. | Start with a wider or taller box and sufficient padding. Adjust paragraph spacing while preserving font size where possible. Round 7 verified 27–39 points of bottom clearance for six repaired code boxes on the 1,024 × 768 canvas. Measure the margin for each new layout. |
| A short editable label wraps or clips | Check the source geometry, intended wrapping, font availability, and side insets. | If a single line is intended, disable wrapping and remove unnecessary horizontal insets first. Reduce the font only if it still does not fit. Round 11 retained original fonts on slides 115–116 with this method; Round 10's slide 154 needed 24 pt after its 90,000-EMU insets were removed. Google PDF is the acceptance render; LibreOffice may substitute fonts. |
| An arrow drifts, points backwards, or crosses another node | Use the reference, adjacent builds, and the code or definitions to identify each direction and endpoint. | Replace malformed paths with native lines and arrowheads. Reserve space for editable branch labels. Check the presence of entry and return edges on each build. Slides 136 and 147 show how a similar layout can require different topology. |
| A subset or containment symbol covers a box label | Map every symbol to the relation it expresses and inspect all branches. | Move or rebuild each symbol as its own editable object in the gap between related boxes. Verify relation direction and visible spacing on every branch. Round 10 tests this on slides 155–156. |
| List markers wrap or a divider crosses the first row | Inspect the text run, list-marker style, row heights, and underline geometry. | For path identifiers referenced elsewhere on a slide, use dedicated editable label and value positions. Preserve the meaning-bearing path color and keep the rule above the first row. Round 6 verifies this across slides 173–175. |
| Raster and extracted-text checks disagree | Check the image crop, shape stacking, and exact frame boundaries. | Inspect the render and determine whether the content is an intrinsic screenshot, hidden by another shape, or clipped. Use native object readback for structure and a separate edit test for behavior. |
| A detail looks missing in a scaled preview | Inspect the actual Google PDF at presentation size, with a crop around the detail. | Cross-check PDF text and native structure before treating it as lost. Round 10's slide 155 diagram looked absent in a downscaled full-page view but was present in the PDF crop and text extraction. |

## Run and evaluate a Google roundtrip

Use the [paced Google Drive workflow](GOOGLE_DRIVE_ACCESS.md#run-a-low-volume-connector-roundtrip)
to import and export small pilots from Codex. The connector transfers the
deck and Google-rendered PDF. Run the visual and text checks below
regardless of how the PDF arrives.

1. Use a small representative deck covering photos, title wrapping, dense
   body text, code, formulas, arrows, and at least one PDF image slide.
   Export it locally first. Compare that render with the reference to
   identify defects that predate Google.
2. Use the [connector workflow](GOOGLE_DRIVE_ACCESS.md#run-a-low-volume-connector-roundtrip)
   or [browser upload](GOOGLE_DRIVE_ACCESS.md#upload-or-export-in-the-browser).
   Save a separate native deck and Google PDF for each revision. In a
   disposable copy, [test a direct edit](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits)
   when authorized. Check a title, an editable code line, or a diagram
   object and record the result separately from the PDF audit.
3. Run `pdfinfo <export.pdf>` to check the creator, page count, and canvas.
   Use `pdftotext -layout <export.pdf> -` to locate title anchors or compare
   code and symbols, `pdffonts <export.pdf>` to check embedded fonts, and
   `pdftoppm -scale-to 1024 -png <export.pdf> <stage>/google` to render
   comparison images. Do the same for the reference and the Linux render.
4. Match pages with titles and images before comparing them. Record any
   extra, skipped, reordered, or manually added pages explicitly. Normalize
   the canvas for comparisons while keeping its aspect ratio. Center a 16:9
   reference image on a 4:3 canvas if the PPTX did the same. Image-only
   slides have visual content even when PDF text extraction is empty.
5. Review three images side by side for any flagged page. Verify that
   photos maintain their intended framing, all meaningful words and
   symbols are visible, and arrows end at the right nodes. Extracted text
   can include material hidden behind other shapes and text clipped by the
   slide edge. At presentation size, check the last line, punctuation,
   numbered and lettered labels, and where separators cross lists. Labels
   cited in prose need enough size and contrast to find the matching item.
   Pixel differences can flag pages for review. Similar-looking sequential
   builds need a slide-list and title or content check to confirm order.
   Record the defect, its cause if known, what changed, and whether Google
   verified the fix. After a successful roundtrip, compare every affected
   slide in the first real batch before resuming broader conversion.
6. Compare with the previous Google PDF at the same raster size. Derive the
   planned change set from the ordered PPTX slide XML and from any shared
   images, layouts, or other parts that changed. Render both Google PDFs
   with the same Poppler settings and compare decoded RGB pixels on matched
   pages. Inspect each expected change and investigate any changes on
   untouched pages. Round 4 used `pdftoppm -scale-to 480 -png` for the
   full scan and larger crops for arrow tips, small labels, and clipped code.
   Use the per-slide source flags in `sources.json` when a defect appears
   in the combined reference, too.

### Compare the same slide in all three PDFs

Round 7 pilot page 4 corresponds to combined slide 107. Use the exact
pilot map the same way for each page you review. The commands below
render the source, local conversion, and Google result at one scale.
They also create Google text and bounding-box outputs for the same page.

```sh
pilot_review=$(mktemp -d "${TMPDIR:-/tmp}/cs408-review.XXXXXX")
pilot_prefix=out/combined/google-slides-pilot/cs408-conversion-pilot-round7
pdfinfo "$pilot_prefix-google.pdf"
pdftoppm -f 107 -l 107 -scale-to 1024 -png \
  out/combined/cs408-all-slides.pdf "$pilot_review/source"
pdftoppm -f 4 -l 4 -scale-to 1024 -png \
  "$pilot_prefix-linux.pdf" "$pilot_review/linux"
pdftoppm -f 4 -l 4 -scale-to 1024 -png \
  "$pilot_prefix-google.pdf" "$pilot_review/google"
pdftotext -f 4 -l 4 -layout "$pilot_prefix-google.pdf" "$pilot_review/google.txt"
pdftotext -f 4 -l 4 -bbox "$pilot_prefix-google.pdf" "$pilot_review/google-bbox.html"
```

Use the image comparison for cropping, overlap, contrast, and arrow
endpoints. Use extracted text for code, formulas, and missing labels.
For a suspected clipped last line, locate its last token in the same code
box and compare its bounding-box `yMax` to the frame's lower edge in PDF
points. Confirm the result visually. Compare the control with its previous
Google export at the same scale. Round 7 compared decoded RGB pixels
at a width of 480 pixels for its five controls.

### Record whether the round passed

- **Structure.** The input PPTX opens, its internal relationship targets
  resolve, the selected pages are in order, and the native deck and both
  PDFs have the expected mapped pages. Check the expected canvas or
  documented aspect-ratio treatment.
- **Fidelity.** The intended repair is visible, the slide teaches the
  same content and relationships as its source, and differences on
  controls are explained. Review each small pilot page at presentation
  size and zoom in on dense code and small diagram labels.
- **Editability.** Record separate native object types from structural
  readback. Record a live edit and its readback as a separate check.
  Document any image fallback and the source object it replaced.
- **Handoff.** In the next log entry record the local input and export
  links, native deck URL, page map, tested method, concrete results, and
  remaining defects. If a stage is blocked, record the last successful
  stage and the actual failure. Update the summary and open-work sections
  after the audit.

### Automate the repeatable local checks

Run the [pilot audit script](google-slides-pilot/audit_conversion_pilot.py)
after the local and Google PDFs are saved. It does not call Drive. It checks
PPTX ZIP integrity and internal relationship targets, verifies that the
page map matches the native presentation order, confirms control slide XML
is byte-identical to the baseline, reports changed slide parts, validates
PDF page counts, checks requested extracted text, and can compare mapped
control pages pixel for pixel at a chosen DPI. It checks controls and text;
manually inspect every repaired page at presentation size. It accepts both
the standard `pilot_page,combined_slide,role` map and the Round 16
`google_slide,keynote_slide[,role]` map.

The Round 10 invocation was:

```sh
python3 out/combined/google-slides-pilot/audit_conversion_pilot.py \
  --baseline-pptx out/combined/google-slides-pilot/cs408-editable-part-01-round4.pptx \
  --pilot-pptx out/combined/google-slides-pilot/cs408-conversion-pilot-round10-rev6.pptx \
  --map out/combined/google-slides-pilot/cs408-conversion-pilot-round10-rev6-map.csv \
  --linux-pdf out/combined/google-slides-pilot/cs408-conversion-pilot-round10-rev6-linux.pdf \
  --google-pdf out/combined/google-slides-pilot/cs408-conversion-pilot-round10-rev6-google.pdf \
  --baseline-google-pdf out/combined/google-slides-pilot/cs408-editable-part-01-round4.pdf \
  --dpi 120 \
  --expect-text "1:Game Plan" \
  --expect-text "2:CFG" \
  --expect-text "3:Edge-Pair Coverage" \
  --expect-text "4:Simple Round Trip Coverage"
```

The script requires Python, Pillow, and Poppler's `pdfinfo`, `pdftotext`,
and `pdftoppm`; package and XML checks use Python's standard library. A
successful audit reduces repeated mechanical work but does not certify visual
quality or live object editability by itself.

Round 16 uses this command to verify the Keynote slide sequence, repaired
PPTX package, two extracted-text expectations, and an unchanged Google page:

```sh
python3 out/combined/google-slides-pilot/audit_conversion_pilot.py \
  --baseline-pptx out/combined/google-slides-pilot/cs408-fall-test-anatomy-round15.pptx \
  --pilot-pptx out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16.pptx \
  --map out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv \
  --google-pdf out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review/google-presentation.pdf \
  --baseline-google-pdf out/combined/google-slides-pilot/cs408-fall-test-anatomy-round15-review/google-presentation.pdf \
  --expect-text "2:HW1" \
  --expect-text "4:When to stop testing"
```

The current run passes. Google slide 7's PPTX XML is byte-identical to Round
15, and its PDF page is pixel-identical at 120 dpi. The repair script now
preserves the original XML bytes on any slide whose canonical XML did not
change; this keeps serialization noise from obscuring unchanged-slide checks.

## Integrate verified repairs into a full batch

Start from the latest full-batch PPTX. For Part 1 that is
Round 4 (recorded local artifact: `google-slides-pilot/cs408-editable-part-01-round4.pptx`; may be absent from this checkout).
The Part 1 candidate with the merged work from Rounds 5–11 is still open.
Use the newest verified change to each slide. Later control pages
confirm earlier repairs. The table lists where each repair last changed.

| Version to carry forward | Combined slides |
| --- | --- |
| Round 5 | 19, 36, 230, 232, 251 |
| Round 6 | 73, 136, 147, 173–175 |
| Round 7 | 103, 107, 121, 134–135, 253 |
| Round 8 | 77–78 |
| Round 9 | 99–102 |
| Round 10 | 154–156 (153 is an unchanged control) |
| Round 11 | 115–116 (114 is an unchanged control) |

Apply the repair functions to the matching slides in the full package
or copy only the necessary slide edits and related assets. Reuse the
full presentation's ordered slide list and keep its notes and layouts.
For added media, update the target slide's relationships and package
content types. Verify that every relationship still resolves. Copying a
standalone pilot's presentation part would substitute its shorter slide
order for the full batch.

Round 8 adds no media or package relationships. For its two slides, the
current pilot's repaired parts are `ppt/slides/d02_slide64.xml` and
`ppt/slides/d02_slide65.xml`. Preserve the full batch's presentation order,
notes, and other relationships when carrying them forward.

Round 9 adds no media or package relationships. Its repaired source parts
are `ppt/slides/d03_slide29.xml`, `d03_slide31.xml`, `d03_slide33.xml`, and
`d03_slide44.xml`. Their CFG arrow shafts and heads remain separate native
freeforms. Slides 100–102 store diagram elements in groups; when editing a
grouped slide, preserve its group transform and insert a new head beside its
shaft within that same group. The Round 9 controls, 98 and 104, are byte
identical to the Round 4 baseline. Round 10 changes only slides 154–156;
slide 153 remains unchanged and its Google render matches the Round 4 PDF
pixel for pixel at 120 dpi. Round 11 changes only slides 115–116; slide 114's
XML is unchanged and its Google render matches the Round 4 PDF pixel for
pixel at 120 dpi. If animation states are expanded during integration,
update the slide list and page map while keeping the source deck and topic
whole.

Render the assembled candidate locally and check the change set against
the verified fixes. Import it as a new native deck, verify the full count
and page order, and compare one Google PDF with the prior full-batch
export. Inspect every changed slide in the full-size context. Switch to
the new baseline after that audit and carry forward any remaining
issues. Apply the same process to the other batches and establish each
batch's own reference and regression controls.

## Convert the selected collection in order

The source-selection decision is complete for all 57 candidate rows. Use Fall's
complete source wherever Fall covers a topic, plus the six complete older-only
topics recorded in `older-topic-selection-audit.csv`. Do not repeat the topic
analysis or build all final batches at once. Complete the current pilot, make
only the high-level boundary outline needed for the 16-batch sequence, then
finish each batch 100% before beginning the next.

1. **Complete: Round 16 review and repair.** All 38 mapped pages have close
   review. The final 5,101,352-byte Google PDF, page map, contact sheets, and
   slide 25 code comparison are saved in
   `google-slides-pilot/cs408-fall-test-anatomy-round16-review/`. Slide 6's
   quote/build and slide 21's system-test material are kept as newer content
   from the Keynote-derived source; the September PDF predates them.
2. **Complete:** The ordered outline of **16 contiguous conceptual batches**
   is recorded in [BATCH_BOUNDARIES.md](BATCH_BOUNDARIES.md). Keep
   original source decks and topics whole and in source order. Use the course
   schedule and homework sequence to place boundaries roughly by lecture week;
   place related syllabus/homework material with its topic where order allows.
   Counts and sizes vary; do not target 559 slides or move material to make
   equal blocks.
3. Work on Batch 1 only. Create its detailed output-to-source/build map,
   add one full-slide, solid pale-yellow (`#FFF2CC`) editable divider before
   every original source deck, including the first deck in the batch. Center
   the exact filename in 24 pt bold Arial and the following topic in 28 pt
   regular Arial. Include explicit DrawingML rectangle geometry on generated
   text boxes and map each divider as a generated slide. Expand meaningful animations into ordered
   static states, convert the selected source material, and carry forward
   only repair rules that fit the source/layout. Fix text-fit issues by
   inspecting box geometry and font size; use image fallback only for the
   smallest unreliable element as a last resort.
4. Validate the current batch locally: package integrity, relationships,
   notes, slide count/order, and its page map. Import one full-size native
   working deck directly into the shared Drive root (the parent folder above
   `Pilots`) and label it `WIP - needs fixes`. Read back slide order,
   editability, and notes. Use `Pilots` only for small isolated test sets.
5. Export the WIP deck's Google PDF and inspect every page against the best
   available exact-revision source. Apply confirmed fixes in that same native
   deck, then refresh the affected PDF checks and update the map and reusable
   rules. Rename the deck as accepted only after the full acceptance gate.
6. Only after Batch 1 is accepted, repeat the same full process for Batch 2;
   continue sequentially through Batch 16. Do not upload a later final batch
   before completing the current one.
7. Aim to keep each batch PDF below 10 MB when the whole-topic boundaries
   naturally permit it. If a real batch exceeds the direct export limit, use
   the documented no-curl LRO or authenticated-browser route for that batch.
   Do not run a separate >10 MB test, use a shell downloader, or split a deck
   or topic solely to meet the byte limit.

The manifest records each batch's exact source decks, topic labels, slide
range, count, PPTX size, map, associated syllabus/homework materials, and cut
rationale. Existing nine-part files are legacy comparison artifacts; they are
not the new 16 final batch definitions.

## Roundtrip log

### Round 1 — checked

The Google export (recorded local artifact: `google-slides-pilot/cs408-editable-pilot.pdf`; may be absent from this checkout) contains
17 pages. Original pilot slides 1–3 map directly to Google pages 1–3. Page 4
is the user-added slide. Pilot slides 4–16 map to Google pages 5–17. All 16
originals were found in order. Use the [slide map](google-slides-pilot/slide-map.csv),
reference PDF (recorded local artifact: `google-slides-pilot/cs408-pilot-reference.pdf`; may be absent from this checkout), and
Linux render (recorded local artifact: `google-slides-pilot/cs408-pilot-linux.pdf`; may be absent from this checkout).

| Pilot slide | Round 1 Google page | Finding |
| --- | ---: | --- |
| 1 | 1 | Google used the requested fonts, but stretched the implicit photo background instead of following the reference crop. The title became smaller and went from two lines to one. |
| 2–3 | 2–3 | Duplicate objectives and part of the coverage title already overlap or clip in the source-derived reference and also do so in Google. |
| 4–6 | 5–7 | The prime-path figures have misplaced arrows. Page 5 also makes the angled callout visible outside its box. The happens-before example overlaps the explanatory text in both the baseline and Google. |
| 7–8 | 8–9 | Google uses the intended headline font, but the layout changes. The bug report slide's last caption line is pushed to the bottom edge and its ending is missing from PDF text extraction. |
| 9–11 | 10–12 | The logic lattice's symbols, symbolic-execution photo slide, and symbolic-execution code survive. The existing flow-graph connectors on slide 11 warrant visual review when that lecture is converted. |
| 12–14 | 13–15 | Google splits the two “information” headings across lines and makes the SMT callout nearly illegible. The sign lattice and path-sensitivity example also have overlaps already visible in the reference. |
| 15–16 | 16–17 | The verification slide reflows but stays legible. The widescreen tutorial is centered and remains an image. |

### Round 2 — checked

The revised pilot (recorded local artifact: `google-slides-pilot/cs408-editable-pilot-round2.pptx`; may be absent from this checkout)
produced this Google export (recorded local artifact: `google-slides-pilot/cs408-pilot-round2-linux_download.pdf`; may be absent from this checkout).
The PDF reports Google as its creator and identifies the revised pilot in
its title. It has 16 pages in the original pilot order on a 1,024 × 768-point
canvas. The Round 1 user-added page is absent, so Round 2 page numbers match
the [pilot slide map](google-slides-pilot/slide-map.csv) directly.

This pilot makes 11 targeted changes. It crops the course photo explicitly
and separates its editable title, rebuilds the overlapping objectives as a
readable grid, moves the coverage title clear of the stripe, and redraws the
two prime-path diagrams with native shapes. It sets aside a column for the
happens-before definition, removes old titles behind photos on slides 7–8,
and fixes the caption boundaries. It also widens the data structure labels
and the SMT callout, rebuilds the sign lattice, and removes an unrelated
overlapping code box from the path-sensitivity example.

| Pilot slide | Result in the second Google export |
| --- | --- |
| 1–3 | The explicit photo crop holds, the two-line title fits, and the objectives and coverage title are fully visible. |
| 4–5 | The rebuilt arrowheads visibly land on the intended graph nodes. The observation and pseudocode stay inside their boxes. |
| 6 | The definition and the thread boxes are readable. The bottom program box loses its final numbered ellipsis because Google wraps its opening comment. Both thread-start calls remain visible. |
| 7–8 | The headlines fit and the bug report caption is fully visible, including “What’s a dev to do?” |
| 12–13 | Both information headings and the full SMT query and model fit. The sign lattice no longer overlaps its surrounding labels. |
| 14 | The unrelated code overlay is gone. Google wraps the method signature and puts the last brace slightly below the code box. All code and the explanation are visible. |
| 9–11, 15–16 | The five untouched slides render pixel-for-pixel the same as Round 1 at the same raster size. Slide 11 still has the pre-existing misrouted symbolic-execution graph arrows. |

[Round 3](#round-3--batch-import-passed-other-slides-still-need-repair)
carried Round 2's crop, text layout, and native arrow approach into a test
copy of editable Part 1 (recorded local artifact: `cs408-editable-part-01.pptx`; may be absent from this checkout), on
combined slides 1, 14, 84, 158, 161, and 243. The bottom program box on
243 was expanded to fit five lines even when the comment wraps.

When converting the later batches, rebuild the symbolic graph on combined
slide 705 from the code, with L2 leading to C3, C3 branching to C4 and C10,
and each branch reaching its matching return. Give the code box on
combined slide 982 enough width for the method signature and enough
height for its final brace. Include both in their respective batch checks.
This result verifies the visual rendering of the pilot. The
[Round 4 procedure](#round-4--checked) lists the live editability checks
still to run.

The revised deck passed the ZIP, slide order, media, and speaker-note
checks and rendered all 16 slides in
LibreOffice (recorded local artifact: `google-slides-pilot/cs408-pilot-round2-linux.pdf`; may be absent from this checkout). For an exact
rebuild from the first pilot, run this from the repository root with
Python, Pillow, and lxml available:

```sh
python3 out/combined/google-slides-pilot/rebuild_round2.py \
  --output out/combined/google-slides-pilot/round2-rebuilt.pptx
```

The rebuild script is specific to the 16-slide pilot and its original shape
IDs. Use the procedure above to identify equivalent shapes in the full
collection.

### Round 3 — batch import passed, other slides still need repair

The Google export (recorded local artifact: `google-slides-pilot/cs408-editable-part-01-round3.pdf`; may be absent from this checkout)
matches the title of the Part 1 test deck (recorded local artifact: `google-slides-pilot/cs408-editable-part-01-round3.pptx`; may be absent from this checkout).
It has 260 pages on a 1,024 × 768-point canvas. PDF integrity checks passed.
Page-by-page thumbnail matching against the
Linux render (recorded local artifact: `google-slides-pilot/cs408-part-01-round3-linux.pdf`; may be absent from this checkout) and the
seven lecture boundaries found no omitted or reordered pages. Here, a
page number is also its one-based slide number in the combined collection.

Compared at the same raster size, Google pages 1, 14, 84, 158, and 161
match their Round 2 counterparts pixel for pixel. On page 243 both
thread-start calls and the final numbered ellipsis are visible in Google,
which verifies the five-line code box repair. The cover photograph
remains its own picture, and the new text, code, and graph elements in
the PowerPoint are separate objects. The PDF check verifies appearance.
Live Google editing still needs to be tested on a title, a code line,
and a diagram element.

All 260 pages were rendered and scanned. The following are representative
defects found at the end of Round 3 outside the six repaired examples.
Use the [historical Round 16 open-work snapshot](#open-work-after-round-16-superseded-by-round-17) for
remaining Part 1 work.

| Slide(s) | Finding | Repair to try |
| --- | --- | --- |
| 24 | The outage article screenshot from the reference is missing. The PPTX slide `ppt/slides/d01_slide33.xml` has an empty shape tree, and both exports are white. This loss happened before Google. | Recover the screenshot's 884 × 723 image and soft mask from the reference PDF or recover the original asset. Insert it as a selectable picture at the source position. The source slide already used an image. |
| 16–17 | Requirements, Design, and Deployment point at the same montage image in the PPTX. The reference uses individual illustrations. Labels also break mid-word. | Restore the separate illustrations from source and fit the labels as native text. Check the build on slide 17 separately. |
| 69–73, 77–78 | Examples include split labels, code and text collisions, and arrows crossing the RIPR and scientific method diagrams. The most serious arrow drift is visible in both Linux and Google. | Match intended endpoints to the reference, rebuild paths with native edges, and give adjacent labels explicit space. |
| 99–107, 115–125, 127–145, 157–181 | Broken CFG and prime-path arrows recur on slides and builds outside the repaired examples. Pages 158 and 161 demonstrate the fixes. Representative failures are 99, 102, 104, 124, 137, 160, and 162. | Reuse validated native node and edge templates across matching graph families. Verify each build's graph, branch labels, and semantics independently. |
| 134–147, 155–156 | Subset symbols land inside coverage boxes on examples including slides 134 and 146, obscuring their relationships. | Give each relation its own native text box between the nodes and verify the sequence against the source. |
| 149, 233 | The photo covers the title on 149. The lock-set photo obscures the title and lecture content on 233. In the PPTX the relevant picture follows the text in each shape tree. | Move the photo behind the editable content, preserve its crop, then check fit and contrast. |
| 230, 232, 242, 244 | The dynamic-analysis diagram is distorted on 230, the labels collide on 232, and the adjacent happens-before builds still overlap on 242 and 244. | Restore the intended picture layers, rebuild diagram arrows as native lines, and adapt slide 243's separate text column to the other builds. |

Five Google pages had no extractable text. Four still show imagery
(21, 25, 205, and 206); slide 24 is the only blank render. Slide 205 shows
only the opening panel while 206 shows the complete comic. Check the
intended reveal against the Keynote source before filling early builds.
Slide 6's empty grading table also appears in the source. These examples
show why a missing text extraction or visual difference alone is not a
defect.

**Batch decision:** The six targeted repairs survive a full-size import.
Part 1 still needs a source-aware repair pass before it is ready to use as
the edited course deck. Prioritize missing or obscured content and wrong
graph edges. Prefer native text, pictures, shapes, and arrows. Use raster
fallback only for individual elements that cannot be restored reliably.

### Round 4 — checked

The Google export (recorded local artifact: `google-slides-pilot/cs408-editable-part-01-round4.pdf`; may be absent from this checkout)
reports Google as its creator and matches the title of the
Round 4 PPTX (recorded local artifact: `google-slides-pilot/cs408-editable-part-01-round4.pptx`; may be absent from this checkout). It
passed a PDF syntax check and contains all 260 pages in order on a
1,024 × 768-point canvas. Page numbers match combined slide numbers. The
260-page Linux render (recorded local artifact: `google-slides-pilot/cs408-part-01-round4-linux.pdf`; may be absent from this checkout)
and the combined reference (recorded local artifact: `cs408-all-slides.pdf`; may be absent from this checkout) were used to review
each edited slide and selected defects elsewhere in the batch.

Compared with the Round 3 Google PDF at the same 480-pixel width, exactly
the 47 pages edited in the PPTX changed. The other 213 match pixel for
pixel, including the six Round 3 fixes on 1, 14, 84, 158, 161, and 243.
Slides 21, 24, 25, 205, and 206 have no extractable text. All five show
images, including the recovered screenshot on 24. There are no blank
renders.

The PDF embeds Bebas Neue, Roboto Condensed, Source Sans 3, Arial, Roboto
Mono, Source Code Pro, and other fonts. On 202–203, the check and cross
marks missing in the Linux render are visible in Google. Use the Google
render to decide where glyphs actually need replacement.

| Slide(s) | Verified in the Google PDF | Follow-up |
| --- | --- | --- |
| 16–17, 24 | Separate illustration crops and four one-line labels survived. The four green checks rebuilt as native shapes on 16 are visible. The central overlay on 17 covers the same middle illustrations as the reference. Page 24 shows the original outage article. | Reuse the original picture object, its crop, and its soft mask where present. On 24 the original slide content was a standalone 884 × 723 screenshot. |
| 69 | Testing and debugging each fit on a single line. | Reuse the fixed-size one-line text approach for short photo labels. |
| 103–106, 108, 127–128, 130–132, 157 | The fork and return loop now reach the intended nodes, including the lower graph on 128. Google shows the arrowheads more clearly than the local render. | On 103 the code and hint still crowd each other, and the last code line is near the slide edge. On 128 the inset and standalone B5 box are visually misaligned with the reachability equations. Lay out each answer beside its own equation and verify the intended reveal for `reach_G(7)`. On 130–132 verify the stray “The first” bullet against the native source. It appears in both renders and is absent from the matching original PDF pages. |
| 134–135, 146–147 | The labels fit and every subset symbol is visible in the gap between its boxes. | On 134–135 the examples still touch the code box, and the final brace drops below its border to the page edge. On 147 the smaller fork graph still has misrouted edges. Preserve that graph's topology when adapting the arrow repair. |
| 137–145, 160, 162–175 | The edge-pair and prime-path graphs show the intended branch directions, including C5 → B6 and the B6 → C5 loopback on builds with that edge. Page 160 preserves the stage without the loopback and shows the full question. All eleven pseudocode builds on 162–172 display the final return inside the code box. | The letter and number markers in the path and algorithm lists are small in presentation view. On 173–175 all a–i markers are present at magnification, but the header divider falls between the first and second paths. Place it above the first path and keep the letter markers and their color-coded references readable. |
| 149, 233 | The full coverage title appears over the photo on 149. The lock-set title and all the bullets on 233 are visible, including the final candidate-locks line. The light panel is behind the body text. | Reuse the photo → contrast panel → editable text order where a background obscures content. |
| 242, 244 | The definition is readable in its own column. The two thread labels fit, both thread-start calls and the final ellipsis are visible, and the code stays inside its boxes. | The long diagonal on 244 still runs through or beside the second event column to the bottom edge. It is also in the local and combined reference renders. Check the intended event endpoints in the Keynote build before redrawing it. |

ZIP and ordered slide XML checks found six new image assets and three
updated slide relationship files. Speaker-note parts are byte-identical
to Round 3. The 47 repairs retained ordinary text, lines, and shapes as
PowerPoint objects. No whole-slide render was introduced. For live
editability, use a disposable copy of the native Google deck and test
editing a label on 16, selecting the screenshot on 24, changing code on
243, and selecting an edge and a node independently on 128 or 173. Undo
the test edits before exporting the next verification PDF.

#### Part 1 repair queue after Round 4

Prioritize missing content and misleading graphs. The following findings
were checked against both the Linux render and the combined reference.
Use the original Keynote slide or matching Apple export when the reference
also contains the problem.

| Slide(s) | Finding and next repair |
| --- | --- |
| 19, 36, 230 | Page 19 lost the Ariane 5 report excerpt. Its PPTX contains the background photo as its only picture, while the matching PDF shows the excerpt over it. Recover the excerpt asset and restore its light backing. On 36 the imported portrait has a white rectangle at the left that obscures the heading. Recover the intended crop or silhouette and place it at the right. On 230 the main image is entirely off-canvas in the PPTX and its arrows cross the slide. Restore the separate images from the original export and rebuild the title, labels, and arrows as editable objects. |
| 70, 73, 77–78 | Separate the crash example from the surrounding bullets on 70. Rebuild the RIPR and scientific-method diagrams on 73 and 77–78 from the original endpoint pairs. Widen the RIPR labels and preserve the different test nodes in the two scientific-method builds. |
| 99–102, 107, 115–121, 123–125 | CFGs have misplaced edges and examples of broken `true`/`false` labels. Trace each branch against the visible code. Reuse geometry for matching series such as 107 and 121 after checking each build. Keep separate entry arrows, terminal nodes, and branch labels. |
| 136, 147, 154–156, 159, 176–182, 186 | Check these remaining coverage diagrams and lattices. In particular 136 and 147 need the fork without the C2 loop. The 176–177 example and 178–179 counterexample differ by the self-loop at node 3. Slides 180–182 share another topology. Give each subset relation its own space on 155–156, 178–179, and 186. Preserve both relation direction and meaning. |
| 232, 238, 251, 253 | Separate the two photo labels on 232, give the figure labels on 238 room and contrast, and keep both words and the caption in frame on 251. On 253 the compiler screenshot lost its rotation and was squashed. Keep its aspect ratio, preserve legibility, and respect the intended overlay on the source code. |
| 2, 10, 13, 15, 18, 39, 48, 50, 60, 194, 202–203, 214, 224–225, 245–246, 256–257 | Review these layout and build examples before publishing Part 1. Issues include clipped footer or callout text, title and body overlays, thread and code box crowding, and labels that wrap at the slide edge. Several problems already appear in the combined reference, including the overlays on 10, 39, 214, and 224–225. Confirm which layers belong to each native build before removing duplicates. |
| 205–206 | **Resolved 2026-11-24.** The combined reference PDF repeats the completed comic, but that PDF does not preserve this Keynote build. The latest Keynote export shows the first panel followed by the complete comic; the Round 4 Google PDF shows the same sequence. Keep the two cropped picture objects as separate static build slides; no repair is needed. Details below. |

#### Animation/build audit: combined slides 205–206

The source map assigns these positions to `06-408st-concurrency.key`
(`visible_indices` 18 and 19); the second is explicitly marked as a Keynote
page in `original_pdf_page_flags`. The paired source PDF is a static export and
shows the completed four-panel comic on both corresponding pages, so it is
not a reliable reference for this reveal.

The latest saved Keynote is dated 2026-02-03 13:22. A Linux LibreOffice
export of that `.key` file is retained temporarily at
`out/.build/06-408st-concurrency.pdf`. Its pages 19–20 show (1) the first
comic panel and (2) the completed four-panel comic. The numbered Keynote
indices and PDF export page numbers differ here; identify the states by
their visible contents, not by assuming those numbers are identical.

The Round 4 Google PDF at pages 205–206 reproduces those two states in the
same order: slide 205 has the first panel, slide 206 has all four panels.
The two PPTX slides use distinct crop/placement settings on the same source
image, so they remain picture objects rather than flattened full-slide
screenshots. The 2,235-page combined reference PDF showing the full comic on
both pages is a known static-PDF limitation, not a Google conversion defect.
This check establishes the rule for this family: when the newest Keynote
contains a staged build, use its visible build sequence and verify it in the
Google PDF; do not collapse the sequence to match a static older PDF.

For asset recovery, the image names below refer to the resource dictionary
on the stated page of the combined PDF. Inspect what the page paints and
its transformation and clipping path. The resource dictionary can include
images from other pages of the same source deck.

- On 19, `/Im21` is the report excerpt and `/Im20` is its shadow. Use
  `/Im21` with its soft mask, and put the editable headline above it.
- On 36, `/Im32` is the background and `/Im33` is the portrait. On 230,
  `/Im4` is the background and `/Im6` is the portrait. Both portrait
  bitmaps include a white background. Recover each silhouette using the
  source clip and keep the resulting picture separate from the text.
- On 253, `/Im13` is the 882 × 414 compiler screenshot. The reference
  tilts it by about 12° and keeps its aspect ratio.

**Batch decision.** Use Round 4 as the next repair baseline. Apply the
validated crop, picture layering, spaced relation labels, and explicit
line-and-arrowhead patterns to matching slides. The Part 1 deck needs
another targeted repair and a Google check before wider rollout. Keep
whole-slide raster fallback as the last resort described above.

Rebuild Round 4 from the Round 3 PPTX and combined reference using Python
with pikepdf, Pillow, and lxml installed.

```sh
python3 out/combined/google-slides-pilot/rebuild_round4.py \
  --output out/combined/google-slides-pilot/round4-rebuilt.pptx
```

The script uses slide-specific shape IDs and PDF image resource names. Use
the verified layouts and topology as examples when repairing other pages.

### Round 5 — recovered pictures and text overlays

Imported the 10-slide PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round5.pptx`; may be absent from this checkout)
into the shared folder as a [native deck](https://docs.google.com/presentation/d/16Xp_ZVazWG6Al8EPX5HHOHFRS9To2lMwnFN5hVhVYIA/edit).
The Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round5-google.pdf`; may be absent from this checkout)
and Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round5-linux.pdf`; may be absent from this checkout)
each have 10 pages. In export order the combined slide numbers are
16, 19, 24, 36, 149, 230, 232, 233, 251, 253. All four controls, 16, 24,
149, and 233, match Round 4 pixel for pixel at 480 pixels wide.

| Combined slide | Result in Google |
| --- | --- |
| 19 | The Ariane 5 report excerpt is back at the source crop. The title and headline remain editable text over the separate recovered picture. |
| 36 | The clipped portrait silhouette is restored to its source position. The goal statement and three smaller labels are visible. |
| 230 | Both original pictures are present as separate images. The redesigned title and callouts are native text, and the two arrows lead to their respective explanations. |
| 232 and 251 | Explicit line breaks and contrast panels keep both analysis names and the full monkey caption readable. The underlying pictures and their intrinsic captions keep their crops. |
| 253 | The screenshot keeps its aspect ratio beside the editable Rust code. The last brace crosses the code box's lower border in Google despite fitting in Linux. Round 7 retests it with more vertical reserve. |

For a missing or incorrectly clipped picture, find its `Do` operation in
the reference PDF content stream. Isolate that draw and the graphics-state
operations that place and clip it, render it against transparency, crop to
the alpha bounds, and place that cropped image back at those bounds.
Only the original picture is rasterized by this procedure. Verify it on
both rectangular and freeform clips. Slides 19, 36, and 230 passed.
If an image needs no special clip, keep its original aspect ratio and
use a separate editable box or panel for any overlapping instruction.

### Round 6 — arrows, code layout, and path lists

Imported the 13-slide PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round6.pptx`; may be absent from this checkout)
into the shared folder as a [native deck](https://docs.google.com/presentation/d/1ktrcDqs0WSbptAOs1zYYloQpyTmSkKovQ-MCzv8e81c/edit).
The Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round6-google.pdf`; may be absent from this checkout)
and Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round6-linux.pdf`; may be absent from this checkout)
each have 13 pages. In export order the combined slide numbers are
69, 73, 103, 128, 134, 135, 136, 147, 162, 173, 174, 175, 243. All four
controls, 69, 128, 162, and 243, match Round 4 pixel for pixel at 480 pixels
wide. Control 128 preserves its known association issue.

| Combined slide(s) | Result in Google |
| --- | --- |
| 73 | All four RIPR arrows meet the intended shapes and the full labels fit. The skill of recovering edge endpoints transfers from CFGs to a diagram of overlapping sets. |
| 103, 134–135 | Prompts and examples no longer collide with the code. On 103 the final statement still crosses the lower border. On 134–135 the closing brace meets the lower border. Round 7 retests both layouts. |
| 136 and 147 | Both forks have legible arrows. Page 136 has no return edge. Page 147 has B4 → C1, matching its example of a graph with a loop. Counting edges and checking code or examples before reusing a template preserves this difference. |
| 173–175 | Nine editable row labels a–i and all nine paths are readable. The rule above the first row stays clear of the text and the original color keys survive. Read the color from the path's text run. The paragraph's automatic list-marker color may differ. |

Both pilots used an ordered subset of the Round 4 PowerPoint and preserved
all selected slides' package dependencies. The native Slides readback
showed distinct objects for the repaired pictures, code, labels, and arrows.
Use an unchanged slide from the same deck to detect unintended changes in
theme, crop, or text layout when making a subset. These pilots did not
replace the 260-slide baseline.

### Round 7 — code clearance and transfer to a new graph

Imported the 11-slide PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round7.pptx`; may be absent from this checkout)
into the shared folder as a [native deck](https://docs.google.com/presentation/d/1nqcLTekLf4qHB2GYHv7howOfEEi6wvCcx4TBeKs_JQw/edit).
The Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round7-google.pdf`; may be absent from this checkout)
and Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round7-linux.pdf`; may be absent from this checkout)
each have 11 pages. In export order the combined slide numbers are
19, 73, 103, 107, 121, 134, 135, 147, 175, 230, 253. Native readback and
PDF content checks confirmed the same order. Five control pages matched
their prior Google render pixel for pixel at 480 pixels wide. Slides 19
and 230 matched Round 5, and 73, 147, and 175 matched Round 6.

| Combined slide(s) | Result in Google |
| --- | --- |
| 103 | The hints remain clear of the code. The code box starts higher, with room above the bottom border for the full print statement and its BB5 label. |
| 107 and 121 | The entry and branch edges reach their target nodes, the true and false labels fit, and both example paths still match the code. The separated body and code layouts work in the first lesson and the later review. |
| 134–135 | The final brace is inside the frame on both builds. The test-case inputs and subset relationships are legible. |
| 253 | The Rust snippet and its final brace fit inside the code frame. The diagnostic keeps its aspect ratio beside it. Screenshot detail remains small at presentation size. |

The six repaired code boxes leave 27–39 points between the last token
and the lower border in the 1,024 × 768-point Google PDF. Reserve room
above and below the code and give long lines enough width. Tuning
paragraph spacing or box geometry can preserve the existing font size.
Check the rendered bottom line and measure its PDF bounding box. Round 5
and Round 6 both showed that a line can be present in extracted text
while crossing its frame. This also applies to a closing brace or a
comment at the end of a line.

To reuse a graph repair, match the endpoints to the source code and test
examples, explicit entry and exit arrows, branch labels, and any
loopback. Check for surrounding paragraphs that change their wrapping
in Linux and in Google. Slides 107 and 121 use the same verified branch
structure with different title and text styling.

#### Open-work snapshot after Round 7 (superseded by Round 8)

This is the queue as it stood before Round 8. Slides 77–78 were repaired in
that round; use the [historical Round 16 open-work snapshot](#open-work-after-round-16-superseded-by-round-17) for
remaining work.

- Merge the Google-verified repairs from Rounds 5–7 into a new 260-slide
  Part 1 candidate using the [integration table](#integrate-verified-repairs-into-a-full-batch).
  Recheck a full-size import before applying the rules across the remaining
  batches.
- Resolve the association between the inset, B5 box, and equations on
  slide 128. Check the Keynote build for the intended reveal on 205–206
  and the endpoints of the timeline line on 244.
- Repair diagrams still outside these pilots, including 77–78, 99–102,
  115–120, 123–125, and 176–182. The subset diagrams on 155–156, 178–179,
  and 186 still need their symbols repositioned with the correct
  direction. The [Round 4 repair queue](#part-1-repair-queue-after-round-4)
  also lists remaining layout problems, including 70 and 238.
- Recheck the diagnostic on 253 at projected size. For cases where small
  screenshot details carry the lesson, allow a larger frame or preserve
  the full image with an editable excerpt beside it.
- Test one actual Google Slides edit and read it back on a disposable
  copy. Native readback in these three rounds confirmed the object types.
  The export path for PDFs above the 10 MB standard API limit still
  depends on the session being able to materialize a streamed file.

### Round 8 — scientific-method arrows and text

The [first Round 8 deck](https://docs.google.com/presentation/d/1gs5aMoT0LRHL4I1Hqn0zrBJK_7gunseGQqDEntTna-8/edit)
was a three-slide pilot in order 69, 77, 78. The [page map](google-slides-pilot/cs408-conversion-pilot-round8-map.csv)
identifies slide 69 as a control and slides 77–78 as repairs. The first
Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round8-google.pdf`; may be absent from this checkout)
exposed two Google import differences: some arrowheads on freeform lines
were missing, and text inside the blue sets wrapped at different words and
sat too high.

Revision 2 retained the text, nodes, ellipses, and other shapes as separate
editable objects. It rebuilt the seven arrows on slide 77 and eight on 78
from the matching vector paths in the combined reference PDF. Each shaft
and its filled triangle arrowhead is its own editable freeform. Explicit
text lines and a corrected text-box inset and width keep the labels in the
same positions and lines in Google. The one-line “All Final Program Output
States” label also uses a Google-safe font size and family. No diagram was
flattened to an image.

The corrected PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round8-rev2.pptx`; may be absent from this checkout)
and Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round8-rev2-linux.pdf`; may be absent from this checkout)
each have three pages. The [revision 2 native deck](https://docs.google.com/presentation/d/1vtFHD5zVx5Kgqrl6qT8n1GEIHa8_PRmqnKksEin2hgQ/edit)
read back three slides in order and preserved the diagram text as text boxes
alongside custom and ordinary shapes. Its Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round8-rev2-google.pdf`; may be absent from this checkout)
identifies Google as creator, has all three 1,024 × 768 pages, and shows the
arrowheads and explicit line breaks. It is 107,450 bytes. The unchanged
slide 69 control matches Round 4 Google page 69 pixel for pixel at 480 pixels
wide. Google word bounds for the blue-set labels now match the source on
both lines horizontally and on the first line vertically; Google's second
line sits about 9 points lower than the source because of its line metrics,
but remains inside the ellipse and does not collide with another object.

The first and corrected native decks both remain in the shared test folder
so the observed failure and repair can be compared. Drive requests were
serial with 3–4 second pauses between calls. No rate limit occurred. The
round validates this vector-path method for the two scientific-method
slides; Round 9 separately tests its use on CFG diagrams.

### Round 9 — control-flow graphs

The [Round 9 map](google-slides-pilot/cs408-conversion-pilot-round9-map.csv)
keeps slides 98 and 104 as unchanged controls and tests four CFG diagrams on
99–102. The first PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9.pptx`; may be absent from this checkout)
and first Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9-google.pdf`; may be absent from this checkout)
showed the source arrow connectors crossing nodes or labels after import.
Google also split branch labels across lines. This first deck remains in the
[shared test folder](https://docs.google.com/presentation/d/1T6Va6BZz_BubkjycPFDc_Sb8CmKnA9DvOJ7mXWie9qs/edit)
as the failure example.

Round 9 reused the source-vector method from Round 8. It extracted each
orange shaft and arrowhead from the corresponding source-PDF SVG, then
rebuilt them as separate editable freeforms in the PPTX. The four CFGs use
8, 13, 8, and 10 shafts, respectively, with a matching separate arrowhead
for each. Slides 100–102 store the objects inside PowerPoint groups. The
rebuild code now traverses nested group children and inserts each head next
to its shaft without flattening or removing the group. The group transforms
on these pages are identity transforms, so the source-PDF coordinates map
directly to slide coordinates.

The first repair fixed the graph paths and one-line true/false labels, but
Google's render also clipped the last letters of “Program Text” and “CFG” on
slide 99, clipped white “CFG w/o BBs” and “CFG w/ BBs” labels against blue
arrowheads on slide 100, and placed slide 102's last brace a few points below
its dashed code frame. The final PPTX uses no-wrap text with zero side insets
for short labels, two explicit lines for the white labels on slide 100, and
safe 32-point Arial labels for “Program Text” and “CFG.” It brings those blue
arrow labels to the front. The slide 102 code frame grows by 8 points to
contain the brace while leaving the code text and numbering intact. All of
these remain editable text or shapes; no slide was converted to an image.

The intermediate [revision 3 deck](https://docs.google.com/presentation/d/1RcpJFFAk1Se4I_8iCEwITbYMCp6syx0D4WIvrHMBmxg/edit)
and Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9-rev3-google.pdf`; may be absent from this checkout)
confirmed the label repairs but exposed an unsuccessful line-spacing change:
setting 26-point leading moved the final brace much farther below its frame.
Measure the rendered text and frame together before changing paragraph
leading. Revision 4 kept the original code spacing and extended the frame
slightly instead.

The final revision 4 PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9-rev4.pptx`; may be absent from this checkout)
and Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9-rev4-linux.pdf`; may be absent from this checkout)
contain six pages in map order. Its [native Google deck](https://docs.google.com/presentation/d/1Y2docfCaRugym_wOF2vwq7u3LfXf6fIuK9PDUi93K8o/edit)
read back six slides. The Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round9-rev4-google.pdf`; may be absent from this checkout)
identifies Google as creator, has six 1,024 × 768 pages, and is 144,648
bytes. The arrow paths and arrowheads are in the intended positions; branch
labels stay on one line, and the Program Text, CFG, and blue CFG labels are
fully visible. The final brace is inside its extended frame. At 900 pixels
wide, the unchanged controls on pages 1 and 6 match combined slides 98 and
104 in the Round 4 Google PDF pixel for pixel.

Drive activity was serial: three imports, each followed by one presentation
read, one PDF export, and one PDF fetch, with at least four seconds between
requests. No rate limit occurred. This round validates source-vector
reconstruction on this CFG family, including grouped diagrams. It does not
prove the method for subset diagrams, tables, equations, or every CFG layout.

### Round 10 — coverage diagrams and typography

The final [four-page map](google-slides-pilot/cs408-conversion-pilot-round10-rev6-map.csv)
keeps combined slide 153 as an unchanged control, tests the `CFG` label fit
on 154, and repairs subset-symbol placement on 155–156. The
final PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round10-rev6.pptx`; may be absent from this checkout),
Linux PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round10-rev6-linux.pdf`; may be absent from this checkout),
and Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round10-rev6-google.pdf`; may be absent from this checkout)
are retained with the pilot. The
[native Google deck](https://docs.google.com/presentation/d/1JvHVSP6X4lBrk6EG02cSG-TeDIPwiaDwnpzBI_a-AU4/edit)
read back as four slides in order: 153, 154, 155, and 156.

The first three-page pilot used slide 154 as an unchanged control. Its Google
PDF exposed that the `CFG` label wrapped as `CF` / `G`. This was already
visible in the source PDF, so it is a source-layout issue that needed a
readable editable repair, not a defect introduced only by Google. The original
text shape used 46 pt Bebas Neue and 90,000-EMU left and right insets.
Diagnostic revisions showed:

- 30 pt with the original insets still wrapped.
- 18 pt fit on one line but looked smaller than necessary.
- 24 pt with the original insets still wrapped.
- 24 pt with both horizontal insets set to zero fit on one line in both
  LibreOffice and Google.

The final method preserves the text and font family, reduces only this
label's size, and removes only its excessive side insets. No picture or
whole-slide fallback was needed. The [Round 10 revision 2 map](google-slides-pilot/cs408-conversion-pilot-round10-map.csv)
and [revision 3 map](google-slides-pilot/cs408-conversion-pilot-round10-rev3-map.csv),
[revision 4 map](google-slides-pilot/cs408-conversion-pilot-round10-rev4-map.csv),
and [revision 5 map](google-slides-pilot/cs408-conversion-pilot-round10-rev5-map.csv)
are retained as iteration evidence; only revision 6 passed the full Google
check. The slide 155 and 156 subset symbols are separate editable text shapes,
each placed in its own relation gap. At presentation size, the labels, blue
outlines, branches, and all ten symbols are visible in Google's PDF.

Slide 153 in the final deck is unchanged from Round 4 and matches the full
Round 4 Google PDF pixel for pixel when both are rendered at 120 dpi. The
slide 154 comparison between revision 2 and revision 6 changes only the
`CFG` label region. Page count, native text, and relation-symbol count were
checked by structural readback; PDF text extraction confirmed the one-line
`CFG` label and all coverage labels. A downscaled full-page preview initially
made the slide 155 diagram look absent, but a high-resolution crop and text
extraction confirmed the complete diagram. Inspect crops before diagnosing
missing artwork.

The unchanged slide 153 control visibly retains small bullet markers from
empty list paragraphs; Round 10 does not alter them. Record this as a
separate list-formatting repair example. No live edit/readback was performed
on the Round 10 revision 6 deck itself. Later edit checks used a disposable
copy of that pilot and the separately requested Round 4 deck; see the
[live edit record](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits).

The final native deck is in the shared folder. Its 281,012-byte Google PDF
has four 1,024 × 768 pages. The connector stream did not provide a local
workspace path, so the documented bounded compatibility transfer was used
for this small export. Round 10 revision 6 used one import, one compact
presentation read, and one PDF fetch, with at least 5.5 seconds between
Drive requests. No rate limit occurred. The 10 MB-plus PDF path remains
unverified.

### Round 11 — CFG label fit with original fonts

Round 11 tested the issue the user identified in Round 11 rev3's third pilot
page: labels such as `true`, `false`, and `CFG` split at the edge. The final
[three-page map](google-slides-pilot/cs408-conversion-pilot-round11-rev4-map.csv)
keeps combined slide 114 as a control and repairs slides 115–116. The final
PPTX (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round11-rev4.pptx`; may be absent from this checkout),
Google PDF (recorded local artifact: `google-slides-pilot/cs408-conversion-pilot-round11-rev4-google.pdf`; may be absent from this checkout),
and map are retained with the pilot. The
[native Google deck](https://docs.google.com/presentation/d/1iov7hGZMI1BnyVNWcwwvG-XxcslA4qJCMzatqMORMSA/edit)
read back as three slides in the mapped order: 114, 115, 116. Its current
revision is `0TUO7uma-IfDJA`.

The final repair was local and editable. On slide 115, the `Program Text` and
`CFG` labels retained their original 46 pt Bebas Neue; on slide 116, `CFG`
retained 46 pt and `true`/`false` retained 20 pt. For those one-line labels,
the repair disabled wrapping and removed unnecessary left/right insets. The
eight arrows on each repaired slide were rebuilt as editable vector lines
from the source PDF paths. No image or whole-slide fallback was needed.

The revision sequence taught two separate lessons. Rev2 reduced fonts and
made labels fit, but the labels became too small. Rev3 restored the original
46 pt CFG label on slide 115 and kept the local correction targeted. Rev4
added the corresponding label repair on slide 116. Check wrapping and box
insets before reducing a font; Round 10 slide 154 remains a case where a
local size reduction was necessary.

Round 11 rev1's LibreOffice preview appeared to overflow because Linux did
not have Bebas Neue: Fontconfig matched DejaVu Sans, which is wider. The
Google PDF embedded Bebas Neue. Do not shrink labels to compensate for a
substituted local font. The final rev4 roundtrip did not create a LibreOffice
PDF; the audit accepted the Google PDF without `--linux-pdf`. Its three
1,024 × 768 pages total 242,663 bytes. Package integrity, map/order,
unchanged slide 114 XML, Google PDF text, and control pixels passed; slide
114 matched the Round 4 Google PDF at 120 dpi.

Google readback of slide 115 returned 33 page elements (25 shapes and 8 line
objects). Slide 116 returned 32 (24 shapes and 8 line objects). Text, code,
and arrows were present as native elements; a separate reversible API edit
tested only one arrow's position, as recorded in the
[Google API evidence](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).
That test does not establish that every line style or every line object can
be edited.

Google import, structural read, PDF export, and fetch were serialized with
at least 5.5 seconds between calls. One final PDF fetch supplied the bytes
materialized locally in chunks; no duplicate fetch was needed and no rate
limit occurred. A rev2 PDF fetch had been repeated too soon while preserving
its response; avoid that pattern. The pacing and materialization details are
in the [Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

### Round 12 — editable Test Case Minimization supplement

Round 12 reconstructs the four older-only Test Case Minimization pages
(source PDF pages 38–41; combined slides 840–843) as editable native text and
equations. The older Spring Keynote is unavailable, so this is a
one-source-page to one-output-slide reconstruction; no original notes or
animation metadata are claimed. The page map records each source page and
combined slide.

- Rev2 editable PPTX (recorded local artifact: `google-slides-pilot/cs408-tcm-supplement-round12-rev2.pptx`; may be absent from this checkout)
- Rev2 Google PDF (recorded local artifact: `google-slides-pilot/cs408-tcm-supplement-round12-rev2-google.pdf`; may be absent from this checkout)
- [Rev2 page map](google-slides-pilot/cs408-tcm-supplement-round12-rev2-map.csv)
- [Native Google Slides deck](https://docs.google.com/presentation/d/1QBFgfPtlkF_UIgBuuiFzmf12lk3Kg3CJ8GheASBtBdM/edit)
- [Builder script](google-slides-pilot/rebuild_tcm_supplement_round12.py)

The native readback returned exactly four slides, in map order, with 9–12
shape elements per slide, zero image elements, and editable text in every
slide. The Google PDF has four 1,024 × 768 pages (74,585 bytes); all four
pages were visually inspected against the source. The rebuilt notation and
failure-preservation goal are readable and fit on their slides.

Rev1 exposed a font-coverage defect: Google rendered Unicode subscript `n`
and `j` as square boxes, even though text extraction retained those
characters. It also had baseline `P`/`F` labels where the source uses
subscripts. Rev2 uses editable DrawingML baseline formatting for letter
subscripts instead of relying on unsupported Unicode glyphs. The Google PDF
confirms readable `n`, `j`, `P`, and `F` subscripts; digits remain Unicode
subscripts where the chosen font supports them. For future equation work,
inspect the rendered PDF, not text extraction alone, and use native baseline
formatting for letters unsupported by the selected font.

The regular renderer's `include_base64: false` fetch again returned a file
reference without a local path. One explicit bounded compatibility fetch
with `include_base64: true` returned the 74,585-byte PDF, which was written
locally using the helper's chunk receiver and rendered with Poppler. The
payload was not printed or persisted. This was one export fetch after the
structural readback, with at least 5.5 seconds between Drive calls; no
retry loop or shell networking was used. See the
[Drive transfer record](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

Round 12 validates the older-page reconstruction method and the subscript
repair rule. It does not select these pages for final content, convert the
complete Fall Test Case Minimization topic, or test notes and animation
behavior.

### Round 13 — Fall Lab 1 fuzzing source and build mapping

Round 13 uses the complete Fall 2026 Lab 1 tutorial at
`labs/lab1/slides/intro.pptx` as the newest source for the fuzzer assignment.
The 43-page Spring `intro-lab-2.pdf` is the older edition of the same lab
topic; Fall's 40-slide tutorial, current handout, and fuzzing lectures cover
black-box and grey-box fuzzing, grammar generation, AFL, competition, and
submission. Select the complete Fall material and keep the older PDF for
comparison/provenance only. This pilot itself converts the Fall tutorial; it
does not yet assemble the full selected course collection.

- Local editable PPTX (recorded local artifact: `google-slides-pilot/cs408-fall-project-1-pilot-round13.pptx`; may be absent from this checkout)
- [Native Google Slides deck](https://docs.google.com/presentation/d/1wHRFaaLfwfrOnY_fKJbG69xQf9x0Yql47D6ZFCoZb7g/edit)
- Google-rendered PDF (recorded local artifact: `google-slides-pilot/cs408-fall-project-1-round13-review/presentation.pdf`; may be absent from this checkout)
- [Source/build map](google-slides-pilot/cs408-fall-project-1-pilot-round13-map.csv)
- [Rebuild script](google-slides-pilot/build_fall_lab1_pilot_round13.py)

The builder converts three paragraph-timed slides into cumulative static
states: source slide 6 has 8, slide 7 has 6, and slide 8 has 11. It also maps
source slides 35–36 as a separate sequential visual state: both slides have
identical text; slide 35 has one thumbnail picture, while slide 36 adds a
second, full-slide AFL screenshot over it. The latter pairing is inferred
from the ordered source pages because neither slide has PowerPoint timing
metadata. Both states remain in source order and the map labels them as state
1/2 and 2/2. The result has 62 slides; the map has exactly one source/build
row for each.

Local OOXML checks confirmed 62 presentation relationships, 62 note-slide
packages with each slide linked to its cloned notes, and no residual
`p:timing` elements. All 15 nonblank speaker-note text runs in the source
package remain in the output package. Native Google readback returned slides
`p1`–`p62`; direct slide reads confirmed notes on one static page and one
expanded-state page, along with editable imported text and vector shapes.
The Google-render helper returned a 1,017,750-byte PDF with 62 pages, and all
62 pages were visually inspected. No Google-import repair was needed. The
AFL screenshot overlay is retained as an inferred zoom state, not altered as
a conversion repair.

The pilot replaces the old title and obsolete repository/group channels with
Fall-specific information. Slide 2 uses October 30, 2026 from the Fall
handout. The current syllabus table says Project 1 is due November 3, while
the handout calls October 30 the due date and says three late days extend
through November 2. Keep this source discrepancy open; use the handout date
for this pilot and resolve the presentation wording before final integration.

### Round 14 — older Concurrency Testing Lab Introduction

Round 14 tests an older complete topic retained by the Fall study guide as
additional earlier-offering material. The source is
`labs/lab1-archive/slides/lab1_intro.pptx` (28 slides, 1,767,612 bytes), a
concurrency-testing lab introduction from February 2026. Fall Lab 1 is the
current fuzzing assignment, so this deck is a separate supplemental unit, not
an alternative version of that assignment. The Fall guide places the lab
introduction at Part 4, page 1683; its companion handout is at page 1711.

- [Native Google Slides deck](https://docs.google.com/presentation/d/1tAObwDTGc_EJ6aD4nXIceRTPjc3vF63hOPDdxFdZ0WE/edit)
- [Output-to-source map](google-slides-pilot/cs408-concurrency-lab-intro-round14-map.csv)
- [Google PDF and visual review files](google-slides-pilot/cs408-concurrency-lab-intro-round14-review/)

The native outline returned 28 slides in source order (`p1`–`p28`), with
readable slide text and native page elements. A direct read of slide `p4`
showed the title and body as separate Google `TEXT_BOX` shapes and its two
screenshots as separate Google image objects; the screenshot content was not
flattened together with the text. The source package has no
`p:timing` elements and no notes-slide parts, so no build expansion or note
recovery was required. The Google export is 942,081 bytes and 28 pages
(960 × 540 points). Every Google PDF page was inspected in the contact sheets
and compared with a local LibreOffice PDF diagnostic of the source PPTX; no
content loss, image clipping, ordering issue, or repair-worthy text-fit defect
was found. Small bullet-glyph differences in the LibreOffice diagnostic are
renderer/font differences; the Google PDF is the acceptance render.

The Fall study guide reproduces this 28-slide source followed by its companion
Spring 2026 handout. The slide deadline (`02/27`) agrees with the handout's
February 27, 2026 deadline, and the Classroom URL also matches. Separate
content review found that the screenshots on slides 4–6 still show a
`CS503 Spring 2021` course context and old assignment screens. Keep this
conversion round as a faithful baseline, but replace or clearly label those
obsolete screenshots in the selected final copy; do not treat their visual
fidelity as proof that their embedded course details are current.

This round validates direct PPTX-to-native-Slides import on a small,
older-topic source. It does not validate `.key` conversion, meaningful
animation expansion, or preservation of speaker notes, since this source has
neither animations nor notes. The map is one-to-one because the source has no
meaningful builds. The native Round 14 deck is in the Drive `Pilots` folder;
the exported review PDF, source diagnostic, and contact sheets are local in
the linked pilot review folder. Final batch decks still belong in the shared
folder root.

The user authorized headless LibreOffice commands for this project, including
conversions beyond PDF export, outside the command sandbox. Continue to treat
LibreOffice output as diagnostic where fonts or import rendering differ; the
Google-rendered PDF remains the visual acceptance artifact.

## Part 2 scale validation, revision 3

The Part 2 pilot covers combined slides 261–492 (232 slides). Rev2 already
fixed the missing media on slides 296 and 376 and corrected the background
z-order on slides 474 and 476. Its comparison still showed that slides 474
and 476 had lost the source's translucent white panel behind body text.

Rev3 adds a 70% white fill to the editable body text boxes on local slides
214 and 216 (combined slides 474 and 476). The repair is produced by
[`repair_part02_contrast_panels.py`](google-slides-pilot/repair_part02_contrast_panels.py)
from rev2; it does not rasterize text or change slide order. The updated map
is [`cs408-editable-part-02-scale-rev3-map.csv`](google-slides-pilot/cs408-editable-part-02-scale-rev3-map.csv).

- Rev3 PPTX (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3.pptx`; may be absent from this checkout)
- [Rev3 native Google deck](https://docs.google.com/presentation/d/1OTrLWNKqwFOokESPsZuoBoqWI6Qjm-7IxiSmsa0f50I/edit)
- Rev3 Google PDF (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3-google.pdf`; may be absent from this checkout)
- [Page-by-page visual-diff report](google-slides-pilot/cs408-editable-part-02-scale-rev3-visual-diff.csv)
- Slide 214 rev2/rev3 comparison (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3-compare-214.jpg`; may be absent from this checkout)
- Slide 216 rev2/rev3 comparison (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3-compare-216.jpg`; may be absent from this checkout)

The native readback returned `p1` through `p232` in order. On `p214`, the
body remains a native text shape (`p214_i313`) with white fill alpha
0.7019608; `p216_i322` has the same editable text and fill. The rev3 Google
PDF is 9,899,270 bytes and has 232 pages. At 854 × 640 pixels, 230 pages
are pixel-identical to rev2; only pages 214 and 216 changed. Both were
visually reviewed against the source: the white text panels are restored and
the text stays readable over the marshmallow photo. Part 2 visual scale
verification is complete; source reconciliation and final-batch approval
remain open.

The PDF was materialized without curl using the Slides export-and-render
helper with `google_drive_fetch` wrapped to request `include_base64: true`.
This returned the bytes through the connector and the helper wrote them
locally in bounded chunks. The helper's first full-deck local render exceeded
its 30-second `exec_command` wait and reported failure even though the local
PDF was valid; rendering continued in the spawned session. We reused that
one PDF, rendered the missing pages, and produced a complete 60-dpi set for
the 232-page diff. For future large renders, poll the returned `session_id`
with `write_stdin` until it exits; do not repeat a Google export because the
local renderer exceeded its first wait.

### Round 15 — Fall Test Anatomy Linux Keynote diagnostic

Round 15 tested an explicit LibreOffice `.key`-to-PPTX export with an
isolated profile, then imported the PPTX as native Google Slides. This proves
that Linux can produce an editable import candidate from a Keynote archive;
it does **not** establish a reliable conversion rule yet.

- Editable PPTX (recorded local artifact: `google-slides-pilot/cs408-fall-test-anatomy-round15.pptx`; may be absent from this checkout)
- [Native Google Slides deck](https://docs.google.com/presentation/d/1JC2rK8jAj1pJg9UAhahCvJZoWVTaa-o8xHpG7WDrsz8/edit)
- [Google-rendered PDF and reviewed contact sheets](google-slides-pilot/cs408-fall-test-anatomy-round15-review/)
- [Provisional page map](google-slides-pilot/cs408-fall-test-anatomy-round15-map.csv)
- Source Keynote: `slides/03-408st-Test-Anatomy.key`
- Full-deck reference: [`slides/f26-pdfs/03-408st-Test-Anatomy.pdf`](../../slides/f26-pdfs/03-408st-Test-Anatomy.pdf)

The package has 37 numbered `Index/Slide-*.iwa` parts plus `Slide.iwa` (38
slide records total), while the Fall PDF has 37 pages. The PDF metadata is
dated September 1, 2026, and the latest Keynote archive contains an October 6,
2026 member. Its embedded `preview.jpg` is only a 1024×768 title slide, not a
full-deck reference. Round 16 confirms that the additional quote/build page
is valid newer Keynote content rather than an import-added slide.

Google readback returned 38 ordered slides (`p1`–`p38`). Package inspection
found 141 text-bearing shapes, 42 pictures, 31 notes parts, and no connectors
or timed animation. Google exported a 38-page PDF of 4,916,129 bytes. Visual
review found clear defects: slide 3 duplicates and overlays the
“When to stop testing?” question while changing the code layout; slide 9
places a code box over the “Is this a test?” meme. Google slide 6 is a newer
quote/build page absent from the September PDF. Round 15 remains the diagnostic
baseline; the targeted repair is recorded in Round 16 below.

The source and Google contact sheets and the two discrepancy crops are kept
in the linked review folder. The corrected Google PDF transfer used the
connected Drive export helper with base64 materialization and no shell
downloader; preserve the working procedure in the [Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

### Round 16 — Test Anatomy repairs and Google review (complete)

Round 16 is a diagnostic `.key`-to-PPTX-to-Google-Slides pilot, not a
production batch. Its purpose was to learn reusable import and repair rules
on a representative 38-slide deck before scaling the course conversion. The
[repair script](google-slides-pilot/repair_round15_keynote_layout.py) and
editable PPTX (recorded local artifact: `google-slides-pilot/cs408-fall-test-anatomy-round16.pptx`; may be absent from this checkout)
apply the measured fixes to Round 15. Google readback confirmed 38 ordered
slides (`p1`–`p38`), editable objects, notes objects on every slide, and note
text on 31 pages. The [38-row page map](google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv)
and [review folder](google-slides-pilot/cs408-fall-test-anatomy-round16-review/)
record every comparison. The final Google PDF is 5,101,352 bytes and has 38
pages. All pages have close visual review; the local audit passes slide
package/order, Google PDF page count, requested text, and the unchanged
control. Slide 6 is the control: its Round 16 XML is byte-identical to Round
15, and its Google PDF page is pixel-identical at 120 dpi.

**Repairs and rules learned**

- Keep the newer source revision authoritative. The September 1 PDF has 37
  pages, while the October 6 Keynote-derived PPTX has 38. Google slide 6 is a
  valid newer quote/build page. Slide 21 also contains the newer System test
  summary and `test_system_level` example missing from September PDF page 20;
  retain the Keynote-derived content rather than replacing it with the older
  reference.
- Prefer a small native edit for text and shapes. Slide 1's unsupported green
  gradient was removed and the brown title banner restored on its native
  shape. On slide 2, remove only the verified whitespace-only bullets and
  reduce only the overflowing HW1 line to 33 pt. Slides 7 and 38 also had
  verified empty agenda bullets, removed without changing the visible items.
- Restore missing blank paragraphs where code layout depends on them. On
  slide 25, LibreOffice dropped blank code row 3, causing the dashed separator
  to cross `def`. Restoring the row fixes the overlap and keeps code lines 4–5
  legible and editable. Google displays `3.` on the restored blank row; the
  September PDF leaves it unnumbered. This small display difference is
  recorded as an accepted residual in the [map](google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv).
- Repair complex imported diagrams locally before using an image. State
  diagrams on slides 4 and 5 were badly distorted; only each lower diagram
  was replaced by a crop from its matching September PDF page. Questions,
  titles, and code remain native and editable. This is the last-resort image
  patch pattern: cover only the smallest unreliable region.
- Keep visual review tied to exact page mapping. Slides 1–5 map to September
  pages 1–5, slide 6 is newer Keynote content, and slides 7–38 map to
  September pages 6–37. The question is kept only on slides 3–5. The page
  map records each review result, source discrepancy, and repair.
- Other measured Round 16 repairs remain source-specific: slide 9's overlay
  and `Roboto Mono` code request; foreground title/background order and 72%
  white washes on 21 pages; slide 26's editable Observe banner; slide 30's
  `25%` and caption; slides 31–32's percentage fit; slide 36's restored Docker
  and CI marks and transparent chain logo; and slide 37's one-line title.

**Export and artifacts**

- [Native Google Slides deck](https://docs.google.com/presentation/d/1QvRYYjInRSlz_2ZU7RUPd2lqcNRUGsw-BVzuhIqIaLk/edit)
- Source Keynote: `slides/03-408st-Test-Anatomy.key`
- September comparison PDF: [`slides/f26-pdfs/03-408st-Test-Anatomy.pdf`](../../slides/f26-pdfs/03-408st-Test-Anatomy.pdf)
- Local diagnostic PDF: `out/.build/round16-local-final/cs408-fall-test-anatomy-round16.pdf` (38 pages; diagnostic only)
- [Final Google PDF, 38-page contact sheets, and slide 25 comparison](google-slides-pilot/cs408-fall-test-anatomy-round16-review/)

The default renderer fetch again returned a Google PDF reference without a
local path. The bounded `include_base64: true` wrapper around only
`google_drive_fetch` materialized the 5,101,352-byte PDF; the 72-dpi helper
render completed all 38 pages without `curl`. A prior 120-dpi render timed out
after 32 page images, but the PDF was intact. Round 16 is complete; proceed to
the ordered 16-batch boundary outline and then finish Batch 1 before starting
Batch 2. Keep final batch decks at the shared Drive root above `Pilots`.

#### Open-work snapshot after Round 8 (superseded by Round 9)

This queue is preserved as the state before the CFG round. Slide 99–102 arrow
repairs, slide 99 labels, and slide 102's code-frame fit have since been
addressed. Use the [historical Round 16 open-work snapshot](#open-work-after-round-16-superseded-by-round-17).

- Merge verified repairs from Rounds 5–8 into a new 260-slide Part 1
  candidate. Round 8 adds no media or relationships. Use the
  [integration table](#integrate-verified-repairs-into-a-full-batch),
  preserve notes and package order, and run one full-size Google check.
- Use Round 9 to test a different diagram family, with an unchanged control
  and adjacent builds. The CFG examples on 99–102 and 115–125 are good
  candidates. Keep the vector-path repair family-specific until it passes
  on a different lecture and layout.
- Resolve slide 128's inset, B5 box, and equation association. Check the
  intended Keynote reveal on 205–206 and the timeline endpoints on 244.
- Repair the other diagram and subset cases: 155–156, 176–182, 186, and
  remaining problems on 70, 178–179, and 238. Recheck the 253 diagnostic
  at projected size.
- Test one actual Google Slides edit and read it back on a disposable copy.
  Round 8's structural read confirms object types but did not test live
  editing.
- Verify a >10 MB native Slides PDF through the connector's documented
  `files.download` long-running operation and determine whether its returned
  `file_uri` can be materialized locally. This is a connector handoff check;
  Google documents the LRO path, and it removes the direct `files.export`
  response limit.
- After the conversion method has passed across the major slide families,
  prepare four ordered upload blocks using only complete original-deck and
  topic boundaries. Increase to eight or sixteen only if measured PPTX size,
  import, export, or review time calls for it. Preserve source order; do not
  target equal slide counts. Verify each block before uploading the next one.

#### Open work after Round 9 (superseded by Round 10)

- Merge the verified repairs from Rounds 5–9 into a new 260-slide Part 1
  candidate. Carry forward the newest repair per slide from the
  [integration table](#integrate-verified-repairs-into-a-full-batch), preserve
  notes and relationships, and check the full-size Google import and PDF.
- Use Round 10 to test a different diagram/layout family with a nearby
  unchanged control. Candidate families include the subset diagrams on
  155–156 and the additional control-flow examples on 115–125. Keep each
  repair rule limited to the family that passed its Google roundtrip.
- Resolve slide 128's inset, B5 box, and equation association. Check the
  intended Keynote reveal on 205–206 and the timeline endpoints on 244.
- Repair remaining diagram and subset cases on 70, 115–125, 155–156,
  176–182, 186, and 238. Recheck the slide 253 diagnostic at
  projected size.
- Test one actual Google Slides edit and read it back on a disposable copy.
  Structural reads confirm object types, but no live edit has been tested.
- Materialize and render a Google Slides PDF above 10 MB through the
  `files.download` LRO route. The small-pilot base64 compatibility path is
  verified only for exports known to be below 10 MB.
- After the method has passed across the major slide families, prepare
  upload blocks for all 2,235 slides. Keep every original source deck and
  topic whole, preserve source order, and allow block sizes to vary. Assess
  four blocks first, then eight or sixteen if measured file size, import or
  review effort calls for them. Verify every block's count and Google PDF
  before proceeding to the next one.

#### Open work after Round 10 (superseded by Round 11)

- Merge the verified repairs from Rounds 5–10 into a new 260-slide Part 1
  candidate. Carry forward only the newest verified change per slide from
  the [integration table](#integrate-verified-repairs-into-a-full-batch),
  preserve notes and relationships, and verify the full-size Google import
  and PDF.
- Run another pilot on a different diagram family, such as slides 115–125
  or 176–182, with an unchanged control. Test whether vector reconstruction,
  text-fit inspection, and the new crop-based QA transfer to a distinct
  layout before broad use. Round 11 has since repaired slides 115–116.
- Investigate the empty bullet paragraphs visible on unchanged control
  slide 153. Inspect similar list layouts before applying a general cleanup;
  keep meaningful nested bullets intact.
- Resolve slide 128's inset, B5 box, and equation association. Check the
  intended Keynote reveal on 205–206 and the timeline endpoints on 244.
- Repair the remaining diagram and subset cases on 70, 115–125, 176–182,
  186, and 238. Recheck slide 253 at projected size. Slides 154–156 were
  tested in Round 10 and are no longer in this queue.
- Test edits and readback for diagram shapes, freeform paths, image crops,
  tables, equations, and speaker notes on disposable copies. Basic text
  replacement/readback already passed; see the
  [live text edit record](GOOGLE_DRIVE_ACCESS.md#verified-live-text-edits)
  and [vector edit record](GOOGLE_DRIVE_ACCESS.md#verified-native-vector-object-edit).
  Do not treat text editability as proof that other object types are editable.
- Verify a Google PDF above 10 MB using the documented `files.download` LRO
  route and local materialization; the LRO's >10 MB connector handoff remains
  untested. The small-pilot compatibility route is verified only for PDFs
  known to be below the direct-export limit.
- Plan the 2,235-slide upload as four ordered blocks first, then eight or up
  to sixteen if measured size or review time requires it. Never split an
  original source deck or topic; create cuts only where both are complete.
  Allow block sizes to vary. For sixteen blocks, use the prior course
  syllabus and schedule to estimate one week per block, while keeping all
  topics and decks whole. Keep related syllabus and homework material with
  its topic where source order permits. Verify a block completely before
  uploading the next one.

#### Open work after Round 16 (superseded by Round 17)

This was the status snapshot before the Round 17 Introduction page 17 pilot.
Use the newer [Round 17 record](#round-17--introduction-page-17-repair-pilot)
for the current page 17 findings; the remaining source/build and full-batch
acceptance work below is still open.

1. **Round 16 complete.** Its repaired 38-slide native deck has full readback,
   page mapping, close visual review on all 38 pages, and a passing audit. The
   final Google PDF, refreshed contact sheets, and slide 25 comparison are
   saved in `google-slides-pilot/cs408-fall-test-anatomy-round16-review/`.
   Slide 6 is the unchanged package/PDF control. Accepted residuals include
   the visible `3.` on slide 25's blank code row and the diagram-only image
   patches on slides 4–5; see the [Round 16 record](#round-16--test-anatomy-repairs-and-google-review-complete).
2. **Do not reopen content selection.** Outcomes for all 57 candidate rows are
   recorded. Use complete Fall sources for Fall-covered topics. The selected
   complete older-only topics are: archived concurrency-testing lab
   introduction, Verified Distributed Systems, Semantic/Latent Concurrency
   Bug Detection, Record and Replay, Deterministic Execution, and Static
   Testing Tools. The separate concurrency-lab handout remains companion
   reading, not another slide deck.
3. **Set 16 conceptual boundaries once.** Use the selected source-deck/topic
   sequence and syllabus/homework timing. Keep original decks and topics
   complete and in order; let slide counts and file sizes vary. The nine
   existing editable-part files are legacy comparisons, not final batch
   definitions.
4. **Complete Batch 1 before Batch 2.** For the active batch, build its exact
   source/build map, convert its content, expand meaningful animation states,
   repair locally, and check package structure/order/notes. Keep one full-size
   WIP deck at the shared Drive root (the parent of `Pilots`), read it back,
   export its Google PDF, and iteratively apply confirmed repairs to that same
   native deck. Keep the WIP label until its manifest, order, editability,
   notes, and every PDF page pass. Then rename it as accepted. Keep `Pilots`
   only for small tests; no full-batch deck belongs there.
5. **Resolve references when the active batch needs them.** Full-deck Fall
   PDFs are absent for Concurrency 06/07/10, Bug Reports and Triage 13, Static
   Analysis 22, Final Review 23, and Testing AI/ML 28/29/29b/30. Some older
   references exist and need revision checks; the AI/ML decks have no complete
   PDF in the local PDF folders. Use a matching existing PDF first, then the
   Keynote/source package and available conversion evidence. Ask for a manual
   PDF only after other methods fail; `MANUALLYCONVERT.md` is currently empty.
6. Correct dated course details when those selected decks are converted:
   Fall Final Review still has May 8/HW3–5 administration; Bug Reports and
   Triage has February Project 1/March midterm notices; Fall Static Analysis
   has April Project 2/HW5 notices; the archived concurrency-lab screenshots
   on slides 4–6 show `CS503 Spring 2021`; and the Fall Lab 1 handout's Oct 30
   due date conflicts with the syllabus table's Nov 3 date. Keep each issue
   with its relevant batch rather than making a separate global conversion
   gate.
7. **Transfer fallback is conditional.** A no-curl local transfer is verified
   for PDFs below 10 MB; the connector's >10 MB LRO materialization is not.
   Aim for a small Google PDF when the whole-topic boundaries naturally allow
   it. If a real batch exceeds the direct export response limit, use the
   documented `files.download` LRO or authenticated-browser route. Do not run
   a standalone >10 MB test, split a deck/topic to fit the cap, or use a shell
   downloader.
8. Reuse verified repair rules where their source/layout matches. Native text
   replacement and one line-position edit/readback are verified; the imported
   Round 11 arrow's line-style update failed. Round 17 separately verified a
   `DOT` outline update on the Introduction poll banner. Check unfamiliar
   object editability in the batch where it occurs; do not delay Batch 1 for
   tests of every possible object type. Legacy issues on slides 70, 115–128,
   153–186, 238, 244, and 253 are relevant only if the selected current source
   includes those objects.

The current batch, its source maps, Drive location, export PDF, and page-review
result are the working state to update after each batch. Continue in order
through Batch 16; do not treat a pilot or a later partial upload as completion.

Rebuild the pilots from the Round 4 PPTX and combined
reference. The script requires Python, pikepdf, lxml, Pillow, and
Poppler's `pdftocairo`. It prints the combined slide numbers in export
order. Use a new output path if that round's original PPTX already exists.

```sh
python3 out/combined/google-slides-pilot/rebuild_conversion_pilots.py 9 \
  --output out/combined/google-slides-pilot/round9-rebuilt.pptx
```

The subset keeps slide order and follows package relationships to
preserve the selected pages' notes, layouts, masters, and media.
For a local PDF, the saved approval prefix is
`libreoffice --headless --convert-to pdf`. Put any per-run
`-env:UserInstallation=file:///...` and `--outdir` arguments after
that prefix and use a temporary profile.

### Round 17 — Introduction page 17 repair pilot

**Status:** the single-slide repair pilot is visually checked; integration in
the final Batch 1 Google deck is still required. The local batch candidate was
rebuilt and its output page 18 was compared against Introduction reference PDF
page 17. It closely matches the reference. The separate Google pilot is
[in the shared `Pilots` folder](https://docs.google.com/presentation/d/1Gat0ZLl5w5iSrU4tDtZOgEEwQnvEIANW3pUV2vsqw48/edit).
It contains one ordered slide, `p1`, with editable title, question list,
banner text, and native blue shape. The final Google PDF is 39,981 bytes and
has one page. This is a repair-method pilot, not a final batch.

**Local repair and the defect measurements**

- The LibreOffice-converted page was candidate slide 20; the batch map places
  the selected PDF page at output slide 18 after its source-deck divider.
  Candidate 19 remains unclassified; its incomplete poll list and effect
  marker do not establish a valid build state.
- Linux has no Source Sans Pro font installed. `fc-match
  SourceSansPro-Regular` resolves to DejaVu Sans, which made the mixed-size
  title too wide. The repair keeps the separate blue `Who`, regular phrase,
  and bold blue `you` runs; it selects Arial and scales those existing runs to
  91%. The local PDF text bbox is 571.6 pt wide, close to the reference's
  573.5 pt. Do not flatten the rich title to one uniform text run.
- The five native question paragraphs now use 33.5 pt Arial, visible `•`
  bullets at full run size, a 24 pt hanging indent, and 112% line spacing.
  Their line starts and wraps align with the PDF: the measured first-line
  y-positions are 205, 250, 340, 385, and 475 pt in both the reference and
  local render (the wrapped continuation lines remain at 298 and 433 pt).
  This repairs the imported empty bullet character, the too-wide fallback
  font, and the compressed vertical spacing without replacing the list by an
  image.
- The banner background was already a correct editable freeform shape; its
  separate editable text box was below the slide and horizontal. The local
  repair moves the text box to `(566, 545)` with a `420 × 136 pt` box, rotates
  it 350 degrees, uses 60 pt white Arial, and inserts the source's two lines
  `Hum if your` / `answer is yes!`. It stays inside the original blue shape.

**Google import and the native fallback**

The first Google import used the local banner and question-list fixes but
preceded the local title-size correction. Google readback confirmed one slide
and native text objects. Its initial 39,984-byte PDF exposed two import-only
differences: the title remained too wide, and the custom dotted outline became
coarse dashes. The pilot was repaired with two targeted native changes:

- `updateTextStyle` on title object `p1_i271` set range `[0, 4)` to 72.8 pt and
  range `[4, 19)` to 58.2 pt, preserving the existing mixed-run colors and
  weight. The resulting text bbox is 571 pt wide, close to the 573.5 pt source.
- `updateShapeProperties` on the blue freeform `p1_i273` set
  `outline.dashStyle` to `DOT`. Google documents `DOT` as a dotted line in its
  [DashStyle enum](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages/other#DashStyle).

The final one-page Google PDF is 39,981 bytes and was visually reviewed beside
the reference. The dotted pattern is still not an exact pixel match, but the
coarse dash conversion is corrected without rasterizing the banner. The final
local batch script also contains the 91% title adjustment; that local version
has not yet been re-imported separately. Verify the integrated local title and
the outline in the final Batch 1 PDF before acceptance.

**Reusable rules:** measure the source text bounds before adjusting font
sizes; check both Linux font substitution and Google Slides readback; preserve
mixed title runs; set list line spacing from measured reference baselines;
keep native paragraph bullets; and try a single native `DOT` outline repair
when a PowerPoint custom dash imports as a coarse dash. The Drive calls for
this pilot were serialized with at least six seconds between them, and the
39,981-byte PDF was fetched through the Slides render helper's bounded
`include_base64: true` compatibility path. No `curl` or shell downloader was
used.

### Round 18 — Batch 1 Introduction paragraph-build pilot

**Status:** the first build family passed local review, native Google Slides
readback, and page-by-page Google PDF review. This verifies the conversion
method for this `By Paragraph` family; it does not accept Batch 1. The native
pilot is [in the shared `Pilots` folder](https://docs.google.com/presentation/d/1mCf3kvK2-08EIXOmxRONiD6JmH27N35ykvc8XwqXtoI/edit).
It has 11 ordered slides (`p1`–`p11`), editable text and bullets, and cumulative
states matching the source build order. The final Google PDF has 11 pages and
is saved locally at
`out/.build/batch-01/pilots/google-render-2026-11-27/presentation.pdf`; its
rendered pages and ordered slide IDs are in the same folder.

The source is `01-408st-introduction.key`, Keynote slide order 5 / Fall PDF
page 4 / candidate slide 5. Its one text object has 11 visible paragraphs and
11 ordered `By Paragraph` chunks. The local repair uses 27.5 pt Arial, native
`•` bullets, fixed text sizing, and preserved bold, italic, and color runs.
The local output pages 5–15 and all 11 Google-rendered pilot pages were
reviewed. Each state reveals the next paragraph; the final state preserves the
nested bullet hierarchy, colored score ranges, bold/italic runs, and one-line
longest items visible in the reference.

**Export-transfer observation:** the first helper call used
`include_base64: false` and received a PDF file reference without
`workspace_path`, so it could not save a local PDF. One bounded compatibility
fetch with `include_base64: true` returned the 69,135-byte PDF; it was written
locally and rendered without printing or retaining the base64 and without a
shell/network downloader. This is another small-export confirmation of the
connector-to-workspace handoff behavior in the [Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).
For future small exports, use the documented one-fetch helper wrapper with
`include_base64: true` from the start. Do not repeat the failed default fetch.

**Reusable rule:** for a genuine paragraph reveal, preserve the ordered
paragraph build as cumulative static slides. Repair imported bullet-font and
auto-fit defects before expansion, keep emphasis runs editable, then verify
every Google-rendered state for progression, hierarchy, clipping, and
consistency. This rule is limited to content-bearing paragraph builds; do not
turn effect markers or decorative changes into slides without inspecting the
actual build states.

### Round 19 — Batch 1 Course Grading paragraph-build pilot

**Status:** a second content-bearing paragraph-build family passed local
review, native Google Slides outline readback, and page-by-page Google PDF
review. This strengthens the local-first rule for editable paragraph builds;
it does not accept Batch 1. The native 7-slide pilot is
[in Drive Pilots](https://docs.google.com/presentation/d/1GXnEv1AfcqdL2rVJEqtDkvLmh0SCdVXOi0CzmePTstI/edit).
The outline returned seven ordered slide IDs (`p1`–`p7`) with cumulative text.

The source is `01-408st-introduction.key`, Keynote slide order 7 / Fall PDF
page 6 / candidate slide 7. One `By Paragraph` build contains seven ordered
chunks, one for each visible paragraph. After the page 4 expansion, this
source appears at output page 17; its cumulative states occupy output pages
17–23. The local repair sets the Course Grading title to 72 pt Arial, restores
the attendance heading's Roboto Condensed face and removes its blank lead
paragraph and bullet, and sets the body to 34 pt Arial with explicit native
bullets and source-matched indentation/spacing. Bold and colored `opts in` and
`opts out` text remains editable. The longest `~24` item fits on one line.
All seven local pages and all seven Google PDF pages were inspected; Google's
65,752-byte PDF ends on a state matching Fall reference page 6.

The pilot package was reduced to 118,470 bytes with
[`prune_pptx_slides.py`](prune_pptx_slides.py), selecting expanded candidate
pages 17–23 and retaining only relationship-reachable presentation parts. The
full expanded local candidate has 127 pages (111 baseline pages plus 16
additional static states from the two confirmed builds); it has not yet been
imported as a full deck. The local Google PDF and renders are under
`out/.build/batch-01/pilots/course-grading-google-render/`.

**Export-transfer observation:** the render helper's fetch was wrapped from
the outset to set `include_base64: true`. It returned the 65,752-byte PDF in
one bounded connector call, then the helper saved and rendered it locally.
The base64 was neither printed nor retained. No preliminary fetch, `curl`, or
shell/network downloader was used. This matches the documented small-PDF
compatibility route in the [Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

**Reusable rule:** on a verified `By Paragraph` build, preserve the exact
chunk order and emit cumulative states. Repair the imported text box's font,
auto-fit, bullets, hierarchy, and line fit in the local PPTX first; use a
compact pruned subset for the native Google pilot. Read back the slide order,
export once, and inspect every page. Use a native Google repair as a backup
when a Google-only difference remains or that particular family has stronger
Google-first evidence. This does not justify expanding decorative effects or
the other 50 unclassified build-containing slides.

### Round 20 — Batch 1 Course Objectives paragraph-build pilot

**Status:** the third content-bearing paragraph-build family passed local
review, native Google Slides outline readback, and page-by-page Google PDF
review. It supports the local-first default for the tested family and keeps
the documented native Google repair route available for slide-specific
roundtrip defects. This pilot does not accept Batch 1. The native 9-slide
pilot is [in Drive Pilots](https://docs.google.com/presentation/d/1V61ibVuXM_6DQyQHDUjWUC1i701EVe63yDTBlHejBho/edit).
Its outline returned nine ordered slides (`p1`–`p9`) with cumulative text.

The source is `01-408st-introduction.key`, Keynote slide order 16 / Fall PDF
page 15 / converted slide 16. One `By Paragraph` build contains nine ordered
chunks. The expanded candidate places its nine states at output pages 32–40.
The local repair sets the `What` title to 72 pt Arial, widens the body box,
uses 33.5 pt Arial, and restores native bullet glyphs, paragraph indents, and
source-matched spacing. Bold runs and the red emphasis in `not` remain
editable. All nine local states and all nine Google PDF pages were inspected;
the progression is cumulative, and the final state matches Fall PDF page 15
in hierarchy, emphasis, line wrapping, and overall fit.

The pilot package was pruned to 120,613 bytes, selecting expanded candidate
pages 32–40 and retaining their reachable package relationships. The native
Google PDF is 53,569 bytes with nine pages; its rendered images and PDF are at
`out/.build/batch-01/pilots/course-objectives-google-render/`. The full
expanded local candidate now has 135 pages (111 baseline pages plus 24 added
states across the three classified builds) and has not been imported as a full
deck.

**Export-transfer observation:** the Slides helper was wrapped from the
start to set `include_base64: true`. One bounded fetch returned the
53,569-byte PDF; the helper saved and rendered all nine pages. The payload was
not printed or retained, and no preliminary failed request or shell/network
downloader was used. This matches the small-export compatibility procedure
in the [Drive guide](GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

**Reusable rule:** for an inspected `By Paragraph` build, expand only the
meaningful ordered chunks into cumulative states. In this family, explicit
font, box width, native bullet, and paragraph spacing adjustments preserved
the source layout in both local and Google renders. Keep rich text runs
editable; verify each state, not just the final slide. Native Google editing
remains the fallback when a local repair does not survive import or the
specific slide family has stronger Google-first evidence. This brings the
classified count to three of 52 build-containing slides; 49 remain.

### Round 21 — Batch 1 Introduction mixed banner/question build

**Status:** the mixed build on Introduction PDF page 17 passed local review,
native Google Slides readback, native repair, and page-by-page Google PDF
review. The six states are in the [Round 21 pilot](https://docs.google.com/presentation/d/1-5fHYWt5-CrwBGVkAwGXopHCW09CvbwHtjs3ZyyL3xE/edit).
This pilot tests the native Google fallback on one Google-only line-style
defect; it does not accept Batch 1.

The adjacent Introduction PDF page 16 / Keynote slide order 17 has a single
`All at Once` pop build with one chunk (`1512343`). It displays the complete
slide as one state, so no duplicate static page is added. This disposition is
recorded in `non_expansions` in the build-expansion manifest.

For PDF page 17 / Keynote slide order 20 / converted slide 20, the source has
two ordered builds: first an `All at Once` build for the response banner, then
a `By Bullet Group` build for five questions. The first static state therefore
contains the title and banner; the next five states add one question each.
The build IDs are `1580522` then `1580521`, and the chunk IDs are recorded in
playback order in the manifest. The editable source PPTX's body text is shape
272, banner background is shape 273, and banner text is shape 274. The six
local states occupy output pages 42–47. Their question content and line
wrapping match Fall PDF page 17.

The pruned pilot PPTX is 116,870 bytes. Google imported it as six native
slides; outline readback confirmed `p1`–`p6` in order and cumulative question
text. The first Google PDF was structurally correct, but its banner background
used `DASH_DOT` instead of the source's fine dotted line. A single
`batchUpdate` changed `outline.dashStyle` to `DOT` for the banner shape on all
six slides. Native readback confirmed `DOT` on all six shapes, and the final
47,286-byte, six-page Google PDF was visually inspected. The final slide
matches the source's title, five questions, banner placement, and fine dotted
border. The Google outline's other objects remain editable.

The PDF export used the documented Slides helper with one bounded
`include_base64: true` fetch from the outset. The helper materialized the
47,286-byte PDF and rendered all six pages. No preliminary failed fetch,
`curl`, or shell/network downloader was used; Drive actions were serialized
with at least 5.5 seconds between calls.

**Reusable rules:** for a slide with multiple independent Keynote builds,
order build groups by the decoded slide build order, then preserve each
group's own chunk order. Do not sort all chunks by archive ID or treat the
chunk total as the state count. First preserve the complete local build
sequence, then inspect Google's import. When the only remaining mismatch is
Google's conversion of a native shape property, repair that property in Google
on each duplicated state and verify the full exported PDF. This supplements
the local-first default with a measured, targeted native fallback. Five of 52
build-bearing slides were classified at the end of Round 21; 47 remained then.

### Round 22 — Batch 1 Introduction page 18 image/headline build

**Status:** Introduction PDF page 18 passed local review, native Google
structure readback, a targeted native text correction, and visual review of
both pages of the final Google PDF. The [Round 22 rev2 pilot](https://docs.google.com/presentation/d/1v2k50MCauNUHFpSalMdhsQTmCK227KzTSJBN8pw2FkU/edit)
is in the Drive `Pilots` folder. This pilot classifies one more of the 52
build-bearing slides; Batch 1 remains unaccepted.

The source is `01-408st-introduction.key`, PDF page 18, Keynote slide order
21, converted PPTX slide 21. It has two ordered `All at Once` builds: chunk
`1513933` reveals the article excerpt image, then chunk `1514037` reveals its
editable headline, “A space error: $370 million for an integer overflow.”
The image is the package asset `Data/pasted-image-4629.tiff`; the headline is
a separate editable text shape. The original static photo, title, and other
slide objects remain visible in both states. The source build IDs, chunks,
and hidden-shape mapping are in
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json).

The local reconstruction starts with the Keynote asset rather than a crop of
the PDF page, so the two build states do not flatten the image and headline
together. [`prepare_intro_page18_build.py`](prepare_intro_page18_build.py)
converts that TIFF asset to PNG without changing its pixels, crops the
unneeded upper portion using a source rectangle, and restores the headline as
native text. The local version uses 27 pt text after checking the rendered
line fit; its headline PDF bounding box closely matches the Fall reference.
The article image uses a 20.2% top crop from the Keynote asset.
The two-slide candidate was pruned with the existing
[`prune_pptx_slides.py`](prune_pptx_slides.py) utility, preserving package
relationships and notes.

Google imported both slides in order and retained the headline as a native
text shape. The first Google PDF render showed that the imported headline was
too small and slightly low. One revision-guarded native update changed its
font to 31 pt and moved it up 75,000 EMU. A following structure readback
confirmed the shape and transform. The final Google PDF is 183,530 bytes and
has two inspected pages: page 1 has the article scan without the headline;
page 2 adds the editable one-line headline. Its width and baseline are close
to the Fall reference and it is neither wrapped nor clipped. Google's
exported text bounding box is about 31.0 pt high, compared with 35.9 pt in
the reference. Font substitution leaves a small residual height difference;
record it rather than rasterizing the editable text.

The final PDF was exported with the Slides helper's one-call compatibility
path (`include_base64: true`) and its chunk receiver. We did not use `curl`,
a shell downloader, or a failed preliminary fetch. Drive operations were
serialized with at least 5.5 seconds between calls.

**Reusable rules:** decode build target IDs and playback order before
classifying a slide from its effect names. Resolve each target ID to its real
embedded asset or native shape; a PDF screenshot that combines two reveal
states is not a valid substitute for an editable build sequence. Reuse the
source image asset for the image state, then reveal text as a separate native
object. If local PowerPoint rendering needs a fixed font size to avoid
auto-fit or wrapping, compare its measured text box with the source, then
repeat the check in Google's exported PDF because font substitution can
change size and baseline again. A small Google-only geometry mismatch can be
repaired natively with a guarded, minimal update and then verified by a fresh
export. Six of 52 build-bearing slides were classified at the end of Round 22;
46 remained then.

### Round 23 — Batch 1 Introduction page 12 AI-policy build

**Status:** The two-state AI-policy build passed local review, native Google
readback, and visual comparison of both Google PDF pages with the Fall
reference. The [Round 23 pilot](https://docs.google.com/presentation/d/1muNbqcniyME0GVQnnwVEM2oi2WpGUOapIpsVQ9pnJ88/edit)
is in Drive `Pilots`. Google retained the slide order, editable text, speaker
notes, title/subtitle/list hierarchy, and source line breaks. No Google-only
repair was needed.

The source is `01-408st-introduction.key`, PDF page 12, Keynote slide order 13,
converted PPTX slide 13. The decoded playback order has two `All at Once`
chunks: `1410287` reveals the subtitle “Only when explicitly permitted,” then
`1410288` reveals the four-paragraph AI-policy list. Build target IDs
`1394224` and `1391987` resolve to the subtitle and list. The title remains
static. Keep two cumulative states: title plus subtitle, then title, subtitle,
and the complete list. They occupy output pages 29–30 in the current expanded
candidate. The target IDs, hidden-shape operation, and state labels are in the
[build-expansion manifest](final-batches/batch-01-build-expansion.json).

The original converted slide wrapped the title and subtitle, let them overlap
the body, and had an empty bullet glyph. The reproducible repair in
[`repair_batch01_introduction.py`](repair_batch01_introduction.py) sets the
title, subtitle, and body to Arial 72, 61, and 33 pt, respectively, adjusts
their text boxes, disables text auto-fit, restores native bullet formatting
and indentation, and uses 45 pt line spacing. This keeps all content editable
and matches the Fall reference's five-line list layout. Both local states
passed inspection.

The native Google pilot contains two ordered slides. Structure readback found
the title and subtitle on both, with the editable four-paragraph list added on
the second; the title, body, underline, and subtitle remained separate native
objects. The final Google PDF is 44,489 bytes. At 36 dpi its two page images
are 512 × 384 pixels, matching the Fall reference raster size; both states
were inspected side by side. State 1 has only the title and subtitle; state 2
adds the full list. Neither state wraps or clips, and font, bullet indentation,
bold/color emphasis, and line breaks closely match the source.

The Slides export helper used its bounded `include_base64: true` compatibility
path from the outset and wrote the PDF through its chunk receiver. No `curl`,
shell downloader, or failed preliminary fetch was used; Google calls were
serialized with at least 5.5 seconds between them.

**Reusable rules:** decode target IDs and build playback order before creating
static states. Keep text-bearing reveals editable. When import damages line
fit, first set the intended font family and a measured size, resize the text
box, and disable auto-fit; verify source wrapping and hierarchy in the local
render, then confirm that Google's import preserves them. If imported bullets
are empty or missing, use paragraph bullet formatting with explicit
indentation rather than leaving a typed bullet or rasterizing the list. This
pilot shows that a targeted local repair can pass Google import without a
second edit route. At the Round 23 checkpoint, seven of 52 build-bearing
slides were classified and 45 remained. The latest Round 27 count and evidence
are recorded below.

## Full-batch working-deck workflow

The full local candidate is the reproducible assembly source; the native
Google Slides deck is the live surface for visual review and iterative fixes
after the first import. Put every full-size batch deck—including an
unfinished working copy—in the shared Drive root above `Pilots`. Label an
unfinished file `WIP - needs fixes`; keep that same native deck there through
review and rename it as the accepted batch only after the complete acceptance
gate passes. Reserve `Pilots` for small, isolated test decks and disposable
API/edit checks. Do not put a full batch in `Pilots` even when it is
provisional.

Workflow:

1. Build and repair the source PPTX locally so its structure, notes, and maps
   can be reproduced. Import one full-size WIP deck to the shared Drive root.
2. Read back native slide order, text editability, notes, and slide count.
   Export one full Google PDF and inspect every page against the source.
3. Apply each confirmed visual repair directly to the same native Google deck
   in a small, targeted update. Read back the edited objects, export a fresh
   Google PDF after the repair set, and inspect the affected pages. Keep a
   record of which changes were local and which were Google-native.
4. When build classification adds or changes static states, update the WIP
   deck's structure and order, then verify the affected slides and full count
   again. Keep the local PPTX and source/build maps as the reproducible record.
   Do not mark the deck accepted until the final full-PDF pass is complete.

The current [Batch 1 WIP deck](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit)
was imported from the 142-page local candidate and remains at the shared
root. Native outline readback confirmed 142 ordered slides. The latest Google
PDF export is 5,233,045 bytes and has 142 pages. Contact sheets have been
reviewed across all pages; full-size follow-up on flagged slides and repairs
remain open. The user reports that a brief visual check found about 90% of
pages looking fine; that is preliminary feedback, not acceptance. The local
first-round conversion evidence still guides repairs: use native Google edits
for defects that appear or remain after import, and preserve local repair
sources for reproducibility. Batch 1 is not accepted; do not start Batch 2.

## Round 24 — Batch 1 divider import and visual standard

The first full-batch Google export showed blank pages 1 and 63 where the local
PPTX has its two required source-deck dividers. Google native readback returned
`pageElements: null` for both slides. The local package contains two standard
Arial text boxes on each slide; fonts were not missing. Inspection of
[`build_batch_candidate.py`](build_batch_candidate.py) found that the custom
DrawingML text boxes omitted `a:prstGeom`. LibreOffice rendered them, but
Google's import discarded them. A corrected two-slide pilot added
`a:prstGeom prst="rect"` and retained both text boxes as editable objects in
Google readback and its PDF export. This isolates the geometry omission as the
cause for these divider slides.

The batch builder now creates every divider with a full-slide solid pale-yellow
background (`#FFF2CC`), centered 24 pt bold Arial exact-filename text, and
centered 28 pt regular Arial topic text. Keep both text boxes editable and
include explicit rectangle geometry. The current full WIP was repaired in
place: pages 1 and 63 now show the correct filename and following topic. Native
readback confirms both text objects and font sizes; the latest full Google PDF
confirms the yellow background and text visually. The
[two-divider Google pilot](https://docs.google.com/presentation/d/1K9wKFR8PCSwFg1DOCdTAqFPyNwBLojTJfruFe2Jy6Bs/edit?usp=drivesdk)
verified that the repaired labels remain editable after import. The full WIP
export has 142 pages, matching the native slide count. Apply this standard to
all final batches; retain the filename and topic as separate centered text
boxes so each remains easy to read and edit.

### Generated render cleanup

Per-slide PNGs are disposable review output when their source PDF is retained
and can be rendered again. After broad review, remove superseded page PNGs and
keep the source PDFs, final candidate PPTX, ordered map, repair/media assets,
and contact sheets or individual exception images still needed for review. Do
not delete source images or repair crops as if they were renders. This cleanup
removed 3,409 per-page PNG renders (761.2 MiB) with nearby PDFs and 393
superseded Round 23 page renders (about 55.6 MiB); the PDFs and 18 current
comparison sheets remain. The `.build` directory fell from 2.7 GiB to 2.0 GiB.
Repeat this cleanup periodically after a review/export cycle.

## 2026-12-01 PNG review-render cleanup

After recording the page findings and source comparisons in the Round 153–157
review maps and this runbook, removed 1,022 disposable PNGs (319,941,780 bytes)
from these ignored render directories:

- `out/.build/batch-02/round153-output301-review/`
- `out/.build/batch-02/round154-output302-review/`
- `out/.build/batch-02/round155-output303-review/`
- `out/.build/batch-02/round156-output304-review/`
- `out/.build/batch-02/round157-slide43-full-export/`
- `out/.build/batch-02/round157-output310-review/`

After the R161–R163 focused reviews, removed another 677 disposable
intermediate/low-resolution PNG renders (56,812,042 bytes). The R163 final
150 dpi page 129 and exact-source page 46 were retained for evidence; page 130
remains as the pre-repair baseline for output 321. Round 164 later rendered
Google PDF pages 130–136 for the output 321–327 focused review; those selected
pages and the fresh PDF remain under ignored `out/.build/batch-02/round164-slide47-review/`.
Across both cleanup passes, 1,699 PNGs (376,753,822 bytes) were removed. Full
PDFs and maps remain; page renders are regenerable from the saved PDFs.

These were source/Google page renders, zoom crops, and incomplete export-helper
render output; no tracked repair script referenced them. Kept the 25 source or
repair PNG assets used by active rebuilds: 17 Batch 1 diagram crops, seven
Batch 2 photo/portrait assets, and one existing state-diagram image. No PDFs,
PPTX files, source images, or tracked files were removed. Recreate review PNGs
from the saved source or Google PDF when needed. When the export helper saves a
complete PDF but its whole-deck raster stage exceeds the time window, retain
the PDF and render affected pages in bounded groups.
Before deleting superseded candidate or render snapshots, inventory their file
types and recover any unique repair finding into the tracked runbook, diagnostic,
map, or repair script. Keep the active candidate and any source/media input
needed to reproduce its repairs; generated review images and old exports are
safe to remove once their durable evidence is recorded.

## Round 25 — Batch 1 Course Grading table typography

The Fall reference is `slides/f26-pdfs/01-408st-introduction.pdf`, pages 7–8;
these are output pages 24–25 in the 142-slide Batch 1 deck. The reference PDF
uses an 80 pt Source Sans Pro title and 66 pt Bebas Neue text in its editable
two-column tables. The first import had converted the titles to 60 pt Arial,
the cell text to 24 pt Arial, and the table cells to top alignment. The table
labels were visibly too small and sat near the top of their rows.

The full native WIP was repaired in place. Its titles now use Source Sans Pro
80 pt; all table cells use Bebas Neue 66 pt, with source blue labels, black
weights, and middle alignment. Page 24's five row heights were adjusted to
92/92/77/92/92 pt to match the source; page 25's four imported row heights
already matched the reference. A fresh 142-page Google export was reviewed at
full size on pages 24–25 and visually matches the source table sizing and
alignment. The latest full export is
`out/.build/batch-01/round24-grading-cell-style/presentation.pdf` (142 pages,
5,233,045 bytes, SHA256
`5b9a067f0c27afe19439008a4e8b291d86de6842da6f692309076cb8b0bdf66d`).

The two-slide [Round 25 rev2 PPTX import pilot](https://docs.google.com/presentation/d/1zpf9oltsH7I2OY9IrnIrTFKPhKpgb4AnMrFpSLM3A-w/edit?usp=drivesdk)
was imported into Drive `Pilots`. Native readback confirms 66 pt Bebas Neue,
MIDDLE alignment, and the intended row heights on both tables. Its two-page
Google export is saved at
`out/.build/batch-01/round24-grading-import-pilot2/presentation.pdf` and was
visually checked against reference pages 7–8. The title face is
normalized to Arial 80 pt by PPTX import; the full WIP therefore keeps the
exact Source Sans Pro style through a direct native edit. The first pilot
without explicit DrawingML table-cell anchoring read back as TOP even though
its PDF looked centered. Set both the text-body anchor and
`a:tcPr anchor="ctr"`; the rev2 import then read back MIDDLE. See the
[official Google Slides request reference](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request)
for the native text-style and table-cell update request fields.

The reusable local repair is in
[`repair_batch01_introduction.py`](repair_batch01_introduction.py). It writes
the source font sizes, centered table text, and source row heights into the
editable source PPTX. `fc-match` on this Linux host resolves both Bebas Neue
and Source Sans Pro to DejaVu Sans, so LibreOffice's local rendering substitutes
the fonts and wraps the table labels. The Google import pilot retains Bebas
Neue and visually matches the source; use the Google export as the acceptance
view for those font-dependent pages. The current full local candidate is
`out/.build/batch-01/assembled/batch-01-expanded-candidate-round24b.pptx`.
It was patched only at `ppt/slides/slide8.xml` and `slide9.xml` from the repaired
Introduction source package; validation confirms the other 834 package parts
are unchanged. This preserves the page 18 source-image reconstruction. Do not
clean-rebuild the full candidate from the manifest until that page 18 repair is
included in the rebuild inputs.

## Pre-Round 26 local rebuild checkpoint — 2026-11-27

The ignored `.build` directory was absent at the start of this session. The
Fall Keynotes were reconverted with the already authorized project
`libreoffice --headless` workflow, the tracked Introduction and Fault/Error
repair scripts were applied, the 111-page candidate was rebuilt, the page 18
article image and headline were restored, and the six currently classified
build slides were expanded. For the page 18 reconstruction, pass the original
converted Introduction PPTX as `--source-pptx`: the repaired package has the
article screenshot but no separate headline shape for the two-state build.
Apply `prepare_intro_page18_build.py` before `expand_batch_build_states.py`.

The resulting ignored candidate is
`out/.build/batch-01/assembled/batch-01-expanded-candidate.pptx`; its output map
is `out/.build/batch-01/assembled/batch-01-expanded-map.csv`. The map has 142
consecutive rows, including the two divider rows. The active presentation order
has 142 slide references; every relationship and slide part resolves, the PPTX
ZIP integrity check passes, and LibreOffice exports 142 PDF pages. The local
PDF is 32,564,269 bytes and remains diagnostic only because Linux font
substitution affects some reference typography. These checks do not accept the
batch. The existing 142-slide native WIP remains the Drive repair surface and
has not been replaced by this candidate.

The current Drive account could list the project folder, and the native
`STATUS` Doc was created, read, and edited there. The user confirmed that no
separate Drive authorization was needed in this session. The course schedule
slide remains outside the repair scope. At this checkpoint, 45 build-bearing
slides remained unclassified; Round 26 below supersedes that count.

## Round 26 — Batch 1 Introduction object builds and local rebuild

Round 26 classified the two object-build sequences on
`slides/f26-pdfs/01-408st-introduction.pdf`, pages 2–3, using the Keynote
playback order and the editable converted PPTX shapes. Page 2 maps to Keynote
slide order 3 and converted slide 3. Its two ordered `All at Once` chunks,
`1408959` then `1408960`, become cumulative states: first the WHERE label and
value, then the WHEN label and value. The local source repair preserves the
Fall 2026 value instead of the stale seasonal phrase. Page 3 maps to Keynote
slide order 4 and converted slide 4. Chunks `1239500`, `1585362`, and `1276827`
reveal, in order, the lecture block, attendance/course-material note, and
communication block. The static title and textbook block remain visible in
all three states. Shape visibility and chunk IDs are recorded in
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json).

Round 26 also classified Introduction PDF page 14 (Keynote slide order 15,
converted slide 15). Its one `All at Once` chunk (`1423417`) reveals the
acknowledgments text group in a single step; there is no intermediate
paragraph sequence. Preserve the complete slide as one editable static state
and do not add a duplicate reveal slide. The local candidate's output page 35
was checked against Fall PDF page 14. The expanded map records the one final
state and its chunk ID.

The local candidate and map were rebuilt from the 111-slide baseline, with the
page 18 image/headline reconstruction applied before state expansion. The
candidate has 145 ordered slides and the map has 145 consecutive rows. PPTX
ZIP integrity passed; all 145 presentation slide references resolve to slide
parts. The local PDF has 145 pages, is 4,156,059 bytes, and has SHA256
`df67fc44426f31f85bc72e540c878f8e5cd6de396cd4122b96fa8ba0d144bd50`. Local
pages 3–7 were inspected against the exact Fall PDF pages 2–3. Both sequences
preserve their ordered reveals and readable layout. Linux font substitution
means this PDF is diagnostic only.

The two expanded source slides add five states to the prior 142-slide local
candidate; the second source-deck divider moves from local output page 63 to
page 66. Ten of 52 build-bearing slides are classified: eight expanded source
slides account for 42 cumulative states, while the single-chunk builds on pages
14 and 16 add no extra states. Forty-two build-bearing slides remain. The
existing native Google WIP was not changed in Round 26 and still records 142
slides. The five new states have not yet been verified in Google. Complete
their native readback and Google PDF review after incorporating the structural
change into the same WIP deck.

The local candidate and PDF live in ignored `out/.build/batch-01/`; regenerate
them with the tracked build and repair scripts if absent. The user-owned course
schedule slide remains outside the repair scope. Continue the flagged-page
review and build classification; Batch 1 remains unaccepted and Batch 2 must
wait for the full acceptance gate.

## Round 27 — Batch 1 Introduction Learning Objective paragraph build

Round 27 classified the meaningful three-paragraph build on the exact Fall
Introduction PDF page 27. Its Keynote slide order and converted PPTX slide are
both 30. The ordered chunks are `1574228`, `1574267`, and `1574300`; editable
text shape `352` reveals one, two, and then all three paragraphs. The source
and state operations are recorded in
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json).

The first local render exposed an empty DrawingML bullet character, a blank
lead paragraph in both heading and body, and imported heading/body sizes of 30
and 28 pt. The tracked
[`repair_batch01_introduction.py`](repair_batch01_introduction.py) now removes
only those blank paragraphs, preserves every rich text run, supplies a native
editable bullet, and restores the source-based hierarchy: a 40 pt editable
heading and 36 pt body, with the body text beginning at x≈93 pt and bullet at
x≈69 pt. The three body paragraphs use 45 pt line spacing. The title and body
remain editable; no text region was flattened.

To retain the previously restored page 18 article image, the repaired
Introduction slide XML was copied into the corresponding source slide part of
the page-18-restored 142-slide local assembly before expanding states. The same
tracked state expander then produced 147 slides and a 147-row output map. The
output map is consecutive, all ordered slide references resolve, and PPTX ZIP
integrity passes. The second source-deck divider is now local output page 68.
The reproducible PPTX, map, and PDF stay under ignored
`out/.build/batch-01/`.

Local output pages 62–64 were inspected against
`slides/f26-pdfs/01-408st-introduction.pdf`, page 27. Page 62 shows the first
paragraph, page 63 adds the second, and page 64 adds the third. The restored
bullet, editability, hierarchy, and 45 pt source line-spacing rhythm are
visible in all states. Liberation Sans fallback wraps some paragraphs to four
lines locally instead of the three source lines. The local LibreOffice PDF has
147 pages and is 4,158,723 bytes, SHA256
`ef72b57542fb5457e387f23082525977d1cf68f2e945abf33d628c41170d9a88`. Linux
LibreOffice substitutes Source Sans Pro with Liberation Sans, so some line
wraps differ from the embedded-font source PDF; use the native Google export
for acceptance.

Eleven of 52 build-bearing slides are now classified: nine expanded source
slides account for 45 cumulative static states, and the one-chunk builds on
pages 14 and 16 remain single slides. Forty-one build-bearing slides remain.
The page 27 structural change has not been integrated into the native Google
WIP; that same 142-slide presentation remains the live surface. At the Round 27
close, native readback and Google PDF verification for the page 27 and page 2–3
states had not yet been done. Round 28's pilot-only verification is recorded
below. Batch 1 remains unaccepted; do not start Batch 2 until every acceptance
check passes.

## Round 28 — Batch 1 Google verification pilot for build states

Round 28 imported a focused eight-slide review deck into the project's
`Pilots` folder. It samples local candidate positions 3–7 and 62–64, covering
the two states on Introduction PDF page 2, the three states on page 3, and the
three states on page 27. The source, local slide, build-state, and pilot-page
crosswalk is recorded in
[`batch-01-round28-google-pilot-map.csv`](final-batches/batch-01-round28-google-pilot-map.csv).

The native Google Slides pilot is
[CS408 Batch 1 Round 27 build states - review pilot](https://docs.google.com/presentation/d/1yVQs-RXPXoLUeMr8nnDLEsn-9jj6tHp7IW-tjVj_GuQ/edit)
(ID `1yVQs-RXPXoLUeMr8nnDLEsn-9jj6tHp7IW-tjVj_GuQ`). Drive metadata showed
the native Slides MIME type, the expected `Pilots` parent, and 1,178,623
bytes. Its outline revision was `wFh71IhIz4iFZg`; native readback returned
eight slides in order. Every sampled slide retained editable text. Page 2's
final state contains the Fall 2026 value, page 3 progresses through its three
ordered content reveals, and page 27 progresses through one, two, then all
three objective paragraphs. Native readback shows a 40 pt heading and 36 pt
body on the objective states.

The Google-exported PDF has eight pages, is 591,184 bytes, and has SHA256
`9f79d475cfb53ef87443b4b5430140b16abf876997f969bb1ea90f30fdafe397`. Every
page was inspected against the exact Fall Introduction PDF: pilot pages 1–2
against source page 2, pages 3–5 against source page 3, and pages 6–8 against
source page 27. The reveal order, final content, editable text, and paragraph
progression match. The final page 2 state intentionally uses “Fall 2026” in
place of the stale seasonal phrase in the source PDF. The rendered PDF and
120 dpi page images are in ignored `out/.build/batch-01/pilots/round27-build-states/google-render/`;
regenerate them through the documented Google export helper if they are
missing. The export used the bounded connected-tool `include_base64` path;
no shell or network downloader was used.

This pilot closes the Round 27 pending native verification for these eight
sampled states. It does not integrate the 147-slide local structure into the
existing full WIP: the root presentation remains the same 142-slide deck and
was not modified in this round. The other 41 build-bearing slides, full-batch
reconciliation, flagged-page review, and complete 142-plus-page WIP inspection
remain open. Batch 1 remains unaccepted, and Batch 2 must wait for the full
acceptance gate.

## Round 29 — Batch 1 cover photo and panels in full WIP

**Recorded:** 2026-11-28

Round 29 continued in the same full native presentation in the shared Drive
root. Before work, Drive metadata confirmed the existing WIP ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, native Slides MIME type,
project folder parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, size 19,262,122
bytes, and title `CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`.
The current Slides API revision is `mEV_c_nCguc_IQ` and its ordered slide IDs
are `p1` through `p142`.

**Repair route:** local source repair for the Introduction cover, followed by
the confirmed native Google repair in place. `repair_batch01_introduction.py`
now reconstructs the page 2 cover as a cropped picture behind two editable
text objects. The crop comes from the exact Fall Introduction PDF. The title
remains a two-line, 96.67 pt Bebas Neue text box; the three-line quote remains
editable Roboto Condensed text over the source-matched translucent brown panel.
The local builder preserves the original slide object and restores the photo
as a separate image element rather than flattening the complete slide.

Output page 2 maps to source page 1 of
`slides/f26-pdfs/01-408st-introduction.pdf`. Native readback at revision
`mEV_c_nCguc_IQ` confirms the full-slide image object `p2_round29_bg` behind
editable title object `p2_i163` and quote object `p2_i164`. The title and quote
content, fonts, sizes, positions, and panel fills remain editable. The fresh
Google PDF shows the exact cover crop, title, and quote-panel placement against
the Fall reference. Page 2 is the repaired cover; the local system lacks Bebas
Neue and Roboto Condensed, so LibreOffice line wrapping is diagnostic only.

Output page 64 maps to source page 1 of
`slides/f26-pdfs/02-408st-fault-error-failure.pdf`. The native slide retains its
source photo and has editable title object `p64_i238` and quote object
`p64_i239`. Native readback confirms the two-line title and three quote lines;
the panels use the source-matched translucent brown fills. The Google PDF page
was checked against the exact Fall Fault/Error cover. Both page repairs were
visually inspected from the same fresh full-deck export.

The Google-exported PDF has 142 pages, is 5,299,986 bytes, and has SHA256
`fb172ef445e150960d683aa3b01cfcfeba5f627ceb2c0172eefde5168359e2c2`. It is in
ignored `out/.build/batch-01/wip-round29-after-cover-photo-panels/`. The PDF was
rendered locally for inspection; no Drive or signed-reference download used a
shell/network downloader. Native order and slide count remain 142. The same
WIP is unaccepted, and the 147-slide local candidate has not been integrated.

The reproducible expanded candidate is
`out/.build/batch-01/round29/rebuild-v2/batch-01-expanded-candidate.pptx`
(39,494,683 bytes, SHA256
`5e12bceca939cb6dbda4baf7a7ca616e0955786e7ba9afe2359fcc761ce4e9e0`) with a
147-row map. Its local PDF has 147 pages and is 28,501,659 bytes, SHA256
`06748e758845faf5f28695da2c43d8059e8183dbded3ed2e5e13b3064a1927d4`.
Ordered slide relationships and ZIP integrity pass. The map's second divider
is at output page 68; the live 142-slide WIP still has it at page 63. These
large outputs remain ignored scratch and must be regenerated if missing.

Six of 142 live-WIP pages are confirmed repaired (about 4%): the two dividers,
Course Grading pages 24–25, and cover pages 2 and 64. Full-size follow-up has
not counted all pages that still require repair; the remaining visual leads are
a review queue, not a defect count. Forty-one of 52 build-bearing slides still
need classification. Complete structural reconciliation, remaining page
repairs, full-deck native readback, and inspection of every final Google PDF
page remain open. Batch 1 is not accepted; do not begin Batch 2.

## Round 34 — Batch 1 final heading review and note size

**Recorded:** 2026-11-28. This checkpoint supersedes the Round 29 status
snapshot above. The same full native WIP remains in the project Drive root,
ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`; metadata confirms native
Slides MIME type, parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, title
`CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`, and size
20,356,502 bytes. Native readback returned revision `2TePmxHN4YTmwg` and
142 ordered slides. No duplicate full-batch presentation was created.

The Round 30–33 repair series was applied in place to this WIP. It repaired
the dotted response banner and build states on output pages 42–48, the
article-image/headline placement on pages 49–50, layout and stray numbering
on page 70, composited image/text balance on pages 87–90, source text and
diagram labels on pages 123–125, extra bullet marks over code on page 132,
and title sizing/position on pages 139–140. Page 42's banner uses three
separate editable white ellipse bullets; the rotated editable banner text is
44 pt with corrected line spacing. Page 139's editable question wraps into
the same three lines as its source after its x-position was restored.
The page-image composition assets are reproducible with
[`build_batch01_round30_repair_assets.py`](build_batch01_round30_repair_assets.py);
the individual native edits and affected pages are recorded in this round.

The last page 42 objective-heading adjustment was made at native revision
`2TePmxHN4YTmwg` after the preceding export. It moved the editable heading to
the source-aligned position and restored its size/indent. The Round 34 Google
PDF was exported after that edit with the documented helper and bounded
`include_base64: true` compatibility fetch, without `curl` or another shell
downloader. It has 142 pages, is 5,278,199 bytes, and has SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. The PDF
and all 142 72-dpi renders are in ignored
`out/.build/batch-01/round34-final-review/`.

Output page 42 maps to `slides/f26-pdfs/01-408st-introduction.pdf`, page 16.
The fresh Google rendering was compared at 1024 × 768 with that exact Fall
PDF page after the last edit. The objective heading and body, dotted banner
outline, three bullet positions, rotated text, and banner placement now
closely align; the small remaining glyph/line-height differences are from
Google rendering. The export still has 142 pages because these are visual
repairs; the 147-slide local candidate remains unintegrated.

**Historical note-size checkpoint:** The earlier Round 34–36 WIP used 8 pt
speaker notes under the then-current user instruction. The user later changed
the project-wide rule to 9 pt on every slide, including slides without authored
notes. Round 40 and the current reusable method above record that update; use
9 pt for all current and future batches.

The user specified that every slide's speaker notes should use 8 pt. The
existing WIP has 76 populated notes and 66 empty note placeholders. A native
Slides update set the populated note text runs to 8 pt; readback verified all
populated runs at 8 pt. This is a formatting-only rule: preserve note text,
and do not spend time visually inspecting notes. Set the same size and verify
by readback on every subsequent batch.

At this historical Round 34 checkpoint, the Drive export and selected-page
repairs did not constitute acceptance. Full-page comparison, source/build-map
completion, build classification, structural reconciliation, and the
acceptance record were still open; the then-current instruction was to wait on
Batch 2. Round 58 later passed the Batch 1 acceptance gate, so Batch 2 is now
active. See the current checkpoint and queue at the top of this runbook.

## Round 35 — 8 pt speaker notes and single-state build classifications

**Recorded:** 2026-11-28. This update follows the Round 34 slide review. The
same native WIP remains in the project Drive root at
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`; it has 142 ordered slides and
native revision `To489WEWXyjpnw`. Its latest slide PDF remains the Round 34
export: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. The
speaker-note change did not alter slide content or order, so no new visual PDF
review was needed.

The user set all slide speaker-note text to 8 pt and asked that notes not be
visually inspected. A native formatting pass set every populated note shape in
the current WIP to 8 pt. Readback checked all 273 text runs across 76 populated
note shapes; every run is 8 pt. The other 66 speaker-note placeholders have no
text to format and remain empty. That 8 pt rule applied only at this historical
checkpoint and was superseded by the 9 pt rule documented in Round 40. The
tracked [`build_batch_candidate.py`](build_batch_candidate.py) at that time
wrote explicit 8 pt run and paragraph-default properties into copied speaker
notes before import. The helper was later updated to the 9 pt project rule;
each imported native deck still gets a text-size readback.

The tracked
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json)
now records 19 of 52 build-bearing slides as classified: nine expanded source
slides account for 45 cumulative static states, and ten single-chunk builds
stay as one final static slide. The one-state builds are Introduction PDF
pages 5, 14, and 16, and Fault/Error PDF pages 5, 14, 32, 42, 50, 59, and 76.
The Fault/Error pages map to WIP output pages 68, 77, 95, 105, 113, 122, and
139; Introduction page 5 maps to output page 16. This classification did not
change the candidate's 147-slide structure or the 142-slide Google WIP order.
The Fault/Error comparisons found no missing intermediate instructional
state; title wrapping on source pages 32, 42, and 50, the definition wrapping
on page 14, and the question position on page 76 remain in the visual-repair
queue. Thirty-three build-bearing slides still need classification.

Batch 1 remains unaccepted. Structural reconciliation, remaining repairs, and
full-page review are open; do not start Batch 2 before the acceptance gate.

## Round 36 — continued build expansion and 8 pt speaker notes

**Recorded:** 2026-11-28. The existing native Batch 1 WIP remains the one
142-slide presentation in the project root, ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, at native revision
`To489WEWXyjpnw`. Its latest slide PDF is still the Round 34 export: 142 pages,
5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. Round 36
changed only local build classification and package generation; there was no
Google Slides write, so the native order and slide PDF remain unchanged.

The tracked
[`batch-01-build-expansion.json`](final-batches/batch-01-build-expansion.json)
now classifies 37 of 52 build-bearing slides: 27 expanded source slides map to
144 cumulative states, and ten no-expansion decisions retain one final static
slide each. Fifteen build-bearing slides remain unclassified. The new states
cover Introduction PDF page 25 (three cumulative bullet states plus the
completed System Under Test diagram), Introduction pages 28–30 (2, 2, and 5
paragraph states), and Fault/Error pages 2, 19, 23, 27, 30, 33, 35, 64, 70–72,
75, 77, and 79. Fault/Error page 27 maps two motivation paragraphs, its answer
group, and the final strike-through annotation. Page 77 maps a nine-row
By Row build to synchronized editable tables in graphic frames 766 and 768;
the row count grows together in each state. Page 79 pairs its spacing-only
chunk with the Next Time line and has seven visible recap states. The local
source/build map records every row and chunk ID.

The regenerated candidate is under ignored
`out/.build/batch-01/round36-build-classification/`. It has 228 ordered slides,
228 map rows, valid ZIP integrity, and 228 PDF pages. The PPTX SHA256 is
`a833cfac50b2ebe3299cc91d6ffdc19cfb5906f560f9a600b5cb36d3c1282067`. The local
PDF is 28,598,713 bytes with SHA256
`ccd13eb3f99f935042bcec967812faf0fe6ac0c725e2cb4339be516993964bac`. Local
renders for page 77 states 1, 2, 5, and 9 show the two tables growing in
alignment; LibreOffice wraps the long table title, so the Google PDF remains
the font-sensitive acceptance reference. All 270 populated local candidate
note runs read back at 8 pt.

The full WIP's 273 populated note runs across 76 shapes remain 8 pt by native
readback; 66 note placeholders are empty. No note was visually inspected. The
tracked candidate builder and state expander set copied notes to 8 pt, and the
expander re-applies 8 pt to original and cloned note XML so existing local
inputs cannot retain a larger note-master default.

Round 36 fixed a source-map lookup issue in the expander: `converted_pptx_slide`
is local to each source deck, not an assembled-batch slide number. Classified
no-expansion records now resolve against the unique source filename and exact
PDF page, then verify the per-deck converted-slide number. This preserves the
original manifest values while annotating the correct assembled map rows. The
expander also supports `visible_table_rows` so editable table frames can retain
their row-by-row animation sequence.

The Google WIP remains at 142 slides, and the second source-deck divider stays
at output page 63 there until structural changes are integrated. The expanded
candidate places it at page 77. The user-owned Introduction schedule stays at
Google output page 26; the Round 37 source/build map places it at local output
page 29, and it has not been edited. The batch is not accepted. Next: classify the remaining 15 build
dispositions, finish the full-page source review, reconcile the final structure
into the same native WIP, read back its order and relevant objects, export a
fresh Google PDF, inspect every page, and document the acceptance gate before
starting Batch 2.

## Round 37 — complete build dispositions and local repair set

**Recorded:** 2026-11-28. The same Batch 1 Google Slides WIP remains in the
project root, ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, with Drive
metadata confirming its native Slides type, project-folder parent, and
20,356,502-byte size. Native Slides readback confirms revision
`To489WEWXyjpnw`; it still has 142 slides. The latest Google PDF remains Round
34: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. No full
WIP write was made in this round.

The tracked build manifest now has dispositions for all 52 build-bearing
slides. Thirty-seven source slides expand into 198 cumulative animation-free
states; 15 source slides with no additional meaningful static states retain
one static slide each. The regenerated local candidate has 272 ordered slides
and map rows: 198 `source_build_state`, 72 `source_pdf_page_candidate`, and 2
`source_deck_divider` rows. Every slide reference resolves to a package part,
ZIP integrity passes, and the local PDF has 272 pages. The PPTX is 40,918,364
bytes, SHA256
`972670dcc49e3b74dbcf7f3a27faf2d35730170a3488c6ff87821de7d7521a64`; the
34,064,204-byte PDF has SHA256
`78aab49b5cbc76580590eb0e7cfff874060140a65e20244e8d6c3c5975bf1f01`. Both
artifacts are under ignored
`out/.build/batch-01/round37-build-classification/` and can be regenerated
from tracked inputs. Local LibreOffice font substitutions limit visual
acceptance use; the Google PDF is still the final renderer for font-sensitive
checks.

The Introduction PDF page 26 build now has nine ordered output states at local
pages 64–72. Its first eight states use editable source diagram objects with
the source crop hidden; the final state hides those objects and shows the exact
Fall crop. The eight intermediate states and final state were locally reviewed
against the source. The source image is used only for the final complete state
because the individual converted diagram objects did not reproduce the source
reliably. The oracle-label text boxes use explicit 36 pt centered geometry to
prevent multi-row overlap. Fault/Error PDF page 12 uses native bullets and
30 pt text to clear the card below it. Fault/Error PDF page 69 uses adjusted
body/callout bullets, 29 pt body text, 18 pt code, paragraph spacing, and
correct z-order; the local output no longer has body/code overlap. These are
local PPTX repairs, not verified Google repairs; recheck them after structural
integration.

All 305 populated speaker-note text runs in the local candidate read back at
8 pt. The existing 142-slide WIP has 273 populated runs across 76 note shapes,
all read back at 8 pt, with 66 empty placeholders. The builder and expander
set copied and cloned note text to 8 pt. Notes are checked by text readback;
no visual note review is required.

Batch 1 remains unaccepted. The 272-slide candidate is not integrated into the
same native WIP. Full page-by-page candidate review, structural reconciliation,
native order/object readback, fresh Google export, and review of every Google
page against the best exact-revision source remain open. The user-owned course
schedule slide remains unchanged. Do not start Batch 2 until every acceptance
check passes.

## Round 39 — source page 24 and page 61 repairs

**Recorded:** 2026-11-28. The same Batch 1 native Google Slides WIP remains in
the shared project root, ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`.
Drive metadata confirms its native Slides MIME type, project-root parent, and
20,356,502-byte size. Native readback confirms revision `To489WEWXyjpnw` and
142 ordered slides. This round made no Drive write. The latest Google PDF is
still the Round 34 export: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`.

The tracked [`repair_batch01_fault_error.py`](repair_batch01_fault_error.py)
now repairs Fault/Error PDF page 24, local candidate output 130. It removes
the stale overlay objects and replaces only the corrupted 431 × 406 pt image
region with the exact Fall PDF crop; the title `We just fixed a failure`
remains editable. The rebuilt local page matches the reference crop and title
placement. This repair increases the script's source-photo repair set from
four regions to five. The same run also corrected a stale body-text match so
the page 69 repair runs against the current converted PPTX source.

Fault/Error PDF page 61, local candidate output 202, differed in its first
paragraph from the selected Fall reference. The local source repair restores
the exact wording as editable styled text, retains the existing bold and color
emphasis, repairs the bullets, and fits the text above the editable state
cards. The local rendering no longer overlaps the cards. LibreOffice's
substitute font wraps the first bullet to three lines while the exact PDF uses
two; the current full WIP slide `p124` already reads back the exact Fall text
in 28 pt Arial. A fresh Google PDF comparison remains part of structural
reconciliation because the Round 39 local candidate has not been imported.

Fault/Error PDF page 69's four meaningful states render locally without the
previous body/code overlap: outputs 224–225 were rechecked after the rebuild.
The local source style remains editable, with the 29 pt body, 18 pt code, and
corrected bullets and spacing. The rest of the 272-page candidate was reviewed
in Round 38; Round 39 rechecked the three changed page groups (130, 202, and
224–225) against the exact Fall PDFs.

The rebuilt candidate is in ignored
`out/.build/batch-01/round39-page24-repair/`. It has 272 ordered slides, 272
map rows, valid ZIP integrity, and no `p:timing` animation elements. The map
has 198 `source_build_state`, 72 `source_pdf_page_candidate`, and 2
`source_deck_divider` rows. The PPTX is 41,741,711 bytes, SHA256
`3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`; its
272-page local diagnostic PDF is 5,228,469 bytes, SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. All 305
populated candidate note runs read back at 8 pt. Native speaker-note text
remains an 8 pt rule; this session's presentation readback returned 133
populated runs, all explicitly 8 pt, while the earlier full readback recorded
273 runs across 76 shapes. No notes were visually inspected. The durable map is
[`batch-01-round39-expanded-map.csv`](final-batches/batch-01-round39-expanded-map.csv).

The WIP remains at 142 slides and the Round 34 Google PDF remains current. The
Round 39 272-slide candidate is not integrated into the WIP, Batch 1 is not
accepted, and Batch 2 must not start. Next, reconcile the candidate's source
order and 198 expanded states into the existing WIP, preserve the user-owned
schedule page, then read back native order/objects, export a fresh full Google
PDF, and review every page against its best exact-revision source.

The structural reconciliation is now represented by two additional tracked
maps. [batch-01-wip-round39-correspondence.csv](final-batches/batch-01-wip-round39-correspondence.csv)
maps all 142 native WIP slides to ordered candidate rows (140 native text
matches and two image-only source-order alignments). The
[reconciler](reconcile_batch01_wip_candidate.py) corrected 14 provisional
state matches after comparing the full text of each WIP slide against the
ordered candidate states for that source page. The companion
[batch-01-round39-wip-expansion-gaps.csv](final-batches/batch-01-round39-wip-expansion-gaps.csv)
records 130 unmapped candidate rows at 32 insertion anchors; together the maps
cover all 272 candidate rows. Output page 16's nested group text is editable;
the earlier contrary indication resulted from a field mask that omitted group
children. Native insertion is not complete yet. The next step is to verify
duplicate-and-state-edit requests in a small Pilot, then apply mapped state
operations to the same WIP presentation.

## Round 40 — 9 pt notes on every slide and structural insertion pilot

**Recorded:** 2026-11-28. Round 40 supersedes the 8 pt note-size rule recorded
in Rounds 35–39. The single native Batch 1 WIP remains in the project root at
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. Its 142-slide native revision
is now `81I4pqOtZCYd2A`. Round 40 changed speaker-note formatting only; slide
order and visible slide content remain unchanged. The latest slide export is
still the Round 34 Google PDF: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`.

The user changed the rule to 9 pt for every slide, including slides without
authored speaker notes, and asked that note formatting not be visually
reviewed. Native readback confirmed all 142 slides have a notes text run and
all 339 runs are 9 pt. The 66 previously empty notes bodies each received a
single ordinary space styled at 9 pt. The whitespace is visually empty and
provides a native text run for the font size. The operation preserved all
existing note text.

The tracked [`speaker_notes.py`](speaker_notes.py) helper now sets all existing
note runs/defaults to 9 pt, adds a notes page to every slide without one, and
anchors an empty body with an ordinary-space run. Both
[`build_batch_candidate.py`](build_batch_candidate.py) and
[`expand_batch_build_states.py`](expand_batch_build_states.py) call it before
writing their output packages. A 272-slide package check, based on the
Round 39 candidate with no slide-content changes, confirmed one unique notes
page per slide, 9 pt run properties throughout, valid notes-to-slide
relationships and content-type entries, 272 map rows, and 117 blank-note
anchors. A two-slide builder smoke check likewise confirmed note pages and
9 pt anchors on both its generated divider and a source slide. No note was
visually inspected.

The small API pilot in Drive `Pilots`, ID
`1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0`, tested the operation needed to
insert missing states into the existing WIP. `duplicateObject` with an
explicit child-object ID map and `deleteObject` succeeded in one batch update;
`updateSlidesPosition` then placed the clone at the requested position.
Native readback confirmed the 9-slide order and the clone's child IDs. This is
pilot evidence, not full-batch integration. The 142-row correspondence map and
130-row gap map at 32 insertion anchors remain the structural plan. Fourteen
provisional source/build-state matches were corrected by comparing native
slide text within the known source page. Those are map corrections, not visual
slide repairs, and do not produce a repair percentage.

The permission workflow is also explicit: before requesting any future
permission, first try to update the live `STATUS` Doc with the exact blocked
action and scope. If the Doc update is blocked too, use the platform's actual
approval flow; do not send an ordinary chat approval request. Current project
Drive and `libreoffice --headless` access are active. The latest
`python3 codex_usage.py read` returned `5h 95% left · weekly 75% left`.

Batch 1 remains unaccepted. Next, insert the 130 mapped rows at their 32
anchors into the same native WIP, preserving source/build order and the
user-owned schedule at WIP page 26. Then read back all slide order, source
maps, relevant objects, and 9 pt note runs; export a fresh Google PDF; inspect
all pages; and continue repairs until the acceptance gate passes. Do not start
Batch 2 yet.

## Round 41 — full native map reconciliation and state-edit pilot

**Recorded:** 2026-11-28. This entry supersedes the current-state mapping
counts and method in the Round 39–40 summaries above. The full Batch 1 WIP is
still the same 142-slide native deck in the shared project root,
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, at revision
`81I4pqOtZCYd2A` as last verified. No full-WIP write was made in Round 41.
The latest full Google PDF remains the Round 34 export: 142 pages, 5,278,199
bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`.

The Round 39 correspondence had provisional text matches because compact
presentation-text readback omitted text nested inside some groups. Rebuild the
WIP text readback from `get_presentation` with the slide `pageElements` field,
recursively walk group children, and retain each native element ID. The
tracked [reconciler](reconcile_batch01_wip_candidate.py) now aligns the whole
142-slide sequence against all 272 candidate rows, using slide text as the
primary signal and native object-ID overlap as additional evidence. It
corrected 28 mappings relative to the initial Round 39 map. Visual comparison
then corrected two more ties, for 30 total: WIP slides 128 and 136 are the
final 7/7 states of Fault/Error PDF pages 65 and 73. Their intermediate
picture-mask states retain the same image object IDs and extracted text, so
text/object-ID alignment cannot distinguish the displayed state. WIP slide 90
is Fault/Error PDF page 27 state 4/4; WIP slide 137 is page 74's final static
slide. WIP slide 58 is Introduction page 26 state 8/9.

The updated
[correspondence map](final-batches/batch-01-wip-round39-correspondence.csv)
covers all 142 WIP slides in order. The updated
[gap map](final-batches/batch-01-round39-wip-expansion-gaps.csv) has 130 rows
at 31 insertion anchors; every row is `source_build_state`. The global check
finds no missing source-page slides. Only Introduction page 26 is partial in
the current WIP; it lacks states 1–7 and 9/9. Fault/Error pages 65 and 73
already contain their final state, so the missing states are 1–6 on each.
These alignments are source/map fixes, not visual repairs, and do not establish
a repaired-slide percentage. All original source-deck and topic order must
remain intact. The two visually confirmed choices are reproducible in
[`batch-01-wip-visual-alignment-overrides.json`](final-batches/batch-01-wip-visual-alignment-overrides.json),
which the reconciler accepts with `--overrides`.

Round 41 extended the small Slides API pilot in Drive `Pilots`. Its 11-slide
state test deck is
[`1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0`](https://docs.google.com/presentation/d/1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0/edit),
last read at revision `OrbahhG7xWvjMw`. On cloned slides, removing a grouped
object and calling `deleteText` to retain only a selected editable paragraph
both worked; native readback confirmed the surviving objects/text and slide
position. Combined with Round 40, the pilot confirms `duplicateObject` with
explicit child-ID mapping, grouped-object deletion, `deleteText`, and
`updateSlidesPosition` as available small-test operations. It does not prove
all 130 transformations or their visual fidelity; table-row and picture-mask
operations still need classification and verification. Verify pilot metadata
before any further write.

**Current next work:** export a fresh Google PDF and compare all 272 pages against
the best exact-revision sources. Repair confirmed defects in the WIP, export
again, and complete the map, exception log, PDF evidence, and acceptance record.
Batch 1 is not accepted and Batch 2 must not begin until the full gate passes.

## Round 42 — build-operation classification and API operation tests

**Recorded:** 2026-11-28. The existing Batch 1 WIP was rechecked through the
connected Drive tools. It is still the 142-slide native presentation
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME` in the project root, at
revision `81I4pqOtZCYd2A`; metadata confirms the project-root parent. The
Round 34 142-page Google PDF remains the latest full export. No full-WIP
write was made in Round 42.

Every one of the 130 gap rows at 31 anchors has at least one classified
operation in `batch-01-build-expansion.json`. Operation-key occurrences are
17 `hidden_shape_ids`, 91 `visible_paragraphs`, 20
`hidden_drawing_object_ids`, 12 `picture_region_masks`, and 8
`visible_table_rows`; these counts overlap when a state needs more than one
operation. A live object-ID check found all targeted slide elements except
image ID `350` on Introduction page 26's current WIP slide 58. It is correctly
absent from that state 8/9 slide. Candidate output 72 contains the
source-repair image for state 9/9 (2048×736 pixels; source asset
`cs408-intro-page26-diagram.png`) at 0, 5,080,000 EMU with size 13,004,800 ×
4,673,600 EMU. Create it on state 9/9; skip removal requests for the absent
image on states 1–7. This special local source repair supplements the ordinary
manifest operations.

The Round 24 Course Grading pilot
`1zpf9oltsH7I2OY9IrnIRTFKPhKpgb4AnMrFpSLM3A-w` is confirmed in `Pilots`.
On a duplicate of its second slide, `deleteTableRow` changed the table from
four rows to three; native readback confirmed the original two-slide control
deck was unchanged. In the Round 40/41 API pilot
`1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0`, `replaceImage` changed the
image on the existing test clone, and `createImage` added a separate image to
slide `p8`, both using a local PNG sidecar. Native readback confirmed the
replacement image source and the new object ID `r42CreatedImage`. These pilot
tests verify request support and sidecar transfer; full-batch rendering and
source comparison remain necessary.

The tracked dry-run planner
[`prepare_batch01_wip_state_plan.py`](prepare_batch01_wip_state_plan.py) now
generates the ordered request plan from the compact native readback, candidate
PPTX, maps, manifest, and exact media. It contains 130 `duplicateObject`
requests and 617 phase-one edits: 85 `deleteText`, 72 `deleteTableRow`, 12
`replaceImage`, 317 `deleteObject`, and one `createImage`. Thirteen local image
sidecars total about 2.04 MB. It also prepares 129 single-slide position
updates for 31 insertion anchors, ending with 272 unique slide IDs. Duplicate
requests run in descending output order; the planner simulates those source
insertions, then positions one slide at a time in ascending candidate order.
The API pilot showed that multi-slide position updates must list the slides in
their current order, so one-slide moves avoid ambiguous group ordering.

The planner creates the repaired Introduction page 26 diagram only on state
9/9; the absent image ID `350` is not deleted from states 1–7. The transparent,
zero-content object at candidate output 102 is removed rather than using
`deleteText(ALL)`, which left an empty bullet marker in the pilot. For picture
regions, the extracted local masks are passed through an ordered
`image_uris` array; the pilot confirmed that multiple local sidecars transfer
in one request. These are operation and plan checks, not full-deck acceptance.
No full-WIP structural write has been made. Before applying the plan, read the
WIP metadata and revision again, compare the plan against that fresh native
state, and use its exact revision in `requiredRevisionId`. Then read back all
272 slides, export a fresh Google PDF, and review every page against the
exact-revision sources. Preserve the user-owned schedule slide at WIP page 26.
Batch 1 remains unaccepted.

## Round 43 — phase-one build-state integration

**Recorded:** 2026-11-28. Drive metadata again confirmed the same native WIP
in the project root. Its title still contains `142 slides (Round 23)`; this is
the same file ID, not a duplicate. The source readback used by the plan was
revision `81I4pqOtZCYd2A`, and the guarded 617-request batch update completed
with 617 replies. The returned revision and subsequent native readback are
`9XZgOPRlL04Qkg`.

The post-write readback found 272 slides and exactly the 272 planned slide IDs:
no missing IDs, extra IDs, or duplicate slide IDs. All 130 generated slide IDs
were present. The locally repaired Introduction page 26 image was created as
`b1o072_image350` on cloned slide `b1o072_slide` (candidate output 72, state
9/9). Google readback reports a size of 51,200 × 18,400 EMU with 254× scale,
which gives the planned 13,004,800 × 4,673,600 EMU dimensions at the 0,
5,080,000 EMU position. The user-owned schedule slide remains object `p26`;
phase one did not target it. The WIP is still in intermediate insertion order.

The Round 34 Google PDF remains the latest full export (142 pages, 5,278,199
bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`); it
predates the 130-slide addition and is not evidence for the current WIP. The
full-page Google comparison must happen after the final order is established.

The planner now emits 272 `updateSlidesPosition` requests in a separate
mutation, with every final slide ID listed exactly once: 129 actual moves
followed by 143 same-position no-ops. A prior pilot showed multi-slide move
requests must list IDs in their current order; the planner therefore uses
single-slide moves and simulates them in output order. Before the full reorder,
test one same-position request on a small pilot, read the WIP's current
metadata and revision again, and apply the complete order set with that fresh
`requiredRevisionId`. Read back all 272 positions before exporting.

The `get_presentation` readback used for this historical check, including an
explicit `slides(objectId,notesProperties(speakerNotesObjectId))` field mask,
returned no speaker-note properties. A later single-slide `get_slide` check
showed that `slideProperties.notesPage` exposes the native notes page and its
text runs. The 130 clones were not audited through that route at the time, so
their note status remains historically unverified until a current per-slide
audit covers them. Do not infer their native 9 pt styling from the local PPTX
package alone. The original 142 WIP slides had 339 note runs at 9 pt, including
blank-note anchors, before duplication.

For recursive grouped-object readback, the Slides REST field name is
`elementGroup`, not `group`; a guessed `pageElements.group.children` field
mask returns HTTP 400. Use the full presentation response when a field mask
would omit nested group IDs. The official
[PageElement and Group schema](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages)
documents the field name.

Round 43 completes structural integration only. Final slide order, cloned note
metadata, a fresh Google PDF, full-page source review, any resulting repairs,
and acceptance evidence are still required. Batch 1 is not accepted.


## Reusable conversion and repair lessons

These rules consolidate evidence from the source audits and Rounds 16–151.
Follow them across all 16 batches and keep batch-specific evidence in each
diagnostic and map.

### Source order, build states, and provenance

- Use the completed source-selection audits. Prefer Fall 2026 whenever it
  covers a selected topic; include only the six already-selected complete
  older-only units. Preserve each deck, topic, and meaningful animation
  sequence whole and in order.
- Decode Keynote show order and skipped-slide metadata before comparing page
  counts. A Keynote package's slide-record count, visible preview image, and
  LibreOffice export may include skipped content or omit newer slide content;
  compare the active show sequence with the best exact-revision PDF and inspect
  unmatched pages before deciding what belongs.
- Expand meaningful animation/build steps into ordered, animation-free static
  states. Map every output row to the exact source deck, source slide, and
  build state. Give every generated divider its own map row. Keep map
  alignment separate from visual-repair accounting: linking a native slide to
  its source/build row changes provenance, not slide appearance.
- For grouped objects, use full native presentation readback and recursively
  walk elementGroup children; the REST field name is elementGroup, not group.
  Compact text endpoints can omit child text. Text and IDs can also be
  insufficient to distinguish progressive image-mask states when an image
  retains the same object ID; use exact-source visual evidence and record the
  override in the map.

### Editable construction and repair route

- Prefer editable text, shapes, tables, diagrams, and native pictures. Repair
  font size, text-box geometry, alignment, line wrapping, and z-order before
  flattening anything. If no reliable editable repair reproduces a region,
  flatten only that object or region; reserve image-only repair for the last
  resort.
- A local PPTX repair is the reproducible route when source content, media, or
  structure must survive import. Use the existing native Google WIP for
  confirmed import-only visual fixes. Rebuild and reconcile the full source
  deck only when content, build states, order, or structure changes, or when
  a repair must be encoded locally to survive import.
- Generated dividers use full-slide #FFF2CC, editable centered Arial filename
  (24 pt bold) and following topic (28 pt regular), with explicit DrawingML
  rectangle geometry on both text boxes. Without the preset rectangle
  geometry, Google Slides imported the labels blank.
- For images, preserve aspect ratio and fit diagrams, screenshots, charts, and
  UI fully inside their intended frame. Crop-to-fill is for decorative
  photography only. In native readback, effective size is size multiplied by
  transform scale; a raw image size can be a placeholder and must not be
  mistaken for its displayed dimensions.
- Editable table fixes can require cell-level properties. For the Course
  Grading table, include the cell anchor property for vertical middle alignment.
  Google PPTX import mapped the Source Sans Pro title to Arial; the native
  Google repair restored Source Sans Pro. LibreOffice lacked Bebas Neue and
  Source Sans Pro and substituted DejaVu Sans. Use Google's fresh PDF for
  font-sensitive acceptance.
- Inspect exact-source typography and list metrics after Google import rather
  than assuming PowerPoint formatting transferred faithfully. In Round 151,
  the input PPTX encoded 45% bullet size, but Google rendered those bullets at
  full body-text size. The repair kept the seven list lines editable, removed
  the imported bullet formatting, and added seven editable ellipse shapes at
  measured source positions and size. Restore the intended font family before
  changing text geometry; Source Sans Pro 59 pt / 36 pt fixed title overlap
  without shrinking text. Recheck title, body start, bullet size, spacing, and
  logos together in a fresh Google PDF page.
- Set every speaker-note run to 9 pt, including an ordinary-space run on an
  otherwise empty notes body. Preserve authored notes. Verify note styles by
  native text metadata only; never inspect notes visually. A local package
  check cannot prove a duplicated note's final native style.

### Native edit sequencing and verification

- Use small Pilot decks to verify a new Slides API operation before applying
  it to a full batch. Build duplicate/child-ID maps explicitly. DeleteText
  with ALL can leave an empty bullet marker; delete a truly empty object
  instead. For sidecar media, keep image_uris in the same order as the
  matching image requests. The native `replaceImage` request uses the exact
  Google Slides API fields `imageObjectId`, `url`, and
  `imageReplaceMethod`; `objectId` and `imageUrl` belong to other request
  shapes and are invalid here. Set the `url` to the local image-path
  placeholder and pass that same file through the connector's `image_uris`
  sidecar parameter.
- Complete all slide duplication and content edits before changing order. Read
  back the complete resulting slide set, then reorder in a separate guarded
  mutation. Simulate every position request from the live order; for a
  delivered deck, include every final slide ID exactly once. Round 44 tested a
  same-position no-op on Pilot slide `p1` at index 0. Readback at revision
  `mwVhbcO6V10VyA` returned all 11 slide IDs in the original order. Round 45
  applied the simulated 272-request order to the full WIP: 129 moves and 143
  no-ops. The post-write readback at `iFundVtnBZdjXg` exactly matches candidate
  order. Position changes do not edit slide content; a structural rebuild or
  order change still invalidates prior visual QA.
- Validate local package integrity, slide relationships, source/build map
  sequence, and PDF page count. After final native order is established, make
  one structural readback, use it for an object-level issue check, then export
  and render every Google PDF page. Compare each output page with its best
  exact-revision source. Collect concrete defects and repair in one consolidated
  pass; use a second consolidated pass only if defects remain. A structural
  rebuild or order change invalidates prior visual QA.
- Use Google rendering for final appearance. LibreOffice substitution is
  diagnostic only when required fonts are absent. Do not use shell downloaders
  for Drive files or signed references; pace connected Drive calls by at least
  5.5 seconds. Keep full working decks in the project root and small pilots
  only in Pilots.
- A complete Google PDF export can be saved even when a full `pdftoppm` pass
  stops before all page images are written. Keep the complete PDF, render the
  affected page directly, and record that the full-deck PNG pass was incomplete;
  a focused page check does not replace the later full-batch visual review.
- Acceptance is batch-wide: source/build/divider map, local package checks,
  native order/object readback, correct notes metadata, fresh Google PDF,
  every-page source comparison, exception log, and acceptance date. Do not
  begin the next batch until the current batch passes the entire gate.

## Round 44 — same-position Pilot readback and usage-helper escalation

The 11-slide API Pilot is stored in the project `Pilots` folder. Before
testing the planner's 143 same-position requests on the Batch 1 deck, Round 44
sent `updateSlidesPosition` for Pilot slide `p1` at insertion index 0 under
revision `ggunStuWmxChyg`. Google accepted the request and returned revision
`mwVhbcO6V10VyA`. Native readback at that revision returned the same 11 slide
IDs, in the same order. This confirms a same-position request leaves this
small deck order unchanged. It does not replace simulation and full-order
readback for the 272-slide reorder.

Round 44 also re-read the full WIP order at revision `9XZgOPRlL04Qkg` and
confirmed all 272 expected slide IDs exactly once. The tracked
[`plan_batch01_wip_reorder.py`](plan_batch01_wip_reorder.py) validates those
IDs against the candidate, gap, and correspondence maps, simulates moves from
that live order, and produced 129 moves plus 143 same-position no-ops. The
native readback SHA256 is
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`; the
ignored plan is `out/.build/batch-01/round44-reorder-plan.json`. Before the
position write, read the WIP again and regenerate the plan if its revision or
slide sequence changed. At the end of Round 44, no final-order write had yet
been sent; Round 45 records the subsequent write and native readback.

The sandboxed `python3 codex_usage.py read` later exited while loading the
Codex CLI status screen. Update STATUS with the exact blocked command and the
last successful reading before requesting permission. The platform's actual
`require_escalated` execution then succeeded at 2026-11-28 21:49 UTC and
returned `5h 75% left · weekly 71% left`; no approval remains pending. If the
helper fails again, do not treat an approved command prefix as proof that it
can read the CLI database in the sandbox; first update STATUS, then use the
platform escalation flow.

## Round 45 — full WIP final-order write and readback

**Recorded:** 2026-11-28. The full Batch 1 WIP remained the same 272-slide
native presentation in the shared project root. Before writing, a fresh
readback at revision `9XZgOPRlL04Qkg` returned all 272 unique slide IDs. The
tracked live-order planner validated that sequence against the candidate and
source/build maps, then simulated 129 single-slide moves and 143
same-position no-ops. The plan contained one position request for each final
slide ID exactly once; the source readback SHA256 was
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`.

One guarded `batch_update_presentation` call applied all 272 position requests
using the fresh required revision. Google returned revision
`iFundVtnBZdjXg`. After the required Drive-call pacing, a new native order
readback returned 272 slides and 272 unique IDs; the resulting sequence
exactly equals `expectedFinalSlideIds` in the dry-run plan. The user-owned
schedule object `p26` is at zero-based index 28 (candidate output 29) and its
content was not changed. The position mutation changed order only.

This completes the native final-order gate, not Batch 1 acceptance. The latest
full Google PDF is still the Round 34 export (142 pages, 5,278,199 bytes,
SHA256 `f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`).
Round 46 later verified all note objects and text styles by native metadata.
Export a fresh 272-page Google PDF, compare every page with its exact-revision
source, repair confirmed defects, and record the final exceptions and
acceptance evidence. Never inspect speaker notes visually.

## Round 46 — native speaker notes verification

**Recorded:** 2026-11-28. A full native `get_presentation` readback at WIP
revision `iFundVtnBZdjXg` returned 272 slides with 272 unique slide IDs and
all 272 notes pages. Every notes page had a `speakerNotesObjectId` resolving to
its native text shape. Across the full deck, the readback found 689 speaker
note text runs: all 689 have explicit 9 pt font size, with zero runs at any
other or missing size. There are 411 blank-note anchor runs and no slides
missing a notes run. The check used text style metadata only; speaker notes
were not inspected visually or recorded in the audit.

The compact per-slide result is tracked in
[`batch-01-round45-native-note-audit.csv`](final-batches/batch-01-round45-native-note-audit.csv).
It contains output position, slide ID, notes object ID, run counts, 9 pt
counts, and blank-anchor counts, but no note text. The same full native
readback found 1,294 page elements: 966 shapes, 79 images, 22 tables, and 19
groups. Batch 1 still needs a fresh 272-page Google PDF and full page-by-page
source review, any resulting repairs, the exception log, and acceptance
evidence. The Round 34 142-page PDF is stale and cannot support acceptance.

## Round 47 — full WIP Google export and visual scan

**Recorded:** 2026-11-28. The current 272-slide WIP remained at native
revision `iFundVtnBZdjXg` with all slide IDs in candidate order. The Slides
export/render helper fetched the current Google PDF once. It has 272 pages, is
7,810,323 bytes, and has SHA256
`194c88d6041aa3c52823ffadd16cb3e25f80809a71ea4ad8d784237bd27f3ecf`. The
local file is `out/.build/batch-01/round47-google-export/presentation.pdf`.
The helper reported a 30-second local render-wait timeout after the PDF had
been fetched, but all 272 slide PNGs were present. Do not repeat the Google
export for this unchanged revision to recover from the local wait message.
The PDF, PNGs, details, and contact sheets are ignored, regenerable artifacts
under `out/.build/`; the hash and review record are the durable evidence.

The full 272-page first-pass visual comparison used 34 contact sheets, eight
output pages per sheet, and the Round 39 expanded map. The matching exact Fall
sources were `slides/f26-pdfs/01-408st-introduction.pdf` and
`slides/f26-pdfs/02-408st-fault-error-failure.pdf`, with their `.key` files
used as source/build evidence. Each output was compared with its mapped source
page/build state; early states were not expected to show later build content.
Contact-sheet coverage is a complete scan, but confirmed issues still need
high-resolution source/native-object diagnosis and repair, so it is not an
acceptance review and does not establish a repaired-slide percentage. Most
pages look acceptable at contact-sheet scale; the current issues are clustered
in a smaller set of titles, image/content anomalies, blank-bullet residue, and
several build-diagram sequences. This is a qualitative scan result, not a
completed-repair count.

### Confirmed findings and unresolved leads

- Output 1's divider is correct: solid `#FFF2CC`, exact filename, centered
  24 pt bold Arial, and following topic in centered 28 pt regular Arial. The
  second divider at output 85 also appeared correct at contact-sheet scale.
- Output 2 has an extra brown rectangle behind the first two lines of its
  cover text. The source places all three lines directly over the image.
  Inspect native fill/shape layering, then remove or repair only the excess
  overlay while preserving the cover image and editable text.
- Output 29 is user-owned schedule object `p26`; do not edit its content.
  Record the requested user repair as a user-owned exception.
- Output 30's “How to succeed in CS408” title wraps to two lines while the
  source has a single line. Correct its text-box geometry or reduce only its
  title size as needed; verify with Google rendering.
- Output 35's acknowledgment-arrow direction may be reversed. This is a lead,
  not a confirmed defect; compare at high resolution with the exact source.
- Output 58 is blank while Introduction PDF page 23 contains a webpage
  screenshot. Check the Keynote media and native slide elements before
  deciding whether to recreate the image or use a region-level fallback.
- Output 59 contains “Why test?” plus stray “That’s how” text; Introduction
  PDF page 24 contains only the heading. Inspect the source build chronology
  and map before editing, since the output state may be mapped incorrectly.
- Empty bullet markers and small dots recur in many generated states. Trimming
  text with `deleteText(ALL)` can leave a bullet marker; remove the unused
  paragraph or bullet formatting, or delete a fully unused text object. Every
  retained bulleted paragraph must contain visible text.
- Diagram problems recur in build sequences: outputs 64–72 (Introduction PDF
  page 26), 210–216 (Fault/Error page 65), and 240–246 (Fault/Error page 73)
  show oversized or displaced lines and missing diagram components. Compare
  each state with the matching source/build stage before repairing shapes or
  masks. Do not judge an early state against the final diagram alone.
- “Modeling Computations” title wraps across outputs 166–192 while its source
  title is one line. Identify title objects across the cloned states and make
  a consistent title-only fit repair.
- The page 77 table row progression at outputs 255–264 appeared correctly
  staged at contact-sheet scale; retain both editable tables unless further
  page-level evidence shows an issue.

Do not label all 272 pages “repaired” because they passed the scan. Keep three
separate counts in the diagnostic: pages first-pass reviewed, confirmed
defects corrected and verified, and unresolved exceptions/leads. Source/map
alignment corrections are provenance work, not visual repairs. After a
consolidated repair set, read back affected native objects, export one fresh
Google PDF, inspect every changed page and adjacent build state, and update the
map and exception log. Do not edit schedule object `p26`, inspect speaker
notes visually, or start Batch 2 before acceptance.

## Round 48 — visible native Slides comment workflow

**Recorded:** 2026-11-28. The user requested a visible comment attached to the
first slide of the existing 272-slide Batch 1 WIP. An earlier Drive
file-comments request created “my test comment 2” as a Drive-level comment;
the user did not see it on the slide, and the API readback had `anchor: null`.

The working route is the native Slides API `insertComment` request sent
through the connected presentation `batchUpdate` tool, targeting the native
slide page object ID. After reading the current presentation, we sent:

```json
{"insertComment":{"content":"my test comment 3","objectId":"p1"}}
```

The request used the current revision. `get_presentation_comments` returned
thread `doco.fbHy4JHq9mMdoEYDPEw30A`, with a page anchor for `p1`. The user
confirmed that “my test comment 3” was visible on slide 1. This confirms the
native API route and slide anchor for future slide comments. The comment is a
review annotation, not slide content: this test did not change slide elements,
order, or the visual-review status, and it is not a Batch 1 acceptance check.
On 2026-11-29, the user independently followed up that they could now see “my
test comment 3” in the slide UI; no additional write was needed.

See [the Drive access guide's Slides comments section](GOOGLE_DRIVE_ACCESS.md#slides-comments)
for the reusable request and the distinction from Drive file-level comments.

## Round 49 — full WIP Google export and visual scan

**Recorded:** 2026-11-29. A fresh native readback confirmed the same full Batch
1 WIP in the project root, with 272 ordered slides at revision
`qVgcaeWdTHOQnw`. The user-owned schedule object `p26` is output 29 and remains
untouched. Native slide IDs `p32`, `p67`, and `p87` are outputs 35, 97, and
130 respectively.

The Google PDF contains 272 pages, is 7,882,102 bytes, and has SHA256
`c6ce4c168b8b129318f186120fadff01a2ae8e22352480df03acc17e98701051`. All
pages were compared on 34 contact sheets against mapped pages from the exact
Fall Introduction and Fault/Error PDFs. The connected export/render helper
produced the PDF and 245 of 272 page images before its 30-second local render
wait expired. `pdftoppm` rendered the remaining 27 pages from the same local
PDF; there was no second Google export. High-resolution pairs and the final
page images are in ignored `out/.build/batch-01/round49-google-export/`.

The Round 49 review confirmed that earlier repairs on outputs 2, 30, 58, and
59 render as intended. Native readback found all 276 targeted whitespace-only
bullet paragraphs unbulleted across 132 slides. High-resolution comparison
confirmed:

- Output 35, Introduction PDF page 14, has three reversed arrows. The exact
  source arrows point right toward the portraits; reverse native shapes
  `p32_i240`, `p32_i241`, and `p32_i242` horizontally while preserving their
  bounding boxes. Keep the photos and editable title/credits.
- Output 97, Fault/Error PDF page 4, has two human figures clipped at the top
  of the thought bubble. The figures are editable text in nested object
  `p67_i302`; move only that object down inside the bubble.
- Output 130, Fault/Error PDF page 24, shows a three-frame collage while the
  exact Fall PDF shows a single image. The tracked
  [`repair_batch01_fault_error.py`](repair_batch01_fault_error.py) generates
  the matching source crop. Replace only native image `p87_i394`; keep the
  title `p87_i393` editable.
- Output 131, Fault/Error PDF page 25, matches its source at high resolution.

At the Round 49 checkpoint, the next detailed review items were build-state sequences
at outputs 64–72, 210–216, and 240–246, and title fit across outputs 166–192.
Round 51 later closed outputs 64–72. This Round 49 queue was superseded by
later review and is historical; the current queue is summarized in Round 53.
Output 29 remains the user-owned schedule and must not be changed. Keep the
same full WIP in the project root. After the next consolidated repair set,
read back affected native objects, export one new Google PDF, inspect repaired
pages and adjacent states against their exact sources, and record any
remaining exceptions. Batch 1 remains unaccepted; no fixed-slide repair
percentage has been reported.

## Round 50 — native WIP repairs and post-repair Google export

**Recorded:** 2026-11-29. The same native Batch 1 WIP was read at revision
`qVgcaeWdTHOQnw` before writing. One revision-guarded five-request Slides
batch repaired outputs 35, 97, and 130 in place and returned revision
`HN0_zciX8nlxsw`. No duplicate or test deck was created; the schedule object
`p26` at output 29 was not targeted.

The three Introduction acknowledgment arrows on output 35 (`p32_i240`,
`p32_i241`, `p32_i242`) were horizontally flipped while preserving their
bounds. The nested editable figures in `p67_i302` on output 97 moved down
457,200 EMU into the thought bubble. On output 130, image `p87_i394` was
replaced with the exact Fall page 24 crop while heading `p87_i393` remained
editable. Native readback confirmed the transforms, text, image object, and
unchanged count/order of 272 slides.

Two failed attempts made no changes: the connector's image-sidecar preflight
rejected a mismatched local-image mapping, then Google rejected `objectId` as
the target field for `replaceImage`. A fresh readback still returned the
guarded pre-write revision. The successful request used the Google Slides
REST fields `imageObjectId`, `url`, and `imageReplaceMethod: CENTER_CROP`,
with the same single local PNG path in `image_uris`. The exact request shape
is documented in Google's [Slides request schema](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request).

One fresh PDF export contains 272 pages, is 7,896,566 bytes, and has SHA256
`c1bc2219ade2e5503921308ccd168f17f3c7a2a4702baa703aa525b16207357f`. The
connector-backed helper materialized this PDF once. Its 30-second local
render wait expired; all 272 PNGs were completed from that same saved PDF,
with no second export. The ignored evidence is in
`out/.build/batch-01/round50-google-export/`.

High-resolution comparisons against exact Fall PDFs confirm the repaired
outputs 35 (Introduction page 14), 97 (Fault/Error page 4), and 130
(Fault/Error page 24). Output 131 (Fault/Error page 25) remains correct.
Neighbors 34–36, 96–98, and 129–132 were inspected; exact-page comparisons
also confirm outputs 34, 96, 98, 129, and 132 against source pages 13, 3, 5,
23, and 26. Output 36 remains state 1/9; the full nine-state family was
previously verified in the Round 18 native pilot. Updated per-slide review
notes are in the tracked [Round 39 expanded map](final-batches/batch-01-round39-expanded-map.csv).

Remaining review is focused on build sequences at outputs 64–72, 210–216,
and 240–246, plus title fit across 166–192. The complete final-page sweep,
exception log, and acceptance evidence remain open. Batch 1 is not accepted;
do not begin Batch 2 before it passes the completion gate.

## Round 51 — Introduction page 26 build sequence and arrow repair

**Recorded:** 2026-11-29. The same 272-slide Batch 1 WIP stayed in the project
root. Before the Round 51 writes, its latest checked revision was
`mhh9r_TSN1P47Q`; the user-owned schedule object `p26` at output 29 remained
untouched. The final revision after the repair set is `YbHUrFZtRmlgDw`, with
272 slides still in candidate order.

Round 51 repaired the nine-state Introduction page 26 sequence at outputs
64–72. On outputs 66–71, twelve editable test-oracle labels were set to 36 pt,
centered, and vertically middle-aligned in 79 pt boxes so each label stays on
one line. Two stray empty custom paths with off-slide bounds were removed from
each of outputs 64–71. A third custom feedback-loop path had a malformed
imported scale and crossed the “intent” bullet. The corrected source arrow was
placed as one RGBA PNG image object on each of outputs 64–71 (`r51_fb64` through
`r51_fb71`); its crop is at x=5 pt, y=440 pt, sized 85×120 pt. All surrounding
text, boxes, arrows, labels, and checks remain native editable objects. Output
72 was not changed; it retains the complete diagram crop from the exact Fall
PDF.

The first image attempt used an RGB-mode crop and produced an opaque black
patch. The fresh Google export exposed the problem. The crop was regenerated
in RGBA mode, filtered to retain only the gray feedback arrow, and replaced in
place on all eight slides. Do not assign alpha to an RGB image; Google imports
the result as opaque. The final crop also excludes the adjacent black-box edge.

Native readback verified the label styles, deletion of the malformed paths,
and each replacement image. One fresh Google export at revision
`YbHUrFZtRmlgDw` contains 272 pages, is 7,960,165 bytes, and has SHA256
`38141d264aa98137f2591955bcdca7a6c8b4c3612850c763edfec117968200bb`. The
helper rendered all 272 pages at 36 dpi; outputs 64–72 were separately
rendered at 120 dpi and reviewed in order against the exact Fall Introduction
PDF page 26. The arrow now aligns beside the black-box, labels fit, and the
nine static states progress in decoded Keynote build order. Output 72 matches
the final source diagram. The exact Fall PDF depicts the final state, so the
intermediate static states were checked against the decoded Keynote event
sequence and their cumulative visible content; there are no per-build PDFs.
Evidence is in ignored `out/.build/batch-01/round51d-google-export/`.

Outputs 64–72 are no longer in the detailed visual repair queue. Remaining
follow-up is outputs 210–216, 240–246, and title fit across 166–192, followed
by the full post-repair page sweep, exception log, and acceptance checks. The
defect count and repaired-slide percentage remain unknown. Batch 1 is
unaccepted; do not start Batch 2.

## Round 52 — Fault/Error page 65 build-mask review (historical; superseded by Round 53)

**Recorded:** 2026-11-29. Fresh Drive metadata confirmed that the existing
unaccepted WIP is still directly in the project root (ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`). Native readback confirmed
272 slides at revision `YbHUrFZtRmlgDw`, with outputs 210 and 211 still in
candidate order. No Slides write or new export was made during this review.

Outputs 210–216 are the seven decoded cumulative states for Fault/Error
source slide 90, exact Fall PDF page 65, “RIPR model.” The fresh Round 51
Google PDF was rendered at 120 dpi. Outputs 210 and 211 visibly contain
mask-generated gaps through diagram outlines and clipped fragments of the
“Infects” and “Propagates” labels. The native readback shows that each slide
has an editable title and one full-width diagram crop; the defects are inside
that source-PDF crop, not caused by Google text import. The current mask builder
uses rectangular Keynote bounds with padding, which can erase overlapping
static strokes and can leave parts of a text object visible when its decoded
bounds do not enclose the rendered text. Zero-size and rotated objects need a
mask derived from their rendered footprint; their stored rectangles can be
misleading. A fresh local LibreOffice render of the unrepaired source PPTX
slide 90 also showed severe connector and text overlaps, so the raw imported
shape stack is not a reliable replacement for the current diagram crop. Keep
the title editable and repair the crop masks. A local shape-aware preview still
showed gaps and was not uploaded; it is diagnostic only. Do not close or
accept these states until repaired and re-exported.

Outputs 212–216 look progressively more complete in the decoded seven-state
order; output 216 matches the exact Fall page 65 final diagram. The Fall PDF
contains only that final diagram, not the intermediate builds, so those states
must be checked against Keynote event order and cumulative progression. Keep
all seven map reviews pending until the repair set and fresh Google export are
visually checked. Use a targeted source/crop repair and retain the editable
native title. Do not mask an entire object bounding rectangle where it crosses
an already visible outline; inspect the crop at full size and preserve every
visible underlying stroke. The review images are temporary under ignored
`out/.build/batch-01/round52-review/`.

At the end of Round 52, the next steps were to repair outputs 210–216 and
export a new PDF. Round 53 completed that focused repair and review; see the
current record below.

## Round 53 — Fault/Error page 65 vector-layer repair (historical; superseded by Round 56b)

**Recorded:** 2026-11-29. The same unaccepted native WIP remained in the
project root. A revision-guarded Slides write replaced only the diagram image
on outputs 210–216 and returned revision `7O2Fd3sWfHQUYA`. Native readback
confirmed the 272-slide order, all seven updated image elements, and editable
RIPR title text on each target slide. The user-owned schedule object `p26` at
output 29 was not edited.

The repair is reproducible with
[`repair_batch01_fault_error_page65_states.py`](repair_batch01_fault_error_page65_states.py).
It requires the exact Fall source
`slides/f26-pdfs/02-408st-fault-error-failure.pdf` with SHA256
`8926277856f81e65f5d6793af3b6ee24b39f4f9ffa01528b84c3ceebf0ed4412`, checks
the 1024-by-768 point SVG geometry and 127 top-level `surface1` vector layers,
then filters only later layers for each state in decoded Keynote group order.
The crop begins at 160 pt from the top and covers the diagram region below the
editable title. It preserves intersecting static outlines that rectangular
object masks erased. The resulting seven diagram regions are image-backed;
the slide titles and surrounding slide content remain native/editable. The
script patches only image 655 on outputs 210–216, verifies ZIP integrity and
slide order, reads the images back from the local PPTX package, and updates the
local review map to mark the native check pending.

The live Google image replacements were read back, and a fresh Google PDF was
exported to ignored
`out/.build/batch-01/round53-page65-google-export/presentation.pdf`. It has
272 pages, is 7,959,011 bytes, and has SHA256
`82e17f3d9b483814bd691242279222263dae879b3def427eb199e0c5447d996c`. The
Slides helper materialized the full PDF using one bounded
`include_base64: true` fetch. Its 120-dpi bulk render timed out after 137 PNGs;
`pdfinfo` confirmed the saved PDF is intact. Outputs 209–217 were then rendered
directly from that same PDF at 120 dpi, without another Drive call. Visual
review confirmed outputs 210–211 have no remaining crop gaps or clipped
“Infects”/“Propagates” fragments; outputs 210–216 follow the seven decoded
cumulative states, and output 216 matches exact Fall PDF page 65. The updated
[source/build map](final-batches/batch-01-round39-expanded-map.csv) and
[build-expansion decision file](final-batches/batch-01-build-expansion.json)
record the focused review. The exact PDF contains only the final state, so
intermediate build fidelity is checked against Keynote event order and
cumulative progression.

The helper timeout is a local rendering wait, not an export failure. If it
occurs again, inspect the already saved PDF with `pdfinfo`, count rendered
pages, and render needed or remaining page ranges from that file. Do not repeat
the Drive export unless the deck changes. At the Round 53 checkpoint, remaining Batch 1 work was outputs 240–246, title
fit across outputs 166–192, the post-repair full-deck sweep, exception
logging, and acceptance evidence. Rounds 54–56b below supersede that queue. No
fixed-slide repair percentage or final defect count was established at Round
53. Keep the same WIP and do not begin Batch 2 until acceptance.

## Round 54 — Fault/Error page 69 body alignment

**Recorded:** 2026-11-29. Outputs 224–225 map to the four-state build on exact
Fall Fault/Error PDF page 69. The body content was aligned to the source's top
position at 132 pt, retaining 60 pt spacer paragraphs as editable text rather
than relying on a large text-box offset. A fresh Google PDF was exported and
the two changed pages were inspected at high resolution. This focused repair
was part of the same native WIP; the user-owned schedule at output 29 was not
touched. The Google export contained 272 pages, was 7,958,981 bytes, and had
SHA256 `4cbe1b68bf77c4f767c2724ab76d8e258e7c07e272810c15913714ffa4cd7587`.
The export is historical; Round 56b is the current visual baseline.

## Round 55 — Fault/Error page 73 vector-layer build repair

**Recorded:** 2026-11-29. Outputs 240–246 are the seven cumulative states for
`02-408st-fault-error-failure.key`, Keynote slide 101, exact Fall Fault/Error
PDF page 73. The imported source slide's rectangular crop masks removed
overlapping static strokes. The tracked
[`repair_batch01_fault_error_page73_states.py`](repair_batch01_fault_error_page73_states.py)
extracts the exact PDF page as SVG, validates its SHA256
`8926277856f81e65f5d6793af3b6ee24b39f4f9ffa01528b84c3ceebf0ed4412`, and
removes only vector layers assigned to later decoded build groups. It renders
seven source-derived diagram crops for guarded native `replaceImage` edits in
the existing WIP. The final diagram region is image-backed; slide titles and
surrounding content remain editable.

The same 272-slide WIP remained in the project root. Its fresh 272-page Google
PDF was 8,007,856 bytes, SHA256
`c89b5b47f0f73e796ad3f5c4d1b919c5c5b7eff4613a950b44d75e6d120f6a27`. The
sequence was reviewed against decoded build order; the last state matches the
exact source. Lesson: for layered vector builds, remove only known future
objects by their source layer/chunk IDs; broad rectangular masks can erase
static geometry. Native readback and the PDF are required after image writes.

## Round 56 — Fault/Error page 36 image-region repair and title fit

**Recorded:** 2026-11-29. Output 165 maps to exact Fall Fault/Error PDF page
36. The imported thought-cloud collage image was malformed: its source image
was rotated clockwise, center-cropped to a 1.714 aspect ratio, and clipped to
the ellipse. The repaired source-derived RGBA image is 1200×700 pixels and was
replaced in the existing native WIP, leaving the editable cloud, labels, and
title intact. On native image replacement, the intrinsic image size changes;
read it back after `replaceImage` before computing or reusing transforms. The
replacement image in the fresh native slide readback had intrinsic size
30,000×17,500 EMU and was positioned inside the cloud. Its transform was
checked in native readback and the 120-dpi export was compared with the exact
source.

The Google PDF after the image repair had 272 pages, was 8,082,558 bytes, and
had SHA256
`cc6bfb65069d58c2d8e293048a4a91cce918b82bd309bd5509120bef31d5f04d`. A later
visual-only title adjustment made the Modeling Computations title one line
across outputs 166–192; native readback confirmed the title text/style on
output 166, and fresh exports/contact sheets confirmed fit through output 192.
The original source title is “Modeling Computations in CS 408-Fi”, Arial 55
pt in the Google readback. Keep text editable and correct geometry before
considering image fallback.

## Round 56b — final full-page Google export and mapped review

**Recorded:** 2026-11-29. Fresh metadata confirmed the same native WIP in the
project root. The current native readback has 272 slides in candidate order at
revision `LKa7qE7SnaYQHQ`; the user-owned schedule slide remains output 29
(object `p26`). The final Google PDF is
`out/.build/batch-01/round56b-posttransform-google-export/presentation.pdf`,
272 pages, 8,082,562 bytes, SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. It was
retrieved through the connected Drive export route, using the bounded
`include_base64: true` compatibility path and the documented local receiver;
no shell downloader was used.

All 272 output pages were inspected across 34 mapped contact sheets rendered
from that exact export, with focused high-resolution review of the R54–56
repair regions. The source deck PDFs were exact Fall Introduction and
Fault/Error references. Build-state pages were checked for cumulative order
against decoded Keynote events where the source PDF contains only the final
state. No new visual defect was identified; output 29 remains the known
user-owned schedule exception and was not changed. The tracked map now carries
a `round56b_visual_review` column, and
[`batch-01-round56b-full-page-review.csv`](final-batches/batch-01-round56b-full-page-review.csv)
records every output page, source/build state, review rule, result, and
exception. The 34 sheets and export are ignored, regenerable artifacts under
`out/.build/batch-01/round56b-full-review/` and
`round56b-posttransform-google-export/`.

This sweep closes the visual follow-up queue, not the overall batch gate. Keep
Batch 1 marked WIP until the user-owned schedule exception and remaining
acceptance record are resolved. Do not begin Batch 2 before acceptance.

## Round 57 — local package, notes, and live-order reconciliation

**Recorded:** 2026-11-29. A fresh full native readback of the existing Batch 1
WIP returned 272 slides at revision `LKa7qE7SnaYQHQ`; the user-owned schedule
remains output 29, object `p26`. No Drive write or PDF export was made in this
round.

The current 272-row map puts the two source-deck dividers at outputs 1 and 85.
Native readback confirms the filename/topic text at both positions. Output 63
is an Introduction build state; its former divider status applied to the
pre-expansion 142-slide WIP.

The Round 53 local candidate in ignored build space had 272 slide parts but
only 155 slide-to-notes relationships. The tracked
[speaker_notes.py](speaker_notes.py) helper added the 117 missing notes
pages to a validation copy, preserving authored note text and explicitly
setting note runs to 9 pt. This caught and repaired a local-package gap before
any future PPTX import. The resulting ignored package is
out/.build/batch-01/current-package-validation/batch-01-expanded-candidate-9pt-notes.pptx,
SHA256 be22a64fe2daa1197b43fd98823121a808abffd94f93bab5ca4ac8a240d5f96a.
Package checks passed: 272 unique ordered slide parts match all 272 map rows,
all internal OPC relationships resolve, ZIP integrity passes, and all 272
slides have a unique linked notes page. Its 405 note-text runs are explicitly
9 pt. The Google WIP's independent native note audit remains 689 runs at 9 pt
across all 272 slides; notes are not visually inspected.

The Round 40 expanded package was used as a notes-content comparison. All 155
populated local speaker-note bodies match exactly across those packages; the
117 slides without a notes relationship in the Round 53 candidate had blank
note bodies in the comparison package. After the helper ran, all 272 slides
have linked notes pages. The local notes contain 405 body runs (284 nonblank,
121 blank), all explicitly set to 9 pt. This confirms that the helper filled
blank pages without dropping authored note text.

The validation PPTX is the Round 53 structural candidate, so it does not
contain the later visual-only native repairs from Rounds 54–56. This check
covers local packaging, notes, map order, and text/object correspondence. The
later visual changes were checked on the same live Google WIP and in the
Round 56b PDF review above. Do not upload this temporary validation copy as a
replacement for the live deck.

The current full native readback was recursively reduced to text and element
IDs, then compared with the PPTX and map using
[reconcile_batch01_wip_candidate.py](reconcile_batch01_wip_candidate.py).
A temporary identity correspondence was used only as a tie preference; the
reconciler ran without the write option. It matched 272 of 272 slides in
candidate order, reported zero changed mappings and zero gaps, and validated
complete candidate coverage. Two documented visual overrides were applied.
The temporary inputs/results remain under ignored
out/.build/batch-01/current-package-validation/; they are regenerable and not
Git handoff files.

At this Round 57 checkpoint, the Round 56b review had 271 no-new-defect
outcomes and one pending user-owned disposition at output 29; this is a review
count, not a repair count. Round 58 below records the user's confirmation and
the accepted result. The overall project continues through all 16 batches.

## Round 58 — Batch 1 accepted; Batch 2 active

**Recorded:** 2026-11-29. Before acceptance, the same native presentation was
read at revision `LKa7qE7SnaYQHQ`; it has 272 slides in the mapped candidate
order. The user confirmed output 29 / native object `p26` is fine as it stands.
It was not edited. This resolved the only remaining review disposition.

Drive metadata confirmed that the deck ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME` is a native Google Slides file
in the designated project root. The same file was renamed in place to
`CS408 Batch 1 - accepted - 272 slides (Round 57)`. Post-rename metadata and
presentation readback confirmed the title, project-root parent, slide count,
order, and unchanged revision. Since no slide content changed, the already
reviewed 272-page Google PDF remains current visual evidence.

The Batch 1 acceptance gate passes: all source/build/divider rows are mapped;
meaningful builds were expanded; the local package and notes checks pass; the
full native order reconciles; every Google PDF page was reviewed against the
best source reference; every flagged page is repaired or explicitly
dispositioned; and the notes remain 9 pt by native metadata. The complete
[acceptance record](final-batches/batch-01-acceptance.md) and current
[diagnostic](final-batches/batch-01-diagnostic.md) contain the evidence.
Batch 2 is now active. Keep progressing through all 16 batches in order; a
failed command or pending permission is a dependency to document and work
around while independent tasks continue, not a reason to abandon the project.

The latest successful usage read is `5h 88% left · weekly 61% left` at
2026-11-29 19:14 UTC, using the session-approved command prefix. Google Drive
“Allow all tools” and session-wide project LibreOffice authorization are
active; no approval is pending. For any different future command that needs
platform escalation, first update the live STATUS Doc with the exact action and
scope, as specified in the
[status-document procedure](../PLAN.md#required-live-status-document).

## Round 59 — Batch 2 Input Space page 8 portrait and text repair

**Recorded:** 2026-11-29. Batch 2 remains active and not accepted. The source
is `04-408st-input-space-partitioning.key`, page 8 of its exact Fall PDF, at
candidate output 48. The first PPTX conversion retained a large rectangular
poster image where the PDF uses a clipped portrait, and split the sentence
across two left-aligned text boxes so “on Monday” overlapped the following
phrase.

The tracked
[`repair_batch02_inputspace_page8_portrait.py`](repair_batch02_inputspace_page8_portrait.py)
now repairs both defects in the source PPTX. It extracts the masked PDF SVG
object `#image11` with its clip path as a transparent PNG and replaces only
picture shape `433`. It keeps the sentence and code in editable text shapes
`431` and `432`, moves “on Monday” into the second sentence line while
preserving its green emphasis, shifts both boxes to the measured Fall
coordinates, restores Source Sans Pro and Source Code Pro, and sets the code
indent and paragraph spacing. The source image and text stay separate objects.

The generated one-slide PPTX pilot exposed an important import boundary:
Google converted the local Source Sans Pro typeface to Arial even when the
PPTX used its full Google font-family name. A revision-guarded native Slides
style update restored Source Sans Pro 36 pt on the two prose boxes, retained
Source Code Pro at 27/30 pt for the code, and applied paragraph spacing that
the import did not preserve. Readback of native slide `p1` confirmed text
order, font families, font sizes, the code indent, and the separate image
object. The local PPTX remains the repeatable content/geometry repair; the
native update is the import-specific font/spacing repair to carry into the
full WIP.

The corrected local import is the small
[Round 3 page 8 pilot](https://docs.google.com/presentation/d/1s_B6Y57KTJDqoAamm9EdJap0gzzqEp3basdQ6x_PdR0/edit)
in `Pilots`, not a full-batch deck. Its latest native revision is
`AzvqEQt6OYJ91A`. One fresh Google PDF was exported after the native repair;
it has one page, is 313,545 bytes, and has SHA256
`29531938f3f3ddd8bde6cb9e4f82664bca79e21b89f7ae79915689a4a38840a6`. Direct
PDF text-box comparison to source page 8 shows the main lines and code aligned
within about two points; the portrait crop matches the Fall image. The local
PDF, PNGs, candidate PPTX, and isolated pilot PPTX are regenerable files under
ignored `out/.build/batch-02/`.

During the Round 2 import, a local XML insertion loop placed “Monday” after
“and write some tests.” The native outline exposed the wrong order before the
PDF export. The repair script now inserts all prefix runs at a fixed index in
source order; Round 3 native readback confirms “on Monday and write some
tests.” When inserting multiple DrawingML runs before an existing run, capture
the insertion index once and increment it rather than recomputing the target
index as the sibling list changes.

This pilot proves only the page 8 repair path. The correction is not yet
integrated into the 92-slide Batch 2 baseline, and no full Batch 2 WIP exists
in the project root. At that checkpoint, the slide 2, slide 3, and table
defects were still open; Round 60 below records the page 2 repair. Continue in
order through all 16 batches; no reason is a good reason to stop before every
batch passes acceptance.

## Round 60 — Batch 2 Input Space page 2 native-bullet repair

**Recorded:** 2026-11-29 16:07 Indianapolis time. Batch 2 remains active and
not accepted. The source is `04-408st-input-space-partitioning.key`, source
slide 2, exact Fall PDF page 2, candidate output 42. Its imported PPTX had two
whitespace-only bullet paragraphs, empty DrawingML bullet-character values,
and agenda text placed at an unnecessarily deep list level. The source wording
and mixed bold/regular text runs were present and remained editable.

The tracked
[`repair_batch02_inputspace_page2_bullets.py`](repair_batch02_inputspace_page2_bullets.py)
removes only the two empty paragraphs, restores the heading and three agenda
items as a two-level native list, gives each paragraph a visible DrawingML
bullet, and sets the measured source indents. It preserves the title, text
objects, content, emphasis, and object editability. The local LibreOffice
preview matches the Fall PDF's list spacing and hierarchy; the script is the
reproducible source-PPTX repair to apply before full-candidate assembly.

The repaired source slide and required divider were assembled into a 2-slide,
491 KB pilot package. Local ZIP validation confirmed both slides, all internal
relationships, and 9 pt note styles. The package was imported as native Google
Slides presentation
[CS408 Batch 2 Input Space page 2 bullet repair pilot](https://docs.google.com/presentation/d/1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0/edit)
in `Pilots`; Drive metadata confirms native Slides MIME type, 434,182 bytes,
and parent folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`. Native readback found two
ordered slides, divider then page 2, and slide `p2` at revision
`dxUNREHTdb0Gyg`. It confirms the 80 pt title, editable 41 pt heading and 37
pt text, all three native bullets at heading/child levels, the bold `at 6p`
and `tomorrow` runs, no blank list paragraphs, and 9 pt speaker notes.

One fresh Google PDF was exported with the documented Slides helper and the
bounded `include_base64: true` connector path. It is 2 pages, 47,534 bytes,
SHA256 `ca5e9cf25869c1554f942f96dae19026c8c55c489411b4a8d14934310cc38f2c`.
Both pilot pages were inspected. The divider uses the required pale-yellow
background and exact filename/topic typography; slide 2's title, bullet
hierarchy, wording, and spacing visually match exact Fall PDF page 2. This
repair is still only a pilot and must be integrated into the full candidate.
Other open Batch 2 work remains: classify and expand meaningful builds,
resolve nine unmatched Input Space targets, repair the slide 3 curved-arrow
diagram and table frames on source slides 11, 13, 17, and 34, complete the
source/build/divider map, and create and verify the full native WIP in the
project root.

STATUS `Updated:` timestamps must use the current local time in
`America/Indiana/Indianapolis` and explicitly label `EST` or `EDT` as
applicable. Every character in STATUS must be Arial 8 pt; bold or italic is
allowed without changing that font size. Include the final paragraph mark in
this formatting. The root README, PLAN, and Google Drive guide carry this rule; the
live Google Doc was last refreshed at `2026-11-29 16:07 EST` and follows it.

## Round 61 — Batch 2 Input Space page 3 graph repair and static candidate rebuild

**Recorded:** 2026-11-29 17:09 Indianapolis time. Batch 2 remains active and
not accepted. The source is `04-408st-input-space-partitioning.key`, source
slide 3, exact Fall PDF page 3, candidate output 43. The initial Google import
rendered its 23 curved transitions as malformed straight connectors that ran
off-slide. Its state nodes, labels, and text were still present as separate
editable objects.

The tracked
[`repair_batch02_inputspace_page3_graph.py`](repair_batch02_inputspace_page3_graph.py)
extracts the 23 arrow paths and 23 arrowheads from the exact Fall PDF page 3,
renders them to a transparent 2880-pixel-wide PNG, removes only the 23 broken
custom-arrow shapes, and inserts that overlay at their former layer inside the
editable graph group. Nodes, node labels, legend circles, agenda text, and
other text remain native. This is the smallest reliable image fallback for the
curves after the imported custom arrow geometry proved unreliable; the whole
slide is not rasterized.

The same script removes two whitespace-only paragraphs from the Game Plan
agenda and restores its two-level native bullet list. It widens the six legend
text boxes to 120 pt and clears their horizontal insets; it also clears the
insets on the “Expected Final States” label. This preserves the source 14 pt
text while providing enough line width. The first native pilot PDF revealed
that Google import still wrapped three labels and the expected-final caption.
Revision-guarded native geometry updates set the six legend boxes to 131.65 pt
and the caption to 145 pt. Readback at revision `gGykbex72iHF7A` confirmed
all seven labels retain 14 pt Source Sans Pro and fit on one line. It also
revealed that Google had imported “Last Time” and “Today” as regular; native
text-style repair restored their 41 pt bold Source Sans Pro with underline.

The small native Slides pilot is
[in `Pilots`](https://docs.google.com/presentation/d/14Y-9j4H1kWMH9viZ7MtkX6hjZm0WL-TonhmVLG9ME5Y/edit).
Its current revision is `gGykbex72iHF7A`. The fresh Google PDF is two pages,
100,642 bytes, SHA256
`22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`.
Both pages were inspected. Page 1 follows the pale-yellow divider standard;
page 2's arrows, state nodes, labels, and bold/underlined headings match the
exact Fall PDF page 3. The temporary package and renders live in ignored
`out/.build/batch-02/pilots/`.

After this round, the page 2 bullet repair, page 3 graph repair, and page 8
portrait/text repair were chained in that order into
`out/.build/batch-02/repaired/input-space-pages2-3-8-repaired.pptx`. The
tracked `build_batch_candidate.py` rebuilt a 92-slide ordered static candidate
with two dividers and verified its package; it also added 9 pt speaker notes to
all 92 slides, including 24 blank note pages. Its static output map is in the
ignored `.build` directory and is not yet the generated-state map. The repair
chain must run page 2, page 8, then page 3; starting the page 3 script directly
from the original source would overwrite the prior two repairs. The full Batch
2 WIP has not been uploaded to the project root.

Next, classify builds, resolve nine unmatched Input Space object targets,
repair the table frames on source slides 11, 13, 17, and 34 (candidate outputs
51, 53, 57, and 74), build the complete output map, and expand all meaningful
states. Then reconcile the completed candidate into the existing native WIP
in place, read back native order and objects, export a fresh Google PDF,
inspect every page against the exact Fall sources, repair that same deck, and
record the gate. The old Round 61 statement that no full WIP existed is
superseded by Round 62 below; Batch 2 remains unaccepted.

## Round 62 — upload and repair the Batch 2 WIP in place

**Recorded:** 2026-11-29, Indianapolis time. Batch 2 remains active and not
accepted. A full static 92-slide native Google Slides WIP was uploaded directly
to the CS 408 project root, above `Pilots`, as
[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit).
The `CS408 Batch 2 - ...` prefix is required. Drive metadata verifies ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, native Google Slides MIME,
project-root parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, and title
`CS408 Batch 2 - WIP - needs fixes`. Keep this one WIP and repair it in place;
small tests remain in `Pilots` only.

The 92 slides comprise the two required dividers, 38 complete Test Anatomy
slides, and 52 complete Input Space slides. Its first full Google PDF was 92
pages, 8,036,592 bytes, SHA256
`3ae2c25ae9512d16a8007c3c7730d43a6b49c9f3b4cf519d1801a1a10edc12cb`.
This static WIP still needs meaningful build expansion, generated-state map
rows, repair of the blank Input Space table frames on outputs 51, 53, 57, and
74, and full-page acceptance review. Round 64 below supersedes that initial
four-table count with a full native inventory.

The reusable tracked Round 16 Test Anatomy source repair was rebuilt from
`03-408st-Test-Anatomy.key` after regenerating the missing page 5 state-diagram
crop from the exact Fall PDF. The source repair is in
[`repair_round15_keynote_layout.py`](google-slides-pilot/repair_round15_keynote_layout.py).
It fixes the unsupported slide 1 gradient/banner, the slide 2 agenda and HW1
line, the repeated question on slides 3–5, state-diagram images on slides 4–5,
and other measured overlay/title/background defects. A rebuilt local static
candidate exists under ignored `out/.build/batch-02/`; do not treat its local
LibreOffice preview as font-sensitive Google acceptance evidence.

## Round 63 — native cover and Game Plan repair with fresh full export

**Recorded:** 2026-11-29 17:48 Indianapolis time. The WIP remains
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, in the project root. Native
readback after edits reports revision `C6Djthxksswvog`; the Drive title and
root parent were rechecked after the writes.

Output page 2 (Test Anatomy source slide 1) was repaired in the native deck by
deleting the unsupported imported green gradient and setting the title banner
fill to the source brown `#805540` at 76% opacity. Output page 3 (source slide
2) had its two whitespace-only bullet paragraphs deleted and its HW1
announcement restored to 33 pt. The neighboring Attendance line remains 37
pt. The first text-style request extended three characters too far into
“Attendance”; readback exposed that spillover, a fresh revision-guarded update
restored the complete line to 37 pt, and native readback then confirmed all
three runs and the absence of empty bullet paragraphs.

The fresh full Google export was materialized with the installed Slides
export/render helper and one bounded `include_base64: true` connector fetch;
no curl or shell/network downloader was used. The PDF has 92 pages, is
8,036,076 bytes, and has SHA256
`58b26a2441b9e95d320c66c2c303022cdf7f8254b42435a9d5fde6ae8aa39cf8`. It and
the 92 rendered PNGs are in ignored
`out/.build/batch-02/full-wip-google-round63/`. Output pages 2–3 were visually
inspected against exact Fall PDF pages 1–2; both match their source styling,
wording, and layout. This is affected-page review only, not the required full
92-page inspection or Batch 2 acceptance.

Continue with build classification and expansion, the 21 editable Input Space
table repairs, complete generated-state mapping, candidate validation,
then reconcile the finished structure into this existing WIP in place. Export
again after structural changes and review every page against the best exact
source. Batch 2 is still unaccepted; proceed to Batch 3 only after all its
gates pass.

## Round 64 — expanded native inventory and provisional source tally (corrected in Round 65)

**Recorded:** 2026-11-29 18:07 Indianapolis time. A deeper readback of the full
native Batch 2 presentation found 21 native table objects with empty cells
across 19 output slides: outputs 51–59, 68–69, 74–76, 79–81, 84, and 86.
They correspond to Input Space source slides 11–19, 28–29, 34–36, 39–41, 44,
and 46; source slides 39 and 40 each contain two tables. Native Slides table
readback confirmed all cells in those 21 objects are empty. Inspecting source
pages 11 and 12 showed both tables render empty in the WIP even though the
Fall PDF has populated cells. The previous four-table count was incomplete.

The first tally reported 15 source PPTX graphic-frame tables against 21 native
Google table objects. That source count was provisional and missed selected
slide parts whose physical PPTX indices differ from their source-page order.
Round 65 reconciles all 21 selected source frames one-to-one against the 21
native objects by source page and row/column dimensions; see the correction
below. The four-table count mentioned in earlier handoffs was also incomplete.
The contact sheets and first full Google export remain in ignored
`out/.build/batch-02/table-references/` and
`out/.build/batch-02/full-wip-google-round63/`.

## Round 65 — source-to-native table map and geometry reconciliation

**Recorded:** 2026-11-29 18:30 EST (`America/Indiana/Indianapolis`). The
selected Input Space source/build map resolves 21 selected PPTX graphic-frame
tables across 19 source pages. The converted PPTX frames and the 21 empty
native Google table objects match by source page, table count, and row/column
dimensions. The earlier report of 15 source frames was an incomplete count;
source slide-part indices 11–19, 28–29, 34, 36–37, 41–43, 49, and 51 contain
the selected source frames. There are two unselected PPTX table-bearing slide
parts outside the static source map; they are not additional selected tables.

The tracked
[`batch-02-input-space-table-map.csv`](final-batches/batch-02-input-space-table-map.csv)
has 312 rows, one per native table cell, and records source/build identity,
Google object IDs, exact cell text, Source Sans Pro style, text color/emphasis,
center alignment, and PDF-measured column/row dimensions. It was generated by
[`repair_batch02_inputspace_tables.py`](repair_batch02_inputspace_tables.py),
which emits revision-guarded Slides API request batches for the connected
tool; it does not access Drive itself. Geometry comes from straight grid
vectors in the exact Fall PDF. Local checks confirmed all 21 mapped cell
grids match their selected source PPTX row/column counts and all 312 cells are
accounted for. Source pages 11–12 visibly lost their table text in the WIP;
the same empty cells recur on the remaining mapped slides.

The full native WIP remains the same root deck, titled
`CS408 Batch 2 - WIP - needs fixes`, at ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`. At the start of Round 65 it
was revision `C6Djthxksswvog`; apply the mapped cell, typography, border,
alignment, and geometry repairs to this deck in place using a fresh revision
guard. Then read back the changed tables, make one full Google PDF after the
repair set, and inspect all 19 affected pages against their exact source PDF
pages. Meaningful build expansion, generated-state mapping, the full 92-page
review, and acceptance remain open.

## Historical Batch 2 repair checkpoint — 2026-11-29 19:42 Indianapolis time (superseded by Round 72)

The active native deck title is exactly `CS408 Batch 2 - WIP - needs fixes`.
Keep that `CS408 Batch <n> - ...` prefix in every active batch title and repair
this same full deck in the project root. The latest recorded native revision is
`7ccoMWkQBSbc_g` with 92 slides. It includes the page 52 `OR`-label geometry
write, which occurred after Round 69's PDF export. Round 69 therefore remains
the latest verified full PDF but is not current evidence for page 52.

Round 69's Google PDF has 92 pages, 6,806,325 bytes, and SHA256
`123b1e92accc42f10cd9a424e36cb4aa4fdd36ad5e8a7aa0d71cf13ce3c3ea86`; it was
exported at revision `D8n9wFBGSiVqZA`. The three photos on outputs 51, 53, and
54 match the exact Fall PDF crop and source placement. The 21 editable native
tables contain all 312 mapped cell values and native readback found no empty
cells. Output 75's reduced 24 pt “Equalateral” label fits. These targeted
repairs do not constitute full-batch visual acceptance.

The remaining known page queue is output 74 (wrapped body/table collision and
build sequence), 76 (build-state content), 79–80 (non-source text overlays),
81 (rotated callout clips in Google), and 84 (`OBJ` where the exact source has
a formula). The full source/build map is incomplete: one Test Anatomy and
nine Input Space build-object targets remain unmatched, and every meaningful
build state must be classified and expanded in source order. The next work is
to repair/read back these pages, export a new full Google PDF, finish the full
92-page source comparison, and then integrate the generated-state map into the
same WIP. The deck remains unaccepted.

For reproducible photo-region repairs, use
[`prepare_batch02_inputspace_partition_portraits.py`](prepare_batch02_inputspace_partition_portraits.py);
it extracts only the photo pixels from the exact Fall PDF and keeps the
surrounding text and tables editable. For output 52's label spacing, use the
tracked geometry script and verify with a new Google export. Keep the exact
live title in the runbook and batch records; a generic `Batch 2 - ...` title
does not satisfy the naming rule.

## Historical Rounds 71–72 — Batch 2 native visual repairs (superseded by Round 74)

**Recorded:** 2026-11-29 20:50 EST (`America/Indiana/Indianapolis`). Batch 2
remains active and unaccepted. Live Drive metadata and native Slides readback
confirm the same 92-slide WIP in the project root, titled exactly
`CS408 Batch 2 - WIP - needs fixes`, at revision `MMdHUtNxe-uXjg`:
[`CS408 Batch 2 - WIP - needs fixes`](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit).
Do not create a second full-batch deck. Every active full-batch title must use
the `CS408 Batch <n> - WIP - needs fixes` form; rename that same file in place
only after it passes its acceptance gate.

At this historical checkpoint the latest full Google PDF was Round 71 at
revision `bXmJRE-iSYnQEA`; it predates Round 72's native writes and is not the
current visual evidence for outputs 74 or 84. The current export is recorded
in the Round 74 section below.

Round 71's focused review compared output 74 with Fall PDF page 34 and output
84 with Fall PDF page 44. The title and first step on output 74 matched; its
second paragraph still wrapped and collided with the table. The editable
formula on output 84 mostly matched, but `#Partitions` wrapped its final `s`.
The reproducible request generator is
[`repair_batch02_round72_native_visual.py`](repair_batch02_round72_native_visual.py).
It widens output 74's editable body box while preserving its position and
vertical scale. On output 84 it restores source-matched paragraph indents,
widens the editable numerator, and aligns the product, lower index, and
expression to the source PDF. Native readback at revision `MMdHUtNxe-uXjg`
confirms the geometry, text, and editability. The prior `OBJ` placeholder has
been replaced by editable formula text. These are implemented repairs, not
accepted visual results until a fresh Google PDF is inspected.

The Round 71 contact-sheet scan covered outputs 1–64. Outputs 4–39 contain
overlaid build layers in the static-final-state WIP; classify and expand
meaningful cumulative states in source order rather than deleting those
layers. Outputs 65–92, including all 21 table pages, still require complete
visual review. Round 70 removed presenter-note spill objects from outputs
78–81 and addressed the rotated callout on 81; inspect these fixes in the new
export. Output 76's build content also remains to classify. Ten object targets
remain unmatched across the source/build crosswalks (one Test Anatomy and nine
Input Space). The finished generated-state map, native 9 pt note readback,
local package/order validation, full visual review, and acceptance record are
still outstanding.

At 20:39 EST, `python3 codex_usage.py read` exited while loading the Codex CLI
status screen inside the sandbox. The failure and previous successful reading
were written to STATUS before requesting platform approval. The approved read
succeeded at 20:49 with `5h 69% left · weekly 54% left`; STATUS was then
refreshed with the new reading. No approval is pending. Google Drive “Allow
all tools” and the session-wide project `libreoffice --headless` authorization
remain active.


## Round 74 — Batch 2 Google export and visual repairs (export still current; progress superseded by Round 75)

**Recorded:** 2026-11-29 21:13 Indianapolis time. The same native Batch 2 WIP
remains in the shared root, titled `CS408 Batch 2 - WIP - needs fixes`, with
92 slides at revision `l-oeZoiXRn3Mfg`:
[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit).
No duplicate full-batch deck was created.

The fresh Google PDF is 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, saved
under ignored `out/.build/batch-02/full-wip-google-round74-table-header-repair/`.
It was rendered at 120 dpi. The helper stopped waiting after 43 pages at its
30-second limit; the remaining pages were rendered in bounded local chunks
from the same PDF, avoiding another Drive export. A Round 74 contact sheet
includes all 21 table pages.

Round 74 visually confirms the Round 72 output 74 body-width repair against
Fall page 34. It also confirms the editable output 84 formula and one-line
`# Parameters` / `# Blocks` table headers on outputs 84 and 86 against Fall
pages 44 and 46. The Round 73 request generator preserves table total widths
and 28 pt text while widening the long-header columns. Those targeted repairs
are closed, with final full-deck comparison still required. The complete
source-by-source visual review remains open, including outputs 65–73, 75–83,
87–92 and detailed comparison of all table pages. The 92-slide WIP remains a
static baseline; meaningful build classification/expansion, the generated
slide map, ten unresolved build-object targets, native 9 pt notes readback,
and local package/order validation are still open. Batch 2 is not accepted. The latest `python3 codex_usage.py read` at 21:25 returned
`5h 98% left · weekly 53% left`; no approval is pending.

## Historical Round 75 — Batch 2 slide 22 build map and Round 90 candidate (superseded by Round 76)

**Recorded:** 2026-11-29 22:21 Indianapolis time. Batch 2 remains active and
unaccepted. The existing native Google WIP is unchanged at 92 slides, titled
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, last verified at revision
`l-oeZoiXRn3Mfg`. Round 74 remains the latest full Google export for that
revision: 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`. The
Round 90 expanded candidate is local only and has not yet been reconciled into
the native WIP.

### Slide 22 line-build mapping

Exact Fall PDF page 22 shows three purple horizontal partition lines across the
left equivalence-class oval. On converted static source slide 22 (PPTX part
`slide62.xml`), these are editable line shapes 806, 807, and 808. Their
converted bounds match the three zero-height Keynote `LineDrawForLine` targets
at build-chunk orders 3, 5, and 7 within 0.02 pt. The earlier bbox matches to
tiny custom shapes 781 and 705 and the `b3` label 811 were false positives and
remain cleared. The other events map to body shape 695 and block labels 809–812.
This reconciles all ten events on source slide 22 without flattening them.

The tracked [build manifest](final-batches/batch-02-build-expansion.json) now
records ten cumulative states in `build_chunk_order`: first body paragraph,
second body paragraph, then divider/label pairs, followed by the final body
paragraph. The three partitions and four labels appear in their exact source
order. In the Round 90 local map these states are output slides 213–222.

### Round 90 local validation

The source repair
[`repair_batch02_inputspace_page9_arrows.py`](repair_batch02_inputspace_page9_arrows.py)
was applied before the expansion. The existing expander generated
`out/.build/batch-02/assembled/batch-02-build-expansion-r90.pptx` and its
ignored map from the tracked manifest. The package contains 327 presentation
slide nodes and the map contains 327 ordered rows: 274 build-state rows, 51
other source-slide rows, and two dividers. All 327 notes are present and the
note run/default size properties found in the package are 9 pt. These checks
establish local package structure only; native Google import, readback, fresh
PDF export, and full visual review are still open.

The manifest now classifies all 17 Test Anatomy build-bearing slides (15
expanded to 83 states and two static single-event builds) and 32 of 39 Input
Space build-bearing slides (24 expanded to 191 states and eight static builds).
Seven Input Space slides remain unclassified: 8, 11, 15, 17, 32, 35, and 36.
Crosswalks resolve 85/85 Test Anatomy chunks and 230/238 Input Space chunks;
eight unmatched targets remain on Input Space slides 8, 11, 17, 29, 32, 36,
37, and 49. Batch 2 remains unaccepted; continue by classifying those slides,
reconciling the expanded candidate into the same WIP, and completing native and
visual verification before starting Batch 3.

## Historical Round 76 — Batch 2 Input Space slide 8 build map and Round 91 candidate (superseded by Round 77)

**Recorded:** 2026-11-29 22:43 Indianapolis time. Batch 2 remains active and
unaccepted. No write or export was made to the existing native Batch 2 WIP;
it remains the 92-slide project-root deck at last verified revision
`l-oeZoiXRn3Mfg`, with Round 74 as its latest Google PDF. The 329-slide Round
91 candidate is local only and has not been reconciled into the WIP.

### Slide 8 build mapping

Input Space source slide 8 contains three ordered meaningful states. Keynote
chunk order 1 (`dropbuild`, chunk 1771244) reveals the repaired portrait,
editable picture 433; order 2 (chunk 1778898) reveals text shape 431; order 3
(chunk 1778936) reveals text shape 432. The Round 91 cumulative output states
are 167–169. This mapping uses the repaired source picture and exact Fall PDF
page 8, with the isolated Google pilot confirming that the portrait remains a
separate object. It is recorded in the tracked build manifest, object
crosswalk, and expanded source/build map.

### Historical Round 91 local validation

The page 9 arrow source repair is also integrated in the candidate. Source
slide 22's ten states now follow outputs 215–224 after the slide 8 insertion;
its line-draw events map to editable partition lines 806–808 with bounds
matching within 0.02 pt. The package contains 329 ordered slide nodes and the
map has 329 rows: 277 build states, 50 other source-slide rows, and two
dividers. All 329 speaker notes carry 9 pt metadata. These are local package
and map checks only; native Google reconciliation, readback, a fresh PDF, and
full visual comparison remain open.

The manifest now classifies 17/17 Test Anatomy build slides (15 expansions
into 83 states and two static builds) and 33/39 Input Space build slides (25
expansions into 194 states and eight static builds). Six Input Space slides
remain unclassified: 11, 15, 17, 32, 35, and 36. Crosswalks resolve 85/85 Test
Anatomy and 231/238 Input Space chunks; seven targets remain unmatched on
slides 11, 17, 29, 32, 36, 37, and 49. Continue those classifications and
target resolutions, then reconcile into the same full WIP and complete its
native and visual acceptance checks before starting Batch 3.

## Historical Round 77 — Batch 2 Round 92 build classification, table repair, and local candidate (superseded by Round 78)

**Recorded:** 2026-11-29 23:22 EST (`America/Indiana/Indianapolis`). Batch 2
remains active and not accepted. No write or fresh export was made to its
existing 92-slide native Google WIP in this round; its last verified revision
is `l-oeZoiXRn3Mfg`, and Round 74 remains the latest full Google PDF. Re-read
the presentation metadata and revision before the next write. Keep the same
root file titled `CS408 Batch 2 - WIP - needs fixes`.

### Build classification and object crosswalks

The tracked manifest now classifies all 17 Fall Test Anatomy build-bearing
slides: 15 meaningful sequences expand into 83 cumulative states, and two
single-event builds stay static. It also classifies all 38 selected, unskipped
Input Space build-bearing slides: 29 sequences expand into 225 cumulative
states and nine are retained as complete static slides. Input Space's source
order 35 is explicitly skipped by the Keynote show tree and excluded. The 85
Test Anatomy build-object targets and all 238 selected Input Space targets
resolve in their crosswalks.

The final five previously open Input Space build slides were mapped against
Keynote event order, converted PPTX IDs, exact bounds, and Fall PDFs:

- Source slide 11 / PDF page 11 expands to local candidate outputs 180–197.
  The blue partition sketch maps to editable group 461, its progressive table
  to graphic frame 460, the first function callout to shape 486, and the data
  to shapes 473–484. Four repeated `b3` text labels were disambiguated by exact
  bounds: chunk orders 12, 14, 16, and 18 map to shapes 483, 481, 480, and 482.
- Source slide 15 / PDF page 15 maps its two red diagonal-line events to
  editable shapes 624 and 625; its cumulative outputs are 210–211.
- Source slide 17 / PDF page 17 maps the portrait drop-build to picture 643,
  its text reveal to shape 645, the five-column progressive table to graphic
  frame 641, and the Key Idea to shape 647. Its eight cumulative states are
  outputs 217–224; the background remains editable.
- Source slide 32 / PDF page 32 has a movie-start event. The Keynote bundle
  contains only PNG poster assets, and the converted PPTX has no video
  relationship or playable `.mov`/`.mp4`. Keep one complete static slide at
  output 275, mapping the poster composite to black shape 1391 and image 1392;
  do not fabricate repeated animation states.
- Source slide 36 / PDF page 35 maps the first table to graphic frame 1418 and
  the next two paragraph reveals to text shape 1412, at outputs 295–297.

The other resolved unmatched targets include source slide 29's graphic frame
1379, slide 37's shape 1426, and slide 49's shape 1571. The complete rows are
in [`batch-02-input-space-build-object-crosswalk.csv`](final-batches/batch-02-input-space-build-object-crosswalk.csv).
This establishes target coverage and source/build mapping; it does not mean
the corresponding Google output has passed visual acceptance.

### Editable table restoration and candidate validation

The tracked [`repair_batch02_inputspace_tables.py`](repair_batch02_inputspace_tables.py)
now has a `--repair-pptx INPUT_PPTX OUTPUT_PPTX` route. Applied before build
expansion, it restores 21 editable table frames and all 312 mapped cells from
the tracked table definitions, including text, styles, borders, cell geometry,
and row/column sizes. This repairs blank tables in the imported static PPTX
source before it is expanded. The existing native Google WIP's 21 tables were
separately read back with all 312 cells populated; retain that result as its own
prior native evidence.

The ignored Round 92 candidate was
`out/.build/batch-02/assembled/batch-02-build-expansion-r92.pptx`; its map is
`batch-02-build-expansion-r92-map.csv`. The map contains 356 ordered rows:
308 `source_build_state`, 46 `source_slide_candidate`, and two
`source_deck_divider`. Package review found 356 slide parts and 356 note pages;
the 9 pt note metadata, ZIP integrity, local order, 21 repaired table frames,
and 238 Input Space crosswalk rows were checked. The candidate's local
LibreOffice PDF has 356 pages and is only a diagnostic preview; Linux font
substitution makes it unsuitable as acceptance evidence.

Local contact-sheet review confirmed state ordering for the newly mapped
slides and exposed geometry work. The slide 17 overlap repair and its pilot are
recorded in Round 78 below. Slide 11 still has table wrapping/overlap concerns,
and slide 15's surrounding objects need careful source comparison. Batch 2
remains unaccepted.

## Historical Round 78 — Batch 2 Input Space slide 17 portrait and editable-layout pilot (superseded by Round 94)

**Recorded:** 2026-11-30 00:15 EST (`America/Indiana/Indianapolis`). Batch 2
is active and not accepted. Round 93 repaired Input Space source slide 17 and
tested its eight ordered states in a nine-slide Google pilot (one divider plus
eight slide states). The existing 92-slide root WIP was not modified; Round 74
is still its latest full Google PDF.

### Exact portrait repair and object preservation

Keynote-to-PPTX conversion had replaced the source's clipped headshot with a
full seminar-poster image. In Google Slides that poster obscured the editable
table. The tracked
[`repair_batch02_inputspace_page17_portrait.py`](repair_batch02_inputspace_page17_portrait.py)
extracts the exact object from Fall PDF page 17's SVG (`#image5`) with its
ancestor clip-path composition, renders that object to a transparent PNG, and
replaces only source picture shape 643 in local static candidate position 57.
Its bounds are anchored to the PDF object, not guessed from the slide preview.
The table, body, code, and Key Idea remain editable. The repaired local static
PPTX and expanded Round 93 candidate/map are ignored artifacts under
`out/.build/batch-02/`.

The nine-slide pilot is
[in `Pilots`](https://docs.google.com/presentation/d/1nTY9AnBM6Qr4YX5A9WP0C8MKyvjg0ok9mjXbGg3Q-bw/edit),
Drive ID `1nTY9AnBM6Qr4YX5A9WP0C8MKyvjg0ok9mjXbGg3Q-bw`, revision
`KZOpjUYR6RKcWg`. Native readback confirms ordered slide IDs `p1`–`p9`, 9 pt
speaker notes, and separate title/body/table/portrait/code/Key Idea objects on
the final slide (`p9_i638`, `p9_i639`, `p9_i641`, `p9_i643`, `p9_i645`,
`p9_i647`).

### Google-native typography and geometry repair

The pilot exposed import differences after the source image repair. Native
style updates restored Source Sans Pro on the 59 pt title, 36 pt body, 27 pt
Key Idea, and the table while preserving mixed bold and underline runs. The
editable table is 4×5; readback confirmed its 20 cells and source emphasis.
One family-only update had reset table bold, so the repaired request applies
the weighted font family together with the original per-cell weight, then
reads the cell styles back. Keep this as the Google repair route when PPTX
import substitutes Arial.

The body shape was widened from 900 pt to 920 pt at its original x/y position.
That keeps “domain” on the intended line, puts “In other words” and the last
bullet near their source vertical positions, and clears the code callout. Do
not move the whole body box upward: an earlier trial exposed too much of the
first line above the Key Idea. The wider body box fixed the wrap without that
collateral shift.

The fresh pilot PDF exported after the image, table, body, and text-font repair
set is 9 pages, 139,178 bytes, SHA256
`f7ebfd49790396209dbb53a3199d48e43082e588be626cfdec3c4261bc210be6`, saved at
`out/.build/batch-02/pilots/slide17-google-review-r93-widened-body/presentation.pdf`.
Its final slide was visually compared with exact Fall PDF page 17; the portrait
no longer covers the table, text is legible, and code no longer collides with
the body. A later native title-font update set the title to Source Sans Pro
59 pt; readback confirms it, but the exact latest title revision has not yet
been visually exported. Re-export and inspect that pilot before treating the
pilot repair set as visually complete.

### Historical Batch 2 state at Round 78

Current Drive metadata/readback confirms the full WIP remains titled
`CS408 Batch 2 - WIP - needs fixes` in the project root with 92 ordered slides.
Its last fully logged revision is `l-oeZoiXRn3Mfg`; re-read the current
revision immediately before any write. Do not upload a second full-batch deck.
The Round 93 356-slide candidate and nine-slide pilot are local/Pilots work;
neither replaces the root WIP, and there has been no new full Google PDF.

Next, export the final pilot title update and inspect it; integrate the portrait
repair into the local candidate; repair and inspect Input Space slides 11 and
15; then review all 356 candidate slides and maps. Re-read WIP metadata and
revision, reconcile into that same native deck, read back slide order/objects
and 9 pt notes, export a fresh full Google PDF, and inspect every page before
accepting Batch 2. A successful pilot is not batch acceptance.

## Round 94 — Batch 2 slide 17 source-matched layout repair pilot

**Recorded:** 2026-11-30 00:37 EST (`America/Indiana/Indianapolis`). Batch 2
remains active and unaccepted. This round completed the slide 17 follow-up
that was open in Round 93; it did not write to the full Batch 2 WIP or export a
new full-deck PDF. Round 74 remains the latest full WIP Google export.

### Local source repair and package validation

The tracked
[`repair_batch02_inputspace_page17_portrait.py`](repair_batch02_inputspace_page17_portrait.py)
now restores the exact portrait clipping from Fall Input Space PDF page 17's
SVG `#image5`, replacing only source picture shape 643. It also widens editable
body shape 639 to 920 pt while preserving its original x/y position and height.
The repaired static PPTX is
`out/.build/batch-02/repaired/input-space-page17-portrait-r94-static.pptx`;
the expanded candidate is
`out/.build/batch-02/assembled/batch-02-build-expansion-r94.pptx` with a 356-row
map. These large generated files remain under ignored `out/.build/`.

The expanded candidate has 356 ordered slides: 308 source-build-state rows,
46 other source-slide rows, and two dividers. Local package checks found 356
slide parts and 356 note pages, valid ZIP integrity, map/order agreement, and
9 pt note metadata on every slide. Slide 17 remains eight ordered states at
outputs 217–224. The repair retains editable title, body, Key Idea, code, and
4×5 table; only the source portrait is image-backed.

### Google pilot, native readback, and visual check

The nine-slide pilot (one divider plus eight states) is
[in `Pilots`](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit),
ID `1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc`. Native readback returned
nine ordered slides at revision `1pLsxVTH4MD9DQ`; the p9 notes are 9 pt and its
native objects remain title `p9_i638`, body `p9_i639`, table `p9_i641`, portrait
`p9_i643`, code `p9_i645`, and Key Idea `p9_i647`. Source Sans Pro was restored
on the title (59 pt), body (36 pt), Key Idea (36 pt), and table, preserving
mixed bold/underline runs and cell emphasis. The body width is 920 pt.

Source PDF metrics showed the Key Idea should wrap to three lines like the
36 pt body. A prior 27 pt native style wrapped it to two lines; changing only
the font size to 36 pt preserved Source Sans Pro and its bold/underline runs,
and restored the source-matched three-line wrap. The fresh connected Google
PDF after that final style update is
`out/.build/batch-02/pilots/slide17-google-review-r94-source-size-final/presentation.pdf`:
nine pages, 139,266 bytes, SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`. Its final
page was visually compared with exact Fall PDF page 17. The nine-page contact
sheet was also inspected across all eight ordered states: the table grows by
column and the Key Idea appears in the final state, matching its mapped reveal.
The pale-blue callout remains visible before the text reveal because it is a
separate static background shape. The final state matches the source's
three-line Key Idea wrap. The full 356-slide candidate and WIP review remain
open.

### Historical Batch 2 checkpoint — 92-slide WIP (superseded by Round 155)

At this earlier checkpoint, the existing native WIP had 92 slides at revision
`l-oeZoiXRn3Mfg`, and Round 74 was the latest full Google PDF for that revision.
The then-current local candidate and pilot repairs had not yet been reconciled
into the WIP. Those counts, revision, and next steps are historical; use the
then-current Round 164 checkpoint recorded earlier in this runbook and the active queue in
`out/PLAN.md` for present status.

## Round 97 — Batch 2 Input Space slides 11 and 15 source-geometry pilot

Round 97 repaired the Input Space slide 11 and 15 example layouts in the local
expanded candidate while preserving the source table grid. The tracked
`repair_batch02_inputspace_partition_layout.py` widens the existing editable
example text boxes only; it verifies the table column geometry is unchanged.
The source has 19 tables across the 18 slide-11 builds and the two slide-15
crossed-line states, with 216 populated cells. Import substitutes Arial for
the table text, so the pilot restored Source Sans Pro 28 pt in native Google
Slides with a revision-guarded style update after import.

The local Round 97 candidate and map contain 356 ordered outputs and 9 pt notes.
The Google pilot is `1VwIo3TRKqwXGJ46qrP2UruT5W50DdAyiRSAZXUUofq8` in `Pilots`,
with 21 slides at revision `yzoS-V6LRu6U3w`: the editable divider, 18 slide-11
states, and two slide-15 states. Native readback verified 19 editable tables,
all 216 populated cells at Source Sans Pro 28 pt, and 9 pt note text on all 21
slides. Its Google PDF is 21 pages, 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`; all
pages were inspected against the mapped source, with full-resolution checks of
pages 19 and 21. The table header fits on one line, the example labels stay
horizontal, and the two red line builds appear in order.

Round 96's widened-table-grid pilot was superseded: the correct repair keeps
the original grid and widens the text boxes inside the existing cells. The
Round 97 pilot and local candidate are not full-batch acceptance evidence. The
92-slide project-root WIP and Round 74 PDF are unchanged. Continue reviewing
all 356 local candidate pages against exact Fall PDFs, then reconcile into the
same WIP, verify the full native deck and 9 pt notes, and inspect a fresh
Google-exported PDF before acceptance.

## Round 98 — Test Anatomy source slide 4 prompt-overlap repair

The 356-page Round 97 diagnostic render exposed an overlapping question prompt
on Test Anatomy source slide 4. An isolated 11-slide Google pilot (source-deck
divider plus the ten build states) confirmed the defect survives native PPTX
import: “When to stop testing? How much testing is necessary?” sat over the
“What is a program?” title on all ten states. The exact Fall PDF page 4 has no
such question, and the question is not among the ten mapped build targets.

The tracked `repair_batch02_test_anatomy_slide4_prompt.py` removes only PPTX
shape 247 from candidate outputs 9–18. It verifies the exact stale text and the
presence of the editable source title before patching each slide. It preserves
the editable code, legend, diagram objects, and all cumulative build objects.
The repaired 11-slide pilot is in `Pilots`, ID
`1OIcgXuq0IKx99wPr2gCh8XfllhitnEtzd2Fx2-RxhiM`, at revision `CqLAyVoOdrkyoQ`.
Native readback confirms the stale question is absent and the source title stays
on all ten states; all notes read back at 9 pt. Its Google PDF has 11 pages,
157,649 bytes, SHA256
`320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`. The full
contact sheet confirms the clean title and ordered diagram buildup to the green
expected-final-state region.

The repair is pilot-verified, not full-batch-verified. Reapply it after every
candidate rebuild and verify outputs 9–18 again in the reconciled 356-slide
Google WIP. The full candidate and its source-map review remain open.


## Round 101 — Test Anatomy source slide 10 background and stacking repair

Round 99 showed that the slide-10 illustration imported at full contrast and an unmapped prompt overlapped the title. R100's 15% faded image still covered the title because the source picture was stacked above it. The tracked `repair_batch02_test_anatomy_slide10_background.py` now removes only the unmapped prompt shape 408, fades the illustration to 15% against white, and moves the editable picture behind the text in DrawingML order for outputs 31–36. The source code and dictionary definition remain editable.

R101 pilot `1DTivP0dB1-JzC8G4fRPsMMBUMrO9-T4MnfKGp7CHE2s` is verified in `Pilots`, with seven slides at revision `BngvMDvS6v8zfA`: divider plus six ordered build states. Native readback confirms the title and editable text objects; all note runs on every slide are 9 pt. Its seven-page Google PDF is 194,869 bytes, SHA256 `f993803d78422a0ecaa0b54d0a2fe07bfaa0acc05911674a9c9d1c5952a1d5bf`. The full contact sheet and full-resolution pages 2 and 7 were inspected against exact Fall PDF page 9. The title, faded illustration, code, and dictionary definition now match the source composition. This is pilot evidence only; full WIP reconciliation remains open.


## Round 102 — Test Anatomy source slide 11 background and stacking repair

The next image-heavy page, source slide 11 / Fall PDF page 10, had the same import defects as slide 10: an unmapped question prompt and a full-contrast anatomy image stacked above the title. The tracked `repair_batch02_test_anatomy_slide11_background.py` removes only prompt shape 414, fades image shape 415 to 15% against white, and puts the image behind editable text on outputs 37–41.

R102 Google pilot `1L3zTwfAVVDvMsQxkUxBJCsFqnOpFaHHJSzWubbOVsQQ` contains the divider and five ordered build states, revision `YxUAPdm7s9Bg6A`. Native readback confirms the prompt is absent and every speaker-note run is 9 pt. Its six-page PDF is 132,669 bytes, SHA256 `f9611b7598d14f286fd66f36ef9ee22213985beed070ed37b3293c90a1413392`. The full contact sheet was inspected; it shows the title above the faded image and the five bullet builds in order, matching exact Fall PDF page 10. The repair is pilot-verified; full WIP reconciliation remains open.


## Round 103 — Test Anatomy global overlay repair

A systematic review found the same copied question prompt on many Test Anatomy slides even though text extraction from all 37 pages of the exact Fall PDF contains no instance of it. The 356-slide candidate contained 59 such objects. The tracked `repair_batch02_test_anatomy_global_overlay.py` removes the exact prompt across the deck, restores the canonical anatomy image to 15% opacity against white, and places its 30 editable picture instances behind foreground text. It retains all other text, pictures, builds, and slide order.

R103 candidate output map: `final-batches/batch-02-round103-overlay-review.csv`. The 356-slide R103 package passes ZIP CRC and slide-count checks, contains no remaining prompt, and produces a 356-page local diagnostic PDF (35,669,145 bytes, SHA256 `0a5c59c6ab5ccc45b81c5e2aa4866371c47076ff15a18ceffc648f4f832b9b4b`).

A seven-slide pilot in `Pilots`, ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, at revision `g8ZEv-MWfeslXg`, sampled the divider and six affected candidate pages. Native readback confirms seven ordered slides, no stale prompt, editable foreground text, and six picture objects. All seven Google PDF pages were inspected; PDF 521,902 bytes, SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. The background is now pale and behind text. Fall PDF page 31 itself places the digital-infrastructure image over part of its bullet text; that source-side overlap remains in the pilot. R103 is pilot evidence only and is not yet in the 92-slide project-root WIP. Full 356-page visual review and same-WIP reconciliation remain open.


## Round 104 — Input Space cover title and gradient repair

Exact-source contact-sheet review found output 109 / Input Space source slide 1
with its title behind the photo and opaque gradient, a missing brown title
panel, and a three-line title wrap caused by Bebas Neue substitution. The
tracked `repair_batch02_inputspace_cover.py` restores the editable title box
fill (`#805540`, 76% opacity), moves that shape above the photo and gradient
but below the lower panel, preserves the source Bebas Neue 97 pt title, and
sets the editable gradient stops to 50% alpha. It adds a small exact-PDF crop
for the text-free photo region missing at the left between the title and lower
callout panels. The crop is an editable picture object; title and callout
objects remain editable.

The R104 356-slide package passes ZIP CRC and slide-count checks. Its local
diagnostic PDF is 35,669,884 bytes, SHA256
`7a1c0eac0f187898c7910176b2e042bb65f54de67247489daf66072d1e430a2b`. Output
109 was visually compared with the exact Fall PDF: the title panel and two-line
photo coverage is restored in the text-free crop. LibreOffice substitutes for
Bebas Neue, so the local title-font preview is not decisive. The one-slide
Google pilot is in `Pilots`, ID
`1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`; native readback confirms the
editable 97 pt Bebas Neue title and the added photo picture. Its fresh Google
PDF is one page, 462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`, and was
visually inspected against exact Fall PDF page 1. The
local output map is `final-batches/batch-02-round104-cover-review.csv`. The
repair is not integrated into the full root WIP.


## Round 105 — Input Space slide 3 final-state pilot and font repair

Expanded outputs 111–161 are 51 ordered cumulative states of Input Space
source slide 3 / Fall PDF page 3. The local contact sheet confirms the agenda
text reveals before the diagram and the final state contains the full graph.
The 23 malformed source arrows remain handled by the prior arrow-only image
overlay; nodes, legend, and agenda text remain editable.

A one-slide final-state pilot, ID
`19jO_l-W33pi1MeOmxzllkNZNXfTHF6Qc__5WtALJgos`, at revision
`cflJSEUQkG66fg`, initially showed three wrapped labels: Intermediate States,
Unreachable States, and Expected Final States. Native readback showed Google
had mapped the source's Source Sans Pro 14 pt labels to Arial. A revision-
guarded `updateTextStyle` restored Source Sans Pro on the seven editable text
shapes (`p1_i168`, `p1_i240`, `p1_i241`, `p1_i242`, `p1_i245`, `p1_i248`, and
`p1_i250`). Readback confirms 14 pt Source Sans Pro, and the fresh one-page
Google PDF has 91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`. All
seven labels are single-line and the final graph was visually compared with
the exact Fall page 3.

After the expanded candidate is reconciled into the existing native WIP, apply
the same seven font-family updates on each of the 51 states (outputs 111–161),
then read back representative text objects and inspect every state in the full
Google PDF. This Google import-specific repair keeps text editable and does
not change source geometry or font size. The review map is
`final-batches/batch-02-round105-slide03-review.csv`.

## Round 106 — Input Space slide 4 blank-bullet cleanup pilot

Candidate output 162 is Input Space source slide 4 / exact Fall PDF page 4. Four whitespace-only paragraphs produced visible empty bullets. The tracked local repair `repair_batch02_inputspace_slide04_empty_bullets.py` removes only those paragraphs, preserving the six meaningful editable paragraphs and their styles. It asserts the expected text, 356-slide order, 1,702 package parts, and ZIP integrity.

The fixed one-slide native pilot is `1OY36zDEZyXSsCzUuyzudZ0Qzi48oBYUdY7kVDOUOMkY`, revision `mUCWbBi1dqDDOg`. Native readback confirms six body paragraphs and no blank ones. The bounded connected export/render helper produced a one-page Google PDF (38,206 bytes, SHA256 `d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`), visually inspected against exact Fall PDF page 4. Text and bullets remain editable. This pilot is in `Pilots`; no full-WIP write occurred. The durable map is `final-batches/batch-02-round106-slide04-review.csv`. Carry the repair into the rebuilt candidate and verify output 162 in the full Google export.


## Round 108 — Input Space slide 7 cumulative-text repair pilot

The exact Fall PDF page 7 places the initial sentence, its continuation, and
three following paragraphs inside one speech bubble. Initial candidate output
166 retained two editable text boxes at overlapping positions; the two-slide
Round 107 Google import visibly overprinted the continuation. The tracked
`repair_batch02_inputspace_slide07_build_text.py` merges the continuation's
first paragraph into the existing editable sentence shape and appends the
remaining styled paragraphs. Candidate output 165 stays as the first build;
output 166 becomes the complete animation-free state in one text object.

The fixed two-slide Google pilot is ID
`1sqYUa-YzZ-9JffAPds556x3KFXPy55UdsNn4YcZvrSk`, revision `5PyEzdWK6PDDmA`.
Native readback confirms editable 36 pt Source Sans Pro narrative and 29 pt
Source Code Pro code. Google had substituted Arial for Source Sans Pro, so a
native text-family update on the narrative ranges of both states restores the
source line breaks. The fresh Google PDF has two pages, is 240,106 bytes, and
has SHA256 `7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`.
Both pages visually match the exact Fall PDF page 7. Pilot metadata confirms
this file is in `Pilots`; the full 92-slide WIP was not modified. The review
map is `final-batches/batch-02-round108-slide07-review.csv`.

## Round 109 — Input Space slide 8 three-state build repair pilot

Candidate outputs 167–169 are the three cumulative states of Input Space
source slide 8 / exact Fall PDF page 8. The initial imports used a full
poster rectangle instead of the source-clipped portrait on each state. The
final state also placed two editable text boxes on top of each other. The
tracked `repair_batch02_inputspace_slide08_builds.py` uses the Fall PDF's
exact clipped image, replaces only picture 433 on each state, and merges the
continuation into the existing text box on the final state. All narrative
text and code remain editable.

The R109 candidate retained 356 ordered slides and passed ZIP CRC, relationship,
and slide-count checks. The three-slide test was pruned from outputs 167–169
and imported as native Google Slides pilot ID
`1TqAuCK7NSe0BF6egGV_St6n_yG83u27xGP89iMX312A` in the exact `Pilots` folder.
The initial Google import substituted Arial for Source Sans Pro and output 168
overflowed the bubble. A revision-guarded native `updateTextStyle` on ranges
0–32 and 0–83 restored Source Sans Pro 36 pt on output 168 and final-state
narrative on output 169; Source Code Pro remains editable for the method and
signature. Native readback at revision `u-SafoZta-8adg` confirms the editable
text and image objects, 36 pt Source Sans Pro narrative, 27/30 pt Source Code
Pro code, and 9 pt notes on all three states.

The fresh Google PDF has three pages, is 459,132 bytes, and has SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`. All
three pages were visually inspected against exact Fall PDF page 8; portrait
scale/placement, staged text, the highlighted “Monday,” and code line-up match
the reference. The pilot metadata confirms `Pilots` as the parent. This repair
is not integrated into the 92-slide root WIP or the full candidate. Carry the
local source repair and native font updates into the 356-slide candidate and
existing WIP, then verify the three output states in the full-deck export.
See `final-batches/batch-02-round109-slide08-builds-review.csv`.

## Round 112 — Input Space slide 9 nine-state arrow repair

Input Space source slide 9 is represented by nine ordered cumulative states at
candidate outputs 170–178. The prior Google import reversed the visible arrow
directions. The tracked
`repair_batch02_inputspace_slide09_build_arrows.py` restores editable custom
paths 438 and 443 at their source bounds on the states where they appear and
reverses each path so the arrowhead points from its callout to the Step 2 words
“Choose” and “block.” The Google importer maps DrawingML `tailEnd` to the path
endpoint; set the callout-side point first and the word-side point last. Keep
the paths editable rather than replacing the arrows with a screenshot.

The R112 candidate preserves all 356 slides, 1,705 PPTX parts, relationships,
order, and ZIP CRC. The nine-slide native Google pilot is
`1_dMJAMLIlLdruTcywlEJRLdN7FsMsmVnT6tJgjVZX6c`; metadata confirms it is in
`Pilots`, and native readback at revision `g43vHpzaBTi7Lg` confirms nine
ordered slides, editable line objects on outputs 174–178, and 9 pt notes on
every slide. The fresh Google PDF has nine pages, 65,218 bytes, and SHA256
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. Each
page was inspected against exact Fall PDF page 9. The repair is pilot-verified
only; carry it into the full candidate/WIP and repeat full-deck review. See
`final-batches/batch-02-round112-slide09-review.csv`.

## Round 113 — Input Space slide 10 Key Idea wrap repair

Candidate output 179 is the one static state of Input Space source slide 10 / exact Fall PDF page 10. The rotated Key Idea banner intentionally overlaps the paragraph and arrows in the source; preserve the original geometry and keep its text, callout shapes, and arrow lines editable.

The initial native import substituted Arial for Source Sans Pro. The Key Idea shape (`p1_i455` in the pilot) read back at Arial 36 pt with `TEXT_AUTOFIT` / `fontScale=0.75`, and its lines differed from the source. A revision-guarded native font-family update changed it to Source Sans Pro and normalized Google autofit to `NONE`, yielding 27 pt; that still did not match the source wrap. Setting every run in this text shape to Source Sans Pro 32 pt restored the exact three-line Fall wrap. The family update cleared the four bold runs, so the repair reapplies bold to “Key Idea,” “partition,” “hypothesis,” and “interface,” preserving the source underline and blue/green colors. Explicitly leave the paragraph-mark newline unbolded.

The tracked `repair_batch02_inputspace_slide10_keyidea.py` emits these native `updateTextStyle` requests. It requires the live Key Idea object ID because IDs vary by presentation; read back the WIP first and use its current revision as `requiredRevisionId`. The one-slide pilot is native Slides ID `1B6cghAl8N6D6yDqCrwws13PouqwLSNDPpzBn9e2QP8E` in `Pilots`. Final native readback at revision `tblO3qf17SUS-A` confirms the 32 pt Source Sans Pro runs, original bold/underline/color runs, editable elements, and 9 pt notes. The fresh one-page Google PDF is 61,506 bytes, SHA256 `310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`; its full page matches exact Fall PDF page 10. This is pilot evidence. Round 175 applied it to output 179 in the full WIP and rechecked the result in the fresh full PDF. See `final-batches/batch-02-round113-slide10-review.csv`.

## Round 114 — Input Space slide 12 five-state table and group repair

The five build states at outputs 198–202 reveal Test Set 1, OR separator 1, Test Set 2, OR separator 2, and Test Set 3 in that order. The exact Fall PDF page 12 shows all examples in a single horizontal row beneath the editable table and hand-drawn partition sketch. The candidate's initial Google import wrapped the 28 pt bold `Characteristic` header and rendered the grouped examples too large for their imported child text-box geometry.

The local Round 112 candidate was pruned to five ordered slides from the 356-slide package. ZIP CRC and five notes parts were checked; source note XML remains 9 pt. The five-slide pilot is native Google Slides ID `1ZHxeM2gfeD9OsIKIjsloIuADVia0NEqnZcT3rkxfHdQ`, located in `Pilots`. A revision-guarded native repair widened table column 0 from 196.23 pt to 226.23 pt, taking 10 pt from each of the three numeric columns. It preserves overall table width and the 28 pt cell text. It sets the editable grouped Test Set text to 22 pt, widens both OR label boxes, and widens the Test Set 3 representative-value box. Every repair uses native objects; no region was rasterized. The [tracked request generator](repair_batch02_inputspace_slide12_build_groups.py) takes the five live slide object IDs and emits the native updates.

Native readback confirms five ordered slides, the table and group objects, revision `7CBm925syqBvQQ`, and changed column widths. The final Google PDF is 124,787 bytes, SHA256 `2b44d13e918d988bfd02bbbf09adf3821ed8ded782d77ec166d51bf2f7748e98`. All five pages were inspected against exact Fall PDF page 12; reveal order is correct, the table header stays on one line, all OR labels are horizontal, and `[3;5;15]` stays on one line. This is a small pilot only. The existing 92-slide root WIP was not modified; integrate the repair when reconciling the complete candidate, then verify every page in a fresh full Google export. The review row is [batch-02-round114-slide12-review.csv](final-batches/batch-02-round114-slide12-review.csv).


## Round 115 — Input Space slide 13 six-state table and example repair

The six states at outputs 203–208 reveal the five table columns in source order,
then the final `∈b4` callout. The exact Fall PDF page 13 is the comparison
reference. The local candidate was pruned to six ordered slides; ZIP integrity
and six notes parts were checked, with source note XML retaining 9 pt. The
six-slide pilot is native Google Slides ID
`1sNT3OoSAwlw7wlUl_17FwWGsBKQ3JzxMRefa4KsUms0` in `Pilots`.

Google import wrapped the table headings and split the final `null` example. A
revision-guarded native repair widened table column 0 by 30 pt, taking 7.5 pt
from each of the four remaining columns, reduced editable example text from 30
pt to 22 pt, and widened the final `null` text box. The tracked [repair
generator](repair_batch02_inputspace_slide13_build_table_examples.py) uses
object IDs read from the live pilot and the required current revision.

Native readback confirms six ordered slides, progressive table columns followed
by the callout, editable table/text objects, and 9 pt notes. The latest pilot
revision is `ZqaE411jT0sTUA`. Its fresh six-page Google PDF is 153,561 bytes,
SHA256
`c95bca9924876e26a184dec10d09aebbe40540e2b1cc1ae74f2d2461cc295a4a`. All six
pages were visually checked against exact Fall PDF page 13; `null` remains on a
single line. This is pilot evidence only. The existing 92-slide root WIP is
unchanged; integrate outputs 203–208 when reconciling the full 356-slide
candidate and review the complete deck. See the [R115 review map](final-batches/batch-02-round115-slide13-review.csv).


## Round 116 — Input Space slide 14 table and examples repair

Output 209 is the one static state of Input Space source slide 14 / exact Fall
PDF page 14. The one-slide pilot was pruned from the 356-slide R112 candidate;
ZIP integrity passed and its speaker-note XML is 9 pt. The native Google pilot
is ID `1-l4dJY16r_N6mHK8BwDD5ftYNly30AT0Bvjlcr5UZQ8` in `Pilots`.

The first import wrapped the editable table heading and example text. A
revision-guarded native repair widened table column 0 by 30 pt, taking 7.5 pt
from each remaining column; reduced the six example/value shapes and six
membership labels from 30 pt to 22 pt; and widened the `null` text box. The
tracked [repair generator](repair_batch02_inputspace_slide14_table_examples.py)
uses the live slide element IDs and emits native Slides API requests.

Native readback at revision `esFztg0Tx9PFMw` confirms one ordered slide, 21
editable page elements, a three-row/five-column table, the editable picture and
partition diagram, and 9 pt speaker notes. The fresh Google PDF is one page,
120,896 bytes, SHA256
`4cd6dd5ae3b96fc318d85f0f4302aa43a348095e1ae07227956a8f5dd53e750a`. The full
page was visually checked against exact Fall PDF page 14. This is pilot evidence
only; the 92-slide root WIP remains unchanged. Integrate the repair into the
full candidate/WIP and verify the full deck. See the [R116 review map](final-batches/batch-02-round116-slide14-review.csv).


## Round 117 — Input Space slide 15 recheck of prior pilot evidence

Outputs 210–211 are the two cumulative static states from source slide 15. The
source Keynote has two separate editable red line shapes: the first state adds
the first diagonal over the table, and the second completes the X. Since the
exact Fall PDF page 15 shows only the completed mark, compare both states to
decoded Keynote order as well as the final source appearance.

The existing 21-slide R97 native pilot is ID
`1VwIo3TRKqwXGJ46qrP2UruT5W50DdAyiRSAZXUUofq8` in `Pilots`. Fresh metadata
confirms that parent and native Slides MIME type; native readback confirms 21
slides at revision `yzoS-V6LRu6U3w`. Its already exported 21-page Google PDF is
234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. Pages
20–21 were rendered from that recorded PDF and compared with the exact Fall
page; the first diagonal appears before the second completes the X. No new pilot
was uploaded. The previous Google PDF and object evidence remain pilot-only;
integrate outputs 210–211 into the root WIP and inspect them in the fresh full
export. See the [R117 review map](final-batches/batch-02-round117-slide15-review.csv).


## Round 118 — Input Space slide 16 five-state panel and callout repair

Outputs 212–216 are five cumulative states of Input Space source slide 16.
The decoded Keynote sequence reveals four paragraphs, then a Key Idea callout.
The original editable callout has a separate pale-blue background shape 636
and text shape 637. The build manifest initially hid only the text, leaving an
empty panel over the first four states. The durable manifest now hides both
objects in states 1–4 and leaves both visible in state 5.

The updated 356-slide candidate was generated from the static candidate and
tracked manifest, then pruned to outputs 212–216 for a five-slide native
Google pilot in `Pilots`, ID
`1e2VlZeTSbTSEnBRSA_-8D1VPBQBysj27CXiAgFADtd0`. Package integrity, five-slide
order, and five 9 pt note parts were verified. A revision-guarded native edit
removed the panel from pilot slides 1–4. Google import had substituted Arial
for the source Source Sans Pro on the final Key Idea text, so the editable
shape was set to Source Sans Pro 36 pt, preserving the source's bold, blue,
and green runs. The source PDF page 16 and the final Google export have the
same three callout line endings. Native readback confirms the panel and text
appear together only on the final state and that the text remains editable.

The final five-page Google PDF is 283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. Every
page was visually compared with exact Fall PDF page 16. This is pilot evidence;
the root WIP remains 92 slides and was not modified. After reconciling the full
candidate into that same native WIP, repeat the final callout font repair using
the live object ID and inspect outputs 212–216 in the fresh full-deck PDF.
Continue source review at output 225 / slide 18 after reusing the complete
Round 94 review of slide 17 at outputs 217–224. See the [R118 review map](final-batches/batch-02-round118-slide16-review.csv).

## Round 119 / 120 — Input Space slide 18 portrait, table, and native layout

Output 225 is the static Input Space source slide 18. Exact Fall PDF page 18
showed the intended portrait at the lower-left, a fully populated 4×5 table,
and a slanted blue banner. The converted PPTX instead had 20 blank cells and
an unrelated mirrored recruitment flyer. The tracked local
[`repair_batch02_inputspace_slide18.py`](repair_batch02_inputspace_slide18.py)
populates the cells with the exact source strings, including the duplicated
`b2` header, restores source row/column dimensions, and replaces only the
portrait region with a crop from the exact PDF. The full R119 candidate has 356
ordered slides and all 356 speaker-note parts have explicit 9 pt runs.

The one-slide Google pilot is
[`CS408 Batch 2 R120 - Input Space slide 18 - Pilot`](https://docs.google.com/presentation/d/1RIJlRLfK4Jd_vFNV-IRcAoULDr7OEx96mqrqe3HIm0E/edit),
ID `1RIJlRLfK4Jd_vFNV-IRcAoULDr7OEx96mqrqe3HIm0E`, in the project `Pilots`
folder. Its full current revision is `mRgGuznJ29rAxg`. Native Google import
substituted Arial for the source fonts, so the pilot uses direct native text
style repair: Source Sans Pro for title/body/table/banner, Source Code Pro for
the code, centered/middle-aligned table cells, bold first-row/first-column
labels, and 24 pt for the long `descending` value so it remains on one line.
The banner was rotated by 8.4 degrees after reading its actual shape base size
and transform. For imported text boxes with a 3,000,000 EMU base `size`, rotate
the existing scale factors (multiply them by cosine/sine) rather than using
cosine/sine as the entire scale, which shrinks the text box and causes wrapping.

The portrait initially remained invisible even though `createImage` returned
success and readback reported the correct crop and position. Deleting that
image and recreating it as the last request in the native update made it render
above imported overlays. The final native readback shows it as an editable
picture and confirms all 20 exact table values, editable banner/code shapes,
and the 9 pt `How could we repair it?` speaker note. The final one-page Google
PDF is 51,653 bytes, SHA256
`33517f5e5dde253c7bc5a881fe7af752f8105433b0d987374e427b90f97268d`; it was
visually compared with exact Fall page 18. The review row is in
[`batch-02-round120-slide18-review.csv`](final-batches/batch-02-round120-slide18-review.csv),
and [`repair_batch02_inputspace_slide18_native.py`](repair_batch02_inputspace_slide18_native.py)
generates the native request set, including the local image sidecar.

This is pilot evidence only; the 92-slide project-root WIP has not been
modified, and the complete R119 candidate has not been reconciled. Continue at
output 226 / Input Space slide 19. Reapply the local and native repairs when
the reviewed 356-slide candidate is integrated into the existing full WIP.

## Round 121 — Input Space slide 19 table and bullet repair

Outputs 226–231 are six cumulative paragraph states for Input Space source
slide 19. Exact Fall PDF page 19 shows the table as static across those states;
the PPTX conversion retained its editable 3×4 graphic frame but removed every
cell string. The tracked
[`repair_batch02_inputspace_slide19.py`](repair_batch02_inputspace_slide19.py)
fills the existing cells in the package instead of replacing the table with an
image. It preserves the original table geometry and borders, centers text
vertically, applies Source Sans Pro 16 pt, bolds the row labels, and colors the
editable b₁/b₂/b₃ headers purple.

The same repair replaces empty `a:buChar` values with the editable Unicode
bullet `•` in Arial on the six copies of text shape 659. Preserve the original
bullet indent levels and leave the formula paragraph's existing single-space
`a:buChar` unchanged; that paragraph is not a bulleted list item. This removed
the tofu boxes in local LibreOffice preview without typing visible bullet
characters into the narrative text.

The six-slide native Google pilot, ID
`1bAQ0-Zmo6lmKSwvhSPvuKIM23u2LF1m-R2Y6Zj5kQFo`, confirms Google keeps all 12
table values as editable cells and renders the six paragraph builds in order.
Google import retained Source Code Pro on the code and formula runs but mapped
the Source Sans Pro title and narrative to Arial. Set only those narrative
ranges to Source Sans Pro; do not apply one family to the entire mixed-style
shape, or the code will lose Source Code Pro. Native readback confirms 59 pt
title, 36 pt narrative, 28 pt code, 9 pt notes, and exact table text. The final
six-page Google PDF is 83,674 bytes, SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`; all six
pages were reviewed against Fall PDF page 19. The review map is
[`batch-02-round121-slide19-review.csv`](final-batches/batch-02-round121-slide19-review.csv).

This evidence remains pilot-only. The full 356-slide candidate has not yet
been reconciled into the existing 92-slide root WIP. Reapply the tracked local
repair during candidate assembly, preserve output order 226–231, and verify
the six states again in the same root deck's fresh PDF after full integration.

## Round 122 — Input Space slide 20: font, emphasis, and label fit

Output 232 is the static Input Space source slide 20. The exact Fall PDF page
20 is the reference. Its editable narrative and diagram were imported into a
one-slide native pilot. Native readback revealed two distinct import issues:
the text update had removed bold from the purple `predicate` and underlined
`One solution` runs, and four 28 pt tree labels wrapped because their imported
text boxes were too narrow. Repair emphasis with narrowly scoped fixed-range
`updateTextStyle` requests (`[27,36)` and `[201,213)`, `bold=true`) so adjacent
colors, underline, and Source Code Pro formula spans remain untouched. Repair
label fit by widening the four editable text boxes and preserving each box
center, rather than shrinking the source font or rasterizing the diagram.
Source Sans Pro 59/36/28 pt and Source Code Pro 36 pt read back as intended.

The final native pilot is
[`CS408 Batch 2 R122 - Input Space slide 20 - Pilot`](https://docs.google.com/presentation/d/1VrZxgGYl-kedFafXCGl7x_M6ucANcFx9FXqB0OB8JUA/edit),
revision `J1IyCP7Mxgcy5Q`. Its fresh one-page Google PDF is 68,743 bytes,
SHA256 `057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`;
visual comparison against exact Fall PDF page 20 confirms the emphasis,
narrative wraps, and one-line labels. Speaker-note readback remains 9 pt.
Details are in the [R122 review map](final-batches/batch-02-round122-slide20-review.csv)
and [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md).

This remains pilot evidence. The 92-slide root WIP was not edited. Carry the
native style and geometry changes into output 232 in the same full WIP during
reconciliation, then verify that output in a fresh full Google PDF. Continue
source review at output 233 / Input Space slide 21.

## Round 126 — Input Space slide 21 cumulative builds and bullet scale

Outputs 233–239 are the seven cumulative states of Input Space source slide
21. The converted DrawingML had empty bullet glyphs and 45% bullet scaling.
Explicit editable Arial `•` glyphs at 45% imported visibly too small; the R125
80% pilot was still smaller than exact Fall PDF page 21. The R126 local repair
uses 100% scaling, which matches the source dot size in the final native PDF.
Keep the bullets as editable text-list formatting; do not type bullet marks
into narrative text or rasterize the slide.

After PPTX import, restore Source Sans Pro 59 pt on the title and 33.12 pt on
body text, then restore the source bold runs on each state. A family-only
Google `updateTextStyle` can flatten bold, so issue bold updates afterward.
The body shape has seven paragraph text ranges: `[0,85)`, `[86,147)`,
`[148,172)`, `[173,192)`, `[193,212)`, `[213,314)`, and `[315,384)`. Exclude
newline indexes from font-family text ranges. Paragraph-indent updates must
include each paragraph's newline; use the explicit paragraph boundaries so
the cumulative state 7 text does not accidentally remain in Arial or wrap
early. Bold ranges are `[3,23)`, `[35,44)`, `[46,55)`, `[57,67)` on every
state, plus `[295,314)` on states 6 and 7. Native readback confirms 33.12 pt
Arial bullets, Source Sans Pro title/body, all bold runs, and 9 pt notes.

The seven-page final Google PDF is 39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`; all
pages were inspected against exact Fall PDF page 21. State 7 now matches the
source line break after “they are”. Pilot ID `1v5a149AcaEhp3E8CPFyUz7p9Zphx66RjedYYMyfxem0`
is in `Pilots`; the full WIP remains unchanged. See the
[R126 output review map](final-batches/batch-02-round126-slide21-review.csv)
and the tracked [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv).
Carry these repairs into the same root WIP after source review. Continue at
output 250 / source slide 23.

## Round 127 — Input Space slide 22 line-wrap repair

Outputs 240–249 are ten cumulative states from exact Fall PDF page 22. The
native Google pilot keeps the text and partition diagram editable. Source Sans
Pro restored the original family, but Google's renderer wrapped the second
paragraph one line earlier than the exact source, moving the final bullet
into the diagram. Reducing the affected narrative paragraphs from 36 to 34 pt
restores clean spacing above the diagram. This is a small renderer-specific
size exception; keep the source title and first paragraph at their original
sizes. The source white `one` run also became invisible on white in Google;
set that short run to visible black text. The final 10-page PDF is 142,335
bytes, SHA256
`38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`; the
pilot revision is `f73lLy8CHYPOMw`, with 9 pt notes. All pages were inspected
against Fall PDF page 22. See the [R127 review map](final-batches/batch-02-round127-slide22-review.csv). Apply the same narrow
text ranges to outputs 241–249 in the live full WIP, then verify in a fresh
full-deck export. Continue at output 251 / slide 24.

## Round 128 — Input Space slide 23: bullet and label fit

Output 250 is the static Input Space slide 23, compared with exact Fall PDF
page 23. Source Sans Pro 59 pt on the title and 36 pt on the first paragraph
restore the source metrics. Paragraphs 2–3 need 34 pt to keep their two-line
wrap above the diagram. Google also enlarged their nested bullet glyphs when
text sizes changed. The pilot fixes this by styling each whole paragraph at
16.2 pt first (45% of the 36 pt source), then restoring each separate narrative
run to 34 pt without updating a complete paragraph; native readback confirms
all three bullet glyphs remain 16.2 pt. Widen the four editable `b1`–`b4`
boxes to 72 pt while preserving their centers; restore Source Sans Pro 28 pt,
bold, and subscript on the digits. The diagram remains native shapes and
connectors; all 17 page elements are editable and no image fallback is used.

Pilot ID `1EUm4ogumcmqiADmiAEg1dSZoJfkiNLLdGUHlj9krvzM` has revision
`pS1DIjzyyyeChg`; notes read back at 9 pt. The one-page Google PDF is 41,504
bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`. It was
inspected against exact Fall page 23. See the [R128 review map](final-batches/batch-02-round128-slide23-review.csv). Apply the same repair to
output 250 in the live full WIP after rechecking its revision, then verify it
in a fresh full-deck export.

## Round 129 — Input Space slide 24: pop and question-text states

Outputs 251–252 are the two cumulative states for source slide 24 / exact Fall
PDF page 24. The first state contains the popped callout shape; the second adds
its question text. The native Google pilot keeps 20/21 page elements editable
and uses no image fallback. Imported Arial metrics caused the final body bullet
to approach the diagram; restoring Source Sans Pro and setting paragraphs 2–3
to 34 pt keeps it clear while the first paragraph remains 36 pt. When a whole
paragraph's font must change while preserving a smaller bullet, first style
the complete paragraph at 16.2 pt, then restore narrative text with partial
ranges that do not cover the newline or whole paragraph. This retains the
45%-scale bullet glyph.

Pilot ID `1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA` has final revision
`43cN0nvRGPnUAA`. The final two-page Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; both
states were inspected against exact Fall page 24. See the [R129 review map](final-batches/batch-02-round129-slide24-review.csv). The source speaker-note
part remains 9 pt. Pilot evidence only; integrate the repairs into outputs
251–252 in the same live root WIP after verifying its revision and check them
in a fresh full-deck export.

## Round 130 — Input Space slide 25: label fit and rotated callout

Output 253 is the static state of source slide 25 / exact Fall PDF page 25.
After importing to Google, restore Source Sans Pro title/body metrics. Keep
paragraph 1 at 36 pt and paragraphs 2–3 at 34 pt. For 16.2 pt bullets, set
each full paragraph to 16.2 pt, then restore each individual text run in a
separate partial update. Restore bold and foreground-color ranges after font
updates; one paragraph-wide narrative update flattened that emphasis and
enlarged the bullets. Widen `b1`–`b4` labels to 72 pt about their original
centers and restore the 28 pt bold Source Sans Pro subscript digits.

The imported question text box was horizontal although its editable callout
shape slopes upward to the right. A -13 degree `updatePageElementTransform`
with `scaleX`, `scaleY`, `shearX`, and `shearY` rotated the text box to match
the source while preserving its bounds. Google Slides does not preserve the
source outline effect on editable “Black Box / SUT” text; dark-gray editable
text is the documented approximation. Keep this object editable rather than
using an image fallback. Native readback confirms 19 editable page elements,
zero images, 16.2 pt bullets, 72 pt labels, and final revision
`dAzwimti2_3Z7Q`. The one-page Google PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`,
visually inspected against exact Fall page 25. See the [R130 review map](final-batches/batch-02-round130-slide25-review.csv). Pilot evidence only;
integrate the repair into the same root WIP after checking its live revision.
Continue at output 254 / slide 26.

## Round 131 — Input Space slide 26: editable body fit

Output 254 is the static state of Input Space source slide 26 / exact Fall PDF
page 26. In the local Google export, the source's angled callout covers part
of two body lines; preserve that source composition. The third bullet
overlapped the diagram because the imported editable body box was too narrow
relative to the Google page dimensions. Widen only its horizontal scale to
4.023 (about 13.2 in), keeping its original left/top position and height. The
final bullet then sits above the diagram with source-like wrapping. Google
renders the standard bullet markers correctly even when a local LibreOffice
preview substitutes them with missing-glyph boxes; use the Google PDF for
this check.

The imported white outlined `one` is invisible on the white background.
Google Slides does not retain this text-outline effect, so use dark-gray
editable text and document the small appearance difference. Keep the rest of
the text and the full diagram as native objects. Pilot readback confirms 17
editable page elements, zero images, and the corrected body transform. The
local PPTX note part is 9 pt; `get_presentation` did not expose note content,
so record local note metadata without claiming native note readback.

The one-slide native pilot is
[`CS408 Batch 2 R131 - Input Space slide 26 output 254 - Pilot`](https://docs.google.com/presentation/d/1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to/edit),
final revision `HfUgJBFxEz2gJw`. The fresh Google PDF is 55,587 bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`; it was
visually inspected against the exact source. See the [R131 review map](final-batches/batch-02-round131-slide26-review.csv). Pilot evidence only;
reapply the native geometry and color repairs to output 254 in the same root
WIP after reading its live revision, then inspect the full-deck export.

## Round 133 — Input Space slide 28: ordered table build

Outputs 256–259 are the four cumulative states of source slide 28 / exact Fall
PDF page 28. The build reveals three body paragraphs in order and adds the
table only in state 4. The first local expansion lacked table cell text. The
tracked [`repair_batch02_inputspace_slide28_table.py`](repair_batch02_inputspace_slide28_table.py)
reuses the source-mapped cell content and geometry to populate table 1375 on
expanded output 259. It checks the table values, 356-slide order, and ZIP CRC.
Keep the table absent from the first three slides and do not flatten it to an
image.

Importing the repaired local PPTX produced a four-slide native pilot with the
complete 3×4 table on slide 4. Restore Source Sans Pro on title, body, and table
text, but immediately read back mixed emphasis: even a `fontFamily`-only update
cleared bold from selected text runs and the table's header/first column. Use
explicit source ranges for bold and table-cell bold, then read back the runs
before rendering. Retain the source underline on “Interface-based
partitioning”. The note part on the final local candidate is 9 pt.

The initial table/font pilot is ID
`1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM`; native readback at revision
`J8RRYzkGi3f7-A` confirms four slides, the text reveal order, the populated
editable 3×4 table on the last state, and zero image elements. The bold-range
repair is pending because Google Slides returned
`WriteRequestsPerMinutePerProject` 429 twice. A read confirmed the same
revision, so neither write was applied. The final Google PDF and source visual
review remain pending. See the [R133 review map](final-batches/batch-02-round133-slide28-review.csv). Resume with one
consolidated, revision-guarded emphasis write after quota recovery, then export
and inspect all four pilot pages against the source build order.

## Round 132 — Input Space slide 27: repeatable body-width repair

Output 255 is the static state of Input Space source slide 27 / exact Fall PDF
page 27. It shares slide 26's imported body geometry and line-wrap issue. Use
the source-matched horizontal scaleX of 4.023 (about 13.2 in), leaving the
left/top position and height unchanged. This keeps the final bullet above the
diagram while retaining the 36/39 pt source text runs and editable content.
The angled callout overlays the first two bullet lines in both the source and
Google export. The white outlined `one` again imports invisibly, so set that
editable run to dark gray. The local note part is 9 pt. The compact `get_presentation` read used in this
historical round omitted note content, so the round did not verify native note
runs. A follow-up `get_slide` read exposes `slideProperties.notesPage`.

Pilot ID `1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo` at revision
`mWrVeq4gyHlILA` has one slide, 17 editable elements, and no image elements.
Its one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; it was
inspected against exact Fall PDF page 27. See the [R132 review map](final-batches/batch-02-round132-slide27-review.csv). Pilot evidence only;
apply this repair to output 255 in the same root WIP after checking its live
revision. Continue at output 256 / slide 28.

## Round 146 — native build-state copying and bullet repair

Input Space source slide 33 / exact Fall PDF page 33 expands into nine
cumulative paragraph states at candidate outputs 276–284. When the current
Google WIP already contains the complete editable source slide, duplicate that
native slide for each added state. Give every copied slide and copied page
element a unique object ID. Duplicate the full final state in reverse state
order so repeated copies inserted immediately after the source slide land in
forward reading order. Trim later paragraphs from each copy with
revision-guarded `deleteText` ranges; keep one final newline and remove bullets
only from the resulting empty terminal paragraph. Then restore the Source Sans
Pro title/body font and explicit mixed bold/color ranges. This preserves the
source pictures, lines, editability, and speaker notes without importing a
second full-batch deck.

Trimming a bulleted shape can remove the bullet from the last retained
paragraph because the text deletion crosses its paragraph boundary. Inspect
the native `paragraphMarker` ranges after each build group. If a retained final
paragraph has lost its bullet, use `createParagraphBullets` only on that
paragraph, restore its source indent, and set its bullet glyph style through
an `updateTextStyle` range that fully covers the paragraph. That also changes
the text run, so restore the body text on smaller partial ranges that do not
cover the full paragraph (for this slide, 16.2 pt bullets and 36 pt text).
Read back both bullet and text styles, then visually inspect a fresh Google
PDF. A bullet can appear too large even when the paragraph text and indent
look correct in native metadata.

Round 146 integrated outputs 276–284 at WIP positions 85–93. Native readback
confirms 112 slides, original order through page 94, Source Sans Pro 67 pt
title / 36 pt body, retained emphasis and colors, 16.2 pt bullets, and 9 pt
speaker-note runs. The fresh 112-page PDF is 6,771,462 bytes, SHA256
`919f9b056e06c9d8cdecf7fcfac1c1891a959c6bc45f9dc9a501a560eab16872`; pages
85–94 were inspected against exact Fall PDF pages 33–34. The complete review
is recorded in [R146](final-batches/batch-02-round146-slide33-review.csv).
Continue at candidate output 285 / source slide 34. Batch 2 remains unaccepted;
244 of the 356 mapped output rows are not yet in the WIP, and full-page review
remains open. The source slide 32 poster at WIP page 84 was resized and checked
against exact Fall PDF page 32 in [Round 150](#round-150--triangle-example-poster-resize-at-wip-page-84).


## Round 164: Input Space PDF page 47, Keynote slide 52, outputs 321-327

Round 164 expanded the seven ordered `By Paragraph` build chunks from
`04-408st-input-space-partitioning.key`, source slide `2159135`, node `2159136`,
into cumulative static states. Outputs 321–326 are copies `r164o321`–`r164o326`;
output 327 is original slide `p87`. They occupy WIP positions 130–136. The
[tracked generator](repair_batch02_round164_slide47_builds.py) records the
source repair, copy/state creation, ordering, and visual-fix request phases.
The [Round 164 review map](final-batches/batch-02-round164-slide47-review.csv)
maps each output to its source chunk, native ID, position, and comparison.

The seven slides keep an editable title, Source Sans Pro body, blue underline,
citation, and source shapes. Each cumulative state has one through seven
separate 9 pt editable ellipse markers; imported paragraph bullets were
removed. The repair restored 36 pt Source Sans Pro body text, source bold
spans, paragraph indents, 104.1667% line spacing, text-box geometry, and source
paragraph rhythm. No image fallback was used. Native readback at revision
`qd5Qqwousd8Xow` confirms 141 ordered slides, outputs 321–327 at positions
130–136, expected marker counts, editable objects, and 9 pt note runs.

The fresh Round 164 Google PDF has 141 pages, 6,834,371 bytes, SHA256
`5515b44a63d7ee0581f8129e5469c3cc3f2fc2cc6f1f9008c8fc919978800a39`. Pages
130–136 were rendered at 150 dpi and inspected against exact Fall PDF page 47
(source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
decoded Keynote build order. All seven focused pages pass. Text wraps match;
source and Google x starts differ by less than 0.0001 pt, and Google y tops are
within 0.71 pt of source. No focused exception remains for these outputs.

A first `deleteText` request used end index 348 for text whose valid length is
347 and was rejected without changing the slides. The generator now ends at
347 and preserves the terminal newline. A visible gap before “Weights” came
from “Constraints” wrapping to its second line; the final repair sets the next
paragraph's `spaceAbove` to zero, matching source rhythm. Treat the final native
readback and Google PDF as the evidence; earlier request and spacing variants
are superseded.

This focused review does not accept Batch 2. Output 298 / WIP page 107 still
needs the complete exact-revision source PDF reference for four editable
examples absent from Fall page 36. Full-deck review, deckwide native 9 pt note
audit, map/order validation, and acceptance remain open. Continue at output
328 / Fall page 48 / Keynote slide 53, a seven-state cumulative build.

## Round 163 — Input Space PDF page 46 table-width assessment and final review

Output 320 maps to `04-408st-input-space-partitioning.key`, Fall PDF page 46,
Keynote slide 51, chunk `2090505`, and native WIP page 129 / slide `p86`. Pixel
comparison found the editable 5×4 table's second and third internal dividers
14 px right of source, while its first divider and outer bounds matched. A
trial changed column 2 from 120 pt to 113.28 pt and transferred that width to
column 4, aligning both dividers but wrapping the 28 pt bold “# Blocks” header.
Google rejected the follow-up table-cell padding fields as unsupported. The
tracked [R163 generator](repair_batch02_round163_slide46_table_columns.py)
restores the original widths so all headers remain on one line; no cell text
or values changed. The small divider offset is documented as the remaining
visual variance.

Native readback at revision `PwmkKBJUu8Z7gw` confirms the original editable
table widths `[2551800, 1524000, 2141200, 5300825]` EMU, its 5×4 structure and
28 pt header, the R162 bullet marker and 21 pt body indents, and 9 pt notes.
The fresh Round 163 PDF has 135 pages, 6,821,755 bytes, SHA256
`945637436580e219eeb3645dbe7778a2e75b270ac4eb9bbe1f4da619023de9d8`. Page 129
was rendered at 150 dpi and compared with exact Fall PDF page 46 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Title,
body start and wraps, bullet size/position, citation, table outer bounds, row
geometry, values, and colors pass focused review with the internal-divider
offset recorded. See the [R163 review map](final-batches/batch-02-round163-slide46-review.csv).

## Round 162 — Input Space PDF page 46 bullet and text-inset repair

Round 161 restored Source Sans Pro and corrected text wrapping, but the later
full-size comparison found the imported bullet too small (14 px rather than
the source's 18 px) and the text start 32 px too far right. The tracked [R162
generator](repair_batch02_round162_slide46_bullet.py) removes the paragraph
bullet, sets both `indentStart` and `indentFirstLine` to 21 pt, and creates a
black 9 pt editable ellipse `b2r162_p86_pwc` at the measured source center
(177, 487.5 px at 150 dpi). The 36 pt body text stays editable. Native readback
at revision `xSRgslflJWGlXQ` confirms the marker, no native paragraph bullet,
the unchanged 5×4 table, and 9 pt notes.

The 135-page Round 162 PDF is 6,821,755 bytes, SHA256
`9a90c1f49ae18c89aae5262c4319682d1a1c3d09abe02066f20d47d9759d9c6f`. Its page
129 render was compared at 150 dpi with exact Fall PDF page 46. The title and
body wrapping, body text start, bullet center/diameter, and citation fit match.
R163 later recorded the table-width variance and final disposition. See the
[R162 review map](final-batches/batch-02-round162-slide46-review.csv).

## Round 161 — Input Space PDF page 46 font-family repair (superseded review)

Output 320 maps to `04-408st-input-space-partitioning.key`, Fall PDF page 46,
Keynote slide 51, source slide/node `2090404`/`2090405`, build chunk `2090505`,
and native WIP page 129 / slide `p86`. The title, body, citation, underline,
and 5×4 data table are native editable objects. Google substituted Arial for
Source Sans Pro in three text boxes and pushed the body and citation wraps away
from the exact source. The tracked [repair generator](repair_batch02_round161_slide46_native.py)
changes only the weighted font family on title `p86_i1558`, body `p86_i1559`,
and citation `p86_i1561`; it preserves their source sizes, color, geometry,
paragraph layout, the native table, and speaker-note content.

Native readback at revision `GDKEFNGuy3VzUg` confirms 135 slides, Source Sans
Pro at 67 pt / 36 pt / 22.6 pt for title / body / citation, the unchanged
Source Sans Pro 28 pt 5×4 editable table, and 9 pt speaker notes. The fresh
Round 161 Google PDF has 135 pages, 6,821,660 bytes, SHA256
`b7f0c321cf39b7f3667dd2a9ae4979b892751f9dcba399aa143135aff97542df`. Page 129
was rendered at 150 dpi and visually compared with exact Fall PDF page 46
(source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
font repair fixed the title/body wraps and citation fit. A subsequent pixel
check found the native bullet was too small and the body text began 32 px too
far right; the original focused-pass disposition in the [Round 161 review
map](final-batches/batch-02-round161-slide46-review.csv) is superseded by the
R162/R163 checks above.

The repair confirms a useful font-repair route: when geometry, size, emphasis,
and editable text already match, change only the native text-box font family
that Google substituted, read it back, and judge line breaks in the fresh
Google PDF. Leave editable tables untouched when their source family and
layout already match. Do not shrink fonts or rasterize a page to compensate
for an import-only family substitution. After a font repair, compare bullet
marker size and the body text start separately; matching line wraps alone does
not establish paragraph alignment or bullet fidelity.

## Round 160 — Input Space PDF page 45 bullet-marker repair and focused review

Round 160 repaired outputs 314–319 / `04-408st-input-space-partitioning.key`,
source slide `1571731`, node `1571734`, Fall PDF page 45, Keynote slide 50, and
ordered chunks `1680633`, `1680634`, `2071158`, `2096288`, `2156321`, and
`2157615`. The six cumulative static states remain at WIP pages 123–128 and
native IDs `r159o314`–`r159o318` plus `p85`.

The first native font-size-only bullet adjustment was visually wrong: the
markers were too small and about 23 px too far right. The final tracked [repair
generator](repair_batch02_round160_slide45_bullets.py) removes native paragraph
bullets, places a separate 9 pt black editable ellipse at each source-measured
center, and sets both `indentStart` and `indentFirstLine` on each affected text
range. Body text stays editable at 36 pt; the title, connector, citation,
source emphasis/color, cumulative text, and 9 pt notes remain intact. Native
readback at revision `hUNjtDrWULG2jA` confirms 135 slides, positions 123–128 in order,
zero paragraph bullets, 1–6 marker ellipses, and the expected editable text and
source objects on each state.

The fresh Round 160 Google PDF has 135 pages, 6,821,586 bytes, SHA256
`9104a8eb5a8529d6679811f5a92a8aebc953bed42ab2889da1326e77a2912fd6`. Pages 123–128 were rendered at 150 dpi and inspected against exact
Fall PDF page 45 (source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and
decoded Keynote build order. The focused review passes; see the [Round 160
review map](final-batches/batch-02-round160-slide45-review.csv). The connected
helper saved the complete PDF, but 150 dpi rasterizing all 135 pages exceeded
its command window. Retrying full export/render at 50 dpi completed; changed
pages 123–128 were then rendered at 150 dpi from the saved PDF for exact
comparison. The full-deck page review remains open, so this focused pass does
not accept Batch 2.

Output 298 / WIP page 107 still needs its complete exact-revision PDF source
reference. Continue in source order at output 321 / Fall PDF page 47 / Keynote
slide 52 while preserving the same WIP and all source/topic boundaries.

## Round 159 — Input Space PDF page 45, outputs 314–319 native build expansion and focused review

Outputs 314–319 map to `04-408st-input-space-partitioning.key`, source slide
`1571731`, node `1571734`, Fall PDF page 45, Keynote slide 50, and ordered
chunk IDs `1680633`, `1680634`, `2071158`, `2096288`, `2156321`, and `2157615`.
The six static outputs form cumulative By Paragraph states. The existing source
slide `p85` is the complete sixth state; five editable copies
`r159o314`–`r159o318` were added before it at native WIP positions 123–127.
The WIP grew by five slides, from 130 to 135, and the original complete state
now occupies position 128.

The tracked [repair generator](repair_batch02_round159_slide45_native.py)
emits duplicate, content, geometry, cleanup, and reorder requests. It restores
Source Sans Pro title/body/footnote styles, source emphasis and color, removes
the source whitespace-only spacer from the cumulative states, aligns text
coordinates and list indents, and deletes empty terminal bullet paragraphs.
The body transform was shifted right 12 pt and paragraph indents were corrected
to 9.38 pt and 57.37 pt after source/PDF geometry comparison. The native
readback at revision `fWR7n4w-YljHAg` confirms 135 slides, correct cumulative
text on pages 123–128, editable title/body/connector/citation objects, and 9 pt
speaker-note runs.

The move-order trial reinforced that `updateSlidesPosition.insertionIndex` is
interpreted against the pre-move order. A first insertion index of 127 placed
the original before the final clone; a fresh readback showed the order, and
index 128 placed `p85` after the five copies. Re-read native order after every
structural move rather than inferring the resulting order from the request.

The fresh Round 159 Google PDF has 135 pages, 6,819,599 bytes, SHA256
`e68077c86fffcbb14c90b3b72ba8b729c5290be7820f1170127efd796ad9fc47`. Pages
123–128 were rendered at 150 dpi and compared with exact Fall PDF page 45
(source SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`) and the
decoded Keynote event order. The content, cumulative progression, text wraps,
and editable geometry match. At this Round 159 checkpoint, Google-imported bullet glyphs rendered about
33 px wide where the exact source markers were about 19 px at 150 dpi. This
defect was repaired with measured editable ellipses, exported, and visually
checked in Round 160; the [Round 159 review map](final-batches/batch-02-round159-slide45-review.csv)
preserves the original finding. No image fallback was used.

The 356-row map has 135 current WIP slides by count and 221 planned output rows
remain. Full-deck map/order validation, page-by-page review, the deckwide native
note audit, output 298's exact-revision reference request, and Batch 2
acceptance remain open.

## Round 158 — Input Space PDF page 44, output 313 native repair and focused Google PDF review

Output 313 is the single complete All at Once state from
`04-408st-input-space-partitioning.key`, source slide `2049524`, node `2049525`,
chunk `2150732`. It maps to WIP page 122 / native slide `p84`, body `p84_i1550`,
and exact Fall PDF page 44. The pre-repair Google page and exact source page
were rendered at 150 dpi; the source page was also rendered at 120 dpi for
bullet measurement.

The comparison found a collapsed visible gap in “include contain”, 45%-size
source bullets imported at 36 pt, and an Arial substitution in a body paragraph.
The title and table typography already matched; text, table, formulas, and
surrounding shapes remained editable. Threshold measurement at 120 dpi placed
the source bullet centers at `(141.0, 389.39)` and `(141.0, 631.39)` px, or
EMU centers `(1078230, 2970962)` and `(1078230, 4815002)` at 7,620 EMU/px. Each
bullet is about 15×16 px, so each editable replacement ellipse is 114,300 EMU
(0.125 in / 9 pt).

The tracked [`repair_batch02_round158_slide44_native.py`](repair_batch02_round158_slide44_native.py)
emits requests to replace the collapsed double space with a nonbreaking space,
remove native paragraph bullets, align body indents, restore Source Sans Pro 36
pt, reapply the opening label/acronym and two emphasized “all” bold ranges, and
create two black editable ellipses. The guarded spacing/bullet/font write
advanced the same WIP to revision `VpwIyysZcUJACg`; three range-based requests
restored the source bold ranges. Final native readback at revision
`M3McMGk6Amn7jw` confirms 11 editable page elements, the nonbreaking gap, both
ellipse bullets, Source Sans Pro 36 pt body, restored bold/color, and five 9 pt
notes.

The fresh Round 158 Google PDF has 130 pages, 6,808,488 bytes, SHA256
`657d6c163905128be9b9672cc1f56b3b6f64b38ff68d53a0db711ac61ae18114`. Page
122 was rendered at 150 dpi and compared with exact Fall page 44 (source PDF
SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`).
The title, text, bullets, formula, table, and surrounding composition match;
this focused review passes. The connected export helper wrote the full PDF and
all 130 ordered page images, then returned before reporting the full raster
command's exit result. The review page was rendered directly from the saved
PDF as well. See the [Round 158 review CSV](final-batches/batch-02-round158-slide44-review.csv)
and ignored evidence under
`out/.build/batch-02/round158-output313-final-review/`. Full-deck page review,
the deckwide note audit, and Batch 2 acceptance remain open. Continue with
outputs 314–319 / Input Space PDF page 45 / Keynote slide 50 / WIP pages 123–128,
six ordered cumulative states.

## Round 157 — Input Space PDF page 43 build-state expansion and review

Outputs 310–312 map to Input Space source slide 48, source slide ID `1560105`,
node ID `1560106`, Fall PDF page 43, and three ordered paragraph chunks
`1676551`, `1678792`, and `1678793`. They are the three cumulative states of
the editable All Combinations Coverage body: the definition, then the A
combinations, then the complete A and B combinations. Output 312 retains the
original complete source slide; outputs 310 and 311 are generated trimmed
copies. The tracked [native repair generator](repair_batch02_round157_slide43_native.py)
duplicates the source twice, restores Source Sans Pro to the title/body,
reapplies source bold runs, removes the inherited bullet from each empty
terminal paragraph while retaining the required newline, and reorders the
complete state after both partial states.

The guarded in-place write added two slides and moved the original final state.
Native readback at revision `sHhgX9zEhCPRAA` confirms 130 ordered slides, with
the three states at WIP pages 119–121 and the following source slide at page
122. All three keep the editable title, body, and connector; the title/body are
Source Sans Pro 67/36 pt, and the body emphasis and colors remain. The native
`get_slide` response exposes `slideProperties.notesPage`; the speaker-note body
and newline runs on all three states read back at 9 pt. A compact
`get_presentation` response may omit note-page details, so use `get_slide` when
verifying note runs.

The fresh Round 157 Google PDF has 130 pages, 6,808,349 bytes, SHA256
`f1058c1ab307097dbfde5384bdb9ede04e0bb66b430fd6868017009eb928dcdd`. Pages
119–121 were rendered from that export and visually inspected in order against
the cumulative build progression and exact Fall PDF page 43 (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
source uses the duplicated wording “include contain”; it is preserved. This
focused review passes; full-deck source review, the deckwide native note audit,
and Batch 2 acceptance remain open. See the [Round 157 review map](final-batches/batch-02-round157-slide43-review.csv).

The export helper saved the complete 130-page Google PDF, but its single
30-second full-deck raster pass exceeded the render window, produced only
partial PNG output, and failed. Pages 119–121 were rendered directly from the
saved PDF and inspected. The focused review is valid; the partial raster pass
does not count as full-deck visual review. Continue rendering and inspecting
the remaining pages in bounded groups, reusing the saved PDF while the WIP
revision is unchanged.

Output 313 / WIP page 122 is next: Fall PDF page 44 / Keynote slide 49, a single
complete static state. Output 298 / WIP page 107 still has four editable
examples absent from Fall PDF page 36; its complete exact-revision export
request remains open. Continue in source order and do not begin Batch 3 until
Batch 2 passes every acceptance check.

## Round 156 — Input Space PDF page 42 build-state expansion and review

Outputs 304–309 are six cumulative states from Input Space source slide 47,
source slide ID `1356346`, node ID `1356347`, and seven ordered source chunks.
Chunk IDs `1675608`, `1675609`, `1675610`, `1675611`, and `1675612` create the
first five states. Chunks `1675613` and `1946065` share the completed final
paragraph state. The states occupy WIP pages 113–118 as native slides
`r156o304`–`r156o308` and `p82`.

The tracked native request generator duplicates the fully editable source
slide, trims its body to each cumulative paragraph state, restores Source Sans
Pro, reapplies bold to “Step 3” after the font-family update, removes only the
unintended terminal bullet markers left on generated copies, and moves the
complete source state after the five generated states. All six slides retain
three editable elements: title, body text, and connector line. Native readback
at revision `WKPC9fCt61c-iA` confirms 128 ordered slides, the six text states,
the source emphasis and subscripts, and 9 pt speaker-note runs.

The fresh Round 156 Google PDF has 128 pages, 6,805,114 bytes, SHA256
`170801b53709e2104c7e3f221e0a6a8b25966adc567d12dc2ca5cb9194995cdc`. Pages
113–118 were visually inspected in order against the source build progression;
page 118 matches exact Fall PDF page 42 (source PDF SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). A
fresh text extraction confirms no empty terminal bullets remain. This focused
page review passes; full-deck visual review and the deckwide native note audit,
and Batch 2 acceptance remain open. See the [Round 156 review map](final-batches/batch-02-round156-slide42-review.csv)
and [native repair generator](repair_batch02_round156_slide42_native.py).

Output 310 / WIP page 119 / Fall PDF page 43 / Keynote slide 48 was next at
this checkpoint and has since been integrated and reviewed in Round 157. Output
313 / WIP page 122 / Fall PDF page 44 / Keynote slide 49 is now next as one
complete static state. Output 298 / WIP page 107 still has four editable
examples absent from Fall PDF page 36; its complete exact-revision PDF request
remains open. Keep working in source order while that reference is pending. Do
not start Batch 3 until Batch 2 passes every acceptance check.

## Round 155 — Input Space PDF page 41 editable banner and table repair

Output 303 maps to Input Space Partitioning Fall PDF page 41 / Keynote slide 43 /
source node 1519943; it is WIP page 112 / native slide p81. The source-node map
records one build event and one chunk 1898153, All at Once. Keep it as one final
static output state; there is no additional meaningful animation state. The
exact Fall source PDF is
slides/f26-pdfs/04-408st-input-space-partitioning.pdf, SHA256
e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6.

The imported blue banner was an editable but visibly compressed
parallelogram. Source PDF vector inspection showed a rotated rectangle, 643.674
by 190 pt, with a 10-degree tilt, blue fill #3190D0, dark-blue 8 pt stroke
#004D80. The revision-guarded native repair created editable rectangle
r155_banner303 with the source vector geometry and colors, removed the
parallelogram, and placed the background immediately behind editable white
banner text p81_i1466. The text was rotated to the source angle, preserving its
content and bold emphasis. Native table p81_i1462 was also editable, but its
>50, <100 value wrapped to three lines. Widening column b6 to 85.61 pt and
narrowing b8 to 91.88 pt keeps the total table width fixed and the value on two
lines. All table text and other slide elements remain editable; no image
fallback was used.

Native readback at revision nuJyh7PtyXqQzw confirms the same WIP still has 123
slides, eight page elements on p81, the new rectangle in the correct z-order,
the tilted editable text, the table column widths, and every table value. The
slide's speaker notes were not changed; their existing 9 pt runs had been
verified before this repair set. The fresh Google PDF has 123 pages, 6,797,524
bytes, SHA256
8ec97e16d27cec13a0e7df3658673b02b3fccf0a1935d5d0ba2053eb6af36474. The
connected export helper first returned a file reference without workspace_path;
re-running its documented bounded include_base64 true compatibility route
saved the complete PDF. The helper's full-deck render pass stopped after 41 PNGs
without a diagnostic. Page 112 was rendered directly at 120 dpi and compared
with exact Fall PDF page 41; the banner shape/angle, banner text, table values,
and overall composition match. This focused page check passes. Full-deck visual
review and Batch 2 acceptance remain open. The [R155 review map](final-batches/batch-02-round155-slide41-review.csv)
records source/build mapping and evidence; the repeatable native repair
requests are in [repair_batch02_round155_slide41_native.py](repair_batch02_round155_slide41_native.py).

Repair lesson: when an imported freeform looks skewed but the source PDF uses a
rotated primitive, inspect its vector transform before flattening. Rebuild the
background as an editable native rectangle using the source transform, then
rotate its editable text separately and verify z-order in native readback and
the Google PDF. When a long table value wraps, move width from an unused column
while preserving the total width. If the full-PDF renderer stalls after saving
a valid export, directly render the affected page; record that the focused check
passes while full-deck review remains open. At the Round 155 checkpoint, the
next group was output 304 / Input Space PDF page 42 / Keynote slide 47 / WIP
page 113. Round 156 integrated and reviewed those six cumulative states from
seven source chunks, and Round 157 integrated and reviewed outputs 310–312.
Continue now at output 313 / PDF page 44 / Keynote slide 49 / WIP page 122.

## Round 154 — Input Space PDF page 40 editable table fit

Output 302 maps to Input Space Fall PDF page 40 / Keynote slide 42 / source
node `1888536` and is WIP page 111 / native slide `p80`. The source-node audit
records zero decoded build events/chunks and transition `none`; keep it as one
static state. The exact Fall source PDF is
`slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.

The imported lower table `p80_i1456` was native and editable, with all source
text present. In Google's export, the 28 pt Price values `>0, <50`, `=50`,
`>50, <99`, and `=100` wrapped because the imported value columns were narrow;
the additional lines pushed the table's lower row off the slide. Keep the cell
text, Source Sans Pro 28 pt, and 48 pt row heights. Widen columns b₆/b₇/b₈/b₁₁
to 110/60/120/75 pt and shift the full table left 49.14 pt, leaving the right
edge fixed. This keeps every Price value on one line and the complete table
within the page. The repair remains an editable native table; no image fallback
was needed.

The revision-guarded native write advanced the same root WIP
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` to revision
`5ypzE58EPcLfhg`. Readback confirms 123 slides, seven page elements on `p80`,
all 18 table cells, the 48 pt rows, and all speaker-note text/newline runs at
9 pt. The fresh Google PDF has 123 pages, 6,797,502 bytes, SHA256
`03668ab492b81c98b2eeb2b7ae9230f119740717d2b27eada2442f0b1dd46827`. The
connected export/render helper used the bounded `include_base64: true` path and
saved the complete PDF. Its full-deck `pdftoppm` step stopped without a
diagnostic; direct rendering of page 111 at 120 dpi succeeded. The page was
visually compared with exact Fall PDF page 40; the source values and full lower
table now match. The focused page check passes, while full-deck source review
and Batch 2 acceptance remain open. The [R154 review map](final-batches/batch-02-round154-slide40-review.csv)
records the map and evidence; the reusable native request generator is
[`repair_batch02_round154_slide40_native.py`](repair_batch02_round154_slide40_native.py).

Repair lesson: when a table fits geometrically but multiple cell values wrap,
inspect which specific strings force extra lines, widen only those editable
columns, and keep the distant edge fixed to preserve the composition. Then
verify both the slide image and text extraction from a fresh Google PDF; native
cell text alone cannot reveal clipping. If the batch renderer stops but the
PDF itself has a valid page count and focused local rendering works, inspect
the affected page directly and record that full-deck image review remains
incomplete. Continue at output 303 / Input Space PDF page 41 / Keynote slide
43 / WIP page 112. Output 298's complete exact-revision source PDF request and
full-batch review remain open.

## Round 153 — Input Space PDF page 39 editable table fit

Output 301 is Input Space Fall PDF page 39 / Keynote slide 41, mapped at WIP
page 110 / native slide `p79`. The source-node audit records zero decoded
build events and chunks, so it remains one static slide. The exact source PDF
is `slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.
Native readback found the full editable `<50` cell value in table `p79_i1449`,
but the 52 pt b₄ column wrapped and clipped its final zero in the Google PDF.
The guarded native repair widened column index 1 to 68 pt and shifted the table
left 8 pt to keep its center fixed. The other cell values, Source Sans Pro
28 pt styling, row heights, and slide objects remain unchanged; no image
fallback was needed.

The same root WIP advanced to revision `Zh0o58TeFMO5Og`. Native readback
confirms 123 slides, seven page elements on `p79`, the editable table and all
cell values, the 68 pt column, and 9 pt speaker-note text/newline runs. The
fresh full Google PDF has 123 pages, 6,797,620 bytes, SHA256
`2d8d9d8b3a43e392124e16b1af9bf3989d5616d9095f2509e533c7b5f115db85`. Page 110
was rendered at 120 dpi and visually compared with exact Fall PDF page 39; the
complete `<50` value and table layout now match. The focused page check passes;
full-batch review and acceptance remain open. The [R153 review map](final-batches/batch-02-round153-slide39-review.csv) records source/build
mapping, native readback, and PDF evidence. The reusable request generator is
[`repair_batch02_round153_slide39_native.py`](repair_batch02_round153_slide39_native.py).

Repair lesson: when native text readback preserves the full cell string but
Google's PDF wraps/clips it, inspect the rendered page and measured column
bounds. Widen the editable native table column and recenter the table to
preserve composition; do not rasterize the table. The next mapped output is
302 / Input Space PDF page 40 / Keynote slide 42 / WIP page 111. Output 298's
source discrepancy on PDF page 36 and the full-deck review remain open.

## Round 152 — Input Space PDF page 38 typography, bullet, and code fit

Output 300 / Keynote slide 40 is a static source slide at WIP page 109 / native
slide `p78`; the source-node audit records zero decoded build events/chunks.
Native readback found five page elements: editable title, prompt, syntax-colored
code box with dashed frame, divider rule, and repaired bullet shape.
The imported title/body were Arial instead of Source Sans Pro; Google also
imported the prompt bullet at 16.2 pt and at the wrong position. Restore the
67 pt title and 36 pt prompt in Source Sans Pro, remove the imported paragraph
bullet, set the 21.25 pt text indent, and add an editable 9 pt ellipse at the
source-measured position. The code needs Source Code Pro 24 pt. Setting its
source Menlo family exported as Times New Roman in Google's PDF; check embedded
fonts in the actual Google export before accepting a fallback. A -5 pt
`indentEnd` keeps the closing brace on its source line without moving the frame.

The revision-guarded native repair advanced the same WIP to revision
`3tpOZOSgjw20vA`. Readback confirms the editable text/code/bullet, the chosen
font families/sizes, five page elements, and a 9 pt speaker-note placeholder.
The fresh Google PDF has 123 pages, 6,797,646 bytes, SHA256
`fac48c9a8b5af4d4c6f31a154be88e48a21017e6b5bebceb54b619cef3c1d432`. Page
109 was rendered directly and visually checked against exact Fall PDF page 38
(SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`).
The focused comparison passes; full-deck review remains pending. Record the
source/build classification and page result in the [R152 review map](final-batches/batch-02-round152-slide38-review.csv). The reusable native
request generator is
[`repair_batch02_round152_slide38_native.py`](repair_batch02_round152_slide38_native.py).

## 2026-11-30 PNG render cleanup

After the R152 source comparison and native readback were written to the durable
map/runbook, removed 5,009 disposable PNG renders and contact sheets from
ignored `out/.build/`, reclaiming 1,026,195,950 bytes. Kept 25 PNGs used as
source/repair inputs: the Batch 1 Fault/Error crop set, Batch 2 photo/portrait
assets, and the existing state-diagram image. Regenerate visual review renders
from the local source PDF or fresh Google PDF when needed. Before deleting
build images, search the tracked scripts for direct asset dependencies and
record the visual findings, source reference, native revision, and Google PDF
hash in Git. This keeps the lessons and mapping durable without retaining large
review-only render sets.

## Round 151 — Input Space PDF page 37 typography and bullet repair

Candidate output 299 / Keynote slide 38 is WIP page 108. Comparing the exact
Fall PDF page 37 with the native Google import exposed two separate import
differences: Google substituted Arial for Source Sans Pro, widening the title
into the triangle logo, and rendered PowerPoint's 45% bullets at full body-text
size. Native readback showed the title and body remained editable. The repair
restored Source Sans Pro at 59 pt and 36 pt, respectively; removed the
oversized list formatting; and added seven editable ellipse bullets at
measured source positions and size. Body indent, line spacing, and vertical
position were also corrected. Logos, rule, title, and body remain native
objects; no image fallback was used.

The guarded native edit advanced the same root WIP to revision
`mFFs3B0UYqh35w` with 123 slides. Readback confirms the repaired editable
objects and 9 pt note placeholder. The complete fresh Google PDF has 123
pages, 6,796,125 bytes, SHA256
`21a0e215355c7d6338bbf9cb6bbfdf5fdc946a7ab73c97029d7c29a9b81cef6a`. Its
full-deck `pdftoppm` pass stopped early, but page 108 was rendered directly
from that PDF and compared with exact Fall PDF page 37 (SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
page-level comparison passed for title placement, list text and geometry,
logos, and title rule. This does not replace full-deck review. The tracked
[`repair_batch02_round151_slide37_native.py`](repair_batch02_round151_slide37_native.py)
emits revision-guarded requests; read current native object IDs and revision
before reuse. See the [R151 review map](final-batches/batch-02-round151-slide37-review.csv)
and [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md).

## Round 150 — Triangle Example poster resize at WIP page 84

Candidate output 275 / Input Space source slide 32 is represented at WIP page
84. Exact Fall PDF page 32 shows the poster image occupying the upper-right
region. Native readback before the edit confirmed that image `p72_i1392` was
already editable but substantially undersized. The existing image was resized
and moved in place, preserving its aspect ratio and all other native objects.
The page dimensions and exact-PDF poster bounds determined the new placement;
the native title, prompt, and code were not changed.

The revision-guarded update advanced the same WIP to revision `8MSJcl8vOaFoWg`.
The fresh Google PDF has 123 pages, 6,795,579 bytes, SHA256
`fbc148d8d0c57d48abbcc5a7a1a717807f66b6bea6f390dd07255a31d3881682`. The
helper saved the complete PDF, but its full-deck `pdftoppm` pass stopped before
completing. Page 84 was rendered directly and visually compared with exact Fall
PDF page 32; the poster now matches source size and top-right position. The
[R150 review map](final-batches/batch-02-round150-poster-review.csv) records
the native page, editable object, repair, and fresh export. Full-deck review
and other acceptance checks remain open.

## Round 149 — source/build alignment check for Input Space output 298

Candidate output 298 maps to Input Space Fall PDF page 36 / Keynote slide 37
and is represented at WIP page 107 as native slide `p76`. A revision-guarded
readback at `T3tvF-P-3lBXjw` confirms an editable title, table, line, images,
and four example values. WIP page 108 (`p77`) contains the seven-value list
from the next source slide / Fall PDF page 37. The existing Fall PDF page 36
shows the table but not the four example values present in the selected
Keynote-derived native slide. Since the source build sequence confirms those
values, treat this as a source-revision discrepancy until an exact-revision
visual reference resolves it; do not remove the native objects based on the
incomplete comparison.

The full-deck local `libreoffice --headless --convert-to pdf` attempt on
`slides/04-408st-input-space-partitioning.key` produced no PDF. A complete
manual Keynote export is listed in [`MANUALLYCONVERT.md`](../MANUALLYCONVERT.md).
The [Round 149 review map](final-batches/batch-02-round149-slide36-review.csv)
records the readback and reference gap. No slide write was made in this round.

## Round 148 — Input Space PDF page 35 three-state repair and WIP integration

Candidate outputs 295–297 are the three ordered states of Input Space Fall PDF
page 35 / Keynote slide 36. The local converted source identifies editable
table frame 1418 and text shape 1412. Source-matched repairs set the table to
Source Sans Pro 28 pt while retaining the source's 24 pt `Equalateral` cell
and bold styling. Prompt/body typography and bullet indents were repaired in
the native pilot; code styling remains separate.

The small Google pilot readback confirms three ordered slides with editable
table/text. Its fresh three-page Google PDF (76,361 bytes, SHA256
`3ab29190adbd13a3ccad1bc09708ee43b6081955b21e99be939387311593e1b1`) was
inspected against exact Fall PDF page 35. The `Isosceles` cell fits on one line,
and the question then answer reveals match source order.

After rereading the root WIP's live metadata and revision, two copies were
inserted in place after the existing source slide. The WIP now has 123 slides at
revision `T3tvF-P-3lBXjw`; native readback confirms the three states at
positions 104–106 and the following source slide at position 107. Editable
text/table objects and their styles were read back. The fresh full-WIP Google
PDF has 123 pages, 6,795,588 bytes, SHA256
`aa1e76638a70e5e9b03f9fea0a0ea6b51ef2b0015a3ef1e6663609c3d9379b4b`. Its pages
104–107 were rendered and checked for reveal order and continuity; the pilot
and integrated states were compared with exact Fall page 35. The [Round 148
review map](final-batches/batch-02-round148-slide35-review.csv) links all three
candidate outputs to source build states and native WIP positions. The main
source/build map marks these rows integrated with page-level review complete;
batch-wide review remains pending.

The compact `get_presentation` response used in Round 148 omitted notes pages,
so that round did not verify native 9 pt note runs. A follow-up native audit can
use `get_slide`, which exposes `slideProperties.notesPage`; until that audit is
completed, keep these runs in the deckwide note-audit queue.
Batch 2 remains unaccepted. Continue with the next complete mapped source group
and preserve source/topic order in the same WIP. See the [Batch 2
diagnostic](final-batches/batch-02-diagnostic.md#round-148--input-space-pdf-page-35--keynote-slide-36--outputs-295297).

## Round 147 — Input Space slide 34 build integration

Input Space source slide 34 / exact Fall page 34 contains ten cumulative
states: seven paragraph reveals and three table-row reveals. The tracked build
manifest already records their order, chunk IDs, and table object 1403. Before
expansion, `repair_batch02_inputspace_tables.py` restores all 15 editable table
cells and exact row/column geometry on the 92-slide static baseline. The
existing `expand_batch_build_states.py` expands the ten states; the pilot is
isolated with `prune_pptx_slides.py` at outputs 285–294.

For the isolated pilot, the PPTX import changed text to Arial and retained
Source Sans Pro sizes only after native repair. Set the family on title, body,
and each table cell while preserving existing sizes/colors; then reapply the
source bold ranges and table header/first-column bold, because the family
update cleared bold flags in this pilot. Set outer body paragraph indents to
21.25 pt and nested X/Y/Z rows to 37.28 pt. A small horizontal text-box
widening (scaleX 3.742) and a 7 pt upward move let the final word `param:` fit
on the source line without shrinking 36 pt body text. The final ten-page Google
PDF (81,217 bytes, SHA256
`2b7d85dc310f476f4d4c1a67d7405f8b94e3b2ce42f5f91072d4b6af6772cc1f`) matches
Fall page 34 across all states.

The live WIP's source slide p74 already had Round 71 native font, indent, and
geometry repairs, so Round 147 duplicated that slide rather than reimporting
the full deck. Duplicate states in reverse order immediately after p74. Trim
later paragraphs, remove the table for states 1–7, and delete table rows from
the end for states 8–9. Remove bullets only from the blank terminal paragraph
left by `deleteText`; keep the source slide's final newline. The generator
[`repair_batch02_round147_slide34_native.py`](repair_batch02_round147_slide34_native.py)
records these requests.

The same WIP now has 121 slides at revision `mkRLjum1T1SkRw`. Its fresh Google
PDF has 121 pages, 6,787,638 bytes, SHA256
`81a2cb4474340711f95bebe85fc38697e58492aed5e4dfc726c4969addefdfb2`. Pages
94–103 match the ten states, and page 104 is Fall PDF page 35 / Keynote slide 36; these
pages were inspected at 120 dpi against exact Fall pages 34–35. The new native slides inherit the source speaker-note body through
duplication. The compact `get_presentation` response used in this historical
round omitted note pages, so native 9 pt verification was not done then. A
follow-up `get_slide` audit can inspect `slideProperties.notesPage`. See the
[R147 review map](final-batches/batch-02-round147-slide34-review.csv).

<a id="round-165-batch-2"></a>

## Round 165: Input Space pages 47–48 title and formula repair, outputs 321–334

The same 147-slide native Batch 2 WIP remained in the shared project root,
titled `CS408 Batch 2 - WIP - needs fixes`, at revision `elRwuTHR7yXA9A`. The
fresh Google PDF has 147 pages, 6,869,689 bytes, and SHA256
`f6698614b6a94aaa869982d95b9f573bed5b49451392b70c54352cd2dc607d67`. The
exact Fall Input Space PDF has SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`.

Round 165 rechecked outputs 321–327 / Fall page 47 / Keynote slide 52. It
corrected the title box y position: the fresh Google PDF title top is 62.7768
pt, matching the source 62.7813 pt. The existing editable Source Sans Pro body,
underline, citation, 1–7 ellipse markers, source paragraph indents and wraps
remain. At 150 dpi the body wraps and x starts match the source, and body y tops
remain within 0.71 pt. These pages were checked after the title correction,
so the Round 164 review remains historical and Round 165 was the then-current map
entry for these outputs.

Outputs 328–334 / Fall page 48 / Keynote slide 53 expand seven ordered
`By Paragraph` chunks (`1681616`–`1681622`) from source slide `1600988`, node
`1600989`, into cumulative static states. Copies `r165o328`–`r165o333` precede
source slide `p88`. The body, title, underline, citation, and 1–7 measured 9 pt
editable ellipse markers remain editable. Google import omitted the inline
formula object; the repair removed only its U+FFFC placeholder and rebuilt the
equation from ten editable STIX Two Text/Math shapes. This preserved practical
editability without flattening the formula or page. The exact-source
comparison at 150 dpi passes; the sigma is slightly shorter than the source's
specialized glyph and this minor font-render difference is recorded in the
map. No broader visual exception remains on these pages.

The fresh final2 Google PDF was read as 147 pages, 6,869,689 bytes, SHA256
`f6698614b6a94aaa869982d95b9f573bed5b49451392b70c54352cd2dc607d67`. A full
native readback confirms 147 ordered slides at revision `elRwuTHR7yXA9A`, with
positions 130–143 matching outputs 321–334. `get_slide` on final source slide
`p88` confirms the repaired editable formula and 9 pt note. A deckwide note
audit in the immediately preceding revision found 547 note text runs at 9 pt
and no empty notes; the final geometry-only edits did not change note content
or slide structure. The [note-size request generator](repair_batch02_round165_note_sizes.py)
sets authored note runs to 9 pt on every slide and inserts a single blank space
into an otherwise empty note placeholder so the speaker-note page also has an
editable 9 pt run. Fourteen copied states needed that placeholder repair. The
output-issues checker reported zero issues before the Round 165 render. The local full-deck high-resolution raster pass exceeded the
helper window; the saved Google PDF was instead rendered locally at 150 dpi
for all affected pages 130–143. This avoided another Drive export and yielded
the focused comparison evidence.

The [14-row Round 165 review map](final-batches/batch-02-round165-slide48-review.csv)
records native IDs, WIP positions, source/build mapping, visual outcome,
editability, note evidence, PDF hash, and the minor sigma exception. The
[main source/build map](final-batches/batch-02-expanded-slide-map.csv) now
links outputs 321–334 to that latest review. The request generators are
[Round 165 slide/build/title/formula repair](repair_batch02_round165_slide48_builds.py)
and [Round 165 note sizing and empty-note repair](repair_batch02_round165_note_sizes.py).

Batch 2 remains active and unaccepted. Output 298 / WIP page 107 still has
four editable examples absent from Fall page 36; the complete exact-revision
Input Space PDF remains requested as a last resort. Full-deck source review,
map/order validation, the final acceptance record, and acceptance remain open.
This was the Round 165 next action. Round 166 has since completed outputs 335–339; see its entry below.
using the same WIP deck.

## Round 166: Input Space page 49, Keynote slide 54, outputs 335–339

Round 166 expanded five ordered cumulative states from exact Fall PDF page 49
and Keynote slide 54. Four copied states (`r166o335`–`r166o338`) precede final
source slide `p89`; the five outputs occupy positions 144–148 in the same full
WIP. The [Round 166 review map](final-batches/batch-02-round166-slide49-review.csv)
records source/build chunks, output rows, native IDs, editability, and PDF
evidence. The [tracked repair generator](repair_batch02_round166_slide49_builds.py)
reproduces the native requests.

The source font family was restored before trimming cumulative text. This kept
the opening line at the source wrap and preserved mixed bold spans. Keynote's
five build chunks mapped to six native Google paragraphs because the imported
shape had a blank spacer paragraph; use the measured Google paragraph ends
52, 88, 124, and 158 for these truncations. After trimming, each copy retained
a bullet on its new empty terminal paragraph. Apply `deleteParagraphBullets`
to that terminal paragraph on each copy. The underline remains a separate
editable object; no image fallback was needed.

The final Google PDF has 151 pages, 6,875,890 bytes, SHA256
`a20196b5b82f289090ed57a4fb356f512fd4ba075ce02c41f3c22e3ec2ed9ed2`. Pages 144–148 were rendered and compared at 150 dpi against exact
Fall PDF page 49 and the decoded Keynote build order. All five pass focused
review. Native readback confirms three editable page elements, no images, and
two 9 pt note runs per slide at revision `PoAm-_2GfMQJRw`. A first `updateSlidesPosition`
request using IDs in the wrong current order was rejected atomically; use
sequential single-slide moves in observed order for these duplicate insertions.
The final export's full 120 dpi rendering exceeded the helper's available
resources after the PDF had been saved; a 72 dpi full render completed, and
the five acceptance pages were rendered at 150 dpi.

The Round 166 next action was output 348; Round 168 below completes that step
and supersedes the Round 167 checkpoint.
Output 298's source difference remains a documented reference request.


## Round 167 — Batch 2, Input Space page 50, outputs 340–347

Round 167 extended the same root WIP to 158 slides at revision
`w96taqlCxfBxfw`. The fresh Google PDF has 158 pages, 7,220,950 bytes, SHA256
`bc96d30fd364ebdc8300f626f7181f9e8c4e8a65075481ea70a0095e890b65f0`. Outputs 340–347 occupy positions 149–156 and expand the eight
ordered `All at Once` object builds on Keynote slide 55. Copies
`r167o340`–`r167o346` precede original slide `p90`. The [review map]
(final-batches/batch-02-round167-slide50-review.csv) records all eight states, evidence, native objects,
and notes. The [main output map](final-batches/batch-02-expanded-slide-map.csv)
links the corresponding rows.

The tracked [repair generator](repair_batch02_round167_slide50_builds.py)
creates the cumulative ordered states and native visual repairs. The tracked
[symbol asset builder](prepare_batch02_round167_symbol_assets.py) derives one
tightly cropped transparent image of the four AppleSymbols marks from exact
Fall PDF page 50 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). This individual symbol-group
fallback was needed because Google’s imported glyphs were unreliable. Editable
Source Sans Pro text, box shapes, underline, bullet ellipses and curved
connector arrows were retained or rebuilt. The four arrows follow the decoded
Keynote build events; the Fall PDF's final page omits them, so the difference is
explicitly documented.

The fresh Google PDF pages 149–156 were rendered at 150 dpi and compared with
the exact Fall page and decoded Keynote build order. Focused review passes;
native readback confirms each state's order, object count and two 9 pt speaker
note runs. Batch 2 remains unaccepted. That checkpoint's next step was output
348 / Fall page 51 / Keynote slide 56; Round 168 below supersedes it. Output
298's exact-revision source reference, full-deck
review, map/order reconciliation and deckwide note audit remain open.

## Round 170 — Batch 2, Input Space pages 4–5, outputs 162–163

Round 170 reviewed outputs 162–163 at WIP positions 44–45 against exact Fall PDF pages 4–5 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf` (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The [two-row review map](final-batches/batch-02-round170-slides04-05-review.csv) records source slide, output, WIP position, native readback, route, and Google PDF evidence.

Native Google edits removed whitespace-only paragraphs from the editable agenda text boxes on both pages. On output 163, widening the seven editable legend labels did not fully remove wrapping at 14 pt. Readback confirmed the text remained native, so the seven figure labels were set to 11 pt Arial; this source-sized microtext now fits on one line. The diagram, shapes, and agenda remain editable and no image fallback was used. Native readback confirms 9 pt speaker-note runs and zero images.

The fresh Google PDF is 165 pages, 7,249,305 bytes, SHA256 `d8cd9a5fc92b39533117af8506d17ea82ae30be71e36f82c0476f01602b10e2c`. The connected export helper saved the PDF; its whole-deck 120 dpi raster command stopped after page 41. Pages 44–45 were rendered directly from this exact PDF at 120 dpi and inspected against Fall PDF pages 4–5. Both focused comparisons pass; full-deck page review is still open. Local PDF and focused PNGs are under ignored `out/.build/batch-02/round170-final-export/`.

The tracked [native repair generator](repair_batch02_round170_agenda_legend_native.py) defaults to the font-size requests; the current full WIP has already received this update. Use `--full-from-pristine-wip` only to generate the first-pass request set for a WIP where none of Round 170's edits have landed. The Round 170 checkpoint is historical; Rounds 171–172 below supersede it.

## Round 171 — Input Space page 6, output 164

Round 171 reviewed output 164 / WIP page 46 / Keynote slide 6 against exact Fall PDF page 6 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf` (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The source-node audit records zero decoded build events and chunks, so the output is one static slide. The [review map](final-batches/batch-02-round171-slide06-review.csv) and [356-row expanded map](final-batches/batch-02-expanded-slide-map.csv) record its source mapping, build state, repair route, native readback, and visual evidence.

Before repair, native readback found two whitespace-only bullet paragraphs in editable body shape `p46_i415`, creating oversized blank gaps after the “Last Time:” and “Today:” headings. The tracked [request generator](repair_batch02_round171_slide06_agenda.py) deletes `[75,79]` and `[12,16]` in descending index order. The repair preserves all meaningful paragraphs, bullet hierarchy, mixed emphasis, underline rule, editable objects, and 9 pt speaker notes. Revision-guarded write changed the WIP to revision `JAi5MNrf50uIUQ`; native readback confirms three top-level elements, zero images, and the 9 pt note.

The fresh Google PDF has 165 pages, 7,249,235 bytes, SHA256 `f27f7129fff2a14882a36e054c6b3f70fd95b2df7820ce02a23ee6ec2a3b549c`. The prescribed helper saved the PDF but its 120 dpi full-deck raster pass stopped after page 34. Page 46 was rendered directly from this exact PDF at 120 dpi and compared with exact Fall PDF page 6. The empty gaps are removed; title placement, agenda hierarchy, wording, emphasis, and line wrapping closely match. Focused review passes. Batch 2 remains unaccepted; full-deck review and map/order validation remain open. This next pointer is superseded by Round 172; continue with output 167 / Fall PDF page 8 / Keynote slide 8.

## Round 172 — Input Space page 7, outputs 165–166

The source map identifies two ordered cumulative build chunks on Keynote slide 7: output 165 is chunk 1728858, and output 166 is chunk 1728929. The same native root WIP has 166 slides at revision `GbwFhlqLJqP9Bg`; the states are at positions 47–48 as `p47` and `r172o166`, followed by source slide 8 as `p48`. The [two-row review map](final-batches/batch-02-round172-slide07-review.csv), [expanded source/build map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round172_inputspace_slide07_native.py) record the mapping and exact edits.

The first state contains only the opening phrase ending in the orange “Saturday”; its overlapping continuation text object was removed. The completed state merges the remaining prose and code into one editable text object and removes the overlapping source continuation object. The inserted prose uses Source Sans Pro 36 pt, code uses Source Code Pro 29 pt, and the source orange emphasis remains. The original image/photo and other native shapes are preserved. Both slide notes read back at 9 pt.

The fresh Round 172 Google PDF has 166 pages, 7,250,854 bytes, SHA256 `a62d9d0e51e7bd4a109835687e5bee42c71be863524bd2be5ff95a194a7d5cbc`. The helper saved the complete PDF, but its 100 dpi whole-deck raster pass stopped after page 115. Pages 47–48 were rendered from this exact PDF. Page 47 matches the first state of the two-page Round 108 pilot; page 48 matches the completed Round 108 state and exact Fall PDF page 7 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text, line wraps, emphasis, code, photo, and callout placement pass. Focused review passes; full-deck review, final map/order validation, deckwide 9 pt note audit, exception logging, and Batch 2 acceptance remain open. Rounds 183–184 have since passed focused review; the current pointer is output 232 / WIP page 114 / Fall page 20 / Keynote slide 20.

## Round 174 — Input Space page 9, outputs 170–178

Round 174 integrated all nine ordered cumulative states of `04-408st-input-space-partitioning.key`, Keynote slide 9 / Fall PDF page 9, into the same native full-batch WIP. The source chunks in playback order are `1645923`, `1645924`, `1645925`, `1335387`, `1335395`, `1374071`, `1374921`, `1645926`, and `1645927`. Durable evidence is in the [nine-row review map](final-batches/batch-02-round174-slide09-review.csv), [356-row expanded map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native request generator](repair_batch02_round174_slide09_native.py).

The WIP has 176 ordered slides at revision `NWh5i7q4plPKTQ`; outputs 170–178 occupy positions 52–60 as `r174o170`–`r174o177` followed by final source slide `p49`. The generator duplicates the source slide, trims the editable body text by paragraph, hides not-yet-visible callouts and arrows, and replaces the imported oversized custom paths with source-bounded editable native lines. First export exposed inherited bullets on the empty trailing paragraph of each partial state. Native readback showed the extra paragraph marker; the separate `bullets` phase removed those eight bullet markers without repeating the already-applied text trims. Readback after the repair shows the intended paragraph progression without the stray bullet. All 176 slides pass the nonempty 9 pt speaker-note audit.

The fresh Google PDF has 176 pages, 7,269,165 bytes, SHA256 `16363e78397d6640eb2193c48e4a22e3d331044c933a985af7d4d8dcb33a77c7`. Exact source is Fall PDF page 9 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. Outputs 52–60 were inspected at 150 dpi against the complete source and the nine-state Round 112 pilot. The state timing, editable text, callouts, arrow bounds, and endpoints match. Google renders the editable lines as straight solid strokes while the source arrows use a textured hand-drawn stroke; preserve the editable native lines and record this visual approximation.

Transfer/render lesson: a direct `google_drive_fetch` call returned extracted presentation text instead of PDF bytes. Use the documented Slides export/render helper and the bounded `include_base64: true` compatibility wrapper. A 72 dpi full-deck renderer saved the PDF and generated pages but exceeded the local process wait; a fresh helper run at 36 dpi completed all 176 pages, after which only the affected pages were rendered at 150 dpi. The final PDF and focused renders are rebuildable, ignored artifacts under `out/.build/batch-02/round174-final/`.

The focused R174 review passes; it does not accept Batch 2. Its next pointer was superseded by Rounds 175–177; continue at output 203 / WIP page 85 / Fall PDF page 13 / Keynote slide 13. Output 298's exact-revision source discrepancy, full-deck review, final map/order validation, exceptions, and Batch 2 acceptance remain open.

## Round 173 — Input Space page 8, outputs 167–169

Round 173 integrated three ordered, animation-free states from `04-408st-input-space-partitioning.key`, Keynote slide 8 / exact Fall PDF page 8, into the same full native WIP. At revision `NWL9R6jlEwYpRA`, the WIP contains 168 slides. Outputs 167–169 occupy positions 49–51: `r173o167` is portrait-only, `r173o168` reveals the opening sentence, and retained source slide `p48` at output 169 is the complete sentence/code state. The [three-row review map](final-batches/batch-02-round173-slide08-review.csv), [356-row expanded map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round173_slide08_native.py) record mapping and edits.

The first state duplicates `p48` and removes the two narrative shapes, preserving the source background and portrait images plus editable title, premise, dot, rule, and callout. The second retains the opening sentence as editable Source Sans Pro 36 pt and removes the continuation shape. The final state merges the overlapping continuation into the retained editable text box and removes the overlapping duplicate. Native readback confirms Source Sans Pro 36 pt prose, Source Code Pro 27 pt `public boolean`, Source Code Pro 30 pt method signature, green `Monday`, bold blue `inSortedList`, separate source images, and twelve 9 pt note runs per output. No image fallback was introduced.

The fresh Google PDF has 168 pages, 7,253,909 bytes, SHA256 `0f7adedcdaac832f29e427faf00bb727357285b16b0f30e7fc2e72c27fa96023`. Pages 49–51 were rendered at 150 dpi from that export. Pages 49–50 match the corresponding Round 109 pilot states and decoded Keynote reveal order. Page 51 was compared with exact Fall PDF page 8 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); text, four line breaks, emphasis, code, portrait crop, and callout placement pass. Focused review passes; the full-deck review and Batch 2 acceptance remain open.

Map recovery note: before this round, the working copy of the expanded map had only 166 data rows although the tracked baseline had 356. Rows 1–166 from the active working copy were preserved; tracked baseline rows 167–356 were restored, then R173 outputs 167–169 were updated from the review map. The resulting CSV has 356 data rows and contiguous output IDs 1–356. This repairs the map file only and does not change selected content or boundaries.

Round 174 integrated and reviewed those nine states; continue in source order at output 179 / WIP page 61 / Fall PDF page 10 / Keynote slide 10. Output 298 / WIP page 107 / Fall page 36 retains four editable examples absent from the available PDF; continue to seek the complete exact-revision source PDF as a last resort. Full-deck review, map/order validation, deckwide note audit, exception logging, and Batch 2 acceptance remain open.

## Round 169 — Batch 2, Input Space page 52, outputs 351–356

Round 169 extends the same project-root WIP from 160 to 165 slides at revision `xKzSORwmtE7cKQ`. Five copies `r169o351`–`r169o355` precede original slide `p92`; the six outputs occupy WIP positions 160–165. The [six-row review map](final-batches/batch-02-round169-slide52-review.csv) records source/build states, native IDs, visual findings, editable object counts, and notes. The [expanded 356-row map](final-batches/batch-02-expanded-slide-map.csv) links outputs 351–356 to this review.

The tracked [repair generator](repair_batch02_round169_slide52_builds.py) creates five cumulative copies, trims unrevealed paragraphs and empty spacers, restores Source Sans Pro text styles and paragraph geometry, adjusts bullet hanging indents, and reorders the static states. Native text, title underline, and paragraph bullets remain editable; no image fallback was used.

The exact source is Fall PDF page 52 of `slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`. The fresh Google PDF has 165 pages, 7,249,437 bytes, SHA256 `6f851f4154f6f8d602d8cf0cf860808267ebb158ab0916fd9f267e01d15961ca`. Pages 160–165 were rendered at 150 dpi and inspected against the exact source and Keynote slide 57 build chunks 2203038–2203043. Text wraps, emphasis, geometry, and state progression match. Google renders the native filled-circle bullet glyph larger than the source; this minor difference is recorded while text and bullet structure remain editable.

Live `get_slide` readback at revision `xKzSORwmtE7cKQ` confirms three top-level elements (two text shapes and one line), zero images, and three nonempty 9 pt speaker-note runs on each of the six slides. Focused review passes with the minor glyph difference logged. Batch 2 remains active and unaccepted; output 298, full-deck review, final map/order validation, deckwide note audit and exception logging remain open. The Round 169 next pointer was invalid and was superseded by Rounds 171–177. Continue at output 203 / WIP page 85 / Fall PDF page 13 / Keynote slide 13.

## Round 168 — Batch 2, Input Space page 51, outputs 348–350

Round 168 extends the same project-root native WIP from 158 to 160 slides.
The deck is at revision `-DB5AzQCxvFW0Q`, and the fresh Google PDF has 160
pages, 7,240,099 bytes, SHA256
`41f9dc7c77330123fed6ae23dd292dcbe0ab4357ed1db9335e59aaa41a17cf9a`. Two
copies of source slide `p91` precede the original in order at positions
157–159: output 348 / `r168o348` shows Today, output 349 / `r168o349` adds
Input Domain Modeling, and output 350 / `p91` is the final Key Idea state.
The [review map](final-batches/batch-02-round168-slide51-review.csv) records
all three source/build rows; the [356-row output map](final-batches/batch-02-expanded-slide-map.csv)
links outputs 348–350 to it.

The tracked [repair generator](repair_batch02_round168_slide51_builds.py)
preserves editable Source Sans Pro text, mixed bold/underline/strike/color
runs, bullet structure, and the diagram's native shapes and lines. Google first
wrapped “for” to an extra line in the Input paragraph, pushing Key Idea down.
A -28 pt paragraph right indent now reproduces the source two-line Input
wrap while retaining the original body font; Key Idea stays clear of the
diagram. No full-slide fallback was used.

The source is exact Fall PDF
`slides/f26-pdfs/04-408st-input-space-partitioning.pdf`, page 51 (SHA256
`e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The
Google pages 157–159 were rendered at 150 dpi and visually compared against
that source and decoded Keynote By Paragraph build chunks 2203030–2203032.
The full export used the connected Slides helper and documented bounded
`include_base64: true` path. Native readback confirms 17 top-level elements per
state (12 shapes, 4 lines, and 1 editable element group). Notes-page readback at
the same revision confirms each output has three nonempty 9 pt speaker-note
runs. The focused review passes; Batch 2 remains unaccepted.

The then-current pointer was superseded by Rounds 174–177; continue at output 203 / WIP page 85 / Fall PDF page 13 / Keynote slide 13. Output 298 / WIP page 107 remains a source
reference exception because the available Fall page omits four editable
examples present in the selected Keynote. Full-deck review, final map/order
reconciliation, and deckwide notes audit remain open.


## Round 175 — Input Space slide 10, output 179

Round 175 applied the pilot-proven Round 113 Source Sans Pro 32 pt Key Idea
repair to output 179 / WIP page 61 / exact Fall PDF page 10 / Input Space
Keynote slide 10. The same root WIP remains 176 slides at revision
JVeN-yi9lPZ8xQ. Native readback confirms the Key Idea shape p50_i455
retains its Source Sans Pro 32 pt runs, bold, underline, blue/green emphasis,
separate editability, and 9 pt speaker-note runs.

Focused comparison showed the pilot and full WIP placed “you can” at the end of
line two while the Fall source starts line three with those words. The tracked
[Round 175 generator](repair_batch02_round175_slide10_wrap.py) replaces the
space before “you can” with an editable paragraph break. The exact line breaks
now match the source. The 36 pt Arial body remains visible and editable but
wraps differently from the source font; this difference is recorded in the
[one-row review map](final-batches/batch-02-round175-slide10-review.csv).

The fresh Google export has 176 pages, 7,269,334 bytes, SHA256
c4580627bb97550a5136b47bbce609d954e772ad02f7c16178abca2717a9ae04.
The complete PDF rendered at 36 dpi; output 179 was rendered at 150 dpi and
inspected against exact Fall PDF page 10 and the Round 113 pilot. The focused
review passes, but Batch 2 remains unaccepted. This next pointer was completed
by Round 176 below.

## Round 179 — Input Space slide 14, output 209

Round 179 applied the tracked [Round 116 import repair](repair_batch02_inputspace_slide14_table_examples.py) directly to output 209 / WIP page 91 / native slide `p54` in the existing full Batch 2 WIP. The WIP was verified in the shared project root as `CS408 Batch 2 - WIP - needs fixes`; its fresh pre-write revision was `XqIo36AWp4tutw`. The 18 native requests used that required revision. Readback confirms new revision `pM0riyLU2eCeGg`, 202 ordered slides, and 21 editable elements on slide `p54`.

The imported 3-row by 5-column table had a wrapped `Characteristic` heading and example/member labels that broke across lines. Round 179 widened column 0 by 30 pt while taking 7.5 pt from each of the four remaining columns, reduced the six example/value labels and six membership labels to 22 pt, and widened/repositioned the `null` text box. Native readback confirms all 12 target labels at 22 pt, the repaired transform, and the speaker note at 9 pt. The table, text, source photo, hand-drawn partition diagram, and code callout remain editable.

The fresh Round 179 Google PDF has 202 pages, 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`. Output page 91 was rendered at 150 dpi and inspected against exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Table heading, example labels, body wrapping, photo, diagram, and overall composition match. Focused review passes; Batch 2 remains unaccepted. See the [R179 review map](final-batches/batch-02-round179-slide14-review.csv), [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and [Round 116 repair generator](repair_batch02_inputspace_slide14_table_examples.py). That was the next pointer at Round 179; Rounds 183–184 have since passed focused review; the current pointer is output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Output 298's exact-revision source discrepancy, full-deck review, final map/order validation, note audit, remaining exceptions, and Batch 2 acceptance remain open.

## Round 178 — Input Space slide 13, outputs 203–208

Round 178 expanded full-WIP source slide `p53` into six ordered static states: outputs 203–207 reveal one through five editable table columns, followed by output 208 with the final `∈b4` membership label. The [six-row review map](final-batches/batch-02-round178-slide13-review.csv), [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round178_slide13_native.py) preserve the source/build mapping, WIP positions, native IDs, and repairs.

The Round 115 import repair was applied to the same full WIP: table column 0 was widened by 30 pt while 7.5 pt was removed from each remaining column; editable examples were reduced from 30 pt to 22 pt; and the `null` value box was widened. The five columns reveal left-to-right. The final `∈b4` text shape appears only in the sixth state. Native readback confirms a 3-row table with 1, 2, 3, 4, then 5 columns, all six speaker-note bodies at 9 pt, and the final label only on output 208. All text, table cells, callout shapes, diagram, examples, and source photo remain editable.

The fresh Google PDF has 202 pages, 7,414,808 bytes, SHA256
`1c21940465b40b02415ecdaef61bbddf73c5e9a11296df1d0580f211de60ff2b`. Output pages 85–90 were rendered at 150 dpi and inspected against exact Fall PDF page 13 (source PDF SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The progressive columns, callout timing, typography, text wrapping, source photo, diagram, and final composition match. The six-state local PPTX passes ZIP integrity; it contains six slide parts and six notes parts, all with 9 pt note text. Focused review passes; Batch 2 remains unaccepted. Continue at output 209 / WIP page 91 / Fall page 14 / Keynote slide 14. Output 298's exact-revision discrepancy, full-deck review, map/order validation, and acceptance remain open.

## Round 177 — Input Space slide 12, outputs 198–202

Round 177 expanded the existing native source slide `p52` into five ordered static build states by duplicating it four times, then applying native content and typography repairs to the same full WIP. The [five-row review map](final-batches/batch-02-round177-slide12-review.csv), [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv), and tracked [native repair generator](repair_batch02_round177_slide12_native.py) preserve source/build IDs, output/WIP positions, repairs, native readback, and PDF evidence.

Outputs 198–202 show Test Set 1, OR 1, Test Set 2, OR 2, then Test Set 3 in order. All five progressive states retain editable text, groups, table, diagram, separators, and example blocks. Import-specific typography repair restores Source Sans Pro, 34 pt body text, bold “Step 2:”, and the source-matched line break in the nested second bullet by setting its right indent to 24 pt. Native readback confirms all five speaker-note bodies are 9 pt.

The fresh Google PDF at the Round 177 checkpoint had 197 pages. Output pages 80–84 were rendered at 150 dpi and compared with exact Fall PDF page 12. State order, emphasis, line wrapping, table, partition diagram, and progressive example blocks match. Focused review passed; Rounds 183–184 have since passed focused review; the current pointer is output 232 / WIP page 114 / Fall PDF page 20 / Keynote slide 20. Output 298's exact-revision source discrepancy, remaining full-deck sweep, map/order validation, and acceptance remain open.

## Round 176 — Input Space slide 11, outputs 180–197

Round 176 converted Keynote slide 11 / exact Fall PDF page 11 into eighteen
ordered static states in the existing full native WIP. It duplicated source
slide `p51` seventeen times and retained `p51` as the final state. The [tracked
request generator](repair_batch02_round176_slide11_native.py) emits separate
duplicate, reorder, and content request phases; no Drive calls are embedded.
The [18-row review map](final-batches/batch-02-round176-slide11-review.csv)
and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv)
record the mapping and evidence.

Outputs 180–184 show the function callout and expand the editable table from
one through four columns. Output 185 adds the partition-sketch group. Outputs
186–197 reveal the twelve mapped example shapes in Keynote chunk order. Native
readback at revision `YnP7LB4fUxeo2g` confirms 193 slides, outputs 180–197 at
positions 62–79, and source slide `p52` next. The callout, text, table,
partition drawing, and portrait are native/editable; no image fallback was
added. Native notes readback confirms 9 pt text on generated output 180 and
retained output 197.

The fresh Google PDF has 193 pages, 7,357,088 bytes, SHA256
`d1bdcfec5a6ad78bb08717cf55fc88a5cba1c4c10089816eee7f8321c0cceecd`.
Pages 62–79 were rendered at 150 dpi and inspected across three contact sheets
against the exact Fall page and decoded build order. State content, layout,
and sequence match; Google renders the editable bullets slightly smaller than
the source. This minor import difference is recorded. Focused review passes,
but Batch 2 remains active and unaccepted. Round 180 has since passed focused
review; continue at output 212 / WIP page 94 / Fall page 16 / Keynote slide 16.
Output 298's source reference, the
remaining full-deck visual sweep, final map/order validation, and acceptance
remain open.


## Round 180 — Input Space slide 15, outputs 210–211 (focused review passed)

Round 180 duplicated native source slide `p55`, inserted clone `r179o210` before retained `p55`, and removed the second red diagonal from the clone. The inserted order is output 210 / WIP page 92 / `r179o210`, followed by output 211 / WIP page 93 / `p55`. The live WIP has 203 ordered slides at revision `9LYIMh9mkhQ_LA`. The tracked [Round 180 generator](repair_batch02_round179_slide15_builds.py) contains duplicate, reorder, first-state cleanup, crop repair, and explicit image-recreation phases.

The fresh 203-page Google PDF is 7,286,508 bytes, SHA256 `841c1fde524ffa5e0a2e6d5a80aa7475008ef6db10d926c05ec7b5c789cb9ca1`. WIP pages 92–93 and exact Fall PDF page 15 were rendered at 150 dpi. Both output states follow decoded Keynote order and pass focused visual comparison. The repair sets editable example/member labels to 22 pt, widens the first table column with proportional reductions to the remaining columns, and widens/repositions the null box. On output 211, `replaceImage` rendered the source photo too small despite matching transform readback. Deleting and recreating only the photo as native image `p55_photo_repaired_r180` with explicit 2,480,699 × 3,404,881 EMU size and position `(2,551, 6,347,880)`, then sending it behind the other objects, fixed the render. All surrounding text, table, labels, and diagram remain editable; no full-slide fallback was used. The source photo crop comes from exact Fall PDF page 15 and is under ignored `out/.build/batch-02/round180-slide15/`. The two-row [Round 180 review map](final-batches/batch-02-round180-slide15-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record source/build mapping, native IDs, repairs, and evidence. Focused review passes; Batch 2 remains unaccepted. This is historical evidence; the current queue continues at output 217 / WIP page 99 / Fall page 17 / Keynote slide 17.
## Round 181 — Input Space slide 16, outputs 212–216 (focused review passed)

The tracked [native request generator](repair_batch02_round181_slide16_native.py) expands source slide `p56` into five ordered static states. Outputs 212–215 reveal the four body paragraphs cumulatively; output 216 adds the Key Idea callout. Both editable callout objects were removed from states 1–4 to prevent a blank panel overlay. Source Sans Pro 36 pt was restored on the final callout while preserving its bold and color runs. The body, table, diagram, photograph, and final callout remain native/editable. All five speaker notes read back at 9 pt.

The same root WIP now has 207 ordered slides at revision `kRk3MWmi36SvVQ`; outputs 212–216 occupy WIP pages 94–98 as `r181o212`–`r181o215` and `p56`. The fresh Google PDF has 207 pages, 7,295,821 bytes, SHA256 `6ad75b1c52854c67d0f3057149ead9d660661bd987ef612cd0cb6a5a70232711`. All five pages were rendered at 150 dpi and compared with exact Fall PDF page 16. Cumulative reveal order and final callout line breaks match. The [five-row review map](final-batches/batch-02-round181-slide16-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) preserve mapping and evidence. Batch 2 remains unaccepted. This was the active pointer at Round 181; Rounds 182–185 have since passed focused review. The current pointer is output 233 / WIP page 115 / Fall page 21 / Input Space Keynote slide 21.


## Round 182 — Input Space slide 17, outputs 217–224 (focused review passed)

The tracked [native request generator](repair_batch02_round182_slide17_native.py) expands Keynote slide 17 / exact Fall PDF page 17 into eight ordered static states in the same native WIP. It duplicates `p57` seven times and retains `p57` as the final state. Outputs 217–224 occupy WIP pages 99–106 as `r182o217`–`r182o223` and `p57`. State 1 has the portrait; state 2 adds the code signature; states 3–7 progressively reveal table columns 1–5; state 8 reveals the Key Idea text. Native readback confirms the source picture, text and table remain editable and all eight notes read back at 9 pt.

The decoded Keynote build crosswalk shows only the portrait, code, table, and Key Idea text as animated targets. The pale-blue Key Idea panel is a static source object, so it remains visible in states 1–7 and overlaps body text. Preserve and record this source layering instead of inventing a background build. The final state was compared against exact Fall PDF page 17 (SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The fresh Google PDF has 214 pages, 7,313,279 bytes, SHA256 `e9eacb3573628556a998a3d126add3ead348ea4ef515c8be8ae7d4ae533cfe04`; pages 99–106 were inspected at 150 dpi. The [eight-row review map](final-batches/batch-02-round182-slide17-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record state mapping, native readback, visual evidence, and the source-layering exception. Batch 2 remains active and unaccepted. Rounds 183–185 have since passed; continue at output 233 / WIP page 115 / Fall page 21 / Keynote slide 21.

## Round 184 — Input Space slide 19, outputs 226–231 (focused review passed)

Round 184 expanded the same project-root WIP from 214 to 219 slides. The tracked [native generator](repair_batch02_inputspace_slide19_native.py) duplicated `p59` five times and retained it as the final state. Outputs 226–231 are at WIP pages 108–113 as `r184o226`–`r184o230` and `p59`, at final revision `hvyZ-ixAgCRxNg`. The [six-row review map](final-batches/batch-02-round184-slide19-review.csv) and [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv) record every build chunk, output, native ID, page position, note, repair, and review result.

The six cumulative paragraph states retain editable title/body/code/formula and the static 3×4 table with all 12 values. Native readback confirms all notes are 9 pt. The word `predicate` now preserves the source purple and bold styling. Source PDF page 19 was rendered to SVG to read exact table stroke widths: outer frame 6 pt blue, header-bottom and first-column divider 3 pt black, other inner vertical dividers 2 pt, and body-row separator 1 pt. Table-border requests must target each inner edge explicitly: a `RIGHT` update over multiple columns changes only the range's outside right edge, so issue distinct one-column requests for each interior vertical line.

During text trimming, Google rejected an attempted end index of 273 because it reserves the final paragraph terminator and the text length is 272. The rejected batch made no partial changes; use 272. Trimming also left an inherited empty bullet on some terminal paragraphs. Applying `deleteParagraphBullets` to each blank terminal paragraph removed the markers. Read back partial states after every trim and verify that no empty bullet remains.

The connected export helper saved the complete 219-page Google PDF (7,324,246 bytes, SHA256 `03b70bb368dc5eda7530a97f9dbb4407451ac4916cc93278cdd61ccace27fdc2`) but its whole-deck raster stopped at page 47. The PDF remained valid; pages 108–113 were rendered directly at 150 dpi. Their cumulative text follows the decoded Keynote build sequence. Output 231/page 113 matches exact Fall PDF page 19 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`), including the bold emphasis and table separators. No slide-specific exception remains; full-deck visual review is open.

## Round 185 — Input Space slide 20, output 232 (focused review passed)

Round 185 repaired existing native slide `p60` at WIP page 114 without changing the 219-slide order. The tracked [native request generator](repair_batch02_inputspace_slide20_native.py) restores Source Sans Pro on title/body/tree labels, reapplies bold emphasis after the font-family updates, and widens the four tree-label boxes around their centers. The Google import had dropped all seven source arrowheads and straightened the rightmost custom curve. Six branches are now native editable straight lines; the shallow Bézier branch is reproduced with 24 editable line segments sampled from the exact Fall PDF SVG path, with an arrowhead on the first segment. The former Google preset curve is deleted, and the seven imported custom strokes are hidden using `NOT_RENDERED` so they remain recoverable. Native readback confirms 55 page elements, the 24 segment lines, 2 pt black strokes, the source arrow location, and the 9 pt speaker note.

The first attempted line-replacement batch was atomically rejected because the six existing straight-line IDs were reused. A new native slide read confirmed no partial changes and the revision was unchanged; the next batch deleted only the old preset curve and created the 24 missing segments. When a Google `batchUpdate` fails on duplicate IDs, reread the live slide and revision, then narrow the next request set to only missing or changed objects.

The fresh Google PDF has 219 pages, 7,325,431 bytes, SHA256 `9dd2b311da8615aeb05a42383fa31422e875686b9143a6f4c46a963be8848bd1`. WIP page 114 was rendered at 150 dpi and compared with exact Fall PDF page 20 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). Text, formulas, labels, branch arrows, and the source curve match; no page-specific exception remains. See the [one-row review map](final-batches/batch-02-round185-slide20-review.csv) and updated [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). Batch 2 remains unaccepted; continue at output 233 / WIP page 115 / Fall page 21 / Input Space Keynote slide 21.

## Round 183 — Input Space slide 18, output 225 (focused review passed)

Output 225 is the single static All-at-Once state for `04-408st-input-space-partitioning.key`, Keynote slide 18 / exact Fall PDF page 18. The source build marker/chunk count is one; no additional static state is meaningful. In the same project-root WIP (`CS408 Batch 2 - WIP - needs fixes`), native slide `p58` remains WIP position 107 followed by `p59` at 108. The deck still has 214 ordered slides; its post-write revision is `jbJBIpCEWQEBuQ`.

The tracked [native repair generator](repair_batch02_inputspace_slide18_native.py) applied 72 revision-guarded style/layout requests. It restores Source Sans Pro on the title, body, and banner; the banner is 30 pt bold white with centered/middle content and source-matched shear/position. Existing code remains Source Code Pro 25 pt. The editable 4×5 table contains all 20 values in source order; cell text uses Source Sans Pro, centered paragraphs, the original bold heading/row labels, and MIDDLE cell alignment. Native readback confirms the notes text and newline are 9 pt.

The current portrait object `p58_source_portrait` already matched the exact Fall crop, so it was deliberately preserved and the write omitted all image operations. The fresh Google PDF has 214 pages, 7,313,211 bytes, SHA256 `02cc75a406f3760e07e66fdadf2589e74a09e963f0a8f14d31300a1c59c23926`. Page 107 was rendered at 150 dpi and compared with exact Fall PDF page 18 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`); title/body wraps, emphasis, code bubble, banner, table, and crop match. The focused review passed with no slide-specific exception. Evidence is in the [one-row review map](final-batches/batch-02-round183-slide18-review.csv), the [356-row map](final-batches/batch-02-expanded-slide-map.csv), and ignored renders under `out/.build/batch-02/round183-slide18/`. Batch 2 remains unaccepted; Round 185 has since passed, and the current pointer is output 233 / WIP page 115 / Fall page 21 / Keynote slide 21.

