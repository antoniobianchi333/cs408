# Batch 2 acceptance checklist — active, not accepted

**Updated:** 2026-12-05 17:47 EST Indianapolis time.

## Current artifact

The full native Google Slides WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 356 slides at revision `Uw2Gm_M8NFm6Yw`. Keep the same deck in the project root until every acceptance check passes. Batch 2 is active and unaccepted. Per the user's latest direction, local source/build work for later batches may proceed without waiting for the manual Keynote PDF; preserve the documented source gap and keep acceptance order intact.

## Acceptance checks

| Check | Evidence | Result |
| --- | --- | --- |
| Every output mapped to its source and build state | [356-row expanded source/build map](batch-02-expanded-slide-map.csv), 356 unique contiguous WIP positions, 47 contiguous cumulative sequences | Pass |
| Full native slide order reconciled to the map | Round 436 full readback at live revision `Uw2Gm_M8NFm6Yw`: all 356 slide IDs match the 356-row map in order; [R416 detailed audit](batch-02-round416-native-order-notes-audit.csv) remains linked | Pass |
| Native speaker notes are 9 pt | R436: 356 notes objects, 1,441 text runs, zero non-9 pt runs or missing note objects; [R436 audit](batch-02-round436-current-order-notes-recheck.csv) | Pass |
| Current Google PDF exported and visually screened | R434 exported the current 356-slide WIP PDF (8,878,781 bytes, SHA256 `dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514`). R431 rendered all pages at 60 dpi; output 298 was checked at 150 dpi under R437; R434 rechecked output 320 at 120 dpi with exact Fall page 46 after restoring its original row minima. Output 42 was compared at 150 dpi after R429; outputs 31–35 at 120 dpi after R428; output 29 at 150 dpi after R421; output 68 at 150 dpi after R425; output 107 at 150 dpi after R426/R432. | Current WIP render screened; output 298 has no clipping/overlap, but its exact combined-source layout remains unverified; documented minor output 29, 107, and 320 residuals remain |
| Full local PPTX package/order integrity checked | R438 direct PPTX export returned HTTP 403. The documented streamed fetch returned a user-scoped 28,202,045-byte file reference without inline bytes or a local `workspace_path`; no local Batch 2 PPTX exists. The native WIP is still revision `Uw2Gm_M8NFm6Yw`, with 356 slides. See [R438 package retrieval recheck](batch-02-round438-package-retrieval-recheck.csv). | Pending |
| Source differences and residual visual differences dispositioned | R435 records dispositions for output 334 (cleared) and the measured residuals on outputs 29, 107, and 320 (retain as documented with editable content and no clipping). R437 confirms the output 298 example text frame geometry and 36 pt/45% bullet styling match the current-Keynote conversion; its 150 dpi WIP render has no clipping/overlap. The converted source table is empty and 122.83 pt narrower than the populated WIP table, and the Fall PDF does not establish the current Keynote layout. The user directed continued Batch 2 and later-batch work without waiting for the Keynote-app PDF; keep the source-reference limitation open and continue with the best verified evidence. See the [R435 disposition record](batch-02-round435-exception-disposition.csv) and [R437 output 298 review](batch-02-round437-output298-local-pdf-review.csv). | Partial; exact combined visual reference and local package integrity remain open |
| Repairs are present in the accepted artifact and reviewed | Repair records and fresh current-export reviews are linked throughout the diagnostic and slide maps; all 356 pages have an ordered current-export screen. | Pass for recorded repairs; final exception disposition remains pending |
| Acceptance name applied and verified in Drive | Rename only after all checks above pass. | Pending |

## Open work

1. Keep pursuing an authorized local package for the current 356-slide WIP, then validate package integrity, slide and notes parts, relationships, editable content, and order against the live native map. R438 confirms the streamed Drive fetch returns only a user-scoped reference without a local path; direct export returns 403.
2. The complete Keynote-app PDF remains requested for output 298. The user cannot export it now and directed continued work without waiting for it. Use the Fall page 36, the current-Keynote LibreOffice conversion, decoded build chunk `2021847`, and live editable WIP evidence for source reconciliation; keep the exact combined-layout visual comparison explicitly unresolved. R437 confirms the examples' text-box geometry/style match the current-Keynote conversion and the WIP page fits, but the converted source table is empty and narrower than the WIP.
3. Reconcile any package findings with the native WIP, refresh the Google PDF if the WIP changes, and recheck affected pages.
4. Complete the final acceptance review and rename the same root deck only after every acceptance check passes.

See the [Batch 2 diagnostic](batch-02-diagnostic.md), [conversion runbook](../SLIDE_CONVERSION.md), and [current output maps](batch-02-expanded-slide-map.csv) for detailed evidence and repair history.
