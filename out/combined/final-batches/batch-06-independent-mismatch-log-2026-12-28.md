**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent mismatch and correction log — 2026-12-28

Scope: the Batch 6 canonical WIP as observed on 2026-12-28, Orders 20–24 opening sequence, Order 22 build chronology, the retained Order 22 Pilot, and project status records. This is an evidence-based log of mismatches discovered in that review. It does not assert whole-batch acceptance.

**Historical snapshot:** Counts, revision IDs, and Pilot dispositions in this report describe the 2026-12-28 evidence only. They are superseded by the live Batch 6 checkpoint in the [top-level README](../../../README.md#current-project-status). Keep this mismatch report as the dated record for its inspected revision.

## Executive result

Canonical Batch 6 is still 195 slides at revision `oFNZaA00L6WkxQ`. No canonical slide was changed during this review. The fresh 195-page canonical PDF export was received through the Google Drive API and reviewed for outputs 34–43. The output-35 key-hypothesis callout overlaps prior text exactly as selected source PDF page 16 does; it is source-matched. No visible defect was found in this ten-slide window.

Order 22 remains incomplete in canonical. The source has four By Paragraph reveal events. The selected Fall PDF page 17 is the completed no-callout composition after those events; page 18 adds both callouts. Canonical outputs 36–37 currently contain the completed no-callout frame and callout endpoint as single-slide images. Four cumulative pre-endpoint states (pre-reveal and reveals 1–3) are absent. Round 1583 Pilot state copies were corrected and reviewed: pre shows the M1/M2 code panels, e1 adds Original code/results, e2 adds M1 results, and e3 adds M2 results. Tight crops of the fresh API PDF establish that content is visible; earlier large previews gave a misleading impression that e2/e3 were blank. Live API readback verifies exact element sets. All four candidate soundtracks have one separator, preserve the exact original endpoint notes below, and use 9 pt. These Pilot slides pass the focused Order 22 stage/notes review, but are not integrated into canonical. Round 1577 resolved source-object identity and chronology; Round 1580 established that element 78 is Original T2, not M3.

## Mismatch register

| ID | Mismatch | Evidence | Required correction / current disposition |
|---|---|---|---|
| M1 | Older docs described the Order 22 Pilot as source-faithful/editable. | Round 1458 render pages 37–41 visibly use full-slide source images with white masks. Round 1575 duplicated endpoint is native but its four stages fail visual/API checks. | Docs now distinguish mask-over-raster timing mockups from editable reconstruction; endpoint-copy experiments marked invalid and excluded from canonical. |
| M2 | Round 1575 object-index deletion was treated as if indexes were stable across copied slides. | Fresh API export (204 pages, 7,121,289 bytes, SHA256 `2532ced55a86affa8b330d04cbfd78ff327dc79edf25839428da715437823270`); inspected pages 43–46. Rendered states do not contain the expected M1/M2/M3 panels/results. | The copy experiment is not integrated. Next staging must map exact fresh object IDs by text, geometry, and source grouping on each destination slide, then re-read after each edit. |
| M3 | Earlier Round 1458 ledger claimed a clean cumulative sequence. | Local reviewed images `final6-038.png` through `final6-041.png`: page 40 already shows part of the right/M3 panel while the M2 state is being shown; page 41 shows the endpoint. | Retain broad sequence evidence but mark Pilot as not fully source-faithful. Do not use it as proof of exact event geometry. |
| M4 | The ledger and Pilot chronology were ambiguous, and `slide_build_order` had been treated as a possible playback key. | Eight serialized Order 22 chunks map to four distinct PPTX object IDs through the Round 1388 object map; selected source frames and the Round 1458 mask pilot were compared. | Use serialized chunk sequence plus mapped object identity for the four event targets. Do not use `slide_build_order` as playback chronology; callout attribution across Orders 22–23 remains open. |
| M5 | Drive STATUS retained malformed historical fragments after earlier partial range deletion. | Full Google Docs API `get_document` readback showed an 8-pt current block plus stray fragments such as `leted.` and stale detail paragraphs, extending to index 1527. | Revision-guarded update replaced the complete current body. Fresh Docs API readback confirms the concise block and details paragraph; Round 1577 status readback verifies 13:34 Indianapolis / 19:34 Italy at the beginning. |
| M6 | Current map/docs overclaimed or underspecified Order 22 and Order 23 chronology. | Source map rows 36–37; source PDF renders; current API slide outline/readback; Round 1575 page renders. | Rows 36–37 and current README, PLAN, MANUALLYCONVERT, SLIDE_CONVERSION, and STATUS now agree: four states missing, Pilot invalid, metadata chronology unresolved. |

## Verified slide checks

- Canonical export `out/.build/wip-batch-06/round1574-canonical-full-api-render/presentation.pdf`: 195 pages, 7,105,686 bytes, SHA256 `01b9cefd731aa660527fc944936e30fcc36c7b4937dc215be6e93b511d908982`.
- Outputs 34–43 individually inspected at 80 dpi; outputs 34 and 35 compared with selected source PDF pages 15 and 16.
- Output 35's blue hypothesis callout overlaps text in the same disposition as source page 16; this is source-matched, not a conversion-created defect.
- Pilot export `out/.build/wip-batch-06/round1575-order22-editable-reconstruction/presentation.pdf`: 204 pages, 7,121,289 bytes, SHA256 `2532ced55a86affa8b330d04cbfd78ff327dc79edf25839428da715437823270`.
- Pilot pages 43–46 individually inspected after rendering. State 46 is Original-only; states 45 and 44 have incomplete/blank mutant frames and misplaced PASS labels; state 43 lacks visible M3 code/label. None pass.
- Canonical still has 195 slides at the revision above. No canonical mutations, Drive deletions, local file deletions, renames, or cleanup actions occurred.

## Source-order facts and open question

The decoded Order 22 sequence has eight serialized By Paragraph chunks in four drawable/build-ID pairs: `3190219` maps to source PPTX shape 378 (Original code); `3197413` maps to shape 389 (M1 result marks); `3197572` maps to shape 390 (M2 result marks); `3197658` maps to shape 387 (M3 code/label). Each pair has one non-automatic and one automatic chunk. The four mapped objects appear in serialized chunk sequence: Original code, M1 result marks, M2 result marks, then M3 code/label. Since selected Fall page 17 shows all four, it is the completed endpoint after the events; the four pre-endpoint cumulative states (pre-reveal plus the first three reveals) are missing from canonical. The `slide_build_order` values are not used as playback chronology. Round 1458's Pilot imagery remains imperfect because M3 appears early on page 40.

## Next corrective action

Rebuild the masked pre-reveal state and first three cumulative reveals before the completed no-callout frame, then retain output 36/page 17 and output 37/page 18, in the Pilot from a fresh API read of the intact endpoint. For each duplicate, match object IDs using source text, geometry, and layout-region evidence instead of element-array positions; remove only explicitly identified future-state objects. After every stage, verify object membership and notes through Slides API readback, render a fresh PDF through the documented receiver with inline API bytes, inspect all four exact pages, and compare with exact selected source pages and the object map. Keep canonical unchanged until every stage passes.

## Referenced ledgers

- [Round 1574 canonical opening visual review](batch-06-round1574-canonical-opening-review.csv)
- [Round 1575 editable-copy probe](batch-06-round1575-order22-editable-copy-probe.csv)
- [Round 1576 chunk/source reconciliation](batch-06-round1576-order22-build-chunk-reconciliation.csv)
- [Round 1458 Pilot visual review](batch-06-round1458-order22-pilot-review.csv)
- [Canonical live source map](batch-06-wip-source-map.csv)


## Round 1577 source sequence resolution

The exact selected Fall source PDF was rendered locally from the checked-in source file. Page 17 shows the completed Original and M1/M2/M3 panels with all results and no explanatory callouts; page 18 carries the same composition plus both callout arrows. The source object map resolves the four serialized By Paragraph build events as (1) Original code, (2) M1 result marks, (3) M2 result marks, and (4) M3 code/label. The chunk pairs each contain one non-automatic and one automatic companion. This establishes the four reveal events leading to the completed page-17 state; page 18 adds the callouts. Canonical currently has the completed p17 and p18 frames at outputs 36–37, so four editable cumulative states (pre-reveal and reveals 1–3) before p17 still need to be staged in Pilot and later integrated. No canonical mutation or file deletion occurred in this round.


## Round 1577 API object-ID probe

The live Pilot was re-read through the Slides API at revision `MYl7umUhjDkrkQ`. A fresh diagnostic duplicate of endpoint `p19` was created as `o22r1577_probe1`; Slides API readback at revision `Kp1Ae0aiwG9stA` returned 100 page elements with new IDs `SLIDES_API467606360_0` through `_99`. Semantic grouping is recoverable from text and position: Original code occupies the left panel; M1/M2/M3 code objects occupy the three lower panels; PASS labels and two callouts have distinct texts and positions. The duplicate received a provisional pre-reveal mask by deleting the identified Original code lines, M3 panel objects, and PASS labels. API readback at revision `WIeoMn8_BQbvHA` reports 66 remaining elements, but this mask is not yet visually verified and should not be treated as a correct stage. This confirms stable destination IDs can be obtained after duplication; the exact source-faithful delete sets still need to be resolved and rendered. No Drive or local files were deleted.


## Round 1579 corrected-stage attempt

The live Pilot outline was re-read at revision `CN8_9K6hpJVsPg` (216 slides). The Round 1578 copies were confirmed at 61/69/71/73 elements, but their native text readbacks showed a mismatch against the rendered state interpretation, so they remain diagnostic and are not accepted. Four new copies of intact endpoint `p19` were created as `o22r1579_pre`, `o22r1579_e1`, `o22r1579_e2`, and `o22r1579_e3`. Their fresh element ID ranges were read from the Slides API; semantic sets used the per-copy offset ranges from that single duplication response. Revision-guarded API updates removed candidate future-state elements. Returned revisions progressed through `9cCCs5R-DRocCQ`, `TwWUJyTqaJaC5Q`, `2cs9taWutBlKHQ`, ending at `YccHgIy-Ksb5Vg`. The new copies have not yet had a post-edit API membership readback or fresh visual render; they are not verified.


## Round 1580 object-boundary correction

A fresh four-copy attempt (`o22r1580_pre`, `o22r1580_e1`, `o22r1580_e2`, `o22r1580_e3`) used returned ID ranges and reached API revisions through `aY_nRe5BNj7xgQ`. Membership readback exposed an important boundary error: source endpoint element 78 is Original `T2: PASS`; M3 panel border/line-fragment objects are 68–77 and M3 code/label objects are 79–90. Result-label groups are Original 67/78, M1 91/92, M2 93/94, M3 95/96. Earlier candidate delete sets incorrectly treated index 78 as M3 in some copies; those copies are diagnostic and unverified. A separate `o22r1580_e3b` copy was created and a provisional removal request returned revision `AVhWOWmR_gE7sA`; it has not been successfully read back or rendered. Do not integrate any Round 1578–1580 copies. Next rebuild per state with the corrected index boundary, read each slide after its own mutation, then render and inspect the exact ordered pages.

## Round 1581–1583 source-stage, render, and notes correction

Reordered the four Round 1581 native copies in the Pilot to positions 36–39 before the completed no-callout frame `p18` at position 40. The Round 1583 Drive API PDF contains 231 pages (7,253,664 bytes); focused 90 dpi renders/crops of pages 36–40 were inspected. The expected cumulative progression is present: pre has both M1/M2 code panels but no Original or M3 panel/result; e1 adds Original code and its T1/T2 PASS labels; e2 adds the M1 T1/T2 PASS results; e3 adds the M2 T1/T2 PASS results. Text, code and labels are legible and inside the slide. Large previews initially looked blank in the mutant area; focused crops disprove that interpretation.

After per-stage API membership readback, removed premature M1 result labels from e3 (fresh object IDs `_91` and `_92`; e3 retains Original `_67`/`_78` and M2 `_93`/`_94`). The e2 stage retains Original `_67`/`_78` and M1 `_91`/`_92`. Updated all four candidate notes. Fresh live API readback verifies stage-specific soundtracks of 82, 94, 92 and 113 words, exactly one `=====`, exact original endpoint note text preserved below it, and 9 pt on every run. The four Pilot candidates pass this focused source-stage, visual, and notes review. They remain Pilot-only and unaccepted; canonical Batch 6 is still 195 slides with no mutation. Broader whole-batch review, source/build reconciliation, native integration, package checks, independent review and acceptance remain open. See [Round 1581/1583 ledger](batch-06-round1581-order22-source-sequence-and-api-probe.csv). No files were deleted.
