# Batch 4 acceptance record

**Accepted:** 2026-12-09 (Indianapolis time), after Round 09 independent review.  
**Drive deck:** [CS408 Batch 4 - accepted - 44 slides (Round 09)](https://docs.google.com/presentation/d/100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw/edit)  
**Drive ID:** `100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw`  
**Slides API revision at acceptance:** `S5XiTW1_UhOf9g`

**Historical project-sync snapshot — 2026-12-11 22:33 EST (America/Indiana/Indianapolis):** This recorded the then-current batch lineup only; it does not change Batch 4's acceptance evidence. For current batch statuses, see the [top-level README](../../../README.md#current-project-status) and [Drive inventory](../GOOGLE_DRIVE_ACCESS.md#verified-16-batch-drive-inventory).

## Source and state coverage

The source-selection crosswalk identifies `slides/f26-pdfs/07-408st-data-flow.pdf` as the complete Fall 2026 Data-Flow source. Its 43 ordered pages map one-to-one to outputs 2–44. Output 1 is the separate editable divider. All source pages appear exactly once and in order. The PDF contains visible stepwise frames, including the CFG-annotation sequence on pages 11–17; every source PDF page is retained as its own static output, so the visible progression is preserved without transitions. The 44-row [source map](batch-04-wip-source-map.csv) assigns every output a native slide ID, source PDF page or divider role, and state disposition.

The original Fall Keynote package and its event IDs are unavailable in local storage and were not found through Drive API search. Older local Keynotes 07 and 13 were audited for provenance only (47 slides/163 chunks and 30 slides/48 chunks respectively) and were not used as Fall build authority. The complete authoritative Fall PDF supplies every rendered source frame needed for this conversion; the missing event IDs do not leave an unrepresented page or visible state.

## Verification

- Fresh Slides API readback confirmed 44 ordered native slides, IDs `p1`–`p44`, and revision `S5XiTW1_UhOf9g`.
- Native notes readback confirmed exactly one 9 pt run on each of the 44 slides.
- The fresh Slides API PDF has 44 pages, 1,951,091 bytes, SHA256 `1e663fc687a683c830fe4fed3b18fb6a4807ff67d8382f008304ded1f2c946d8`.
- The [Round 09 independent second-pass ledger](batch-04-round09-independent-second-pass.csv) records a passing review for all 44 outputs against the Fall PDF or divider specification. The output 8, 41, and 42 repairs have separate successful review records in [Round 07](batch-04-round07-independent-review.csv) and [Round 08](batch-04-round08-targeted-repair-review.csv).
- Outputs 2–44 were previously compared full-size against the corresponding exact Fall PDF pages; the Round 09 pass independently checked all 44 outputs. No remaining visual, order, note, or package defect is recorded.
- The local editable construction package contains 44 ordered slides, 2,518 native shapes and 20 pictures; every slide contains native text.

**Disposition:** Batch 4 is accepted. The unavailable Fall Keynote event IDs are recorded as a source metadata limitation; the authoritative 43-page Fall PDF and all of its rendered frames are represented in the accepted deck.
