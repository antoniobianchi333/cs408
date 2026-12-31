# Batch 3 acceptance record — accepted

**Accepted:** 2026-12-09. The same native Drive file was renamed to [CS408 Batch 3 - accepted - 313 slides (Round 312)](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit).

**Historical project-status snapshot — 2026-12-11 22:33 EST (America/Indiana/Indianapolis):** This records the batch lineup at that time only. For current status, see the [top-level README](../../../README.md#current-project-status), [plan](../../PLAN.md), [Drive inventory](../GOOGLE_DRIVE_ACCESS.md#verified-16-batch-drive-inventory), and [workspace-only file rule](../../MANUALLYCONVERT.md#temporary-render-and-export-files).

The round entries below are dated acceptance evidence, not live sequencing instructions. Batch 3 was accepted on 2026-12-09; Batches 4 and 5 have also since been accepted. Batch 6 is the active WIP.

## Pass 2 follow-up — 2026-12-13

The same accepted Drive presentation was reviewed in place and renamed to [CS408 Batch 3 - accepted - 313 slides (Round 312) - Pass 2](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit). Fresh Slides API readback confirms 313 slides, 305 professor-ready soundtracks, exact original speaker-note suffixes after `=====`, and 9 pt note runs. The fresh 313-page API PDF is 2,959,799 bytes (SHA256 `99576bf2ef321e7fa415356e14873230420d18ccf1c8a22a2c6c3370dd7da18d`). All pages were checked; 45 received documented layout repairs and were rechecked in the final full-deck render. See the [speaker-note ledger](batch-03-pass2-speaker-notes.csv), [visual review ledger](batch-03-pass2-review.csv), and [Pass 2 procedure](../../PASS2.md).

## Final artifact

- Drive presentation ID: `1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc` (same ID retained in place).
- Parent: CS 408 project root, `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`.
- Slides API revision: `Uj1tNuKFRvF0og`.
- Native deck and fresh API export: 313 ordered slides/pages. Output 313 is the final slide; source page 62 / Keynote order 66 is complete, so output 314 is not expected.
- Fresh API PDF: 2,959,242 bytes, SHA256 `9c35bde239405bb1fcf4228245069d1282d8463513d583aecb0ebffeee5d1765`.
- Fresh API PPTX: 6,776,534 bytes, SHA256 `98ef09ac970e653b12062770265f76a854be6d765101137d66e5def1cf2fb10e`.

## Acceptance checks

| Check | Evidence | Result |
| --- | --- | --- |
| Every output maps to a source page/build state or divider | [313-row source/build map](batch-03-round34-wip-slide-map.csv); all former unclassified build rows were reconciled against their focused source/build reviews | Pass; no unresolved build classification |
| Full native slide order matches the map | Round 312 native audit at revision `Uj1tNuKFRvF0og`; 313 unique ordered slide IDs match every map row. Post-rename Slides API readback confirms 313 slides at the same revision. | Pass |
| Native notes are 9 pt on every slide | Round 312 native audit reads 313 notes objects and one 9 pt text run per slide. | Pass |
| Every slide has an individual visual review | Focused first-pass source/build reviews are linked from the [live map](batch-03-round34-wip-slide-map.csv); latest repairs/dispositions include Rounds 307–311. | Pass |
| Independent full-batch double-check | [Round 312 visual ledger](batch-03-round312-independent-second-pass.csv): all 313 current API renders checked; 166 match prior reviewed renders pixel for pixel and 147 were individually inspected at full size. No new clipping, unintended overlap, or order issue found. | Pass |
| Fresh connected-API PDF rendered and reviewed | Current-revision 313-page API export; 120 dpi full-deck pass and focused source comparisons at 150 dpi where needed. | Pass |
| PPTX package and order integrity | [Round 312 native/order/package ledger](batch-03-round312-native-order-notes-package-audit.csv): ZIP CRC passes; 313 slide parts, 313 notes parts, 313 ordered presentation references, 1,336 relationships, zero unresolved targets. | Pass |
| Visual differences and source effects are dispositioned | Rounds 307–311 document the portrait repair, Edge-Pair wrapping repair, page 28/page 31 font metrics, and omitted transition. Minor renderer font metrics on outputs 205 and 222–227 have no clipping/overlap and are documented. Transitions are generally omitted; meaningful step-by-step content is represented with ordered static duplicates within reason. | Pass; no open visual exceptions |
| Accepted title and project-root parent are verified | Fresh Drive metadata after rename confirms the accepted title, native Slides MIME type, same Drive ID, and original project-root parent. | Pass |

## Decision

All required content, source/build, visual, native order, notes, package, and Drive checks pass. Batch 3 is accepted as of 2026-12-09. The old instruction to continue with Batch 4 records the acceptance-time sequence; Batches 4 and 5 are also accepted. Batch 6 is now active, as reflected in the current project status.
