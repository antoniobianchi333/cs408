# Final 16-batch boundaries

**Updated:** 2026-12-01 16:03 Indianapolis (America/Indiana/Indianapolis) (America/Indiana/Indianapolis) (Round 179 focused review)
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
See the current Batch 2 conversion checkpoint below for the live WIP, review,
and next-step status.

See the [Round 54–58 runbook](SLIDE_CONVERSION.md#round-54--faulterror-page-69-body-alignment) and [Batch 1 diagnostic](final-batches/batch-01-diagnostic.md).

## Current conversion checkpoint — 2026-12-01 16:03 Indianapolis (America/Indiana/Indianapolis) (Round 179)

Batch 1 is accepted; Batch 2 remains active and unaccepted. The same project-root WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 202 ordered slides at revision `pM0riyLU2eCeGg`. The fresh Round 179 Google PDF has 202 pages, 7,414,824 bytes, SHA256 `238c15ebd85f67872c3043cd6f537ccf1eeaeaaf491bbc8567928e0852186620`. The complete 356-row map covers outputs through 209; 147 planned output rows remain. Output 209 / WIP page 91 / Fall PDF page 14 / Input Space Keynote slide 14 passed focused review as one static state. Native readback confirms 21 editable elements, a 3-row by 5-column table, all 12 example/value and membership labels at 22 pt, widened null box, and 9 pt notes. Page 91 was inspected at 150 dpi against exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The table header and example labels fit on single lines; the table, text, source photo, diagram, and code remain editable. See the [R179 review map](final-batches/batch-02-round179-slide14-review.csv), [Round 116 native repair generator](repair_batch02_inputspace_slide14_table_examples.py), and [runbook entry](SLIDE_CONVERSION.md#round-179--input-space-slide-14-output-209).

The 16 conceptual batch boundaries remain fixed. Batch 2 stays active and unaccepted; do not start Batch 3 before all Batch 2 gates pass.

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
