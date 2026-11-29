# Final 16-batch boundaries

**Updated:** 2026-11-29
**Status:** The 16 conceptual boundaries remain fixed. Batch 1 is active and
unaccepted. Its single native WIP is in the shared Drive root with 272 slides
at revision `7O2Fd3sWfHQUYA`; native readback confirms the final order. The
user-owned schedule object `p26` remains at output 29 and must stay unchanged.
Round 53 repaired and focused-reviewed outputs 210–216 by filtering exact
Fall PDF page 65 vector layers in decoded Keynote order, preserving the
overlapping static diagram strokes. Their native titles remain editable. The
fresh 272-page Google PDF is 7,959,011 bytes, SHA256
`82e17f3d9b483814bd691242279222263dae879b3def427eb199e0c5447d996c`; outputs
209–217 were inspected at 120 dpi. The export helper timed out after rendering
137 pages, but the saved PDF is intact and affected pages were rendered
directly from it. Full-deck review remains open. Round 51's prior PDF is
historical. See the [Round 53 review](SLIDE_CONVERSION.md#round-53--fault-error-page-65-vector-layer-repair).
High-resolution follow-up confirms the repairs at outputs 35 (arrows), 64–71
(diagram arrows, labels, and stray off-slide paths), 97 (figures inside the
thought bubble), and 130 (single exact-source image); output 131 still matches
its source, and output 72's final diagram matches the source. The full-page
comparison and earlier repairs on outputs 2, 30, 58, and 59 and removal of
276 empty bullets across 132 slides remain confirmed. Follow-up remains open
for outputs 240–246 and 166–192, plus the final post-repair full-deck sweep;
Batch 1 is not accepted. See the [Round 51 review](SLIDE_CONVERSION.md#round-51--introduction-page-26-build-sequence-and-arrow-repair),
[Round 52 review](SLIDE_CONVERSION.md#round-52--fault-error-page-65-build-mask-review),
and [Round 53 review](SLIDE_CONVERSION.md#round-53--fault-error-page-65-vector-layer-repair).
Round 43 added all 130 mapped build states and 617 phase-one edits; all 52
build-bearing slides are classified. The original 142 slides have verified 9
pt notes; native note metadata for all 272 slides is now verified: full native
readback found 689 runs at 9 pt and 411 blank-note anchors, recorded per
slide in
[the audit CSV](final-batches/batch-01-round45-native-note-audit.csv).
Source/map alignment means matching
each native slide to its source page/build row; this fixes provenance, not
visible defects, so it is not counted as visual repair. Do not start Batch 2
until Batch 1 passes acceptance.

## Fixed rules

- Follow the completed source-selection decisions in the
  [57-deck audit](source-deck-topic-audit.csv) and
  [older-topic audit](older-topic-selection-audit.csv). Do not repeat the
  full selection analysis.
- Use complete Fall sources wherever Fall covers a topic. Include the six
  selected older-only units as complete units: Concurrency Testing Lab
  Introduction, Verified Distributed Systems, Semantic/Latent
  Concurrency-Bug Detection, Record and Replay, Deterministic Execution, and
  Static Testing Tools.
- Preserve original order inside every source deck and topic. A batch
  boundary may fall only between complete source decks and topics. Counts
  may vary to preserve those boundaries.
- The user requires one divider slide before each original source deck in
  every final batch, including the first deck in that batch. Use a full-slide,
  solid pale-yellow background (`#FFF2CC`), with centered editable Arial text:
  exact source filename at 24 pt bold, then the following topic at 28 pt
  regular. Record it as a generated row in the batch map; do not count it as a
  source slide or animation state. The builder must give generated text boxes
  explicit DrawingML rectangle geometry so Google Slides preserves them on
  import.
- Expand meaningful builds into ordered static slides after their source
  deck divider. Map every output slide to its source file, source slide, and
  build state. Do not combine or split a source deck to meet an equal-size or
  file-size target.
- Set speaker-note text to 9 pt on every slide, including slides without
  authored notes. Preserve existing note wording. The builder adds an
  editable notes page with an ordinary-space run to each empty note body and
  applies 9 pt styling. Confirm by native text readback; do not inspect notes
  visually.
- Week labels follow the actual Fall 2026 syllabus in syllabus/syllabus.tex.
  Week 12 includes a Midterm 2 review, but no selected current Fall slide deck
  for that review was found; the older March review remains comparison-only
  under the existing audit. Week 15 schedules Floyd/Dafny, but the selected
  deck inventory has no verified current slide master for that lecture. Do
  not substitute the distinct older Verified Distributed Systems deck for
  Floyd/Dafny. Record and reconcile any newly verified exact source before
  its sequence is finalized.
- These are 16 contiguous conceptual upload groups, not equal slide-count
  partitions. Batches 13 and 14 keep the Fall concurrency lectures and
  complete older supplemental topics adjacent without splitting a topic.

## Ordered outline

| Batch | Syllabus placement | Complete topics |
| ---: | --- | --- |
| 01 | Week 1 | Introduction and administrivia; Faults, Errors, and Failures. |
| 02 | Week 2 | Unit/Integration Testing and RIPR; Black-box Test Design and Input Space Partitioning. |
| 03 | Week 3 | Control-Flow Graphs and Program Paths; Graph-Based Coverage. |
| 04 | Week 4 | Data-Flow Coverage. |
| 05 | Week 4 | Logic Coverage; Active Clause Coverage. Keep the full topic sequence intact. |
| 06 | Week 5 | Mutation Testing; Randomized/Property-Based Testing. |
| 07 | Week 6 | Test-Case Minimization and Delta Debugging; Introduction to Fuzzing; Greybox Fuzzing. Keep each complete topic and deck in the syllabus sequence. |
| 08 | Week 7 | Greybox Fuzzing II and Fall Midterm 1 Review. Use the complete Fall review source; the older March review is comparison material under the existing audit. |
| 09 | Week 8 | Regression Testing and Test Selection/Prioritization. Use the complete Fall source. |
| 10 | Week 9 | Symbolic Execution; Concolic and Dynamic Symbolic Execution. Keep both complete topics in syllabus order. |
| 11 | Week 10 | Test Oracles. |
| 12 | Week 11 | Current Fall Bug Reports and Triage; Testing AI Systems / Machine Learning. Keep the topics separate with source-deck dividers. Repair stale dated announcements in the complete Bug Reports source using current course materials. |
| 13 | Week 12 | Fall Concurrency I and the adjacent complete older-only units Concurrency Testing Lab Introduction, Semantic/Latent Concurrency-Bug Detection, and Verified Distributed Systems. Keep every topic and deck distinct and complete. |
| 14 | Week 12 | Fall Concurrency II; complete older-only Record and Replay and Deterministic Execution units. Keep each topic and deck whole. |
| 15 | Weeks 13–15 | Fall Static Analysis I/II; the complete older-only Static Testing Tools survey as its own topic. Repair obsolete admin text in the older deck. The syllabus-only Floyd/Dafny lecture has no verified current slide master in the selected inventory. |
| 16 | Week 16 | Latest selected Fall Final Review source. Repair stale Spring exam and homework announcements before final integration. |

This outline follows the existing selection audit; it is not a new content
selection decision. The syllabus-only Week 12 exam and any topic without a
selected slide master do not create empty or invented slide decks. Where a
topic has no matching full-deck PDF, record the actual source and best
available reference in that batch's detailed map before conversion.
MANUALLYCONVERT.md remains the last-resort list for user-created reference
PDFs.

## Batch acceptance record

For each numbered group, record or link its source/build map, final native
Google Slides URL, native readback, Google-rendered PDF, full-page review,
repair record, and acceptance date. A group is not complete until the map
includes every original source deck, every generated divider, every
meaningful build state, and every final output slide, and the Google PDF has
been reviewed page by page against the best available exact-revision source.
