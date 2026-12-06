# Batch 2 acceptance checklist — active, not accepted

**Updated:** 2026-12-05 21:44 EST Indianapolis time. Batch 2 remains active and unaccepted. The API-only split-export route validated all 356 slides in sixteen parts; all aggregate package and ID-order checks pass. All seventeen temporary Drive copies were moved to Trash through Drive API and are absent from the fresh Pilots-folder listing. Output 298’s exact combined populated-table-plus-examples source layout remains unverified. See the [Round 443 split-export/package record](batch-02-round443-api-split-export-and-package-validation.csv).

## Current artifact

The full native Google Slides WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 356 slides at revision `Uw2Gm_M8NFm6Yw`. Keep the same deck in the project root until every acceptance check passes. Batch 2 is active and unaccepted. Per the user's latest direction, local source/build work for later batches may proceed without waiting for the manual Keynote PDF; preserve the documented source gap and keep acceptance order intact.

## Acceptance checks

| Check | Evidence | Result |
| --- | --- | --- |
| Every output mapped to its source and build state | [356-row expanded source/build map](batch-02-expanded-slide-map.csv), 356 unique contiguous WIP positions, 47 contiguous cumulative sequences | Pass |
| Full native slide order reconciled to the map | Round 436 full readback at live revision `Uw2Gm_M8NFm6Yw`: all 356 slide IDs match the 356-row map in order; [R416 detailed audit](batch-02-round416-native-order-notes-audit.csv) remains linked | Pass |
| Native speaker notes are 9 pt | R436: 356 notes objects, 1,441 text runs, zero non-9 pt runs or missing note objects; [R436 audit](batch-02-round436-current-order-notes-recheck.csv) | Pass |
| Current Google PDF exported and visually screened | R434 exported the current 356-slide WIP PDF (8,878,781 bytes, SHA256 `dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514`). R431 rendered all pages at 60 dpi; output 298 was checked at 150 dpi under R437; R434 rechecked output 320 at 120 dpi with exact Fall page 46 after restoring its original row minima. Output 42 was compared at 150 dpi after R429; outputs 31–35 at 120 dpi after R428; output 29 at 150 dpi after R421; output 68 at 150 dpi after R425; output 107 at 150 dpi after R426/R432. | Current WIP render screened; output 298 has no clipping/overlap, but its exact combined-source layout remains unverified; documented minor output 29, 107, and 320 residuals remain |
| Full local PPTX package/order integrity checked | Full-deck direct/inline export returns 403; R443 materialized sixteen contiguous API exports covering 001–356. All 356 slide/notes package parts pass ZIP CRC and internal relationship checks. Fresh Slides API reads confirm each temporary copy matches its exact ordered source-ID range; aggregate positions cover 001–356 without gaps or overlaps. The 001–040 export was re-fetched after its local file was missing; the current bytes/hash are recorded in R443. | Pass |
| Source differences and residual visual differences dispositioned | R435 records dispositions for output 334 (cleared) and the measured residuals on outputs 29, 107, and 320 (retain as documented with editable content and no clipping). R437 confirms the output 298 example text frame geometry and 36 pt/45% bullet styling match the current-Keynote conversion; its 150 dpi WIP render has no clipping/overlap. R439 confirms source slide 37 has one final static build state and one All at Once chunk, but the available Fall and LibreOffice references still do not show the combined populated table plus examples. | Partial; exact combined visual reference and local package integrity remain open |
| Repairs are present in the accepted artifact and reviewed | Repair records and fresh current-export reviews are linked throughout the diagnostic and slide maps; all 356 pages have an ordered current-export screen. | Pass for recorded repairs; final exception disposition remains pending |
| Acceptance name applied and verified in Drive | Rename only after all checks above pass. | Pending |

## Open work

1. **Complete.** Moved all 17 Round 443 temporary Drive copies, including the 081–120 oversized intermediate, to Trash through Drive API. A fresh listing of the verified Pilots folder confirms none remain; local validated parts and their audit record are preserved.
2. Continue source reconciliation for output 298 without waiting for the Keynote-app PDF. Use Fall page 36, the available LibreOffice conversion, decoded build chunk `2021847`, and live editable WIP evidence; keep the exact combined-layout visual comparison explicitly unresolved. R437 confirms the examples’ text-box geometry/style match the conversion and the WIP page fits, but the converted source table is empty and narrower than the WIP. R441’s three focused Drive searches found no exact-layout source export.
3. Complete the page-by-page source review and document final visual exceptions. The broad current-export screen is complete, while output 298’s exact combined-source reference remains unresolved.
4. Complete the independent final acceptance review and rename the same root deck only after every gate passes.

See the [Batch 2 diagnostic](batch-02-diagnostic.md), [conversion runbook](../SLIDE_CONVERSION.md), and [current output maps](batch-02-expanded-slide-map.csv) for detailed evidence and repair history.
