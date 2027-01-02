**Live project status:** The current Batch 6 slide count, API revision, visual estimate, cleanup receipt, and next gates are recorded in [Current project status](#current-project-status). This file preserves detailed procedure and dated evidence.


**No file deletion outside an approved cleanup — reaffirmed 2026-12-31:** Never attempt to delete, trash, unlink, or otherwise remove a local or Google Drive project file during ordinary work, troubleshooting, failed operations, or review. Keep temporary, failed, zero-byte, duplicate, obsolete, and superseded files, including files created by the assistant. Deletion is allowed only after the user explicitly requests a cleanup, receives the exact full-path manifest, and separately approves those exact paths. Then remove only the approved paths and retain the manifest. A cleanup request or list alone is not permission. Do not run `rm`, `unlink`, Drive trash/delete, or any equivalent removal outside that procedure.

**Deletion exception detail:** This prohibition covers shell or code deletion as well as Drive trash/delete. An aborted or failed delete attempt does not authorize a retry. A generated artifact that is zero bytes, temporary, or broken remains present until it appears in an exact cleanup manifest and the user separately approves that manifest.

**Effort estimate:** multi-day; finish source/build reconciliation and acceptance gates before acceptance.

**Round 1742 map-recovery correction:** During local map sync, the first attempted CSV rewrite was malformed and left only seven rows. Restored the committed 206-row map, confirmed every native ID against the current live Slides API outline, then wrote and validated the revised map (206 data rows, 206 unique IDs, one current revision). Retained recovery copies were left untouched. The [Round 1742 ledger](out/combined/final-batches/batch-06-round1742-outputs097-120-review.csv) records current visual/notes review for outputs 97–120.
**Mandatory Google Drive access — latest user reaffirmation, 2026-12-27:** Every Google Drive file download/retrieval must be performed by the connected Drive/Slides API itself. Never download slide, source, PDF, image, thumbnail, or other Drive bytes by another route, and never fetch an API-returned URL separately with a browser, shell, script, `curl`, `wget`, Python/JavaScript network client, or other downloader. The documented receiver may materialize only the API response; it must not fetch the URL itself. If API transfer fails, document the blocker and continue API-verifiable work. See the [full rule](out/combined/GOOGLE_DRIVE_ACCESS.md#mandatory-google-drive-byte-access-rule).

**Historical round records:** Older WIP and Pilot claims below this line are dated evidence. Use [Current project status](#current-project-status) for authoritative status.


**Batch 6 Round 748 continuation:** Current 213-page API PDF received through the documented receiver and rendered. Outputs 133–152 were inspected. Outputs 139–145 are retained Order 32 recovery diagnostics, not source build states. Fixed output 146’s extra bullet and undersized/split M5/M6 labels using native editable shapes; a fresh 120 dpi render confirms source-styled labels and in-bounds content. Current revision `XgeFJOtkE8Ob1A`; PDF SHA256 `49a8d09d87cff3394bd3ada756a11b2d793dde9c064d262bad8829fe90e728cd`. The 213-row map is restored and validated. Order 33 remains unreconstructed; Round 751 started a four-slide Pilot and found the export receiver path works, but the staging states are incomplete and out of order. Batch 6 remains WIP.

**Historical Batch 6 Round 751 state:** Canonical remained untouched at 213 slides, revision `XgeFJOtkE8Ob1A`. Pilot `18kJ1bellNEMxozJCMHvqUe1lUIafu8vmpQ6tU2i1sP0` had four retained diagnostic slides; their export was not sufficient to establish distinct visuals. The Keynote audit correctly requires event chronology by `build_chunk_order`, not `slide_build_order`. Later Round 765 and subsequent work supersede this pilot snapshot; current Batch 6 status is at the top of the README.

**Round 752 clarification:** The PDF bytes refetched through Drive API are identical to the Round 751 bytes and retain the earlier file mtime, so they are stale and cannot verify current Pilot visuals. Current native API evidence shows `r750_order33_s3` contains M5 code/label only, and `r750_order33_s2` contains neither mutant, with the two candidates out of source order. Both carry copied endpoint soundtracks. The full-frame overlay `b6p29sourceframe` is present on source `p29`, so it must also be accounted for in cumulative-state reconstruction. No sequence is accepted or integrated; use fresh current-revision render evidence before making visual claims. See the [Round 752 API cache finding](out/combined/SLIDE_CONVERSION.md#round-752-api-export-cache-finding).

**Batch 6 Round 735:** Updated the professor-ready soundtrack on slide `p48` (position 165) to explain the visible automated-testing/shrinker loop with a concrete sorting example. Slides API confirms one `=====`, preserved original notes, and 9 pt text. Its arrow overlap matches the selected source and remains unchanged. Batch 6 is still WIP; see the [Round 735 record](out/combined/SLIDE_CONVERSION.md#batch-6-round-735--shrinker-loop-narration-and-live-api-continuation).

**Batch 6 Round 736:** Reviewed `p50`–`p52` and the five `compute` reveal slides. Fixed `p52`’s undefined `st` alias by aligning the decorator with the direct strategy imports; the Slides API confirms the code and revised soundtrack. The post-edit render is still pending because the current API export and thumbnail did not materialize as inspectable workspace files. See the [Round 736 record](out/combined/SLIDE_CONVERSION.md#batch-6-round-736--randomized-testing-and-hypothesis-review). Batch 6 remains WIP.

**Batch 6 Round 738:** The fresh API PDF render now confirms `p52`’s corrected green decorator fits in its code panel. Reviewed seven Hypothesis playback frames and corrected the final frame’s soundtrack to match its visible two-checks-above-X order. Slides API verifies the notes delimiter, original suffix, and 9 pt. See [Round 738](out/combined/SLIDE_CONVERSION.md#batch-6-round-738--fresh-api-render-and-progression-note-correction). Batch 6 remains WIP.

**Batch 6 Round 739:** Reviewed outputs 185–195. Source comparison confirms the crowded code/callout overlaps are source-native. Corrected `p61` to say its comments describe preconditions that are not yet applied in code, and `p64` to explain the table’s 19.7% sorted-tree yield and Demo answer. See [Round 739](out/combined/SLIDE_CONVERSION.md#batch-6-round-739--properties-and-input-generation-review). Batch 6 remains WIP.

**Round 739 follow-up:** Updated `p59` narration to match its recursive generator’s random depth stop and leaf constructor. Notes and source-map revision were verified through the Slides API.

**Batch 6 Round 740:** Reviewed outputs 196–203 and corrected `p65`’s soundtrack to match the positive-integer custom strategy shown in code. The related recap, BST exercise/solution, shrinking prompt, and closing recap scripts were checked against their slides. Existing source-native overlaps remain unchanged. See [Round 740](out/combined/SLIDE_CONVERSION.md#batch-6-round-740--custom-strategy-and-closing-section-review). Batch 6 remains WIP.

**Batch 6 Round 742:** Re-rendered outputs 204–213. Four operator-example frames are duplicates; Order 31 and one Order 32 recovery frame render blank. Corrected the latter’s stale soundtrack to describe the blank frame and retained original notes below `=====`. The source map and runbook now record these findings; Batch 6 remains WIP.

**Batch 6 Round 743:** Rechecked the retained 217-slide Order 31 Pilot. Correction: positions 55–59 are cumulative paragraph reveals and should remain. The M2 label at 63 needs font/geometry comparison before any edit. Canonical remains 213 slides and unchanged; see [Round 743](out/combined/SLIDE_CONVERSION.md#batch-6-round-743--round-728-pilot-visual-and-order-check).

**Batch 6 Round 731:** Re-reviewed every Order 31 Pilot page 55–66 from the fresh API PDF. The endpoint geometry is legible/in bounds, but pages 55–60 omit prior persistent content in earlier states; pages 63–65 need native object and note reconciliation for M1/M2 reveal order. Do not integrate. See [Round 731 visual review](out/combined/SLIDE_CONVERSION.md#batch-6-round-731--source-stage-evidence-for-order-31) and its [12-row evidence map](out/combined/final-batches/batch-06-round730-order31-pilot-visual-review.csv). Canonical remains unchanged; Batch 6 remains WIP.

**Batch 6 Round 724:** Canonical remains untouched at 213 slides/revision `NgAijUHi-Gxdpg`. Pilot `1F_oH6vlhWTc7IcGfRz0aDqT1P_R0sWX0-CTvu2R8X1s` is in Drive `Pilots`, 214 slides at revision `ohAcRMsRUvm8-Q`. Fresh Drive API export and focused page-63 render (SHA256 `c913c55ce65b11170daa76881dbb18024392aa3d756994c1fb683e49cac9e245`) confirm M1 code/frame/label and M2 label are readable/in bounds beside Original; both arrows remain. Notes have professor-ready soundtrack, one separator, original suffix and 9 pt runs. This content is playback 6, not playback 5, and was duplicated from playback 3; playback 4/5 and source-faithful cumulative sequence still need reconstruction. No files were deleted.

**Batch 6 Round 726:** The Pilot now has 216 slides at revision `88kEyFzyxXR-XA`; canonical remains unchanged at 213. New positions 63–65 represent playback 4 (M2 label), playback 5 (M1 code, no M1 label), and playback 6 (M1 label), in order after the two-arrow state at position 62. API readback verifies exactly one `=====`, preserved original notes, and 9 pt runs on all three. A fresh 216-page Drive API PDF (SHA256 `c8af7ebf4a396fba709cd24c0928a2653615ed9bb700a95ee824c89d14f24c6d`) was focused-rendered at 120 dpi for pages 63–66. The M2 label’s font and transform match across playback 4–6; its smaller apparent size than M1 is due to the different Arial/Bebas Neue typeface. All three states are legible and in bounds. Full source/build reconciliation and Batch 6 acceptance remain open.

**Round 726 sequence-scope correction:** Pages 55–66 of that same export show the five text-reveal slides at 55–59, Original baseline at 60, arrows at 61–62, then reconstructed playback 4–6 at 63–65. So the new states themselves are cumulative, but the whole Order 31 progression is still not cumulative: its text/Original/arrows remain separate slides. The M2 label’s below-panel position is consistent with its reveal before the M2 panel appears. Full Order 31 rebuild and reconciliation remain open.

**Batch 6 Round 708:** Canonical remains 213 slides at revision `2abQNFjkTsIsHA`. Outputs 161–213 were screened at 120 dpi from a fresh Drive API PDF. Output 176’s off-slide callouts and outputs 190–191’s Observe-panel overlap also occur in exact selected sources. Outputs 177–184 complete a readable seven-state Order 10 sequence; outputs 185–203 remain legible and in bounds, though some source/build mapping is open. Outputs 204–213 are retained mutation diagnostics, with incomplete/sparse states that cannot be accepted as final. Reconcile these and complete independent visual/narration, package/order, and acceptance checks. See [Round 708](out/combined/SLIDE_CONVERSION.md#batch-6-round-708--randomizedpbt-visual-review-outputs-161180).

**Batch 6 Round 709:** API notes review found no soundtrack on non-administrative output 162. A professor-ready script was added; fresh readback confirms one `=====`, preserved original blank suffix, and all runs at 9 pt. The deck is now revision `29ch2-_iQB32Fw`; its fresh 213-page API export is retained for continued visual review. Narration quality and full-batch acceptance remain open. See [Round 709](out/combined/SLIDE_CONVERSION.md#batch-6-round-709--output-162-professor-soundtrack).

**Batch 6 Round 710:** Fresh API notes audit covered all 213 slides. Every substantive slide has one soundtrack section, one separator, and 9 pt runs; only administrative outputs 1, 3, and 163 have intentionally blank notes. Narration style/quality read-through and all source/build, visual, and acceptance checks remain open. See the [notes audit](out/combined/final-batches/batch-06-round710-all-notes-structure-audit.csv) and [Round 710 record](out/combined/SLIDE_CONVERSION.md#batch-6-round-710--full-deck-notes-structure-audit).

**Batch 6 Round 711:** At current revision `P9eaSJqYqLUbOA`, replaced mismatched soundtracks on outputs 204–209. Outputs 204–205 now narrate the visible original `min` implementation and M1’s `abs(x)` change; duplicated outputs 206–209 now explain the two visible arithmetic mutation examples with concrete inputs. Fresh API readback confirms one `=====`, retained original note text, and 9 pt runs on all six. Output 210 is blank and remains a diagnostic. Source/build, visual, order/package, and acceptance work remains open.

**Batch 6 Round 712:** Fresh API PDF export at revision `P9eaSJqYqLUbOA` was received through the supported Drive receiver (213 pages; 7,538,680 bytes; SHA256 `bdcc878031bfdd2bf46e7dbde683981630f4a7b7d2eb89100473b997c5b33869`). Outputs 202–213 were inspected at 120 dpi. Output 202’s code sits low; line number 10 wraps at the lower edge. Output 204’s Original and M1 panels are also low but the code is visible; output 205 overlays equation text and Original/M1 panels. Outputs 206–209 render identically; 210 is blank; 211 and 213 show guard-condition examples with Original code; 212 adds an M2 panel and arrow. All are unresolved appended diagnostics; preserve while reconciling and rebuilding source/build order.

**Batch 6 Round 713:** Corrected output 202’s notes to narrate both the visible arithmetic mutations and the Original `min` code panel. API readback confirms the old notes are preserved after one separator and all runs are 9 pt. New revision: `MsEhOg6_ck2APw`. Visual and source/build defects in the diagnostic tail remain open.

**Batch 6 Round 714:** Corrected output 203’s soundtrack to match its visible recap and next-topic line, removing references to absent tree diagrams and details. API readback confirms the blank original suffix remains after one separator, all runs are 9 pt, and the deck is at revision `z961ikr5-FtgwA`.

**Batch 6 Round 715:** Replaced mismatched guard-condition narration on outputs 211–212. Output 211 now explains all four visible guard mutations; output 212 explains M2’s `x <= y` change with an equality example. API readback at revision `aWqRbHKUYsOeUw` confirms one separator, preserved original suffixes, and 9 pt runs.

**Batch 6 Round 716–717:** Repaired output 202’s line-number wrap. Widening the editable line-number box made `10` render on one line; the faint adjacent mark persists separately from its current text. A fresh 213-page API PDF at revision `xUMDV_So2lgbXA` was inspected at 120 dpi and zoomed; the closing brace is visible. The source map records this narrowly verified change; other diagnostic/source-order issues remain.

**Batch 6 Round 718:** Live Slides API readback confirms canonical Batch 6 is still 213 slides, now revision `f5nQqiSY2_9WSg`. Reconciled the notes and visible content on tail diagnostics: output 211 is blank in the retained 120 dpi API PDF despite two API elements, so its soundtrack now states that the frame renders blank and preserves its former Original-min narration below `=====`. Readback confirms one separator and 9 pt runs. Output 212 visibly contains four guard mutations, Original and M2 panels, and an arrow; output 213 contains the guard examples and Original panel. Refreshed all 213 source-map revision fields and corrected output 202’s unresolved mark description based on 300 dpi inspection. Batch 6 remains WIP; complete source/build reconciliation and full review are open.

**Batch 6 Round 719:** Reopened the retained full 213-page API PDF and inspected outputs 202–213 at 120 dpi. Output 202 is a readable Original-only arithmetic explanation state, while output 203 is the Randomized recap; the sequence jumps over intervening Mutation Testing states. Outputs 204–205 are readable but malformed/partial diagnostics, outputs 206–209 are identical examples-only duplicates, output 210 has zero native elements and renders blank, output 211 has two native elements but renders blank, output 212 is a readable guard/M2 diagnostic, and output 213 is a readable guard/Original diagnostic. Fresh Slides API readback confirms all 12 outputs have Soundtrack notes, exactly one `=====`, and 9 pt runs. Recovered the source map's three rows 211–213 after discovering malformed CSV rows and validated 213 contiguous 10-column records at revision `f5nQqiSY2_9WSg`. Crucially, `p27` is already a full editable Order 31 endpoint at output 82; do not treat the later output 202 as the only baseline or blindly insert another M2 endpoint. Exact endpoint page 26 confirms both M1 and M2 panels belong in its final composition. Batch 6 remains WIP pending exact order reconciliation and focused repair of genuinely invalid states.

**Batch 6 Round 720:** Fresh full 213-page canonical PDF export at 7,538,697 bytes was fetched through the Drive API receiver (SHA256 `9a422ca3cc8c648db90dc0a30736f008ee5ac1d12360daf6cce21465f7f7e3dc`). Outputs 80–85 were rendered at 120 dpi. Output 80 is a late full-explanation/Original baseline; 81 is Original+M1 without explanation; 82 is the complete endpoint with explanation, Original/M1/M2 and both arrows, but M2 line 10/brace crowd the lower frame; 83 is Original+lower arrow with a detached M1 brace; 84 adds a displaced M2 label without code; 85 has Original+lower arrow+M2 panel/label, still without explanation/M1. These are incomplete or displaced diagnostics. The current map records the render evidence. Corrected the earlier overstatement that outputs 55–66 constituted a verified canonical Order 31 progression: those candidates need source-state and chronology repair. Batch 6 remains WIP.

**Batch 6 Round 721:** Latest Slides API revision `NgAijUHi-Gxdpg`. A revision-guarded native repair enlarged output 82’s M2 label to source-matched 27 pt/M1-scale geometry and moved it inside the lower frame. A fresh complete 213-page Drive API PDF (7,538,684 bytes; SHA256 `a4be83d06206d6ed2409a84a7d7de2799ca2cd9a4ff01cfb0698c1791a27aecc`) was received through the workspace receiver; output 82 was rendered at 160 dpi and compared with exact Fall PDF page 26. M2 line 10, closing brace, and label are now legible and inside the panel without covering code. The all-213-row source map now records revision `NgAijUHi-Gxdpg`. The endpoint’s role/order and the rest of Batch 6 remain unresolved; Batch 6 is WIP.

**Batch 6 Round 700 correction:** Current API-rendered pages and exact Fall source establish Order 31 outputs 55–59 as the five paragraph reveals, output 60 as the full-text/Original baseline, and output 61 as the lower/M2-arrow state. The title crossing the blue rule is source-native. Outputs 67–80 are mostly blank/partial diagnostics and aren’t verified cumulative states; earlier descriptions were corrected. Output 203 is a readable Randomized recap endpoint, but its nine-chunk ledger does not establish intermediate snapshots. Batch 6 remains WIP. See the [Round 700 correction](out/combined/SLIDE_CONVERSION.md#batch-6-round-699--canonical-source-map-repair-and-focused-gap-screen) and [live map](out/combined/final-batches/batch-06-wip-source-map.csv).

**Batch 6 visual-review correction — Round 453 (2026-12-16):** Fresh current 200-page API export renders for outputs 12–16 were visually compared with exact selected Fall source pages 7–9. The suspected checkmark/caption collisions recorded in stale map notes are not present: results sit beside T1/T2/T3 labels as in source; output 16 retains the source-native Observe/code overlap. Updated rows 12–16 in the live source map and added a five-row evidence ledger. Source/build chronology remains open; this corrects only the visual disposition. [Round 453 ledger](out/combined/final-batches/batch-06-round453-outputs012-016-visual-review.csv).

**Historical Batch 6 checkpoint — Round 632 (superseded by the 2026-12-19 checkpoint above):** Canonical WIP remains 213 slides at Slides API revision `TbVamYf9vMjcYg`; canonical order is unchanged. The Order 31 Pilot copy was API-rendered and pages 61–68 inspected against source page 26. Those findings are retained as round-specific evidence, not a statement of current Pilot state. See [Round 632](out/combined/SLIDE_CONVERSION.md#current-checkpoint--2026-12-18-batch-6-round-632-order-31-pilot-sequence).

Round 615 also rechecked outputs 27–33 at full size: the two editable callouts on output 27 are present and readable, and outputs 28–33 are legible and in bounds. The previous “arrows absent” note for output 27 was stale. Exact source-event reconciliation remains open for these frames.

Round 615 source/build work confirms outputs 28–33 are the order-24 baseline, four paragraph reveals, and endpoint; outputs 34–36 are static Keynote orders 25–27; outputs 37–43 are order 28’s baseline, five paragraph reveals, and source-matched takeaway. Current renders are legible and in bounds; source-native takeaway/code overlap is documented. These findings are in the live map and [Round 615 runbook](out/combined/SLIDE_CONVERSION.md#current-checkpoint--2026-12-18-batch-6-round-615-current-export-and-stale-warning-correction).


THE MOST IMPORTANT THING IS THAT I NEVER STOP UNTIL ALL THE SLIDES ARE CONVERTED AND TESTED!!!!!!!!!!!!!

If a Drive/Slides call returns 404, double-check and correct the exact ID against fresh CS 408 project-root metadata or the canonical link, then retry a read before diagnosing access. Keep working on independent tasks while resolving it. See [Google Drive access](out/combined/GOOGLE_DRIVE_ACCESS.md).

**Approval command rule:** Keep each approval request to one privileged command/action. Run routine setup such as `mkdir -p` separately in the normal sandbox; request approval only for the command that needs it, such as `libreoffice --headless`. Do not put setup or other commands in the same escalated command string or chain them with `&&`. Where supported, request reusable approval only for that one operation. See the [escalated-command sequence](out/combined/GOOGLE_DRIVE_ACCESS.md#escalated-command-sequencing).

**Workspace-only file rule:** For this slide-conversion project, never create or generate any file outside `/home/antoniob/git/cs408` or its descendants—not even a temporary file in `/tmp`. Retain all files during ordinary work: do not delete temporary, failed, superseded, or other files. File removal belongs only to a separate, explicitly requested cleanup: prepare and share an exact-path manifest first, then wait for separate approval before removing only the listed files. See the [temporary artifact and cleanup policy](out/MANUALLYCONVERT.md#temporary-render-and-export-files).

**No project-file deletion outside approved cleanup (direct user requirement, reiterated 2026-12-22):** Never delete, trash, or otherwise remove any local or Google Drive project file unless the user specifically asks for deletion as part of an explicit cleanup. During that cleanup, first share the exact full-path list, then wait for the user's explicit approval of those exact paths. Delete only the approved files. A cleanup list by itself, or any general request to continue work, is not permission. Preserve every file at all other times, including temporary, failed, empty, duplicate, obsolete, and superseded files. This applies throughout the project. Slide-element edits through the Slides API do not authorize deleting project files.

**Latest direct reminder — 2026-12-22:** The user has reiterated this requirement countless times. Never delete any file unless they specifically tell us to delete it during an explicit cleanup. This includes temporary Google Drive copies made for API split exports: retain them after validation. For an explicit cleanup, share the exact full-path list and wait for separate approval before deleting only those paths.

**Latest direct reminder — 2026-12-22:** The user has reiterated this requirement countless times. Never delete any file unless the user specifically tells us to delete it during an explicit cleanup. First give the user the exact full-path list; wait for their explicit approval of those listed paths; then delete only those paths. No other instruction or routine task grants permission. This rule applies to every local and Google Drive project file.

**Reaffirmed by the user — 2026-12-22:** Never delete any file unless the user specifically asks for deletion as part of an explicit cleanup, receives the exact file-path list, and then explicitly approves deleting those listed files. No other request authorizes deletion.

**User reaffirmation — 2026-12-22:** The assistant must never delete project files unless the user specifically requests a cleanup and then explicitly approves the exact cleanup manifest. General requests to continue, fix, update, or clean up something else do not authorize file deletion. This requirement applies to all local and Google Drive project files and is governed by the exact-manifest procedure above.

**Explicit cleanup-only deletion requirement — reaffirmed 2026-12-22:** Do not delete any file unless the user explicitly asks for a cleanup, receives the exact-path cleanup list, and then specifically authorizes deletion of the files on that list. Do not infer deletion permission from any other request or from the existence of a cleanup list. This rule applies to every project file locally and in Google Drive.

**User's direct instruction, repeated 2026-12-22:** Never delete files unless the user specifically tells us to delete them during an explicit cleanup. First show the exact full paths; wait for explicit approval of that list; then delete only those approved files. A list alone is not permission. This is the controlling file-removal rule for every project task, local or in Google Drive; see the [mandatory procedure](out/MANUALLYCONVERT.md#non-negotiable-file-deletion-rule).

**Latest instruction — 2026-12-22:** Never delete any project file unless the user explicitly asks for that deletion during a cleanup. First provide the exact full-path list and wait for explicit approval of those paths. Delete only the approved paths; no other request authorizes deletion.

**User's latest reaffirmation — 2026-12-22:** The user has repeated this requirement countless times: do not delete any file unless they specifically instruct deletion during an explicit cleanup. Before any such deletion, provide the exact full-path manifest and wait for their explicit approval of those paths. Never infer authorization from the file being temporary, obsolete, failed, or otherwise unnecessary. This instruction applies to local and Google Drive files and is mandatory throughout this project.

This rule also covers failed, zero-byte, duplicate, and superseded files. Do not run `rm`, `unlink`, Drive trash/delete, overwrite an existing artifact, or any equivalent removal as troubleshooting. Preserve it and record its path for a future user-requested cleanup. A cleanup list is only a proposal; approval applies only to the exact listed paths.

**Drive folder rule:** The Drive project root must contain only the 16 deliverable batch decks, one per batch, each WIP or accepted, plus administrative items such as STATUS and the Pilots folder. Put every temporary, intermediate, test, review, or partial-build presentation in the existing `Pilots` folder. Verify the parent ID through Drive API metadata after every creation, upload, copy, or move. See [Drive organization](out/combined/GOOGLE_DRIVE_ACCESS.md#drive-folder-organization).

The 16-deck count applies to deliverable presentations only. STATUS and the `Pilots` folder are administrative items. A partial batch build remains temporary until accepted into a deliverable; keep that presentation in `Pilots`, even if it is intended to be merged later. Verify the Drive parent folder for each new or moved presentation.

## Non-negotiable file deletion rule

**Reaffirmed 2026-12-23:** Never delete, trash, unlink, or remove a local or Google Drive project file unless the user explicitly requests a cleanup, sees the exact full-path list, and separately approves deletion of those exact paths. Preserve every other file and keep the cleanup manifest. Without both the explicit cleanup request and exact-path approval, delete nothing.

**Outside a user-directed cleanup, delete no files. During cleanup, delete only the exact paths the user reviewed and explicitly approved.** No routine task or inferred intent grants deletion permission. This includes temporary, failed, duplicate, obsolete, and superseded local and Google Drive files.

**Direct reminder — 2026-12-22:** The user has repeated this requirement countless times. Never delete any file unless they specifically instruct deletion during an explicit cleanup. First show the exact full-path list and wait for explicit approval of those paths. A cleanup list alone does not authorize deletion. Delete only the approved files and preserve every other local and Drive file.

## Current project status

**Batch 6 Pass 1 checkpoint — 2027-01-02 04:38 EST / 2027-01-02 10:38 CET (America/Indiana/Indianapolis / Europe/Rome):** Canonical WIP remains 274 Slides API slides at revision `n6fDXQhTNAIZsA`. Order 19 outputs 242–243 match the source explanation and automatic table events. Its title and four progressive explanation paragraphs map to editable live elements; the endpoint’s 40 table-cell text objects match the 10×4 source values, including 786/4,000 = 19.7%. Exact cell geometry/style and explanation frame/run comparison remain open. Orders 17–18 retain per-line geometry/font and small-object/run checks. Batch-wide Pass 1 remains open for source/object/event mapping, native order/tail disposition, package QA, independent full-batch review, findings resolution, and acceptance. Soundtrack writing and accuracy checks remain Pass 2, outside current work. No files were deleted. See [Round 2246](out/combined/SLIDE_CONVERSION.md#batch-6-round-2246--order-19-table-and-reveal-correspondence) and the [Order 19 map](out/combined/final-batches/batch-06-round2175-order19-source-object-map.csv).

**Batch 6 Round 2122 — 2027-01-01:** Confirmed the canonical 274-slide
presentation at current Slides API revision `pNSO9gam3lkiQQ`. Retrieved its
matching PDF through the connected Drive API (7,094,519 bytes) and individually
inspected outputs 161–239 and retained diagnostics 259–274. No conversion-only
layout defect was confirmed in these ranges. Output 174’s Shrinker label is
inside its tilted frame and within the slide; the previous displacement concern
is closed. Together with Rounds 2102–2110 and earlier current-render reviews,
visual review now covers outputs 1–274. Source/build/order reconciliation,
diagnostic disposition, package/order QA and an independent full-batch review
remain. Speaker soundtracks are Pass 2 and are out of scope for this work.
See the [Round 2122 ledger](out/combined/final-batches/batch-06-round2122-outputs161-239-and259-274-current-visual-review.csv)
and [runbook entry](out/combined/SLIDE_CONVERSION.md#batch-6-round-2122--current-revision-visual-review-of-outputs-161239-and-259274).

**Batch 6 Round 2157:** Rechecked Orders 24–27 against the live API. The
recap and structured-input states map to 247–252, the BST exercise to 253–256,
its supplemental solution to 257, and the composed shrinking endpoint to 258.
See the [API map](out/combined/final-batches/batch-06-round2157-orders24-27-current-native-map.csv).

**Batch 6 tail follow-up:** A current per-slide API read confirms the final
Order 45 reveal at output 263 adds “But mostly midterm prep” after selected
endpoint 262; output 265 is a retained duplicate of that reveal. Output 264
is a near-duplicate of Order 2 endpoint 163 with only tiny transform precision
differences. All three remain in place. The source map and tail ledger now
record these dispositions. Full native order/package QA, independent review,
and acceptance remain open; Pass 2 soundtracks remain out of scope.
The [three-row tail disposition](out/combined/final-batches/batch-06-round2158-tail-disposition.csv)
records the current API evidence.

**Batch 6 Order 2 source-object check:** Source Keynote text object 250 maps
to editable heading, bullet, and paragraph objects across cumulative outputs
157–163. Live API positions/IDs match the source map; mapping is grouped to
editable objects rather than one-to-one. See the
[source-object map](out/combined/final-batches/batch-06-round2159-order2-source-object-map.csv).

**Batch 6 Order 3 source-object check:** Source slide 3’s title, recap text,
and diagram components map to editable text objects plus two image regions in
the current endpoint; the large source text object is split across cumulative
states 164–175. This is a mixed mapping, not a one-to-one object match. See
the [source-object map](out/combined/final-batches/batch-06-round2160-order3-source-object-map.csv).

**Batch 6 Order 4 source-object check:** The selected endpoint at output 179
uses one full-page source image. The three manual annotation events are
separate cumulative editable states at 176–178. Current API and render
evidence confirms the endpoint is legible and in bounds; crowded arrows match
the source. See the
[source-object map](out/combined/final-batches/batch-06-round2161-order4-source-object-map.csv).

**Batch 6 Order 5 source-object check:** Source text object 336 maps to
editable labels, bullets, and paragraph text across outputs 180–181. The
second build chunk is automatic and adds the Today question at endpoint 181.
See the
[source-object map](out/combined/final-batches/batch-06-round2162-order5-source-object-map.csv).

**Batch 6 Order 6 source-object check:** This is a static slide with no
decoded build events. The source PPTX has two full-frame picture objects; the
current API slide has repeated image elements. Visual review passes, while
exact source-image identity remains open. See the
[source-object map](out/combined/final-batches/batch-06-round2163-order6-source-object-map.csv).

**Batch 6 Order 8 source-object check:** The source title, grouped text, code,
and two images map to editable text/line objects and current image elements.
Code is split into separate editable lines; exact image identity is not yet
established. See the
[source-object map](out/combined/final-batches/batch-06-round2164-order8-source-object-map.csv).

**Batch 6 Order 9 source-object check:** The selected endpoint maps source
title, compute code, results, question, and answer to editable API elements.
Code/results are split across multiple text objects/states; complete diagram
object identity remains open. See the
[source-object map](out/combined/final-batches/batch-06-round2165-order9-source-object-map.csv).

**Batch 6 Order 10 source-object check:** Source title/prompt, implicit-oracle
code, and Key Idea map to editable API text; code is split into line objects.
The result event states are mapped, but exact arrow/check/X object geometry
identity remains open. See the
[source-object map](out/combined/final-batches/batch-06-round2166-order10-source-object-map.csv).

**Batch 6 Order 11 source-object check:** Title/question objects map to
editable API text; mystery code and redaction overlays map to editable objects
in the question state. Question/Answer card frames match their source
coordinates, and the Answer text object is preserved on the selected endpoint.
The endpoint also contains the property test and Key Idea. See the
[source-object map](out/combined/final-batches/batch-06-round2167-order11-source-object-map.csv).

**Batch 6 Order 12 source-object check:** The static permutation endpoint’s
title/prompt and divider map to API elements. Its code comment, two
property-test examples, loops, assertions, blank line, and Key Idea map in
source order to editable text objects. Full geometry/grouping comparison
remains open. See the
[source-object map](out/combined/final-batches/batch-06-round2168-order12-source-object-map.csv).

**Batch 6 Order 13 source-object check:** The title/explanation, three
progressive language-reference images, and added Hypothesis code map to
editable API text/image/code elements across outputs 218–222. Image resources
match in Python/Java/C order and code frame matches within 120 EMU; the title
rule is 17,700 EMU shorter than the source. See the
[source-object map](out/combined/final-batches/batch-06-round2169-order13-source-object-map.csv).

**Batch 6 Order 14 source-object check:** The title, structured-type list,
and question map to editable text across outputs 223–230. Question/Answer card
frames match the source; the tree image is present in its original frame.
Answer text remains legible and in its card, though its text box is shifted
from the source frame. See the
[source-object map](out/combined/final-batches/batch-06-round2170-order14-source-object-map.csv).

**Batch 6 Round 2156:** Rechecked Orders 17–21 against the current API:
valid/filtered input examples, the 19.7% sorted-tree table, a question/answer
pair, and the custom positive-integer generator all map to outputs 240–246.
See the [crosswalk](out/combined/final-batches/batch-06-round2137-orders17-21-current-output-crosswalk.csv).

**Batch 6 Round 2155:** Mapped Order 15's cumulative structured-tree states
through its generator-code endpoint at output 238 and confirmed Order 16's
baseline at output 239. See the [crosswalk](out/combined/final-batches/batch-06-round2136-orders14-16-current-output-crosswalk.csv).

**Batch 6 Round 2154:** Mapped Order 14's five structured-input reveals,
question, and answer to outputs 224–230 after its baseline at 223. See the
[crosswalk](out/combined/final-batches/batch-06-round2136-orders14-16-current-output-crosswalk.csv).

**Batch 6 Round 2153:** Mapped Order 13's Python, Java, and C random-reference
reveals to outputs 218–221 and the editable implicit-oracle code at 222. See
the [mapping ledger](out/combined/final-batches/batch-06-round2153-order13-current-native-event-map.csv).

**Batch 6 Round 2152:** Reconciled Order 11's question/answer states at
outputs 215–216 and Order 12's permutation-property endpoint at 217 against
decoded source chunks and current API content. See the [crosswalk](out/combined/final-batches/batch-06-round2134-orders11-12-current-output-crosswalk.csv).

**Batch 6 Round 2151:** Confirmed Order 10's seven source chunks against the
cumulative native API states at outputs 207–214: baseline, three arrows, top
check, bottom X, middle check, and completed Key Idea. See the [crosswalk](out/combined/final-batches/batch-06-round2133-order10-current-output-crosswalk.csv).

**Batch 6 Round 2150:** Mapped Order 9's ten decoded chunks to the six current
API states at outputs 201–206, including the grouped coverage marks and final
Answer reveal. Corrected stale Order 9 positions across the full order
inventory and map. See the [mapping ledger](out/combined/final-batches/batch-06-round2150-order9-current-native-event-map.csv).

**Batch 6 Round 2149:** Mapped Order 8's visible source chunks to native API
element additions at outputs 195–200; whitespace-only chunks require no slide.
See the [event map](out/combined/final-batches/batch-06-round2149-order8-current-native-event-map.csv).

**Batch 6 current Pass 1 work:** Soundtrack writing and checking are Pass 2
and are not part of the current Batch 6 work. Rounds 2184–2185 fixed and source-checked the BST code on output 256 and closed the Order 27 duplicate-prompt question. Remaining items are: finish native source-object identity checks beyond the completed Order 7 logo check; complete native sequence and package QA (the Slides API PPTX export previously returned 403); run an independent full-batch review against the current API revision; and resolve findings before acceptance. The existing visual screen covers all 274 slides and has no confirmed conversion-only layout defect, but it does not close these other gates.

**Batch 6 Round 2148:** Confirmed all four Order 7 logo graphics at outputs
187, 189, 191, and 193 against their source PPTX object IDs and measured
geometry; maximum delta is 0.290 pt. The Order 7 logo identity gate is closed.
See the [API element ledger](out/combined/final-batches/batch-06-round2148-order7-api-element-identity.csv).

**Batch 6 Round 2147:** Full Slides API element comparison refines the tail
finding: outputs 266–274 are exact native-object duplicates; output 264 is a
near-duplicate of 163 with only tiny transform precision differences; output
265 has a distinct final midterm-prep text object and is not an exact duplicate
of 263. All remain in place pending full native order/package QA. Their source/event
identity is classified in the tail follow-up and [disposition ledger](out/combined/final-batches/batch-06-round2158-tail-disposition.csv). See the
[comparison ledger](out/combined/final-batches/batch-06-round2147-tail-native-identity.csv).

**Batch 6 Rounds 2123–2146 — 2027-01-01:** The Slides API outline confirmed
all 274 source-map IDs in position order. Pass 1 event/source reconciliation
maps Orders 1–27 and 45; Orders 22–23 and 28–44 are skipped. Round 2143
reconciles Order 45 grouped states 259–263 to manual chunks 1–7, 9, and 10.
Outputs 266–274 exactly duplicate earlier states, output 264 is a near-duplicate
of 163, and output 265 is a distinct final reveal; preserve all. Existing visual review
covers outputs 1–274 without a confirmed conversion-only layout defect, but
that closes only the visual screen. Remaining Pass 1 gates: complete full
source/build and native object/order reconciliation, package QA (Drive API PPTX
export returned 403), independent review, and resolution of findings before
acceptance. Rounds 2144–2146 crosswalk Randomized Orders 2, 4, and 7 to
current outputs; Order 7's four source graphic objects have exact source-PPTX
geometry matches and are visible across the expected current states. Full
deck native identity and order checks remain open.
Soundtrack writing and accuracy
checking are Pass 2, not current Batch 6 work. See [PLAN](out/PLAN.md) and
[Rounds 2123–2146](out/combined/SLIDE_CONVERSION.md).

**Batch 6 Round 2146:** Added a 12-row Order 7 source-to-output crosswalk for
outputs 183–194. Round 2148 closes the four-logo component identity check;
the event/output crosswalk remains available [here](out/combined/final-batches/batch-06-round2146-order7-current-output-crosswalk.csv).

**Batch 6 Round 2142:** Verified all 13 event rows for Orders 24–27 against
the current Slides API position and native ID. Their chunk progression maps
to outputs 247–258; Order 28 is explicitly recorded as skipped with no output.
Pass 1 continues; no notes were written or checked. See [Round 2142](out/combined/SLIDE_CONVERSION.md#batch-6-round-2142--orders-2428-event-to-output-and-api-position-verification).

**Batch 6 Round 2141:** Text comparison provisionally associated tail outputs
264–274 with earlier states. Round 2147 refined this using native-object
evidence: 266–274 are exact matches, 264 is a near-match to 163, and 265 is a
distinct composition. All eleven remain preserved. See [Round 2147](out/combined/SLIDE_CONVERSION.md#batch-6-round-2147--retained-tail-native-object-comparison).

**Batch 6 Round 2129:** Resolved Order 5’s apparent source-ID mismatch: ID
`1720828` belongs to Order 5 in `10-408st-randomized-testing.key`; its reuse
for Order 3 is in a different deck, `10-408st-mutation-testing.key`. The
randomized source audit has one build event with manual chunk 1 at output 180
(Last Time) and automatic chunk 2 at output 181 (Today). Updated the current
map and order inventory and added a [two-row crosswalk](out/combined/final-batches/batch-06-round2129-order5-current-output-crosswalk.csv).
Next reconcile Order 6. This remains Pass 1 conversion work; soundtrack
writing and accuracy review belong to Pass 2.

**Batch 6 Round 2130:** Confirmed Order 6 is the static page-6 Automated
Testing overview at output 182. Corrected the stale map block: Order 7’s 12
states run from output 183 through its page-7 endpoint at 194. Updated map
and order inventory, with [Order 6 evidence](out/combined/final-batches/batch-06-round2130-order6-current-output-crosswalk.csv).
Next reconcile Order 8; Pass 2 remains separate.

**Batch 6 Round 2131:** Reconciled Order 8’s nine source chunks to current
outputs 195–200. Five visible cumulative states are 195–199; output 200 is
the selected endpoint with the shrinking explanation. Corrected stale map
and inventory positions. Next reconcile Order 9. Pass 2 is separate.

**Batch 6 Round 2132:** Mapped Order 9’s ten chunks to six visible frames at
outputs 201–206: baseline, paired arrows/checks, all-use, PIT, Question, and
Question+Answer endpoint. Updated current map and inventory; see the
[crosswalk](out/combined/final-batches/batch-06-round2132-order9-current-output-crosswalk.csv).
Next reconcile Order 10. Pass 2 remains separate.

**Batch 6 Round 2133:** Mapped Order 10’s seven chunks to the baseline and
six result-mark frames at 207–213. Output 214 (`p54`) is the selected
page-10 endpoint with the completed Key Idea. See its
[crosswalk](out/combined/final-batches/batch-06-round2133-order10-current-output-crosswalk.csv).
Next reconcile Order 11; Pass 2 remains separate.

**Batch 6 Round 2134:** Mapped Order 11’s question/answer states to 215–216
and Order 12’s single endpoint to 217. Updated the map and inventory; see
the [combined crosswalk](out/combined/final-batches/batch-06-round2134-orders11-12-current-output-crosswalk.csv).
Next reconcile Order 13. Pass 2 remains separate.

**Batch 6 Order 13 correction:** Round 2074 source-target evidence confirms
output 218 is the baseline; chunks 1–3 add Python, Java Random, and C `rand()`
references at 219–221; chunk 4 adds editable no-crash test code at 222. Output
221 (`p57`) is the selected page-13 endpoint. This corrects the initial Round
2135 summary. See the [five-row crosswalk](out/combined/final-batches/batch-06-round2135-order13-current-output-crosswalk.csv).

**Batch 6 Round 2136:** Reconciled Orders 14–16 across outputs 223–239:
Order 14’s bullet and Question/Answer progression; Order 15’s six text reveals
and tree-code endpoint; Order 16’s Observe callout. Updated the current map
and inventory, with [crosswalk](out/combined/final-batches/batch-06-round2136-orders14-16-current-output-crosswalk.csv).
Next reconcile Orders 17–18. Pass 2 remains separate.

**Batch 6 Round 2171:** Compared Order 15 source slide 15 with current API outputs 231–238. The text and code are represented by editable API elements; exact source image identity remains open. Added the missing title-only baseline to the Order 15 crosswalk and recorded source-object findings in the [three-row map](out/combined/final-batches/batch-06-round2171-order15-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Order 16 source-object check:** Title, progressive text, code, tree image, and Observe callout map to current endpoint elements. Exact source PDF page comparison confirms the large tilted callout crossing the code is source-native. The tree image identity/frame and reveal visibility are closed; detailed per-code-line geometry remains open. See the [five-row map](out/combined/final-batches/batch-06-round2172-order16-source-object-map.csv). Pass 2 remains separate.

**Batch 6 Round 2173:** Compared Order 17 source slide 17 with API endpoint 240. Title, generated-input explanation, and code map to editable text; source picture/decorative identity and geometry remain open. See the [Order 17 map](out/combined/final-batches/batch-06-round2173-order17-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2174:** Compared Order 18 source slide 18 with API endpoint 241. Title/explanation and examples map to editable text/code; image identity/geometry and full source-code comparison remain open. See the [Order 18 map](out/combined/final-batches/batch-06-round2174-order18-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2175:** Compared Order 19 source slide 19 with API outputs 242–243. The progressive text and distribution table values are editable and match the source; exact table geometry mapping remains open. See the [Order 19 map](out/combined/final-batches/batch-06-round2175-order19-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2176:** Compared Order 20 source slide 20 with API outputs 244–245. Text, table and question/answer labels are represented in the expected states; table geometry and Answer Demo media identity remain open. See the [Order 20 map](out/combined/final-batches/batch-06-round2176-order20-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2177:** Compared Order 21 source slide 21 with API endpoint 246. Title/narrative and custom-generator/test code are editable; picture identity/geometry remain open. See the [Order 21 map](out/combined/final-batches/batch-06-round2177-order21-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2178:** Compared Order 24 source slide 24 with API outputs 247–252. The recap progression is represented across six states; exact source-object/media identity and event mapping remain open. No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2179:** Compared Order 25 source slide 25 with API outputs 253–256. Exercise prompt/hints and progressive code are editable; picture identity and endpoint code correctness review remain open. No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2180:** Compared supplemental source slide 26 with API output 257. Prompt and BST solution code are editable; full source-code and decorative geometry comparison remain open. See the [Order 26 map](out/combined/final-batches/batch-06-round2180-order26-source-object-map.csv). No slide or notes changed. Pass 2 remains separate.

**Batch 6 Round 2181:** Fixed the malformed boolean condition in Order 25 code at output 256 through the Slides API; exact line is verified at revision `KzvxwbScAEQBgQ`. Replaced the generic generator with a bounded BST generator; the source/API line readback confirms recursive left/right value bounds. Header/decorator alignment and visual verification remain open.

**Batch 6 Round 2137:** Mapped Orders 17–21 to outputs 240–246: two static
endpoints, the efficiency-table baseline/populated state, a Question/Answer
pair, and the custom-generator solution. Updated the map and inventory; see
the [crosswalk](out/combined/final-batches/batch-06-round2137-orders17-21-current-output-crosswalk.csv).
Orders 22–23 are out of selected-source scope. Next reconcile 24–28 and
retained tail. Pass 2 remains separate.

**Batch 6 Round 2138 correction:** Orders 24–27 map to 247–258. Order 28 is
skipped; the recap at 259–263 belongs to supplemental Order 45/source
`1962841`, with the selected endpoint at 262 and extra midterm-prep state at
263. This corrects the prior Round 2138 note. See Round 2087/951 evidence;
all slides remain preserved.

**Batch 6 Round 2139:** Classified tail 264–274 from the current API text:
264, 266–268, and 272–274 duplicate or partially repeat Order 2 states;
269–271 duplicate Order 45 states; 265 also matches output 263, including the
midterm-prep bullet. These eleven remain preserved in place pending
native order/package and acceptance review. No deletions or slide edits.

**Batch 6 Round 2126:** Closed the Order 2 event crosswalk. Seven source
paragraph chunks match outputs 157–163 in cumulative order; output 163 is the
selected complete announcement endpoint. Continue the event audit at Order 3.

**Batch 6 Round 2127:** Mapped the 11 Order 3 reveals to outputs 164–174 and
the selected endpoint to 175. The API outline confirms cumulative text and
diagram progression; source chunk IDs are preserved in the crosswalk.

**Batch 6 Round 2128:** Reconciled Order 4 to outputs 176–179. Source chunks
are serialized 1, 3, 2, while visible cumulative states are Last Time, Today!,
and Also Today!, then selected endpoint p48. Continue at Order 5.

**Batch 6 Round 2102 — 2027-01-01:** Verified the canonical 274-slide deck
through the Slides API at revision `FQaR-xXKXOINqw` and completed focused
full-frame review of outputs 1–16. The eight Order 2 cumulative Game Plan
states are legible and in bounds; the selected source endpoints at outputs 2
and 11 match their source pages. No conversion-only defect was confirmed in
this range. Source/build reconciliation, package/order QA, and independent
full-batch review remain open. Pass 2 soundtrack writing and accuracy review
are deferred. See the [Round 2102 ledger](out/combined/final-batches/batch-06-round2102-outputs001-016-focused-visual-source-review.csv)
and [runbook entry](out/combined/SLIDE_CONVERSION.md#batch-6-round-2102--focused-visualsource-review-of-outputs-116).

**Batch 6 Round 2103 — 2027-01-01:** Individually inspected current API-PDF
outputs 17–32. Order 10 through Order 13 content is readable and in bounds;
the source strike-through and dense code/result panels remain legible. No
conversion-only defect was confirmed. Exact source/build chronology and the
batch-level QA gates remain open; Pass 2 soundtrack writing and accuracy are
separate. See the [Round 2103 ledger](out/combined/final-batches/batch-06-round2103-outputs017-032-focused-visual-source-review.csv)
and [runbook entry](out/combined/SLIDE_CONVERSION.md#batch-6-round-2103--focused-visualsource-review-of-outputs-1732).

**Batch 6 Round 2104 — 2027-01-01:** Individually inspected outputs 33–57
from a fresh API export at the verified 274-slide revision. All content is
readable and in bounds. The overlaps on outputs 43, 51, and 57 are also in
the selected source pages, so no conversion repair is indicated. No
conversion-only defect was confirmed. See the [Round 2104 ledger](out/combined/final-batches/batch-06-round2104-outputs033-057-focused-visual-source-review.csv)
and [runbook entry](out/combined/SLIDE_CONVERSION.md#batch-6-round-2104--focused-visualsource-review-of-outputs-3357).

**Batch 6 Round 2105 — 2027-01-01:** Individually inspected outputs 58–80
from the exact-current API PDF. The mutant-category progression, examples,
takeaway, cons/snoc explanation, and list diagram are readable and in bounds;
no conversion-only layout defect was confirmed. See the [Round 2105 ledger](out/combined/final-batches/batch-06-round2105-outputs058-080-focused-visual-review.csv)
and [runbook entry](out/combined/SLIDE_CONVERSION.md#batch-6-round-2105--focused-visual-review-of-outputs-5880).

**Batch 6 Round 2106 — 2027-01-01:** Individually reviewed outputs 81–100
from the current-revision API PDF. The Order 30/31 explanation and code-panel
states and Order 32 opening are readable and in bounds; no conversion-only
layout defect was confirmed. Exact source/build chronology remains open. See
the [Round 2106 ledger](out/combined/final-batches/batch-06-round2106-outputs081-100-focused-visual-review.csv).

**Batch 6 Rounds 2107–2108 — 2027-01-01:** Individually reviewed outputs
240–258 and compared outputs 252–257 with selected source pages 22–23. The
overlays on outputs 244–245 and 258 match the selected source. Output 253 is
a retained partial diagnostic whose code approaches the lower frame edge;
output 257 is a supplemental answer and its smaller code is legible, with no
source-size change justified. Both need source/build disposition. See the
[Round 2107 ledger](out/combined/final-batches/batch-06-round2107-outputs240-258-focused-visual-review.csv)
and [runbook entries](out/combined/SLIDE_CONVERSION.md#batch-6-round-2108--selected-source-comparison-for-outputs-252257).

**Batch 6 Round 2109 — 2027-01-01:** Individually reviewed outputs 101–130
from the exact-current API PDF. The Order 32–36 code, arrow, label, prompt,
and table states are legible and in bounds. Output 130 is Order 37 instructional reveal 1/6, not a duplicate diagnostic; exact source/build reconciliation remains open. No conversion-only visual defect was
confirmed. Exact source/build chronology remains open. See the
[Round 2109 ledger](out/combined/final-batches/batch-06-round2109-outputs101-130-focused-visual-review.csv).

**Batch 6 Round 2110 — 2027-01-01:** Individually reviewed outputs 131–160
from the exact-current API PDF. Text, diagrams, code-related artwork, images,
and cumulative states are readable and within bounds. Output 155’s source
role/order remains open. No conversion-only visual defect was confirmed. See
the [Round 2110 ledger](out/combined/final-batches/batch-06-round2110-outputs131-160-focused-visual-review.csv).

**Current Batch 6 checkpoint:** See the Round 2123–2125 status above and the
authoritative checkpoint in [PLAN](out/PLAN.md). The 274-slide WIP’s current
visual review covers all positions; no conversion-only layout defect was
confirmed. Open items are remaining source event crosswalks, final disposition
of tail positions 264–274 (all are duplicates of earlier represented states),
native order/package QA, and independent
review/acceptance. Pass 2 soundtrack writing and accuracy review remain out of
scope. Historical checkpoint text below this point is superseded.

**Drive `STATUS`:** Keep the short dual-zone timestamp and checkpoint current
through the Docs API, then read it back through the API.

**File and transfer rules:** Retrieve every Drive byte through the connected Google Drive/Slides API; never fetch an API-returned URL separately. Create no project files outside this workspace, including in `/tmp`. Never delete files during ordinary work. During a user-requested cleanup, share an exact full-path manifest and wait for approval of those exact paths; remove only those paths and retain the manifest. The approved [2027-01-01 cleanup manifest](out/combined/final-batches/cleanup-candidate-file-paths-2027-01-01.txt) and [ledger](out/combined/final-batches/cleanup-candidate-ledger-2027-01-01.csv) record 41,868 paths and 13,438,414,599 bytes, all verified absent after cleanup.

Use this section and the [plan](out/PLAN.md) as live status. Dated round entries (including the dated audit records collected below this section) in the [manual conversion notes](out/MANUALLYCONVERT.md), [conversion runbook](out/combined/SLIDE_CONVERSION.md), [batch boundaries](out/combined/BATCH_BOUNDARIES.md), and acceptance records remain historical evidence for their stated revisions. `GOAL.md` remains unchanged.


**Round 537 source-side update:** The order-7 object crosswalk maps all four source logo events to distinct PPTX pictures (box geometry within 0.30 pt) and all eight text chunks to the single native framework text box. This confirms source object identity but not chunk-specific text visibility. Round 571 confirms outputs 173–175 are distinct source endpoints, not one reveal sequence. See [12-row order-7 crosswalk](out/combined/final-batches/batch-06-round537-order7-object-crosswalk.csv) and [Round 571 recheck](out/combined/SLIDE_CONVERSION.md#current-checkpoint--2026-12-18-batch-6-round-571-outputs-173175-rechecked).

Round 487 checked outputs 165–176 against exact selected randomized source pages. The section cover, announcements, recap, Game Plan states, and several PBT/property frames are source-matched. Round 535 corrected output 173 interpretation: the source and output both contain the white QuickCheck backing and neither has arrows. No visual repair is indicated; the five-event/twelve-chunk source progression remains to reconcile into reasonable states. Outputs 174–176 need source/build order reconciliation. Output 165 is a generated divider awaiting order/package disposition; the recap sequence has 47 events / 51 chunks requiring cumulative-state reconciliation. See the [Round 487 checkpoint](out/combined/SLIDE_CONVERSION.md#round-487--randomized-source-review-outputs-165176).

**Historical Batch 6 render — Round 461/462 (superseded by Round 465):** The 200-slide deck then exported through the Drive API and rendered at 120 dpi. Outputs 137–142 were visually checked; output 141’s stray parenthesis was subsequently removed in Round 463 and output 138’s duplicate bullet in Round 464. Current visual/source disposition is in the Round 465 checkpoint above.

Round 460 completed a structural notes audit across all 200 live slides. Every substantive slide has a `Soundtrack:` followed by `=====`, and explicit 9 pt runs. Output 2’s missing soundtrack was added and verified via API; the four blank note bodies belong to administrative divider/announcement cards at outputs 1, 3, 166, and 167. This is a notes check, not full narrative-quality review. The [focused outputs 55–66 ledger](out/combined/final-batches/batch-06-round458-outputs055-066-notes-review.csv) remains available. Current title pixel verification, full-deck visual/source review, independent pass, and package/order checks remain open.

**Historical Batch 6 checkpoint — Round 384 (superseded by Round 388):** Slides API readback confirms 124 slides at revision `UoAsairsLd5onQ`. Seven whole-slide order-31 copies are staged after output 50; current insertion order is state04b, state05, state04, state03, state04c, state01, state02, followed by the unchanged original candidates. State01–03 have plausible cumulative paragraph text; state04c duplicates state03; state04, state05, and state04b are malformed. None of these copies has a verified current render. Inspected notes retain Soundtrack, `=====`, the original note, and 9 pt runs. Staged visuals are unverified because the current Drive PDF reference cannot be materialized and thumbnail calls return no image payload. A historical Round 374 render proves original output 50 shows all five paragraphs, so none of its current cumulative states can be accepted yet. The 124-row local source map matches the fresh live API IDs and positions. Output 6’s correction was verified in the prior fresh API PDF; output 4 remains visually unverified. Source/build reconciliation, independent full-deck review, notes/topic/order/package gates and acceptance remain open. See [plan](out/PLAN.md), [Round 384 runbook](out/combined/SLIDE_CONVERSION.md#batch-6-round-384--order-31-staging-audit-and-api-export-limit), and [Round 382 event mapping](out/combined/SLIDE_CONVERSION.md#batch-6-round-382--order-31-arrow-source-mapping).

*Historical checkpoint: 2026-12-17, Batch 6 Round 494, superseded by the live checkpoint at the top. The 201-slide deck was at API revision `1VwUT2Cw55RuBA`; output 181 had an Answer card-fit defect, output 187's repair lacked a fresh visual check, and source/build plus full independent reviews remained open. See the dated [Round 494 runbook](out/combined/SLIDE_CONVERSION.md#round-494--output-181-live-thumbnail-review-and-source-correction).*

**Historical Batch 6 visual-review checkpoint — Rounds 319–326 (superseded by Round 339):** Detailed historical evidence remains linked below. Use the Round 496 checkpoint above for current slide count, revision, source/build findings, and open tasks. Round 323 and earlier visual records are evidence at their stated revisions; they do not constitute the current independent full-deck review.

The pre-edit Round 300 export was screened at 96 dpi for outputs 62–69 in the current review. Outputs 62–65 are retained diagnostics; output 66 is blank and output 67 is incomplete; preserve pending mapping and explicit cleanup. Outputs 68–69 are legible and in bounds, with source/build order still open. See the [outputs 62–69 review ledger](out/combined/final-batches/batch-06-round300-outputs062-069-visual-review.csv). Source/build reconciliation remains open.

Cleanup completed 2026-12-13: all 708 exact paths in the [approved manifest](out/combined/final-batches/cleanup-candidate-file-paths-2026-12-13.txt) (122,229,342 bytes) were removed and verified absent. The manifest remains preserved.
All 16 batch decks are in Drive. Batch 1 Pass 2 is complete on the native deck [CS408 Batch 1 - accepted - 272 slides (Round 57) - Pass 2](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit): fresh Slides API readback confirms 272 slides at revision `YDEkCIYxF9ajtQ`. Its graphical review covers all slides for clipping/overflow, collisions, off-slide content, and abnormal fonts; the source-layout cutoff on outputs 199–203 and source-matched prompt/code adjacency on output 204 are recorded. All 238 instructional slides have professor-ready `Soundtrack:` scripts, lengthened with useful examples/context; original notes remain exactly below `=====`. API readback confirms explicit 9 pt notes and all 238 original note suffixes. Its fresh API PDF has 272 pages, 8,082,445 bytes, SHA256 `d85368b7495daed5508979984c3eea56d419e784ee0cb8bd85f5a7e9ef33ccd1`; all 272 96 dpi pages are pixel-identical to the reviewed images.

**Batch 2 Pass 2 is complete:** the same native deck is now [CS408 Batch 2 - accepted - 356 slides (Round 447) - Pass 2](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit), at Slides API revision `BK-Rc4m4MO6rdw`. Its 354 instructional slides have professor-ready Soundtrack scripts (35–81 words; 49 words on average); the two administrative dividers remain without narration. Scripts explain the slide aloud and add useful examples/context when appropriate. Original notes are preserved below `=====`, and API readback confirms all note runs are 9 pt. The fresh 356-page PDF is pixel-identical to the previously fully reviewed render (PDF SHA256 `ee2f3c0023832766ac9e12212947034c3cb191ef5341fec2ee1a7573735fb3a7`). See the [note ledger](out/combined/final-batches/batch-02-pass2-speaker-notes.csv) and [acceptance follow-up](out/combined/final-batches/batch-02-acceptance.md#batch-2-pass-2-follow-up-2026-12-12).

**Batch 3 Pass 2 is complete** on the same 313-slide native deck, now titled [CS408 Batch 3 - accepted - 313 slides (Round 312) - Pass 2](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit). Its 305 instructional slides have soundtracks averaging 50.7 words, with original notes preserved below `=====`. The full review ledger covers all 313 slides. The fresh 313-page API export is 2,959,799 bytes, SHA256 `99576bf2ef321e7fa415356e14873230420d18ccf1c8a22a2c6c3370dd7da18d`; 45 pages received layout repairs before the final render. See [Pass 2 method](out/PASS2.md), [speaker notes](out/combined/final-batches/batch-03-pass2-speaker-notes.csv), and [visual review](out/combined/final-batches/batch-03-pass2-review.csv).

[Batch 5](https://docs.google.com/presentation/d/1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo/edit) was accepted in place at revision `qXGxanXmPiZ0Sw`, with 265 slides and exact source-map order. Its fresh API PDF has 265 pages, 4,151,192 bytes, SHA256 `05e9812facd870c6d59ef1432c29f6177daf9bccb7e969e018b08958cd6449e4`. All 265 current renders match the reviewed Round 49 images; independent full-size source/build review covers all 265 slides, including all 65 ordered Logic Coverage frames. Five footer-art repairs passed targeted source recheck. All 265 slides have one explicit 9 pt speaker-notes run and pass package validation across 14 contiguous API exports. See the [acceptance record](out/combined/final-batches/batch-05-acceptance.md), [Round 67 source/build disposition](out/combined/final-batches/batch-05-round67-logic-coverage-source-disposition.csv), and [Round 66 package ledger](out/combined/final-batches/batch-05-round66-api-package-validation.csv).

`GOAL.md` is intentionally unchanged as instructed; its “Current starting point” records the original project baseline. For present batch status and next steps, use this checkpoint and the linked [plan](out/PLAN.md), [Drive inventory](out/combined/GOOGLE_DRIVE_ACCESS.md#verified-16-batch-drive-inventory), and [batch records](out/combined/final-batches/).

**Historical Batch 6 status — superseded by the live checkpoint at the top:** The cited Round 707/698 slide counts and revisions are historical. The 263-slide revision `V0HTKBjbvhBhVQ` and associated Pilot notes belong to that earlier checkpoint; current status and open gates are recorded at the top of this README and in `out/PLAN.md`.

The WIP is not accepted.

The exact Fall Logic Coverage Keynote event IDs were unavailable and older Keynotes were not authoritative. Following the accepted Batch 4 method, the complete authoritative Fall PDF supplies all rendered frames and every page appears exactly once and in order. That source metadata limitation is documented; no visual or package defects remain open for Batch 5. Round 66 temporary Drive copies were trashed through the API and verified absent.

**Batch 3 — accepted; Pass 2 complete:** The native Drive deck [CS408 Batch 3 - accepted - 313 slides (Round 312) - Pass 2](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit) retains its original file ID and project-root parent. Fresh post-rename Slides API readback confirms 313 slides at revision `Uj1tNuKFRvF0og`; the fresh API PDF has 313 pages, 2,959,242 bytes, SHA256 `9c35bde239405bb1fcf4228245069d1282d8463513d583aecb0ebffeee5d1765`. All source/build, order, 9 pt notes, full visual review, independent second-pass, current PDF, and package-integrity gates passed. See the [acceptance record](out/combined/final-batches/batch-03-acceptance.md), [Round 312 visual ledger](out/combined/final-batches/batch-03-round312-independent-second-pass.csv), and [native/order/package audit](out/combined/final-batches/batch-03-round312-native-order-notes-package-audit.csv). No output 314 is expected.

**Batch 4 — accepted:** [CS408 Batch 4 - accepted - 44 slides (Round 09)](https://docs.google.com/presentation/d/100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw/edit) has 44 ordered slides at revision `S5XiTW1_UhOf9g`. The complete Fall 2026 source PDF’s 43 pages map once each to outputs 2–44; output 1 is the generated divider. All source frames, including visible progression states, are preserved as static slides. The fresh API PDF has 44 pages (1,951,091 bytes, SHA256 `1e663fc687a683c830fe4fed3b18fb6a4807ff67d8382f008304ded1f2c946d8`); native readback confirms all 44 notes are 9 pt. The full visual review and Round 09 independent second pass passed; output 8 and outputs 41–42 repairs passed. Exact Fall Keynote event IDs were unavailable, but the complete authoritative PDF supplied all mapped frames, so no visible source state is missing. See the [acceptance record](out/combined/final-batches/batch-04-acceptance.md), [44-row source map](out/combined/final-batches/batch-04-wip-source-map.csv), and [Round 09 ledger](out/combined/final-batches/batch-04-round09-independent-second-pass.csv).


**Historical Rounds 286–293:** These dated findings describe their review checkpoints; subsequent Batch 3 repairs and acceptance supersede any then-open item. Outputs 268–269 matched source pages 52–54. Round 286 found output 270's trailing explanation lines visible in the baseline before their decoded By Paragraph reveal; this was an open issue at that checkpoint. Outputs 271–273 revealed later content in sequence, with the final composition matching page 54. See [Round 286](out/combined/final-batches/batch-03-round286-structural-coverage-pages52-54-review.csv). Round 287 checked outputs 274–277 on source page 55 / order 59: baseline, question, answer, and orange callout appear in the correct cumulative sequence, and API text agrees. Round 288 checked all six states on page 56 / order 60 / outputs 278–283; the two path examples appear by the final state, and the live API outline confirms each incremental state. See [Round 287](out/combined/final-batches/batch-03-round287-structural-coverage-page55-build-review.csv) and [Round 288](out/combined/final-batches/batch-03-round288-structural-coverage-page56-build-review.csv). Round 289 checked outputs 284–288 on page 57 / order 61. The baseline, definition, example, and final observation follow the decoded build sequence; the API outline confirms cumulative text. Round 290 checked outputs 289–293 on page 58 / order 62; the detour explanation, example, and final condition appear in order and API text agrees. See [Round 289](out/combined/final-batches/batch-03-round289-structural-coverage-page57-build-review.csv) and [Round 290](out/combined/final-batches/batch-03-round290-structural-coverage-page58-build-review.csv). Round 291 checked outputs 294–298 on page 59 / order 63. Outputs 295–298 followed the four By Paragraph chunks and the final state matched; output 294's baseline issue was open at that checkpoint and was later dispositioned in the Batch 3 acceptance review. See [Round 291](out/combined/final-batches/batch-03-round291-structural-coverage-page59-build-review.csv). Round 292 checked static output 299 on page 60 / order 64; the hierarchy and all labels matched the source and API text. See [Round 292](out/combined/final-batches/batch-03-round292-structural-coverage-page60-static-review.csv). Round 293 checked outputs 300–303 on page 61 / order 65; the three criteria text blocks appeared in source order and the final state matched. See [Round 293](out/combined/final-batches/batch-03-round293-structural-coverage-page61-build-review.csv). At that checkpoint, the next item was final source page 62 / order 66 / outputs 304–313; Batch 3 was later accepted in Round 312.
**Sequence:** Batches 1–5 are accepted. Continue with Batch 6, then Batches 7–16 in numerical order. Before accepting any batch, inspect every slide individually in a fresh full-deck export at 120 dpi or higher against its source/build state, record each result, disposition differences, and perform an independent second full-batch check. Keep the live STATUS Doc aligned with the current checkpoints and update it after major milestones and about hourly during sustained work. Its first line must timestamp both local Indianapolis (`America/Indiana/Indianapolis`) and Italy (`Europe/Rome`) times, with zones named; verify the first line by Docs API readback.

**Cleanup completed — 2026-12-11:** After the exact-path manifest was prepared and you explicitly authorized deletion, all 7,157 listed ignored scratch files (2,070,643,401 bytes) were removed. Pre-delete validation found 7,157 unique existing paths; post-delete validation found zero listed paths remaining and 11,525 files (3,993,653,571 bytes) still present across the three scoped scratch roots. Deletion was limited to the approved manifest paths. The manifest and CSV ledger remain preserved. The pre-cleanup `out/.build` size was 5.5 GiB; no post-cleanup size is claimed here. No source assets or Drive decks were removed. See the [cleanup manifest](out/combined/final-batches/cleanup-candidate-file-paths-2026-12-11.txt) and [cleanup ledger](out/combined/final-batches/cleanup-candidate-ledger-2026-12-11.csv).

**Conversion and access rules:** Omit transitions by default. Represent meaningful step-by-step reveals as ordered static duplicates, within reason; see [build and transition handling](out/MANUALLYCONVERT.md#build-and-transition-handling). Read, edit, export, and materialize/download slides only through connected Drive/Slides API tools. URLs returned by those APIs (including `download_url`, `file_uri`, and thumbnail URLs) are references only; never fetch them directly with a browser or a shell/network client such as `curl`, `wget`, `urllib`, or `urlretrieve`. Use the API's supported inline-base64/receiver workflow; split oversized exports into contiguous parts and reconcile them to the slide map. See the [mandatory API-only access procedure](out/combined/GOOGLE_DRIVE_ACCESS.md#mandatory-rule-slide-and-pdf-bytes-come-through-the-api). Keep each approval request to one privileged command/action. `GOAL.md` remains read-only.

## Historical conversion evidence (dated round records; current status is above)
**Round 160 evidence:** [page 6 static repair](out/combined/final-batches/batch-03-round160-coverage-page6-static-review.csv), [ten build states](out/combined/final-batches/batch-03-round160-coverage-page6-build-states-review.csv), and [current WIP map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv).

See the [Round 141 page13 state review](out/combined/final-batches/batch-03-round141-cfg-page13-build-states-review.csv), [Round 141 full-batch verification](out/combined/final-batches/batch-03-round141-final-full-batch-verification.csv), [page13 source/object map](out/combined/final-batches/batch-03-round141-cfg-page13-build-object-map.csv), and [162-row live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv).

### Batch 3 Round 151 — CFG page 24 two-state build and full-batch verification

Expanded the native WIP to 188 slides at Slides API revision `rLNUZM_lAt4W6w`. Outputs 121–122 are the two states from CFG source PDF page 24 / Keynote order 25. The source has one manual By Paragraph `apple:bc-pop` chunk (`1993752`) targeting the question text: output121 keeps the static tilted panel with its text hidden; output122 reveals both question lines. Both states were individually inspected at 120 dpi. Output122 matches the exact Fall page24 final composition and the prior Round44 150 dpi source comparison; the intermediate state follows the decoded build target. The fresh connected-API PDF has 188 pages, 2,511,397 bytes, SHA256 `457ea94a98012a8ac4c2dbe7d5e6b77cfff9b5a74956a0ca295996a06f4bd63c`. The other 187 slide renders are pixel-identical to Round149 by native slide ID. Fresh API order matches the 188-row live map, and all 188 note runs are 9 pt. See the [two-state review](out/combined/final-batches/batch-03-round151-cfg-page24-build-states-review.csv), [object map](out/combined/final-batches/batch-03-round151-cfg-page24-build-object-map.csv), [188-row full-batch verification](out/combined/final-batches/batch-03-round151-final-full-batch-verification.csv), and [live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page25 / Keynote order26 / output123. Batch3 remains WIP pending later source/build work and acceptance gates.

### Batch 3 Round 150 — CFG page 23 static source review

Output120 / native slide `p24` is the static state from CFG PDF page23 / Keynote order24; the source audit reports zero decoded builds and no transition. The current Round149 120 dpi render matches the previous reviewed image by native ID. Its exact Fall comparison passed at 150 dpi in Round43, and current Slides API text readback confirms the 14-line code example and fault bullet. See the [Round150 review](out/combined/final-batches/batch-03-round150-cfg-page23-static-review.csv).

### Batch 3 Round 149 — CFG page 22 seven-state expansion and full-batch verification

Expanded the native WIP to 187 slides at Slides API revision `O7TkiVkpJDK_lQ`. Outputs 113–119 are the seven cumulative states from CFG source PDF page 22 / Keynote order 23: Test path pros; enumerable test paths; decidable membership; Test path cons; one test path can correspond to many traces; question callout panel; and the two question lines. Each state was individually inspected at 120 dpi against the exact Fall PDF page and ordered Keynote build chunks. The panel intentionally overlays part of the bullet list, as it does in the source; the panel and question text fit, and no additional clipping or overlap was found. The fresh connected-API PDF has 187 pages, 2,508,497 bytes, SHA256 `725f96ad64a4f1e1d40722d2e1dd48eb31eee3fc3929a3989277d1ebc4eabb32`. The other 180 slide renders are pixel-identical to the Round 148 images by native slide ID. Fresh Slides API order matches the 187-row live map; all 187 notes objects contain a 9 pt run. See the [seven-row state review](out/combined/final-batches/batch-03-round149-cfg-page22-build-states-review.csv), [187-row full-batch verification](out/combined/final-batches/batch-03-round149-final-full-batch-verification.csv), [source/object crosswalk](out/combined/final-batches/batch-03-round149-cfg-page22-build-object-map.csv), and [187-row live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 23 / Keynote order 24 / output 120; its source/build mapping needs reconciliation. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.

### Batch 3 Round 148 — CFG page 21 three-state expansion and full-batch verification

Expanded the native WIP to 181 slides at Slides API revision `YB5nZox-kxhVzQ`. Outputs 110–112 are the three cumulative states from CFG source PDF page 21 / Keynote order 22: “Test path pros,” then “Set of test paths is enumerable,” then “Membership in the set of test paths is decidable.” Each was individually inspected at 120 dpi against the exact Fall page and ordered By Paragraph chunks. Both editable CFG diagrams remain visible in every state; all text fits and no unintended clipping or overlap was found. The fresh connected-API PDF has 181 pages, 2,491,664 bytes, SHA256 `512bc0d59e9deede46960e9f6c6558fd19bddce3669e91bcb9befca7d8aaaa30`. The other 178 slide renders match Round 146 pixel-for-pixel by native slide ID. Fresh Slides API order matches the 181-row map exactly; all 181 notes objects contain a 9 pt run. See the [three-row state review](out/combined/final-batches/batch-03-round148-cfg-page21-build-states-review.csv), [181-row full-batch verification](out/combined/final-batches/batch-03-round148-final-full-batch-verification.csv), [source/object crosswalk](out/combined/final-batches/batch-03-round148-cfg-page21-build-object-map.csv), and [181-row live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 22 / Keynote order 23 / output 113, with seven build chunks. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.
### Batch 3 Round 147 — CFG page 20 single automatic static state

Output 109 / native slide `p21` is the complete static state for CFG source PDF page 20 / Keynote order 21. The source build is one automatic `apple:bc-pop` By Paragraph chunk (`1967022`), so its visible final state remains one slide. The current 120 dpi API render matches the prior reviewed page by native ID; the exact Fall page 20 comparison at 150 dpi passes for title, bullets, code, graph and Key Idea callout. The tilted callout overlaps the code, CFG and example in both source and WIP; this source-native overlap is documented, with no additional clipping or overlap. See the [Round 147 one-row review](out/combined/final-batches/batch-03-round147-cfg-page20-static-build-review.csv).
### Batch 3 Round 146 — CFG page 19 five-state expansion and full-batch verification

Expanded the native WIP to 179 slides at Slides API revision `WX1GbSgtzrvLHA`. Outputs 104–108 are the five cumulative states from CFG source PDF page 19 / Keynote order 20: the opening execution-trace statement; the test-path definition; the x=5 test case; the x=2 test case; and the deterministic-program statement. Each state was individually inspected at 120 dpi against the exact Fall page and ordered build chunks. The title, editable code and CFG diagram remain visible; the content order is correct and no unintended clipping or overlap was found. The fresh connected-API PDF has 179 pages, 2,485,207 bytes, SHA256 `ec5bc2150cd62aab16a36a3601894fa7dc78e5f207885ef589b8bff58b013ea4`. The other 174 slide renders match the Round 145 images pixel-for-pixel by native slide ID. Fresh Slides API order matches the 179-row live map exactly, and all 179 notes objects contain a 9 pt run. See the [five-row state review](out/combined/final-batches/batch-03-round146-cfg-page19-build-states-review.csv), [179-row full-batch verification](out/combined/final-batches/batch-03-round146-final-full-batch-verification.csv), [source/object crosswalk](out/combined/final-batches/batch-03-round146-cfg-page19-build-object-map.csv), and [179-row live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 20 / Keynote order 21 / output 109, with one build chunk. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.
### Batch 3 Round 145 — CFG page 18 two-state expansion and full-batch verification

Expanded the native WIP to 175 slides at Slides API revision `R4CRH5DnvV2LyA`. Outputs 102–103 are the two cumulative states from CFG source PDF page 18 / Keynote order 19: Recall, then Observe. Both were individually inspected at 120 dpi against the exact Fall page and the ordered By Paragraph chunks; Observe appears only in state 2, and no unintended clipping or overlap is visible. The fresh connected-API PDF has 175 pages, 2,469,896 bytes, SHA256 `5594d2a5c573b03dd20b281ec9afa3942ffe9ff2f7b3b3c77aa9360b289efb40`. The other 173 slide renders match the Round 144 images pixel-for-pixel by native slide ID. Fresh API order matches the 175-row map; all 175 notes objects contain 9 pt runs. See the [two-row state review](out/combined/final-batches/batch-03-round145-cfg-page18-build-states-review.csv), [175-row full-batch ledger](out/combined/final-batches/batch-03-round145-final-full-batch-verification.csv), [source/object crosswalk](out/combined/final-batches/batch-03-round145-cfg-page18-build-object-map.csv), and [175-row live map](out/combined/final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 19 / Keynote order 20 / output 104, with five build chunks. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.

## Historical slide status — 2026-12-04 20:34 EST Indianapolis time, superseded by the current project status below

**Historical Batch 2 snapshot:** The following dated evidence describes a prior revision and is superseded by the live project checkpoint at the top of this README. Batch 1 was accepted; Batch 2 was still WIP at revision `Uw2Gm_M8NFm6Yw` with 356 slides. The 60 dpi full-deck render, focused output 42 and 320 checks, output 298 source-layout limitation, 9 pt notes readback, and API package limitation were recorded at that time. Current Batch 2 acceptance and Pass 2 status are documented in its [acceptance record](out/combined/final-batches/batch-02-acceptance.md); current active work is in the checkpoint and [plan](out/PLAN.md).

R432 reconfirmed output 107's alternating body-baseline residuals within 3.96 pt; no paragraph-level edit was applied. R433's row-height trial on output 320 did not alter rendered dividers and R434 restored the original settings. The WIP remains at revision Uw2Gm_M8NFm6Yw with the 356-page PDF SHA256 dd8ac165a4d0d04f4b88daf7fe19b0d89f8043eae078f546a05bcae6a18c0514. R443 has locally validated all 356 slide positions in 16 API-exported PPTX packages; range IDs match the native WIP order, and all package/notes/relationship checks pass. See the R434 review, R443 split-export evidence, and diagnostic.

R435 records the output 29, 107, 320, 298, 334, and package dispositions; the output298 reference and local package checks are still open.

R436 re-read the live native deck: all 356 slide IDs match the map in order, all slides have speaker-notes objects, and all 1,441 note runs are 9 pt. See the [R436 audit](out/combined/final-batches/batch-02-round436-current-order-notes-recheck.csv).

R437 also reconciled the four examples' current-Keynote-converted text-box position and style with the live WIP. Its table is still unresolved: the converted source has an empty, narrower frame, while the WIP has the populated Fall table. The 150 dpi WIP render has no clipping or overlap, but the exact current Keynote table and combined layout still need confirmation. See the [R437 visual review](out/combined/final-batches/batch-02-round437-output298-local-pdf-review.csv).

R438 reconfirmed the live WIP revision and slide count, retried PPTX export, and used the documented streamed fetch. Direct export returned 403; streamed fetch returned a 28,202,045-byte reference without local bytes or a workspace path. No local Batch 2 PPTX exists, so ZIP/relationship validation remains open. The user directed continued work on Batch 2 and later batches without waiting for the complete Keynote-app PDF; the manual request remains recorded. See the [R438 package retrieval recheck](out/combined/final-batches/batch-02-round438-package-retrieval-recheck.csv).

Batch 3 source preparation has begun under the user's direction. Its authoritative Fall PDFs contain 27 CFG pages and 62 Graph-Based Coverage pages. Local Keynotes are older comparison/build evidence (29/66 slides, 128/153 build chunks); the provisional source map and candidate text alignment do not replace the Fall PDFs or count as converted/accepted slides. See the [readiness record](out/combined/final-batches/batch-03-source-readiness.csv), [provisional page map](out/combined/final-batches/batch-03-provisional-source-page-map.csv), and [candidate alignment](out/combined/final-batches/batch-03-fall-to-keynote-candidate-alignment.csv).

Batch 3 candidate reconciliation found 47 of 89 page matches need focused review for low text similarity, a small runner-up margin, reused candidate pages, or non-increasing candidate order. Those flags are now recorded in both candidate-alignment CSVs; all matches remain provisional until checked against page images and source/build order.

[Batch 2 acceptance checklist](out/combined/final-batches/batch-02-acceptance.md) · [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md)

- [Round 431 output 320 current review and table-width rollback](out/combined/final-batches/batch-02-round431-output320-current-review.csv) · [R431 rollback generator](out/combined/repair_batch02_inputspace_output320_table_rollback_round431.py)
- [Round 429 output 42 marker-color repair/review](out/combined/final-batches/batch-02-round429-output42-marker-color-review.csv) · [R429 repair generator](out/combined/repair_batch02_test_anatomy_output42_marker_color_round429.py)
- [Round 428 outputs 31–35 marker-color repair/review](out/combined/final-batches/batch-02-round428-outputs31-35-marker-color-review.csv) · [R427 output 31 repair generator](out/combined/repair_batch02_test_anatomy_output31_marker_color_round427.py) · [R428 outputs 32–35 repair generator](out/combined/repair_batch02_test_anatomy_outputs32_35_marker_color_round428.py)
- [Round 426 output 107 baseline review](out/combined/final-batches/batch-02-round426-output107-baseline-review.csv) · [R426 repair generator](out/combined/repair_batch02_test_anatomy_output107_baseline_round426.py)
- [Round 425 output 68 arrowhead repair/review](out/combined/final-batches/batch-02-round425-output68-arrowhead-repair-review.csv) · [R425 repair generator](out/combined/repair_batch02_test_anatomy_output68_arrowheads_round425.py)
- [Round 423 output 42 first-line repair/review](out/combined/final-batches/batch-02-round423-output42-firstline-review.csv) · [R423 repair generator](out/combined/repair_batch02_test_anatomy_output42_firstline_round423.py) · [R422 continuation geometry repair](out/combined/repair_batch02_test_anatomy_output42_code_geometry_round422.py)
- [Round 421 output 29 horizontal repair/review](out/combined/final-batches/batch-02-round421-output29-horizontal-repair-review.csv) · [R421 repair generator](out/combined/repair_batch02_test_anatomy_output29_geometry_round421.py) · [Round 420 output 110 baseline reconciliation](out/combined/final-batches/batch-02-round420-output110-baseline-reconciliation.csv)
- [Round 419 output 107 position repair/review](out/combined/final-batches/batch-02-round419-output107-position-repair-review.csv) · [Round 418 output 208 table-width recheck](out/combined/final-batches/batch-02-round418-output208-table-width-recheck.csv) · [Round 417 output 298 source-content reconciliation](out/combined/final-batches/batch-02-round417-output298-source-content-review.csv) · [Round 416 native order and notes audit](out/combined/final-batches/batch-02-round416-native-order-notes-audit.csv) · [Round 415 outputs 321–356 current review](out/combined/final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv) · [Round 414 outputs 295–320 current review](out/combined/final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv) · [Round 413 outputs 268–294 current review](out/combined/final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv) · [Round 411 outputs 225–239 current review](out/combined/final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv) · [Round 412 outputs 240–267 current review](out/combined/final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv)
- [Round 340 divider review map](out/combined/final-batches/batch-02-round340-divider-review.csv)
- [Round 347 outputs 82–91 review map](out/combined/final-batches/batch-02-round347-test-anatomy-outputs082-091-current-review.csv) · [output 91 body typography repair](out/combined/repair_batch02_test_anatomy_slide31_round346_typography.py) · [citation geometry repair](out/combined/repair_batch02_test_anatomy_slide31_round347_citation.py) · [citation line-break repair](out/combined/repair_batch02_test_anatomy_slide31_round347_citation_linebreak.py) · [citation fit repair](out/combined/repair_batch02_test_anatomy_slide31_round347_citation_fit.py)
- [Round 347 output 92 review map](out/combined/final-batches/batch-02-round347-test-anatomy-output092-current-review.csv) · [output 93 review map](out/combined/final-batches/batch-02-round347-test-anatomy-output093-current-review.csv) · [output 94 review map](out/combined/final-batches/batch-02-round347-test-anatomy-output094-current-review.csv)
- [Round 348 outputs 95–98 current review and baseline repair](out/combined/final-batches/batch-02-round348-test-anatomy-outputs095-098-current-review.csv) · [repair generator](out/combined/repair_batch02_test_anatomy_outputs095_098_round348_baselines.py)
- [Round 348 outputs 99–101 current review](out/combined/final-batches/batch-02-round348-test-anatomy-outputs099-101-current-review.csv)
- [Round 401 outputs 99–101 wrap repair/review](out/combined/final-batches/batch-02-round401-test-anatomy-outputs099-101-wrap-review.csv) · [Round 402 outputs 102–107 review](out/combined/final-batches/batch-02-round402-test-anatomy-outputs102-107-current-review.csv)
- [Round 403 divider and output 109 review](out/combined/final-batches/batch-02-round403-inputspace-divider-and-slide01-review.csv) · [Round 404 output 110 review](out/combined/final-batches/batch-02-round404-inputspace-slide02-current-review.csv) · [Round 405 outputs 111–161 review](out/combined/final-batches/batch-02-round405-inputspace-slide03-current-export-review.csv) · [Round 406 outputs 162–197 review](out/combined/final-batches/batch-02-round406-inputspace-outputs162-197-current-export-review.csv)
- [Round 349 outputs 102–107 current review](out/combined/final-batches/batch-02-round349-test-anatomy-slide38-current-review.csv) · [first spacing repair](out/combined/repair_batch02_test_anatomy_slide38_round349_spacing.py) · [final question spacing repair](out/combined/repair_batch02_test_anatomy_slide38_round349_question_spacing.py)
- [Round 350 output 109 current review](out/combined/final-batches/batch-02-round350-inputspace-slide01-current-review.csv) · [Round 351 output 110 current review](out/combined/final-batches/batch-02-round351-inputspace-slide02-current-review.csv) · [Round 352 outputs 111–161 current-export screen](out/combined/final-batches/batch-02-round352-inputspace-slide03-current-export-screen.csv)
- [Rounds 353–358 current-export review maps: outputs 162–239](out/combined/final-batches/batch-02-round353-inputspace-outputs162-197-current-export-review.csv) · [198–208](out/combined/final-batches/batch-02-round354-inputspace-outputs198-208-current-export-review.csv) · [209–211](out/combined/final-batches/batch-02-round355-inputspace-outputs209-211-current-review.csv) · [212–216](out/combined/final-batches/batch-02-round356-inputspace-outputs212-216-current-review.csv) · [217–224](out/combined/final-batches/batch-02-round357-inputspace-outputs217-224-current-export-review.csv) · [225–239](out/combined/final-batches/batch-02-round358-inputspace-outputs225-239-current-export-screen.csv)
- [Rounds 359–360 current-export review maps: outputs 240–267](out/combined/final-batches/batch-02-round359-inputspace-outputs240-267-current-export-review.csv) · [268–294](out/combined/final-batches/batch-02-round360-inputspace-outputs268-294-current-export-review.csv)
- [Rounds 361–362 current-export review maps: outputs 295–320](out/combined/final-batches/batch-02-round361-inputspace-outputs295-320-current-export-review.csv) · [321–356](out/combined/final-batches/batch-02-round362-inputspace-outputs321-356-current-export-review.csv)
- [Round 364 outputs 208–211 table-proportion repair review](out/combined/final-batches/batch-02-round364-inputspace-outputs208-211-table-repair-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide13_15_table_proportions.py)
- [Round 365 output 249 label-color repair review](out/combined/final-batches/batch-02-round365-inputspace-output249-blackbox-label-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide22_blackbox_label.py)
- [Round 366 output 110 baseline repair review](out/combined/final-batches/batch-02-round366-inputspace-output110-baseline-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide02_vertical_alignment.py)
- [Round 374 output 8 numbering and font repair review](out/combined/final-batches/batch-02-round374-test-anatomy-output008-numbering-font-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide3_blank_number.py)
- [Round 383 outputs 37–41 body-alignment review](out/combined/final-batches/batch-02-round383-test-anatomy-outputs037-041-body-alignment-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide11_bullet_indent.py)
- [Round 377 output 36 code-spacing review](out/combined/final-batches/batch-02-round377-test-anatomy-output036-spacing-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide10_spacing.py)
- [Round 376 output 30 vertical-alignment review](out/combined/final-batches/batch-02-round376-test-anatomy-output030-vertical-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide9_vertical.py)
- [Round 375 output 29 indentation and line-spacing review](out/combined/final-batches/batch-02-round375-test-anatomy-output029-indentation-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide8_indentation.py)
- [Round 346 output 77 review](out/combined/final-batches/batch-02-round346-test-anatomy-output077-current-review.csv) · [outputs 78–80 review](out/combined/final-batches/batch-02-round346-test-anatomy-outputs078-080-current-review.csv) · [output 81 review](out/combined/final-batches/batch-02-round346-test-anatomy-output081-current-review.csv)
- [Round 343 output 52–56 review map](out/combined/final-batches/batch-02-round343-test-anatomy-outputs052-056-current-review.csv)
- [Round 391 outputs 67–68 current-export review](out/combined/final-batches/batch-02-round391-test-anatomy-outputs067-068-current-review.csv) · [Round 392 outputs 69–76 blank-bullet repair review](out/combined/final-batches/batch-02-round392-test-anatomy-outputs069-076-empty-bullet-repair-review.csv) · [R392 repair generator](out/combined/repair_batch02_test_anatomy_slide25_empty_bullets_round392.py) · [Round 345 outputs 67–76 review map](out/combined/final-batches/batch-02-round345-test-anatomy-outputs067-076-current-review.csv) · [typography repair generator](out/combined/repair_batch02_test_anatomy_slide25_typography_native.py)
- [Round 393 outputs 77–80 current-export review](out/combined/final-batches/batch-02-round393-test-anatomy-outputs077-080-current-review.csv)
- [Round 394 output 81 current-export review](out/combined/final-batches/batch-02-round394-test-anatomy-output081-current-review.csv)
- [Round 395 outputs 82–91 current-export review and callout repair](out/combined/final-batches/batch-02-round395-test-anatomy-outputs082-091-current-review.csv) · [repair generator](out/combined/repair_batch02_test_anatomy_slide31_round395_callout.py)
- [Round 396 outputs 92–94 current-export review](out/combined/final-batches/batch-02-round396-test-anatomy-outputs092-094-current-review.csv)
- [Round 397 outputs 95–98 current-export review](out/combined/final-batches/batch-02-round397-test-anatomy-outputs095-098-current-review.csv)
- [Round 344 output 57–66 review map](out/combined/final-batches/batch-02-round344-test-anatomy-outputs057-066-current-review.csv)
- [Round 342 output 37–51 review map](out/combined/final-batches/batch-02-round342-test-anatomy-outputs037-051-current-review.csv) · [font repair generator](out/combined/repair_batch02_test_anatomy_slide11_fonts.py)
- [Round 339 review map](out/combined/final-batches/batch-02-round339-test-anatomy-outputs031-036-current-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_output31_35_dictionary.py)
- [Round 333 review map](out/combined/final-batches/batch-02-round333-test-anatomy-outputs029-030-current-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_round333.py)
- [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md) · [current plan](out/PLAN.md) · [conversion runbook](out/combined/SLIDE_CONVERSION.md)

# COMPLETION REQUIREMENT — DO NOT STOP EARLY

**Keep working until all slides in the final reconciled course set—including
every complete older topic absent from Fall and every meaningful animation
state—have been converted to Google Slides and verified against their
sources and Google exports. Do not stop after documentation, planning,
pilots, or partial batches.**

**Never stop before all 16 batches are accepted. No reason is a good reason to
stop early; record a blocked dependency, continue independent work, and resume
the dependent step as soon as it is available.**

The final delivery target is **16 conceptual batches**, roughly one lecture
week each. Keep every original source deck and topic whole; adjust batch slide
counts to preserve those boundaries.

**Finish batches in order.** Complete each batch end to end—source/build map,
conversion, repairs, local checks, Google import, native readback, Google PDF,
page-by-page review, and documentation—before beginning the next batch. Apply
the same gate to all 16 batches. The Drive root holds exactly 16 deliverable
batch decks, one per batch, each WIP or accepted. Use `CS408 Batch <n> - WIP -
needs fixes` for a deliverable in progress; rename that same file only after
acceptance, using `CS408 Batch <n> - accepted - <descriptor>`. Put every
temporary or intermediate presentation—including full-batch drafts, partial
batches intended for later merging, tests, reviews, and diagnostics—in
`Pilots`. Administrative items such as STATUS and the Pilots folder itself do
not count among the 16. Preserve temporary decks unless separately approved
for cleanup.

**Google slide access and file-transfer rule:** Read and edit slides, and
export and download artifacts, only through the connected Google Drive/Slides
APIs. Never use `curl` or another shell/network downloader for Drive files or
signed references. If a returned file reference is not mounted locally, use
Drive API fetch with inline base64 and the Slides skill receiver. If an export
exceeds the API limit, split temporary copies into contiguous slide ranges,
verify their IDs against the source map, and reconcile every part. Keep the
canonical WIP and conceptual batch boundaries unchanged. Follow the [verified
API-first workflow](out/combined/GOOGLE_DRIVE_ACCESS.md#verified-api-first-slide-access-and-download-workflow)
and [large PPTX retrieval steps](out/MANUALLYCONVERT.md#verified-api-only-method-for-large-pptx-retrieval).

**Required separator-slide style:** Put one editable separator before every
original source deck in a final batch. Give it a full-slide, solid pale-yellow
`#FFF2CC` background, a centered exact source filename in 24 pt bold Arial,
and the following topic in centered 28 pt regular Arial. Keep both text boxes
editable and give them explicit rectangle geometry so Google Slides retains
them. This larger, high-contrast style makes deck boundaries easy to spot.
The [batch boundary rules](out/combined/BATCH_BOUNDARIES.md) and
[conversion runbook](out/combined/SLIDE_CONVERSION.md#round-24--batch-1-divider-import-and-visual-standard)
record the implementation and import check.

## Slide-conversion project navigation

<a id="batch-2-current-checkpoint"></a>

This top-level README is the single project-wide navigation hub. Project-wide conversion navigation and batch evidence are consolidated here. On 2026-12-03, the former `out/combined/final-batches/README.md` index was merged here and deleted so this root file is the single project-wide index. Nested `README.md` files remain only as focused instructions for pilot or course-material folders.

- [Current plan, checkpoint, estimates, and open issues](out/PLAN.md)
- [User-owned project goal](GOAL.md) (read-only; do not edit unless the user asks)
- [Manual source-export requests and availability](out/MANUALLYCONVERT.md)
- [Live project STATUS Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)

**Historical checkpoint — 2026-12-05 19:02 EST Indianapolis time, superseded by the current project status above:** Batch 1 is accepted. Batch 2 remains active and unaccepted: its 356-slide native order and 9 pt notes checks pass; local package validation and the exact combined-layout source reference for output 298 remain open. Batch 3 local source/build and pilot work continues at the user’s direction while acceptance remains in numerical order. The assembled 91-slide candidate is still a pilot; its LibreOffice render has widespread clipping and overlap. GBC pilot v13 is at native revision `chAXq7r_pSRXrg`; its latest connected-API export is 62 pages, 614,331 bytes, SHA256 `0ceed4c99a324bb0171364919c356abe5db871db4c9f17c57e4093f6e8c7547d`. Pages 21–62 have current 120 dpi comparisons against exact Fall pages. The “Need to Cover” values on pages 23–25 were shifted right by 18 pt to clear label collisions; missing spaces after two Test Paths colons were restored while preserving node-color runs. Pages 54–55 Complete Path Coverage labels and page 60 round-trip labels were reduced to 28 pt and now fit. A small title overlap into the Marked Paths card remains on pages 38–48 due to Google font metrics; it is recorded in the review CSV. This is pilot review only; Batch 3 source/build reconciliation, repair integration, remaining-page reconciliation, and acceptance remain open. Slide reads, edits, thumbnails, and exports use connected APIs only; never use `curl` or another shell/network downloader. Refresh the live Drive STATUS about hourly during sustained work and after milestones. `GOAL.md` remains unchanged. See [live STATUS](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit), [current plan](out/PLAN.md), and [GBC page review](out/combined/final-batches/batch-03-round01-gbc-page-review.csv).

**Historical checkpoint — 2026-12-03 20:37 EST Indianapolis time, superseded by the current status above:** Batch 1 remains accepted. Batch 2 remains active and unaccepted in the 356-slide native WIP (`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`), current native revision `NKrW_THKUL1Zjg`. The last complete connected Google PDF predates the output 29 repair and was exported at revision `_qhcffK7uHR5gw`; it has 356 pages, 8,876,571 bytes, SHA256 `eae40ef13ffaf5b04b1bebf46ce43e61492fd0c7c0c9561b1e767bc5d92117ab`. Round 325 repaired and full-size reviewed outputs 19–20 against exact Fall PDF page 5; both states now have twelve numbered lines, including marker 5 on the blank line, single-line editable captions, and correct Error States visibility. Outputs 22–28 were reviewed in source/build order on the complete pre-R330 PDF; output 28 was compared full-size with exact Fall page 6. Round 331 reviewed output 30 against exact Fall page 8 and found the editable code overlay horizontal where the source is tilted; geometry repair is open. Round 332 screened outputs 31–36 in build order and compared output 36 full-size against exact Fall page 9; the six states are present, but final body wraps differ and need follow-up. Round 329 compared output 29 with exact Fall page 7 and found editable content with a Source Sans Pro/Menlo to Arial font-metric and code-indent mismatch. A revision-guarded native font-family repair is now applied at revision `NKrW_THKUL1Zjg`; fresh PDF review remains pending. Outputs 2, 3–7, 9–21, and 28–29 have full-size reviews; detailed follow-up on remaining unresolved pages is open. See the [41-row Round 322 review map](out/combined/final-batches/batch-02-round322-test-anatomy-outputs001-041-current-review.csv), [Round 324 review map](out/combined/final-batches/batch-02-round324-test-anatomy-outputs009-018-current-review.csv), [Round 325 map](out/combined/final-batches/batch-02-round325-test-anatomy-outputs019-020-current-review.csv), [Round 328 map](out/combined/final-batches/batch-02-round328-test-anatomy-outputs022-028-current-review.csv), [Round 329 map](out/combined/final-batches/batch-02-round329-test-anatomy-output029-current-review.csv), [Round 331 map](out/combined/final-batches/batch-02-round331-test-anatomy-output030-current-review.csv), [Round 332 map](out/combined/final-batches/batch-02-round332-test-anatomy-outputs031-036-current-review.csv), [R325 style repair](out/combined/repair_batch02_test_anatomy_slide5_native_font.py), [R326 blank-line/width repair](out/combined/repair_batch02_test_anatomy_slide5_followup.py), [R327 geometry repair](out/combined/repair_batch02_test_anatomy_slide5_finish.py), [R330 output 29 font repair](out/combined/repair_batch02_test_anatomy_slide8_fonts.py), [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md), and [ordered plan](out/PLAN.md). Output 298 still needs exact-revision source comparison; full source/build-map reconciliation and package/order acceptance checks remain open. That 2026-12-03 hold was superseded by the user’s 2026-12-04 direction allowing Batch 3 local preparation; full-batch acceptance remains in numerical order. Drive and LibreOffice permissions are active; no approval is pending. The usage helper timed out, so current code-usage percentages are unavailable. User-started cleanup is complete; later R325–329 review PDFs and page images have been regenerated; the post-R330 PDF export remains pending in ignored `out/.build`. Future cleanup requires the user's explicit instruction. `GOAL.md` is unchanged.

Batch 2 remains unaccepted. Round 309 screened outputs 1–267 at contact-sheet scale; Round 310 completed a full-size source comparison and editable repair for output 2. Live native IDs align with all 356 map positions. Detailed full-size follow-up and source/build-state reconciliation remain open. Divider style readback passed. Output 298 / Input Space source slide 37 / Fall PDF page 36 still awaits the requested complete Keynote PDF. Finish the detailed visual/map checks, resolve output 298, validate package/order and complete the acceptance gate. This was the historical sequence note; the current rule permits Batch 3 local preparation while full-batch acceptance stays in numerical order.

- [Batch 2 Round 312 outputs 42–51 current-WIP review](out/combined/final-batches/batch-02-round312-test-anatomy-outputs042-051-current-review.csv) · [output 45 editable callout repair generator](out/combined/repair_batch02_test_anatomy_slide15_callout.py)
- [Batch 2 Round 322 outputs 1–41 current-WIP review](out/combined/final-batches/batch-02-round322-test-anatomy-outputs001-041-current-review.csv) · [output 21 editable quote-wrap repair generator](out/combined/repair_batch02_test_anatomy_slide6_quote_native.py)
- [Batch 2 Round 323 outputs 3–7 current-WIP review](out/combined/final-batches/batch-02-round323-test-anatomy-outputs003-007-current-review.csv) · [Source Sans Pro family repair generator](out/combined/repair_batch02_test_anatomy_slide07_fontfamily_native.py)
- [Batch 2 Round 324 outputs 9–18 current-WIP review](out/combined/final-batches/batch-02-round324-test-anatomy-outputs009-018-current-review.csv) · [native font/geometry repair generator](out/combined/repair_batch02_test_anatomy_slide04_native_font.py)
- [Batch 2 Round 310 output 2 Test Anatomy native repair/source review](out/combined/final-batches/batch-02-round310-test-anatomy-slide01-current-review.csv)
- [Output 2 editable panel geometry repair](out/combined/repair_batch02_test_anatomy_slide01_panel_native.py) · [headline fit](out/combined/repair_batch02_test_anatomy_slide01_textfit_native.py) · [panel/text split](out/combined/repair_batch02_test_anatomy_slide01_panel_split_native.py)
- [Output 2 lower banner layer order](out/combined/repair_batch02_test_anatomy_slide01_lower_banner_order.py) · [editable title restoration](out/combined/repair_batch02_test_anatomy_slide01_lower_title_native.py) · [title sizing](out/combined/repair_batch02_test_anatomy_slide01_lower_title_fit.py) · [title frame alignment](out/combined/repair_batch02_test_anatomy_slide01_lower_title_frame_native.py)

- [Batch 2 Round 301 outputs 295–297 current-WIP visual double-check](out/combined/final-batches/batch-02-round301-inputspace-slide35-current-review.csv)
- [Batch 2 Round 302 output 299 current-WIP visual double-check](out/combined/final-batches/batch-02-round302-inputspace-slide38-current-review.csv)
- [Batch 2 Round 303 outputs 300–302 current-WIP visual double-check](out/combined/final-batches/batch-02-round303-inputspace-slides40-42-current-review.csv)
- [Batch 2 Round 304 outputs 303–309 current-WIP visual double-check](out/combined/final-batches/batch-02-round304-inputspace-slides43-47-current-review.csv)
- [Batch 2 Round 309 outputs 1–267 current-export screen map](out/combined/final-batches/batch-02-round309-outputs001-267-current-export-screen.csv)
- [Batch 2 Round 308 outputs 328–356 current-WIP visual double-check](out/combined/final-batches/batch-02-round308-inputspace-slides53-57-current-review.csv)
- [Batch 2 Round 307 outputs 320–327 current-WIP visual double-check](out/combined/final-batches/batch-02-round307-inputspace-slides51-52-current-review.csv)
- [Batch 2 Round 306 outputs 314–319 current-WIP visual double-check](out/combined/final-batches/batch-02-round306-inputspace-slide50-current-review.csv)
- [Batch 2 Round 305 outputs 310–313 current-WIP visual double-check](out/combined/final-batches/batch-02-round305-inputspace-slides48-49-current-review.csv)

- [Batch 2 Round 300 outputs 285–294 current-WIP visual double-check](out/combined/final-batches/batch-02-round300-inputspace-slide34-current-review.csv)
- [Batch 2 Round 299 output 275 and outputs 276–284 current-WIP visual double-check](out/combined/final-batches/batch-02-round299-inputspace-slides32-33-current-review.csv)
- [Batch 2 Round 298 outputs 268–274 corrected current-WIP visual double-check](out/combined/final-batches/batch-02-round298-inputspace-slide31-current-review.csv) · [native bullet-marker repair generator](out/combined/repair_batch02_inputspace_slide31_bullet_markers.py)
- [Batch 2 Round 297 outputs 261–267 current-WIP visual double-check](out/combined/final-batches/batch-02-round297-inputspace-slide30-current-review.csv)
- [Batch 2 Round 296 output 260 current-WIP repair/review](out/combined/final-batches/batch-02-round296-inputspace-slide29-current-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide29_native.py)
- [Batch 2 Round 295 outputs 256–259 current-WIP review](out/combined/final-batches/batch-02-round295-inputspace-slide28-current-review.csv) · [Round 294 outputs 254–255 review](out/combined/final-batches/batch-02-round294-inputspace-slides26-27-current-review.csv)
- [Historical Batch 2 Round 294 outputs 254–255 current-WIP review](out/combined/final-batches/batch-02-round294-inputspace-slides26-27-current-review.csv) · [source-calibrated native bullet-geometry repair generator](out/combined/repair_batch02_inputspace_slide26_27_bullet_geometry.py)
- [Historical Round 293 output 254 interim review](out/combined/final-batches/batch-02-round293-inputspace-slide26-current-review.csv) · [superseded indent-only generator](out/combined/repair_batch02_inputspace_slide26_bullet_indent.py)
- [Batch 2 Round 292 output 253 current-WIP review](out/combined/final-batches/batch-02-round292-inputspace-slide25-current-review.csv) · [earlier repair record](out/combined/final-batches/batch-02-round191-slide25-review.csv)
- [Batch 2 Round 291 outputs 251–252 repair/review](out/combined/final-batches/batch-02-round291-inputspace-slide24-current-review.csv) · [tracked native repair generator](out/combined/repair_batch02_inputspace_slide24_native.py)
- [Batch 2 Round 290 output 250 repair/review](out/combined/final-batches/batch-02-round290-inputspace-slide23-current-review.csv) · [tracked arrow-overlay/native repair generator](out/combined/repair_batch02_inputspace_slide23_arrows.py)
- [Batch 2 Round 289 outputs 240–249 repair/review](out/combined/final-batches/batch-02-round289-inputspace-slide22-current-review.csv) · [tracked arrow overlay/native repair generator](out/combined/repair_batch02_inputspace_slide22_arrows.py)
- [Batch 2 Round 288 outputs 225–239 review](out/combined/final-batches/batch-02-diagnostic.md#round-288--input-space-source-slides-1821-outputs-225239-focused-review-passed)
- [Round 288 outputs 225–239 review map](out/combined/final-batches/batch-02-round288-inputspace-slides18-21-current-review.csv) · [editable source-slide-19 bullet repair generator](out/combined/repair_batch02_inputspace_slide19_bullets_native.py)
- [Batch 2 Round 287 outputs 217–224 focused review](out/combined/final-batches/batch-02-round287-inputspace-slide17-current-review.csv) · [native portrait repair generator](out/combined/repair_batch02_inputspace_slide17_output217_portrait_native.py)
- [Batch 2 Round 286 outputs 212–216 focused review](out/combined/final-batches/batch-02-round286-inputspace-slide16-current-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide16_native.py) · [full evidence](out/combined/final-batches/batch-02-diagnostic.md#historical-round-286--input-space-source-slide-16-outputs-212216-focused-review-passed)
- [Historical Round 285 preliminary inspection](out/combined/final-batches/batch-02-diagnostic.md#historical-round-285--input-space-source-slide-16-outputs-212216-preliminary-inspection-superseded-by-round-286)
- [Batch 2 Round 284 outputs 210–211 current-WIP review](out/combined/final-batches/batch-02-round284-inputspace-slide15-current-review.csv)
- [Batch 2 Round 283 output 209 current-WIP review](out/combined/final-batches/batch-02-round283-inputspace-slide14-current-review.csv)
- [Batch 2 Round 282 outputs 203–208 current-WIP review](out/combined/final-batches/batch-02-round282-inputspace-slide13-current-review.csv)
- [Batch 2 Round 281 outputs 198–202 current-WIP review](out/combined/final-batches/batch-02-round281-inputspace-slide12-current-review.csv)
- [Round 281 source-calibrated paragraph repair generator](out/combined/repair_batch02_round177_slide12_native.py)
- [Batch 2 Round 280 outputs 180–197 current-WIP review](out/combined/final-batches/batch-02-round280-inputspace-slide11-current-review.csv)
- [Round 280 editable font and paragraph-geometry repair generator](out/combined/repair_batch02_inputspace_slide11_native.py)
- [Batch 2 Round 279 output 179 current-WIP repair review](out/combined/final-batches/batch-02-round279-inputspace-slide10-current-review.csv)
- [Round 279 editable source-font and paragraph-alignment repair generator](out/combined/repair_batch02_inputspace_slide10_body_font.py)
- [Batch 2 Round 278 outputs 170–178 cumulative-state review](out/combined/final-batches/batch-02-round278-inputspace-slide09-current-review.csv)
- [Batch 2 Round 277 outputs 167–169 ordered-build review](out/combined/final-batches/batch-02-round277-inputspace-slide08-build-review.csv)
- [Batch 2 Round 276 outputs 165–166 source-font review](out/combined/final-batches/batch-02-round276-inputspace-slide07-font-review.csv)
- [Round 276 editable source-font repair generator](out/combined/repair_batch02_inputspace_slide07_source_font.py)
- [Batch 2 Round 275 output 164 font/indent repair review](out/combined/final-batches/batch-02-round275-inputspace-slide06-review.csv)
- [Round 275 editable font/indent repair generator](out/combined/repair_batch02_inputspace_slide06_font.py)
- [Batch 2 Round 274 output 163 focused repair review](out/combined/final-batches/batch-02-round274-inputspace-slide05-review.csv)
- [Round 274 editable connector repair generator](out/combined/repair_batch02_inputspace_slide05_connectors.py)
- [Batch 2 Round 272 output 162 review](out/combined/final-batches/batch-02-round272-inputspace-slide04-review.csv) · [Round 271 outputs 111–161 review](out/combined/final-batches/batch-02-round271-inputspace-slide03-review.csv) · [356-row live source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
- [Batch 2 Round 269 output 109 review](out/combined/final-batches/batch-02-round269-inputspace-slide01-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide01_visual.py)
- [Batch 2 Round 268 outputs 102–107 review](out/combined/final-batches/batch-02-round268-test-anatomy-slide38-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide38_native.py)
- [Current STATUS Google Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit) · [Current ordered plan and estimates](out/PLAN.md)
- [Batch 2 Round 267 outputs 99–101 review](out/combined/final-batches/batch-02-round267-test-anatomy-slide37-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide37_native.py)
- [Batch 2 Round 266 outputs 96–98 review](out/combined/final-batches/batch-02-round266-test-anatomy-slide36-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide36_native.py)
- [Final 16 batch boundaries](out/combined/BATCH_BOUNDARIES.md)
- [Batch 2 Round 257 outputs 78–80 review](out/combined/final-batches/batch-02-round257-test-anatomy-slide27-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide27_native.py)
- [Batch 2 Round 258 output 81 review](out/combined/final-batches/batch-02-round258-test-anatomy-slide28-review.csv)
- [Batch 2 Round 260 outputs 83–90 review](out/combined/final-batches/batch-02-round260-test-anatomy-slide30-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide30_native.py)
- [Batch 2 Round 263 output 93 review](out/combined/final-batches/batch-02-round263-test-anatomy-slide33-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide33_native.py)
- [Batch 2 Round 264 output 94 review](out/combined/final-batches/batch-02-round264-test-anatomy-slide34-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide34_native.py) · [Test Anatomy build-sequence audit](out/combined/final-batches/batch-02-test-anatomy-build-sequences.csv)
- [Batch 2 Round 265 output 95 review](out/combined/final-batches/batch-02-round265-test-anatomy-slide35-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide35_native.py)
- [Batch 2 Round 262 output 91 correction review](out/combined/final-batches/batch-02-round262-test-anatomy-slide31-correction-review.csv) · [output 92 review](out/combined/final-batches/batch-02-round262-test-anatomy-slide32-review.csv) · [native repair generators for outputs 91–92](out/combined/repair_batch02_test_anatomy_slide31_native.py) · [output 92 generator](out/combined/repair_batch02_test_anatomy_slide32_native.py) · [Round 261 preliminary review](out/combined/final-batches/batch-02-round261-test-anatomy-slide31-review.csv)
- [Batch 2 Round 259 output 82 review](out/combined/final-batches/batch-02-round259-test-anatomy-slide29-review.csv)
- [Batch 2 Round 256 output 77 review](out/combined/final-batches/batch-02-round256-test-anatomy-slide26-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide26_visual.py)
- [Batch 2 Round 255 eight-state review](out/combined/final-batches/batch-02-round255-test-anatomy-slide25-review.csv) · [native build/visual repair generator](out/combined/repair_batch02_test_anatomy_slide25_native.py)
- [Batch 2 Round 254 static-slide review](out/combined/final-batches/batch-02-round254-test-anatomy-slide24-review.csv) · [title fit repair](out/combined/repair_batch02_test_anatomy_slide24_titles.py) · [editable green-bullet repair](out/combined/repair_batch02_test_anatomy_slide24_bullet_colors.py) · [bullet alignment repair](out/combined/repair_batch02_test_anatomy_slide24_bullet_alignment.py)
- [Batch 2 Round 253 static-slide review](out/combined/final-batches/batch-02-round253-test-anatomy-slide23-review.csv) · [native headline repair generator](out/combined/repair_batch02_test_anatomy_static_slide23_visual.py)
- [Batch 2 Round 252 seven-state review](out/combined/final-batches/batch-02-round252-test-anatomy-slide22-review.csv) · [native geometry/build repair generator](out/combined/repair_batch02_test_anatomy_slide22_native.py)
- [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md) · [Round 251 static-slide review](out/combined/final-batches/batch-02-round251-test-anatomy-slide21-review.csv) · [Round 251 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide21_visual.py) · [Round 250 static-slide review](out/combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv) · [Round 250 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide20_visual.py) · [Round 249 static-slide review](out/combined/final-batches/batch-02-round249-test-anatomy-slide19-review.csv) · [Round 249 visual repair generator](out/combined/repair_batch02_test_anatomy_static_slide19_visual.py) · [Round 248 five-state review](out/combined/final-batches/batch-02-round248-test-anatomy-slide18-review.csv) · [Round 248 generator](out/combined/repair_batch02_test_anatomy_slide18_native.py) · [356-row live map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
- [Conversion and repair runbook](out/combined/SLIDE_CONVERSION.md)
- [Google Drive access and export procedure](out/combined/GOOGLE_DRIVE_ACCESS.md)
- [Google Slides pilot folder guide](out/combined/google-slides-pilot/README.md)
- [Combined source collection maps and audits](#source-and-slide-mapping)
- [Final batch workspace and records](#final-batch-workspace-and-acceptance-records)
- [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md) · [acceptance record](out/combined/final-batches/batch-01-acceptance.md)
- [Batch 2 Round 180 build and repair generator](out/combined/repair_batch02_round179_slide15_builds.py) · [Round 180 review map](out/combined/final-batches/batch-02-round180-slide15-review.csv) · [Round 179 review map](out/combined/final-batches/batch-02-round179-slide14-review.csv)
- [Batch 2 Round 204 slide 31 review map](out/combined/final-batches/batch-02-round204-slide31-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide31_native.py)
- [Batch 2 Round 209 slide 32 review map](out/combined/final-batches/batch-02-round209-slide32-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide32_native.py)
- [Batch 2 Round 212 slide 33 review map](out/combined/final-batches/batch-02-round212-slide33-review.csv) · [native repair generator](out/combined/repair_batch02_inputspace_slide33_native.py)
- [Batch 2 Round 213 slide 34 review map](out/combined/final-batches/batch-02-round213-slide34-review.csv)
- [Batch 2 Round 214 slide 35 review map](out/combined/final-batches/batch-02-round214-slide35-review.csv) · [Round 215 source discrepancy review](out/combined/final-batches/batch-02-round215-slide37-review.csv)
- [Batch 2 Round 222–230 review maps](#final-batch-workspace-and-acceptance-records) · [Round 229 diagram repair generator](out/combined/repair_batch02_inputspace_slide56_diagram.py) · [Round 222 review map](out/combined/final-batches/batch-02-round222-slide49-review.csv) · [Round 223 review map](out/combined/final-batches/batch-02-round223-slide50-review.csv) · [Round 224](out/combined/final-batches/batch-02-round224-slide51-review.csv) · [Round 225](out/combined/final-batches/batch-02-round225-slide52-review.csv) · [Round 226](out/combined/final-batches/batch-02-round226-slide53-review.csv) · [Round 227](out/combined/final-batches/batch-02-round227-slide54-review.csv) · [Round 228](out/combined/final-batches/batch-02-round228-slide55-review.csv) · [Round 229](out/combined/final-batches/batch-02-round229-slide56-review.csv) · [Round 230](out/combined/final-batches/batch-02-round230-slide57-review.csv) · [Round 216–220 review maps](out/combined/final-batches/batch-02-round216-slide38-review.csv) · [Round 217](out/combined/final-batches/batch-02-round217-slide40-review.csv) · [Round 218](out/combined/final-batches/batch-02-round218-slides41-42-review.csv) · [Round 219](out/combined/final-batches/batch-02-round219-slide43-review.csv) · [Round 220](out/combined/final-batches/batch-02-round220-slide47-review.csv)
- [Batch 2 active diagnostic](out/combined/final-batches/batch-02-diagnostic.md) · [356-row source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv) · [Round 147 review map](out/combined/final-batches/batch-02-round147-slide34-review.csv) · [Round 148 review map](out/combined/final-batches/batch-02-round148-slide35-review.csv) · [Round 149 source/build review](out/combined/final-batches/batch-02-round149-slide36-review.csv) · [Round 150 poster review](out/combined/final-batches/batch-02-round150-poster-review.csv) · [Round 151 slide 37 review](out/combined/final-batches/batch-02-round151-slide37-review.csv) · [Round 152 slide 38 review](out/combined/final-batches/batch-02-round152-slide38-review.csv) · [Round 153 slide 39 review](out/combined/final-batches/batch-02-round153-slide39-review.csv) · [Round 154 slide 40 review](out/combined/final-batches/batch-02-round154-slide40-review.csv) · [Round 155 slide 41 review](out/combined/final-batches/batch-02-round155-slide41-review.csv) · [Round 156 slide 42 review](out/combined/final-batches/batch-02-round156-slide42-review.csv) · [Round 157 slide 43 review](out/combined/final-batches/batch-02-round157-slide43-review.csv) · [Round 158 slide 44 review](out/combined/final-batches/batch-02-round158-slide44-review.csv) · [Round 159 slide 45 review](out/combined/final-batches/batch-02-round159-slide45-review.csv) · [Round 160 slide 45 repair review](out/combined/final-batches/batch-02-round160-slide45-review.csv) · [Round 161 slide 46 font review (superseded)](out/combined/final-batches/batch-02-round161-slide46-review.csv) · [Round 162 slide 46 bullet review](out/combined/final-batches/batch-02-round162-slide46-review.csv) · [Round 163 slide 46 review](out/combined/final-batches/batch-02-round163-slide46-review.csv) · [Round 164 historical slide 47 review](out/combined/final-batches/batch-02-round164-slide47-review.csv) · [Round 165 review for outputs 321–334](out/combined/final-batches/batch-02-round165-slide48-review.csv) · [Round 166 review for outputs 335–339](out/combined/final-batches/batch-02-round166-slide49-review.csv) · [Round 167 review for outputs 340–347](out/combined/final-batches/batch-02-round167-slide50-review.csv) · [Round 168 review for outputs 348–350](out/combined/final-batches/batch-02-round168-slide51-review.csv) · [Round 169 review for outputs 351–356](out/combined/final-batches/batch-02-round169-slide52-review.csv) · [Round 170 review for outputs 162–163](out/combined/final-batches/batch-02-round170-slides04-05-review.csv) · [Round 171 review for output 164](out/combined/final-batches/batch-02-round171-slide06-review.csv)
- [Batch 2 Round 231 repair map](out/combined/final-batches/batch-02-round231-stale-prompt-repair-review.csv) · [Batch 2 356-output live-WIP alignment](out/combined/final-batches/batch-02-round231-live-wip-alignment.csv) · [Round 231 diagnostic](out/combined/final-batches/batch-02-diagnostic.md)
- [Batch 2 Round 235 output 19 first-state generator](out/combined/repair_batch02_test_anatomy_slide5_first_state.py)
- [Batch 2 Round 236 source slide 3 mapping review](out/combined/final-batches/batch-02-round236-slide03-review.csv) · [Batch 2 Round 233 review map](out/combined/final-batches/batch-02-round233-test-anatomy-build-review.csv) · [Round 234 editable diagram-path repair generator](out/combined/repair_batch02_test_anatomy_slide4_diagram.py)
- [Batch 2 Round 194 native generator](out/combined/repair_batch02_inputspace_slide28_native.py) · [Round 194 review map](out/combined/final-batches/batch-02-round194-slide28-review.csv)
- [Batch 2 Round 193 slide 27 native generator](out/combined/repair_batch02_inputspace_slide27_native.py) · [Round 193 review map](out/combined/final-batches/batch-02-round193-slide27-review.csv)
- [Batch 2 Round 192 slide 26 native generator](out/combined/repair_batch02_inputspace_slide26_native.py) · [Round 192 review map](out/combined/final-batches/batch-02-round192-slide26-review.csv)
- [Batch 2 Round 191 slide 25 native generator](out/combined/repair_batch02_inputspace_slide25_native.py) · [Round 191 review map](out/combined/final-batches/batch-02-round191-slide25-review.csv) · [Round 190 generator and review map](out/combined/repair_batch02_inputspace_slide24_native.py) / [review CSV](out/combined/final-batches/batch-02-round190-slide24-review.csv) · [Round 189 generator and review map](out/combined/repair_batch02_inputspace_slide23_native.py) / [review CSV](out/combined/final-batches/batch-02-round189-slide23-review.csv) · [Round 188 generator and review map](out/combined/repair_batch02_inputspace_slide22_native.py) / [review CSV](out/combined/final-batches/batch-02-round188-slide22-review.csv) · [356-row source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
- [Batch 2 Round 181 slide 16 native generator](out/combined/repair_batch02_round181_slide16_native.py) · [Round 181 full-WIP review map](out/combined/final-batches/batch-02-round181-slide16-review.csv)
- [Batch 2 Round 183 slide 18 native generator](out/combined/repair_batch02_inputspace_slide18_native.py) · [Round 183 full-WIP review map](out/combined/final-batches/batch-02-round183-slide18-review.csv)
- [Batch 2 Round 184 slide 19 native generator](out/combined/repair_batch02_inputspace_slide19_native.py) · [Round 184 full-WIP review map](out/combined/final-batches/batch-02-round184-slide19-review.csv)
- [Batch 2 Round 182 slide 17 native generator](out/combined/repair_batch02_round182_slide17_native.py) · [Round 182 full-WIP review map](out/combined/final-batches/batch-02-round182-slide17-review.csv)
- [Batch 2 Round 147 native repair request generator](out/combined/repair_batch02_round147_slide34_native.py)
- [Batch 2 Round 151 slide 37 native repair generator](out/combined/repair_batch02_round151_slide37_native.py)
- [Batch 2 Round 152 slide 38 native repair generator](out/combined/repair_batch02_round152_slide38_native.py)
- [Batch 2 Round 170 agenda and legend native repair generator](out/combined/repair_batch02_round170_agenda_legend_native.py)
- [Batch 2 Round 171 page 6 agenda repair generator](out/combined/repair_batch02_round171_slide06_agenda.py)
- [Batch 2 Round 180 slide 15 build-state and repair generator](out/combined/repair_batch02_round179_slide15_builds.py) · [Round 172 page 7 native build-state repair generator](out/combined/repair_batch02_round172_inputspace_slide07_native.py)
- [Batch 2 Round 173 page 8 native build-state repair generator](out/combined/repair_batch02_round173_slide08_native.py)
- [Batch 2 Round 174 page 9 native build-state repair generator](out/combined/repair_batch02_round174_slide09_native.py)
- [Batch 2 Round 175 page 10 Key Idea line-wrap repair generator](out/combined/repair_batch02_round175_slide10_wrap.py) · [Round 176 page 11 native build-state generator](out/combined/repair_batch02_round176_slide11_native.py) · [Round 177 page 12 native repair generator](out/combined/repair_batch02_round177_slide12_native.py) · [Round 178 page 13 native repair generator](out/combined/repair_batch02_round178_slide13_native.py)
- [Batch 2 Round 172 page 7 source/build review map](out/combined/final-batches/batch-02-round172-slide07-review.csv) · [Round 173 page 8 review map](out/combined/final-batches/batch-02-round173-slide08-review.csv)
- [Batch 2 Round 177 page 12 full-WIP review map](out/combined/final-batches/batch-02-round177-slide12-review.csv) · [Round 178 page 13 full-WIP review map](out/combined/final-batches/batch-02-round178-slide13-review.csv)
- [Batch 2 Round 174 page 9 review map](out/combined/final-batches/batch-02-round174-slide09-review.csv) · [Round 175 page 10 full-WIP review map](out/combined/final-batches/batch-02-round175-slide10-review.csv) · [Round 176 page 11 full-WIP review map](out/combined/final-batches/batch-02-round176-slide11-review.csv)
- [Batch 2 Round 153 slide 39 native repair generator](out/combined/repair_batch02_round153_slide39_native.py)
- [Batch 2 Round 154 slide 40 native repair generator](out/combined/repair_batch02_round154_slide40_native.py)
- [Batch 2 Round 155 slide 41 native repair generator](out/combined/repair_batch02_round155_slide41_native.py)
- [Batch 2 Round 156 slide 42 native repair generator](out/combined/repair_batch02_round156_slide42_native.py)
- [Batch 2 Round 157 slide 43 native repair generator](out/combined/repair_batch02_round157_slide43_native.py)
- [Batch 2 Round 158 slide 44 native repair generator](out/combined/repair_batch02_round158_slide44_native.py)
- [Batch 2 Round 159 slide 45 native build generator](out/combined/repair_batch02_round159_slide45_native.py)
- [Batch 2 Round 160 slide 45 bullet repair generator](out/combined/repair_batch02_round160_slide45_bullets.py)
- [Batch 2 Round 161 slide 46 font repair generator](out/combined/repair_batch02_round161_slide46_native.py)
- [Batch 2 Round 162 slide 46 bullet and text-inset repair generator](out/combined/repair_batch02_round162_slide46_bullet.py)
- [Batch 2 Round 163 slide 46 table-width assessment and restore generator](out/combined/repair_batch02_round163_slide46_table_columns.py)
- [Batch 2 Round 164 slide 47 build expansion and repair generator](out/combined/repair_batch02_round164_slide47_builds.py)
- [Batch 2 Round 165 note-size and empty-note repair generator](out/combined/repair_batch02_round165_note_sizes.py)
- [Batch 2 Round 165 slide 48 build, formula, title, and geometry repair generator](out/combined/repair_batch02_round165_slide48_builds.py)
- [Batch 2 Round 166 slide 49 build-state and typography repair generator](out/combined/repair_batch02_round166_slide49_builds.py)
- [Batch 2 Round 167 slide 50 build and native repair generator](out/combined/repair_batch02_round167_slide50_builds.py)
- [Batch 2 Round 167 source-derived symbol asset builder](out/combined/prepare_batch02_round167_symbol_assets.py)
- [Batch 2 Round 168 slide 51 build and text-wrap repair generator](out/combined/repair_batch02_round168_slide51_builds.py)
- [Batch 2 Round 169 slide 52 build and bullet-geometry repair generator](out/combined/repair_batch02_round169_slide52_builds.py)
- Artifact locations: [`out/combined/`](out/combined/) for durable sources, maps and scripts; [`out/combined/final-batches/`](out/combined/final-batches/) for batch records; ignored [`out/.build/`](out/.build/) for rebuildable PPTX, PDFs, renders, and temporary files.

This top-level README is the single project-wide index for source-selection audits, inventories, conversion scripts, maps, and per-round review records. Historical round entries preserve their recorded state; use the dated current checkpoint at the top of this README and `out/PLAN.md` for live status.

## Batch 1 acceptance milestone — 2026-11-29, Round 58

At this 2026-11-29 milestone, Batch 1 had been accepted and Batch 2 was the next active batch. The same native Google Slides deck was
renamed in the shared project root to [CS408 Batch 1 - accepted - 272 slides
(Round 57)](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit).
Its readback has 272 slides at revision `LKa7qE7SnaYQHQ`. The 272-page
Round 56b Google PDF, full-page review, Round 57 local package/order
validation, and native notes audit pass. The user confirmed output 29 / object
`p26` is fine; it remains unchanged and is no longer an exception. See the
[Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md).

**Keep working through all 16 batches in order.** Do not end at planning,
documentation, a pilot, a partial batch, or a successful import. When an
approval or source is delayed, record the exact dependency in STATUS and keep
advancing independent work. Close the project only after every batch passes
the full acceptance gate. See the [current plan](out/PLAN.md), [conversion
runbook](out/combined/SLIDE_CONVERSION.md#batch-1-reusable-conversion-and-repair-method),
and [final-batch workspace](#final-batch-workspace-and-acceptance-records).

## Historical progress checkpoints — Batch 2 (superseded by the current checkpoint above)
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 253 repaired and reviewed output 67 / native `p24` for Test Anatomy source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero chunks, and no transition, so this remains one complete static state. A fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered from the connected PDF after the helper stopped during full-deck rasterization, then compared with the exact source. Native title `p24_i498` is editable 36 pt Source Sans Pro with “Doubles” bold and blue; poster `p24_i497` remains an editable picture. Removing the import-only blank paragraph/bullet indent and widening the transparent text box restores the source three-line wrap. Notes read 9 pt. WIP `[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit)` has 281 ordered slides at revision `lCLL2S5MClSgyw`; the 356-row live map has 281 unique contiguous positions and 75 unmapped outputs. At 17:29 Indianapolis time, a fresh WIP metadata read and project-root listing both succeeded and confirmed the canonical WIP ID/title and STATUS document; no current Drive connection errors or 404s were observed. If a future call returns 404, verify its exact ID against fresh project-root metadata or the canonical link, correct copied-ID errors, and retry a read before diagnosing access. No Drive or LibreOffice permission is pending. `python3 codex_usage.py read` timed out at 17:26 Indianapolis time while opening Codex `/status`, so current usage percentages are unavailable; 97%/100% is historical. Continue at output 68 / source order 24 / exact Fall PDF page 23. Full-batch review, output 298 source-revision discrepancy, deckwide note audit, exception log, and Batch 2 acceptance remain open.

**Historical Round 250 checkpoint (superseded by Round 252).** At that checkpoint, output 58 / native `p21` had passed review against exact Fall PDF page 19; notes were 9 pt and native objects editable. Its 275-page PDF SHA256 was `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`. See the [Round 250 review map](out/combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv) and [repair generator](out/combined/repair_batch02_test_anatomy_static_slide20_visual.py).

The current repair maps are [Round 245 source slides 12–15](out/combined/final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv), [Round 243 source slide 10](out/combined/final-batches/batch-02-round243-test-anatomy-slide10-review.csv), and [Round 244 source slide 11](out/combined/final-batches/batch-02-round244-test-anatomy-slide11-review.csv); see the native generators [for source slide 10](out/combined/repair_batch02_test_anatomy_slide10_native.py) and [source slide 11](out/combined/repair_batch02_test_anatomy_slide11_native.py). Rounds 241–242 are documented in the [conversion and repair runbook](out/combined/SLIDE_CONVERSION.md).

Earlier round entries are historical evidence; use the current checkpoint at the top, the active diagnostic, and `out/PLAN.md` for live status.


The Round 126 local expanded-candidate snapshot had 356 ordered slides: 308 generated
build-state rows, 46 other source-slide rows, and two dividers. All 356 slides
have 9 pt speaker-note metadata. Test Anatomy’s 17 build-bearing slides are
classified (15 expansions into 83 states and two static builds). Input Space’s
38 selected, unskipped build-bearing slides are classified (29 expansions into
225 cumulative states and nine static builds). Input Space source order 35 is
a skipped show-tree node and is excluded. The 85 Test Anatomy and 238 selected
Input Space build targets all resolve in the crosswalks.

Round 118 verifies outputs 212–216 / Input Space slide 16. Round 120 reviews
output 225 / source slide 18 against exact Fall PDF page 18. The editable 4×5
table now has all 20 source values, the exact portrait crop is restored, and
native Source Sans Pro / Source Code Pro styles plus the slanted banner have
been repaired. The final one-page pilot PDF is 51,653 bytes, SHA256
`33517f5e5dde253c7bc5a881fe7af752f8105433b0d987374e427b90f97268d`; native
readback confirms the cell values, styles, image, and 9 pt note. Pilot evidence
is in the [R120 review map](out/combined/final-batches/batch-02-round120-slide18-review.csv).

Round 121 reviews outputs 226–231 / Input Space slide 19 against exact Fall
PDF page 19. The local repair restores the 3×4 editable table and bullet
glyphs; the six ordered build states remain separate. The native pilot restores
Source Sans Pro and Source Code Pro, reads back all 12 table values and 9 pt
notes, and its six-page Google PDF (83,674 bytes; SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`) matches
the source progression. See the [R121 review map](out/combined/final-batches/batch-02-round121-slide19-review.csv)
and [repair script](out/combined/repair_batch02_inputspace_slide19.py).

Round 122 reviews output 232 / Input Space slide 20 against exact Fall PDF
page 20. The native pilot restores Source Sans Pro / Source Code Pro,
source-bold emphasis, and single-line tree labels by widening four editable
text boxes while keeping their centers and 28 pt size. Its one-page Google PDF
is 68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`; the
page matches the exact source and the note remains 9 pt. See the [R122 review
map](out/combined/final-batches/batch-02-round122-slide20-review.csv).

Round 126 reviews outputs 233–239 / Input Space slide 21 against exact Fall
PDF page 21. The tracked repair restores all 28 editable bullet glyphs at 100%
scale after the 80% pilot still appeared too small. The native pilot restores
Source Sans Pro, bold emphasis, and source indents. Native readback confirms
seven ordered states, 33.12 pt body and Arial bullets, and 9 pt notes. Its
final seven-page Google PDF is 39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`; all
pages match the exact source progression. See the [R126 review map](out/combined/final-batches/batch-02-round126-slide21-review.csv) and [repair
script](out/combined/repair_batch02_inputspace_slide21_bullets.py).
Round 127 reviews outputs 240–249 / Input Space slide 22 against exact Fall
PDF page 22. The ten ordered states retain editable text and diagram objects.
Native Source Sans Pro restoration exposed an import-specific wrap difference;
34 pt on the affected paragraphs keeps the final bullet above the diagram, and
the white “one” run was made visible. All ten final Google pages were inspected.
The PDF is 142,335 bytes, SHA256
`38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`; native
readback confirms revision `f73lLy8CHYPOMw` and 9 pt notes. See the [R127
review map](out/combined/final-batches/batch-02-round127-slide22-review.csv).
Round 128 reviews output 250 / Input Space slide 23 against exact Fall PDF
page 23. Source Sans Pro, 34 pt affected paragraphs, 16.2 pt bullets, and
widened subscript labels keep all text above the diagram; all 17 native page
objects remain editable, with no image fallback. The one-page Google PDF is
41,504 bytes, SHA256
`ce969a7fd52b65b16bc23ec909a5be19f2d1b5ff5e08b685887d51c314aff09b`; native
readback confirms 9 pt notes and revision `pS1DIjzyyyeChg`. See the [R128
review map](out/combined/final-batches/batch-02-round128-slide23-review.csv).
Round 129 reviews outputs 251–252 / Input Space slide 24 against exact Fall
PDF page 24. Both states remain editable; restoring Source Sans Pro and 34 pt
on paragraphs 2–3 keeps the final bullet above the diagram. The two-page
Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; native
readback confirms revision `43cN0nvRGPnUAA`, 20/21 editable page elements, and
zero image elements. See the [R129 review map](out/combined/final-batches/batch-02-round129-slide24-review.csv).
Round 130 reviews output 253 / Input Space slide 25 against exact Fall PDF
page 25. The native repair restores source font metrics, bullets and emphasis,
widens the `b1`–`b4` labels, and rotates the question text with its editable
callout. All 19 page elements remain editable; no image fallback is used. The
one-page Google PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`; native
readback confirms revision `dAzwimti2_3Z7Q` and 16.2 pt bullet glyphs. The
“Black Box / SUT” outline is approximated by editable dark-gray text because
Google Slides does not preserve that source text-outline effect. See the
[R130 review map](out/combined/final-batches/batch-02-round130-slide25-review.csv).
The tracked [356-row output map](out/combined/final-batches/batch-02-expanded-slide-map.csv)
links every source/build row to its latest pilot review record, where available.

The 356-slide local R126 candidate includes the slide 21 bullet repair. Reviewed
pilot repairs for outputs 180–255 remain to be reconciled into the same 92-slide
root WIP after source review; the latest full Google export is still Round 74.
Round 131 reviews output 254 / Input Space slide 26. The native pilot widens
the editable body box to restore source-like wraps and uses dark-gray editable
text for the otherwise invisible white outlined word “one”. All 17 page
elements remain editable with zero images; the one-page Google PDF is 55,587
bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`, and was
inspected against exact Fall PDF page 26. See the [R131 review map](out/combined/final-batches/batch-02-round131-slide26-review.csv).
Round 132 reviews output 255 / Input Space slide 27. Widening the native body
box restores source-like wrapping and keeps the last bullet above the diagram;
the dark-gray “one” remains editable. The 17-element slide has no image
fallback. Its one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; it was
inspected against exact Fall PDF page 27. See the [R132 review map](out/combined/final-batches/batch-02-round132-slide27-review.csv).
Round 133 completed pilot review for outputs 256–259 / Input Space slide 28,
then its native table, font, and emphasis repairs were integrated into the
same root WIP. The four-state pilot PDF has 4 pages, 42,103 bytes, SHA256
`9e761c4fc534eaf216af63155e4a8c09c21d4f0fec10a4c1e737065be3ad3779`; all
pages were checked against exact Fall PDF page 28. Outputs 66–68 now also have
the verified native repairs for source slides 26–28. Historical Round 133 checkpoint: the 356-slide candidate
had not yet been reconciled into the then-92-slide root WIP. See the [R133 review map](out/combined/final-batches/batch-02-round133-slide28-review.csv) and [local
table repair](out/combined/repair_batch02_inputspace_slide28_table.py). Its
next-export instruction was superseded by later full-WIP integration and
review rounds. Use the current checkpoint at the top of this README for today's
work. See [Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md),
[PPTX repair](out/combined/repair_batch02_inputspace_slide18.py), and
[native Slides repair request builder](out/combined/repair_batch02_inputspace_slide18_native.py).

Round 103 removes 59 copied, unprinted prompt objects and restores the pale
anatomy image on 30 candidate placements. A seven-slide Google pilot in
`Pilots` (ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, revision
`g8ZEv-MWfeslXg`) confirms the prompt is absent and the background art is
behind editable text. Its seven-page Google PDF SHA256 is
`cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`.
At this Round 103 checkpoint, the 92-slide root WIP had not yet been reconciled;
full candidate review and repair were still underway.

Round 104 repairs expanded output 109 / Input Space source slide 1 locally:
the editable title panel and source Bebas Neue 97 pt title are layered above
the photo/gradient, and a small source-PDF crop restores the missing text-free
photo region at the left. The one-slide Google pilot readback confirms the
editable title and picture patch; its fresh one-page PDF (462,850 bytes,
SHA256 `37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`)
was inspected against exact Fall PDF page 1. This repair is pilot-verified,
not merged into the 92-slide WIP. See the
[repair script](out/combined/repair_batch02_inputspace_cover.py),
[output review row](out/combined/final-batches/batch-02-round104-cover-review.csv),
and [diagnostic](out/combined/final-batches/batch-02-diagnostic.md#round-104--input-space-cover-title-and-gradient-repair).

Round 105 reviewed the 51-state Input Space source slide 3 build at outputs
111–161. The final-state Google pilot showed three Source Sans Pro 14 pt legend
labels wrapped after import substituted Arial. A native font-family repair on
the seven editable labels fixes the wrapping; its one-page Google PDF was
checked against exact Fall page 3 (91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`). Round 271 subsequently applied Source Sans Pro 14 pt to the seven editable
labels on all 51 states in the full WIP and reviewed outputs 111–161. See the
[Round 105 review map](out/combined/final-batches/batch-02-round105-slide03-review.csv)
and the [Round 271 full-WIP review map](out/combined/final-batches/batch-02-round271-inputspace-slide03-review.csv).

Round 106 piloted removal of four empty bullet paragraphs from output 162 / Input Space slide 4. Round 272 read back the live `p44` and found exactly six visible paragraphs with no empty bullets, so no cleanup was needed in the full WIP. The pilot remains evidence only; see the [Round 272 full-WIP review](out/combined/final-batches/batch-02-round272-inputspace-slide04-review.csv). See the [R106 repair script](out/combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [review map](out/combined/final-batches/batch-02-round106-slide04-review.csv).

Round 108 repairs outputs 165–166 / Input Space slide 7 by merging the final continuation into one editable text box and restoring Source Sans Pro 36 pt after Google substituted Arial. The two-page Google PDF matches Fall page 7; apply both repairs to the full WIP.

Round 109 repairs outputs 167–169 / Input Space slide 8: the exact clipped portrait is restored in all three states, and the final overlapping continuation is merged into one editable box. Native Source Sans Pro 36 pt fixes the Google import overflow on outputs 168–169. All three Google PDF pages match exact Fall page 8, and native readback confirms 9 pt notes. The [R109 repair script](out/combined/repair_batch02_inputspace_slide08_builds.py) and [review map](out/combined/final-batches/batch-02-round109-slide08-builds-review.csv) record the pilot; it is not integrated into the full WIP.

Round 112 repairs and verifies all nine cumulative states of Input Space slide 9 at outputs 170–178. It restores editable arrows 438 and 443 in the Google-import direction so they point from their callouts to “Choose” and “block,” matching exact Fall PDF page 9. Native readback confirms editable arrows and 9 pt notes on all states. The nine-page Google PDF is 65,218 bytes, SHA256 `3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. The [R112 repair](out/combined/repair_batch02_inputspace_slide09_build_arrows.py) and [review map](out/combined/final-batches/batch-02-round112-slide09-review.csv) record the evidence. This is historical pilot evidence; the current full-WIP status is in the Round 175 checkpoint.

Round 113 verifies output 179 / Input Space slide 10 against exact Fall PDF page 10. Its rotated Key Idea banner intentionally overlaps the underlying paragraph and arrows; the Google import also changed its mixed-style text wrap. A native Source Sans Pro 32 pt update restores the source's three-line wrap, and readback confirms bold, underline, color, and 9 pt speaker notes. The final one-page Google PDF is 61,506 bytes, SHA256 `310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2`. The [native repair request generator](out/combined/repair_batch02_inputspace_slide10_keyidea.py) and [R113 review map](out/combined/final-batches/batch-02-round113-slide10-review.csv) record the pilot process. Round 175 integrated the repair into the full WIP and verified output 179 in the fresh full export. Outputs 180–197 and 210–224 still need full-WIP integration and full-export confirmation.

Round 114 verifies all five cumulative states of Input Space slide 12 at outputs
198–202 against exact Fall PDF page 12. The native Google import wraps the
28 pt editable table header and renders the grouped examples too large for their
boxes. A revision-guarded native repair widens table column 0 by 30 pt while
taking 10 pt from each numeric column, sets grouped Test Set text to 22 pt,
widens both OR label boxes, and widens the Test Set 3 value box. The five-page
Google PDF is 124,787 bytes, SHA256
`2b44d13e918d988bfd02bbbf09adf3821ed8ded782d77ec166d51bf2f7748e98`. All five
pages were visually checked in order; the five builds progress through Test Set
1, OR 1, Test Set 2, OR 2, and Test Set 3. The table, diagram, text, and groups
remain editable. Local notes XML retains 9 pt text. This remains pilot evidence;
apply the repair to outputs 198–202 in the full WIP. See the [R114 request
generator](out/combined/repair_batch02_inputspace_slide12_build_groups.py) and
[review map](out/combined/final-batches/batch-02-round114-slide12-review.csv).

Round 115 verifies all six cumulative states of Input Space slide 13 at outputs
203–208 against exact Fall PDF page 13. The states reveal the five table columns
in order, followed by the final ∈b4 callout. The native Google import wrapped
several editable table headers and rendered the example text too large; a
revision-guarded repair widens the first table column by 30 pt while taking
7.5 pt from each remaining column, reduces the editable example text from 30 pt
to 22 pt, and widens the final `null` text box. The six-page Google PDF is
153,561 bytes, SHA256
`c95bca9924876e26a184dec10d09aebbe40540e2b1cc1ae74f2d2461cc295a4a`. All six
pages were visually checked in order against the exact Fall source; the table,
labels, examples, and callout remain editable. Local notes XML retains 9 pt text.
This is pilot evidence only; apply the repair to outputs 203–208 in the full
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](out/combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](out/combined/final-batches/batch-02-round115-slide13-review.csv).

Round 116 reviews output 209 / Input Space source slide 14 against exact Fall
PDF page 14. The native Google import wraps the editable `Characteristic` table
heading and breaks the example labels across lines. A revision-guarded native
repair widens table column 0 by 30 pt while taking 7.5 pt from each of the four
remaining columns, reduces the six example/value text shapes and six membership
labels from 30 pt to 22 pt, and widens the `null` box. The one-page Google PDF
is 120,896 bytes, SHA256
`4cd6dd5ae3b96fc318d85f0f4302aa43a348095e1ae07227956a8f5dd53e750a`. The
complete page was visually compared with exact Fall PDF page 14. Native
readback confirms 21 editable elements, a 3-row by 5-column table, and 9 pt
speaker notes. This is pilot evidence only; integrate the repair into the same
root WIP after full-candidate reconciliation, then inspect the complete deck.
See the [R116 repair generator](out/combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](out/combined/final-batches/batch-02-round116-slide14-review.csv).

### Historical pilot notes — Round 117–118 (current WIP work is above)

Round 117 rechecked outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Round 180 later integrated and reviewed
outputs 210–211 in the full WIP; the R117 map is retained as pilot evidence.
See the [R117 review map](out/combined/final-batches/batch-02-round117-slide15-review.csv).

Round 118 verifies outputs 212–216 / Input Space source slide 16. The build map
hides editable Key Idea panel shape 636 and text shape 637 until the fifth
state, fixing the panel that covered the first four states. Native readback
confirms Source Sans Pro 36 pt with the original bold, blue, and green runs
restores the exact Fall PDF page 16 callout wrap. All five pilot pages match
the source. The Google PDF is 283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. This
small pilot was not full-WIP integration at that checkpoint. The current next
step is output 212 / WIP page 94: integrate this five-state group, then outputs
217–224 for slide 17. See the [R118 review map](out/combined/final-batches/batch-02-round118-slide16-review.csv).


The candidate retains the three-state Input Space slide 8 and ten-state slide
22 sequences, and now includes all other classified sequences. The build map
records the movie-start target on source slide 32 as its complete static poster
composite: the Keynote package contains poster PNG assets but no playable movie
file. The local editable-table repair restores 21 tables and all 312 mapped
cells. Round 101 package order, map rows, ZIP integrity, and notes were checked
locally; the 356-page LibreOffice PDF is diagnostic only. A nine-slide
[Google pilot for Input Space slide 17](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit)
contains the divider and all eight ordered states. It replaces the poster with
the exact clipped portrait, restores editable table and text styling, and
widens the body to 920 pt. Native readback at revision `1pLsxVTH4MD9DQ`
confirms the 59 pt title, 36 pt body and Key Idea, 4×5 editable table,
preserved bold/underline runs, portrait, code, and 9 pt notes. After the
Key Idea was raised from 27 pt to the source-matched 36 pt, a fresh nine-page
Google PDF (139,266 bytes, SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`)
visually matched the exact Fall PDF page 17's three-line Key Idea wrap.

At the historical Round 98 checkpoint, the existing native Google WIP had 92
slides and Round 74 was its latest full-deck Google PDF; no full-batch write
or fresh full export had occurred at that time. Round 98 removes an unmapped prompt from Test Anatomy slide 4 states
at outputs 9–18. The tracked repair and an 11-slide Google pilot verify the
clean title, ordered diagram sequence, and 9 pt notes; the 11-page PDF is
157,649 bytes, SHA256
`320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`. Round 97
repaired slides 11 and 15 in the local candidate while
preserving the original table grid. Its 21-slide Google pilot confirms 19
editable tables with all 216 populated cells in Source Sans Pro 28 pt, correct
ordered line builds, the original table geometry, the editable source divider,
and 9 pt notes on all slides. Its 21-page Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`; all
pages were inspected, including full pages 19 and 21. The R97 candidate is
ready for comprehensive review, not acceptance. Next: finish full candidate
review, reconcile into the same native WIP after re-reading exact metadata and
revision, read back all native order/objects/9 pt notes, export and inspect a
fresh Google PDF page by page, and close the acceptance record before Batch 3.
The active [plan](out/PLAN.md), [STATUS
Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit),
[Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md),
[build manifest](out/combined/final-batches/batch-02-build-expansion.json),
[Input Space table map](out/combined/final-batches/batch-02-input-space-table-map.csv),
[runbook](out/combined/SLIDE_CONVERSION.md), [batch workspace](#final-batch-workspace-and-acceptance-records),
and [Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) contain the current
procedures and evidence. Continue through all 16 batches in order.

# CS 408 Software Testing materials

This directory holds two CS 408 resources:

- The Fall 2026 study guide is a reading PDF with lectures, exercises, and
  course maps.
- The editable Slides project starts from a 2,235-slide candidate collection
  built around the Spring 2026 sequence and earlier material. Source selection
  is complete: use the full Fall 2026 source wherever it covers a topic, and
  add only complete older topics absent from Fall. The 57-deck decisions and
  six older-only topics are recorded in the [source-deck audit](out/combined/source-deck-topic-audit.csv)
  and [older-topic audit](out/combined/older-topic-selection-audit.csv). The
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
[runbook](out/combined/SLIDE_CONVERSION.md#fall-pdf-coverage-and-keynote-preview-limits).

## Source and slide mapping

The older combined slide collection is a provenance and comparison baseline; its
2,235 slides are not the final selected course set. Final source choices are
recorded in the [57-deck source audit](out/combined/source-deck-topic-audit.csv),
[older-topic selection audit](out/combined/older-topic-selection-audit.csv),
and [Fall source-version crosswalk](out/combined/source-version-crosswalk.csv).
Use the complete Fall source wherever Fall covers the topic, and include only
complete selected older-only topics. Do not redo the content-selection audit.

For a legacy combined-slide number, find the containing row in
[out/combined/sources.csv](out/combined/sources.csv) or
[out/combined/sources.json](out/combined/sources.json). The row's
`first_slide`/`last_slide` gives the source range; subtract `first_slide` and
add one to get the visible page within that source deck. When present,
`visible_indices` maps that visible page to its saved Keynote slide/build, and
`original_pdf_page_flags` records whether the combined page reused the paired
PDF export. Use the [editable-parts manifest](out/combined/editable-parts-manifest.json)
to locate the legacy PowerPoint part. These legacy maps help trace provenance;
for active work, the batch's source/build map and native readback are
authoritative.

From the repository root, this lookup maps legacy combined slide 230 to its
source deck and editable part:

```sh
slide=230
jq --argjson slide "$slide" '
  .[] | select(.first_slide <= $slide and $slide <= .last_slide)
  | ($slide - .first_slide) as $offset
  | {source, source_kind, paired_pdf, visible_page: ($offset + 1),
     keynote_index: .visible_indices[$offset],
     reused_original_pdf: .original_pdf_page_flags[$offset]}
' out/combined/sources.json
jq --argjson slide "$slide" '
  .[] | select(.first_slide <= $slide and $slide <= .last_slide)
  | {file, first_slide, last_slide}
' out/combined/editable-parts-manifest.json
```

For final deliverables, follow [the 16 batch boundaries](out/combined/BATCH_BOUNDARIES.md)
and the [final-batch workspace and records](#final-batch-workspace-and-acceptance-records).
Keep each source deck, topic, and meaningful build sequence whole and ordered.
Keep reproducible scripts, maps, manifests, and concise evidence in Git; put
rebuildable PPTX/PDF/render files in ignored `out/.build/`; put exactly the 16
deliverable Google Slides decks in the shared project root and all temporary,
intermediate, or review decks in `Pilots`. The [runbook](out/combined/SLIDE_CONVERSION.md) and
[Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) give the conversion and
round-trip procedures.

## Documentation and workflow

| Step | Instructions | What to keep |
| --- | --- | --- |
| 1. Locate the source | Use the [source and slide mapping guide](#source-and-slide-mapping), then follow the active batch map and the [completed content audits](#project-documents). | The exact source deck/revision, source slide, build state, and current batch output position. |
| 2. Build and diagnose the current batch | Follow the [conversion runbook](out/combined/SLIDE_CONVERSION.md). Reuse verified rules; create small isolated Drive pilots in `Pilots` for unfamiliar slide families. Add one full-slide solid pale-yellow (`#FFF2CC`) editable divider before every original source deck. Center the exact source filename in 24 pt bold Arial and the following topic in 28 pt regular Arial. Map each divider separately. Build and repair the reproducible PPTX locally before import. | The current batch PPTX, its ordered source/build map, divider rows, and local diagnostics. |
| 3. Upload and verify in Google | Use the [Google Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md) for paced imports, native readback, and API-only PDF export/fetch, including contiguous API copies when an export exceeds transfer limits. Keep exactly 16 deliverable WIP/accepted batch decks at root; put temporary/intermediate/test/review copies in `Pilots`. | The batch's native deck URL, structural readback, Google PDF, and page-by-page review. |
| 4. Compare and improve | Follow the [roundtrip checks](out/combined/SLIDE_CONVERSION.md#run-and-evaluate-a-google-roundtrip) and run the [local audit script](out/combined/google-slides-pilot/audit_conversion_pilot.py). Check page order, content and code, image crops, graph endpoints, and actual editability. Record where each defect first appeared and retest the smallest repair. Retain disposable render PNGs, contact sheets, and repair images during ordinary work. Remove files only during a separately requested cleanup: prepare and share an exact-path manifest, then wait for the user's separate approval before deleting only those listed paths. | The comparison result, a reusable repair rule, any exceptions, and what remains open. |
| 5. Apply verified repairs to the batch | Keep one full-batch WIP deck in the shared Drive root and apply confirmed visual fixes in that same native deck. Keep the local PPTX and maps as the reproducible source; use local rebuilds when a structural or content change requires them, then reconcile the WIP deck and verify the affected order/pages. | A versioned WIP deck, its PDF comparison, and an updated runbook. |

## Project documents

- [Overall completion goal and project rules](GOAL.md) — read this file, but
  do not edit it unless the user explicitly asks.
- [Live plan and time estimates](out/PLAN.md)
- [Last-resort manual Keynote-to-PDF request list](out/MANUALLYCONVERT.md)
- [Codex usage reader for the live status report](codex_usage.py)
- [Live Google Drive `STATUS` document](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
  — native Google Doc, verified directly in the CS 408 project folder root
  above `Pilots`; refresh it hourly using the ordered fields in
  [the live plan](out/PLAN.md#required-live-status-document). Every character
  in STATUS must be Arial 8 pt; headings may be bold or italic but stay at 8 pt.
- [Combined slide maps, manifests, and source audits](#source-and-slide-mapping)
- [Final 16-batch boundaries and deck/topic sequence](out/combined/BATCH_BOUNDARIES.md)
- [Final batch workspace and acceptance records](#final-batch-workspace-and-acceptance-records)
- [Batch 1 diagnostic, historical findings, and accepted status](out/combined/final-batches/batch-01-diagnostic.md)
- [Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md)
- [Batch 2 current diagnostic and remaining work](out/combined/final-batches/batch-02-diagnostic.md)
- [Batch 2 global Test Anatomy prompt/background repair](out/combined/repair_batch02_test_anatomy_global_overlay.py) and [Round 103 affected-output review map](out/combined/final-batches/batch-02-round103-overlay-review.csv)
- [Batch 2 Input Space cover repair](out/combined/repair_batch02_inputspace_cover.py) and [Round 104 output review map](out/combined/final-batches/batch-02-round104-cover-review.csv)
- [Batch 2 Input Space slide 3 expanded-build review](out/combined/final-batches/batch-02-round105-slide03-review.csv)
- [Batch 2 Input Space slide 4 empty-bullet repair](out/combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [Round 106 review map](out/combined/final-batches/batch-02-round106-slide04-review.csv)
- [Batch 2 Input Space slide 7 build-text repair](out/combined/repair_batch02_inputspace_slide07_build_text.py) and [Round 108 review map](out/combined/final-batches/batch-02-round108-slide07-review.csv)
- [Batch 2 Input Space slide 8 three-state repair](out/combined/repair_batch02_inputspace_slide08_builds.py) and [Round 109 review map](out/combined/final-batches/batch-02-round109-slide08-builds-review.csv)
- [Batch 2 Input Space slide 9 editable-arrow repair](out/combined/repair_batch02_inputspace_slide09_build_arrows.py) and [Round 112 review map](out/combined/final-batches/batch-02-round112-slide09-review.csv)
- [Batch 2 Input Space slide 10 native Key Idea repair](out/combined/repair_batch02_inputspace_slide10_keyidea.py) and [Round 113 review map](out/combined/final-batches/batch-02-round113-slide10-review.csv)
- [Batch 2 Input Space slide 12 grouped-text/table repair](out/combined/repair_batch02_inputspace_slide12_build_groups.py) and [Round 114 review map](out/combined/final-batches/batch-02-round114-slide12-review.csv)
- [Batch 2 Input Space slide 13 table/examples repair](out/combined/repair_batch02_inputspace_slide13_build_table_examples.py) and [Round 115 review map](out/combined/final-batches/batch-02-round115-slide13-review.csv)
- [Batch 2 Input Space page 2 native-bullet repair](out/combined/repair_batch02_inputspace_page2_bullets.py)
- [Batch 2 Input Space page 3 graph repair](out/combined/repair_batch02_inputspace_page3_graph.py)
- [Batch 2 Input Space page 8 portrait and text repair](out/combined/repair_batch02_inputspace_page8_portrait.py)
- [Batch 2 Input Space page 9 editable-arrow repair](out/combined/repair_batch02_inputspace_page9_arrows.py)
- [Batch 2 Input Space page 17 exact portrait repair](out/combined/repair_batch02_inputspace_page17_portrait.py)
- [Batch 2 editable-table map](out/combined/final-batches/batch-02-input-space-table-map.csv)
  and [local PPTX table repair](out/combined/repair_batch02_inputspace_tables.py),
  which restores the 312 mapped cells across 21 tables
- [Batch 2 Input Space source-photo crop for partition slides](out/combined/prepare_batch02_inputspace_partition_portraits.py)
- [Batch 2 source inputs, page maps, build sequences, and object crosswalks](#final-batch-workspace-and-acceptance-records)
- [Batch 2 page 8 portrait and editable-text repair script](out/combined/repair_batch02_inputspace_page8_portrait.py)
- [Local and Drive pilot artifact organization](out/combined/google-slides-pilot/README.md)
- [Batch 1 Keynote order/build decoder](out/combined/audit_keynote_build_sequences.py),
  with [Introduction sequence audit](out/combined/final-batches/batch-01-introduction-build-sequences.csv)
  and [Fault/Error sequence audit](out/combined/final-batches/batch-01-fault-error-build-sequences.csv)
- [Build-state expander](out/combined/expand_batch_build_states.py),
  [small-pilot PPTX slide/package pruner](out/combined/prune_pptx_slides.py), and
  [Batch 1 build-state decisions and chunk map](out/combined/final-batches/batch-01-build-expansion.json)
- [Batch 1 Round 30 repair-asset builder](out/combined/build_batch01_round30_repair_assets.py)
- [Batch 1 live-order reorder planner](out/combined/plan_batch01_wip_reorder.py) — dry-run from a fresh 272-slide native readback; does not call Drive or edit Slides
- [Conversion runbook, pilot logs, and reusable repair rules](out/combined/SLIDE_CONVERSION.md)
- [Google Drive access, paced upload/export workflow, and visible Slides comment method](out/combined/GOOGLE_DRIVE_ACCESS.md)

## Branch, restart, and publishing policy

The intended working branch is `spring+2027+bianchi`, based on the Fall 2026
source branch at commit `900304aa`. Check the actual branch and worktree at the
start of a new session. Do not change Git remotes or config. **The user handles
staging, commits, and pushes; never commit or push unless explicitly told.**

Keep this branch as a reproducible project record, not an archive of large
rendered slide files. Track Markdown, scripts, maps, manifests, compact
reports, and small evidence. Keep rebuildable full-size PPTX/PDF/render files
in ignored `out/.build/`; keep full native batch decks in the shared Drive
project root and every temporary/intermediate/test/review deck in `Pilots`. Verify file ID, type,
parent, and size before relying on a Drive artifact; never assume an untracked
local file has been uploaded.

The temporary root `PROMPT.md` and `out/BRANCH_AND_HANDOFF.md` machine-handoff
files were consolidated into this README, the live [plan](out/PLAN.md), the
[Drive guide](out/combined/GOOGLE_DRIVE_ACCESS.md), and the
[conversion runbook](out/combined/SLIDE_CONVERSION.md), then retired on
2026-11-29. Recreate a concise machine handoff only when the project actually
moves to another machine; use these maintained docs as its source. `GOAL.md`
remains user-owned and must not be edited unless the user says to do so.

## Working artifacts, scripts, and folders

- [Combined collection folder](out/combined),
  [source map CSV](out/combined/sources.csv), [source map JSON](out/combined/sources.json),
  [Fall 2026 source-version crosswalk](out/combined/source-version-crosswalk.csv),
  [Fall PDF metadata/page-count audit](out/combined/fall-source-metadata.csv), and
  [Fall Keynote source inventory](out/combined/fall-keynote-inventory.csv),
  [57-deck Fall/Spring topic audit](out/combined/source-deck-topic-audit.csv), and
  [branch-level source blob comparison](out/combined/source-branch-diff-audit.csv),
  generated by
  [audit_source_branch_diffs.py](out/combined/audit_source_branch_diffs.py), plus
  [Fall-page-to-current-slide report](out/combined/fall-current-text-overlap.csv),
  [current-slide-to-Fall-page report](out/combined/current-fall-text-overlap.csv),
  and [per-topic overlap summary](out/combined/fall-topic-overlap-summary.csv)
- [Final batch workspace](out/combined/final-batches), including the
  [Batch 1 diagnostic findings](out/combined/final-batches/batch-01-diagnostic.md),
  [Batch 2 diagnostic findings](out/combined/final-batches/batch-02-diagnostic.md),
  [Batch 2 input manifest](out/combined/final-batches/batch-02-inputs.json),
  [Test Anatomy page map](out/combined/final-batches/batch-02-test-anatomy-page-map.csv),
  [Test Anatomy build sequence](out/combined/final-batches/batch-02-test-anatomy-build-sequences.csv),
  [Test Anatomy build-object crosswalk](out/combined/final-batches/batch-02-test-anatomy-build-object-crosswalk.csv),
  [Input Space page map](out/combined/final-batches/batch-02-input-space-page-map.csv),
  [Input Space build sequence](out/combined/final-batches/batch-02-input-space-build-sequences.csv),
  [Input Space build-object crosswalk](out/combined/final-batches/batch-02-input-space-build-object-crosswalk.csv),
  [Batch 2 source-node audit](out/combined/final-batches/batch-02-source-node-audit.csv),
  [Batch 2 Keynote build-object audit script](out/combined/audit_keynote_build_objects.py),
  [Batch 2 page 2 native-bullet repair script](out/combined/repair_batch02_inputspace_page2_bullets.py),
  [Batch 2 page 8 repair script](out/combined/repair_batch02_inputspace_page8_portrait.py),
  [Round 39 expanded source/build map](out/combined/final-batches/batch-01-round39-expanded-map.csv),
  [WIP-to-candidate correspondence map (Round 41 contents)](out/combined/final-batches/batch-01-wip-round39-correspondence.csv),
  [WIP expansion-gap map (Round 41 contents)](out/combined/final-batches/batch-01-round39-wip-expansion-gaps.csv),
  [native speaker-note audit](out/combined/final-batches/batch-01-round45-native-note-audit.csv),
  [native source/build alignment overrides](out/combined/final-batches/batch-01-wip-visual-alignment-overrides.json),
  [full native WIP correspondence reconciler](out/combined/reconcile_batch01_wip_candidate.py),
  [dry-run native state-operation planner](out/combined/prepare_batch01_wip_state_plan.py),
  [speaker-note 9 pt and blank-note helper](out/combined/speaker_notes.py),
  [historical Round 37 source/build map](out/combined/final-batches/batch-01-round37-expanded-map.csv),
  Introduction [provisional page map](out/combined/final-batches/batch-01-introduction-provisional-page-map.csv),
  [candidate audit](out/combined/final-batches/batch-01-introduction-candidate-audit.csv),
  and [build-marker audit](out/combined/final-batches/batch-01-introduction-build-marker-audit.csv),
  Fault/Error [provisional page map](out/combined/final-batches/batch-01-fault-error-provisional-page-map.csv),
  [candidate audit](out/combined/final-batches/batch-01-fault-error-candidate-audit.csv),
  and [build-marker audit](out/combined/final-batches/batch-01-fault-error-build-marker-audit.csv),
  durable sequence/build maps, plus the
  [alignment audit script](out/combined/audit_batch_source_alignment.py) and
  [unmatched-slide contact-sheet script](out/combined/render_unmatched_contact_sheets.py),
  [mapped source/output review-sheet script](out/combined/render_batch_review_contact_sheets.py),
  [Keynote build-marker audit](out/combined/audit_keynote_build_markers.py), and
  [batch-candidate builder](out/combined/build_batch_candidate.py) with its
  [Batch 1 input manifest](out/combined/final-batches/batch-01-inputs.json), plus
  [Batch 1 Introduction text repair](out/combined/repair_batch01_introduction.py),
  [Batch 1 Fault/Error repairs](out/combined/repair_batch01_fault_error.py),
  [Round 53 vector-layer build repair](out/combined/repair_batch01_fault_error_page65_states.py),
  [Round 55 page-73 vector-layer build repair](out/combined/repair_batch01_fault_error_page73_states.py),
  [Round 56b full-page review record](out/combined/final-batches/batch-01-round56b-full-page-review.csv), and
  [Round 30 source-picture repair assets](out/combined/build_batch01_round30_repair_assets.py),
  [page 18 image/build reconstruction](out/combined/prepare_intro_page18_build.py),
  [current WIP order planner](out/combined/plan_batch01_wip_reorder.py), and
  [Round 49 source/output comparison renderer](out/combined/render_batch_review_contact_sheets.py)
- [Legacy editable batch baselines](out/combined) and their
  [batch manifest](out/combined/editable-parts-manifest.json). The manifest keeps
  the nine-part comparison mapping; generated PPTX/PDF inputs are rebuildable
  artifacts and belong under ignored `.build/` when present. They are not the
  final 16 Google Drive batches.
- [Pilot artifacts folder](out/combined/google-slides-pilot), including the
  [pilot folder guide](out/combined/google-slides-pilot/README.md),
  [Round 2 rebuild](out/combined/google-slides-pilot/rebuild_round2.py),
  [Round 4 rebuild/helpers](out/combined/google-slides-pilot/rebuild_round4.py),
  [pilot rebuild script](out/combined/google-slides-pilot/rebuild_conversion_pilots.py),
  [Part 2 panel repair script](out/combined/google-slides-pilot/repair_part02_contrast_panels.py),
  [Part 2 media/z-order repair script](out/combined/google-slides-pilot/repair_part02_media_and_zorder.py),
  [Round 12 editable-supplement builder](out/combined/google-slides-pilot/rebuild_tcm_supplement_round12.py),
  [Round 13 Fall Lab 1 builder](out/combined/google-slides-pilot/build_fall_lab1_pilot_round13.py)
  and [Round 13 slide/build map](out/combined/google-slides-pilot/cs408-fall-project-1-pilot-round13-map.csv),
  [Round 14 older-topic map](out/combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-map.csv)
  and [Round 14 review folder](out/combined/google-slides-pilot/cs408-concurrency-lab-intro-round14-review),
  [Round 14 rev2 builder](out/combined/google-slides-pilot/build_concurrency_lab_round14_rev2.py),
  and [Round 14 rev3 builder](out/combined/google-slides-pilot/build_concurrency_lab_round14_rev3.py),
  [Round 15-to-16 repair script](out/combined/google-slides-pilot/repair_round15_keynote_layout.py)
  and the [Round 16 page map](out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-map.csv),
  and [Round 16 review folder](out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review),
  [Fall text-overlap audit script](out/combined/audit_fall_text_overlap.py),
  [source-deck topic audit script](out/combined/audit_source_deck_topics.py), and
  [older-topic selection audit](out/combined/older-topic-selection-audit.csv), plus
  [local conversion audit script](out/combined/google-slides-pilot/audit_conversion_pilot.py)
- [Legacy combined-slide manifest and mapping](out/combined/editable-parts-manifest.json)
  and [image-based part manifest](out/combined/import-parts.json). The generated
  combined PPTX/PDF files are not in this checkout; keep rebuildable binaries
  in ignored `.build/` rather than `out/combined/`.
- [Google Drive Pilots folder](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj)
  contains the historical pilot and disposable decks. The shared Drive
  folder root is reserved for final batch decks.
- [Temporary local render and audit work](out/.build). Keep rebuildable PPTX,
  PDF, render, and transfer files here, ignored by Git. Keep durable scripts,
  maps, manifests, and compact reports in `combined/`; keep only small live
  temporary, intermediate, and review decks in Drive `Pilots` and the 16
  full-batch WIP/accepted native decks in the
  shared Drive root.
Round 51–56b Google exports and review images were temporary ignored scratch
  and are not expected to remain after cleanup. Their durable review evidence
  is in the [Round 56b page-review CSV](out/combined/final-batches/batch-01-round56b-full-page-review.csv).

## Live STATUS and Batch 1 acceptance evidence

The current project checkpoint is at the top of this README and in the [live plan](out/PLAN.md);
the following section retains the completed Batch 1 acceptance evidence.

**Required live status document:** keep the single editable Google Doc titled
`STATUS` directly in the CS 408 project Drive root, above `Pilots`. Refresh
it about hourly during sustained work and after major milestones. Keep a concise checkpoint in this order: approvals needed; current code-usage percentages from [`codex_usage.py`](codex_usage.py) (or say unavailable); current work and next steps; links to the [manual-conversion requirements](out/MANUALLYCONVERT.md), [PLAN](out/PLAN.md), [conversion evidence](out/combined/SLIDE_CONVERSION.md), and [Drive access rules](out/combined/GOOGLE_DRIVE_ACCESS.md). The user later directed that STATUS was too long, so do not duplicate entire local documents. Use the
connected Drive tools only within the documented project folder. Write the
STATUS `Updated:` timestamp in current Indianapolis local time
(`America/Indiana/Indianapolis`) and label the timezone explicitly. The existing
[STATUS Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit)
(ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`) is a native Google Doc in
the project root. Before requesting any permission, first try to update STATUS
with the exact blocked action and scope; if the write is itself blocked, use
the platform approval flow.

**Batch 1 acceptance — 2026-11-29, Round 58:** the same native deck remains in
the project root with 272 slides at revision `LKa7qE7SnaYQHQ`. Drive metadata
verified its accepted title and project-root parent. The latest Google PDF is
272 pages, 8,082,562 bytes, SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`.

Rounds 54–56 repaired the final focused follow-up: outputs 224–225 body
alignment, outputs 240–246 vector-layer builds from exact Fall Fault/Error PDF
page 73, output 165's thought-cloud image region from PDF page 36, and title fit
across outputs 166–192. The diagram repairs keep titles and surrounding
objects editable; only the diagram/image region is raster-backed where needed.
Round 56b visually inspected all 272 mapped pages in 34 contact sheets against
the exact Fall Introduction/Fault/Error PDFs and decoded build order. No new
visual defect was identified in that sweep. The updated [page-level review
record](out/combined/final-batches/batch-01-round56b-full-page-review.csv) and the
`round56b_visual_review` column in the [272-row source/build map](out/combined/final-batches/batch-01-round39-expanded-map.csv) record all outcomes.
Intermediate builds are compared in cumulative decoded order when the source
PDF contains only the final state.

Output 29, native slide object `p26`, is the user-owned course schedule. The
user confirmed it is fine; it remains unchanged and no exception is open. All
52 build-bearing slides are classified: 37 expand into 198 cumulative states
and 15 remain static. Round 46's native metadata
audit records 689 speaker-note runs at 9 pt across all 272 slides, including
411 blank-note anchors; do not inspect notes visually.

The user confirmed that native Slides `insertComment` with the target page
object ID created visible “my test comment 3” on slide 1. Drive file-level
comments did not appear as slide comments; this annotation method is not a
slide repair. See the [Round 48 comment workflow](out/combined/SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).

At the Batch 1 acceptance checkpoint on 2026-11-29 19:14 UTC, Google Drive
“Allow all tools” and the session-wide project `libreoffice --headless`
authorization were active, no approval was pending, and the usage helper
returned `5h 88% left · weekly 61% left`. That usage reading is historical;
the live STATUS Doc is the source for current permissions and usage. The earlier
sandbox attempt exited while the Codex CLI loaded its status screen; STATUS
was updated before the successful escalation.

For details, see the [Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md),
[Round 54–56 runbook](out/combined/SLIDE_CONVERSION.md#round-54--faulterror-page-69-body-alignment),
[current plan](out/PLAN.md), and [Drive access guide](out/combined/GOOGLE_DRIVE_ACCESS.md).
All 16 batches remain the required course sequence. Keep working through all
16; no approval delay or failed intermediate operation ends the project.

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
recorded in the [crosswalk](out/combined/source-version-crosswalk.csv). The
active branch already contains the Fall PDFs and 57 Keynote decks in
`slides/`; see the [PDF audit](out/combined/fall-source-metadata.csv) and
[Keynote inventory](out/combined/fall-keynote-inventory.csv).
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
[crosswalk](out/combined/source-version-crosswalk.csv) and [current plan](out/PLAN.md)
for evidence and remaining checks. The Fall Static Analysis Keynote itself
still contains April 24 Project 2/HW5 announcements in three agenda-slide
variants; replace them with the current syllabus dates (HW6: Dec 4 at 6 PM;
Project 2: Dec 6). See the
[conversion runbook](out/combined/SLIDE_CONVERSION.md#static-analysis-and-coding-standards-source-review).
The older three-deck syntax-based-testing unit (combined slides 1222–1318) is
excluded: Fall Fuzzing and Mutation Testing cover its main grammar-based
input-generation, invalid-input mutation, and program-mutant lessons. Its
TSC/PDC/DC grammar-coverage criteria are isolated additions within those
Fall-covered topics, so they do not justify bringing the older 97 slides
forward. This content comparison is recorded in the
[older-topic audit](out/combined/older-topic-selection-audit.csv) and
[source-deck audit](out/combined/source-deck-topic-audit.csv).
The Fall Fault/Error/Failure deck's pages 31–62 include ordered execution-state
builds, followed by updated RIPR/revealability, a possibility table, and a
second exercise. Its older 2025 candidate section is mostly superseded.
Fall is the complete selected source for Test Case Minimization. Round 12
revision 2 reconstructed four older pages as a technical conversion pilot;
those pages are not selected for final content because they are an isolated
supplement inside a Fall-covered topic. The 49-page Fall lecture still needs
its own editable conversion. See the
[crosswalk](out/combined/source-version-crosswalk.csv) and
[detailed review](out/combined/SLIDE_CONVERSION.md#test-case-minimization-source-review).
The first symbolic-execution visual audit also corrected a misleading old
candidate range that mixed logic/CACC, symbolic execution, concolic execution,
and a MultiNyx hypervisor case study; those parts are now mapped to their
respective Fall topics while older-content decisions remain open. See the
[revised crosswalk](out/combined/source-version-crosswalk.csv) and
[review notes](out/combined/SLIDE_CONVERSION.md#symbolic-execution-and-concolic-source-review).
The older ISP map was also corrected: source slides 1831–1840 are Mars code
and static-analysis material, not ISP; the topic starts at 1841. Fall is the
selected complete ISP topic; older Multiple Base Choice and Iterator exercise
slides are not added as isolated supplements. See the
[ISP review](out/combined/SLIDE_CONVERSION.md#input-space-partitioning-source-review).


R101 also repairs Test Anatomy source slide 10, outputs 31–36: the unmapped prompt is removed, the image is faded to 15%, and the picture is placed behind editable text. The seven-slide Google pilot contact sheet was reviewed and matches exact Fall PDF page 9. Its PDF is 194,869 bytes, SHA256 `f993803d78422a0ecaa0b54d0a2fe07bfaa0acc05911674a9c9d1c5952a1d5bf`; the full batch remains under review.


R102 repairs Test Anatomy source slide 11 outputs 37–41 using the same source-matched pale image treatment and text stacking. The six-slide pilot contact sheet is visually checked against Fall PDF page 10; its PDF SHA256 is `f9611b7598d14f286fd66f36ef9ee22213985beed070ed37b3293c90a1413392`. Full candidate review remains open.

## Persistent project continuity rule

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.


## Final batch workspace and acceptance records

### Historical Round 263 — Test Anatomy source slide 33, output 93 (focused review passed)

Output 93 is one static state for source order 33 / available Fall PDF page 32. The native repair removes the full-slide narrative bitmap, reconstructs the title and four bullet paragraphs as editable text, corrects the Source Sans Pro color-run subtitle geometry, and retains the separate diagram picture. Readback at revision `p1wMUqHgVFVygQ` confirms native `p34` at WIP page 93 and 9 pt speaker notes. The 297-page Google PDF is 8,012,120 bytes, SHA256 `8109dc047ff69db393bc5ee4be47e17a7797292e5a7d951c4b3ad5271f6b9fc5`; focused page 93 was compared at 150 dpi with the available Fall PDF page 32. Text geometry, wrapping, and diagram visibility pass. The helper raster subprocess stopped after page 52; direct focused rendering succeeded. The Fall PDF predates the latest Keynote, so its revision gap remains part of the deckwide source/build review. See the [Round 263 review](out/combined/final-batches/batch-02-round263-test-anatomy-slide33-review.csv) and [native repair generator](out/combined/repair_batch02_test_anatomy_slide33_native.py).

### Historical Round 262 — Test Anatomy source slide 31, output 91 source-wording correction

The exact Fall source shows “of faults are were integration-related³,” with “are” struck through and “were” retained. Round 261 had dropped “were” and its strike-through; Round 262 repaired native `p32_i549` in place using the tracked [repair generator](out/combined/repair_batch02_test_anatomy_slide31_native.py), preserving editable text and styling only `are` with strikethrough. Native readback at revision `UQseosHev_Xl9w` confirms the exact wording/format and 9 pt notes. The fresh Google export is 297 pages, 8,069,295 bytes, SHA256 `b583ee885042a3f1f854914cac3d3e595b00af02e09876c034741c3acdcd38c9`; the saved PDF was inspected at 150 dpi on page 91 against Fall PDF page 30. The helper’s whole-deck raster stage failed after producing a valid PDF; a focused Poppler render verified page 91. See the [Round 262 correction review](out/combined/final-batches/batch-02-round262-test-anatomy-slide31-correction-review.csv). This correction supersedes Round 261’s preliminary PASS; no slide-specific exception remains. Continue at output 92 / source order 32 / exact Fall PDF page 31.


### Archived batch workspace index (merged here on 2026-12-02; nested index deleted)

> The former `out/combined/final-batches/README.md` was merged into this root README and deleted at the user's request. This section preserves the batch workspace guidance and historical evidence links. Its dated checkpoint snapshots are historical; the live project checkpoint above and `out/PLAN.md` govern current status. Relative links in this archived section point to repository-root paths.

This folder holds the durable, compact maps and acceptance records for the
16 final course batches. If a Drive/Slides call returns 404, double-check and
correct the exact ID from fresh project-root metadata or its canonical link,
retry a read, and continue independent work while resolving it. The complete batch and topic boundaries are in
[`../BATCH_BOUNDARIES.md`](out/combined/BATCH_BOUNDARIES.md). Full-size working PPTX,
rendered PDFs, and disposable images stay in ignored `out/.build/` while a
batch is under construction. The Drive root holds exactly the 16 deliverable
native batch decks, one per batch, titled WIP or accepted. Put all temporary
or intermediate presentations in `Pilots`, including full-batch drafts and
partial batches intended for later merging. Rename each deliverable in place
only after acceptance. Verify the Drive parent when creating or moving a deck.

- [Round 257 outputs 78–80 review map](out/combined/final-batches/batch-02-round257-test-anatomy-slide27-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide27_native.py)
- [Round 258 output 81 review map](out/combined/final-batches/batch-02-round258-test-anatomy-slide28-review.csv)
- [Round 260 outputs 83–90 review map](out/combined/final-batches/batch-02-round260-test-anatomy-slide30-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide30_native.py)
- [Round 261 output 91 review map](out/combined/final-batches/batch-02-round261-test-anatomy-slide31-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide31_native.py)
- [Round 259 output 82 review map](out/combined/final-batches/batch-02-round259-test-anatomy-slide29-review.csv)
- [Round 256 output 77 review map](out/combined/final-batches/batch-02-round256-test-anatomy-slide26-review.csv) · [editable native repair generator](out/combined/repair_batch02_test_anatomy_static_slide26_visual.py)
- [Round 255 outputs 69–76 review map](out/combined/final-batches/batch-02-round255-test-anatomy-slide25-review.csv) · [native repair generator](out/combined/repair_batch02_test_anatomy_slide25_native.py)
- [Round 254 output 68 review map](out/combined/final-batches/batch-02-round254-test-anatomy-slide24-review.csv) · [title fit](out/combined/repair_batch02_test_anatomy_slide24_titles.py) · [editable green bullets](out/combined/repair_batch02_test_anatomy_slide24_bullet_colors.py) · [bullet alignment](out/combined/repair_batch02_test_anatomy_slide24_bullet_alignment.py)

## Historical Batch 2 checkpoint — 2026-12-02 22:04 EST Indianapolis time; Round 261 (superseded by the current checkpoint above)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 261 repaired and reviewed output 91 / Test Anatomy Keynote source order 31 / exact Fall PDF page 30 in the existing 297-slide root WIP. Native revision `b69oZQrIFR7FcA` confirms `p32` at position 91 and 9 pt speaker-note runs. The editable source image, 0.80-alpha wash, title, body, callout, percentage, and citation remain native; Google’s imported citation number was corrected from `1.` to the source’s editable `3.`. The fresh Google PDF is 297 pages, 8,069,197 bytes, SHA256 `e410544fdd69dc7cc06077de8aa40ab8e05cf0acf2e210644a19a8d7beeeefca`; page 91 was rendered at 150 dpi and reviewed against the exact Fall PDF. The 356-row source/build map has 297 contiguous live positions and 59 output rows awaiting integration. The canonical WIP remains `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` in the project root. No Drive or LibreOffice permission is pending; no recent Drive call returned 404. If a 404 recurs, verify the exact ID against fresh project-root metadata or the canonical link, correct any copied-ID error, then retry a read. The usage helper timed out while loading Codex `/status`; current percentages are unavailable and 97%/100% is historical. Continue at output 92 / Test Anatomy source order 32 / exact Fall PDF page 31. Full-batch review, output 298 source-revision reconciliation, the deckwide 9 pt notes audit, exception log, and Batch 2 acceptance remain open.

All round-specific entries and queue notes below preserve their recorded historical state. Use this current checkpoint and `out/PLAN.md` for the active next action.

### Historical Round 262 — Test Anatomy source slide 32, output 92

Round 262 repaired and reviewed output 92 / Test Anatomy source slide 32 / exact Fall PDF page 31. The source audit records zero decoded build events/chunks and no transition, so this is one static state. Native `p33` retains the editable title, body, callout text/card, percentage, and citation, plus separate editable anatomy and comic pictures and a 0.80-alpha wash. Google import had lost the wash, substituted Arial, wrapped the callout, split the percentage, and generated citation marker `1.`; the native repair restores the wash and Source Sans Pro styles, source-matched callout with editable struck-through “are” and retained “were,” fit for `25%`, and explicit editable citation number `3.`. Native readback at revision `1Y7-W5FRl6TzHw` confirms the exact callout run formatting and 9 pt notes. The latest 297-page Google PDF is 8,066,648 bytes, SHA256 `ed84b074e1a18ab68a394e1f4ed3e179b7eac9aa963dad260ec9e9cad4d20d16`; page 92 was rendered at 150 dpi and compared with exact Fall PDF page 31. The helper’s bulk raster step failed after saving the PDF; the focused page render verified it. See the [Round 262 output 92 review](out/combined/final-batches/batch-02-round262-test-anatomy-slide32-review.csv) and [tracked native repair generator](out/combined/repair_batch02_test_anatomy_slide32_native.py). Continue at output 93 / source order 33 / exact Fall PDF page 32.

### Historical Round 261 — Test Anatomy source slide 31, output 91

Output 91 is one static state for Test Anatomy source order 31 / exact Fall PDF page 30; the Keynote records zero build events/chunks and a 2-second Magic Move transition, which is removed from the static Google output. The [tracked native repair generator](out/combined/repair_batch02_test_anatomy_slide31_native.py) repairs editable image layering, the faded anatomy background, title/body/callout placement, citation layout, and the imported citation number. Google’s automatic list marker rendered `1.` although the exact source says `3.`; the native repair removes the generated bullet and adds an editable `3.` text object. Native readback at revision `b69oZQrIFR7FcA` confirms 297 ordered slides, native `p32` at WIP page 91, and all note runs at 9 pt. The fresh 297-page Google PDF is 8,069,197 bytes, SHA256 `e410544fdd69dc7cc06077de8aa40ab8e05cf0acf2e210644a19a8d7beeeefca`; page 91 was rendered at 150 dpi and inspected against exact Fall PDF page 30 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The [one-row review map](out/combined/final-batches/batch-02-round261-test-anatomy-slide31-review.csv) and [356-row live map](out/combined/final-batches/batch-02-expanded-slide-map.csv) record source/native alignment and evidence. This preliminary pass was superseded after a closer source check found the struck “are” and retained “were”; Round 262 repaired and verified that wording. See the Round 262 correction review above. Continue at output 92 / source order 32 / exact Fall PDF page 31; Batch 2 remains unaccepted.

Round 253 evidence: [static-slide review map](out/combined/final-batches/batch-02-round253-test-anatomy-slide23-review.csv), [native headline repair generator](out/combined/repair_batch02_test_anatomy_static_slide23_visual.py), and [diagnostic](out/combined/final-batches/batch-02-diagnostic.md).

Round 252 evidence: [seven-state review map](out/combined/final-batches/batch-02-round252-test-anatomy-slide22-review.csv), [native build/geometry repair generator](out/combined/repair_batch02_test_anatomy_slide22_native.py), and [diagnostic](out/combined/final-batches/batch-02-diagnostic.md).

Round 251 evidence: [static slide review map](out/combined/final-batches/batch-02-round251-test-anatomy-slide21-review.csv) and [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide21_visual.py).
Round 250 evidence: [static slide review map](out/combined/final-batches/batch-02-round250-test-anatomy-slide20-review.csv) and [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide20_visual.py).
Round 249 evidence: [static slide review map](out/combined/final-batches/batch-02-round249-test-anatomy-slide19-review.csv) and [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide19_visual.py).
Round 248 evidence: [five-state source/build review](out/combined/final-batches/batch-02-round248-test-anatomy-slide18-review.csv) and [generator](out/combined/repair_batch02_test_anatomy_slide18_native.py). Round 247 evidence: [five-state source/build review](out/combined/final-batches/batch-02-round247-test-anatomy-slide17-review.csv), [live-order reconciliation](out/combined/final-batches/batch-02-round247-live-order-reconciliation.csv), and [native generator](out/combined/repair_batch02_test_anatomy_slide17_native.py). Round 246 evidence: [output 46 visual/source review](out/combined/final-batches/batch-02-round246-test-anatomy-slide16-review.csv) and [native repair generator](out/combined/repair_batch02_test_anatomy_static_slide16_visual.py). Round 245 evidence: [four-slide visual/source review](out/combined/final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv) and [visual repair generator](out/combined/repair_batch02_test_anatomy_static_slides12_15_visual.py). Round 244 evidence: [five-output source/build review](out/combined/final-batches/batch-02-round244-test-anatomy-slide11-review.csv) and [native paragraph-build generator](out/combined/repair_batch02_test_anatomy_slide11_native.py). Round 243 evidence: [six-output source/build review](out/combined/final-batches/batch-02-round243-test-anatomy-slide10-review.csv) and [native paragraph-build generator](out/combined/repair_batch02_test_anatomy_slide10_native.py). Round 242 evidence: [seven-output source/build review](out/combined/final-batches/batch-02-round242-test-anatomy-slide7-review.csv) and [native paragraph-build generator](out/combined/repair_batch02_test_anatomy_slide7_native.py). Round 241 evidence: [two-output source/build review](out/combined/final-batches/batch-02-round241-test-anatomy-slide5-review.csv), [source slide 5 editable diagram repair generator](out/combined/repair_batch02_test_anatomy_slide5_diagram.py), and [first-build insertion generator](out/combined/repair_batch02_test_anatomy_slide5_first_state.py).

Disposable render PNGs and contact sheets must still be retained during
ordinary work, even after findings and hashes are recorded in durable
maps/runbooks. Keep any source or repair PNG that an active rebuild script
consumes. Files may be deleted only during a separate cleanup explicitly
requested by the user, after sharing an exact-path manifest and receiving
approval for those exact paths.
The 2026-12-01 cleanup removed 1,022 Round 153–157 PNGs (319,941,780 bytes) and 677 disposable Round 161–163 low-resolution/intermediate PNGs (56,812,042 bytes); these are historical cleanup counts. The former 234-slide Round 191 checkpoint is superseded by the active Batch 2 checkpoint above. Its focused evidence remains in the [Round 191 review map](out/combined/final-batches/batch-02-round191-slide25-review.csv).
Rebuildable PDFs and focused renders remain under ignored `out/.build/` and may
be absent from a fresh checkout. The Round 167 source-derived AppleSymbols
image is rebuildable from the tracked asset builder. After durable review
evidence is recorded, retain disposable renders during ordinary work; retain
source or repair assets while an active script needs them. The cleanup paths
and render-recovery lesson are in the
[conversion runbook](out/combined/SLIDE_CONVERSION.md#2026-12-01-png-review-render-cleanup).

**Historical Batch 2 checkpoint — Round 248 (superseded by the Round 257 checkpoint above):** the root WIP has 275 slides at revision `0J1DPENMxTP74w`; the 356-output map has 275 unique, contiguous live positions and 81 outputs without live positions. Outputs 31–56 are integrated and focused-reviewed against exact Fall pages 9–17. Round 247 reconciled output 9 / native p4 at page 9. Continue at output 57. Output 298 exact-source comparison, full-deck review, notes audit, exceptions, and acceptance remain open. See the [diagnostic](out/combined/final-batches/batch-02-diagnostic.md), [Round 248 build review](out/combined/final-batches/batch-02-round248-test-anatomy-slide18-review.csv), [Round 248 native generator](out/combined/repair_batch02_test_anatomy_slide18_native.py), [Round 247 build review](out/combined/final-batches/batch-02-round247-test-anatomy-slide17-review.csv), [Round 247 order reconciliation](out/combined/final-batches/batch-02-round247-live-order-reconciliation.csv), [Round 247 native generator](out/combined/repair_batch02_test_anatomy_slide17_native.py), and [356-output map](out/combined/final-batches/batch-02-expanded-slide-map.csv).

## Required batch artifacts

Before a batch is accepted, its record must link to:

1. An ordered source/build map covering every source slide, every meaningful
   animation state, every generated static slide, and every required divider.
2. A final PPTX candidate and its local package/order diagnostics.
3. The final native Google Slides URL and structural readback.
4. The Google-exported PDF and a page-by-page visual review against the best
   available exact-revision source.
5. A concise repair log, open exceptions, and acceptance date.

Every original source deck in a final batch starts with one full-slide, solid
pale-yellow (`#FFF2CC`) editable divider. Center the exact source filename in
24 pt bold Arial and the following topic in 28 pt regular Arial. Include
explicit rectangle geometry for the generated text boxes so Google Slides
retains them. The divider gets its own generated row in the map.
Do not split source decks, topics, or meaningful build sequences at batch
boundaries.

**Superseded Round 230 checkpoint — 2026-12-02 07:05 Indianapolis time (America/Indiana/Indianapolis):** R222–R230 passed focused review for outputs 313–356. R229 repaired the malformed imported diagram in outputs 348–350 using a source-exact lower-region image while preserving editable recap text. Output 298 remains a source-revision discrepancy with an open exact-revision PDF request. The project-root WIP has 238 slides at revision `U7VtyfQIdGrbyw`; its fresh Google PDF is 7,866,836 bytes, SHA256 `ff628d7888eec767cc8c3a0fcdd55af25abfb45bb1a487f1866d29b88d51cdaa`. All 356 output/source-state rows are accounted for. Continue the full 238-page review from WIP page 1, then reconcile maps, notes and local package before acceptance. See [R230](out/combined/final-batches/batch-02-round230-slide57-review.csv), [R229](out/combined/final-batches/batch-02-round229-slide56-review.csv), [R228](out/combined/final-batches/batch-02-round228-slide55-review.csv), the [diagnostic](out/combined/final-batches/batch-02-diagnostic.md), and the [plan](out/PLAN.md). Batch 2 remains unaccepted.

Batch 2's current 356-row output map is tracked as
[`batch-02-expanded-slide-map.csv`](out/combined/final-batches/batch-02-expanded-slide-map.csv). It records
source deck/page, generated build state, and the latest review-map link for
each reviewed output. A pilot review does not mark the full-WIP check complete.

## Batch 1 acceptance evidence — historical

**Batch 1 acceptance snapshot — 2026-11-29, Round 58:** Batch 1 is accepted. The same
native deck remains in the project root at 272 slides and revision
`LKa7qE7SnaYQHQ`, titled `CS408 Batch 1 - accepted - 272 slides (Round 57)`.
Its latest Google PDF has 272 pages, is 8,082,562 bytes, and has SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. The
user confirmed that schedule object `p26` at output 29 is fine; it remains
unchanged and no exception is open.
The current divider map rows are outputs 1 and 85. Output 63 is an
Introduction build state; page 63 was the divider position only in the
pre-expansion WIP.

Rounds 54 and 55 reviewed/repaired Fault/Error outputs 224–225 and 240–246.
Round 55 uses exact Fall PDF page 73 vector-layer filtering for the seven
cumulative states, preserving overlapping static vector lines; only the diagram
region is image-backed and titles remain editable. Round 56 repaired the image
region on output 165 from Fall PDF page 36 and adjusted the Modeling
Computations title run on outputs 166–192 to fit on one line. Round 56b
visually inspected all 272 mapped pages across 34 contact sheets. No new
visual defect was identified. Intermediate build states were checked in
decoded Keynote order where the source PDF shows only the completed state.

Page-level outcomes are in the [Round 56b full-page review
CSV](out/combined/final-batches/batch-01-round56b-full-page-review.csv); the same statuses are linked in
the `round56b_visual_review` column of the [272-row source/build
map](out/combined/final-batches/batch-01-round39-expanded-map.csv). The user confirmed the only remaining
page disposition, and the [acceptance record](out/combined/final-batches/batch-01-acceptance.md) records
the passed gate. Batch 2 was the next active batch at the time of this
2026-11-29 snapshot. Current sequencing is recorded at the top of this README.
Continue through all 16 batches and resume independent work when a dependency
is delayed.

### Historical Round 190 checkpoint — 2026-12-02 02:24 Indianapolis (America/Indiana/Indianapolis)

### Historical checkpoint — 2026-12-02 13:36 Indianapolis time (EST), Round 241 integrated outputs 19–20 (superseded by Round 242)

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 250 repaired and reviewed output 58 / native `p21` for Test Anatomy source order 20 / exact Fall PDF page 19. The source inventory records zero build events, zero build chunks, and zero transitions, so this remains one complete static slide. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 275 ordered slides at revision `JRMrRdPlC8nzSw`. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against the exact Fall PDF. The title and body use Source Sans Pro with bold topic labels, code remains editable in Source Code Pro 21 pt, and the anatomy image, rule, wash, and measured code frame remain editable/native. All speaker-note runs read at 9 pt. The live map has 275 unique contiguous positions; 81 of 356 outputs remain unmapped. No Drive or LibreOffice approval is pending. The usage helper was retried at 16:12 Indianapolis time and exited 1 with `TimeoutError` while opening Codex `/status`; current percentages are unavailable and 97%/100% is historical. Fresh project-root metadata confirmed the canonical WIP ID and parent; native reads, revision-guarded writes, and Google PDF exports succeeded, and no call returned 404. Continue at output 59 / source order 21 / Fall PDF page 20. Full-batch review, output 298 source comparison, notes audit, exceptions, and acceptance remain open.

Round 239 applied the [editable diagram-path repair generator](out/combined/repair_batch02_test_anatomy_slide4_diagram.py) to outputs 10–18. The [Round 239 repair map](out/combined/final-batches/batch-02-round239-test-anatomy-path-repair.csv) records native IDs, build states, object counts, revision, and Google PDF evidence.

The prepared [Round 235 output 19 state generator](out/combined/repair_batch02_test_anatomy_slide5_first_state.py) duplicates the retained final `p6` slide and removes only future group 388; run it after inserting output 8, then read back position and objects.

The [Round 192 review map](out/combined/final-batches/batch-02-round192-slide26-review.csv) and [native repair generator](out/combined/repair_batch02_inputspace_slide26_native.py) preserve the current evidence. See the [Round 191 review map](out/combined/final-batches/batch-02-round191-slide25-review.csv) and [356-row source/build map](out/combined/final-batches/batch-02-expanded-slide-map.csv).

The earlier Round 191 and Round 190 checkpoints below are historical.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 250 repaired and reviewed output 58 / native `p21` for Test Anatomy source order 20 / exact Fall PDF page 19. The source inventory records zero build events, zero build chunks, and zero transitions, so this remains one complete static slide. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 275 ordered slides at revision `JRMrRdPlC8nzSw`. The fresh Google PDF has 275 pages, 8,078,643 bytes, SHA256 `693727f26f10f4d1a863b173e97a01269374639543d3cf5d2af930441f4dc1ad`; page 58 was inspected against the exact Fall PDF. The title and body use Source Sans Pro with bold topic labels, code remains editable in Source Code Pro 21 pt, and the anatomy image, rule, wash, and measured code frame remain editable/native. All speaker-note runs read at 9 pt. The live map has 275 unique contiguous positions; 81 of 356 outputs remain unmapped. No Drive or LibreOffice approval is pending. The usage helper was retried at 16:12 Indianapolis time and exited 1 with `TimeoutError` while opening Codex `/status`; current percentages are unavailable and 97%/100% is historical. Fresh project-root metadata confirmed the canonical WIP ID and parent; native reads, revision-guarded writes, and Google PDF exports succeeded, and no call returned 404. Continue at output 59 / source order 21 / Fall PDF page 20. Full-batch review, output 298 source comparison, notes audit, exceptions, and acceptance remain open.

## Round 129 — Input Space slide 24

The two-slide pilot is
[`CS408 Batch 2 R129 - Input Space slide 24 outputs 251-252 - Pilot`](https://docs.google.com/presentation/d/1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA/edit),
ID `1V8e-T6_2uu_ivUPj3af7Je7mQ__TCUq9JVN1AscaLSA`, in `Pilots`, final
revision `43cN0nvRGPnUAA`. Readback confirms the pop and text-appearance states
in order, with 20 and 21 editable page elements and no image elements. Source
Sans Pro restores title/body metrics; the first body paragraph is 36 pt and
paragraphs 2–3 are 34 pt so the final bullet stays above the diagram. The
two-page Google PDF is 70,287 bytes, SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; both
pages were inspected against exact Fall PDF page 24. See the [R129 review map](out/combined/final-batches/batch-02-round129-slide24-review.csv). Pilot evidence only. Integrate both
states into the existing root WIP after rechecking its revision, then verify
them in a fresh full-deck PDF.

## Round 130 — Input Space slide 25, output 253

The one-slide pilot is
[`CS408 Batch 2 R130 - Input Space slide 25 output 253 - Pilot`](https://docs.google.com/presentation/d/1ZbwZW3Nm-Ic5XD-JL-YucRwmKMBQoeGMI4R6OoxkXuc/edit),
ID `1ZbwZW3Nm-Ic5XD-JL-YucRwmKMBQoeGMI4R6OoxkXuc`, in `Pilots`, final
revision `dAzwimti2_3Z7Q`. Against exact Fall PDF page 25, native Source Sans
Pro plus 34 pt on paragraphs 2–3 keeps the final bullet above the diagram.
Style whole paragraphs at 16.2 pt first, then restore each separate narrative
run; this preserves the bullet glyph size. Restore bold/color ranges after font
updates. Widen the four editable labels to 72 pt about their original centers,
and use subscript on each digit. Rotate the question text box -13 degrees to
match its callout. All 19 page elements remain editable, with no image
fallback. The source outline treatment on “Black Box / SUT” is represented by
dark-gray editable text because Google Slides does not retain text outline
effects. The one-page Google PDF is 38,138 bytes, SHA256
`482f52d03f2fecb6ec8af9af0009bb4fb67924163d7a5d2e4996a0545327374a`; the
page was visually inspected. See the [R130 review map](out/combined/final-batches/batch-02-round130-slide25-review.csv). This is pilot evidence only. Apply the
repairs in the same root WIP after checking its live revision.

## Round 131 — Input Space slide 26, output 254

The one-slide pilot is
[`CS408 Batch 2 R131 - Input Space slide 26 output 254 - Pilot`](https://docs.google.com/presentation/d/1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to/edit),
ID `1rhXmb93FFXdpBviTB9smbeaG835Jzap4s90yptD8_to`, revision
`HfUgJBFxEz2gJw`, in `Pilots`. Against exact Fall PDF page 26, native widening
of the editable body box restores source-like wraps and moves the final bullet
above the diagram. The blue angled callout still covers the same first/second
bullet area as in the source. The word “one” is dark gray and editable because
Google Slides does not retain its white text outline. Readback confirms 17
editable elements and zero images. The one-page PDF is 55,587 bytes, SHA256
`b517b59376e293e8bf8e0c61485a3b50724049e636167887a9c181f4ca910c7`; it was
visually compared with the exact source. The speaker-note part in the local
PPTX is 9 pt. The compact `get_presentation` response used in R131 omitted
notes; a follow-up native note audit can use `get_slide`, which exposes
`slideProperties.notesPage`. See the [R131 review map](out/combined/final-batches/batch-02-round131-slide26-review.csv). Pilot evidence only;
apply both native repairs to output 254 in the same root WIP after reading its
live revision.

## Round 132 — Input Space slide 27, output 255

The one-slide pilot is
[`CS408 Batch 2 R132 - Input Space slide 27 output 255 - Pilot`](https://docs.google.com/presentation/d/1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo/edit),
ID `1PTOwuGp39PYZTa4YesmC2r4GCJ3uaRMVC6tZ3gr2bJo`, revision
`mWrVeq4gyHlILA`, in `Pilots`. Against exact Fall PDF page 27, widening the
editable body box restores source-like wrapping and keeps the last bullet
above the diagram. The angled callout overlap matches the source. Dark-gray
editable text keeps “one” visible because Slides does not retain its outline
effect. Native readback confirms 17 editable page elements and zero images.
The one-page Google PDF is 55,445 bytes, SHA256
`6651b933a5fbb60afcd1e8c37425b900b74c39c6b14ac7dc528d1b831d7e6cd4`; visual
inspection against the exact source is complete. The local PPTX notes part is
9 pt. The compact `get_presentation` response used in R132 omitted notes, so
that pilot did not verify native note runs; a follow-up can use `get_slide`,
which exposes `slideProperties.notesPage`. See the [R132 review map](out/combined/final-batches/batch-02-round132-slide27-review.csv). Pilot evidence only; apply the same
geometry and color repair to output 255 in the root WIP after checking its
live revision.

## Round 133 — Input Space slide 28, outputs 256–259

The repaired four-slide pilot is
[`CS408 Batch 2 R133 - Input Space slide 28 outputs 256-259 - Repaired pilot`](https://docs.google.com/presentation/d/1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM/edit),
ID `1xm-R3FbkQavDjlUsclQARM6nTXcEoDJS2H1EDtklhfM`. Native readback confirms
the three text reveals followed by an editable populated 3×4 table; zero image
fallbacks. The tracked [local table repair](out/combined/repair_batch02_inputspace_slide28_table.py)
fills the final state and validates the 356-slide package. Source Sans Pro is
restored, but native readback found that bold formatting was cleared on four
body ranges and on table headers/row labels. Two write attempts received
project quota 429; the latest read confirms revision `J8RRYzkGi3f7-A` is
unchanged. The consolidated bold repair and final PDF/source review are
pending. See the [R133 review map](out/combined/final-batches/batch-02-round133-slide28-review.csv).

Input Space slide 8 maps to three ordered states at outputs 167–169; portrait
picture 433 precedes text shapes 431 and 432. Slide 22 has ten states at
outputs 240–249, with editable partition lines 806–808. The newly mapped slide
11, 15, 17, and 36 states occupy outputs 180–197, 210–211, 217–224, and
295–297. Slide 32's unavailable movie is represented by its source poster
composite as one static slide. The local table repair restores all 312 cells
in 21 editable tables. These package/map/note checks and the 356-page local
LibreOffice PDF are diagnostic only; the local PDF is not Google acceptance
evidence.

The exact Fall portrait and table-overlap repair for Input Space slide 17 has
passed a small [nine-slide Google pilot](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit).
It contains one divider and all eight ordered states. Its editable table and
text remain native; readback at revision `1pLsxVTH4MD9DQ` confirms Source Sans
Pro, preserved bold/underline runs, 9 pt notes, and a 920 pt body box. The Key
Idea was increased from 27 pt to 36 pt to match the exact Fall source's
three-line wrap. A fresh nine-page Google PDF after that change has 139,266
bytes and SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`; its last
page was visually compared with exact Fall PDF page 17. The full nine-page
pilot contact sheet was reviewed across all eight states; the table builds by
column and the Key Idea text appears only in the final state, as mapped. The
current repair script is
[`repair_batch02_inputspace_page17_portrait.py`](out/combined/repair_batch02_inputspace_page17_portrait.py).

Round 98 removes the unmapped stale prompt from Test Anatomy source slide 4 outputs 9–18. The repair is tracked and verified in an 11-slide Google pilot; the 11-page PDF SHA256 is `320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`.

Round 101 also repairs Test Anatomy source slide 10 outputs 31–36. Its seven-slide Google pilot confirms the 15% pale image is behind the title and editable definition text; full-deck validation remains open.

Round 102 also repairs Test Anatomy source slide 11 outputs 37–41; the six-slide Google pilot confirms the title, faded image, and ordered bullets against Fall PDF page 10.

Round 103 removes 59 copied, unprinted prompt objects from the candidate and fades/reorders the repeated anatomy illustration on 30 placements. The exact 37-page Fall PDF contains no prompt. The 356-slide local package passes validation; the seven-slide [Google pilot](https://docs.google.com/presentation/d/1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw/edit) has revision `g8ZEv-MWfeslXg`, and its seven-page Google PDF has SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. All pages were inspected. Full candidate review and full-WIP integration remain open. The exact-source overlap on Fall page 31 is preserved and recorded in the diagnostic.

Round 104 restores the editable title panel and source Bebas Neue 97 pt title
on output 109 / Input Space source slide 1, and adds a text-free exact-source
photo patch between the panels. Its 356-page local PDF is 35,669,884 bytes,
SHA256 `7a1c0eac0f187898c7910176b2e042bb65f54de67247489daf66072d1e430a2b`.
The one-slide Google pilot is ID
`1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`; readback confirms editable
Bebas Neue title and picture. Its fresh one-page Google PDF is 462,850 bytes,
SHA256 `37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`, and
was inspected against exact Fall page 1. The full candidate remains
unreconciled with the 92-slide root WIP. See the [Round 104 review row](out/combined/final-batches/batch-02-round104-cover-review.csv).

Historical pilot note: Round 105 reviewed all 51 cumulative states of Input
Space source slide 3 at expanded outputs 111–161. The final-state native Google
pilot exposed Source Sans Pro-to-Arial substitution that wrapped three legend
labels. Applying Source Sans Pro 14 pt to the seven editable label shapes fixed
the wraps; the one-page Google PDF is 91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`, and was
visually checked against exact Fall PDF page 3. Round 271 later applied the same
font repair across all 51 integrated states and reviewed their full-WIP PDF
pages 111–161. See the [Round 105 review row](out/combined/final-batches/batch-02-round105-slide03-review.csv)
and the [Round 271 full-WIP review map](out/combined/final-batches/batch-02-round271-inputspace-slide03-review.csv).

Round 106 removes four whitespace-only paragraphs from candidate output 162 /
Input Space source slide 4. The fixed one-slide Google pilot reads back six
meaningful editable paragraphs and no empty bullets; its one-page PDF (38,206
bytes, SHA256
`d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`) matches
exact Fall page 4. Apply the local repair during candidate rebuild and verify
it again in the full WIP. See the [repair
script](out/combined/repair_batch02_inputspace_slide04_empty_bullets.py) and [R106 review
row](out/combined/final-batches/batch-02-round106-slide04-review.csv).

Round 108 reviews the two builds of Input Space source slide 7 at outputs
165–166. The local repair merges the continuation into the existing editable
text box; native Source Sans Pro 36 pt preserves the source wrap after Google
import. Native readback confirms 29 pt Source Code Pro remains on the code.
Both Google PDF pages match exact Fall page 7 (240,106 bytes, SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`). This
pilot repair is not yet integrated into the full WIP. See the [repair
script](out/combined/repair_batch02_inputspace_slide07_build_text.py) and [R108 review
row](out/combined/final-batches/batch-02-round108-slide07-review.csv).

Round 109 reviews the three builds of Input Space source slide 8 at outputs
167–169. The local repair replaces the full poster rectangle with the clipped
Fall portrait in all states and merges the final continuation into one
editable text box. Native Source Sans Pro 36 pt restores the source fit after
Google import; Source Code Pro code remains editable. Native readback confirms
9 pt notes, and the three-page Google PDF matches exact Fall page 8 (459,132
bytes; SHA256
`80edddc3d4fbe313f62ca13e123b268e9f87c1aed8b4778272248be5b8e9c5cd`). This is
pilot evidence only. See the [repair script](out/combined/repair_batch02_inputspace_slide08_builds.py)
and [R109 map](out/combined/final-batches/batch-02-round109-slide08-builds-review.csv).

Round 112 reviews all nine Input Space slide 9 states at outputs 170–178. Its
tracked repair reverses editable custom paths 438/443 so the arrowheads point
from the callouts to “Choose” and “block,” matching exact Fall PDF page 9. The
native Google pilot has nine ordered slides at revision `g43vHpzaBTi7Lg`, with
editable arrows and 9 pt notes throughout. All nine pages were inspected; the
fresh PDF SHA256 is
`3ac2ea2b8b60632d0cfba72de8e95a8fb28bb2f5779e7ef0c4c26e27d2f5b79f`. The
repair is not integrated into the full WIP. See the [R112 repair](out/combined/repair_batch02_inputspace_slide09_build_arrows.py)
and [review map](out/combined/final-batches/batch-02-round112-slide09-review.csv). Continue from output
179 / Input Space slide 10.

Round 113 verifies output 179 / Input Space slide 10 against exact Fall PDF
page 10. Its rotated Key Idea banner intentionally overlaps the original
paragraph and arrows; the objects remain editable. Native Source Sans Pro 32 pt
restores the source's three-line wrap and mixed emphasis; the one-page Google
PDF SHA256 is
`310615aa57ada53ea1ff492a3abc384c381ca137acc83de799de6c2d1ae7a1c2` (61,506
bytes), and
native notes read back at 9 pt. This is pilot-only evidence. See the [R113
repair generator](out/combined/repair_batch02_inputspace_slide10_keyidea.py) and [review
map](out/combined/final-batches/batch-02-round113-slide10-review.csv). Apply it to the full WIP with the
live object ID and verify output 179 in the full Google PDF.


Round 114 verifies all five cumulative states of Input Space slide 12 at outputs
198–202 against exact Fall PDF page 12. The native Google import wraps the
28 pt editable table header and renders the grouped examples too large for their
boxes. A revision-guarded native repair widens table column 0 by 30 pt while
taking 10 pt from each numeric column, sets grouped Test Set text to 22 pt,
widens both OR label boxes, and widens the Test Set 3 value box. The five-page
Google PDF is 124,787 bytes, SHA256
`2b44d13e918d988bfd02bbbf09adf3821ed8ded782d77ec166d51bf2f7748e98`. All five
pages were visually checked in order; the five builds progress through Test Set
1, OR 1, Test Set 2, OR 2, and Test Set 3. The table, diagram, text, and groups
remain editable. Local notes XML retains 9 pt text. This remains pilot evidence;
apply the repair to outputs 198–202 in the full WIP. See the [R114 request
generator](out/combined/repair_batch02_inputspace_slide12_build_groups.py) and
[review map](out/combined/final-batches/batch-02-round114-slide12-review.csv).

Round 115 verifies all six cumulative states of Input Space slide 13 at outputs
203–208 against exact Fall PDF page 13. The states reveal the five table columns
in order, followed by the final ∈b4 callout. The native Google import wrapped
several editable table headers and rendered the example text too large; a
revision-guarded repair widens the first table column by 30 pt while taking
7.5 pt from each remaining column, reduces the editable example text from 30 pt
to 22 pt, and widens the final `null` text box. The six-page Google PDF is
153,561 bytes, SHA256
`c95bca9924876e26a184dec10d09aebbe40540e2b1cc1ae74f2d2461cc295a4a`. All six
pages were visually checked in order against the exact Fall source; the table,
labels, examples, and callout remain editable. Local notes XML retains 9 pt text.
This is pilot evidence only; apply the repair to outputs 203–208 in the full
WIP and inspect the complete 356-slide deck. See the [R115 repair generator](out/combined/repair_batch02_inputspace_slide13_build_table_examples.py) and
[review map](out/combined/final-batches/batch-02-round115-slide13-review.csv).

Round 116 reviews output 209 / Input Space source slide 14 against exact Fall
PDF page 14. The native Google import wraps the editable `Characteristic` table
heading and breaks the example labels across lines. A revision-guarded native
repair widens table column 0 by 30 pt while taking 7.5 pt from each of the four
remaining columns, reduces the six example/value text shapes and six membership
labels from 30 pt to 22 pt, and widens the `null` box. The one-page Google PDF
is 120,896 bytes, SHA256
`4cd6dd5ae3b96fc318d85f0f4302aa43a348095e1ae07227956a8f5dd53e750a`. The
complete page was visually compared with exact Fall PDF page 14. Native
readback confirms 21 editable elements, a 3-row by 5-column table, and 9 pt
speaker notes. This is pilot evidence only; integrate the repair into the same
root WIP after full-candidate reconciliation, then inspect the complete deck.
See the [R116 repair generator](out/combined/repair_batch02_inputspace_slide14_table_examples.py) and [review
map](out/combined/final-batches/batch-02-round116-slide14-review.csv).

Round 117 rechecks outputs 210–211 / Input Space slide 15 using the prior
R97 native pilot. The pilot's PDF pages 20–21 show the first red diagonal, then
the completed X, in decoded Keynote order; both pages were compared with exact
Fall PDF page 15. The current pilot revision is `yzoS-V6LRu6U3w`; its 21-page
Google PDF is 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`. This
reuses existing pilot evidence and does not create a new deck. The line objects
and crossed table remain editable. Full-WIP integration and full-export review
remain open. See the [R117 review map](out/combined/final-batches/batch-02-round117-slide15-review.csv).

Round 118 verifies all five Input Space slide 16 states at outputs 212–216
against exact Fall PDF page 16. The build map hides the editable Key Idea panel
and text until state 5. A five-page Google pilot matches the source's callout
wrap using Source Sans Pro 36 pt and preserves its mixed emphasis. The PDF is
283,754 bytes, SHA256
`73677f6da5e6e8824ca14182aea723cdff7176d57d666f34793063a90e9fff0a`. Pilot
review is complete; full-WIP integration remains open. Continue at output 232 /
slide 19 after using the existing full review of slide 17.


Continue at output 233 / Input Space slide 21. Outputs 180–232 have pilot reviews, but still need full-WIP integration and full-export confirmation.

The existing native WIP remains the 92-slide project-root deck at the last
fully logged revision `l-oeZoiXRn3Mfg`, with Round 74 as its latest full Google
PDF. Rounds 97–98 made no full-WIP write or fresh full-deck export, and the
356-slide candidate has not been reconciled. Round 97's 21-slide Google pilot
confirms 19 editable tables and all 216 populated cells in Source Sans Pro 28 pt
on the original table grid, with the crossed-line builds and source divider in
order. Inspect all 356 candidate slides,
re-read the WIP metadata and revision immediately before a write, reconcile
into the same deck, read back native order/objects, and complete full Google
PDF review before acceptance and Batch 3.


The exact Fall references, visual repairs, and reference gap remain documented
in the [diagnostic](out/combined/final-batches/batch-02-diagnostic.md) and
[conversion runbook](out/combined/SLIDE_CONVERSION.md#round-94--batch-2-slide-17-source-matched-layout-repair-pilot).

### Historical Batch 2 checkpoint — 2026-11-29 19:42 EST (superseded by Round 72)

Batch 2 is active and not accepted. The full 92-slide native Google WIP is in
the project root as [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
at current revision `7ccoMWkQBSbc_g`. Live metadata confirms the exact title
`CS408 Batch 2 - WIP - needs fixes` and project-root location. The deck has
two dividers, 38 unskipped Fall Test
Anatomy slides, and 52 unskipped Fall Input Space slides. Keep this one WIP;
repair it in place and do not create another full-batch deck.

Round 69 exported 92 Google PDF pages at revision `D8n9wFBGSiVqZA`, 6,806,325
bytes, SHA256
`123b1e92accc42f10cd9a424e36cb4aa4fdd36ad5e8a7aa0d71cf13ce3c3ea86`. The
PDF predates the output 52 `OR` label spacing update and needs a fresh export.
The photo objects on outputs 51, 53, and 54 now use the exact Fall crop and
source placement; all three were visually compared. All 21 native tables are
populated with the 312 mapped cells, and readback reports no empty cells.
Output 75's 24 pt “Equalateral” cell fits. The latest native write moved the
two output 52 `OR` labels to measured source positions at revision
`7ccoMWkQBSbc_g`, after the Round 69 export. The next repair set must be
followed by a fresh full Google PDF. Visual review of all 21 table pages and
the full 92-page deck is still open.

Outputs 2–3 remain repaired and checked against exact Fall PDF pages 1–2. The
page 2, page 3, and page 8 Input Space source repairs are integrated into the
local candidate. Remaining issues include wrapped body/table overlap at 74,
source build content at 76, non-source overlays at 79–80, a clipped rotated
callout at 81, and an `OBJ` formula placeholder at 84. Meaningful builds still
need classification/expansion and a complete generated-state map. Crosswalks
resolve 84/85 Test Anatomy and 230/238 Input Space build chunks; one Test
Anatomy and 8 Input Space object targets remain unresolved. The older Test
Anatomy PDF has no exact page for one newer Keynote slide; retain that gap.

The page 8 portrait/text source repair is in
[`repair_batch02_inputspace_page8_portrait.py`](out/combined/repair_batch02_inputspace_page8_portrait.py)

The Input Space page 9 editable-arrow repair is in
[`repair_batch02_inputspace_page9_arrows.py`](out/combined/repair_batch02_inputspace_page9_arrows.py). It restores both custom paths from the exact source bounds before the expanded candidate is rebuilt.
and verified in its small Google pilot. Google needed a native Source Sans Pro
font/spacing repair after import. The page 2 bullet repair is in
[`repair_batch02_inputspace_page2_bullets.py`](out/combined/repair_batch02_inputspace_page2_bullets.py);
its small Google pilot confirms the editable two-level bullets and removal of
empty paragraphs. These source repairs are integrated into the rebuilt local
candidate.

Round 61 repairs the page 3 graph with
[`repair_batch02_inputspace_page3_graph.py`](out/combined/repair_batch02_inputspace_page3_graph.py).
The exact Fall PDF arrow paths and arrowheads replace 23 malformed imported
custom-arrow shapes as a transparent overlay; state nodes and all labels remain
editable. Seven 14 pt legend labels now fit one line, and “Last Time” and
“Today” are bold as in the source. The small native Google pilot is revision
`gGykbex72iHF7A`; its two-page PDF is 100,642 bytes, SHA256
`22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`. Both
pages were inspected. The only image fallback on this slide is the arrow
region.

The tracked candidate builder reports 92 ordered static slides and 9 pt
speaker notes on every slide. Full native table readback found 21 empty table
objects across 19 output slides: 51–59, 68–69, 74–76, 79–81, 84, and 86.
They map to Input Space source slides 11–19, 28–29, 34–36, 39–41, 44, and 46;
source slides 39 and 40 each have two tables. Source/build-map reconciliation
confirms 21 selected source PPTX graphic-frame tables match the 21 native
Google tables by source page and row/column dimensions. The earlier report of
15 source frames was a provisional count and is corrected. The tracked
[312-cell map](out/combined/final-batches/batch-02-input-space-table-map.csv) records source text, font
styling, alignment, and PDF-measured geometry; the request generator is
[`repair_batch02_inputspace_tables.py`](out/combined/repair_batch02_inputspace_tables.py).
Local reconciliation verified all mapped cell counts and table dimensions.
Build classification, editable table repairs, the completed generated-slide
map, and all full-batch Google acceptance checks remain open. Continue
repairing this same native WIP in place. See the detailed
[Batch 2 diagnostic](out/combined/final-batches/batch-02-diagnostic.md),
[Round 59 page 8 repair](out/combined/SLIDE_CONVERSION.md#round-59--batch-2-input-space-page-8-portrait-and-text-repair),
[Round 60 page 2 repair](out/combined/SLIDE_CONVERSION.md#round-60--batch-2-input-space-page-2-native-bullet-repair), and
[Round 61 page 3 repair](out/combined/SLIDE_CONVERSION.md#round-61--batch-2-input-space-page-3-graph-repair-and-static-candidate-rebuild).

The notes audit still records 689 native speaker-note runs at 9 pt across 272 slides, including blank-note anchors; notes are confirmed by metadata only, never visually.

Round 57 passed local package and source/order reconciliation. The temporary
validation copy has 272 ordered slides, 272 unique linked 9 pt notes pages,
and 405 explicitly sized note-body runs (284 nonblank, 121 blank). All 155
populated note bodies match the Round 40 comparison package; the 117 missing
relationships were blank. It has valid ZIP integrity and no unresolved
internal relationships. The fresh native readback reconciled to all 272 map
rows with zero changed mappings and zero gaps. See the [Round 57 runbook
entry](out/combined/SLIDE_CONVERSION.md#round-57--local-package-notes-and-live-order-reconciliation)
and [Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md). The local check does
not alter the Drive WIP or its visual repairs.

The chronological Round 48–57 records below retain their then-current findings. Their open queues and pending statuses are historical and are superseded by Round 58 above.

### Historical pre-acceptance checkpoints (superseded by Round 58)

Round 48 verified the visible comment workflow on slide 1: use native Slides
`insertComment` with the page object ID, then read the comment thread back.
The user confirmed “my test comment 3” appeared on the slide and reconfirmed
on 2026-11-29 that it is visible in the Slides UI. Drive-level file comments
did not appear there. This was annotation-only and did not change slide
content or count as a repair. See the
[Round 48 runbook](out/combined/SLIDE_CONVERSION.md#round-48--visible-native-slides-comment-workflow).
On 2026-11-29, the user reconfirmed they can see that comment in the Slides UI.

All 52 build-bearing slides are classified: 37 expand into 198 cumulative
states and 15 remain a single static slide. The local candidate has 272
ordered rows, valid package/order checks, and a diagnostic PDF, but its
LibreOffice rendering substitutes some fonts. Use the Google PDF for
font-sensitive review. Round 39 repaired Fault/Error pages 24, 61, and 69 in
the local candidate. Round 40 confirmed 9 pt speaker-note runs on the original
142 WIP slides and the local package has notes pages for all 272 slides. Round
46's native metadata readback verified every note page and object: all 689
speaker-note runs across the 272 slides are explicitly 9 pt, including 411
blank-note anchors. See the per-slide
[native note audit](out/combined/final-batches/batch-01-round45-native-note-audit.csv). Notes were not
inspected visually.

Round 41's full native readback recursively included grouped text and native
element IDs. It corrected 28 algorithmic map alignments and two image-mask
ties confirmed against exact source pages. These 30 source/map alignments are
not visual repairs. The correspondence map and insertion-gap map were the
pre-integration structural plan; after Round 43 all planned build-state slide
IDs are now in the deck. See the visual overrides in
[batch-01-wip-visual-alignment-overrides.json](out/combined/final-batches/batch-01-wip-visual-alignment-overrides.json).

The tracked [planner](out/combined/prepare_batch01_wip_state_plan.py) emits a separate
272-request order set with every final slide ID listed once: 129 actual moves
and 143 same-position no-ops. Round 44 sent a same-position request for Pilot
slide `p1` at index 0, and the API accepted it. Readback at revision
`mwVhbcO6V10VyA` confirmed all 11 Pilot slide IDs stayed in their original
order. A fresh 272-ID WIP readback at revision `9XZgOPRlL04Qkg` was checked
against the candidate maps. The new
[live-order planner](out/combined/plan_batch01_wip_reorder.py) simulated its final order
and produced 129 moves plus 143 no-ops; the readback SHA256 is
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`, and its
ignored output is `out/.build/batch-01/round44-reorder-plan.json`. Round 45
applied that plan at revision `iFundVtnBZdjXg`; the fresh readback matches all
272 IDs in candidate order. Round 46 verified the native note metadata at 9 pt;
see the [per-slide note audit](out/combined/final-batches/batch-01-round45-native-note-audit.csv). Round
49's historical baseline is superseded by the
[Round 51 diagnostic](out/combined/final-batches/batch-01-diagnostic.md)
and [runbook](out/combined/SLIDE_CONVERSION.md#round-51--introduction-page-26-build-sequence-and-arrow-repair).
Continue repairing the same WIP and inspect changed pages and neighboring
states before acceptance. See the [Round 45 order record](out/combined/SLIDE_CONVERSION.md#round-45--full-wip-final-order-write-and-readback),
[Round 46 notes record](out/combined/SLIDE_CONVERSION.md#round-46--native-speaker-notes-verification),
and the [current Batch 1 diagnostic](out/combined/final-batches/batch-01-diagnostic.md).

Batch 1 covers Week 1: Introduction and administrivia, followed by Faults,
Errors, and Failures. The current 272-row source/build map links selected
source PDF pages to candidate outputs and static build states. The native WIP
contains all mapped slides in candidate order: Round 45's readback at revision
`iFundVtnBZdjXg` verified all 272 final positions. Keynote order/skip decoding shows the
30 and 79 unskipped slides map one-to-one, in order, to the two reference PDFs
and candidate slides. Other candidates are skipped in the Keynote slide tree.
The active slides' build chunks are decoded. All 52 build-bearing slides are
classified: 37 expanded source slides account for 198 cumulative states, and
15 no-expansion decisions keep one final static slide. Round 37 adds the
Introduction PDF page 26 reveal sequence (outputs 64–72) and editable text
layout repairs on Introduction page 26 and Fault/Error pages 12 and 69. Round
36 added Introduction PDF page 25 and pages 28–30, plus Fault/Error pages 2,
19, 23, 27, 30, 33, 35, 64, 70–72, 75, 77, and 79. Page 77 grows two
synchronized editable tables through nine row states. The no-expansion builds
include Introduction pages 5, 14, and 16 and Fault/Error pages 5, 14, 32, 42,
50, 59, and 76. The original 37 states across six Introduction slides passed
local review, native Google readback, and page-by-page PDF review. The five
states on pages 2–3 and three states on page 27 passed the Round 28 native
Google pilot.

- [Batch 1 diagnostic and visual findings](out/combined/final-batches/batch-01-diagnostic.md)
- [Introduction reference-page candidates](out/combined/final-batches/batch-01-introduction-provisional-page-map.csv)
- [Introduction converted-slide audit](out/combined/final-batches/batch-01-introduction-candidate-audit.csv)
- [Introduction Keynote effect/build-marker audit](out/combined/final-batches/batch-01-introduction-build-marker-audit.csv)
- [Introduction Keynote slide/build sequence](out/combined/final-batches/batch-01-introduction-build-sequences.csv)
- [Fault/Error reference-page candidates](out/combined/final-batches/batch-01-fault-error-provisional-page-map.csv)
- [Fault/Error converted-slide audit](out/combined/final-batches/batch-01-fault-error-candidate-audit.csv)
- [Fault/Error Keynote effect/build-marker audit](out/combined/final-batches/batch-01-fault-error-build-marker-audit.csv)
- [Fault/Error Keynote slide/build sequence](out/combined/final-batches/batch-01-fault-error-build-sequences.csv)
- [Batch 1 input manifest](out/combined/final-batches/batch-01-inputs.json)
- [Build-state decisions and chunk map](out/combined/final-batches/batch-01-build-expansion.json)
- [Round 45 native note metadata audit](out/combined/final-batches/batch-01-round45-native-note-audit.csv)
- [Round 39 expanded source/build map](out/combined/final-batches/batch-01-round39-expanded-map.csv) (current local candidate map; phase-one structure is integrated and Round 45 native order matches it; review pending)
- [WIP-to-candidate correspondence map](out/combined/final-batches/batch-01-wip-round39-correspondence.csv) (Round 41 content; all 142 WIP slides mapped in order)
- [WIP expansion-gap map](out/combined/final-batches/batch-01-round39-wip-expansion-gaps.csv) (Round 41 content; 130 build-state rows at 31 WIP anchors)
- [WIP correspondence reconciler](out/combined/reconcile_batch01_wip_candidate.py) (aligns full native text and object-ID readback to candidate build states)
- [WIP state-operation planner](out/combined/prepare_batch01_wip_state_plan.py) (dry-run only; builds duplicate/edit/position requests and local image sidecars from native readback, maps, manifest, and candidate PPTX)
- [Live-order reorder planner](out/combined/plan_batch01_wip_reorder.py) (dry-run only; validates a fresh 272-slide native sequence against the candidate maps and simulates each one-slide move)
- [WIP visual-alignment overrides](out/combined/final-batches/batch-01-wip-visual-alignment-overrides.json) (records the two image-mask ties resolved by exact-source visual review)
- [Round 37 expanded source/build map](out/combined/final-batches/batch-01-round37-expanded-map.csv) (historical candidate)
- [Round 28 native Google pilot source/build map](out/combined/final-batches/batch-01-round28-google-pilot-map.csv)

The corresponding PDFs are `slides/f26-pdfs/01-408st-introduction.pdf` and
`slides/f26-pdfs/02-408st-fault-error-failure.pdf`. Diagnostic PPTX files,
PDFs, and contact sheets are under ignored `out/.build/batch-01/` and must be
regenerated if that directory is cleared. The reusable
[`expand_batch_build_states.py`](out/combined/expand_batch_build_states.py) creates
cumulative paragraph or object-visibility states from the manifest above.
The current ignored local candidate is
`out/.build/batch-01/round39-page24-repair/batch-01-expanded-candidate.pptx`;
its 272-row output map is in the same directory. It is built from the repaired
111-page base and has 272 ordered slide references, valid ZIP integrity, and
SHA256 `3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`.
The local diagnostic PDF has 272 pages, is 5,228,469 bytes, and has SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. The
Fault/Error divider is at local output page 77. Before Round 43, the 142-slide
WIP placed it at page 63; Round 45 reordered the expanded WIP to match the
local candidate's 272-slide order.
The page 77 By Row sequence retains both tables as editable and grows them in
synchrony; local PDF states 1, 2, 5, and 9 were inspected. Linux
LibreOffice font substitutions limit its use as an acceptance reference.
The builder and expander apply 9 pt to every slide's notes. Their shared
[`speaker_notes.py`](out/combined/speaker_notes.py) helper adds an editable notes page
with a single whitespace run when a slide has no source notes. The
Round 40's native notes-only checkpoint and Round 34 export below are
historical evidence from before Round 43. Round 43 integrated all 130 generated
states and 617 phase-one edits into the same root WIP. Its last confirmed
readback has 272 unique planned slide IDs at revision `iFundVtnBZdjXg`, now in
candidate order. The Round 34 PDF remains a 142-page pre-integration export,
not a current visual check. Round 46 verified all 689 native note runs at 9 pt
across the 272 slides, including 411 blank-note anchors; see the linked
per-slide audit CSV. Use the runbook's current Batch 1 checkpoint before
continuing. Rounds 30–34 repaired selected pages, including page 42 after the
final heading edit; the page was compared with exact Fall Introduction PDF
page 16. At that checkpoint, full-size Google review had not established a
repaired-slide count and Batch 1 remained unaccepted. Round 56b later completed
the full review and Round 58 accepted the batch. The user set the Google Drive plugin to
“Allow all tools”; no approval is pending, and project operations remain
limited to the CS 408 folder. The two source-deck dividers were blank on the first import
because their generated DrawingML text boxes lacked explicit rectangle
geometry. A two-slide Google pilot confirmed that adding `a:prstGeom` retains
both editable labels. The WIP now uses a solid pale-yellow `#FFF2CC`
background, 24 pt bold Arial filenames, and 28 pt regular Arial topics.
Output pages 24–25 (Introduction PDF pages 7–8) now use the source's 80 pt
Source Sans Pro title and 66 pt Bebas Neue table text, centered vertically.
Page 24 uses corrected 92/92/77/92/92 pt rows. A two-slide PPTX import pilot
rev2 confirmed the table font, sizes, row heights, and MIDDLE cell alignment;
the title maps to Arial on import, so the full WIP received a native
Source Sans Pro edit. See the [Round 25 log](out/combined/SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).
The latest full Google PDF from Round 25 is saved under
`out/.build/batch-01/round24-grading-cell-style/`; regenerate it from Google
Drive if the ignored `.build` directory is absent. The newly regenerated local
diagnostic PDF is `out/.build/batch-01/assembled/batch-01-expanded-candidate.pdf`.
Pruned
11-slide,
7-slide, 2-slide, 9-slide, 6-slide, and two 2-slide state subsets were imported
as native Google pilots and verified; see the [Round 18](out/combined/SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot),
[Round 19](out/combined/SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot),
[Round 20](out/combined/SLIDE_CONVERSION.md#round-20--batch-1-course-objectives-paragraph-build-pilot),
 [Round 21](out/combined/SLIDE_CONVERSION.md#round-21--batch-1-introduction-mixed-bannerquestion-build),
[Round 22](out/combined/SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build),
and [Round 23](out/combined/SLIDE_CONVERSION.md#round-23--batch-1-introduction-page-12-ai-policy-build)
records. The
[`prune_pptx_slides.py`](out/combined/prune_pptx_slides.py) utility creates compact
editable pilot packages from selected slide ranges while retaining referenced
layouts, media, notes, and other package relationships.
The page 18 asset reconstruction is reproducible with
[`prepare_intro_page18_build.py`](out/combined/prepare_intro_page18_build.py); it uses
the TIFF stored in the Keynote package and restores the headline as editable
text before the two slide states are pruned.
The unmatched candidate contact
sheets are under `out/.build/batch-01/unmatched-review/`; the
[`render_unmatched_contact_sheets.py`](out/combined/render_unmatched_contact_sheets.py)
script regenerates them from the local diagnostic PDF and slide-audit CSV.
The raw effect-marker locator can be regenerated with
[`audit_keynote_build_markers.py`](out/combined/audit_keynote_build_markers.py); it is
only a locator and does not decode complete build order. The structural slide
order, skip flags, build archives, and playback-ordered build chunks can be
regenerated with
[`audit_keynote_build_sequences.py`](out/combined/audit_keynote_build_sequences.py),
using the page maps in ignored `.build/batch-01/` to check sequence alignment.
The provisional editable package can be assembled with
[`build_batch_candidate.py`](out/combined/build_batch_candidate.py), which adds the
required pale-yellow editable dividers with explicit text-box geometry,
selects mapped reference-page candidates, and records
notes and build-marker hints. It explicitly leaves animation expansion and
remaining visual repair pending. The current ignored local candidate is
`out/.build/batch-01/assembled/batch-01-static-candidate.pptx`; its output map
and a local PDF render are in the same `out/.build/batch-01/` workspace. It has
111 baseline pages before build expansion. The editable repair
for Introduction source page 2 is
[`repair_batch01_introduction.py`](out/combined/repair_batch01_introduction.py); it fixes
overlapping labels and the portrait collision and replaces a stale winter
phrase using the Fall 2026 syllabus. Its latest local render has readable body
text, aligned labels and values, and clear space around the portraits. A
separate one-slide Google Pilot confirms this local repair survives import and
renders cleanly. The same repair script now fixes Introduction source page 17:
the editable poll banner and title, question wrapping, visible bullets, and
line spacing. In the rebuilt candidate, source PDF page 17 is output page 18;
output page 18 was visually compared with the reference and matches closely.
A one-slide Google pilot confirmed the local question list/banner import and
editable text, then native fallback edits corrected the title sizing and the
custom border's dotted style. That pilot's final Google PDF is one page and
39,981 bytes; the integrated title fix was later verified in the full-batch
import and reviewed before acceptance. The pilot is
[in the shared Pilots folder](https://docs.google.com/presentation/d/1Gat0ZLl5w5iSrU4tDtZOgEEwQnvEIANW3pUV2vsqw48/edit).
The following repair details record local checks on the pre-expansion
111-page baseline; the active full-size Google WIP is the 142-slide deck
summarized above. The source-specific Fault/Error repair
is [`repair_batch01_fault_error.py`](out/combined/repair_batch01_fault_error.py). It
restores two pages of native table cells, repairs two editable video labels,
and uses diagram-only crops from the matching Fall PDF for three corrupted
connector diagrams. At that stage, the 111-page pre-expansion baseline was
rendered and these repairs matched the references locally. The Introduction page 2 local
repair and the Fault/Error page 68, 36 pt label repair have also passed Google
PDF checks. Page 68's local import preserves the photo and fits both labels on
one line; the Google-first PDF loses the photo. These paired trials support
local source repairs for these specific content and media defects. The full
native Google WIP is the live surface for confirmed visual-only fixes after
upload; make those fixes in the same presentation. Rebuild and reconcile the
local PPTX when content, media, build states, order, or structure changes, or
when a local repair is needed to preserve the intended result through import.
See the tested evidence in the
[conversion runbook](out/combined/SLIDE_CONVERSION.md#repair-route-decision-local-source-repairs-in-place-google-wip-edits).
The 111-page baseline candidate was rebuilt after this 36 pt update, and
its local output page 100 in the pre-Round27 candidate (now page 102) was
reviewed with the photo and both labels visible. Output page 18 (Introduction
page 17) and page 102 have both been checked in the rebuilt local PDF. These
were checks of the reproducible source candidate.
The same full-size WIP was uploaded to the shared Drive root as a 142-slide deck; Round 43 later integrated its 130 build states, bringing it to 272 slides. Round 58 accepted that same deck in place after the full review. The Introduction course schedule slide is user-owned; the user confirmed output 29 / `p26` is fine, so it remains unchanged and is not an open exception.

## Acceptance tracking

The [Batch 1 acceptance record](out/combined/final-batches/batch-01-acceptance.md) documents every passed gate and the user's disposition of output 29. Batches 1–5 are accepted. Batch 6 is the active WIP; see the current project status above for its API revision, source map, and open build-state review.

Add one record per batch here as it is completed. Do not label a batch
complete based only on a successful import, matching page count, or a text
alignment score. Acceptance requires visual inspection of every exported
Google PDF page and documented resolution of every flagged mismatch.

## Persistent project continuity rule

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.
- [Round 340 divider review map](out/combined/final-batches/batch-02-round340-divider-review.csv)

Round 616 reviewed outputs 44–66 at full size/source level. Outputs 44–54 are mapped to source orders 29–30. Outputs 55–66 remain unresolved order-31 candidates: current slides omit or incompletely stage source panels, arrows, and text relative to the 7-event/11-chunk source ledger. The live map records exact dispositions at revision `Yr3xQrjWBGNPlg`; next fix order 31 through the Slides API.

Round 616 also confirmed outputs 67–80 are unresolved order-31 recovery diagnostics. The exact visual dispositions are recorded in the live source map; no files/slides were deleted.

Round 616 reviewed outputs 81–90 and confirmed they remain partial/malformed order-31 diagnostics; the `p27` endpoint is incomplete relative to source. Order 32’s focused states at 137–142 are verified but still follow the diagnostic tail in slide order.

Round 616 review of outputs 91–100 found further partial Order 31 diagnostics; details are in the map. Order 32’s six-state sequence is currently at outputs 133–138, so contiguous source order still needs repair.
**Batch 6 Round 754:** Rechecked canonical revision `XgeFJOtkE8Ob1A` (213 slides) and `p29` via Slides API. Exact Order 33 reveal order is now resolved as upper/M5 arrow wipe, M5 code, M5 label, lower/M6 arrow wipe, then M6 code/label. The 116-object endpoint contains duplicate title/rule layers, fragmented body text, and mutant labels whose boxes extend beyond the slide; code panels are in bounds. Created retained full-deck Pilot `1C5AI7_9F7Oy5-emRo05tuqeZsZkiwHOqBz1P8Zw03qs` in verified `Pilots`; a guarded probe there removed the source image overlay and both mutant panel groups. Current Pilot revision `swgZLicEpfju1w`, p29 has 59 elements. This exposes a stage but is not yet visually verified or integrated. Canonical is unchanged; Batch 6 remains WIP. See [Round 754](out/combined/SLIDE_CONVERSION.md#batch-6-round-754--order-33-native-object-audit-and-retained-rebuild-pilot).
**Batch 6 Round 954:** Fresh API export and full-size renders show Order 31 outputs 61–66 follow the decoded build chronology: M2 arrow, M1 arrow, M2 label, M1 panel, M1 label, M2 panel. Earlier screening notes that 61–62 dropped cumulative content were mistaken. Output 63's adjusted label position is rendered; exact source playback-frame geometry and notes review remain open. See [Round 954](out/combined/SLIDE_CONVERSION.md#batch-6-round-954--order-31-current-sequence-screen). Batch 6 remains WIP.
**Historical status — 2026-12-24 22:45 EST / 2026-12-25 04:45 CET (superseded by the live checkpoint above):** Batch 6 remains WIP at 263 slides, live revision `XpLWy0-HgpGcig`. Order 30 notes pass for outputs 50–54. Order 31’s source map records outputs 55–59 paragraph states, output 60 Original baseline, and outputs 61–66 playback events. Round 1082 aligned recovery-slide narration through output 123, including corrected state mismatches. Full visual/narration, independent and acceptance reviews remain open. See [conversion log](out/combined/SLIDE_CONVERSION.md#batch-6-round-1082--order-31-recovery-copy-notes-and-visual-alignment).


**Historical Batch 6 Round 2184 (superseded by Round 2191):** This entry described a bounded BST answer temporarily placed at output 256. Round 2191 restored output 256 to the source depth-biased tree exercise; the separate BST solution remains at output 257. Use the current checkpoint above.
