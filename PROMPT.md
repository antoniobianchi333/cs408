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
   and repair evidence, especially Rounds 24–57, including the visible native
   Slides comment method, vector-layer build repair, and export-render timeout recovery.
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

## Current Batch 1 state (handoff snapshot: 2026-11-29, Round 57 validation)

The source-selection audit and all 16 conceptual boundaries are complete. Use Fall 2026 sources wherever they cover a topic; include only the six complete older-only units selected in the audits. Do not redo the audit or split source decks/topics.

Batch 1 is the only active final batch and remains **unaccepted**. Keep repairing the same native WIP in the project Drive root; do not duplicate it or move it into `Pilots`.

- Deck ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`; [open the presentation](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit).
- Fresh Drive metadata verified the project-root parent and native Slides type. The latest native readback has 272 slides in final candidate order at revision `LKa7qE7SnaYQHQ`. The displayed file title still says “142 slides (Round 23)”; this is the same WIP. Read metadata/revision before every further write.
- The latest Google PDF is `out/.build/batch-01/round56b-posttransform-google-export/presentation.pdf`, 272 pages, 8,082,562 bytes, SHA256 `7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. Google delivered it through the documented connector export path; no shell downloader was used.
- Round 54 repaired/checked body alignment on outputs 224–225. Round 55 repaired outputs 240–246 from exact Fall PDF page 73 using SVG vector-layer filtering; the source-derived diagram regions are image-backed while native titles remain editable. The tracked helper is [`repair_batch01_fault_error_page73_states.py`](out/combined/repair_batch01_fault_error_page73_states.py).
- Round 56 repaired the thought-cloud image region on output 165 from exact Fall Fault/Error PDF page 36; the surrounding title and cloud remain editable. The same native image was replaced and its transform checked after replacement. The Modeling Computations title on outputs 166–192 now fits on one line; output 166 readback confirms the native title style.
- Round 56b inspected all 272 current Google PDF pages across 34 mapped contact sheets, with focused high-resolution checks on the repaired sequences. No new visual defect was identified. The source/build map now has a `round56b_visual_review` column and the 272-row [full-page review record](out/combined/final-batches/batch-01-round56b-full-page-review.csv). Intermediate states are compared with decoded build order when a source PDF contains only the final state.
- Round 57 reran package and order validation against the current native readback. The candidate now has 272 linked note pages and 405 note-body runs explicitly at 9 pt (284 nonblank, 121 blank). All 155 populated note bodies match the Round 40 comparison package; the 117 missing relationships were blank. All internal relationships resolve and ZIP integrity passes. Reconciliation matched all 272 slides in order, with zero changed mappings and zero gaps. The generated validation package and readback are ignored under out/.build and must be regenerated if needed. The review CSV has 271 pages with no new defect and one user-owned exception; do not describe that as a repair percentage.
- The current source-deck divider slides are outputs 1 and 85 (native objects p1 and p63). Output 63 is an Introduction build state; the old page-63 divider position came from the pre-expansion 142-slide WIP.
- Output 29 / native slide object `p26` is the user-owned course schedule. It remains unchanged and is documented as the outstanding user-owned exception. Do not edit it. Do not begin Batch 2 before Batch 1 passes its acceptance gate.
- Round 46's native metadata audit verified all 689 speaker-note runs on the 272-slide deck at 9 pt, including blank-note anchors. Keep that setting on every slide and confirm note styling by native readback only; never inspect notes visually.
- Round 48 verified the visible slide-comment workflow: use native Slides `insertComment` with the page object ID; the user confirmed “my test comment 3” is visible on slide 1. Drive file-level comments are not slide-anchored.
- No permission approval is pending. Google Drive “Allow all tools” and session-wide project `libreoffice --headless` authorization are active. The latest usage-script reading was `5h 97% left · weekly 62% left` at 2026-11-29 16:32 UTC. The sandbox run exited while loading the Codex CLI status screen; after updating STATUS with the exact command and scope, the same usage read succeeded through the platform's elevated-command flow.

See the [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md), [Round 54–57 runbook entries](out/combined/SLIDE_CONVERSION.md#round-54--fault-error-page-69-body-alignment), and [current plan](out/PLAN.md). The full-page review and local package/order checks are done; the user-owned schedule disposition still needs completion before Batch 1 acceptance and Batch 2.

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
