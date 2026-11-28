# Branch and restart-kit policy

**Purpose:** keep the Git branch small enough to use and complete enough that a
new agent can restart the conversion work with this repository and access to
the documented Google Drive folder.

## Branch facts

The active branch is `spring+2027+bianchi`. It was created from
`others/fall+2026` at commit `900304aa07d6b7fd75bdef23e5ef8c3fc7115b60`, dated
November 15, 2026. This is the newest of the four pre-existing branch tips
checked on November 25, 2026. The Fall branch contains the Spring 2026 history,
`new-lab2-dev`, and `project1-ai-policy` as ancestors; the lab and Project 1
branches have been merged into Fall.

Local tracking branches have been created for all source branches so that a
plain `git branch` lists the full set:

| Local branch | Upstream/source | Tip checked on 2026-11-25 | Relationship |
| --- | --- | --- | --- |
| `spring+2027+bianchi` | Created from `others/fall+2026` | `900304aa` at creation | Active restart-kit branch |
| `fall+2026` | `others/fall+2026` | `900304aa` | Newest source branch; includes merged changes below |
| `spring+2026` | `others/spring+2026` | `ea36051` | Ancestor of Fall |
| `new-lab2-dev` | `others/new-lab2-dev` | `6d030b0` | Merged into Fall |
| `project1-ai-policy` | `others/project1-ai-policy` | `24c05ab` | Merged into Fall |

Branch-tip timestamps and ancestry are facts from this check, not a rule that
branch names predict freshness. For future work, compare commit tips and
ancestry before choosing a base. The `spring+2027+bianchi` branch is a
working name; it does not assert that the content is a finalized Spring 2027
course offering.

The local Git config names `others` (`git@github.com:bendy/cs408.git`) as the
source remote and `bianchi` (`git@github.com:antoniobianchi333/cs408.git`) as
the Bianchi remote. **The user normally handles commits and pushes. Never
commit or push unless the user explicitly instructs it.** Never push by
default; if a push is explicitly requested, confirm the configured remote and
use `bianchi` only when that remains the requested destination. The user may
change Git config; read the current config before any future remote operation.
Preparing selected changes in the Git index for review is acceptable; leave
large generated artifacts unstaged, and leave commit creation to the user.

## What belongs in Git

Treat this branch as a **restart kit and reproducible workflow**, not a mirror
of every large source or processed slide binary. Add and keep current:

- Every project README, plan, runbook, Drive guide, and handoff note that
  explains the task, source selection, conversion process, QA, upload layout,
  and remaining work.
- Conversion, repair, audit, and manifest-generation scripts needed to
  reproduce a result. Include their inputs/outputs, dependencies, and exact
  invocations in documentation.
- Compact source and output maps, batch manifests, page-to-source/build maps,
  crosswalks, and small machine-readable reports that preserve provenance or
  explain a repair.
- Small representative evidence only when the result cannot be reconstructed
  from the source and the script. Prefer a concise report or crop over a full
  render set.
- Apply the user's global note-typography rule in every batch: set speaker
  notes to 9 pt on every slide, including slides without authored notes.
  Preserve existing note content. Give an empty notes body an editable
  ordinary-space run styled at 9 pt, then confirm by native text readback.
  Never inspect notes visually.
- Source material required to reproduce the work when it is not already
  available from the chosen base branch or another documented authoritative
  source.

Do not add large generated PDFs, whole-deck PPTX files, repeated pilot
revisions, page-render directories, temporary extracted PDFs, LibreOffice
profiles, or other rebuildable scratch files merely to make the checkout look
complete. Keep temporary material in `out/.build/` and untracked. Keep large
durable processed artifacts in the Google Drive project folder when their
Drive copies have been verified. Store pilots and disposable tests under the
Drive `Pilots` subfolder; put every full-batch deck, including WIP versions,
directly in the shared Drive root, one level above `Pilots`. Name unfinished
decks `WIP - needs fixes`, keep improving the same native presentation there,
and rename it as an accepted batch only after full verification. The Drive
`Pilots` folder is only for small isolated tests; never store a full batch
there.

Do not infer that an untracked local file is safely preserved in Drive. Before
relying on a large artifact as handoff storage, confirm its exact Drive file
name, ID, type, parent folder, and size through the connector, then record the
link and evidence in the relevant README/runbook entry. If no verified Drive
copy exists and a pilot artifact is needed to reproduce or review a result,
upload it to `Pilots` before omitting it from Git only when it is a small test
set. Full-batch WIP and accepted decks go directly in the shared folder root,
not `Pilots`. Avoid duplicate uploads; inspect the
folder and metadata first, and pace all Drive operations as described in
[`combined/GOOGLE_DRIVE_ACCESS.md`](combined/GOOGLE_DRIVE_ACCESS.md).

## What a restarting agent must be able to do

With this repository and authorized Google Drive access, a new agent should
be able to:

1. Read [`README.md`](README.md) first and follow its links to the live plan,
   branch policy, collection guide, conversion runbook, and Drive guide.
   Use [`GOAL.md`](../GOAL.md) as the `/goal` objective; do not edit it unless
   the user explicitly asks. Use [`PROMPT.md`](../PROMPT.md) as the first-session
   prompt. The ignored
   `out/.build/` tree is temporary and may not exist on the new machine.
2. Identify the newest authoritative course source. The current branch tree
   already contains the Fall source PDFs at `slides/f26-pdfs/` and the Keynote
   decks at `slides/`; it is based on the Fall tip `900304aa`. The 20-PDF
   metadata audit and 57-Keynote inventory are linked from the collection
   guide. Use `git archive HEAD <paths>` only when a separate temporary copy
   is useful; do not copy these large sources into `out/` or duplicate them in
   new Git commits.
3. Rebuild pilot/editable candidates using the tracked scripts and maps, then
   verify source order, content, animation states, package integrity, native
   Google Slides structure, and Google-rendered PDF visuals.
4. Find verified durable pilot artifacts in Drive `Pilots` and distinguish
   them from final decks in the Drive root. Use the Drive guide for account
   setup, low-rate API calls, no-curl transfer, and export limits.
5. The 57-row source-selection audit and 16 conceptual batch boundaries are
   complete; do not repeat content selection or rebalance whole topics.
   Prefer Fall sources wherever Fall covers a topic and include the six
   complete older-only units recorded in the older-topic audit.
6. Batch 1 is active and not accepted. Its same native WIP is in the shared
   Drive root with 272 slide IDs at revision `iFundVtnBZdjXg`. Round 45's
   native order readback matches all 272 IDs in exact candidate order. Round
   47 exported the current Google PDF: 272 pages, 7,810,323 bytes, SHA256
   `194c88d6041aa3c52823ffadd16cb3e25f80809a71ea4ad8d784237bd27f3ecf`.
   Contact sheets compared all pages with the mapped exact Fall PDFs and found
   a repair queue. This is a first-pass review, not acceptance. The Round 34
   export is historical. Inspect the
   [Batch 1 diagnostic](combined/final-batches/batch-01-diagnostic.md) and
   [PLAN.md](PLAN.md) before continuing.
   All 52 build dispositions are complete: 37 source slides expand into 198
   cumulative states and 15 remain one final static slide. The local
   272-slide candidate and map pass package/order checks. Its PPTX is
   41,741,711 bytes (SHA256
   `3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`);
   its 272-page diagnostic PDF is 5,228,469 bytes (SHA256
   `86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`).
   Round 43 integrated 130 generated states and 617 phase-one edits into the
   same WIP. Round 45 applied 129 moves and 143 same-position no-ops; native
   readback confirms all 272 planned IDs exactly once,
   including Introduction page 26's state 9/9 diagram image; schedule object
   `p26` was not targeted and maps to candidate output 29; the reorder did not
change its content. Round 46 verified all 272 native notes pages and all 689
speaker-note runs at 9 pt, including 411 blank-note anchors; see the
[per-slide notes audit](combined/final-batches/batch-01-round45-native-note-audit.csv).
The deck needs object-level diagnosis and repairs, a fresh post-repair export
and visual check, and acceptance evidence. Round 47 found output 2 cover
layering, output 30 title wrapping, a missing screenshot at 58, unexplained
text at 59, recurring empty bullet markers, build diagram issues across
outputs 64–72, 210–216, and 240–246, and title wrapping across 166–192. Output
35's arrow direction needs high-resolution confirmation. Output 29 is the
user-owned schedule slide `p26`; do not edit its content. The Round 40 notes
check confirmed 339
   native 9 pt runs on the original 142 slides; the local 272-slide package
has 117 blank-note anchors. Round 46 confirms native 9 pt styling on all 689
runs, including the cloned notes. Never inspect notes visually. Do not report a
   repaired-slide percentage until the full Google visual review is complete.
   Keep the same full-batch deck in the root, and keep only small tests in
   `Pilots`. Continue through Batch 16; a pilot or partial batch is not
project completion. The current planner emits 272 order requests with each
final slide ID once: 129 moves and 143 same-position no-ops. Round 44 sent a
   same-position request for Pilot slide `p1` at index 0; Google accepted it.
   Readback at revision `mwVhbcO6V10VyA` confirmed the original order of all 11
   Pilot slides. The [live-order planner](combined/plan_batch01_wip_reorder.py)
   generated 129 moves and 143 no-ops from the pre-write WIP order. Round 45
   applied them, and the post-write readback at `iFundVtnBZdjXg` exactly matches
   the candidate sequence.
7. Resolve missing source references as they affect the active batch; manual
   PDF exports are a last resort, and [`MANUALLYCONVERT.md`](MANUALLYCONVERT.md)
   currently has no requests.
8. Aim for batch PDFs below 10 MB where whole-topic boundaries allow. Do not
   run a standalone large-file test. If a real complete batch exceeds the
   direct export limit, use the documented no-curl LRO or authenticated
   browser route; never split a source deck/topic or use a shell downloader.
9. Maintain the single editable Google Doc `STATUS` in the CS 408 project
   folder root, above `Pilots`. Refresh it about hourly and after major
   milestones. Before requesting any permission, first try to update the same
   Doc with the exact blocked action and scope; if the write is blocked, use
   the platform's real approval flow. Use the order documented in
   [`PLAN.md`](PLAN.md#required-live-status-document): approvals needed,
   percentages from [`codex_usage.py`](../codex_usage.py),
   current and near-term work, complete `MANUALLYCONVERT.md`, then complete
   `PLAN.md`. Read the current sources before each update and keep the verified
   document link in [`README.md`](README.md). The current document is
   [STATUS](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
   (ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`), directly in folder
   `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`.

The root [`README.md`](README.md) is the navigation hub and must link to every
relevant project Markdown file, script, map, and artifact folder. Update that
hub whenever a new durable project document or script is added. Keep
[`PLAN.md`](PLAN.md) synchronized with actual progress and next steps.

## Selected branch payload

The intended Git payload for `spring+2027+bianchi` is all project Markdown
files (including this one), the Python conversion/repair/audit scripts, the
source crosswalk and maps, batch manifest, Fall Keynote inventory, pilot page
maps, and compact QA reports such as the Fall/current text-overlap table. The
large generated PDFs, PPTX files, and page
images remain unadded. The 20-row Fall PDF metadata audit is tracked as
[`combined/fall-source-metadata.csv`](combined/fall-source-metadata.csv).
The top-level
[`GOAL.md`](../GOAL.md) and [`PROMPT.md`](../PROMPT.md) are part of that restart kit;
the main README links both and the current progress documents. The
[`codex_usage.py`](../codex_usage.py) helper supplies usage percentages for the
required live Drive `STATUS` document and should be included in the user's Git
review when the helper is present in the checkout.

This inventory is the policy for selecting files, not evidence that every
large local artifact already has a Drive copy. The Google folder must be
checked before a future agent relies on a particular local/Drive artifact.
