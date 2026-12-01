# Final 16-batch boundaries

**Updated:** 2026-12-01 13:45 Indianapolis time (Round 174 documentation coherence pass)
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

## Current conversion checkpoint — 2026-12-01 13:38 Indianapolis (Round 174)

Batch 1 is accepted; Batch 2 remains active and unaccepted. The same full-size native WIP is in the project root as [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 176 slides at revision `NWh5i7q4plPKTQ`. Its fresh Round 174 Google PDF has 176 pages, 7,269,165 bytes, SHA256 `16363e78397d6640eb2193c48e4a22e3d331044c933a985af7d4d8dcb33a77c7`. The complete 356-row map has outputs through 178 integrated; 178 planned outputs remain.

Rounds 170–173 reviewed outputs 162–169. Round 174 integrated outputs 170–178 / WIP pages 52–60 as nine ordered states for Input Space Keynote slide 9. Text, callouts, and native line arrows remain editable; partial states have no empty trailing bullets. All 176 slide notes pass the 9 pt audit. Pages 52–60 were inspected at 150 dpi against exact Fall page 9 and the Round 112 pilot. The solid editable arrows approximate the source's textured hand-drawn strokes; this visible difference is recorded. See the [R174 review map](final-batches/batch-02-round174-slide09-review.csv), [native generator](repair_batch02_round174_slide09_native.py), [conversion runbook](SLIDE_CONVERSION.md#round-174--input-space-page-9-outputs-170-178), and [active diagnostic](final-batches/batch-02-diagnostic.md).

Continue at output 179 / WIP page 61 / Fall PDF page 10 / Keynote slide 10. The output 298 / WIP page 107 / Fall page 36 discrepancy still needs a complete exact-revision source export. The previous output-357 pointer was invalid: the selected Fall PDF ends at page 52, the selected Keynote has 57 nodes (five skipped), and the map ends at output 356. Full-deck review, map/order validation, exception logging, and Batch 2 acceptance remain open. Do not begin Batch 3 until Batch 2 passes its complete gate.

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
