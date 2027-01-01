**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual-fix estimate — Round 1945

**Checked:** 2026-12-31 17:35 EST / 23:35 CET  
**Canonical WIP:** 237 slides, Google Slides API revision `ngqrsae22oOatg`  
**Fresh API PDF:** 237 pages, 6,972,629 bytes, SHA256 `1eee7cd08c31616c7526ae5e35006b87b112a8447511e390af5e1a3eda4c4bd6`

## Estimate

Approximately **0–8 of 237 slides (0–3.4%)** still need visible layout or conversion fixes. Output 4 had one confirmed defect in the first fresh export; it has now been repaired and visually verified. The range allows up to eight additional candidates from the previous full-deck screening estimate; none was newly confirmed in this pass. This is a visual/layout estimate only, not a completion estimate.

## Evidence and method

- Re-read the live Slides API outline: 237 slides at revision `ngqrsae22oOatg`. The new output 4 is `r1944_output04_baseline`; the complete source endpoint `p4` is now output 5. The new baseline was inserted after the prior 236-slide estimate, so that estimate does not cover it.
- Retrieved the current 237-page PDF through the connected Google Drive API, materialized only the API response under `out/.build/wip-batch-06/round1945-independent-analysis/`, and verified its page count and SHA256. Rendered all 237 pages at 45 dpi as a broad visual screen and inspected the 4–6 boundary at 120 dpi.
- Output 4’s first fresh export exposed a concrete clipping defect: the white cover over the lower-right event artwork masked part of the definition’s last line. A revision-guarded native Slides API transform moved the event cover below the definition, and a second 237-page API export verified the full line “from its parent form.” is visible. The cover and supplemental white patch keep the All at Once event artwork hidden while leaving the parent turtle visible. The complete endpoint at output 5 remains intact.
- No other confirmed defect was identified in the 45 dpi overview. Because that overview is not a full-size, per-slide source comparison, it cannot clear every possible subtle defect. The 0–8 allowance for additional candidates is retained from the prior estimate and is uncertainty, not a tally of observed issues.
- The preceding estimate reviewed prominent candidates and visually verified earlier repairs on outputs 190–191 and 217–222 against source material. Its old 236-slide positions after output 4 are historical and shifted by one in the new live order.

## Scope

This range counts visible layout/conversion fixes. Source/build event chronology, full original-note reconciliation, narration quality, package/order QA, and acceptance remain open and are not converted into a slide-defect percentage here. Batch 6 remains WIP.

The post-repair API PDF has 237 pages, 6,972,652 bytes, SHA256 `85c1b54e9fb46c19ffa70cae86a8eb4ed7b4b342758d956860fa1c0b5bc124af`. The verified final deck revision is `vl2id6R6MuDtJQ`. Evidence render directory: `out/.build/wip-batch-06/round1945-independent-analysis/`. Current order and IDs: [237-row live source map](batch-06-wip-source-map.csv). Prior estimate and methods: [Round 1940 estimate](batch-06-round1925-independent-estimate.md).

No files were deleted.
