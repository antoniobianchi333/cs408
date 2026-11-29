# Fresh-session prompt — resume the CS 408 slide conversion

You are resuming the CS 408 slide-conversion project in a new session or on a
different machine. The user's goal is in [`GOAL.md`](GOAL.md). Treat that goal
as active work: **keep working until all 16 final batches are converted,
uploaded to Google Drive, and verified. Do not stop at a pilot, plan, or
partial batch. Do not edit `GOAL.md` unless the user explicitly asks.**

## Check permissions at the beginning; update STATUS before any request

At the start of a new session, check which permissions are active. Do not send
an ordinary chat approval question. Request only a permission that is actually
missing and needed before using Drive or running LibreOffice. Before any such
request, first try to update the live `STATUS` Doc with the exact blocked
action and scope; if that update is itself blocked, use the platform's real
approval flow for the blocked operation. The request should cover:

- Google Drive connector access to read and edit the CS 408 project folder
  through the dedicated connected account. Use Drive only within the documented
  project folder, even if the connected account can see other files.
- One session-wide authorization for every project `libreoffice --headless`
  command, including conversions beyond PDF export. Use the platform's
  permission flow when it requires explicit approval; after approval, do not
  ask again during that session.

If a permission is already active, do not request it again. Continue
independent local work while an actual platform approval is pending. Do not ask
permission to stage, commit, or push; the user handles Git publishing. The last
confirmed Google Drive plugin setting is “Allow all tools.” Check whether it
remains active in a new session. Even with that setting, keep project
operations limited to the CS 408 folder.

## Read first

Read these files before making changes:

1. [`out/README.md`](out/README.md) — project rules, status, and navigation.
2. [`GOAL.md`](GOAL.md) — completion criteria and operating rules.
3. [`out/PLAN.md`](out/PLAN.md) — ordered tasks and estimates.
4. [`out/BRANCH_AND_HANDOFF.md`](out/BRANCH_AND_HANDOFF.md) — Git payload and
   restart policy.
5. [`out/combined/BATCH_BOUNDARIES.md`](out/combined/BATCH_BOUNDARIES.md) — the
   completed 16-batch outline and whole-topic rules.
6. [`out/combined/SLIDE_CONVERSION.md`](out/combined/SLIDE_CONVERSION.md) — conversion
   and repair evidence, especially Rounds 24–52, including the visible native
   Slides comment method and the Round 51/52 image-mask lessons.
7. [`out/combined/GOOGLE_DRIVE_ACCESS.md`](out/combined/GOOGLE_DRIVE_ACCESS.md) — Drive
   access, file organization, pacing, export, and no-curl rules.
8. [`out/combined/final-batches/README.md`](out/combined/final-batches/README.md) and
   [`out/combined/final-batches/batch-01-diagnostic.md`](out/combined/final-batches/batch-01-diagnostic.md)
   — Batch 1 map, status, repairs, and open issues.
9. [`out/combined/repair_batch01_introduction.py`](out/combined/repair_batch01_introduction.py),
   [`out/combined/prepare_intro_page18_build.py`](out/combined/prepare_intro_page18_build.py),
   and the linked batch build/repair scripts — reproducible repair entry
   points, including restoration of the page 18 image omitted by a clean
   reassembly.
10. [`out/combined/speaker_notes.py`](out/combined/speaker_notes.py) — ensures
    every PPTX slide has a 9 pt speaker-note run, including slides with no
    source notes.
11. [`out/combined/plan_batch01_wip_reorder.py`](out/combined/plan_batch01_wip_reorder.py)
    — validates a fresh 272-slide native order against the source/build maps
    and simulates the separate final position requests.

The main `out/README.md` is the navigation hub and must link every relevant project
Markdown file, script, map, and artifact folder. Update it and the PLAN as the
work changes. Refresh PLAN about hourly during sustained work and at each major
milestone.

Maintain one native Google Doc titled `STATUS` directly in the CS 408 project
Drive folder root, above `Pilots`. Create it if absent; verify its exact file
metadata before editing. About hourly during sustained work and after major
milestones, refresh that same document in this order: approvals needed (or
none), current 5-hour and weekly usage percentages from the root
[`codex_usage.py`](codex_usage.py) script, current work and near-term plan,
the full contents of `out/MANUALLYCONVERT.md`, and the full contents of
`out/PLAN.md`. Read the local sources for each refresh, and link the verified
Google Doc from `out/README.md`.

The current verified `STATUS` Doc is
[`STATUS`](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit),
Drive ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`, parent folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`.

## Verify this checkout and Drive state

- Check `git branch --show-current`, `git status --short`, and the current Git
  config for information. The intended work branch is `spring+2027+bianchi`.
  Do not change remotes/config. The user handles staging, commits, and pushes;
  **do not commit or push**.
- The user will add and commit the project changes. Ensure all durable scripts,
  maps, manifests, and documentation are tracked or visible as intended. Do not
  add generated full-size PPTX/PDF/render outputs from `.build`.
- The current `out/.build/` directory is ignored scratch space and may be
  missing on this machine. Do not treat local `.build` paths below as durable
  handoff artifacts. Regenerate temporary outputs from tracked scripts and
  authoritative sources as needed.
- Read `codex_usage.py` and use it for every `STATUS` refresh. The working
  checkout may show it as untracked; do not overwrite or remove it.
- Recheck Google Drive through the connected Drive/Slides tools. Use only the
  project folder
  [`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`](https://drive.google.com/drive/folders/16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn)
  for full batch decks; small tests belong in its `Pilots` subfolder
  [`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj).
  Read the exact current Drive metadata before acting; do not rely on a file
  name alone.
- Keep Drive operations serial, with at least 5.5 seconds between calls. Do
  not enumerate unrelated Drive contents. **Never use `curl` or another shell
  or network downloader** for Drive files or signed references. Follow the
  connected export helper in the Drive guide and its bounded
  `include_base64: true` compatibility path.
- Keep the existing 272-slide Batch 1 WIP in the shared root and repair that
  same native presentation in place. Read its current metadata and revision
  before edits; never create a duplicate full-batch deck or move it into
  `Pilots`. Use `Pilots` for small isolated tests only. Read back changed
  native objects, export one fresh Google PDF after a repair set, and inspect
  affected pages against the matching Fall PDF. For a new batch, upload one
  clearly named `WIP - needs fixes` deck directly to the shared root, then
  rename it only after the full acceptance review.
- Set speaker-note text to 9 pt on every slide, including slides with no
  authored notes. The builder creates a notes page with one ordinary-space
  run on an empty body and explicitly styles every run to 9 pt. Confirm by
  native note-text readback only; do not inspect notes visually.

## Current Batch 1 state (handoff snapshot: 2026-11-29, Round 52 review)

The source-selection audit and 16 conceptual boundaries are complete. Use
Fall 2026 sources wherever they cover a topic; include only the six complete
older-only units selected in the audits. Do not redo content selection or
split original decks/topics.

Batch 1 is the only active final batch and is **not accepted**. The same native
Google Slides WIP remains in the project Drive root:

- Deck ID: 1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME
- URL: https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit
- Last confirmed native state: 272 slides at revision `YbHUrFZtRmlgDw`, in the
  exact candidate order. A fresh readback on 2026-11-29 confirmed 272 slides;
  object `p26` is output 29, `p32` is output 35, `p67` is output 97, and `p87`
  is output 130. Re-read metadata and revision before every further write.
- Its title still says 142 slides (Round 23); it is the same WIP, not a
  duplicate. Keep it in place and do not rename before acceptance.
- Round 51 exported the repaired WIP to
  `out/.build/batch-01/round51d-google-export/presentation.pdf`: 272 pages,
  7,960,165 bytes, SHA256
  `38141d264aa98137f2591955bcdca7a6c8b4c3612850c763edfec117968200bb`.
  Round 49 compared every page against mapped Fall PDFs. Round 50 repaired
  outputs 35, 97, and 130; Round 51 repaired and reviewed outputs 64–72 against
  exact Fall Introduction PDF page 26. Twelve editable test-oracle labels were
  fixed, 16 off-slide paths removed on outputs 64–71, and the malformed
  feedback-loop arrow on those states was replaced by a source-derived RGBA
  crop. Output 72's final diagram matches the PDF. The reference PDF contains
  no intermediate states; these were checked for event order and cumulative
  progression. Output 131 remains correct.
  Outputs 34–36, 96–98, and 129–132 were checked for continuity. The 142-page
  Round 34 PDF is historical. Earlier repairs on outputs 2, 30, 58, and 59
  and 276 blank-bullet removals across 132 slides remain confirmed.
  Round 48 confirmed that a visible slide comment must be created with native
  Slides `insertComment` on the page object ID; the user verified it on slide
  1. This comment did not change slide content or the review baseline. See the
  [comment workflow](out/combined/SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).
  The user reconfirmed on 2026-11-29 that “my test comment 3” is visible in
  the Slides UI; this confirmation required no further Drive write.

Round 52 re-read metadata and native slides: the same 272-slide WIP remains in
the project root at revision `YbHUrFZtRmlgDw`, with the same order and no write
in this round. The Round 51 Google PDF was rendered at 120 dpi for outputs
210–216 against exact Fall Fault/Error PDF page 65. Outputs 210–211 have
mask-generated gaps through diagram outlines and clipped “Infects” and
“Propagates” fragments. Native readback shows an editable title plus one
full-width diagram crop, so the defect is inside the crop/mask. Outputs
212–216 progress toward output 216, which matches the final PDF; the source
PDF does not contain the intermediate states. No repair or new full export
occurred, so all seven map review rows remain open. See the Round 52 runbook
entry and diagnostic before continuing.

The un-repaired source PPTX slide 90 also renders with severe connector/text
overlaps in local LibreOffice. Keep the source-PDF diagram crop and editable
title; correct masks from visible object footprints. The first shape-aware
preview still had gaps and was not uploaded.

Round 43 applied 130 duplicates and 617 phase-one edits in place. Native
readback found all 272 planned slide IDs exactly once, including the repaired
Introduction page 26 diagram on state 9/9. The user-owned schedule slide,
object p26, was not targeted and maps to candidate output page 29. All 52
build-bearing slides are classified: 37 expand into 198 cumulative states and
15 remain one final static slide. Every original source PDF page is represented.

The 272-request order plan listed every final slide ID once: 129 actual moves
and 143 same-position no-ops. Round 44's Pilot control confirmed a
same-position move was accepted. Round 46 verified all 272 notes pages and
speaker-note objects; all 689 native runs are explicitly 9 pt, including 411
blank-note anchors. The per-slide counts are in
[`batch-01-round45-native-note-audit.csv`](out/combined/final-batches/batch-01-round45-native-note-audit.csv).
Notes are verified by metadata only; never inspect them visually. Round 45
applied the final positions and a second 272-slide readback matched candidate
order. The user-owned schedule object `p26` is at output 29 and its content
was not changed. Round 49 confirmed the earlier repairs on outputs 2, 30, 58,
and 59 and the 276 blank-bullet removals. Round 50 repairs on outputs 35, 97,
and 130 were verified against exact Fall sources; output 131 matches its
source. Round 51 repaired and reviewed outputs 64–72 against Fall Introduction
PDF page 26; follow-up remains open for outputs 210–216, 240–246, and title
fit across 166–192. Batch 1
remains unaccepted; do not report a fixed-slide repair percentage yet.

For STATUS, the latest usage read was `5h 70% left · weekly 65% left` at
2026-11-29 03:14 UTC, successfully using the approved command prefix without
escalation. The 03:08 reading was `5h 72% left · weekly 66% left`, and the
02:44 reading was `5h 73% left · weekly 66% left`; the earlier
02:13 reading (`5h 78% left · weekly 66% left`) followed a 02:02 sandbox
failure and successful platform approval. The command prefix is active; no
Drive or LibreOffice approval is pending.
Before any future permission request, first try to update STATUS with the
exact blocked action and scope.

For conversion and repair rules, follow the consolidated
[conversion runbook](out/combined/SLIDE_CONVERSION.md), the
[Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md), and
the current [plan](out/PLAN.md). The live STATUS Doc is linked from
[out/README.md](out/README.md).

## Immediate work — finish Batch 1

1. Read the Round 52 diagnostic and repair record. Refresh Drive metadata and
   revision before any write; continue in the same root WIP.
2. Repairs on outputs 35, 64–72, 97, and 130 are complete and reviewed.
   Repair the masks on outputs 210–211, review all states 210–216, then
   continue the remaining build/title follow-up in the diagnostic; never
   edit schedule object `p26` (currently output 29).
3. After each consolidated repair set, read back changed objects, export one
   fresh Google PDF, and inspect repaired pages and neighboring build states
   against the mapped exact Fall sources. Verify all 272 slides and 9 pt note
   metadata; never inspect speaker notes visually.
4. Finish the defect/exception log and acceptance record. Start Batch 2 only
   after every Batch 1 check passes.

## Repair route to use

Use local PPTX repairs to create reproducible source content and to fix
content, media, or structural issues that must survive import. After a full
batch is uploaded, treat that same native Google Slides deck as the live
surface for confirmed visual-only fixes; avoid re-importing the whole deck for
each adjustment. Rebuild and reconcile the WIP only when source content, build
states, slide order, or structure changes, or when the evidence shows a local
repair is needed to preserve the intended result through import. The paired
page 2 and page 68 tests are evidence for local source repair in those cases;
page 17 and page 24–25 show where native Google edits address import-specific
differences. Record which route each repair used in the
[Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md) and
[conversion runbook](out/combined/SLIDE_CONVERSION.md).

Do not stop after this handoff document is read. Continue the conversion work
until the completion criteria in `GOAL.md` are met. Report progress briefly,
update the docs as reality changes, and ask the user only when a genuinely
blocked decision or missing source requires their input.
