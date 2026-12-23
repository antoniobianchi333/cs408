# Project goal — complete all selected CS 408 slides

**THE MOST IMPORTANT THING IS TO KEEP WORKING UNTIL ALL 2,000+ SELECTED SLIDES
ARE CONVERTED, UPLOADED, AND TESTED. DO NOT STOP AT PLANNING, DOCUMENTATION,
PILOTS, A PARTIAL BATCH, OR A SUCCESSFUL IMPORT.**

**NEVER PAUSE OR STOP THIS ACTIVE GOAL. Keep it active and continue working
through all 16 batches until every batch is uploaded, visually verified, and
accepted. A delay or blocker means continue independent work and return to the
dependent task when possible; it is never a reason to pause or stop the goal.**

**I WILL NOT VOLUNTARILY PAUSE OR ABANDON THIS GOAL. Continue Batch 2 from its
current checkpoint, then complete all remaining batches in order.**

Convert every slide in the final reconciled course set to editable native Google
Slides wherever practical, then verify the uploaded result. The project is
complete only when all 16 conceptual batches are accepted under the checks
below.

## Final content and batch rules

- Use the completed content decisions in
  [`out/combined/source-deck-topic-audit.csv`](out/combined/source-deck-topic-audit.csv)
  and [`out/combined/older-topic-selection-audit.csv`](out/combined/older-topic-selection-audit.csv).
  Use Fall 2026 material wherever Fall covers a topic. Add only the six
  selected complete older-only topics; do not redo the source-selection audit.
- Follow [`out/combined/BATCH_BOUNDARIES.md`](out/combined/BATCH_BOUNDARIES.md).
  Keep every original slide deck, topic, and meaningful animation sequence
  whole and in order. The 16 batches are conceptual lecture-week groups, not
  equal slide counts. Never split a deck or topic to meet a page or file-size
  target.
- Convert meaningful builds into ordered, animation-free static slides and
  map every output slide to its source deck, source slide, and build state.
- Add one editable divider before every original source deck. Use a full-slide
  solid pale-yellow `#FFF2CC` background, the exact source filename centered
  in 24 pt bold Arial, and the following topic centered in 28 pt regular Arial.
  Use explicit DrawingML rectangle geometry for both text boxes and include a
  separate generated row in the map.
- Prefer editable text, shapes, diagrams, and pictures. Fix font size, text-box
  geometry, alignment, and ordering before considering an image fallback.
  Flatten only an individual object or region when no reliable editable repair
  works; image-only repair is the last resort.

## Batch completion gate

Complete Batch 1 before starting Batch 2, then proceed in order through Batch
16. For each batch:

1. Map every source page, generated state, and divider.
2. Convert and repair the full conceptual group; retain editability wherever
   practical and remove animations by expanding meaningful states.
3. Validate local package order and content using the project scripts.
4. Upload the full working deck to the shared Google Drive project root,
   directly above `Pilots`, and name it `WIP - needs fixes` until accepted.
   Keep one working native Google Slides deck per active batch and repair it
   in place. Use Drive `Pilots` only for small isolated test decks.
5. Read back native slide order and relevant objects, export the Google PDF,
   and inspect every page against the best available exact-revision source.
6. Record repairs, remaining exceptions, source/build maps, native deck link,
   PDF evidence, and acceptance date in the batch record and runbook.
7. Rename the WIP as accepted only after every check passes. Then begin the
   next batch.

## Operating rules

### Absolute file-retention rule

**Never delete, trash, unlink, or otherwise remove any local or Google Drive
project file unless the user explicitly requests a cleanup and then separately
approves the exact full-path cleanup list.** Before deletion, create and present
the exact path list and wait for explicit approval of those listed paths. A
cleanup request without approval of the list, an earlier cleanup approval, or
the file appearing temporary, failed, duplicate, obsolete, or superseded is
not authorization. Delete only the approved listed files during that cleanup;
preserve every other file. This applies to generated and intermediate files as
well as source files. Do not delete files as part of ordinary slide repair,
documentation, conversion, or upload work.

- Pace Google Drive calls serially, leaving at least 5.5 seconds between calls.
  Use the connected Drive and Slides tools. **Never use `curl` or another shell
  or network downloader for Drive files or signed references.** Follow the
  no-curl export recipe in
  [`out/combined/GOOGLE_DRIVE_ACCESS.md`](out/combined/GOOGLE_DRIVE_ACCESS.md).
- Use exact source PDFs when available. Missing reference PDFs are a documented
  limitation; [`out/MANUALLYCONVERT.md`](out/MANUALLYCONVERT.md) is a
  last-resort list and is currently empty.
- Keep scripts, maps, manifests, and project documentation in Git. Keep
  rebuildable PPTX, PDFs, render PNGs, and temporary files under ignored
  `out/.build/`. Store large processed Google Slides decks in the shared Drive
  root; store small tests in `Pilots`.
- Keep [`out/PLAN.md`](out/PLAN.md) current with ordered next steps and time estimates;
  refresh it about hourly during sustained work and after major changes. Update
  the main [`README.md`](README.md) whenever project status or navigation
  changes. The main README must link all relevant project Markdown, scripts,
  maps, and artifact folders.
- Keep the live `STATUS` Google Doc in the project Drive root current about
  hourly and after major milestones. Its ordered fields are: approvals needed,
  code-usage percentages, current work and near-term plan, the complete
  `out/MANUALLYCONVERT.md`, and the complete `out/PLAN.md`. Before requesting
  any permission, first try to update `STATUS` with the exact blocked action
  and scope. If a real platform approval is still required, use that platform
  approval flow; do not substitute an ordinary chat request.
- Set speaker-note text to 9 pt on every slide in every batch, including slides
  with no authored notes. Preserve existing note text. For an empty note body,
  add one ordinary space as an invisible editable run and explicitly style it
  to 9 pt; this makes the setting survive Google Slides import. Verify note
  text-size metadata by native readback and never inspect notes visually.
- At the beginning of every new session, check which permissions are active.
  Ask only for a missing permission that is needed for the work: connected
  Google Drive access limited to the project folder and session-wide
  `libreoffice --headless` authorization, including conversions beyond PDF
  export. Before requesting any permission, first try to update `STATUS` with
  the exact blocked action and scope; use the actual platform approval flow
  when required, not an ordinary chat request. Do not ask again after the user
  grants it. Do not ask permission to commit or push; the user handles those
  actions.
- Work on the `spring+2027+bianchi` branch after verifying the actual checkout.
  The user handles staging, commits, and pushes. **Never commit or push unless
  the user explicitly tells you to.** Do not change Git remotes or config.
- Avoid adding dependencies when existing system tools and connected Drive
  tools suffice. A LibreOffice headless grant in an earlier session may not
  carry to another machine or session; follow the active session's permissions.

## Current starting point

The 57-deck content selection and the 16 batch boundaries are complete. Batch
1 is active and **not accepted**. Its 272-slide native Google WIP is at the
shared Drive root:

- [Batch 1 WIP deck](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit)
- [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md)
- [Current plan and estimates](out/PLAN.md)
- [Runbook and repair evidence through Round 47](out/combined/SLIDE_CONVERSION.md)
- [Current Drive state and access rules](out/combined/GOOGLE_DRIVE_ACCESS.md)

As of 2026-11-28, the same Batch 1 WIP contains all 272 planned slides in the
final candidate order at native revision `iFundVtnBZdjXg`. Round 47 exported
that revision to a current 272-page Google PDF (7,810,323 bytes, SHA256
`194c88d6041aa3c52823ffadd16cb3e25f80809a71ea4ad8d784237bd27f3ecf`). This
replaces the stale Round 34 export as visual-review evidence, but does not
accept Batch 1: confirmed visual defects and detailed follow-up remain open.
Round 43 added all 130 generated build states and applied 617 phase-one edits
to the existing WIP. Native readback found every planned slide ID exactly
once, including the repaired Introduction page 26 diagram on state 9/9. The
user-owned schedule slide object `p26` was not targeted and maps to final
candidate output 29.

All 52 build-bearing slides are classified: 37 expand into 198 cumulative
states and 15 remain one final static slide. The 272-row source/build map
covers every source page. Round 41's full native page-element reconciliation
recursively includes grouped text and native object IDs; it corrected 28
algorithmic mappings and two image-mask ties verified against exact source
pages. These 30 map alignments are not visual repairs and do not establish a
repaired-slide percentage. The only previously partial build group,
Introduction page 26, now includes state 9/9 after the image repair.

Small native pilots verified duplicate/child-ID mapping, grouped-object and
shape deletion, editable paragraph trimming, table-row deletion, image
replacement and creation with local sidecars, and slide-position updates.
They also established that `deleteText(ALL)` may leave an empty bullet marker,
and multi-slide moves must list IDs in their current order. The tracked
planner prepares one separate position request for each of the 272 final
slide IDs: 129 moves followed by 143 same-position no-ops. Round 44 sent a
same-position request for Pilot slide `p1` at index 0; Google accepted it.
Readback at revision `mwVhbcO6V10VyA` confirmed all 11 Pilot slide IDs stayed
in their original order. No-op positioning is verified for the full reorder.
A fresh WIP readback at revision `9XZgOPRlL04Qkg` contained 272 unique expected
IDs. The live-order dry-run planner validated the sequence and simulated the
final order, producing 129 moves and 143 no-ops; input SHA256:
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`. The
272-request order write completed at revision `iFundVtnBZdjXg`; native
readback exactly matches the planned final ID sequence. Schedule object `p26`
is at zero-based index 28 (candidate output 29); the reorder moved it without
changing its content. Round 46's full native metadata readback verified all
272 notes pages and speaker-note objects: all 689 runs are explicitly 9 pt,
with no other or unsized runs and 411 blank-note anchors. Notes were checked by
metadata only, never visually. The per-slide evidence is in
[`batch-01-round45-native-note-audit.csv`](out/combined/final-batches/batch-01-round45-native-note-audit.csv).
Round 47 compared all 272 Google-rendered pages against the mapped Fall
Introduction and Fault/Error PDFs using 34 contact sheets. It confirmed a
cover overlay defect (output 2), a wrapped title (output 30), a blank
screenshot slide (output 58), unexplained text on output 59, recurring empty
bullet markers, and missing or displaced diagram parts in the Introduction
page 26, Fault/Error page 65, and page 73 build sequences. The Modeling
Computations title also wraps across outputs 166–192. The schedule object
`p26`, now output 29, remains user-owned and must not be edited. The page-level
repair count is not yet established; the PDF and checksum are recorded in the
[Round 47 runbook entry](out/combined/SLIDE_CONVERSION.md#round-47--full-wip-google-export-and-visual-scan).
Batch 1 still needs confirmed repairs, a post-repair export and review, the
exception record, and acceptance. Do not start Batch 2 yet.

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
