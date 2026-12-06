# Final 16-batch boundaries

**Boundary status — 2026-12-05 20:26 EST Indianapolis time:** Batch 1 is accepted. Batch 2 remains active and unaccepted: the 356-slide native order and all 1,441 speaker-note runs at 9 pt pass. Local PPTX package validation remains open; direct export and the R442 raw fetch with inline bytes both returned 403. Three focused Drive searches found repair/validation pilots, not an exact combined-layout source export for output 298. Its examples match build chunk 2021847 and its current WIP render has no clipping or overlap, but the exact populated-table-plus-examples source layout remains unverified; keep the root WIP unrenamed. Later-batch work continues without waiting for Keynote while acceptance stays in numerical order. The assembled 91-slide candidate remains a pilot with widespread clipping/overlap. GBC pilot v13 is at native revision xQWuTOYVy6QoZA; the latest API PDF is 62 pages, 621,323 bytes, SHA256 926a3de3b4f091f8df3fd04f185e852acc2d6fc434d0b9bfbedfbfa5a2744fb4. Pages 39–48 use 80 pt Source Sans Pro titles; native readback and paired 100 dpi review confirm the source title/card overlap, without clipping. Page 38 received the same source-font repair and review. CFG pilot v29 is a separate 27-slide test deck at revision zz3xbmRTYvSXcA; its page 2 labels now match source PDF text-box widths within 0.8 pt or less, but the source hollow-outline effect remains an approximation and the pilot is not integrated. Batch 3 source/build reconciliation, repair integration, remaining-page review, and acceptance remain open. Slide reads, edits, thumbnails, and exports use connected APIs only; never use curl or another shell/network downloader. GOAL.md remains unchanged.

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
- After a batch passes every acceptance gate and an independent final double-check, rename its final Drive deck to the canonical batch name. Keep WIP and pilot deck titles unchanged while repairs or reviews remain open.
- These are 16 contiguous conceptual upload groups, not equal slide-count
  partitions. Batches 13 and 14 keep the Fall concurrency lectures and
  complete older supplemental topics adjacent without splitting a topic.
- Continue through all 16 batches in order until every batch passes its full
  acceptance gate. A delayed source, approval, or operation is a follow-up
  task; keep advancing independent work and resume that dependency when ready.
  Per the user's 2026-12-04 direction, later-batch local preparation may
  proceed while Batch 2's exact Keynote-app PDF remains unavailable; do not
  mark the missing source comparison as passed, and retain numbered acceptance
  order.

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

## Persistent project continuity rule

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
