# Final 16-batch boundaries

**Updated:** 2026-11-30
**Status:** The 16 conceptual boundaries remain fixed. Batch 1 was accepted on
2026-11-29. Its same native Google Slides deck remains in the shared Drive
root, titled `CS408 Batch 1 - accepted - 272 slides (Round 57)`, with 272
slides at revision `LKa7qE7SnaYQHQ`. Output 29 / schedule object `p26` is
unchanged after the user confirmed it is fine. The latest Google PDF has 272
pages, is 8,082,562 bytes, and has SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. Round
56b inspected every mapped page in 34 contact sheets. Rounds 54–56 repaired
outputs 224–225, 240–246, and 165 and adjusted title fit across outputs
166–192. No new visual defect was identified in the full sweep. The updated
[272-row review record](final-batches/batch-01-round56b-full-page-review.csv)
and [source/build map](final-batches/batch-01-round39-expanded-map.csv) preserve
page outcomes and provenance. The [Batch 1 acceptance record](final-batches/batch-01-acceptance.md)
records the passed gate. Batch 2 is active; continue through Batch 16 in order.
Do not abandon the project because an individual source, approval, or operation
is delayed. No reason is a good reason to stop before all 16 batches pass
acceptance; keep advancing independent work and resume the delayed dependency.
Batch 2 remains active and unaccepted; see the [current diagnostic](final-batches/batch-02-diagnostic.md)
and the [Round 147 review map](final-batches/batch-02-round147-slide34-review.csv) plus [current conversion notes](SLIDE_CONVERSION.md).
See the [Round 54–58 runbook](SLIDE_CONVERSION.md#round-54--faulterror-page-69-body-alignment)
and [Batch 1 diagnostic](final-batches/batch-01-diagnostic.md).

## Current conversion checkpoint — 2026-11-30 18:40 Indianapolis (Round 151 slide 37 review)

Batch 1 is accepted; Batch 2 is active and unaccepted. Its same root WIP now
has 123 slides at revision `mFFs3B0UYqh35w`. The fresh Round 151 Google PDF has
123 pages, 6,796,125 bytes, SHA256
`21a0e215355c7d6338bbf9cb6bbfdf5fdc946a7ab73c97029d7c29a9b81cef6a`. Outputs
295–297 are ordered at positions 104–106 after the ten states at 94–103;
outputs 298 and 299 follow at positions 107 and 108. The 356-row map has 123
slides in the WIP and 233 remaining to integrate. Round 150 resized the
editable poster at WIP page 84; its fresh Google page matches exact Fall PDF
page 32. Round 151 repaired output 299 / page 108 against exact Fall page 37:
Source Sans Pro title/body and seven editable bullet circles match; native note
placeholder is 9 pt. Duplicated-state note verification and full source
comparison remain open. Output 298 / WIP page 107 retains four Keynote example
values absent from Fall PDF page 36; a complete exact-revision export is
requested in `MANUALLYCONVERT.md`. See the [current diagnostic]
(final-batches/batch-02-diagnostic.md), [R148 review map]
(final-batches/batch-02-round148-slide35-review.csv), [R149 review map]
(final-batches/batch-02-round149-slide36-review.csv), [R150 poster review]
(final-batches/batch-02-round150-poster-review.csv), [R151 page review]
(final-batches/batch-02-round151-slide37-review.csv), and [PLAN.md](../PLAN.md).
The 16 boundaries below remain fixed.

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
- Continue through all 16 batches in order until every batch passes its full
  acceptance gate. A delayed source, approval, or operation is a follow-up
  task; keep advancing independent work and resume that dependency when ready.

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
