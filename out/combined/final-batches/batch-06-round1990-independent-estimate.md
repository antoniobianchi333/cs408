**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual/source-fidelity estimate — Round 1992

**Checked:** 2027-01-01 04:52 EST / 2027-01-01 10:52 CET (America/Indiana/Indianapolis / Europe/Rome)  
**Canonical WIP:** 237 slides at Slides API revision `NKbQxNdFTzG2rw`  
**Estimate:** **13 of 237 slides (5.5%)** remain candidates for visible/source-fidelity refinement: outputs 84–96. Output 83 is cleared after the source-font test.

## Evidence

- The live Slides API outline returned 237 ordered IDs at revision `NKbQxNdFTzG2rw`. All 237 IDs match the local source map in order. Output 83 was the only slide edited after revision `DtjTyxqlWJfH3Q`.
- A fresh API export fetched as PDF bytes and rendered at 120 dpi has 237 pages, 6,971,736 bytes, SHA256 `3090033d3b8a4ca4941df6aa9cd199f75e1fb7c3606fd3e5e7d8fbadb64f149c`. The PDF and slide renders are preserved under `out/.build/wip-batch-06/round1990-current-revision-frame-check/renders/`.
- Output 82 now has syntax-colored Courier New 24 pt code. Its Original dashed frame was moved up by 185,760 EMU using the Slides API. The fresh current-revision render shows the frame top aligned with the source page 26 placement and adequate clearance for line 1; the final code line fits above the bottom border. API readback at revision `DtjTyxqlWJfH3Q` confirms the frame transform. Output 82 is no longer counted as a confirmed visible/source-fidelity fix.
- Output 83 was updated through the Slides API to Source Code Pro 24 pt for code and Source Code Pro 18 pt for line numbers, with pilot-matched native transforms. A fresh current-revision render shows spacing and geometry match selected source page 26; the numbers are clearly separated from the code, all rows are legible, and the panel is in bounds. Output 83 is cleared from the estimate.
- Outputs 84–96 remain readable and in bounds, with regular row spacing and syntax colors in Courier New 24 pt. The selected source uses Menlo in the editable presentation and Source Code Pro in the PDF, so these 13 remain source-fidelity refinement candidates. This is not a claim that they are broken or unreadable. Their 120 dpi render PNGs are byte-identical to the prior full-deck export; output 83 is the only changed render.
- The independent broad-deck review did not identify another confirmed issue of this type outside outputs 83–96. The earlier full-deck screen and evidence are in [Round 1963](batch-06-round1963-independent-estimate.md); current focused comparisons use selected source PDF pages 26–27.

**Calculation:** 13 ÷ 237 × 100 = 5.485%, rounded to **5.5%** (about 6%).

## Scope limits

This is a best-effort estimate for visible layout/source-fidelity refinements. It does not measure soundtrack quality, exact original speaker-note preservation, source/build chronology, full package/order checks, or acceptance. Batch 6 remains WIP.

**Current focused API PDF and output-83 render:** `out/.build/wip-batch-06/round1992-current-revision-output83/`  
**Prior full-deck render, unchanged on outputs 84–96:** `out/.build/wip-batch-06/round1990-current-revision-frame-check/renders/`  
**Current source map:** [Batch 6 WIP source map](batch-06-wip-source-map.csv)

No files were deleted.
