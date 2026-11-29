THE MOST IMPORTANT THING IS THAT I NEVER STOP UNTIL ALL THE SLIDES ARE CONVERTED AND TESTED!!!!!!!!!!!!!

# COMPLETION REQUIREMENT — DO NOT STOP EARLY

**Keep working until all slides in the final reconciled course set—including
every complete older topic absent from Fall and every meaningful animation
state—have been converted to Google Slides and verified against their
sources and Google exports. Do not stop after documentation, planning,
pilots, or partial batches.**

The final delivery target is **16 conceptual batches**, roughly one lecture
week each. Keep every original source deck and topic whole; adjust batch slide
counts to preserve those boundaries.

**Finish batches in order.** Complete Batch 1 end to end—source/build map,
conversion, repairs, local checks, Google import, native readback, Google PDF,
page-by-page review, and documentation—before beginning Batch 2. Apply the
same gate to each following batch. Every full batch deck, including its WIP
working copy, belongs directly in the shared Google Drive folder root, one
level above `Pilots`. Mark unfinished decks `WIP - needs fixes` and rename
them only after acceptance. Use `Pilots` only for small isolated test decks.

**Google file-transfer rule:** Never use `curl` or another shell/network
downloader for Drive files or signed references. Use the connected Drive
stream, authenticated browser download, or paced native thumbnails. Keep Drive
requests paced and cut batches only between complete source decks and topics.
The exact cause and recovery steps are in
[the Drive access guide](combined/GOOGLE_DRIVE_ACCESS.md#download-the-google-rendered-pdf).

**Required separator-slide style:** Put one editable separator before every
original source deck in a final batch. Give it a full-slide, solid pale-yellow
`#FFF2CC` background, a centered exact source filename in 24 pt bold Arial,
and the following topic in centered 28 pt regular Arial. Keep both text boxes
editable and give them explicit rectangle geometry so Google Slides retains
them. This larger, high-contrast style makes deck boundaries easy to spot.
The [batch boundary rules](combined/BATCH_BOUNDARIES.md) and
[conversion runbook](combined/SLIDE_CONVERSION.md#round-24--batch-1-divider-import-and-visual-standard)
record the implementation and import check.

## Current progress — 2026-11-29, Round 57

Batch 1 remains active and unaccepted. Its existing native Google Slides WIP
has 272 slides at revision LKa7qE7SnaYQHQ; the Round 56b Google PDF and
full-page review cover all 272 pages. The review records 271 pages with no new
defect and one user-owned schedule exception at output 29 / object p26.
Round 57 also passed local package and map-order reconciliation, including a
272-slide local package with linked 9 pt notes on every slide. Continue the
project through all 16 batches in order; do not start Batch 2 until Batch 1 is
accepted. See the [current plan](PLAN.md), [Batch 1 acceptance record](combined/final-batches/batch-01-acceptance.md),
and [Round 57 runbook entry](combined/SLIDE_CONVERSION.md#round-57--local-package-notes-and-live-order-reconciliation).

# CS 408 Software Testing materials

This directory holds two CS 408 resources:

- The Fall 2026 study guide is a reading PDF with lectures, exercises, and
  course maps.
- The editable Slides project starts from a 2,235-slide candidate collection
  built around the Spring 2026 sequence and earlier material. Source selection
  is complete: use the full Fall 2026 source wherever it covers a topic, and
  add only complete older topics absent from Fall. The 57-deck decisions and
  six older-only topics are recorded in the [source-deck audit](combined/source-deck-topic-audit.csv)
  and [older-topic audit](combined/older-topic-selection-audit.csv). The
  2,235 slides are a comparison baseline, not the final selected output.

The conversion goal is to preserve lesson content, slide order, and notes
while keeping text, code, diagrams, and pictures usable as separate objects
in Google Slides. Meaningful instructional animation builds should become
sequential static slides in build order, with each generated slide mapped to
its source slide and build state. The delivered slide count may therefore
exceed the 2,235-slide source count.

For `.key` source files on Linux, use a matching full-deck PDF as the main
visual reference wherever one exists. The 57 Keynote packages include a
single-slide `preview.jpg`, not a full-deck PDF; PDFs embedded under `Data/`
are individual placed assets. The 20 files in `slides/f26-pdfs/` include 19
lesson PDFs and the excluded `Integration+Testing+Bad` draft. They do not cover
every selected Fall Keynote, and the Test Anatomy PDF predates the latest
Keynote. The exact gaps and the Round 15–17 diagnostics and repairs are in the
[runbook](combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Documentation and workflow

| Step | Instructions | What to keep |
| --- | --- | --- |
| 1. Locate the source | Use the [combined collection guide](combined/README.md) to map a combined slide number to its source deck, saved build, and editable batch. | The matching Keynote or PowerPoint, source PDF, and combined slide numbers. |
| 2. Build and diagnose the current batch | Follow the [conversion runbook](combined/SLIDE_CONVERSION.md). Reuse verified rules; create only small pilots for unfamiliar slide families. Add one full-slide solid pale-yellow (`#FFF2CC`) editable divider before every original source deck. Center the exact source filename in 24 pt bold Arial and the following topic in 28 pt regular Arial. Map each divider separately. Build and repair the reproducible PPTX locally before import. | The current batch PPTX, its ordered source/build map, divider rows, and local diagnostics. |
| 3. Upload and verify in Google | Use the [Google Drive guide](combined/GOOGLE_DRIVE_ACCESS.md) for paced imports, native readback, PDF export, and the browser fallback. Put every full-batch WIP or accepted deck directly in the shared folder root; put only small isolated tests in `Pilots`. | The batch's native deck URL, structural readback, Google PDF, and page-by-page review. |
| 4. Compare and improve | Follow the [roundtrip checks](combined/SLIDE_CONVERSION.md#run-and-evaluate-a-google-roundtrip) and run the [local audit script](combined/google-slides-pilot/audit_conversion_pilot.py). Check page order, content and code, image crops, graph endpoints, and actual editability. Record where each defect first appeared and retest the smallest repair. Periodically delete per-slide PNG renders when the matching PDF can recreate them; keep review contact sheets, active exception images, repair crops, and source media. | The comparison result, a reusable repair rule, any exceptions, and what remains open. |
| 5. Apply verified repairs to the batch | Keep one full-batch WIP deck in the shared Drive root and apply confirmed visual fixes in that same native deck. Keep the local PPTX and maps as the reproducible source; use local rebuilds when a structural or content change requires them, then reconcile the WIP deck and verify the affected order/pages. | A versioned WIP deck, its PDF comparison, and an updated runbook. |

## Project documents

- [Overall completion goal and project rules](../GOAL.md) — read this file, but
  do not edit it unless the user explicitly asks.
- [Copy-ready prompt for a fresh session](../PROMPT.md)
- [Live plan and time estimates](PLAN.md)
- [Last-resort manual Keynote-to-PDF request list](MANUALLYCONVERT.md)
- [Codex usage reader for the live status report](../codex_usage.py)
- [Live Google Drive `STATUS` document](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
  — native Google Doc, verified directly in the CS 408 project folder root
  above `Pilots`; refresh it hourly using the ordered fields in
  [the live plan](PLAN.md#required-live-status-document).
- [Branch, restart-kit, and artifact-tracking policy](BRANCH_AND_HANDOFF.md)
- [Combined slide collection and source map](combined/README.md)
- [Final 16-batch boundaries and deck/topic sequence](combined/BATCH_BOUNDARIES.md)
- [Final batch workspace and acceptance records](combined/final-batches/README.md)
- [Batch 1 current diagnostic and unresolved pages](combined/final-batches/batch-01-diagnostic.md)
- [Batch 1 acceptance record and remaining exception](combined/final-batches/batch-01-acceptance.md)
- [Local and Drive pilot artifact organization](combined/google-slides-pilot/README.md)
- [Batch 1 Keynote order/build decoder](combined/audit_keynote_build_sequences.py),
  with [Introduction sequence audit](combined/final-batches/batch-01-introduction-build-sequences.csv)
  and [Fault/Error sequence audit](combined/final-batches/batch-01-fault-error-build-sequences.csv)
- [Build-state expander](combined/expand_batch_build_states.py),
  [small-pilot PPTX slide/package pruner](combined/prune_pptx_slides.py), and
  [Batch 1 build-state decisions and chunk map](combined/final-batches/batch-01-build-expansion.json)
- [Batch 1 Round 30 repair-asset builder](combined/build_batch01_round30_repair_assets.py)
- [Batch 1 live-order reorder planner](combined/plan_batch01_wip_reorder.py) — dry-run from a fresh 272-slide native readback; does not call Drive or edit Slides
- [Conversion runbook, pilot logs, and reusable repair rules](combined/SLIDE_CONVERSION.md)
- [Google Drive access, paced upload/export workflow, and visible Slides comment method](combined/GOOGLE_DRIVE_ACCESS.md)

## Branch and restart policy

The active working branch is `spring+2027+bianchi`. It starts at
`others/fall+2026` commit `900304aa` (November 15, 2026), the newest of the
four pre-existing course branches. `spring+2026`, `new-lab2-dev`, and
`project1-ai-policy` are ancestors of Fall 2026; the latter two changes are
already merged into Fall. Local tracking branches now exist for all four
source branches, so plain `git branch` lists them together with the new
working branch.

The Git config identifies `others` (`git@github.com:bendy/cs408.git`) as the
source remote and `bianchi` (`git@github.com:antoniobianchi333/cs408.git`) as
the Bianchi remote. **The user handles commits and pushes. Never commit or
push unless the user explicitly instructs it.** Do not push to either remote
without that explicit instruction; when a push is requested, use the Bianchi
remote if that is still what the Git config specifies.

Keep the new branch as a **restart kit**, not a second archive of every large
processed slide file. A future agent with this repository and access to the
documented Google Drive folder should be able to understand the goal, find the
authoritative sources, reproduce repairs, inspect maps and QA evidence, and
continue uploads. Add all current project Markdown, conversion/audit scripts,
source maps, manifests, compact comparison reports, and small evidence needed
to resume the work. Keep generated full-size PDFs, PPTX decks, page renders,
and extracted temporary source copies out of Git when they are large; store
durable processed/pilot decks and review PDFs in the documented Drive
`Pilots` folder, and final batch decks in the Drive root. Do not assume a local
untracked file is already on Drive: verify the Drive file by name, ID, and
metadata before relying on it. The precise inclusion rules and current branch
inventory are in [BRANCH_AND_HANDOFF.md](BRANCH_AND_HANDOFF.md).

## Working artifacts, scripts, and folders

- [Combined collection folder](combined/), [collection guide](combined/README.md),
  [source map CSV](combined/sources.csv), [source map JSON](combined/sources.json),
  [Fall 2026 source-version crosswalk](combined/source-version-crosswalk.csv),
  [Fall PDF metadata/page-count audit](combined/fall-source-metadata.csv), and
  [Fall Keynote source inventory](combined/fall-keynote-inventory.csv),
  [57-deck Fall/Spring topic audit](combined/source-deck-topic-audit.csv), and
  [branch-level source blob comparison](combined/source-branch-diff-audit.csv),
  generated by
  [audit_source_branch_diffs.py](combined/audit_source_branch_diffs.py), plus
  [Fall-page-to-current-slide report](combined/fall-current-text-overlap.csv),
  [current-slide-to-Fall-page report](combined/current-fall-text-overlap.csv),
  and [per-topic overlap summary](combined/fall-topic-overlap-summary.csv)
- [Final batch workspace](combined/final-batches/), including the
  [Batch 1 diagnostic findings](combined/final-batches/batch-01-diagnostic.md),
  [Round 39 expanded source/build map](combined/final-batches/batch-01-round39-expanded-map.csv),
  [WIP-to-candidate correspondence map (Round 41 contents)](combined/final-batches/batch-01-wip-round39-correspondence.csv),
  [WIP expansion-gap map (Round 41 contents)](combined/final-batches/batch-01-round39-wip-expansion-gaps.csv),
  [native speaker-note audit](combined/final-batches/batch-01-round45-native-note-audit.csv),
  [native source/build alignment overrides](combined/final-batches/batch-01-wip-visual-alignment-overrides.json),
  [full native WIP correspondence reconciler](combined/reconcile_batch01_wip_candidate.py),
  [dry-run native state-operation planner](combined/prepare_batch01_wip_state_plan.py),
  [speaker-note 9 pt and blank-note helper](combined/speaker_notes.py),
  [historical Round 37 source/build map](combined/final-batches/batch-01-round37-expanded-map.csv),
  Introduction [provisional page map](combined/final-batches/batch-01-introduction-provisional-page-map.csv),
  [candidate audit](combined/final-batches/batch-01-introduction-candidate-audit.csv),
  and [build-marker audit](combined/final-batches/batch-01-introduction-build-marker-audit.csv),
  Fault/Error [provisional page map](combined/final-batches/batch-01-fault-error-provisional-page-map.csv),
  [candidate audit](combined/final-batches/batch-01-fault-error-candidate-audit.csv),
  and [build-marker audit](combined/final-batches/batch-01-fault-error-build-marker-audit.csv),
  durable sequence/build maps, plus the
  [alignment audit script](combined/audit_batch_source_alignment.py) and
  [unmatched-slide contact-sheet script](combined/render_unmatched_contact_sheets.py),
  [mapped source/output review-sheet script](combined/render_batch_review_contact_sheets.py),
  [Keynote build-marker audit](combined/audit_keynote_build_markers.py), and
  [batch-candidate builder](combined/build_batch_candidate.py) with its
  [Batch 1 input manifest](combined/final-batches/batch-01-inputs.json), plus
  [Batch 1 Introduction text repair](combined/repair_batch01_introduction.py),
  [Batch 1 Fault/Error repairs](combined/repair_batch01_fault_error.py),
  [Round 53 vector-layer build repair](combined/repair_batch01_fault_error_page65_states.py),
  [Round 55 page-73 vector-layer build repair](combined/repair_batch01_fault_error_page73_states.py),
  [Round 56b full-page review record](combined/final-batches/batch-01-round56b-full-page-review.csv), and
  [Round 30 source-picture repair assets](combined/build_batch01_round30_repair_assets.py),
  [page 18 image/build reconstruction](combined/prepare_intro_page18_build.py),
  [current WIP order planner](combined/plan_batch01_wip_reorder.py), and
  [Round 49 source/output comparison renderer](combined/render_batch_review_contact_sheets.py)
- [Legacy editable batch baselines](combined/) and their
  [batch manifest](combined/editable-parts-manifest.json). The manifest keeps
  the nine-part comparison mapping; generated PPTX/PDF inputs are rebuildable
  artifacts and belong under ignored `.build/` when present. They are not the
  final 16 Google Drive batches.
- [Pilot artifacts folder](combined/google-slides-pilot/), including the
  [pilot folder guide](combined/google-slides-pilot/README.md),
  [Round 2 rebuild](combined/google-slides-pilot/rebuild_round2.py),
  [Round 4 rebuild/helpers](combined/google-slides-pilot/rebuild_round4.py),
  [pilot rebuild script](combined/google-slides-pilot/rebuild_conversion_pilots.py),
  [Part 2 panel repair script](combined/google-slides-pilot/repair_part02_contrast_panels.py),
  [Part 2 media/z-order repair script](combined/google-slides-pilot/repair_part02_media_and_zorder.py),
  [Round 12 editable-supplement builder](combined/google-slides-pilot/rebuild_tcm_supplement_round12.py),
  [Round 13 Fall Lab 1 builder](combined/google-slides-pilot/build_fall_lab1_pilot_round13.py)
  and [Round 13 slide/build map](combined/google-slides-pilot/cs408-fall-project-1-pilot-round13-map.csv),
  [Round 14 older-topic map](combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-map.csv)
  and [Round 14 review folder](combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-review/),
  [Round 14 rev2 builder](combined/google-slides-pilot/build_concurrency_lab_round14_rev2.py),
  and [Round 14 rev3 builder](combined/google-slides-pilot/build_concurrency_lab_round14_rev3.py),
  [Round 15-to-16 repair script](combined/google-slides-pilot/repair_round15_keynote_layout.py)
  and the [Round 16 page map](combined/google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv),
  and [Round 16 review folder](combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review/),
  [Fall text-overlap audit script](combined/audit_fall_text_overlap.py),
  [source-deck topic audit script](combined/audit_source_deck_topics.py), and
  [older-topic selection audit](combined/older-topic-selection-audit.csv), plus
  [local conversion audit script](combined/google-slides-pilot/audit_conversion_pilot.py)
- [Legacy combined-slide manifest and mapping](combined/editable-parts-manifest.json)
  and [image-based part manifest](combined/import-parts.json). The generated
  combined PPTX/PDF files are not in this checkout; keep rebuildable binaries
  in ignored `.build/` rather than `out/combined/`.
- [Google Drive Pilots folder](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj)
  contains the historical pilot and disposable decks. The shared Drive
  folder root is reserved for final batch decks.
- [Temporary local render and audit work](.build/). Keep rebuildable PPTX,
  PDF, render, and transfer files here, ignored by Git. Keep durable scripts,
  maps, manifests, and compact reports in `combined/`; keep only small live
  test decks in Drive `Pilots` and full-batch WIP/accepted native decks in the
  shared Drive root.
- [Current Round 51 Google export and page-review artifacts](.build/batch-01/round51d-google-export/)
  are ignored and regenerable from the documented Drive export workflow.
- [Round 52 review images](.build/batch-01/round52-review/) are historical
  ignored scratch for outputs 210–216 and exact Fall Fault/Error PDF page 65.
- [Round 54–56b Google export and review artifacts](.build/batch-01/) are
  ignored scratch. The latest PDF is in
  `round56b-posttransform-google-export/`; the 34 full-deck contact sheets are
  in `round56b-full-review/`. See the durable [Round 56b page-review CSV](combined/final-batches/batch-01-round56b-full-page-review.csv).

## Current conversion status

**Required live status document:** keep the single editable Google Doc titled
`STATUS` directly in the CS 408 project Drive root, above `Pilots`. Refresh
it about hourly during sustained work and after major milestones. Keep sections
in this order: approvals needed; current code-usage percentages from
[`codex_usage.py`](../codex_usage.py); current work and near-term plan; complete
[manual-conversion list](MANUALLYCONVERT.md); complete [PLAN](PLAN.md). Use the
connected Drive tools only within the documented project folder. The existing
[STATUS Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
(ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`) is a native Google Doc in
the project root. Before requesting any permission, first try to update STATUS
with the exact blocked action and scope; if the write is itself blocked, use
the platform approval flow.

**Batch 1 checkpoint — 2026-11-29, after Round 57 validation:** the same native
WIP remains in the project root with 272 slides at revision
`LKa7qE7SnaYQHQ`. Drive metadata confirmed its native Slides type and project
root parent. Its display title still says “142 slides (Round 23)”; it is the
same deck, not a duplicate. The latest Google PDF is 272 pages, 8,082,562
bytes, SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`.

Rounds 54–56 repaired the final focused follow-up: outputs 224–225 body
alignment, outputs 240–246 vector-layer builds from exact Fall Fault/Error PDF
page 73, output 165's thought-cloud image region from PDF page 36, and title fit
across outputs 166–192. The diagram repairs keep titles and surrounding
objects editable; only the diagram/image region is raster-backed where needed.
Round 56b visually inspected all 272 mapped pages in 34 contact sheets against
the exact Fall Introduction/Fault/Error PDFs and decoded build order. No new
visual defect was identified in that sweep. The updated [page-level review
record](combined/final-batches/batch-01-round56b-full-page-review.csv) and the
`round56b_visual_review` column in the [272-row source/build map](combined/final-batches/batch-01-round39-expanded-map.csv) record all outcomes.
Intermediate builds are compared in cumulative decoded order when the source
PDF contains only the final state.

Output 29, native slide object `p26`, is the user-owned course schedule. It
remains unchanged and is recorded as an exception. Batch 1 is still
unaccepted; complete its exception and acceptance record before starting Batch
2. Do not edit `p26`. All 52 build-bearing slides are classified: 37 expand
into 198 cumulative states and 15 remain static. Round 46's native metadata
audit records 689 speaker-note runs at 9 pt across all 272 slides, including
411 blank-note anchors; do not inspect notes visually.

The user confirmed that native Slides `insertComment` with the target page
object ID created visible “my test comment 3” on slide 1. Drive file-level
comments did not appear as slide comments; this annotation method is not a
slide repair. See the [Round 48 comment workflow](combined/SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).

No permission approval is pending. Google Drive “Allow all tools” and the
session-wide project `libreoffice --headless` authorization are active. The
latest successful usage-script reading this session was `5h 97% left · weekly 62% left` at 2026-11-29 16:32 UTC. The sandbox attempt exited while loading the Codex CLI status screen; the usage read succeeded through the platform's elevated-command flow after STATUS recorded the exact command and scope.

For details, see the [Batch 1 diagnostic](combined/final-batches/batch-01-diagnostic.md),
[Round 54–56 runbook](combined/SLIDE_CONVERSION.md#round-54--fault-error-page-69-body-alignment),
[current plan](PLAN.md), and [Drive access guide](combined/GOOGLE_DRIVE_ACCESS.md).
All 16 batches remain the required course sequence.

## Fall 2026 study guide

The historical study guide has 1,838 pages. Its generated PDF is not in this
checkout and is separate from the active slide-conversion inputs. It opens with a
six-page quick review and linked contents. Nine course maps highlight the
current section and link to its lectures and exercises.

### Recommended four-part split

| Part | Pages in the full guide | Content |
| --- | ---: | --- |
| 1. Foundations and coverage (recorded local artifact: `cs408-study-guide-1.pdf`; may be absent from this checkout) | 1–485 (485 pages) | Quick review, contents, syllabus, test design, input space partitioning, control flow, data flow, and logic coverage. |
| 2. Mutation, oracles, fuzzing, and minimization (recorded local artifact: `cs408-study-guide-2.pdf`; may be absent from this checkout) | 486–974 (489 pages) | Mutation testing, test oracles, property-based testing, Midterm 1 practice, fuzzing, Project 1, and delta debugging. |
| 3. Symbolic execution, regression, and advanced topics (recorded local artifact: `cs408-study-guide-3.pdf`; may be absent from this checkout) | 975–1489 (515 pages) | Symbolic and concolic execution, regression and integration testing, Midterm 2 practice, concurrency, static analysis, verification, and Project 2. |
| 4. Final review and supplemental topics (recorded local artifact: `cs408-study-guide-4.pdf`; may be absent from this checkout) | 1490–1838 (349 pages) | Course review, a practice final with worked solutions, and earlier material on bug reporting, production coverage, concurrency testing, record and replay, deterministic execution, and static testing tools. |

Parts 2–4 begin on existing course maps at natural changes of topic. The first
part builds the vocabulary and coverage criteria. The second pairs automated
test generation with the fuzzing project. The third keeps the remainder of
the main course sequence together. The fourth starts with the final review
and groups the optional older material behind it.

The parts preserve the original page order, course maps, and bookmarks for
their sections. PDF page labels keep the full guide's numbering. Keep the four
files together for links between parts. Some browser PDF viewers block links
to sibling files. The full guide provides continuous navigation in those
viewers.

### Course sources

The branch check at build time found four GitHub branches. The guide uses
`fall+2026` as its primary source. Both development branches,
`new-lab2-dev` and `project1-ai-policy`, were already merged into Fall.
The older Spring-centered collection is a candidate inventory, not a final
selection. Check Fall's complete Keynote inventory before calling any older
topic absent: Fall has Keynotes for concurrency, Static Analysis, verification,
and final review even where a matching PDF export is missing.

The main sequence includes all 19 numbered Fall lecture PDF exports, the
syllabus, six numbered homework sets including the Homework 6 draft, 13
quizzes, two lab handouts, and both Fall midterms with their practice versions.
The Fall lecture PDFs were exported from August through November 2026, later
than the January–August 2026 Spring-centered Keynote candidates. Treat Fall
content as authoritative for every topic it covers; include older material
only as a complete topic Fall does not cover, with its source and rationale
recorded in the [crosswalk](combined/source-version-crosswalk.csv). The
active branch already contains the Fall PDFs and 57 Keynote decks in
`slides/`; see the [PDF audit](combined/fall-source-metadata.csv) and
[Keynote inventory](combined/fall-keynote-inventory.csv).
Exercises and readings appear near the corresponding topics.

The selection rule is topic-level: use the complete Fall source for every
topic Fall covers; add Spring material only for a complete topic absent from
Fall. Do not cherry-pick older slides, examples, or subtopic supplements from
within a Fall-covered topic. Keep older sources in the crosswalk as comparison
and provenance evidence. Fall updates Introduction administration and uses
rocket, power-grid, and cloud-outage examples. The Spring Keynote has the
incorrect label “Therac-35,” while its paired PDF page 27 scans Nancy
Leveson's Therac-25 article; the isolated older page and generic casualty
transition are excluded because Fall supplies the complete Introduction
topic. Older failure examples are not added to Fall Fault/Error/Failure or
Regression Testing. The older integration-testing overview is not appended to
Fall Test Anatomy. The syllabus has no dedicated bug-reporting lecture, but
the Fall branch retains a complete newer Bug Reports and Triage deck updated
October 25, 2026; the two older Spring decks are comparison-only against it.
The newer deck retains February Project 1 and March midterm announcements that
must be corrected before conversion. Older slides 1831–1840 contain JPL coding standards and
Clang/cppcheck examples, while Fall has a current Static Analysis Keynote but
no PDF export in the 20-PDF set. Export and inspect that complete Fall source;
do not append selected older examples to it. See the
[crosswalk](combined/source-version-crosswalk.csv) and [current plan](PLAN.md)
for evidence and remaining checks. The Fall Static Analysis Keynote itself
still contains April 24 Project 2/HW5 announcements in three agenda-slide
variants; replace them with the current syllabus dates (HW6: Dec 4 at 6 PM;
Project 2: Dec 6). See the
[conversion runbook](combined/SLIDE_CONVERSION.md#static-analysis-and-coding-standards-source-review).
The older three-deck syntax-based-testing unit (combined slides 1222–1318) is
excluded: Fall Fuzzing and Mutation Testing cover its main grammar-based
input-generation, invalid-input mutation, and program-mutant lessons. Its
TSC/PDC/DC grammar-coverage criteria are isolated additions within those
Fall-covered topics, so they do not justify bringing the older 97 slides
forward. This content comparison is recorded in the
[older-topic audit](combined/older-topic-selection-audit.csv) and
[source-deck audit](combined/source-deck-topic-audit.csv).
The Fall Fault/Error/Failure deck's pages 31–62 include ordered execution-state
builds, followed by updated RIPR/revealability, a possibility table, and a
second exercise. Its older 2025 candidate section is mostly superseded.
Fall is the complete selected source for Test Case Minimization. Round 12
revision 2 reconstructed four older pages as a technical conversion pilot;
those pages are not selected for final content because they are an isolated
supplement inside a Fall-covered topic. The 49-page Fall lecture still needs
its own editable conversion. See the
[crosswalk](combined/source-version-crosswalk.csv) and
[detailed review](combined/SLIDE_CONVERSION.md#test-case-minimization-source-review).
The first symbolic-execution visual audit also corrected a misleading old
candidate range that mixed logic/CACC, symbolic execution, concolic execution,
and a MultiNyx hypervisor case study; those parts are now mapped to their
respective Fall topics while older-content decisions remain open. See the
[revised crosswalk](combined/source-version-crosswalk.csv) and
[review notes](combined/SLIDE_CONVERSION.md#symbolic-execution-and-concolic-source-review).
The older ISP map was also corrected: source slides 1831–1840 are Mars code
and static-analysis material, not ISP; the topic starts at 1841. Fall is the
selected complete ISP topic; older Multiple Base Choice and Iterator exercise
slides are not added as isolated supplements. See the
[ISP review](combined/SLIDE_CONVERSION.md#input-space-partitioning-source-review).

