# Final 16-batch boundaries

**Updated:** 2026-12-02 08:43 Indianapolis time (America/Indiana/Indianapolis), Round 234 repair prepared; 16 conceptual boundaries remain unchanged.
Batch 1 is accepted; Batch 2 remains active and unaccepted. A project-root listing and scoped Drive search find the same WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0z-T-y_MYTO2dHB3e0Kx85yBs/edit), updated at 07:59 Indianapolis time. Direct Drive metadata, native Slides, raw fetch, PDF export, revision-history, and targeted writer-share calls return HTTP 404 for the WIP; Batch 1 and the authorized R98 Pilot read successfully. The connected account is `purduegcecloud@gmail.com`; verify its Editor access to this specific WIP before any write. The last verified native state is 250 ordered slides at revision `84kxTfYwAIxq_w`; the 356-output map has 106 missing outputs. Round 236 confirmed that Google PDF page 8 is p4 / output 9, although it visually resembles the absent static source slide 3 / output 8. Round 237 rebuilt the ignored local 356-slide candidate with output 8 in position 8 and verified all notes at 9 pt; the WIP is unchanged. Round 232 outputs 3–7 passed review against exact Fall PDF page 2. Round 233 added outputs 10–17 and exported 250 pages (7,945,372 bytes, SHA256 `a007efc7788bd553da58f4d677480796fe374d6169cf53c56e8bc586e8b4896c`). Focused review found malformed diagram paths at WIP page 17/output 18; outputs 8 and 19 remain absent. Repair the same deck after native readback returns, then re-export and inspect pages 8–18 against exact Fall PDF pages 3–5. No approval is pending. See the [Round 236 source slide 3 mapping review](final-batches/batch-02-round236-slide03-review.csv), [Round 237 local candidate evidence](final-batches/batch-02-round237-output08-local-candidate.csv), [Round 233 review](final-batches/batch-02-round233-test-anatomy-build-review.csv), [diagnostic](final-batches/batch-02-diagnostic.md), and [plan](../PLAN.md).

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

## Persistent project continuity rule

**I WILL NEVER STOP:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
