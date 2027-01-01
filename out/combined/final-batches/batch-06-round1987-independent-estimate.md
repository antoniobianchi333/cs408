**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual/source-fidelity estimate — Round 1987

**Checked:** 2027-01-01 04:17 EST / 2027-01-01 10:17 CET (America/Indiana/Indianapolis / Europe/Rome)  
**Canonical WIP:** 237 slides, current Slides API revision `DtjTyxqlWJfH3Q`  
**Estimate:** **15 of 237 slides (6.3%)** still warrant visible/source-fidelity refinement: outputs 82–96.

## Evidence

- The current Slides API outline returned 237 ordered slide IDs. All 237 IDs match the local source map in order. The outline revision is `DtjTyxqlWJfH3Q`.
- A fresh API-rendered PDF from the immediately prior revision `u115rpNY5UGOJw` has 237 pages, 6,971,738 bytes, and SHA256 `ed7a8b414deaaeb90e224833acfe1d6c3ac930729bf2cef47e7a8e9517ec03b4`. Full-size renders for outputs 82–96 are in `out/.build/wip-batch-06/round1987-output82-geometry-review/`.
- Outputs 83–96 are readable, in bounds, evenly spaced and syntax colored in Courier New 24 pt. Their source uses Menlo in the editable deck and Source Code Pro in the selected PDF, so the current fallback still has different glyph metrics. These 14 slides remain in the source-fidelity count; they are not counted as visibly broken layouts.
- Output 82’s code-line objects now read back from the Slides API as syntax-colored Courier New 24 pt. A revision-guarded API edit then moved its Original dashed frame upward by 185,760 EMU (about 24 pixels at the 120 dpi render scale), matching the source panel’s top placement and expected first-row clearance. The PDF export following that frame edit did not materialize in the workspace, so the new frame placement is **not yet visually verified**. Keep output 82 counted until a fresh API export confirms the placement.
- The independent whole-deck visual screen found no other confirmed slide needing this class of fix. Current focused visual inspection covered outputs 82–96 against source PDF pages 26–27. The prior broad screen and evidence are recorded in [Round 1963](batch-06-round1963-independent-estimate.md). This is an approximate visual/source-fidelity count, not a percentage of total Batch 6 completion.

**Calculation:** 15 ÷ 237 × 100 = 6.329%, rounded to **6.3%**.

## Scope limits

This estimate does not certify soundtrack quality, exact preservation of original speaker notes, source/build chronology, complete order/package checks, or acceptance. Batch 6 remains WIP. The remaining immediate visual work is to obtain and inspect a fresh API export after the output 82 frame adjustment, then compare outputs 83–96 with the source font metrics.

**Current review ledger:** [outputs 82–96, Round 1987](batch-06-round1987-outputs082-096-current-review.csv).  
**Current slide map:** [Batch 6 WIP source map](batch-06-wip-source-map.csv).

No files were deleted.
