# Batch 2 acceptance checklist — active, not accepted

**Updated:** 2026-12-04 17:43 EST Indianapolis time.

## Current artifact

The full native Google Slides WIP is [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), with 356 slides at revision `m4JU0YhtAmpk2g`. Keep the same deck in the project root until every acceptance check passes. Batch 2 is active and unaccepted; Batch 3 stays on hold.

## Acceptance checks

| Check | Evidence | Result |
| --- | --- | --- |
| Every output mapped to its source and build state | [356-row expanded source/build map](batch-02-expanded-slide-map.csv), 356 unique contiguous WIP positions, 47 contiguous cumulative sequences | Pass |
| Full native slide order reconciled to the map | [Round 416 native-order audit](batch-02-round416-native-order-notes-audit.csv), all 356 slide IDs match the mapped order | Pass |
| Native speaker notes are 9 pt | Round 416: all 1,441 note text runs explicitly 9 pt; each slide has a notes text object | Pass |
| Current Google PDF exported and visually screened | Rounds 411–415 screened all 356 pages in order. After the output 107 repair, R419 exported the current 356-slide WIP PDF (8,878,659 bytes, SHA256 `0dbf39f82cf3272e0b9e0110887d0d61c57a73377fa4ae4b035620d95bf66dee`) and rendered all 356 pages at 60 dpi; output 107 was rechecked at 120 dpi. No other native slide content changed. | Pass; output 107’s small baseline residual and output 298’s source-reference gap remain listed below |
| Full local PPTX package/order integrity checked | No current local Batch 2 PPTX package is present. Native Drive PPTX export returned 403; the connector fetch returned a reference without materialized bytes. Workspace search found no local package-check script. | Pending |
| Source differences and residual visual differences dispositioned | Output 334’s formula matches current Keynote build chunk 1681622. The map records small residuals on outputs 29 (code offset/font substitute), 31–35 (code-marker gray), 42 (code offsets/number contrast), 68 (arrowhead size), 107 (now about 1.8–8.1 pt from source after R419, improved from 11–18 pt), and 320 (table proportions), plus output 298’s unavailable combined-layout reference. R418 cleared the earlier table-width discrepancy on output 208: current grid boundaries match the source within 2 pixels. R420 confirms output 110’s baseline repair against the exact Fall page 2 using the current R419 PDF; the later R404 mismatch entry was stale. Output 298’s editable examples match current Keynote build chunk 2021847. | Pending final exception disposition |
| Repairs are present in the accepted artifact and reviewed | Repair records and fresh current-export reviews are linked throughout the diagnostic and slide maps; all 356 pages have an ordered current-export screen. | Pass for recorded repairs; final exception disposition remains pending |
| Acceptance name applied and verified in Drive | Rename only after all checks above pass. | Pending |

## Open work

1. Obtain/materialize an authorized local package for the current 356-slide WIP, then validate package integrity, slide and notes parts, relationships, editable content, and order against the live native map.
2. Complete the disposition record for the source-version difference on output 334, the visual-reference gap on output 298, and the measured residuals listed above. Fix any remaining visual mismatch that can be resolved from the available exact source, then refresh the affected current-export review. Preserve output 298’s source-matched editable values while the combined-layout reference is unresolved.
3. Reconcile any package findings with the native WIP, refresh the Google PDF if the WIP changes, and recheck affected pages.
4. Complete the final acceptance review and rename the same root deck only after every acceptance check passes.

See the [Batch 2 diagnostic](batch-02-diagnostic.md), [conversion runbook](../SLIDE_CONVERSION.md), and [current output maps](batch-02-expanded-slide-map.csv) for detailed evidence and repair history.
