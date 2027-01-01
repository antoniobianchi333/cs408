**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual-fix estimate — Round 1963

**Checked:** 2026-12-31 21:56 EST / 2027-01-01 03:56 CET (America/Indiana/Indianapolis / Europe/Rome)
**Live WIP:** 237 slides, Google Slides API revision `qmQUJKHthTltjA`
**Best estimate:** **15 of 237 slides, about 6.3% (roughly 6%), need a visible source-fidelity fix.**

## Count and evidence

- **15 confirmed:** outputs 82–96. Each has an Original code panel set in proportional Arial where the source uses a monospaced face (Menlo in the editable source deck and SourceCodePro-Regular in the selected Fall PDF). Output 82 also has gray, uncolored code; outputs 83–96 keep syntax colors. All remain readable, but their typography and code-column spacing differ from the source.
- **No additional confirmed layout defect** was found in the independent current-deck visual screen. The fresh API-export PDF is 237 pages, 6,972,650 bytes, SHA256 `d69d6f83d1f7936fea1197ac102ef0f3fbf6b9bff791db1749384e2642ecbc1c`. The 237-page render and full-deck contact sheets are retained under `out/.build/wip-batch-06/round1961-output82-font-rollback-review/` and `out/.build/wip-batch-06/round1963-independent-current-review/`. High-resolution details were checked for outputs 1–34 and 97–176; the other outputs were checked in the full-deck screen and against current focused review evidence. The output-82-to-96 code panels were checked full-size and against the exact source.
- **Calculation:** 15 ÷ 237 × 100 = 6.329%, rounded to **6.3%**.

The earlier estimate of 15–23 slides carried an inherited allowance of eight uncertain candidates. It was not eight observed defects. After the fresh current-revision full-deck screen, there is not enough evidence to call those eight actual defects, so this estimate reports the 15 confirmed slides. The screen can still miss subtle defects; no unsupported numerical padding is added.

## Exact-source check for outputs 82–96

The authoritative selected source is `slides/f26-pdfs/10-408st-mutation-testing.pdf`, SHA256 `d91354046a991822a9d847921638f7fe5c8cc8fbbbe871e05eeaace300bfa32a`, 42 pages. Source page 26 is the “Inserting Operators” composition with its original monospaced, syntax-colored code; page 27 is “Modifying Operators” with the same source typography. These were rendered and checked at `out/.build/wip-batch-06/round1962-authoritative-source-check/page-26.png` and `page-27.png`. Editable source slides 31–32 in `out/.build/wip-batch-06/round1388-order22-source-pptx/10-408st-mutation-testing.pptx` specify Menlo 24 pt.

Current API output 82 was also tested with a Source Code Pro 24 pt change. That caused wrapping and collisions with the imported text geometry. The change was rolled back through the Slides API. The current export is byte-identical to the pre-experiment baseline; output 82 is readable again, and the monospaced/source-color repair remains open. Do not treat the experiment as a completed fix.

## What the percentage does not cover

This is a visual/source-fidelity fix estimate. It does not measure the open source/build chronology reconciliation, original speaker-note preservation, professor soundtrack quality, package/order QA, or acceptance gates. Batch 6 remains WIP. The 15-slide count does not imply the batch is close to acceptance.

## Evidence files

- Per-slide defect evidence for outputs 82–96: [Round 1958 review](batch-06-round1958-outputs082-096-current-review.csv). Its original source-PDF citation was stale; use the corrected Fall PDF path and verified page images above.
- Current API outline and position mapping: [Batch 6 source map](batch-06-wip-source-map.csv).
- Fresh visual screen: `out/.build/wip-batch-06/round1963-independent-current-review/`.
- Exact current API export and full-size slide renders: `out/.build/wip-batch-06/round1961-output82-font-rollback-review/`.

No project files were deleted.
