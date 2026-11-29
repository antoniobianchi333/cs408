# Batch 1 acceptance record

**Status:** WIP — not accepted. No acceptance date is recorded.
**Review checkpoint:** Round 57, 2026-11-29.

## Native deck and evidence

- Native Google Slides WIP: [CS408 Batch 1](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit), Drive ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. It remains directly in the CS 408 project root, parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. The title still says `142 slides (Round 23)`; metadata confirms this is the existing native deck.
- Latest live metadata/readback: 272 slides, exact candidate order, revision `LKa7qE7SnaYQHQ`; metadata modified time `2026-11-29T05:19:19.931Z`. Output 29 is native slide `p26`.
- Latest Google PDF: 272 pages, 8,082,562 bytes, SHA256 `7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`; ignored local path `out/.build/batch-01/round56b-posttransform-google-export/presentation.pdf`.
- [Source/build map](batch-01-round39-expanded-map.csv): 272 output rows, including two generated dividers, 72 source-page rows, and 198 static build-state rows; all rows have a current Round 56b visual status. Current divider rows and live readback are outputs 1 and 85; the second divider shifted from page 63 when build states were integrated.
- [Full-page visual review](batch-01-round56b-full-page-review.csv): 272 page-level records. All pages were reviewed in 34 mapped contact sheets; affected repairs received focused high-resolution review. For animated source pages whose PDFs show only the final state, intermediate states were compared in decoded Keynote build order.
- [Batch 1 diagnostic](batch-01-diagnostic.md) and [conversion runbook](../SLIDE_CONVERSION.md) hold the repair history and operating evidence.
- Round 57 rebuilt a temporary validation copy from the Round 53 structural candidate with the tracked speaker-notes helper. The package has 272 ordered slides, 272 linked 9 pt notes pages, and 405 explicitly sized note-body runs (284 nonblank and 121 blank), valid ZIP integrity, and no unresolved internal relationships. Comparing against the Round 40 expanded package confirmed that all 155 populated note bodies match exactly and the 117 missing relationships were blank note bodies. The full native readback at revision LKa7qE7SnaYQHQ reconciled to all 272 candidate rows with zero changed mappings and zero gaps. This local check validates package structure, order, notes, and text/object correspondence; the later visual-only Rounds 54–56 repairs are in the live Google WIP and were reviewed in Round 56b. The temporary files remain in ignored out/.build and are not the live Drive deck.
- The Round 56b page review contains 271 entries marked “Reviewed; no new defect identified” and one known user-owned exception. This is a review count, not a count of repaired slides.

## Gate status

| Check | Evidence | Result |
| --- | --- | --- |
| Every source page, generated build state, and divider mapped | 272-row map and build manifest | Recorded |
| Meaningful builds expanded in order; animations removed | 37 expanded source slides / 198 cumulative states; 15 static decisions | Recorded |
| Local package/order validation | Round 57 temporary package check and full native-to-candidate reconciliation; see the runbook | Pass; 272 ordered slides, full relationship integrity, notes pages, zero changed mappings, zero gaps |
| Full native WIP uploaded in project root | Drive metadata and live presentation readback | Pass; existing WIP retained in place |
| Native order and slide count | Fresh readback at `LKa7qE7SnaYQHQ` | Pass; 272 slides in candidate order |
| Speaker notes at 9 pt | Round 46 native readback and per-slide note audit: 689 runs, 272 slides, 411 empty-note anchors | Pass in recorded native audit; notes not visually inspected |
| Google PDF export and full-page source review | Round 56b PDF and review CSV above | 271 reviewed with no new defect; output 29 remains the open exception |
| Repair/exception disposition | Output 29 / slide `p26` | **Pending user-owned schedule correction or disposition** |
| Rename WIP and begin Batch 2 | Requires every acceptance check to pass | Not done |

## Remaining exception

Output 29 / slide object `p26` is the user-owned Introduction course schedule.
The latest native readback still contains the title “When will we cover stuff?”
and the schedule text. The full-page review records the known difference from
the selected Fall source. Do not edit this slide. The user owns the correction;
re-read the slide and export/review its page after the user makes the change.
Until that exception is resolved and the acceptance checks are completed, keep
the Drive title as `WIP - needs fixes`, record no acceptance date, and do not
start Batch 2.
