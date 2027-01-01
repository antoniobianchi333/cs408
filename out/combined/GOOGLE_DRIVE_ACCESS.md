**Live project status:** See the authoritative Batch 6 checkpoint in the [README](../../README.md#current-project-status) and the Drive [`STATUS`](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit). Dated records below retain historical evidence.
**Historical API check — 2026-12-29 02:52 EST / 08:52 CET:** One connected Drive search succeeded, and one native Slides outline read returned all 199 slides at revision `jlr8D-C8zL9rnQ`. One Docs text read of STATUS also succeeded; it reported its previous update at 02:17 EST / 08:17 CET. These calls show the sampled Drive, Slides, and Docs paths were reachable at that time, not their remaining quota. The prior Docs read 429 remains direct evidence of a rate-limited request window; no timestamped request trace links it to the reported CPU event. A waiting receiver consumes no Drive quota because it only reads framed stdin; a caller retry loop could consume API quota, and a faulty 429 handler could cause sustained CPU, but neither process behavior is established by the historical `htop` snapshot. Keep transfers single-attempt, deadline-bounded, and log API response status plus receiver byte count/exit; on 429, stop that attempt and wait before any separately authorized retry. No process action, slide mutation, or file deletion occurred.

**No file deletion outside an approved cleanup — reaffirmed 2026-12-31:** Never attempt to delete, trash, unlink, or otherwise remove a local or Google Drive project file during ordinary work, troubleshooting, failed operations, or review. Keep temporary, failed, zero-byte, duplicate, obsolete, and superseded files, including files created by the assistant. Deletion is allowed only after the user explicitly requests a cleanup, receives the exact full-path manifest, and separately approves those exact paths. Then remove only the approved paths and retain the manifest. A cleanup request or list alone is not permission. Do not run `rm`, `unlink`, Drive trash/delete, or any equivalent removal outside that procedure.

An aborted or failed local/Drive delete attempt must not be retried. Preserve zero-byte, temporary, failed, and superseded artifacts until the user approves their exact paths in a cleanup manifest.

**Historical API check — 2026-12-29 01:34 EST / 07:34 CET:** One native Slides API `get_slide` call for Batch 6 output `p5` succeeded at revision `2OKl0EwfNsrorA`, returning its page elements and notes. One connected Docs API text read of STATUS also succeeded; STATUS reported its last update at 01:13 EST / 07:13 CET and the same 199-slide revision. These single successful calls show the sampled Slides and Docs paths were reachable after earlier quota refusals. They do not measure quota headroom or establish whether repeated requests consumed quota, a 429 activated a retry loop, or the CPU and quota incidents were unrelated. No automatic retry, process action, slide change, or file deletion occurred.

**Historical quota observation — 2026-12-29 00:00 EST / 06:00 CET:** A single connected Drive search succeeded and returned the canonical Batch 6 WIP metadata. A single connected Slides outline read then succeeded for the same presentation at revision `yoh84lKDNlNUjw` (199 slides). A separate single Docs text read of the canonical STATUS returned HTTP 429 `RESOURCE_EXHAUSTED` for `docs.googleapis.com/read_requests`, quota `ReadRequestsPerMinutePerProject`, maximum 12,000 requests/minute. The response gives `window_start_time=1798520411` (2026-12-29 05:00:11 UTC / 00:00:11 EST / 06:00:11 CET). This is direct evidence of a Docs read-quota refusal at that instant, while Drive search and Slides outline still worked. It does not show that all Drive API calls are blocked, establish current quota headroom, or determine whether a request loop caused quota exhaustion, a 429 triggered faulty retry handling, or CPU/quota events were unrelated. Each check was called once; there was no retry loop or process management. Keep STATUS read attempts sparse and do not automatically retry 429s. The live STATUS was not changed during this check.

**Historical quota recovery check — 2026-12-29 00:18 EST / 06:18 CET:** After the 00:00 Docs read 429, one fresh Docs API text read of STATUS succeeded; one fresh Slides API presentation read also succeeded for the 199-slide Batch 6 WIP, revision `yoh84lKDNlNUjw`. STATUS was updated at this time and read back successfully. This confirmed those API paths were reachable then, not that quota headroom was healthy. Combined with the 00:00 result, this is consistent with a quota-window refusal that later cleared. It still cannot distinguish (a) repeated Docs requests causing quota exhaustion, (b) a 429 provoking faulty retry/error handling, or (c) separate quota and CPU events. The process excerpt supplied by the user has no API request timestamps or attributable parent/child CPU evidence; receiver processes wait on stdin and do not call Drive. No retry loop or process management occurred in this check. Continue with sparse, single, timestamped API calls and bounded transfer receivers; do not automatically retry 429 responses.

**Historical quota observation — 2026-12-28 21:01 EST / 2026-12-29 03:01 CET:** A single connected Google Slides outline read of Batch 6 succeeded at revision `Z8XSCjO6PJm8-A` with 199 slides. In the same check, one Google Docs API read of the Drive STATUS document returned HTTP 429 `RESOURCE_EXHAUSTED` for `docs.googleapis.com/read_requests`, quota `ReadRequestsPerMinutePerProject`, maximum 12,000 requests/minute. The error metadata gave `window_start_time=1798509611` (2026-12-29 02:00:11 UTC). This is direct evidence the Docs read quota was exhausted for that request window, while Slides outline access still worked. It is not evidence of Drive-wide quota exhaustion, and does not establish whether a loop caused quota exhaustion, a quota response caused a loop, or the events were unrelated. The two calls were made once each; no retry loop was run. A later sparse Docs read succeeded at 21:06 EST, after which the concise STATUS was updated and read back successfully at revision `AIABs5_0tq4jjBGsvANlkQf9l0cLr_d7LTXl0nPnvpsXXihtTImgAX6DkxdswTuk-MyfE6CgUk2NKiha9E6u-T8nPVAENKUQpqp5fiV2dmE`. The recovery confirms the 429 was transient; it does not measure current quota headroom or establish causal order with the CPU report. Keep using sparse, timestamped single attempts and do not automatically retry 429s.

**Historical recovery check — 2026-12-28 21:31 EST / 2026-12-29 03:31 CET:** One connected Docs API read of the canonical STATUS succeeded and returned its actual latest revision and four concise paragraphs. A single Slides API outline read also succeeded for the canonical Batch 6: 199 slides at `Z8XSCjO6PJm8-A`. This confirms both APIs were reachable at that time; it does not reveal remaining quota or explain the earlier 429/CPU episode. The user reports this kind of process incident had not occurred during many days of prior work. That history is relevant context but does not distinguish a new retry-loop bug from an unusual quota event or unrelated high-CPU task. No retry was run and no process was managed.

**Historical Batch 6 checkpoint — 2026-12-28 (superseded by the live checkpoint above):** Canonical WIP had 199 slides at revision `3pDk3yKHY7oCrw`. Order 11 callouts on outputs 174–175 were repaired and checked from a fresh API PDF. Source/build chronology, tail review, package checks, independent review, and acceptance remained open at that dated round.

**Historical Batch 6 checkpoint — 2026-12-27 11:03 EST (America/Indiana/Indianapolis) / 2026-12-27 17:03 CET (Europe/Rome):** Live WIP: 174 slides, revision `YrcX0nfDSJa6Nw`; current API PDF 174 pages, 7,062,040 bytes, SHA256 `eb1463672aef2d6a8d7e329113a5525a7343c0491f7025bcda2684af4125e89c`, rendered at 120 dpi. Outputs 24–27 full-size checked against selected Fall pages 15–18. Selected page references assigned for mutation outputs 2–124/pages 1–42 and randomized outputs 126–174/pages 1–25. These references identify static endpoints; repeated reveal slides share endpoint pages and still require Keynote event chronology review. Notes audit 174/174, 172 instructional Soundtrack+separator at 9 pt, two blank admin. Working estimate 12/174 (6.9%), range 10–18 (5.7–10.3%). Batch 6 remains WIP; full-size visual/narration review, chronology, independent/package checks and acceptance remain open.

**Historical (superseded) API and retention checkpoint — 2026-12-27 01:02 EST (America/Indiana/Indianapolis) / 2026-12-27 07:02 CET (Europe/Rome):** Canonical Batch 6 remains 263 slides, at revision `y-7yLcaqriyUqQ`. Outputs 193–200, 222, and 223 received revision-guarded notes fixes: soundtrack and untouched original-note suffix are separated by one standalone `=====`, and all note runs are 9 pt. Full Slides API readback confirms all 261 instructional slides have a `Soundtrack:` section, one standalone delimiter, and 9 pt runs; administrative slides 1 and 3 have intentionally blank notes. The current 263-page API PDF is retained at `out/.build/wip-batch-06/round1338-notes-fix-render/presentation.pdf`, byte-identical to Round 1337 because these edits changed notes only. Visual review has reached output 223; outputs 142/145 clipping flags were cleared by exact source-page comparison. Remaining outputs 224–263, source/event reconciliation, independent/package checks, and acceptance remain open. Preserve all files.

**Historical (superseded) API and retention checkpoint — 2026-12-27 01:02 EST (America/Indiana/Indianapolis) / 2026-12-27 07:02 CET (Europe/Rome):** Canonical Batch 6 remains 263 slides, now at revision `y-7yLcaqriyUqQ`. Outputs 193–200, 222, and 223 received revision-guarded notes fixes: the soundtrack and untouched original-notes suffix are now separated by one standalone `=====`, and all note runs are 9 pt. Full Slides API readback confirms all 261 instructional slides have a `Soundtrack:` section, one standalone delimiter, and 9 pt runs; administrative slides 1 and 3 have intentionally blank notes. A fresh 263-page API PDF is retained at `out/.build/wip-batch-06/round1338-notes-fix-render/presentation.pdf`, byte-identical to Round 1337 because these edits changed notes only. Visual review has reached output 223; outputs 142/145 clipping flags were cleared by exact source-page comparison. Remaining outputs 224–263, source/event reconciliation, independent/package checks, and acceptance remain open. Preserve all files.


**Mandatory Google Drive access rule — latest user reaffirmation, 2026-12-27:** Every Google Drive file download/retrieval must be performed by the connected Google Drive/Slides API itself. The API tool must retrieve every slide, source deck, PDF, image, thumbnail, and other Drive byte. An API-returned URL or file reference is not a second transfer route. Never pass it to a browser, shell, Python/JavaScript network client, `curl`, `wget`, `urllib`, `urlretrieve`, or another downloader. The documented receiver may materialize only the API-supplied response; it must not independently request the returned URL. If API delivery fails, log the blocker and continue API-verifiable work without an alternate route. This applies to all 16 batches and every review pass.

**Historical Batch 6 checkpoint — 2027-01-01 10:07 EST / 16:07 CET (superseded by the 10:49 checkpoint below):** The canonical WIP had 237 slides at revision `XFi4-xsqMUDJnw`; all live IDs/order matched the source map. That check covered output 237 and its notes. See the current checkpoint below for the full visual and notes coverage and remaining work.
**User reaffirmation — 2026-12-27:** Google Drive bytes must always be obtained with the connected Google Drive/Slides API. This means the API tool itself performs the retrieval; a URL returned by that tool must never be opened or downloaded separately, even when the API export is large or the first receiver attempt fails. Use only the documented receiver for the API result. Do not use a shell command, browser, Python/JavaScript network library, `curl`, `wget`, or any other direct downloader. For large files, use the API-supported streamed/reference path or split into smaller API-backed pieces when supported. If those API paths cannot deliver the bytes, document the blocker and continue other work; do not try an alternate route. This applies to all 16 batches and every original, presentation, PDF, image, thumbnail, and other Drive file.

**User reaffirmation — 2026-12-26:** This is a hard project rule for every file byte and all 16 batches. Never give an API-returned download or thumbnail URL to another tool or network client. Use the connected API and its documented receiver only; if the receiver cannot materialize bytes, record the blocker and continue API-verifiable work. Do not retry through another route.

**Direct-transfer incident — 2026-12-26:** After a Google Slides API export, a direct Python URL request was attempted against the returned file URL. This was outside the allowed API receiver workflow and violated the user’s repeated instruction. The request failed at the sandbox network boundary and did not materialize the export. Do not retry the URL with another tool. Continue with a documented API-supported receiver only.

**Receiver recovery — 2026-12-26:** The fresh 336-page Order 7 Pilot export was materialized through the Slides skill’s supported inline-base64 receiver. It is retained at `out/.build/wip-batch-06/round1288-order7-final-order-review/presentation.pdf` (9,053,159 bytes; SHA256 `df4468c5bd773bc712143ad444ff182715ae3787f4433eec34cc6de227409f7c`). Pages 218–230 were rendered locally from that API-received PDF. No returned download URL was opened.

**Live STATUS cadence:** Update the Google Drive `STATUS` document about hourly and after major milestones. Its first line must give current Indianapolis and Italy date/time with named zones. Keep the concise fields in the user-requested order: approvals, code-usage percentages, current work/near-term plan, then links to detailed local records. The user later said STATUS is too long; do not paste complete local documents there. Verify the first line and content by Docs API readback. For this large document, use safe `insertText`/replacement requests; do not use broad `deleteContentRange` because it can truncate content after 500,000 characters. Keep local plan and STATUS synchronized.

**Round 1208 STATUS connector result:** Docs API readback at revision `AIABs58tIy6a2pWAvDSC5z6M5yc4Ppk099lTPkQYqUEMEiDBgK3MywsF8hjiWm5k0fLIeEGXrGOo69gP69INif1gzGfIKJdZrlCqfXtOVjE` verified first line `Last updated: 2026-12-26, 01:44 EST (America/Indiana/Indianapolis) | 2026-12-26, 07:44 CET (Europe/Rome)`. The old curve-summary range was found by exact Docs text-range lookup, but both batchUpdate `replaceAllText` and `insertText` at its fresh index returned `FAILED_PRECONDITION`. The timestamp replacement succeeded. The later user instruction that STATUS was too long supersedes the full-copy attempt. Keep the Drive document concise and link to current local records; no full-copy append is needed.


**Historical project checkpoint — 2026-12-25 05:08 EST / 11:02 CET:** Drive root was verified with 16 deliverable batch decks: Batches 1–5 accepted, Batch 6 active WIP, and Batches 7–16 WIP. The user-approved cleanup removed 4,875 exact listed workspace paths; the companion ledger remains. Use the top-level [README status](../../README.md#current-project-status) and [plan](../PLAN.md) for current work. Dated checkpoints below are historical evidence.

## Current project handling checkpoint — 2027-01-01 13:07 EST / 2027-01-01 19:07 CET (America/Indiana/Indianapolis / Europe/Rome)

Batch 6 remains WIP at 237 slides, current Slides API revision `vp0vE-AXEPlWcQ`; all live slide IDs/positions match the source map. Individual visual evidence covers outputs 1–237. Order 4’s outputs 162–164 render cumulatively as Last Time, Today!, and Also Today!, with selected endpoint 165. Original notes were reconciled/restored from exact source notes for outputs 21–58 where applicable, outputs 81–121, 142, 145, and mapped randomized-testing outputs; unresolved source-note mapping remains in outputs 122–160 and parts of 161–237. Source/build chronology, package/order QA, and independent acceptance remain open. See the [README status](../../README.md#current-project-status), [Round 2022 source-note audit](final-batches/batch-06-round2022-source-note-audit.csv), and [source map](final-batches/batch-06-wip-source-map.csv).

The user-approved Jan 1 cleanup is complete: all 41,868 exact manifest paths were verified absent. Keep the manifest and ledger. **Delete no other file** unless a separate explicit cleanup is requested, the user receives the exact path manifest, and the user separately approves those exact paths.

Keep generated files inside the project workspace, including temporary and intermediate artifacts; do not create project files in `/tmp` or elsewhere. Retrieve all Google Drive bytes only with the connected Drive/Slides API; never fetch an API-returned URL with a browser, shell, script, `curl`, `wget`, or other downloader. For large exports, use the API’s supported bounded/split transfer and keep the receiver single-attempt and deadline-bounded. Do not use transitions by default; represent meaningful reveal states as a reasonable number of ordered static slides. Keep intermediate decks in Drive `Pilots`; the project root holds only the 16 WIP or accepted deliverable decks plus administrative items.

Refresh Drive `STATUS` about hourly during sustained work and after milestones. The first line must state Indianapolis and Italy local times. Keep STATUS concise, update through Docs API, and verify by Docs API readback. At 2027-01-01 13:07 EST / 19:07 CET, the checkpoint at revision `vp0vE-AXEPlWcQ` was queued for the concise Drive STATUS refresh. Batches 1–3 Pass 2 are complete; do not start Pass 2 on later batches unless requested.
## Mandatory Google Drive byte-access rule

**Absolute rule for all project files — reaffirmed 2026-12-27:** The connected Google Drive/Slides API itself must perform every retrieval of slide, source, PDF, image, thumbnail, and other Drive bytes. This includes downloading a slide deck or PDF for local visual review. An API-returned URL or file reference is only a reference, never permission to make a second request. Never pass one to a browser or any shell, Python, JavaScript, `curl`, `wget`, `urllib`, `urlretrieve`, or other network downloader. Only the documented receiver may materialize the exact response already supplied by the API; the receiver must not fetch the URL itself. Use API-supported streaming or contiguous API-created pieces for large exports. If API delivery fails, record the blocker and continue API-verifiable work without another transfer route. This applies to every batch and review pass.

**Round 1356 receiver check — 2026-12-27:** The fresh 174-page Batch 6 PDF was returned by the connected Google Drive API with inline base64 and materialized by the Slides skill's documented workspace receiver; no returned URL was opened. The PDF was then rendered locally. The receiver and full-deck renderer succeeded, although the helper reported a renderer error after all 174 images had already been written; `pdfinfo`, page-file count, checksum, and targeted 120 dpi render were checked against the API-received bytes.

For visual inspection, use Slides API structure/notes readback and an API-exported PDF received through the documented workspace receiver. Local rendering of already API-materialized project artifacts is allowed. Do not claim visual verification based only on a URL or API metadata.

## Live STATUS update cadence and timestamp

Refresh the same Google Drive `STATUS` document about once per hour during sustained work and after major milestones. Its first line must begin `Last updated:` and state the current local date/time in both Indianapolis (`America/Indiana/Indianapolis`) and Italy (`Europe/Rome`), with each time zone named. Update the times at the moment of the edit, then read the document back through the Docs API to confirm the timestamp is first and current. Use the user-requested short format: dual-zone first-line timestamp, approvals, usage, current work/next steps, and links to the full local records. Do not append complete local documents. Keep the local plan and live STATUS synchronized.

## Non-negotiable file deletion rule

**Outside a user-directed cleanup, delete no files. During cleanup, delete only the exact paths the user reviewed and explicitly approved.** This applies to all local and Google Drive files, including temporary, failed, duplicate, obsolete, and superseded files.

**Latest direct reminder — 2026-12-22:** The user has reiterated this requirement countless times. Never delete any file unless the user specifically tells us to delete it during an explicit cleanup. First give the user the exact full-path list; wait for their explicit approval of those listed paths; then delete only those paths. No other instruction or routine task grants permission. This rule applies to every local and Google Drive project file.

**Historical Batch 6 checkpoint — 2026-12-22, Round 728:** Canonical remains 213 slides at revision `NgAijUHi-Gxdpg`. Pilot `1F_oH6vlhWTc7IcGfRz0aDqT1P_R0sWX0-CTvu2R8X1s` is in Drive `Pilots`, with 217 slides at revision `zn8JqN5YjrBzIw`. Fresh Drive API export produced 217 pages, 7,558,698 bytes, SHA256 `b54a21fb2212096acdb9c37744e1d2872a175ab719315d436456402c234adfcc`. Order 31 positions 55–66 were rebuilt as cumulative states and have stage-matched soundtracks. Finish focused visual inspection and API note readback; preserve all local and Drive artifacts during this work. Batch 6 remains WIP.

**Batch 6 Round 730 access and verification:** The Order 31 Pilot remains in Drive `Pilots`; all PDF bytes came through `google_drive_fetch` (`download_raw_file: true`, PDF MIME, `include_base64: true`) and were materialized inside the workspace using the documented Slides receiver. Latest inspected export is retained at `out/.build/wip-batch-06/round730-endpoint-geometry/check6.pdf` (217 pages; 7,558,691 bytes; SHA256 `4291ca9f5a7d48a69e69e52915682bd085118c2b8bb68e775d56fd131a8d0767`). Endpoint visuals are legible/in bounds, but pages 55–66 do not yet show the verified cumulative source event progression. Keep the Pilot unintegrated; reconcile chronology and carry-forward states before acceptance. All temporary export files remain retained.

**Round 731 current visual review:** Pages 55–66 of that API export were individually rendered and inspected at 120 dpi. The [Round 731 review CSV](final-batches/batch-06-round730-order31-pilot-visual-review.csv) records each visible stage; source chronology is five paragraph states, M2 arrow, M1 arrow, M2 label, M1 code, M1 label, M2 code. The Pilot currently has duplicated/non-cumulative components and does not pass source-state reconciliation. Keep the Pilot in `Pilots` and retain all exports; no files were deleted.

**Batch 6 Round 722 current-export review:** Outputs 55–66 were rendered at 120 dpi from the same 213-page Round 721 Drive API export. Their visible states and expected Order 31 roles are recorded in `final-batches/batch-06-round722-order31-outputs055-066-current-review.csv`; live-map rows 55–66 now record revision `NgAijUHi-Gxdpg` and findings. The endpoint output 82 is separate from this candidate progression. No Drive file was created, moved, or deleted for this screen.

**Batch 6 Round 723 Pilot access:** Copied canonical Batch 6 through Drive API to `1F_oH6vlhWTc7IcGfRz0aDqT1P_R0sWX0-CTvu2R8X1s`, titled `Batch 6 Pilot - Round 723 Order 31 M1 source donor`. A fresh metadata read confirms its parent is Drive `Pilots` (`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`). Canonical remains untouched. The Pilot is at revision `ROL3ckRz4Dowig`; one existing two-arrow state was duplicated in place as `r723_m1_playback5_pilot`. No cross-slide donor transfer has been made. Preserve the Pilot and all experiments; do not delete.

**Batch 6 Round 724 Pilot render:** Final verified Pilot revision `ohAcRMsRUvm8-Q`, 214 slides, exported through Drive API and received in `out/.build/wip-batch-06/round724-pilot-m1-state-final7/presentation.pdf` (SHA256 `c913c55ce65b11170daa76881dbb18024392aa3d756994c1fb683e49cac9e245`). Page 63 was rendered directly from this received PDF after the helper's full-deck raster stage stopped. It confirms the M1 frame/code/label, line 10 and brace are visible and in bounds, clear of Original; both arrows and M2 label remain. Slides API notes readback confirms soundtrack, original suffix and 9 pt. Pilot-only evidence; canonical unchanged.

**Batch 6 Round 726 Pilot verification:** Pilot `1F_oH6vlhWTc7IcGfRz0aDqT1P_R0sWX0-CTvu2R8X1s` is at 216 slides/revision `88kEyFzyxXR-XA`; canonical remains unchanged at 213 slides. Positions 63–65 are cumulative playback 4 (M2 label), 5 (M1 code without its label), and 6 (M1 label). Fresh API export at `out/.build/wip-batch-06/round726-order31-playback4-6/presentation.pdf` is 216 pages, SHA256 `c8af7ebf4a396fba709cd24c0928a2653615ed9bb700a95ee824c89d14f24c6d`; focused pages 63–66 were rendered at 120 dpi. Native API readback confirms M2 label size and geometry match across the sequence, and notes retain one separator, original note text, and 9 pt runs. Batch 6 is still WIP.

**Round 726 scope correction:** Pages 55–66 of the same export were also rendered: text-only reveals at 55–59, Original baseline at 60, arrows at 61–62, and playback 4–6 at 63–65. These remain separate rather than carrying forward cumulative content. M2 label position below/right of the future code panel is intentional before its code-panel reveal. Full Order 31 reconstruction is still required.

**Mandatory file retention rule:** Never delete, trash, overwrite, or otherwise remove any local or Google Drive project file during ordinary work, troubleshooting, conversion, or review. The user must explicitly request a cleanup, receive the exact full-path manifest, and separately approve that exact list before any listed files can be deleted. Delete only approved paths and preserve every other file, including failed, temporary, duplicate, obsolete, and superseded files. A cleanup list alone is not permission. This rule applies to all files in Drive and the workspace.

**Historical Batch 6 work state — 2026-12-22, Round 698:** Canonical was unchanged at 213 slides. Round 697 Pilot had visually verified positions 245–247. Separate Round 698 Pilot `1-eeSac-tfentABL8drsKLWZoHcjTvRh4H_NeGVOs_XE` was in Drive `Pilots`, then at 254 slides/revision `dPR9E-HDOLatIg`; its complete M2 endpoint sat at position 249. Fresh exact-revision API PDF review confirmed readable code and labels, closing braces inside the code panels, and M2 label clear of the bottom border. Notes readback confirmed soundtrack, separator, preserved original suffix, and 9 pt. This was Pilot-only historical evidence. See the [Round 698 runbook](SLIDE_CONVERSION.md#current-batch-6-checkpoint--2026-12-22-round-698). Current status is at the top of this file.

**Round 699 API/map check:** Canonical Batch 6 remains accessible at revision `1s58jL0GvWnxMg`, with 213 slides. Its local source map has been repaired to 213 ordered, unique native IDs and valid CSV rows. A fresh full PDF was fetched through Drive API and materialized inside `out/.build/wip-batch-06/round699-canonical-full.pdf` (213 pages, 7,538,724 bytes). Slides/PDF access remains API-only; no returned URL or shell network downloader was used.

**File deletion rule — reaffirmed 2026-12-22:** Never delete any local or Google Drive file unless the user specifically requests a cleanup, receives the exact-path cleanup list, and separately approves deletion of that exact list. A cleanup list, a general request to continue, or an apparent temporary, failed, duplicate, or obsolete status is not authorization. Until both the cleanup request and exact-list approval are explicit, preserve every file. This applies to every project file.

**Direct user reminder — 2026-12-22:** Keep all Drive and local project files unless the user explicitly requests a cleanup and then approves the exact file list after it is shared. Never treat routine work or troubleshooting as permission to delete.

## Drive folder organization

The Drive project root contains exactly 16 deliverable batch presentations, one per batch, named WIP or accepted. **No temporary or intermediate batch deck belongs at the root**, even if it covers a whole batch or is intended to be merged later. Place every temporary, intermediate, partial-build, test, and review presentation in the existing `Pilots` folder. The root may also contain project administration items such as STATUS and the Pilots folder itself; “16 in total” refers to the 16 batch presentations. Verify every new presentation's parent and every move by reading Drive metadata before and after the operation. For a move, add the verified Pilots parent and remove only the verified project-root parent. Do not delete temporary presentations during normal work.

**Latest checked access — 2026-12-22, Round 686:** Canonical remains 213 slides at `1s58jL0GvWnxMg`; Pilot `1v4dIJ738BAdWxIxnKVpLdBdz2Kwm24K-3RNW2-6K6Bs` is in Drive `Pilots`, 241 slides at `2xvF_gL-keuWcA`. Position 240 is the fresh-export verified full-explanation + Original + lower/M2-arrow state. PDF has 241 pages, 7,704,181 bytes, SHA256 `c04c2274f03b2e76591c5f6b395953c8c0ef1d32b1143a54ad479b2708d4eb7c`. Canonical is untouched; nothing is accepted. See [Round 686](SLIDE_CONVERSION.md#current-batch-6-checkpoint--2026-12-22-round-686).

**Drive placement correction — Round 649, 2026-12-19:** A fresh paginated Drive API listing found exactly 16 deliverable presentations plus six temporary Order 31 presentations incorrectly at project root. Moved the six verified Round 644–646 presentations to the existing `Pilots` folder with Drive API `addParents`/`removeParents`; subsequent metadata readback confirmed each target parent is the Pilots folder. The root still has the 16 WIP/accepted deliverable decks and administrative STATUS/Pilots items. No Drive file was deleted. For every future presentation creation, copy, upload or move, verify parent IDs via Drive API; temporary, partial, test, review and intermediate batch decks belong only in Pilots.

**File retention rule:** Never delete, trash, overwrite, or otherwise remove any local or Drive project file during ordinary work, conversion, troubleshooting, or review. Keep failed, zero-byte, temporary, duplicate, obsolete, and superseded files. Do not run `rm`, `unlink`, Drive trash/delete, or an equivalent removal operation. The only exception is a separate cleanup explicitly requested by the user: provide an exact-path manifest, wait for the user's separate approval of that exact list, and then remove only listed files while keeping the manifest. Without both the request and exact-list approval, delete nothing. Slides API edits that remove or replace elements within a presentation are content edits, not permission to delete project files.

**Latest direct reminder — 2026-12-22:** The user has reiterated countless times: never delete files except when they specifically tell us to delete them during an explicit cleanup. In particular, do not trash temporary Drive copies after API split-export validation. Retain all files during ordinary work. For a user-requested cleanup, share exact full paths first, wait for explicit approval of those paths, and delete only the approved files.

This includes zero-byte, failed, duplicate, temporary, and superseded files. Never use shell `rm`/`unlink`, Drive trash/delete, or overwrite as a troubleshooting step. Keep the file and include its exact path in a proposed manifest for a future explicitly requested cleanup. A manifest is not authorization; wait for separate approval of that exact list, then remove only its listed paths.

**User reaffirmation — 2026-12-22:** Never delete any local or Google Drive file unless the user explicitly requests a cleanup and separately approves the exact-path list after it is shared. A general task request or the preparation of a cleanup manifest is not deletion authorization. Preserve every file outside the specifically approved list.

**Direct user instruction reiterated — 2026-12-22:** Never delete any file unless the user specifically tells us to delete it during an explicit cleanup. First share the exact full-path list and wait for explicit approval; only the files on that approved list may be deleted. This applies to all local and Google Drive files.

**User's explicit reminder — 2026-12-22:** Never delete files unless the user specifically tells us to do so during an explicit cleanup. First share the exact full-path list and wait for explicit approval; then delete only those approved files.

**Verified root/Pilots inventory — Round 649:** Paginated Drive API listing showed exactly 16 presentations in the project root, one for each batch and titled WIP or accepted, plus administrative STATUS and Pilots. The six Round 644–646 Order 31 test/review decks initially misplaced there have all been moved to the existing Pilots folder. Each of the six file metadata records reports the Pilots folder as its parent. Temporary, review, partial, and test presentations belong only in Pilots; verify destination parents after every create, copy, upload, or move.

**Round 612 API access check (2026-12-18):** Live access remained available for canonical Batch 6 and Drive `Pilots`. Canonical outline/readback returned 208 slides at revision `aknElmsR-xyFoA`; a review copy was created in `Pilots`, edited only through revision-guarded Slides API updates, exported through Drive API, and materialized through the installed workspace receiver. Its six-page export rendered and was inspected at 120 dpi. No shell network download, `curl`, direct thumbnail URL fetch, or `/tmp` artifact was used.

## Mandatory acquisition rule (all batches)

**Correction recorded 2026-12-17:** This is an absolute rule for every slide,
source slide, thumbnail, presentation, and PDF: obtain bytes only through the
connected Google Slides/Drive APIs. Never download them from an API-returned
URL or any other URL with a browser, `curl`, `wget`, Python/network library, or
another direct downloader. Use the connector's supported API fetch/export and
inline-base64 or receiver flow, writing only inside this project workspace.
For large exports, split into contiguous temporary copies through Slides API,
then fetch every part through Drive API. Local rendering is allowed only after
API receipt. If API receipt fails, record the blocker and continue with work
that can be verified through the APIs; do not try another download route.

Read and edit slide content with the connected Google Slides API. Obtain every
presentation, PDF, source-slide, and thumbnail byte through the connected Google
Slides/Drive API workflow. Do not fetch API-returned URLs or use a browser,
`curl`, `wget`, Python URL client, or any other direct network downloader.
Materialize API responses only with the connector's supported inline-base64 or
receiver workflow, into the project workspace. If an export is too large, make
contiguous review copies with the Slides API and export/fetch each segment
through the APIs. Local parsing or rendering is allowed only after API receipt.
If the supported API workflow cannot provide bytes, record the limitation and
continue with API-verifiable work; never substitute a non-API download.

This rule applies to every batch and every slide, including source PDFs and
thumbnails, and supersedes any ambiguous wording in historical round notes.
Keep all received or generated files inside this project folder. See the
[API-only procedure below](#mandatory-rule-slide-and-pdf-bytes-come-through-the-api)
for the detailed receiver and large-export instructions.

## Mandatory rule: slide and PDF bytes come through the API

**Direct reminder — 2026-12-24:** Never download slides, PDFs, images, or source artifacts directly from Google Drive. Always obtain them through the connected Slides/Drive API and its supported receiver. Do not use URL downloads or another route.

Never download any slide deck, PDF, slide image, thumbnail, or source artifact outside the connected Google Slides/Drive API workflow. This rule is mandatory for every batch and every review pass. Do not use `curl` (or any shell/network downloader) or fetch a URL returned by an API. Use API reads/exports and the supported API inline-base64 or receiver workflow to save bytes inside the project workspace. For oversized artifacts, split the deck into contiguous Slides API copies, then export and receive each segment through Drive API. Only after API receipt may local rendering or parsing begin. If the API workflow fails, record the blocker and continue with work that can be verified through the API.

Always access slide content, thumbnails, and presentation/PDF bytes through the
connected Google Slides or Drive API tools. A `download_url`, `file_uri`,
thumbnail `contentUrl`, or other URL returned in an API response is only a
reference; never open it or pass it to a browser, `curl`, `wget`, `urllib`,
`urlretrieve`, or any other direct URL/network downloader. Use the connector's
API fetch/export operation and its supported inline-base64 or receiver workflow
to materialize bytes in the project workspace. If that API workflow cannot
materialize the artifact, do not fall back to the URL: record the limitation
and continue with API-verifiable work. For oversized artifacts, split the
presentation into contiguous temporary copies through the Slides API, then
export and fetch each part through the Drive API and reconcile it to the source
map. Local parsing and rendering are allowed only after API transfer.

This rule applies to every batch, every slide, and every PDF, including files
described in historical round notes. Historical mentions of an API export or
download mean the bytes were obtained through the connected API workflow; they
do not authorize fetching a returned URL directly.

This is an API-only acquisition requirement, not merely a ban on `curl`: never
download a slide deck, PDF, slide image, or thumbnail by any non-API route. Do
not use a browser, shell downloader, local Drive sync, or direct URL/network
client as a substitute. Source PDFs used for comparison must also have entered
the workspace through the connected Drive/Slides API workflow (or already be
documented as API-materialized project artifacts). For oversized PDFs, split
the presentation with Slides API copies, then export and receive every segment
through the APIs and reconcile each to the source map. Only after API receipt
may local tools parse, inspect, or render the bytes.

## Historical Batch 6 API checkpoint — 2026-12-18, Round 538

Live API access has recovered. Canonical deck remains 222 slides at `qXV7zTZ_72WgDQ`. Round 538–539 review copies were API-created, reduced to contiguous segments, exported/fetched through Drive API and materialized with the supported receiver in the workspace. Their outlines and page counts were verified; no thumbnail URL was opened and no canonical slide was changed. Both review copies were moved into `Pilots`. The project root was rechecked and contains exactly the 16 deliverable batches. See current rounds in `SLIDE_CONVERSION.md`.

**Historical access interruption — Round 537:** A prior outline call returned HTTP 401 `token_expired`; this no longer blocks live API work.

At Round 532, a fresh Slides API outline confirmed the canonical Batch 6 deck `1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg` remains at 222 slides and revision `qXV7zTZ_72WgDQ`; original endpoint `p54` is output 190. A fresh `get_slide` read returned its source text/geometry and 9 pt soundtrack structure unchanged. A LARGE `get_slide_thumbnail` returned 1600×1200 metadata, an internal `sediment://` pointer, and a `contentUrl`, but this session has no supported image-payload inspector for that pointer. Do not fetch `contentUrl` directly; API-returned URLs are not a permitted byte-acquisition path. Continue with API-verifiable source/build work or the documented API export/receiver workflow when image inspection is needed. Round 531 diagnostic remains seven slides only; the seven reveal renders passed, but the eight-slide endpoint render discrepancy is unresolved. No canonical slide mutation occurred.

Output 173 / source page 7 was rechecked with zoomed crops from retained Round 487 API-received current and source renders, then checked against the source PPTX page/media. Both source and current output show the white rectangular backing behind the Haskell/QuickCheck logo, and neither shows the previously alleged arrows. No logo or arrow repair is indicated. Exact order-7 event/chunk-to-output reconciliation remains open. See Round 535 runbook and live-map row 173.

**Round 537 historical access interruption:** A `get_presentation_outline` attempt returned HTTP 401 `token_expired`; Round 538 confirms live API access has recovered. Do not treat this historical interruption as the current status.

Round 537 inspected the API-received source PPTX text shape: it has eight paragraphs (PBT explanation, framework lead, five language examples, and “... and many more”). The 12 Keynote chunks interleave text with image events; they are not paragraph numbers and do not automatically imply 12 static slides. Exact chunk-to-visible-text deltas remain open. Continue local source-side audits meanwhile; do not use URL downloads.

## Historical API checkpoint — 2026-12-17, Round 530

Fresh Slides API read of canonical `CS408 Batch 6 - WIP - needs fixes` (`1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg`) at revision `qXV7zTZ_72WgDQ` returns 222 slides. Canonical slide order around the affected region is p49–p53 at outputs 171–175, seven `SLIDES_API11269375_*` clones at 176–182, six `SLIDES_API2012033890_*` clones at 183–188, `SLIDES_API532800061_0` at 189, original endpoint p54 at 190, then another clone cluster beginning at 191. The 201-row source map is pre-clone and must not be treated as current output indexing after 175; its source page 10 endpoint p54 now sits at 190. Preserve all diagnostic slides. No acceptance, rename, cleanup, or further canonical sequence mutation is authorized by this checkpoint.

Round 529 copy `1ut1fj6xH9m_8ojUNkO2PADr9a97oJJZd31Cl3mTtEOA` used revision-guarded Slides API edits to replace imported order-10 shafts with native lines ending in `FILL_ARROW`. Its fresh 8-page Drive API PDF (80,695 bytes; SHA256 `7a46e38d2de7f114c94f7a709fc6e403147b83317c64e40e162091f88646af84`) was received through the documented receiver and all pages were inspected: seven reveal states show correct cumulative arrows and check/X progression. In the 8-page export, endpoint `p54` appeared to have overlapping Key Idea text. Round 530 isolated `p54` alone in a fresh API copy; its one-page API PDF (60,761 bytes, SHA256 `86bfa2785932124972052d943fc7b3dc6bf6c07adb5967508ffd7caa43f043cf`) renders the text readable, indicating a context-dependent rendering discrepancy that remains open. Round 531 confirms a clean seven-reveal-only PDF (76,645 bytes, SHA256 `659c5432c228bbd810e7d6ff4d0d36d646735b174acdd8a930187a7f68af6081a`) with all seven cumulative states visually inspected; a reveal slide’s Notes API readback retains `Soundtrack:`, `=====`, original note suffix, and 9 pt. A fresh duplicate `p54` as page 8 still overlaps in the 8-page export. Keep the sequence staged pending this page-8-context rendering issue and exact source-frame comparison. Canonical was not edited. The previous Round 526 isolated seven-state arrow experiment failed visual verification: fresh API PDF showed green shafts without arrowheads. The accidental test triangle was removed and the title underline restored through Slides API; fresh API readback confirmed both. This is the current observed blocker for order 10. Continue work through connected APIs, including all slide/PDF/source-byte acquisition; never fetch an API-returned URL or use a direct downloader. Keep received files inside the project workspace. Batch 6 remains WIP and is not almost done; full visual/source reconciliation, notes/order/package audits, and independent review remain open.

## Historical Batch 6 API checkpoint — 2026-12-17, Round 525

Canonical Batch 6 remains 201 slides at `1VwUT2Cw55RuBA`, revision `1VwUT2Cw55RuBA`. Separate Round 524 copy `1AG7cSo4WBsVk7pDTRO5k-n8k1fLDsWY3MAgZGEcm3dI` holds the seven order-10 reveal states followed by the intact endpoint. The fresh outline confirms order; API notes readback confirms distinct Soundtrack scripts, `=====`, and 9 pt; the fresh eight-page API PDF (80,636 bytes, SHA256 `a97eaceeac2188d6846e6183b43f9c07761ec574a104b5e1fae1e8e477574dca`) was received through the documented receiver and all seven reveal pages were visually inspected. Staging is not integrated. Continue source/build reconciliation before a guarded canonical update. Batch 6 full-deck work remains open. All bytes came through the APIs; no files were deleted.

## Historical Batch 6 API checkpoint — 2026-12-17, Round 513

Fresh Slides API confirms canonical Batch 6 remains 201 slides at revision `1VwUT2Cw55RuBA`; it has not been edited. Round 503 contiguous 20-slide PDF/render rejected the staged order-9 attempts. Round 504 diagnostic copy has 22 slides. Round 507’s two-slide PDF confirmed an earlier Key Idea candidate was missing the card/text. The Round 508 staging copy was repaired with revision-guarded Slides API edits: duplicate text fragments were cleared, and the candidate now reads `Key idea: Use one oracle to test many inputs.` A fresh Round 512 and 513 each rendered a fresh two-slide copy with the Key Idea state followed by intact `p54`; Round 513 PDF is 62,678 bytes, SHA256 `5738943504a6575df74b89124e7cd5bea9ae129ffaa47f32270d0b31470610a5`, received through the documented API receiver and inspected at 120 dpi. Candidate text fits inside the blue card and the code frame is absent. Round 513 also duplicated the candidate inside a diagnostic build copy. The seven-event source build is still not fully reconstructed; prior geometry mapping is a locator only. Notes readback confirms the candidate’s state-specific narration, 9 pt, and `=====`. This is a staging-only proof; canonical sequence remains unrepaired and Batch 6 is WIP. Round 509 was a separate review copy trimmed to `p54` only; its failed duplicate request did not affect the Round 508 staging copy. Continue all artifact acquisition through connected Slides/Drive APIs only.

**Round 503–513 export and visual QA:** Full 210-slide reference materialization failed, but the contiguous 20-slide API copy rendered and rejected order 9. Round 504’s three-slide render rejected the Key Idea/arrow states. Round 507’s fresh two-slide API render confirmed the candidate lacked the Key Idea card/text while the endpoint remained intact. Round 509’s new copy was accidentally reduced to only `p54`; the candidate object was absent, and Slides API rejected a duplicate request against that missing ID without a mutation. Do not use that one-slide copy for further edits. Round 512 confirms a separate corrected two-slide candidate and endpoint pair; full source/build reconciliation and integration remain open. All artifact bytes remain API-only.

**Round 502 temporary reveal pilot:** API copy `1O_vh573WXiRwb9bs4wMLEeU-W8yc945xatOH_ZT0Bvc` was made from the 201-slide canonical to test order-9 states; do not treat this as a deliverable or remove it outside approved cleanup. Its 209-page earlier state and 7,244,564-byte PDF (SHA256 `45df380a0f84390495b5915226bfb346e5341549174c63ee62e8292139dd9400`) were visually rejected due to premature Question/Answer and endpoint content in intermediate frames. The copy was subsequently edited through Slides API and now has 210 slides at revision `OJ91zrf4ECP4Kw`. The current edited region was inspected from a 20-slide review copy in Round 503; the attempts remain invalid. Canonical remained unchanged.

**Round 502 temporary reveal pilot:** API copy `1O_vh573WXiRwb9bs4wMLEeU-W8yc945xatOH_ZT0Bvc` was made from the 201-slide canonical to test order-9 states; do not treat this as a deliverable or remove it outside approved cleanup. Slides API copy has 209 pages and contains four duplicate attempts at outputs 175–178; current 120 dpi render shows the first state has premature Question/Answer, intermediate metrics states do not match plan, and the sequence is invalid. A fresh API PDF export/fetch was 7,244,564 bytes, SHA256 `45df380a0f84390495b5915226bfb346e5341549174c63ee62e8292139dd9400`, received through the supported base64 receiver and locally rendered. Canonical remained unchanged. Further copy writes encountered the Slides project write-per-minute 429; retry in a later ordinary work round with fresh revision reads and a reduced request count. See [Round 502](SLIDE_CONVERSION.md#round-502--isolated-sequence-pilot-and-render-qa).

Fresh Slides API still shows the canonical Batch 6 deck at 201 slides/revision `1VwUT2Cw55RuBA`. API copies were used to review outputs 160–179 and 180–181; segment PDFs were exported/fetched through Drive API and received through the supported inline-base64 receiver, then rendered and individually inspected at 120 dpi. Output 169 matches selected source page 9, and output 181 matches selected source page 14; suspected overflow findings are withdrawn. The canonical deck was unchanged. Outputs 160–181 have focused visual review only; full-deck/independent/order/package reviews remain open. Keep temporary copies pending explicitly approved cleanup.

**Round 499 review-copy record:** Temporary copy `1x2cl1_BHWmN1s0Bg0ZmFb_Wjv6aQhxpo0uysdrchUrY` was trimmed through revision-guarded Slides API updates to exactly outputs 175–176 (`p53`,`p54`), then checked by fresh outline at revision `mNmboO7dX_OR-Q`. Its 2-page PDF was exported/fetched through Drive API and received at `out/.build/wip-batch-06/round499-segment175-176/presentation.pdf` (76,352 bytes, SHA256 `7302d438126044a969225fd87770fd39ec23899180fa9d072f9718dff10f0aa1`); 120 dpi renders are saved in the same workspace directory. This Drive copy is preserved; do not trash it except through a later explicit cleanup manifest and approval. The canonical deck was not modified.

### Superseded Round 497 API checkpoint

Fresh Slides API confirms the canonical WIP remains at 201 slides/revision `1VwUT2Cw55RuBA`. Fresh Drive API export/fetch returned 7,208,208 bytes, SHA256 `d01c2d17e1f13beebfb2d8476bf830e018f8eb86689686ec7a5016a2aa802762`—identical to the stale Round 493 PDF. The API inline-base64 receiver materialized it within `out/.build/wip-batch-06/round497-current-api-render/`; renderer produced 107 of 201 PNGs before failing. Do not use this export to verify post-Round493 edits. Thumbnail API calls still return opaque internal pointers here; do not fetch `contentUrl`. No slide mutation occurred. Output 175's source page field is corrected to 9 from the Round 479 source/event audit, matching output 176/page 10. See [Round 497](SLIDE_CONVERSION.md#current-checkpoint--2026-12-17-batch-6-round-497-americaindianaindianapolis).

Fresh Slides API confirms the same deck has 201 ordered slides at revision `1VwUT2Cw55RuBA`; live IDs/positions match the map. Outputs 186–188 are baseline, Question-only, Question+Answer; 103–104 are unrelated Mutation Testing slides. Round 498 supersedes the earlier output-181 Answer-fit concern: the focused API segment matches selected source page 14. Output 185's flagged code underline matches exact selected source page 18 and is source-native. Output 187's transform repair remains visually unverified because PDF export is stale. Round 496 confirms outputs 191/192 are source-backed Randomized Testing orders 25/26, with API-readback notes (Soundtrack, separator, retained originals, 9 pt) and text boxes in bounds. The saved stale export render of output 192 is legible but differs from source title/prompt layout and effective code size; source-matched repair remains open. The page map for outputs 174–176 is 8, 9, and 10; Round 497 corrected row 175's prior page-10 field using the source/event audit. Other open items at that historical Round 497 snapshot: output 173 sequence mapping, output 195 recap expansion, progressive orders 9/10, whole-deck source/build and independent visual review, and notes/order/package checks. Batch 6 is WIP and not close to acceptance. See [Round 497](SLIDE_CONVERSION.md#current-checkpoint--2026-12-17-batch-6-round-497-americaindianaindianapolis), [Round 496](SLIDE_CONVERSION.md#round-496--output-191192-api-sequence-and-map-attribution), [plan](../PLAN.md), and [live map](final-batches/batch-06-wip-source-map.csv).

The API-only acquisition requirement is categorical: do not download slide, PDF, thumbnail, or source bytes from API-returned URLs using any tool, including browsers, shell commands, Python URL clients, or other direct network clients. Use connected Slides/Drive API fetch/export plus its supported inline-base64/receiver workflow. If an artifact is too large, split it into contiguous temporary Slides API copies and API-fetch every segment. Local render/parse is allowed only after API receipt. Never use `curl` as the downloader (and do not substitute another downloader). Keep received and temporary files inside the project workspace.

### Superseded Round 480 checkpoint

Fresh Slides API readback confirms `CS408 Batch 6 - WIP - needs fixes` has 201 slides at revision `aCn-wLlfbFcjIg`; native order and all 201 map IDs/positions match. The current PDF was fetched through the connected Drive API and materialized with the supported receiver: 201 pages, 7,208,204 bytes, SHA256 `fc1c982d135b7f362c44ffe72a7affd199fa6b13fd907b5759b2830e3ae25794`. Round 480 overview-screened all pages, and individually compared outputs 7–13 to selected source pages. A full API notes read confirms 197 substantive bodies have Soundtrack, `=====`, and 9 pt runs; only administrative outputs 1, 3, 166, 167 are blank. Outputs 175–179 map to randomized pages/orders 9–12; orders 9 and 10 still require cumulative states after exact event/object reconciliation. The earlier guarded duplication attempt returned project-wide 429 and committed no copies. Outputs 80–136 remain duplicate/incomplete diagnostics; 143–149 recovery roles and output 151 geometry remain open. Full-size/source review, independent pass, package/order checks and acceptance are not complete. See [Round 480 runbook](SLIDE_CONVERSION.md#round-480--full-deck-visual-overview-and-notes-structure-audit), [plan](../PLAN.md), and [201-row live map](final-batches/batch-06-wip-source-map.csv).

Round 458 read the live speaker notes for outputs 55–66 through `get_presentation`/`get_slide`: all 12 have distinct state-specific soundtracks, retain their original note suffix after `=====`, and use explicit 9 pt text. Outputs 61–65 retain blank/whitespace suffixes exactly as API readback returned them. Evidence is in the [notes ledger](final-batches/batch-06-round458-outputs055-066-notes-review.csv).

**Round 460:** Full `get_presentation` API readback audited all 200 notes pages at revision `cROGSKVEPdhBVA`. All 195 nonempty bodies had Soundtrack, `=====`, and 9 pt text. Output 2’s course opener was the only substantive slide with empty notes; added its soundtrack using a revision-guarded Slides API request and verified the original whitespace suffix at 9 pt. Full re-audit at revision `vKjRTY_YJjz67g` leaves only administrative outputs 1, 3, 166 and 167 blank. The 200-row source map is refreshed to `vKjRTY_YJjz67g`. This does not complete Batch 6 acceptance.

The preceding checkpoint recorded an earlier revision; see the current Round 461 status above. No slide or file was deleted or renamed during Round 461.

### Historical API checkpoint — Round 429 (superseded)

The live native WIP is still 185 slides at revision `yjyhbsT9X2-_PA`; no live Slides API edits occurred in Round 428 or Round 429. The fresh full-deck PDF remains the Round 427 export: 185 pages, 7,167,710 bytes, SHA256 `b311b93e6766181e78e9fbb4edd50bfc6365c117b8f55d0973c664a54e9485bc`, at `out/.build/wip-batch-06/round427-all-label-reveals/presentation.pdf`. Round 429 visually reviewed outputs 39–61. Outputs 39–49 are legible/in bounds, but order-30 automatic drop-build and duplicate endpoint disposition remain open. Order-31 outputs 50–55 are mixed/invalid candidates; outputs 56–61 visually show the six correct post-paragraph events in order, and output 56 already includes the five-chunk paragraph endpoint plus Original panel before the first arrow. Mixed candidates 50–55 still precede the coherent run and need resolution. Round 428’s open defects persist: result/caption collisions on 12–14 and missing arrows on 27. The current 185-row map remains aligned to revision and 9 pt notes. Batch 6 remains WIP; batches 1–5 accepted and 7–16 WIP. No deletions/renames; `GOAL.md` unchanged. See the [Round 429 runbook](SLIDE_CONVERSION.md#current-checkpoint--2026-12-16-batch-6-round-429-americaindianaindianapolis), [plan](../PLAN.md), [current source map](final-batches/batch-06-wip-source-map.csv), and [Round 429 candidate review](final-batches/batch-06-round429-order31-candidate-review.csv).

### Historical checkpoint — 2026-12-16, Round 427 (superseded)

The live native WIP has 185 slides at revision `yjyhbsT9X2-_PA`. Rounds 426–427 source-matched the M2 label transform across outputs 58–61 and raised output 61's final code row within its frame. Fresh connected API export: 185 pages, 7,167,710 bytes, SHA256 `b311b93e6766181e78e9fbb4edd50bfc6365c117b8f55d0973c664a54e9485bc`, saved at `out/.build/wip-batch-06/round427-all-label-reveals/presentation.pdf`. Outputs 58–61 were visually reviewed at 120 dpi. All four labels match the source size, are legible and in bounds; the final code line is in-frame. A full API read of all 185 notes bodies found every text run explicitly set to 9 pt; the source map records this for all rows. The helper's Poppler step returned an error after producing complete export and pages; direct page count, size, checksum, and focus images were checked. The 185-row live map matches the current API revision. Batch 6 remains WIP pending full reconciliation, complete visual and independent reviews, notes/topic/order/package audit, and acceptance. Batches 1–5 accepted; 6–16 WIP. No deletions/renames; `GOAL.md` unchanged. See [Round 426/427 evidence](round420_checkpoint.md), [conversion runbook](SLIDE_CONVERSION.md), and [live map](final-batches/batch-06-wip-source-map.csv).

### Historical checkpoint — 2026-12-16, Round 425

Fresh Slides API readback confirms 185 slides at revision `C6tb_Q1PIkeaSQ`; the 185-row [source map](final-batches/batch-06-wip-source-map.csv) matches the live IDs/order. Fresh API export: 185 pages, 7,167,702 bytes, SHA256 `9ee96fc96be691083a6d994a9b575b62e9b950b5544163da1f8ca518745827df`. Outputs 56–61 were inspected at 120 dpi. Output 61 now has ten editable syntax-colored M2 code lines, separate line numbers, and a restored frame; its last line needs more bottom spacing. Output 59's dashed oval M1 frame was restored, and its code is legible. Output 58's M2 label was enlarged; exact source-size comparison is open. Batch 6 remains WIP pending full source/build reconciliation, 185-slide visual review, independent second pass, notes/order/package checks, and acceptance. Batches 1–5 accepted; 6–16 WIP. No deletion/rename; GOAL.md unchanged. See [Round 425 evidence](round420_checkpoint.md), [current runbook](SLIDE_CONVERSION.md#current-checkpoint--2026-12-16-batch-6-round-425-americaindianaindianapolis), and [live map](final-batches/batch-06-wip-source-map.csv).

### Historical Batch 6 API checkpoint — 2026-12-16, Round 420 (superseded)

The live native WIP has 185 slides at latest successful revision `fokwDjJa2uE1sQ`; the [185-row source map](final-batches/batch-06-wip-source-map.csv) matches live IDs and order. Six native copies at outputs 56–61 stage Order 31's six post-paragraph reveals. Round 420 export: 185 pages, 7,166,531 bytes. Round 421 added a new editable M2 code box, but the latest export (185 pages, 7,166,866 bytes, SHA256 `429527f90cc74398ca9ce74d0c4301198f4b44726e3c6a7d7622128a3d93e512`) still shows the text overlapping M1 and wrapping. A guarded transform correction failed with HTTP 429 and did not commit. Outputs 56–57 are visually clear; output 58 label is undersized, output 59 M1 panel incomplete, output 60 needs full-size review, and output 61 remains defective. Rebuild the text as measured native shapes and freshly export. See [Round 420/421 checkpoint](round420_checkpoint.md) and [detailed conversion log](SLIDE_CONVERSION.md#current-checkpoint--2026-12-16-batch-6-round-420-americaindianaindianapolis). Batches 1–5 accepted; 6–16 WIP. No deletion or rename; `GOAL.md` unchanged.

## Historical Batch 6 API checkpoint — 2026-12-16, Round 415

See the [current Round 416 checkpoint](SLIDE_CONVERSION.md#current-checkpoint--2026-12-16-batch-6-round-416-americaindiana). Live Batch 6 Slides API state is 179 slides at revision `pi_bZpeGbzDIXQ`; the 179-row [source map](final-batches/batch-06-wip-source-map.csv) matches API IDs/order. Order-31 outputs 66–71 are consecutive source-ordered reveal states with state-specific professor scripts; API readback confirms original note suffixes after `=====` and 9 pt runs. Fresh current PDF: 179 pages, 7,140,404 bytes, SHA256 `6b539c93f9d5ceb6e67ec0ea8c529f9771bfc66b1aa3ba5a4ffa5ff20f081c71`. Output 4’s repaired lower collage is source-like and has no opaque masks/clipping (lower art MAE 3.69/255; collage 7.29/255); editable text remains with renderer/font differences. Outputs 8 and 9’s detached closing-parenthesis objects were removed through guarded Slides API edits and verified in the fresh render. Focused evidence: [output 4](final-batches/batch-06-round416-output04-current-review.csv) and [outputs 8–9](final-batches/batch-06-round416-output08-09-current-review.csv). Source/build reconciliation, review of remaining 176 slides, independent pass, package checks, and acceptance remain open. Batches 1–5 accepted; 6–16 WIP. No deletion/rename; GOAL.md unchanged.

**Live STATUS update — Round 400:** The native Google Doc `STATUS` (ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`, native Docs MIME type, project-root parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`) was successfully updated in place. Verified connector schema: `insertText.location` and `updateTextStyle.range` take `tabId` directly; `deleteContentRange.range` also takes `tabId` directly. Do not pass `tabsCriteria` or put `tabId` inside `range`. A revision-guarded update replaced only the duplicated first live checkpoint paragraph at index 105–745, then applied Arial 8 pt to the document body. Readback confirms the Round 400 status, old live Round 397 paragraph removed, and historical archive retained. Document ID, title, tab `t.0`, latest revision, and project-root parent are verified. The archive still contains older duplicated status sections and an outdated prior Updated timestamp; only the current live block was refreshed.

Historical Round 400 checkpoint, superseded by Round 404: the native WIP then had 129 slides at revision `Uts_u86vHVQAg`. Current state and 170-row map are recorded above. Output 4’s source artwork repair and outputs 50–55’s paragraph endpoint/states remain previously verified; later Order 31 visual sequence remains open. See [Round 400 evidence](SLIDE_CONVERSION.md#batch-6-round-400-order-31-progressive-states) and [current source map](final-batches/batch-06-wip-source-map.csv).

## Historical Batch 6 API checkpoint — 2026-12-16, Round 384 (superseded by Round 388)

## Historical access checkpoint — Batch 6 Round 291, superseded by Round 308

**Historical Batch 6 API checkpoint — Round 291 (superseded):** The native [WIP](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) had 115 slides at revision `09a_o4bJ4uxGeg`; the current [116-row source map](final-batches/batch-06-wip-source-map.csv) records native IDs and positions. Round 291 downloaded a fresh 115-page API PDF (6,159,826 bytes, SHA256 `db10abc1259fcb03b0044d9095fba6322c77230bbf3d8809a97b8367d721ee50`) and inspected output 27 and outputs 56–61 at 120 dpi. Output 27's eight detached duplicate checkmark images were removed in Round 290; Round 291 replaced malformed editable emoji results with inset 18 pt T1/T2 PASS labels. The fresh render confirms all eight labels are legible within their panels. Output 27 still lacks two blue callouts; its source frame includes an extra baseline-failure row, so only isolated callout art should be added. Output 60's two source arrows are visibly present; the stale map entry is corrected. The six order-32 states match the decoded event order: baseline, M2 code, M2 label, reset, M3 code, M3 label. See the [source map](final-batches/batch-06-wip-source-map.csv), [source crosswalk](final-batches/batch-06-source-keynote-crosswalk.csv), [24–28 visual ledger](final-batches/batch-06-round202-outputs024-028-visual-review.csv), and [Round 291 order-32 visual ledger](final-batches/batch-06-round291-outputs056-061-order32-review.csv). Preserve recovery material; do not delete outside explicit cleanup. Never run the stale map refresh script. Full source/build reconciliation, independent pass, notes/order/package audits, and acceptance remain open.

The Round 195 export was screened at 120 dpi for outputs 65–69; output 69's final line is close to but inside the slide edge; ledger `final-batches/batch-06-round195-outputs065-069-review.csv`. Round 196 reviewed 82–92. Round 197 reviewed 93–106, repairing output 95 and comparing the dense layouts to exact source pages. The latest full export and focused renders are in `out/.build/wip-batch-06/round197-output95-verify/`. These are visual screens; source/build reconciliation remains open.

**Historical Batch 6 Rounds 198–210 focused update (superseded):** The live WIP then had 106 slides at revision `P0oOYD_5lhfq5A`. Outputs 17–21 and 23 were visually reviewed against Keynote renders; output 19 retains dense question-card overlaps also present in its source. Output 20 matches order 16's two-panel frame; 21 and 23 match orders 17 and 19. At that checkpoint, output 22 still rendered four panels, and outputs 53–58 had not yet been fully compared. Round 213 resolved output 22; Round 214 is current. Outputs 59–64 remain retained diagnostics.

**Batch 6 output 7 build expansion:** The native WIP at [Drive](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) is now revision `c4UpHhf5p4hLzg`, with 72 slides. Outputs 7–9 are cumulative states for Keynote order 11 (baseline, +M1, +M1+M2); the complete selected Fall PDF page 6 remains output 10. Fresh API PDF: 72 pages, 3,671,431 bytes, SHA256 `3ebcc01dc65a3e50028dd2e5a024364b2624bc6d4756f1d5056373b8ab7cbb12`. Each of outputs 7–10 was visually inspected at 120 dpi, and fresh native order readback confirms 9 pt note objects on all 72 slides. The updated 72-row [source map](final-batches/batch-06-wip-source-map.csv) and Round 83 review ledger preserve evidence. Remaining source/build reconciliation, page reviews, independent pass, package audit, and acceptance are open.

**File retention:** During ordinary work, do not delete project files, including temporary, failed, or superseded artifacts. File removal belongs only to a separate, explicitly requested cleanup: first prepare and share an exact-path manifest, then wait for separate approval before removing only the listed files. Preserve the manifest and verify the approved cleanup. Refer to [MANUALLYCONVERT.md](../MANUALLYCONVERT.md#temporary-render-and-export-files).

**Batch 6 Round 84:** Native WIP revision `h2_xN1melLrVyw`, 75 slides. Outputs 11–13 expand Keynote order 12 into prompt/test inputs, M1+M2 results, and M3 results; output 14 retains the full Fall page. Fresh API PDF: 75 pages, 3,695,775 bytes, SHA256 `1897f626355b9cff8aa2cc2b4ac727a1fa23f4bd1e3061a42bc839324fe13e87`. Outputs 7–14 were inspected at 120 dpi, with no new clipping; native metadata confirms 75 note objects. The 75-row [source map](final-batches/batch-06-wip-source-map.csv) and [Round 83/84 ledger](final-batches/batch-06-round83-output07-09-build-expansion-review.csv) describe the current order. Full batch review and acceptance remain open.

All 16 batch decks are present in Google Drive. **Batch 1 Pass 2 is complete**: [CS408 Batch 1 - accepted - 272 slides (Round 57) - Pass 2](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit) is the same native Drive file and project-root parent, at revision `YDEkCIYxF9ajtQ`. All 272 pages were checked for text clipping/overflow, collisions, off-slide content, and abnormal fonts; source-layout cutoff in outputs 199–203 and source-matched prompt/code adjacency on output 204 are recorded. The user-owned output 29 topic list remains unchanged. All 238 instructional slides have longer professor-ready soundtracks with useful examples/context, with original notes preserved below `=====`; API readback confirms every note run is 9 pt and each original suffix is exact. Its fresh 272-page API PDF is 8,082,445 bytes, SHA256 `d85368b7495daed5508979984c3eea56d419e784ee0cb8bd85f5a7e9ef33ccd1`; all current pages are pixel-identical to reviewed renders.

**Batch 2 Pass 2 is complete:** [CS408 Batch 2 - accepted - 356 slides (Round 447) - Pass 2](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) is the same native Drive file, at Slides API revision `BK-Rc4m4MO6rdw`, with 356 slides. All 354 instructional slides have natural professor-ready soundtracks (35–81 words; 49 average), and the two administrative dividers remain blank. Original notes are preserved below `=====`, and fresh API readback verifies each note run is 9 pt with an exact original suffix. The fresh API PDF is 356 pages, 8,880,202 bytes, SHA256 `ee2f3c0023832766ac9e12212947034c3cb191ef5341fec2ee1a7573735fb3a7`; every page is pixel-identical to the previously fully reviewed render. Batch 3 Pass 2 is complete. Current sequencing is Batch 6 active, with Batches 1–5 accepted and 7–16 WIP; the current cleanup state is at the top-level [README status](../../README.md#current-project-status). The procedure is documented in [PASS2.md](../PASS2.md). The exact-path cleanup manifest (final-batches/cleanup-candidate-file-paths-2026-12-13.txt) listed 708 workspace files; after user authorization all were deleted and verified absent. That earlier manifest remains preserved. See the [note ledger](final-batches/batch-02-pass2-speaker-notes.csv) and [acceptance follow-up](final-batches/batch-02-acceptance.md#batch-2-pass-2-follow-up-2026-12-12).

Batch 5 [CS408 Batch 5 - accepted - 265 slides (Round 67)](https://docs.google.com/presentation/d/1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo/edit) retains its native file ID and project-root parent at revision `qXGxanXmPiZ0Sw`. Fresh post-rename Slides API readback confirms 265 unique native slides in exact [source-map](final-batches/batch-05-wip-source-map.csv) order. The 265-page API PDF is 4,151,192 bytes, SHA256 `05e9812facd870c6d59ef1432c29f6177daf9bccb7e969e018b08958cd6449e4`; all current renders match the reviewed Round 49 images. All slides have one explicit 9 pt note run and pass the 14-part API export package checks.

The 65 ordered pages from the authoritative Fall Logic Coverage PDF are each individually source-checked and represented in outputs 2–66; five footer-art repairs passed targeted rechecks. Exact Fall Keynote event IDs remain unavailable metadata. The full authoritative PDF supplies every rendered source frame, following the accepted Batch 4 source disposition. See the [acceptance record](final-batches/batch-05-acceptance.md), [Round 67 source/build ledger](final-batches/batch-05-round67-logic-coverage-source-disposition.csv), [Round 50 independent build-state second pass](final-batches/batch-05-round50-independent-build-state-second-pass.csv), and [Round 66 package ledger](final-batches/batch-05-round66-api-package-validation.csv). The next batch is 6.

**Historical Batch 6 checkpoint — Round 211 (superseded):** The WIP then had 106 ordered slides at revision `aVd0kNVlGCNYLw`. Its 106-page Round 211 PDF was 6,505,921 bytes, SHA256 `258e28b46bf3f8ebb412fd7086d9c825cbeffd7a568ff7d3d6330580d600e01e`. Later Round 212 confirmed outputs 53–58 as six focused state passes, and Round 213 repaired output 22. Current status and export details are at the top of this file. Outputs 59–64 remain retained diagnostics; outputs 24, 25, and 27 still have layout defects. Source/build reconciliation, full-deck review, independent pass, package/order/notes audits, and acceptance remain open.

The current usage percentages are unavailable; the approved usage reader timed out while reading Codex `/status` at 17:42 EST.

**Historical access snapshot (superseded by the current checkpoint above):** The older Round 40 audit left five footer regions unresolved. Round 43 later replaced those regions with transparent source-derived artwork and recorded individual source comparisons as passing; the current deck remains pixel-identical to the Round 46 render for all five slides. The Round 40 and Round 41 ledgers are historical records, not current open defects.

The 2026-12-11 user-approved cleanup is complete: all 7,157 exact manifest paths (2,070,643,401 bytes) were deleted and verified absent. Counts and bytes for survivors under the three approved roots are 11,525 files / 3,993,653,571 bytes; the sorted workspace-relative survivor path hash matches the recorded pre-delete SHA256 `fb33175e460b7f4a4a19281e03b820591f60dcb871bf8d4b6d23bbcebea47758`. Deletion actions were restricted to manifest paths. The [manifest](final-batches/cleanup-candidate-file-paths-2026-12-11.txt) and [ledger](final-batches/cleanup-candidate-ledger-2026-12-11.csv) remain preserved. No source assets or Drive decks were removed. Workspace-local scratch and temporary files stay under `/home/antoniob/git/cs408`; do not create files in `/tmp`.

`GOAL.md` remains unchanged as instructed; its “Current starting point” is the original baseline. This access checkpoint, the [project plan](../PLAN.md), the top-level [README status](../../README.md#current-project-status), and live STATUS Doc carry the current batch state. Keep them synchronized after milestones and about hourly during sustained work.

**Historical Batch 5 API edit record (Rounds 41–43; superseded):** The Round 41 opaque strips were replaced in Round 43 with transparent source-derived footer art. The focused Round 43 ledger records all five source comparisons passing; Round 49 confirms their renders are unchanged since the prior full-deck export.

## Verified 16-batch Drive inventory (2026-12-31 checkpoint)

| Batch | Status | Current Drive title |
| --- | --- | --- |
| 1 | Accepted; Pass 2 complete | [CS408 Batch 1 - accepted - 272 slides (Round 57) - Pass 2](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit) |
| 2 | Accepted; Pass 2 complete | [CS408 Batch 2 - accepted - 356 slides (Round 447) - Pass 2](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) |
| 3 | Accepted; Pass 2 complete | [CS408 Batch 3 - accepted - 313 slides (Round 312) - Pass 2](https://docs.google.com/presentation/d/1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc/edit) |
| 4 | Accepted | [CS408 Batch 4 - accepted - 44 slides (Round 09)](https://docs.google.com/presentation/d/100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw/edit) |
| 5 | Accepted | [CS408 Batch 5 - accepted - 265 slides (Round 67)](https://docs.google.com/presentation/d/1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo/edit) |
| 6 | WIP | [CS408 Batch 6 - WIP - needs fixes](https://docs.google.com/presentation/d/1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg/edit) |
| 7 | WIP | [CS408 Batch 7 - WIP - needs fixes](https://docs.google.com/presentation/d/1HWONO0pooy4ZgOXLIstDoss-Kxiu1I39ozwPN_tH-Mk/edit) |
| 8 | WIP | [CS408 Batch 8 - WIP - needs fixes](https://docs.google.com/presentation/d/1SXki_pu8qxzkIrohwP0hmHBwB0_4O7VYAZwFdKUJubU/edit) |
| 9 | WIP | [CS408 Batch 9 - WIP - needs fixes](https://docs.google.com/presentation/d/1E-tf3qutPi6mxBiPqha6leKDdgQZauwx61vm-ozWxL4/edit) |
| 10 | WIP | [CS408 Batch 10 - WIP - needs fixes](https://docs.google.com/presentation/d/1A_ySjjHfvYIJ6gx45em5ZTgorS7Rpsjy6D4iJW_dKZk/edit) |
| 11 | WIP | [CS408 Batch 11 - WIP - needs fixes](https://docs.google.com/presentation/d/1z-yMXZCX412gH_8XV3KQjBcnvYd-eXG1U4SuO47LV-E/edit) |
| 12 | WIP | [CS408 Batch 12 - WIP - needs fixes](https://docs.google.com/presentation/d/1zOrdAmY3bE2WkXPBhwJwmOQNtXE3JjDOLGywuh3lT88/edit) |
| 13 | WIP | [CS408 Batch 13 - WIP - needs fixes](https://docs.google.com/presentation/d/18rkJUkM95sdPETQ5lVrA7Ptl3WUiIuDpylvMxd4n3DI/edit) |
| 14 | WIP | [CS408 Batch 14 - WIP - needs fixes](https://docs.google.com/presentation/d/1npHk2O4XeqxtWTQQrV5vgfFA3wRT2Cts0peRoGroh0I/edit) |
| 15 | WIP | [CS408 Batch 15 - WIP - needs fixes](https://docs.google.com/presentation/d/1GEy7wZRv2MbUB6UUTo7ZaQ5H64k7HegRGsTTY4OcftE/edit) |
| 16 | WIP | [CS408 Batch 16 - WIP - needs fixes](https://docs.google.com/presentation/d/1X-vGsIWGwMJJOCBFvmjSAuiJAw_Ez0MyJaeJll9X1cc/edit) |

The same project root also contains the [STATUS Google Doc](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit) and the [Pilots folder](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj).

All presentation reads, edits, exports, downloads, thumbnails, and metadata changes use connected Drive/Slides APIs. Never use curl or a shell/network downloader. If an export is too large, split it through API-created temporary copies and reconcile each range to the source map.

**Historical staging details — 2026-12-06 20:45 EST (superseded by the API inventory above):** All 16 batch decks are in the shared Drive root. At this checkpoint Batches 1–2 were accepted and Batches 3–16 remained WIP. [Batch 15](https://docs.google.com/presentation/d/1GEy7wZRv2MbUB6UUTo7ZaQ5H64k7HegRGsTTY4OcftE/edit) has 130 slides at Slides API revision `qK5wPGIWwTQS8A`; its full contact-sheet screen logged 78 visible findings. [Batch 16](https://docs.google.com/presentation/d/1X-vGsIWGwMJJOCBFvmjSAuiJAw_Ez0MyJaeJll9X1cc/edit) has 83 slides at Slides API revision `rTo-xEBAkQpMNA`; its 80 dpi contact-sheet screen logged 27 visible findings. Both remain unaccepted WIP drafts. The current sequence is summarized above.

**Historical access checkpoint — 2026-12-06 20:45 EST (superseded by the API readback above):** Batch 1 and Batch 2 are accepted. Batch 3 remains WIP with 239 slides at Slides API revision _uGPWaXlLkDk0Q; Round180 closed output203 / source page26 / Keynote order29. Batches4–16 are staged in the shared Drive root as WIP. Batch4 (100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw): 44 slides, revision DucXFQog1UeyhA, 9 pt notes on every slide, fresh 44-page API PDF (2,234,314 bytes; SHA256 13ac1862c9352828adadca70e9babdc1797e15f03c1f0880d0532e4e8ef74817). Batch 5 (1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo): 116 slides, revision ZPJdtk-sMNKQSQ, 9 pt notes on every slide, fresh 116-page API PDF (3,738,442 bytes; SHA256 c4a8706a9f6a3706dcf6c0500d2310809f98ba77db051bcf12559a8b0faef827). Batch6 (1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg): 69 slides, revision JqRC3C52HV6E4Q, 9 pt notes on every slide, fresh 69-page API PDF (3,685,035 bytes; SHA256 a77bb369f13d5e4733162ac745272cbc75de2f68ce94f0001ffb8ed31108b05c). Batch7 (1HWONO0pooy4ZgOXLIstDoss-Kxiu1I39ozwPN_tH-Mk): 93 slides, revision Z3FVsn9AfKu9ow, 9 pt notes on every slide, fresh 93-page API PDF (4,769,908 bytes; SHA256 6f7f8ede152458173aab21b75baa875410a4a4df89f079f3f3e4277c32aa72b3). Batch8 (1SXki_pu8qxzkIrohwP0hmHBwB0_4O7VYAZwFdKUJubU): 146 ordered slides, second divider at output30, 13,074 page elements, 9 pt notes on all slides, revision I_0ERPZEUzziSg, and fresh 146-page API PDF (4,509,824 bytes; SHA256 4b6c0fd9f2e91bc9a0e7bafb64587043a833960f1ff355b52cc3f4e020155a36). The 146-row source map is out/combined/final-batches/batch-08-wip-source-map.csv; sampled pages 1, 2, 30, 31 and 146 were checked. Batch9 (1E-tf3qutPi6mxBiPqha6leKDdgQZauwx61vm-ozWxL4): 34 ordered slides, 402 page elements, 9 pt notes on all slides, revision VlOvXymszG0uqA, and fresh 34-page API PDF (1,849,621 bytes; SHA256 e2cd9a87fdd3b6773ec1f248520ab352069eb0aa48fe27919a9e8b2a24f1ae36). Its 34-row map is out/combined/final-batches/batch-09-wip-source-map.csv; pages 1, 2 and 34 were visually checked. Batch10 (1A_ySjjHfvYIJ6gx45em5ZTgorS7Rpsjy6D4iJW_dKZk): 120 ordered slides, dividers at outputs1 and49, 6,843 page elements, 9 pt notes on all slides, revision d6VEMSrUuGUdrA, and fresh 120-page API PDF (2,639,916 bytes; SHA256 f0f16913f5f6c122e4db648451097321783d0755464aa19854546ee90c44e7c0). Its 120-row map is out/combined/final-batches/batch-10-wip-source-map.csv; pages 1, 49, 50 and 120 were sampled, with page120 compared to source. Batch11 (1z-yMXZCX412gH_8XV3KQjBcnvYd-eXG1U4SuO47LV-E): 43 ordered slides, 1,446 page elements, 9 pt notes on all slides, revision 1o-kJ2NTd4ByKw, and fresh 43-page API PDF (7,702,353 bytes; SHA256 9982df0f7d00b348c5756c17b899ccd2fcdbf4d80c577e71082b45b3416d6dcc). Its 43-row map is out/combined/final-batches/batch-11-wip-source-map.csv. Sample pages 1, 2 and 43; output43 has right-edge text clipping versus exact source page42, recorded for later repair. Batches3–16 remain WIP. Batch13 (18rkJUkM95sdPETQ5lVrA7Ptl3WUiIuDpylvMxd4n3DI) is a 155-slide native Google Slides baseline at revision NgmcOuXsXCQXsQ. API readback confirms 155 note objects, all 9 pt, with 44 populated source notes. The 155-page API render is 8,014,976 bytes, SHA256 91a1560a1eea5443f85e5e4e9038b029274058ed6235cfc1170033a1f554803d; the complete contact-sheet screen logged 93 visible findings. It remains WIP. All 16 are staged; Batches3–16 remain WIP. After Batch3 acceptance, repair staged batches numerically from Batch4. Use connected Drive/Slides APIs for all slide reads, edits, exports and downloads; no curl. GOAL.md remains unchanged.

**Historical sequencing note — 2026-12-06 20:45 EST (current sequence is summarized above):** Batch14 is staged as [CS408 Batch 14 - WIP - needs fixes](https://docs.google.com/presentation/d/1npHk2O4XeqxtWTQQrV5vgfFA3wRT2Cts0peRoGroh0I/edit): 119 positions (116 source slides + 3 dividers), Slides API revision QI9dMYTMWAlLLQ, and 9 pt notes on all 119 slides. The fresh 119-page API PDF is 4,160,393 bytes (SHA256 ab23467cb9a17fbdb71c58f72027a8ab8032b60f9cdd50fd99925acbe749ddbd). All 119 pages were screened across six 80 dpi contact sheets; 28 visible findings are recorded in [the Batch 14 visual review](final-batches/batch-14-wip-visual-review.csv). Build expansion, source comparisons, repairs, and detailed acceptance review remain open. Staging all 16 WIPs is complete; resume Batch3 acceptance review next. Keep every unaccepted deck labeled WIP. After Batch3 acceptance, repair batches numerically from Batch4 and double-check every slide before acceptance and rename. Batch11 output43 has a documented right-edge clipping issue.

## Historical upload and operation records (dated evidence; current inventory is above)

The entries below document their original staging or repair checkpoints. Their WIP labels, sample coverage, next-batch directions, revision IDs, and local scratch paths are historical snapshots; use the current inventory and acceptance records above for present status. Batch 5, for example, was staged under the same Drive ID and later accepted in place.

### Batch 11 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 11 - WIP - needs fixes](https://docs.google.com/presentation/d/1z-yMXZCX412gH_8XV3KQjBcnvYd-eXG1U4SuO47LV-E/edit) to the shared project root. It contains the editable divider plus all 42 pages of the selected Fall Test Oracles source. Slides API outline confirms 43 ordered slides; native readback confirms 1,446 page elements and one 9 pt speaker-notes run on every slide at revision `1o-kJ2NTd4ByKw`. Drive metadata confirms the shared project-root parent. The fresh API PDF has 43 pages, 7,702,353 bytes, SHA256 `9982df0f7d00b348c5756c17b899ccd2fcdbf4d80c577e71082b45b3416d6dcc`. Sample pages 1, 2 and 43 were inspected. Output43 / source page42 has right-edge text clipping in the WIP compared with the source; the map records this for repair after all drafts are staged. See the [43-row WIP map](final-batches/batch-11-wip-source-map.csv).

### Batch 10 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 10 - WIP - needs fixes](https://docs.google.com/presentation/d/1A_ySjjHfvYIJ6gx45em5ZTgorS7Rpsjy6D4iJW_dKZk/edit) to the shared project root. It contains the full 47-page Symbolic Execution source followed by all 71 pages of Concolic and Dynamic Symbolic Execution, each with an editable divider. Slides API outline confirms 120 ordered slides and dividers at outputs1 and49. Native readback confirms 6,843 page elements and one 9 pt notes run on every slide at revision `d6VEMSrUuGUdrA`; Drive metadata confirms the shared project-root parent. Fresh API PDF: 120 pages, 2,639,916 bytes, SHA256 `f0f16913f5f6c122e4db648451097321783d0755464aa19854546ee90c44e7c0`. Pages1,49,50 and120 were sampled; page120 was compared with the source page. This remains a WIP staging draft; full slide-by-slide review and acceptance are pending. See the [120-row WIP map](final-batches/batch-10-wip-source-map.csv).

### Batch 9 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 9 - WIP - needs fixes](https://docs.google.com/presentation/d/1E-tf3qutPi6mxBiPqha6leKDdgQZauwx61vm-ozWxL4/edit) to the shared project root. It contains the editable divider plus all 33 pages of the selected Fall Regression Testing source. Fresh Slides API outline confirms 34 ordered slides; native readback confirms 402 page elements and a single 9 pt speaker-notes run on each slide at revision `VlOvXymszG0uqA`. Drive metadata confirms the shared project-root parent. The fresh API PDF has 34 pages, 1,849,621 bytes, SHA256 `e2cd9a87fdd3b6773ec1f248520ab352069eb0aa48fe27919a9e8b2a24f1ae36`. The divider, first source page, and last page were inspected. This is WIP staging only; meaningful build-state expansion, full individual visual review, and acceptance remain pending. See the [34-row WIP map](final-batches/batch-09-wip-source-map.csv).

### Batch 8 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 8 - WIP - needs fixes](https://docs.google.com/presentation/d/1SXki_pu8qxzkIrohwP0hmHBwB0_4O7VYAZwFdKUJubU/edit) to the shared project root. The deck contains the complete 28-page Greybox Fuzzing source followed by the complete 116-page Fall Midterm 1 Review, each with an editable section divider. Fresh Slides API outline confirms 146 ordered slides with dividers at outputs 1 and 30. Native readback confirms 13,074 page elements and one 9 pt speaker-notes run on each slide at revision `I_0ERPZEUzziSg`; Drive metadata confirms the shared project-root parent. The fresh API PDF has 146 pages, 4,509,824 bytes, SHA256 `4b6c0fd9f2e91bc9a0e7bafb64587043a833960f1ff355b52cc3f4e020155a36`. Sampled pages 1, 2, 30, 31 and 146 were visually checked. This remains a WIP staging draft; build-state expansion, complete individual visual review, and acceptance remain open. See the [146-row WIP map](final-batches/batch-08-wip-source-map.csv).


### Batch 5 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 5 - WIP - needs fixes](https://docs.google.com/presentation/d/1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo/edit) to the shared project root. It contains the two editable dividers and all 65 Logic Coverage pages followed by all 49 Active Clause Coverage pages. Fresh Slides API outline confirms 116 ordered slides, with the second divider at output67. Native readback confirms 6,705 page elements, including 4,001 text-bearing shapes and 110 images; all 116 slides have one 9 pt speaker-notes run. The fresh connected-API PDF has 116 pages, 3,738,442 bytes, SHA256 c4a8706a9f6a3706dcf6c0500d2310809f98ba77db051bcf12559a8b0faef827, revision ZPJdtk-sMNKQSQ. Divider pages and the final source page were sampled from the export. WIP only: source build states and all-page visual review remain pending. See the [116-row WIP map](final-batches/batch-05-wip-source-map.csv).

### Batch 4 WIP staging — initial API-verified draft

Uploaded [CS408 Batch 4 - WIP - needs fixes](https://docs.google.com/presentation/d/100HzfcYswlw208vUyzIezyGOA0bfEleFd0XCrIUH3lw/edit) to the shared project root. It contains the editable divider plus all 43 pages of selected Fall Data-Flow Coverage PDF. The fresh Slides API outline has 44 ordered slides; native readback confirms 2,225 page elements, including 1,370 text-bearing shapes and 20 images, and every slide has one 9 pt speaker-notes run. The fresh connected-API PDF has 44 pages, 2,234,314 bytes, SHA256 13ac1862c9352828adadca70e9babdc1797e15f03c1f0880d0532e4e8ef74817, at Slides API revision DucXFQog1UeyhA. First, source, and final pages were inspected after API export. This records the initial WIP staging snapshot; later repairs and the Round 09 independent review culminated in acceptance. See the [accepted Batch 4 record](final-batches/batch-04-acceptance.md) and [44-row source map](final-batches/batch-04-wip-source-map.csv). Batch 5 is staged next.

### Batch 3 Round 168 — structural-coverage page 14 five-state review

Outputs 182–186 represent source PDF page 14 / Keynote order 16. Four manual By Paragraph chunks reveal the edge-coverage question, program prompt, and two test cases. The automatic All-at-Once code reveal occurs after the program prompt, so outputs 184–186 retain it. Four editable native copies precede retained final slide `p43`. During visual review, two blank-text native objects `p43_i1088` and `p43_i1089` were identified as the blue Node Coverage card outline, not code. The corrected clones preserve both objects in every state. The fresh 234-page Google API PDF is 2,769,832 bytes, SHA256 `4028f40eb01b493be5690cb3a8ef79db0845353ecf1d86d59472972f694494d2`, revision `kyQYvRA9xKObTw`. Each state was rendered at 150 dpi and inspected in source/build order; output 186 matches the complete source page, and no clipping or added overlap remains. Native readback confirms one 9 pt speaker-notes run on each state, and API order matches the live 234-row map. See the [five-state review](final-batches/batch-03-round168-coverage-page14-build-states-review.csv), [native request generator](repair_batch03_round168_coverage_page14_builds.py), and [234-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 15 / Keynote order 17 / output 187.

### Batch 3 Round 167 — structural-coverage page 13 five-state review

Outputs 177–181 represent source PDF page 13 / Keynote order 15. Four ordered By Paragraph chunks reveal the criteria definition, question, answer, and closing guide; the separate automatic footnote chunk appears with the answer, so it does not create an extra manual state. Four editable native copies precede the retained final slide. The fresh 230-page Google API PDF is 2,759,623 bytes, SHA256 `5ac763da238db992e2a74e047db9b3a9938ceefc6a9d0d75ac48405979cd6eef`, revision `6UmTrdfV4Tevig`. All five output pages were rendered at 150 dpi and inspected individually against the source/build order; the retained final page matches the source, and no clipping or new overlap was observed. Native readback confirms each state’s speaker notes contain one 9 pt run and API order matches the live map. See the [five-state review](final-batches/batch-03-round167-coverage-page13-build-states-review.csv), [request generator](repair_batch03_round167_coverage_page13_builds.py), and [230-row map](final-batches/batch-03-round34-wip-slide-map.csv). Next: source PDF page 14 / Keynote order 16 / output 182.

### Batch 3 Round 160 — structural-coverage page 6 build-state review

The duplicate rendered thumbs-up and editable 👍 glyph on p35 were resolved by deleting the extra glyph through a revision-guarded Slides API update. The fresh 213-page API PDF has SHA256 `f856da233561d07745477cc191397391297c92a7661a2f6c9c0d66986e4ae4b4`. Outputs 148–157 show the ten ordered additions for source page 6 / Keynote order 7. Each was individually inspected at 120 dpi against the Fall source and decoded build order. The final state at output 157 matches the source with one thumbs-up and no added clipping or overlap. Fresh API order matches the 213-row map, and all ten notes are 9 pt. See the [ten-state review](final-batches/batch-03-round160-coverage-page6-build-states-review.csv), [static repair review](final-batches/batch-03-round160-coverage-page6-static-review.csv), and [live map](final-batches/batch-03-round34-wip-slide-map.csv).

### Batch 3 Round 151 — API build state and full-batch readback

Slides API revision `rLNUZM_lAt4W6w` now has 188 slides. Outputs121–122 represent source page24/order25 before and after pop chunk `1993752`; both new states were individually reviewed at 120 dpi. A fresh API PDF export transferred through Drive API and the documented receiver is 2,511,397 bytes (SHA256 `457ea94a98012a8ac4c2dbe7d5e6b77cfff9b5a74956a0ca295996a06f4bd63c`). API outline order exactly matches the 188-row map, 187 prior renders are unchanged by ID, and all 188 notes are 9 pt. See the [Round151 review](final-batches/batch-03-round151-cfg-page24-build-states-review.csv) and [full-batch verification](final-batches/batch-03-round151-final-full-batch-verification.csv).

### Batch 3 Round 150 — static source review

Output120 / page23 is static with no source build or transition; current API render is unchanged and exact-source visual review passed at 150 dpi. See the [Round150 review](final-batches/batch-03-round150-cfg-page23-static-review.csv).

### Batch 3 Round 149 — CFG page 22 seven-state expansion and full-batch verification

Expanded the native WIP to 187 slides at Slides API revision `O7TkiVkpJDK_lQ`. Outputs 113–119 are the seven cumulative states from CFG source PDF page 22 / Keynote order 23: Test path pros; enumerable test paths; decidable membership; Test path cons; one test path can correspond to many traces; question callout panel; and the two question lines. Each state was individually inspected at 120 dpi against the exact Fall PDF page and ordered Keynote build chunks. The panel intentionally overlays part of the bullet list, as it does in the source; the panel and question text fit, and no additional clipping or overlap was found. The fresh connected-API PDF has 187 pages, 2,508,497 bytes, SHA256 `725f96ad64a4f1e1d40722d2e1dd48eb31eee3fc3929a3989277d1ebc4eabb32`. The other 180 slide renders are pixel-identical to the Round 148 images by native slide ID. Fresh Slides API order matches the 187-row live map; all 187 notes objects contain a 9 pt run. See the [seven-row state review](final-batches/batch-03-round149-cfg-page22-build-states-review.csv), [187-row full-batch verification](final-batches/batch-03-round149-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round149-cfg-page22-build-object-map.csv), and [187-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 23 / Keynote order 24 / output 120; its source/build mapping needs reconciliation. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.

### Batch 3 Round 148 — CFG page 21 three-state expansion and full-batch verification

Expanded the native WIP to 181 slides at Slides API revision `YB5nZox-kxhVzQ`. Outputs 110–112 are the three cumulative states from CFG source PDF page 21 / Keynote order 22: “Test path pros,” then “Set of test paths is enumerable,” then “Membership in the set of test paths is decidable.” Each was individually inspected at 120 dpi against the exact Fall page and ordered By Paragraph chunks. Both editable CFG diagrams remain visible in every state; all text fits and no unintended clipping or overlap was found. The fresh connected-API PDF has 181 pages, 2,491,664 bytes, SHA256 `512bc0d59e9deede46960e9f6c6558fd19bddce3669e91bcb9befca7d8aaaa30`. The other 178 slide renders match Round 146 pixel-for-pixel by native slide ID. Fresh Slides API order matches the 181-row map exactly; all 181 notes objects contain a 9 pt run. See the [three-row state review](final-batches/batch-03-round148-cfg-page21-build-states-review.csv), [181-row full-batch verification](final-batches/batch-03-round148-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round148-cfg-page21-build-object-map.csv), and [181-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 22 / Keynote order 23 / output 113, with seven build chunks. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.
### Batch 3 Round 147 — CFG page 20 single automatic static state

Output 109 / native slide `p21` is the complete static state for CFG source PDF page 20 / Keynote order 21. The source build is one automatic `apple:bc-pop` By Paragraph chunk (`1967022`), so its visible final state remains one slide. The current 120 dpi API render matches the prior reviewed page by native ID; the exact Fall page 20 comparison at 150 dpi passes for title, bullets, code, graph and Key Idea callout. The tilted callout overlaps the code, CFG and example in both source and WIP; this source-native overlap is documented, with no additional clipping or overlap. See the [Round 147 one-row review](final-batches/batch-03-round147-cfg-page20-static-build-review.csv).
### Batch 3 Round 146 — CFG page 19 five-state expansion and full-batch verification

Expanded the native WIP to 179 slides at Slides API revision `WX1GbSgtzrvLHA`. Outputs 104–108 are the five cumulative states from CFG source PDF page 19 / Keynote order 20: the opening execution-trace statement; the test-path definition; the x=5 test case; the x=2 test case; and the deterministic-program statement. Each state was individually inspected at 120 dpi against the exact Fall page and ordered build chunks. The title, editable code and CFG diagram remain visible; the content order is correct and no unintended clipping or overlap was found. The fresh connected-API PDF has 179 pages, 2,485,207 bytes, SHA256 `ec5bc2150cd62aab16a36a3601894fa7dc78e5f207885ef589b8bff58b013ea4`. The other 174 slide renders match the Round 145 images pixel-for-pixel by native slide ID. Fresh Slides API order matches the 179-row live map exactly, and all 179 notes objects contain a 9 pt run. See the [five-row state review](final-batches/batch-03-round146-cfg-page19-build-states-review.csv), [179-row full-batch verification](final-batches/batch-03-round146-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round146-cfg-page19-build-object-map.csv), and [179-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 20 / Keynote order 21 / output 109, with one build chunk. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.
### Batch 3 Round 145 — CFG page 18 two-state expansion and full-batch verification

Expanded the native WIP to 175 slides at Slides API revision `R4CRH5DnvV2LyA`. Outputs 102–103 are the two cumulative states from CFG source PDF page 18 / Keynote order 19: Recall, then Observe. Both were individually inspected at 120 dpi against the exact Fall page and the ordered By Paragraph chunks; Observe appears only in state 2, and no unintended clipping or overlap is visible. The fresh connected-API PDF has 175 pages, 2,469,896 bytes, SHA256 `5594d2a5c573b03dd20b281ec9afa3942ffe9ff2f7b3b3c77aa9360b289efb40`. The other 173 slide renders match the Round 144 images pixel-for-pixel by native slide ID. Fresh API order matches the 175-row map; all 175 notes objects contain 9 pt runs. See the [two-row state review](final-batches/batch-03-round145-cfg-page18-build-states-review.csv), [175-row full-batch ledger](final-batches/batch-03-round145-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round145-cfg-page18-build-object-map.csv), and [175-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 19 / Keynote order 20 / output 104, with five build chunks. Batch 3 remains WIP pending remaining source/build reconciliation and acceptance gates.

### Batch 3 Round 144 — CFG page 17 six-state expansion and full-batch verification

Expanded the native WIP to 174 slides at revision `Qs2I29XhpmUpCw`. Outputs 96–101 are the six cumulative states from CFG source PDF page 17 / Keynote order 18: path definition; subpath definition; test-path definition; the underlined Examples label; the first example path; and the second example path. All six were individually inspected at 120 dpi against the Fall PDF and six ordered By Paragraph chunks. The underline rule first appears with the Examples label; no early state shows it prematurely. The editable CFG diagram remains visible throughout and there is no unintended clipping or overlap. The fresh connected-API PDF has 174 pages, 2,458,321 bytes, SHA256 `9c69fe18bb7870d3d5341ae1261e171c5f0c6143b4550b874e5ab5f8e11585ad`. The other 168 slide renders match the Round 143 images pixel-for-pixel by native slide ID. Fresh API order matches the 174-row map; all 174 notes objects contain one 9 pt run. See the [six-row state review](final-batches/batch-03-round144-cfg-page17-build-states-review.csv), [174-row full-batch ledger](final-batches/batch-03-round144-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round144-cfg-page17-build-object-map.csv), and [174-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 18 / Keynote order 19 / output 102, with two build chunks. Batch 3 remains WIP while later source/build reconciliation and acceptance gates remain open.

### Batch 3 Round 143 — CFG page 16 three-state expansion and full-batch verification

Expanded the native WIP to 169 slides at revision `6p8WoewR7BtlDA`. Outputs 93–95 are the three cumulative states from CFG source PDF page 16 / Keynote slide order 17: path definition, subpath definition, then the worked example. Each was individually inspected at 120 dpi against the Fall PDF and ordered Keynote chunks; all fit with no unintended clipping or overlap. The Fall PDF says `[C2,BB3]`; an older decoded Keynote excerpt says `[C1,BB3]`, so the selected Fall wording remains. The fresh connected-API PDF has 169 pages, 2,444,285 bytes, SHA256 `244f9a3a09f8eef2059cca5c4cf410b1e4ab955572844eb5bbb48d133f56ed89`. The other 166 final renders are pixel-identical to prior reviewed renders by native slide ID. Fresh API order matches the 169-row live map, and all 169 notes objects contain one 9 pt run. See the [three-row state review](final-batches/batch-03-round143-cfg-page16-build-states-review.csv), [169-row full-batch ledger](final-batches/batch-03-round143-final-full-batch-verification.csv), [source/object crosswalk](final-batches/batch-03-round143-cfg-page16-build-object-map.csv), and [169-row live map](final-batches/batch-03-round34-wip-slide-map.csv). Next is CFG page 17 / Keynote order 18 / output 96. Batch 3 remains WIP while later source/build reconciliation and acceptance gates remain open.

### Round 142 — current Batch 3 export and CFG page15 states

The connected Slides API WIP now has 167 ordered slides at revision `XluHVS7xwS1VTQ`. The fresh API-exported PDF has 167 pages (2,439,264 bytes; SHA256 `0c57b31378847f105b92f8fd2cc1a109c94bf54d1a9d98bdf0d5a9297085cda6`) and was materialized through connected Drive fetch and the documented receiver. Outputs 87–92 are six source-ordered CFG page15 states. Each was inspected at 120 dpi; the other 161 render hashes match prior individually reviewed images by native slide ID. The current 167-row map matches live API order and all 167 note runs are 9 pt. See the [Round 142 review](final-batches/batch-03-round142-cfg-page15-build-states-review.csv), [full-batch ledger](final-batches/batch-03-round142-final-full-batch-verification.csv), [object map](final-batches/batch-03-round142-cfg-page15-build-object-map.csv), and [167-row live map](final-batches/batch-03-round34-wip-slide-map.csv). At this checkpoint the next item was CFG page 16 / Keynote order 17 / output 93.

### Round 141 — current Batch 3 export and CFG page13 states

The native WIP was expanded from 158 to 162 slides at Slides API revision VeqxZcA_Mg7vzg. Outputs 81–85 are the five cumulative states from CFG source page 13 and source Keynote slide order 14: lead bullet, Compilers, Program analyses, Verifiers, and Bug Finder. The fresh connected-API Google PDF has 162 pages, 2,425,769 bytes, SHA256 bc521dd16a24d76f007b7375e6c4bf1123d731e8fa24da1d66ce6118c8126c50. Each new state was individually inspected at 120 dpi against the exact Fall source page and ordered build audit. The other 157 rendered slides match the prior individually reviewed images pixel-for-pixel by native slide ID. Fresh Slides API order readback matches the full 162-row live map exactly. The lower CFG touches the source canvas edge as it does in the source, with no additional clipping or overlap. See the [five-row Round 141 page13 state review](final-batches/batch-03-round141-cfg-page13-build-states-review.csv), [Round 141 full-batch verification](final-batches/batch-03-round141-final-full-batch-verification.csv), and [162-row WIP map](final-batches/batch-03-round34-wip-slide-map.csv). The visual gate is complete for this revision; Batch 3 remains WIP while source/build reconciliation and remaining acceptance gates are open.

### Historical Batch 3 Round 140 — export and page 12 states

A fresh Slides API read of the native Batch 3 WIP confirms 158 slides at revision GppUvyqj4pI35Q. The connected Drive API export and fetch produced a 158-page PDF (2,416,503 bytes; SHA256 02153c8daafdb5630a6d4d083b9551ca944e9a8d761ac5a8f555a8c557c388b6), then local rendering produced 158 review images. The 158-row map follows the API order, including outputs 77–80 (p13, SLIDES_API521532491_138, SLIDES_API521532491_69, and SLIDES_API521532491_0) before p14. All four page12 states were individually inspected at 120 dpi; 154 other images are pixel-identical to previously reviewed renders matched by native slide ID. The source final page includes a code/hint overlap, preserved in output 80 without new conversion drift. Review evidence: [Round 140 state review](final-batches/batch-03-round140-cfg-page12-build-states-review.csv), [full-batch verification](final-batches/batch-03-round140-final-full-batch-verification.csv), and [158-row map](final-batches/batch-03-round34-wip-slide-map.csv).

## Verified API-first slide access and download workflow

### Quick route: open the actual Slides API resource

1. Find the deck with connected Drive search/list or use its known canonical link. Confirm the result is a native Google Slides file (`application/vnd.google-apps.presentation`) and read its current file ID, title, and parents with `google_drive_get_file_metadata`.
2. Read slide structure and content with `google_drive_get_presentation` using that raw presentation ID (or its Slides URL). For a compact ordered index, use `google_drive_get_presentation_outline`; for one slide, pass its `objectId` from that read to `google_drive_get_slide`. Use `google_drive_get_presentation_text` when only text is needed. Do not pass a PowerPoint ID to these tools; `.ppt` and `.pptx` files use Drive `fetch` instead.
3. For a native edit, record the `revisionId` from the read and use `google_drive_batch_update_presentation` with a revision guard. Read the presentation back through the Slides API and confirm the changed slide IDs, objects, and revision.
4. For a visual artifact, export through `google_drive_export_file` and materialize it through connected Drive `fetch`; a returned `file_uri` or `download_url` is a connector reference, not a shell-download URL. For an oversized PPTX, create contiguous temporary copies through Drive/Slides APIs, export and fetch each part through those APIs, then reconcile the ordered slide IDs. Never use `curl` or another shell/network client for Drive content. For transitions and builds, follow the user-directed static-slide rule in [MANUALLYCONVERT.md](../MANUALLYCONVERT.md#build-and-transition-handling): omit transitions by default and expand meaningful step-by-step content into ordered duplicates within reason.

### Escalated-command sequencing

Keep each approval request to one privileged command/action. Run routine setup such as `mkdir -p` separately in the normal sandbox, then request approval only for the command that needs elevated access, such as `libreoffice --headless` conversion. Do not include setup or other commands in the escalated command string, and do not chain actions with `&&`; bundling them can trigger separate approval prompts. Where the approval flow supports reusable authorization, scope it to that one operation. Continue with the next command only after the approved operation finishes.

Use the connected Google Drive and Slides tools for every slide read, native edit, export, and download. Before an edit, retain the current revision and apply a revision-guarded Slides `batchUpdate`; read the deck back and confirm the changed objects and revision. Keep requests serial and at least 5.5 seconds apart.

For a PDF or other export, use the connected Slides/Drive export and fetch tools. If a helper returns `file_uri` or `download_url` without a mounted `workspace_path` or inline bytes, do not try to open that reference with a shell client. Repeat the connected Drive `fetch` with `download_raw_file: true`, the requested `raw_export_mime_type`, and `include_base64: true`. Materialize the returned base64 through the Google Slides skill's `slides-stdin-receiver.pl`: send sequenced `D<TAB>sequence<TAB>base64<ETX>` frames (up to 480,000 base64 characters per frame), then `C<ETX>`. Require the receiver's committed byte count and SHA256, and verify the artifact locally (for PDFs, check page count; for PPTX, check ZIP CRC, slide/notes parts, relationship targets, and order). Render only the needed PDF pages locally after the API transfer succeeds.

If an export exceeds the API limit, split only a temporary API copy into contiguous slide-ID ranges; this is a transport workaround and does not change the conceptual batch or canonical WIP. Copy through Drive API into `Pilots`, retain one contiguous range per copy, remove other slides with a revision-guarded Slides `batchUpdate`, then read back and compare the exact ordered IDs before export. Keep each part under the limit; split an oversized range into smaller contiguous copies. Fetch each part via Drive API with inline base64 and materialize it with the receiver protocol above. Validate each part and reconcile the ordered aggregate against the original slide map so every expected ID appears exactly once. Record the ranges, byte counts, and hashes. Preserve every temporary Drive copy after reconciliation; deletion is allowed only in a separately user-requested cleanup after sharing an exact-path manifest and receiving explicit approval for that exact list. Never use `curl` or another shell/network downloader.

The method is proven on Batch 2's 356-slide WIP: sixteen local PPTX packages cover all slide positions, with all 356 slide and notes parts present, passing ZIP CRC and internal relationship checks, and exact ordered ID matches from fresh Slides API reads. A 40-slide temporary copy of positions 081–120 measured 11,849,400 bytes, so it was replaced by two 20-slide contiguous copies. The 17 temporary copies were moved to Trash through Drive API in that earlier documented, user-authorized cleanup; this is historical evidence and does not authorize future removal. Current and future temporary copies remain preserved unless the user separately requests cleanup, receives an exact-path manifest, and explicitly approves that list. The canonical WIP was unchanged. See the [Round 443 evidence](final-batches/batch-02-round443-api-split-export-and-package-validation.csv) and the detailed [large PPTX retrieval steps](../MANUALLYCONVERT.md#verified-api-only-method-for-large-pptx-retrieval).

The dated Round 140 entry above records an earlier Batch 3 API verification; the dated Round 417 and later evidence below records Batch 2 review history. All dated records preserve their then-current revision and findings. For current batch states, permissions, remaining gates, and sequencing, use the current access checkpoint above and the live STATUS Doc.

### Historical Round 417 — output 298 source-build content reconciliation

At revision `4BPq5gGtEkWb9w`, native readback of output 298 / p76 finds six editable page elements and 25 text runs. Its four examples — scalene (3, 4, 5), isosceles, not equilateral (3,3,4), equilateral (3,3,3), and impossible (-1, 0, 12) — match source All-at-Once build chunk 2021847 exactly. The available Fall and LibreOffice PDFs omit those examples, so exact visual comparison of the combined table-plus-examples layout remains an acceptance exception. See the [Round 417 map](final-batches/batch-02-round417-output298-source-content-review.csv) and the [expanded source/build map](final-batches/batch-02-expanded-slide-map.csv).

### Historical Round 416 — native order and speaker-notes audit

At revision `4BPq5gGtEkWb9w`, native readback confirms all 356 slide object IDs match the 356-row source/build map in order. Every slide has a speaker-notes text object; all 1,441 speaker-notes text runs have explicit 9 pt font size. See the [356-row audit](final-batches/batch-02-round416-native-order-notes-audit.csv) and [expanded source/build map](final-batches/batch-02-expanded-slide-map.csv).

### Historical Round 415 — Input Space outputs 321–356 current-export review

Outputs 321–356 were screened in cumulative source order. Output 356 was compared at 120 dpi with exact Fall PDF page 52; text, emphasis, line breaks, and hierarchy match closely, with no clipping or overlap. This completes the current-export sequence screen of all 356 WIP pages. The 356-row source/build map has unique contiguous output/WIP positions and 47 complete cumulative sequences; see [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). See the [Round 415 map](final-batches/batch-02-round415-inputspace-outputs321-356-current-export-review.csv) and [fresh renders](../.build/batch-02/round415-output321-356-review/).

### Historical Round 414 — Input Space outputs 295–320 current-export review

Outputs 295–320 were screened in cumulative source order. Output 320 was compared at 120 dpi with exact Fall PDF page 46; text and values match, with the previously documented minor table-column proportion difference and no clipping. See the [Round 414 map](final-batches/batch-02-round414-inputspace-outputs295-320-current-export-review.csv) and [fresh renders](../.build/batch-02/round414-output295-320-review/).

### Historical Round 413 — Input Space outputs 268–294 current-export review

Outputs 268–294 were screened in cumulative source order. Output 294 was compared at 120 dpi with exact Fall PDF page 34; the title, editable text, triangle diagram, and completed four-column table match closely, with no clipping or overlap. See the [Round 413 map](final-batches/batch-02-round413-inputspace-outputs268-294-current-export-review.csv) and [fresh renders](../.build/batch-02/round413-output268-294-review/).

### Historical Round 412 — Input Space outputs 240–267 current-export review

Outputs 240–267 were rendered from the fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` and screened in cumulative source order across Input Space source slides 22–30. Output 267 was compared at 120 dpi with exact Fall PDF page 30; title, text hierarchy, emphasis, and line breaks match closely, with no clipping or overlap. See the [Round 412 map](final-batches/batch-02-round412-inputspace-outputs240-267-current-export-review.csv) and [fresh renders](../.build/batch-02/round412-output240-267-review/).

### Historical Round 411 — Input Space outputs 225–239 current-export review

Outputs 225–239 were screened in cumulative order across source slides 18–21. Output 239 was compared at 120 dpi with exact Fall PDF page 21; content, emphasis, layout, and line breaks match without clipping or overlap. See the [Round 411 map](final-batches/batch-02-round411-inputspace-outputs225-239-current-export-review.csv) and [fresh renders](../.build/batch-02/round411-output225-239-review/).

### Historical Round 402 — Test Anatomy outputs 102–107 export screen

Outputs 102–107 / source slide 38 / exact Fall page 37 were rendered from the fresh 356-page Google export at revision `4BPq5gGtEkWb9w` and screened in cumulative build order. The six states and editable hierarchy match. Output 107 retains a documented 11–18 pt lower placement across parts of the title/body layout; no clipping or overlap. See the [Round 402 map](final-batches/batch-02-round402-test-anatomy-outputs102-107-current-review.csv). The next slide is output 108, the Input Space Partitioning divider.

### Historical Round 401 — Test Anatomy outputs 99–101 wrap repair and review

Outputs 99–101 / source slide 37 / exact Fall page 36 were reviewed from the fresh PDF. Output 101’s editable second-paragraph indent now keeps “checkable” on the source line; its 36 pt Source Sans Pro text, position, and paragraph content remain intact. Output 100’s body frame was restored and checked. All three cumulative states match their source build state, with no clipping or overlap. See the [Round 401 map](final-batches/batch-02-round401-test-anatomy-outputs099-101-wrap-review.csv) and [indent repair record](repair_batch02_test_anatomy_slide36_round401_paragraph_indent.py).

### Historical Round 405 — Input Space source slide 3, outputs 111–161 export review

The fresh 356-page Google PDF at revision `4BPq5gGtEkWb9w` was rendered at 60 dpi and screened across all 51 cumulative states. The reveal sequence remains in order. Output 161 was rendered at 120 dpi and compared with exact Fall page 3; the final diagram, legend, text and hierarchy match with no clipping or overlap. See the [Round 405 map](final-batches/batch-02-round405-inputspace-slide03-current-export-review.csv). Next is output 162.

### Historical Round 410 — Input Space outputs 217–224 export review

Outputs 217–224 / source slide 17 were screened in cumulative order from the fresh export. The repaired editable portrait is present from the first state. Output 224 matches exact Fall page 17; the Key Idea callout covers the same lower content region as in the source. See the [Round 410 map](final-batches/batch-02-round410-inputspace-outputs217-224-current-export-review.csv). Next is output 225.

### Historical Round 409 — Input Space outputs 212–216 export review

Outputs 212–216 / source slide 16 were screened in cumulative order. Output 216 matches exact Fall page 16; the final Key Idea callout intentionally overlaps the same table/image region in the source. See the [Round 409 map](final-batches/batch-02-round409-inputspace-outputs212-216-current-review.csv).

### Historical Round 408 — Input Space outputs 209–211 export review

Output 209 matches the static source page; outputs 210–211 preserve the two-step red X sequence in the order shown by the decoded source build. Full-size review of output 211 against exact Fall page 15 shows no clipping or overlap. See the [Round 408 map](final-batches/batch-02-round408-inputspace-outputs209-211-current-review.csv).

### Historical Round 407 — Input Space outputs 198–208 export review

Outputs 198–208 / source slides 12–13 were screened from the fresh Google export in cumulative order. Outputs 202 and 208 were rendered at 120 dpi and compared with exact Fall pages 12–13. Output 208 retains the previously measured table-column proportion difference; the final sequence and content are intact without clipping. See the [Round 407 map](final-batches/batch-02-round407-inputspace-outputs198-208-current-export-review.csv). Next is output 209.

### Historical Round 406 — Input Space outputs 162–197 export review

Outputs 162–197 / source slides 4–11 were screened from the fresh Google export at 60 dpi. Output 162 and the final state output 197 were rendered at 120 dpi and compared with exact Fall pages 4 and 11. The cumulative states remain ordered; those full-size comparisons show no clipping or overlap. See the [Round 406 map](final-batches/batch-02-round406-inputspace-outputs162-197-current-export-review.csv). Next is output 198.

### Round 404 — Input Space output 110 current-export review

Output 110 / source slide 2 / exact Fall page 2 was rendered from the fresh Google export and compared at 120 dpi. The text, inline emphasis, bullet hierarchy and composition match. The heading remains about 12 pt above the source baseline and later lines about 3–6 pt above it; no clipping or overlap. See the [Round 404 map](final-batches/batch-02-round404-inputspace-slide02-current-review.csv). Next is output 111 / Input Space source slide 3.

### Round 403 — Input Space divider and output 109 review

Output 108’s native divider has the required exact deck filename/topic, centered Arial text and pale-yellow background. Output 109 was compared at 120 dpi with exact Fall page 1; the title card, heron crop and three body lines match closely, with body baselines within about 1.5 pt. A small title-glyph font-metric difference remains documented. See the [Round 403 map](final-batches/batch-02-round403-inputspace-divider-and-slide01-review.csv).

### Round 390 — Test Anatomy outputs 57–66 current-export review

Outputs 57–66 / Test Anatomy source slides 19–22 / exact Fall PDF pages 18–21 were checked against the fresh complete Google PDF at revision `z5DgTNEYUwyz1Q`. The text extraction confirms source/build order, including the seven cumulative states across outputs 60–66. Outputs 57 and 66 were rendered full-size against exact Fall pages 18 and 21; outputs 58–65 were screened in the current export and retain their Round 344 exact-source visual reviews. Text, code, diagram and poster placement pass without clipping or overlap. Source gray line numbers render darker/black in Google. See the [Round 390 review map](final-batches/batch-02-round390-test-anatomy-outputs057-066-current-review.csv). Next is output 67 / Test Anatomy source slide 23 / Fall page 22.

### Round 388 — Test Anatomy outputs 52–56 body and code alignment

Outputs 52–56 / Test Anatomy source slide 18 / exact Fall PDF page 17 form five cumulative states. A revision-guarded repair corrected the editable body objects’ heading, first-level and deeper bullet indents; lineSpacing is 115.74 and the body transform ends at 1722325 EMU. The editable code objects now use Source Code Pro 16 pt and a source-matched continuation indent. Native readback at `z5DgTNEYUwyz1Q` confirms the styles and 9 pt speaker notes. The fresh complete Google PDF has 356 pages, 8,878,903 bytes, SHA256 `6398111e3ffe66f6b107b0a9e43b5a729bf928a7a84601359dc11c0b92a17d61`. PDF text confirms the build order; output 56 was rendered full-size and compared with exact Fall page 17. Body positions match within 0.05 pt, line spacing matches 45 pt, and code continuation starts are within 5 pt. Source gray code line numbers remain darker/black. No clipping or overlap. See the [Round 388 review map](final-batches/batch-02-round388-test-anatomy-outputs052-056-alignment-review.csv) and [repair generator](repair_batch02_test_anatomy_slide18_reveals.py). Next is output 57 / source slide 19 / Fall page 18.

### Round 386 — Test Anatomy outputs 47–51 body alignment and code font

Outputs 47–51 / Test Anatomy source slide 17 / exact Fall PDF page 16 are the five cumulative states: heading only; Set up; Run; Check; Cleanup. A fresh native repair set the editable code objects to Source Code Pro 18 pt and aligned the shared body objects with heading indent 21.24 pt, nested indent 37.24 pt, lineSpacing 113.2, and translateY 5080045 EMU. Readback at revision `cVyUw-O-jH7tdQ` confirms the styles. The fresh complete Google PDF has 356 pages, 8,880,135 bytes, SHA256 `9e951ba08fd4ff95c098e64bf1471c113810cab7c7c14d129dbf506a17b4a554`. PDF text confirms cumulative reveal order; the final render matches Fall page 16, with x/y starts within 0.001 pt and line-spacing drift under 0.02 pt per row. Source gray code line numbers remain darker/black, and Source Code Pro is a close substitute for Menlo. No clipping or overlap. See the [Round 386 review map](final-batches/batch-02-round386-test-anatomy-outputs047-051-body-alignment-review.csv) and [repair generator](repair_batch02_test_anatomy_slide17_reveals.py). Next is output 52 / source slide 18 / Fall page 17.

### Round 385 — Test Anatomy outputs 43–46 current-export review

Outputs 43–46 / Test Anatomy source slides 13–16 / exact Fall PDF pages 12–15 were rendered from the fresh 356-page Google export at revision `qkPyBFnm_AJyhQ` and inspected in source order. Output 45 retains the single All-at-Once brainstorm callout state. Titles, code panels, body text, citations, background, wraps and state order visually match the source; no clipping or overlap was seen. Existing native readback confirms editable text and 9 pt speaker notes. See the [Round 385 review map](final-batches/batch-02-round385-test-anatomy-outputs043-046-current-review.csv). Next is output 47 / source slide 17 / Fall page 16, the first of five cumulative build states.

### Round 384 — Test Anatomy output 42 code font and indentation

Output 42 / Test Anatomy source slide 12 / exact Fall PDF page 11 remains one complete static state. A fresh full-size comparison found that its editable code object had Arial text and continuation lines about 37 pt left of source. A revision-guarded native repair changed the code text to Source Code Pro 23 pt and adjusted continuation indentation, preserving colors and the first line. Readback at revision `qkPyBFnm_AJyhQ` confirms the font and 50.2 pt continuation indent on paragraphs 2–7; speaker notes remain 9 pt. The final 356-page Google PDF is 8,880,302 bytes, SHA256 `9ff19fb259e9b47719f6ac412c7b66ee6420adcb27eeb6230b8fffa0ca602971`; output 42 was rendered at 144 dpi and compared with exact Fall page 11. Code continuation starts are within about 8 pt, first-line/baseline offsets are 5–8 pt, line numbers remain black/darker than source, and no clipping is visible. See the [Round 384 review map](final-batches/batch-02-round384-test-anatomy-output042-code-review.csv) and [repair generator](repair_batch02_test_anatomy_slide12_code_indent.py).

### Historical status snapshot — 2026-12-03 20:37 EST, superseded by R333

### Round 324 — focused connected export and native repair, outputs 9–18

The same 356-slide root WIP was repaired in place and read back at revision `_KHhXxmOJbquQQ`. The bounded connected export helper saved the complete 356-page Google PDF (8,876,191 bytes, SHA256 `819d178c0fecf778148599945fa32e103b9c5e2f8cb4efb4834cd690b1edb5b0`). Only pages 9–18 were rendered locally for detailed review. The source is `slides/f26-pdfs/03-408st-Test-Anatomy.pdf`, page 4. Native readback and the fresh PDF confirmed repaired Source Sans Pro/Source Code Pro styles, the blank-line marker, indentation, captions, and ordered editable build states. No shell/network downloader was used. See [Round 324 review map](final-batches/batch-02-round324-test-anatomy-outputs009-018-current-review.csv) and [native repair generator](repair_batch02_test_anatomy_slide04_native_font.py).

### Round 323 — focused connected export for outputs 3–7

After the Round 323 native font repair, the documented Slides export helper was run against the verified root WIP. Its bounded compatibility wrapper supplied `include_base64: true` and removed only the unmounted `file_uri`/`download_url` metadata, keeping PDF bytes on the connected path. To avoid a repeated full-deck raster timeout, the helper rendered only pages 3–7 from the saved complete 356-page PDF. Local `pdfinfo` and SHA256 checks confirmed the complete export before comparison. This is the established one-export/focused-render workflow; no shell downloader was used. See [Round 323 review map](final-batches/batch-02-round323-test-anatomy-outputs003-007-current-review.csv) and [font repair generator](repair_batch02_test_anatomy_slide07_fontfamily_native.py).

### Round 322 — connected export and output 21 source comparison

The root WIP metadata confirmed the expected ID, title, and project-folder parent before reading revision `GLFNPIhlQ8pN2A`. The Slides render helper's default path returned an unmounted file reference; the documented bounded `include_base64: true` compatibility path materialized the connected export, without curl or a shell downloader. The helper wrote a valid 356-page PDF, then timed out during the whole-deck raster step. Validate page count and hash locally, and render the target page range from that saved PDF instead of repeating the Drive call. See [Round 322 review map](final-batches/batch-02-round322-test-anatomy-outputs001-041-current-review.csv) and the [conversion runbook's source/render note](SLIDE_CONVERSION.md#round-322-lesson--generate-a-precise-source-view-when-the-course-pdf-predates-its-keynote).

### Round 312 — connected export and outputs 42–51

At revision `EENXVG5tHbTwhA`, the connected 356-page export is 8,875,120 bytes, SHA256 `2f27c57fa5569fef9ee328ae32d56aeaf08a7dabeafebe38fcd0a686b179cf0a`. Outputs 42–51 were inspected; output 45’s editable native repair and the five ordered build states passed. See [batch-02-round312-test-anatomy-outputs042-051-current-review.csv](final-batches/batch-02-round312-test-anatomy-outputs042-051-current-review.csv) and [repair_batch02_test_anatomy_slide15_callout.py](repair_batch02_test_anatomy_slide15_callout.py).

### Historical Round 310 — connected output 2 PDF after native repair

The existing full WIP was repaired in place; no duplicate batch deck or pilot was created. The current export is a valid 356-page Google PDF (8,875,051 bytes, SHA256 `4fda58e00aaabe7e017f1a0bcd61e577f40380fcf7044ce9c149af2118699eae`) at revision `sTPlwCN5ZubEPA`. The documented connected `fetch` compatibility call used `download_raw_file: true`, `raw_export_mime_type: application/pdf`, and bounded `include_base64: true`, then saved bytes under ignored `out/.build`; no shell/network downloader was used. Output 2 was rendered locally at 150 dpi and compared with exact Fall Test Anatomy PDF page 1. Its top panel geometry/headline fit and lower banner layer now match; the lower editable title is about 2% narrower and is logged as an exception. See the [Round 310 review map](final-batches/batch-02-round310-test-anatomy-slide01-current-review.csv), [diagnostic](final-batches/batch-02-diagnostic.md#round-310--output-2--test-anatomy-source-slide-1-repair-and-review), and tracked native repair scripts.

Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 289 repaired and reviewed outputs 240–249 / Input Space source slide 22 in the existing 356-slide native WIP. Google import had changed 23 source arrow paths into unusable geometry; the repair hides those paths natively and adds a transparent exact-Fall-PDF overlay containing only the 23 curved/straight strokes and 23 arrowheads. Diagram nodes, text, partitions, labels, and panel remain editable. Native readback for all ten states at revision `5DC8m9Ccqq2VFA` confirms 23 hidden paths and the correctly layered overlay per state. The fresh Google PDF has 356 pages, 8,825,496 bytes, SHA256 `e4d281a0f34224c0ba21eaca634e74487552e92a47b86b166e538e5b2db79a1e`. All ten pages were inspected at 150 dpi in cumulative order; output 249 was compared with exact Fall PDF page 22. The helper saved the complete PDF, but its full-deck raster stage stopped; the ten review pages were rendered locally from that saved PDF. See the 10-row Round 289 review map and the current 356-row source/build map. Continue at output 250. Output 298 still needs exact-revision source comparison. Full-deck review, source/build reconciliation, the 9 pt notes audit, exception disposition, and Batch 2 acceptance remain open. Drive and LibreOffice permissions are active; no approval is pending and no 404 is open. The usage helper timed out reading Codex `/status`; current percentages are unavailable and 97%/100% is historical. `GOAL.md` remains unchanged.


### Round 300 — output 285–294 current-export review

The saved connected 356-page PDF at revision `H2Ce-u2B9Z-R4A` was reused; no repeat Drive export was needed. Pages 285–294 were rendered locally at 120 dpi and compared with exact Fall page 34 and the decoded build sequence. The final three states progressively reveal an editable native table. Native readback of output 294 confirms two editable text boxes, three source pictures, one 3-row native table, and 9 pt notes. See the [Round 300 review map](final-batches/batch-02-round300-inputspace-slide34-current-review.csv).

### Round 299 — outputs 275–284 source/build review

The current 356-page PDF at revision `H2Ce-u2B9Z-R4A` was already saved in ignored `out/.build/`; local Poppler renders of pages 275–284 were compared with exact Fall PDF pages 32–33 and decoded build order. This included one static final Triangle Example state and nine cumulative Triangle IDM states. No additional Drive export was needed because the deck did not change after the Round 298 export. Native outline/order readback and a final-slide object readback confirmed the existing WIP positions and 9 pt notes. See the [Round 299 review map](final-batches/batch-02-round299-inputspace-slides32-33-current-review.csv).

### Round 298 — corrected native geometry and current-export visual review

The WIP remained the same project-root native file. After the revision-guarded native overlay repair, the connected export saved a complete 356-page PDF (8,875,101 bytes; SHA256 `72008435d35fa44efa02ddd727602e54084676c40cdd145595d67ad38424f6d9`). The helper’s bulk raster stage failed; local `pdftoppm` rendered pages 268–274 at 150 dpi from the saved PDF. Native readback at `H2Ce-u2B9Z-R4A` confirmed the final slide’s editable text and list, white rectangle masks and black ellipse markers, and 9 pt notes. Use exact native page dimensions when converting rendered pixels to points: this deck is 1024×768 pt, and the 2134×1600 PNG scale is 2.083984 px/pt. An earlier incorrect 2134/1280 ratio displaced the first marker set; it was deleted and corrected, then verified in the fresh Google PDF. See the [Round 298 review map](final-batches/batch-02-round298-inputspace-slide31-current-review.csv) and [repair generator](repair_batch02_inputspace_slide31_bullet_markers.py).

### Round 297 — current-revision visual review of outputs 261–267

The native readback at revision `OKuhxARAFD3DBg` confirms the seven slides remain `r137s1`–`r137s7` in order. The 356-page Google PDF was rendered locally at 150 dpi for pages 261–267 after saving it through the connected export helper; each page was compared with exact Fall PDF page 30 and decoded build order. The review found the seven cumulative paragraph states, editable text/rule, 9 pt notes, and no clipping or overlap. Evidence: [Round 297 review map](final-batches/batch-02-round297-inputspace-slide30-current-review.csv).

### Round 296 — export recovery and repaired output 260

The first helper run returned an unmounted `file_uri`; the bounded, documented `include_base64: true` compatibility fetch materialized the PDF without shell/network access. Google exported the complete 356-page PDF for revision `OKuhxARAFD3DBg` (8,871,185 bytes; SHA256 `d85e16114ecae4667ef7d263451420ceec0acbbb8826c0fc360b2f170d7835f3`). Bulk `pdftoppm` failed, so output 260 was rendered locally from that PDF and inspected against exact Fall page 29. Do not repeat the export merely to recover rendering; render affected pages from the saved PDF. See the [Round 296 review map](final-batches/batch-02-round296-inputspace-slide29-current-review.csv).

### Round 295 — current WIP readback and focused visual check

The current WIP metadata confirms the canonical file remains `CS408 Batch 2 - WIP - needs fixes` in project root; native revision `ihgjNUdKSyVtaA`. Native readback confirms outputs 256–259 are `r194o256`, `r194o257`, `r194o258`, and `p68`, in order. The current 356-page Google PDF SHA256 is `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`. Pages 256–259 were compared with exact Fall PDF page 28 at 150 dpi. Connected PDF/render evidence is ignored scratch under `out/.build/`; no shell/network Drive downloader was used. See the [Round 295 review map](final-batches/batch-02-round295-inputspace-slide28-current-review.csv).

### Round 294 — fresh Google export and focused page rendering

The connected Google export saved the complete 356-page PDF for revision `ihgjNUdKSyVtaA` (8,871,142 bytes; SHA256 `4a328bcbf2511d116e4164a0d79008ed5c39114023b1d6027b30922370afd590`). The helper stopped during bulk rasterization after saving the PDF. Outputs 254–255 were rendered locally from that exact export and compared to exact Fall PDF pages 26–27. Do not treat the helper raster failure as an export failure; use focused local rendering from the saved connected PDF and keep the complete PDF under ignored `out/.build/`.

### Historical Round 292 — current-WIP review at output 253 (superseded by Round 293)

Round 292 reviewed current Google PDF page 253 / Input Space source order 25 / exact Fall PDF page 25 without new slide edits. Native readback at revision `ageLQzevTijbbg` confirms `p66` at WIP position 253 with 37 top-level elements, zero images, 19 editable arrowhead triangles, and 9 pt notes. The current 356-page Google PDF is 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. The source white-outline effects on “Black Box / SUT” and “one” remain readable editable-text approximations. See the [Round 292 review map](final-batches/batch-02-round292-inputspace-slide25-current-review.csv). Round 293 later repaired and reviewed output 254; output 255 / source order 27 / exact Fall page 27 is current.

### Historical Round 291 — two-state callout repair and review

Round 291 repaired outputs 251–252 in the existing project-root native WIP. Readback confirms the editable Source Sans Pro callout text and the added editable Goal card/text on output 252. The current WIP revision is `ageLQzevTijbbg`. The fresh connected Google PDF has 356 pages, 8,871,133 bytes, SHA256 `b8030c249b5446c02019299ba4e63caaf8fb3985a14a96cf9ca148b2e705f69e`. Output 251 was inspected against the R129 first-state pilot; output 252 against exact Fall PDF page 24. See the [Round 291 review map](final-batches/batch-02-round291-inputspace-slide24-current-review.csv) and [native repair generator](repair_batch02_inputspace_slide24_native.py). The Batch 2 deck remains unaccepted.

### Historical Round 290 — native arrow-layer repair and fresh export at output 250

The revision-guarded native repair hid 19 malformed custom arrow paths on `p63`, added a transparent exact-Fall-PDF overlay containing only the 19 strokes and 19 arrowheads, and left text, labels, partitions, nodes, and panel editable. Native readback confirms the image at top-level element index 3, above the panel and below the black-box text and native diagram group. The connected helper saved a fresh 356-page PDF (8,870,826 bytes, SHA256 `2bce8c9088a9b1fd6573370dfb014cc5a80f9d81c39446101a8e04553ad3b79e`) but failed during full-deck rasterization; local Poppler rendered only page 250 at 150 dpi from that saved PDF. It was compared with exact Fall PDF page 23. See the [Round 290 review map](final-batches/batch-02-round290-inputspace-slide23-current-review.csv) and [tracked repair generator](repair_batch02_inputspace_slide23_arrows.py).

### Historical Round 289 — native arrow repair and fresh export at outputs 240–249

The existing full WIP remains in the project root. Native writes were revision guarded; 23 nested custom paths per slide were hidden, and an exact-source transparent PNG containing only 23 arrow strokes and 23 arrowheads was added to each state. Readback verified the object count and z-order. One connected PDF export saved a complete 356-page, 8,825,496-byte PDF at revision `5DC8m9Ccqq2VFA` (SHA256 `e4d281a0f34224c0ba21eaca634e74487552e92a47b86b166e538e5b2db79a1e`). The helper's bulk raster stage failed after saving the PDF; local Poppler rendered only pages 240–249 at 150 dpi. No second export, curl, or shell network download was used. See the [Round 289 review map](final-batches/batch-02-round289-inputspace-slide22-current-review.csv) and [repair generator](repair_batch02_inputspace_slide22_arrows.py).

### Round 288 — repair, readback, and review at outputs 225–239

The final Google PDF at revision `2mumkrZu10ORxg` is under ignored `out/.build/batch-02/round288-finalized/renders/`. Outputs 226–231 were repaired natively: deleting list bullets removed malformed imported glyphs, source-measured editable ellipses reproduce the markers, and the text/table remain editable. White masks left glyph fragments; bullet font-size edits did not reliably control marker geometry. Native readback later found one unintended bullet on output 231's formula paragraph; it was removed, and readback confirmed the formula text, five markers, no paragraph bullets, and 9 pt notes. A fresh export followed. Pages 225–239 were reviewed; outputs 231 and 239 were compared with exact Fall pages 19 and 21. Evidence is in `batch-02-round288-inputspace-slides18-21-current-review.csv` and the expanded source/build map. The request builder `repair_batch02_inputspace_slide19_bullets_native.py` is one-time; do not rerun its create requests on repaired slides. Continue at output 240. Keep Google calls serial with at least 5.5 seconds between calls.

### Historical Round 287 — output 217 portrait repair and review

Output 217's existing native portrait object did not paint in the Google PDF. A `BRING_TO_FRONT` request was a no-op; recreating the editable picture from a fresh Slides image reference at its existing frame made it visible. At revision `EWkPaIvan8PFWA`, native readback confirms `r182o217_portrait_repaired` and 9 pt notes. The fresh 356-page Google PDF is 8,307,726 bytes, SHA256 `4c1271b2123f4d839725394a9b13dbdad62256abe127072d645a67eb2bc8341f`. Outputs 217–224 were inspected in build order; output 224 was compared with exact Fall PDF page 17. All eight states pass focused review. The static pale-blue panel overlaps body text in the source and remains unchanged. See the [review map](final-batches/batch-02-round287-inputspace-slide17-current-review.csv) and [repair generator](repair_batch02_inputspace_slide17_output217_portrait_native.py).

### Historical Round 286 — output 216 native repair and export

Output 216 is source order 16 / exact Fall PDF page 16. The revision-guarded native update repaired editable photo `p56_i633` crop/position and editable Key Idea text `p56_i637` typography/geometry. Native readback confirms the crop and 36 pt text; the callout wraps to three source-like lines. The fresh connected Google export at revision `000Uwi0PTRs3rw` is 356 pages, 8,291,859 bytes, SHA256 `3377e7083f93be2017552cab6584d71ced044075a12cd8ed407211868baeb757`. Outputs 212–216 were inspected at 150 dpi against exact Fall PDF page 16 and the decoded build order. Focused review passed; see the [review map](final-batches/batch-02-round286-inputspace-slide16-current-review.csv) and [repair generator](repair_batch02_inputspace_slide16_native.py). The existing editable table-width redistribution is documented and remains an exception. Use the fresh connected Google export for visual review; helper bulk-raster timeouts do not invalidate a saved PDF, and focused local rendering from that PDF is the documented fallback. The export and focused render live only under ignored `.build`.

### Historical Round 285 — output 216 native repair queue (superseded by Round 286)

At the Round 285 checkpoint, output 216 / source order 16 / exact Fall PDF page 16 had editable photo `p56_i633` and editable Key Idea text `p56_i637`, but the picture showed a wide crop shifted about 58 pt right of the source portrait framing and the Source Sans Pro callout was 27 pt/two lines instead of the source-like three. Round 285 recorded the repair route: keep both objects editable, adjust only confirmed crop/geometry/style, read the native objects back, and export once after the repair set. Round 286 completed those steps and supersedes this queue; see its current evidence above.

### Historical Round 284 — current-WIP review of outputs 210–211

At revision `JXFwTOq9372CFw`, native readback confirms slides `r179o210` and `p55` at WIP positions 210–211, 22/23 editable elements, 3×5 tables, and 9 pt notes. The current 356-page Google PDF (8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`) was reused because no edit followed export. Both pages were rendered at 150 dpi and reviewed in order; output 211 was compared with exact Fall PDF page 15 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). First diagonal then completed X matches the decoded build and pilot order. The table-width redistribution is documented. See the [review map](final-batches/batch-02-round284-inputspace-slide15-current-review.csv). At that checkpoint, outputs 212–216 / source order 16 were next; Round 286 has since reviewed them.

### Historical Round 283 — current WIP review of output 209

At revision `JXFwTOq9372CFw`, native readback confirms `p54` at WIP position 209, 21 editable page elements, a 3×5 table, and 9 pt notes. The current 356-page Google PDF has 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`; it was reused because no edit followed export. Output 209 was rendered at 150 dpi and compared with exact Fall PDF page 14 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The existing table column redistribution (column 0 +30 pt; columns 1–4 each −7.5 pt relative to source) remains documented. See the [review map](final-batches/batch-02-round283-inputspace-slide14-current-review.csv). At that checkpoint, outputs 210–211 / source order 15 were next; later review is recorded above.

### Historical Round 282 — current WIP review of outputs 203–208

At revision `JXFwTOq9372CFw`, readback confirms table-column progression 1–5 and 9 pt notes on all six ordered states. The current 356-page Google PDF has 8,291,832 bytes, SHA256 `196130ae5c6746311a989e8c947a66c4cd74deac94b9af64cd270c9897c567e1`; it was reused because no edit followed the export. All six pages were rendered at 150 dpi and inspected in order; output 208 was compared with exact Fall PDF page 13 (source SHA256 `e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6`). The known table-width redistribution (column 0 +30 pt; columns 1–4 each −7.5 pt relative to source) remains documented. See the [review map](final-batches/batch-02-round282-inputspace-slide13-current-review.csv). At that checkpoint, output 209 / source order 14 was next; later review is recorded above.

### Historical Round 281 — current WIP review of outputs 198–202

At revision `JXFwTOq9372CFw`, native readback confirms the five ordered states and source-calibrated paragraph geometry. Pages 198–202 were rendered at 150 dpi and checked for cumulative order; final output 202 was compared with exact Fall PDF page 12. The bullet and text starts now align with the source. Google bullet markers remain slightly larger. The [review map](final-batches/batch-02-round281-inputspace-slide12-current-review.csv) and [repair generator](repair_batch02_round177_slide12_native.py) record evidence. Continue at output 203 / source order 13.

### Historical Round 280 — outputs 180–197

At revision `uqSebrNSO2wZJA`, native readback confirms the 18 states at their matching WIP positions. The fresh Google PDF has 356 pages, 8,291,840 bytes, SHA256 `6955b3aa24159a965d62c0a1d0ed676c456c2b154ba27924ba181e2e7f9ce70b`. Pages 180–197 were checked for state order; outputs 180 and 197 were inspected at 150 dpi, with the final state compared to exact Fall PDF page 11. The minor bullet-glyph size/left-position difference is documented; the editable text geometry and source order pass. The [review map](final-batches/batch-02-round280-inputspace-slide11-current-review.csv) and [repair generator](repair_batch02_inputspace_slide11_native.py) record evidence. Continue at output 198 / source order 12.

### Historical Round 279 — output 179

The revision-guarded native repair set updated the title to Source Sans Pro 59 pt, body to Source Sans Pro 36 pt, and callouts to Source Sans Pro 32 pt; it restored source emphasis/colors and independently aligned body `indentStart` and bullet `indentFirstLine`. Readback at revision `wKfi-QMudtNzZQ` confirms 12 elements and 9 pt note runs. The connected export/render helper used its bounded `include_base64:true` compatibility path and returned all 356 pages/images; the PDF is 8,292,978 bytes, SHA256 `d3b85ec2b5cf1bf1b751f5740eacc0cd586c49df692e093a7072950a12ef3e70`. Page 179 was rendered at 150 dpi and compared with exact Fall PDF page 10. The focused review passed, including the source’s intentional overlap and the documented editable arrow-stroke approximation. Full-deck acceptance remains open. See the [Round 279 review map](final-batches/batch-02-round279-inputspace-slide10-current-review.csv) and [tracked repair generator](repair_batch02_inputspace_slide10_body_font.py). No shell/network downloader was used.

### Historical Round 278 — review outputs 170–178

No native edit followed the Round 276 export, so its PDF remained current at `kamQ2zpk7TqJ5g`; no extra Drive export was needed. Nine pages were rendered locally at 90 dpi and compared in order with the fixed Round 112 nine-state pilot. The portrait-free text progression, both editable callout reveals, and arrow reveals match. Output 178 was additionally rendered at 120 dpi and compared with exact Fall PDF page 9. Current native readback on `p49` confirms the final editable objects and 9 pt notes. The straight editable arrow approximation for source hand-drawn texture remains recorded. See the [Round 278 review map](final-batches/batch-02-round278-inputspace-slide09-current-review.csv).


### Historical Round 277 — reuse the verified PDF for outputs 167–169

The native revision remained `kamQ2zpk7TqJ5g` after the Round 276 export. Reusing its current 356-page PDF avoided an unnecessary repeat export. The connected helper's saved PDF was complete although its bulk renderer failed; pages 167–169 were rendered locally at 120 dpi. Native reads confirmed slide IDs `r173o167`, `r173o168`, and `p48` at WIP positions 167–169, each with 9 pt notes. The ordered portrait-only, first-sentence, and completed narrative/code states match the fixed Round 109 pilot; the final state matches exact Fall PDF page 8. See the [Round 277 review map](final-batches/batch-02-round277-inputspace-slide08-build-review.csv). No additional Drive export or shell downloader was used.


### Historical Round 276 — bounded export and output-165–166 source-font repair

A fresh revision-guarded native readback at `kamQ2zpk7TqJ5g` confirmed the two editable source build states. The first narrative phrase had remained Arial in both states even though the Fall PDF and fixed Round 108 pilot use Source Sans Pro. Native text-style updates restored Source Sans Pro 36 pt to the leading phrase in both shapes; the orange `Saturday` run and Source Code Pro 29 pt code remain intact. The connected renderer first returned a Drive reference without a materialized workspace path. The documented bounded compatibility call with `include_base64:true` returned the complete PDF (356 pages, 8,292,972 bytes, SHA256 `6dc30fb0ca043386916f04d3f4dea86f62827889aa9429ce2784f9666576b052`). Its bulk `pdftoppm` stage failed, so pages 165–166 were rendered locally from the already-saved PDF. No second export, `curl`, or shell/network downloader was used. See the [Round 276 review map](final-batches/batch-02-round276-inputspace-slide07-font-review.csv) and [tracked native repair generator](repair_batch02_inputspace_slide07_source_font.py).

### Historical Round 275 — bounded export and output-164 font/indent repair

The connected Slides helper, using the bounded `include_base64:true` compatibility path, saved a complete 356-page PDF for revision `sLgtJlc4phuOHQ` (8,292,923 bytes; SHA256 `e2fcb41c4d92f3b0b4e0ee9758999ca67fa381805e3fed1adfb176b54a103f46`). Its whole-deck `pdftoppm` stage stopped, but direct local rendering of page 164 from that saved PDF succeeded. No second export or shell/network downloader was used. The repair preserved native text, restored Source Sans Pro and exact bold/blue runs, then adjusted paragraph `indentStart` to align text while keeping bullet markers stationary. Native readback confirmed the styles and 9 pt notes. See the [Round 275 review map](final-batches/batch-02-round275-inputspace-slide06-review.csv) and [tracked generator](repair_batch02_inputspace_slide06_font.py).

### Round 274 — bounded export, native repair, and focused review

The bounded connected `include_base64:true` export path produced the 356-page Google PDF. The helper's bulk `pdftoppm` stage stopped after rendering page 56, but the saved PDF was complete; page 163 was rendered locally from that PDF. No `curl` or shell/network downloader was used. Revision-guarded requests deleted five malformed imported custom paths and added 37 editable native line segments plus five editable arrowhead triangles. Native readback confirms revision `Jvpcpysb1COADQ`; the target page was compared against exact Fall PDF page 5. See the [Round 274 review map](final-batches/batch-02-round274-inputspace-slide05-review.csv) and [tracked generator](repair_batch02_inputspace_slide05_connectors.py).

### Historical Round 273 export path and connector repair finding

The connected Slides render helper's `include_base64:false` fetch returned a signed sediment file reference but no workspace path, so its materialization step could not finish. The bounded connected `include_base64:true` compatibility fetch returned the PDF payload; the trusted Slides file-receiver helper wrote it under ignored `.build`. No `curl` or shell/network downloader was used. The output-163 overlay trial was revision-guarded, inspected in a fresh Google PDF, then removed when the rendered geometry failed to align with the source. The cleanup export above is the historical Round 273 state. The PDF's 356 pages and checksum were checked, and the target page was rendered locally at 120 dpi.

## Round 272 — output 162 readback

Native `p44` at output 162 was read at revision `6EjxXjWAbA5FtA`; it contains six visible body paragraphs, no whitespace-only bullets, and 9 pt notes. The prior complete Google PDF at that revision was reused to compare page 162 with exact Fall PDF page 4. The Round 106 pilot cleanup was not needed in the full WIP. See the [Round 272 review map](final-batches/batch-02-round272-inputspace-slide04-review.csv).

## Round 271 — connected export and focused render evidence

The canonical Batch 2 WIP remains native Slides ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` directly in project root `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. The connected export helper produced the 356-page Google PDF (8,292,020 bytes; SHA256 `dd30a6b8c851a39d76f45ba419f99f69057d594f4936403e337b41d0089e05d5`) for native revision `6EjxXjWAbA5FtA`. Its bulk raster stage stopped after page 131, but the valid PDF was saved. Pages 111–161 were rendered locally from that same PDF at 120 dpi and reviewed; no second Drive export was needed. Keep this bounded local-render recovery when the PDF is valid and the presentation revision has not changed. See the [Round 271 review map](final-batches/batch-02-round271-inputspace-slide03-review.csv).

## Historical Round 270 — output 110 Google export evidence

The current native WIP revision `BaMq4HFJ2e5JVw` exported as a 306-page Google PDF, 7,972,039 bytes, SHA256 `6c7855d2087492f6ec281ec5f3283402a1949dac7570669a29edad403055aac4`. The connected Slides export/render helper used its bounded `include_base64: true` path; no shell/network downloader was used. Page 110 was rendered at 120 dpi and inspected against exact Fall PDF page 2. The 41/37 pt editable bullet styles and mixed text emphasis read back natively. The small vertical baseline offset is retained as an acceptance exception; no clipping or overlap was seen.

## Historical Round 269 — output 109 Google export evidence

The final native Batch 2 revision `WfP3ruy8VZOcVw` exported as a 306-page Google PDF, 7,972,051 bytes, SHA256 `8e08a0b4d265eade425cbe548ed43af5385943cd137b8ca7a638db51df37776f`. The bounded connected Drive fetch returned `b64_string`; local PTY transfer used wrapped chunks without a shell/network downloader. Page 109 was rendered at 120 dpi and inspected against exact Fall PDF page 1. This is focused review; no full-deck visual pass is claimed.

## Historical Round 268 — outputs 102–107 Google export evidence

Native Batch 2 revision `7HZuMouqKGJUNQ` exported through connected Slides/Drive tools as a 306-page PDF, 7,971,931 bytes, SHA256 `8e31eb8c48e4db22b3b6ec4e0868ce9394b91b20c7cdfd294a1d01b358dd9fe7`. The bounded connected fetch returned `b64_string`; it was decoded locally through a PTY in wrapped chunks without using a shell/network downloader. Pages 102–107 were rendered at 120 dpi and inspected against exact Fall PDF page 37. Keep focused renders and full PDF only under ignored `.build`; no full-deck visual pass is claimed.

## Historical Round 267 — outputs 99–101 Google export evidence

The final Google export at revision `U16Bk27o1OUmlA` has 301 pages, 7,965,362 bytes, SHA256 `097372499b19827fae5489466936f96cc76cd856defefc771b472847d74eb2fb`. It was materialized through the connected Drive tool’s bounded `include_base64: true` path; no shell/network downloader was used. Pages99–101 were rendered locally at120 dpi and compared with Fall PDF page36; focused visual review passed. The complete export is fresh evidence; no full-deck raster sweep has been claimed for this round.

## Historical Round 266 — outputs 96–98 export evidence

The connected Slides export/render helper returned a valid 299-page Google PDF (7,962,161 bytes; SHA256 `d3ec9a8904146d3bb568cc6ca1d3c901b51547902cf78e947f185da385cad288`) and rendered all 299 pages at 36 dpi. Pages 96–98 were rendered separately at 120 dpi and checked against Fall PDF page 35. Focused visual review passed. The PDF uses the 0.80-alpha editable wash, source-exact logo-region picture, and transparent chain-logo replacement.

## Historical Round 264 — output 94 export evidence

The connected Slides export helper saved the complete 297-page Google PDF (7,935,130 bytes; SHA256 `d4440865012255d832fdeb2e45b7b5e3ef770fab5cea4a1530e14d6b185d769d`). Its bulk raster subprocess stopped after page 48. The focused page 94 was rendered locally at 150 dpi and compared with available Fall PDF page 33; the text geometry/wrapping and diagram pass. The full PDF remains valid evidence despite the incomplete bulk raster pass.

## Historical Round 263 — output 93 export evidence

After native repair and readback, the connected Slides export helper returned a valid 297-page Google PDF (8,012,120 bytes; SHA256 `8109dc047ff69db393bc5ee4be47e17a7797292e5a7d951c4b3ad5271f6b9fc5`). Its bulk Poppler raster subprocess stopped after page 52. The saved PDF was still authoritative and page 93 was rendered directly at 150 dpi, then inspected against `slides/f26-pdfs/03-408st-Test-Anatomy.pdf`, page 32. Keep using focused rendering for evidence pages when the helper's all-page raster step stops; do not mistake the raster helper failure for an incomplete PDF export.

## Round 262 — Test Anatomy source slide 31, output 91 source-wording correction

The exact Fall source shows “of faults are were integration-related³,” with “are” struck through and “were” retained. Round 261 had dropped “were” and its strike-through; Round 262 repaired native `p32_i549` in place using the tracked [repair generator](repair_batch02_test_anatomy_slide31_native.py), preserving editable text and styling only `are` with strikethrough. Native readback at revision `UQseosHev_Xl9w` confirms the exact wording/format and 9 pt notes. The fresh Google export is 297 pages, 8,069,295 bytes, SHA256 `b583ee885042a3f1f854914cac3d3e595b00af02e09876c034741c3acdcd38c9`; the saved PDF was inspected at 150 dpi on page 91 against Fall PDF page 30. The helper’s whole-deck raster stage failed after producing a valid PDF; a focused Poppler render verified page 91. See the [Round 262 correction review](final-batches/batch-02-round262-test-anatomy-slide31-correction-review.csv). This correction supersedes Round 261’s preliminary PASS; no slide-specific exception remains. Continue at output 92 / source order 32 / exact Fall PDF page 31.


The round-specific Drive records below are historical evidence. Follow this current-use checkpoint and `out/PLAN.md` for the live deck state and next work.

## Round 262 — Test Anatomy source slide 32, output 92

Round 262 repaired and reviewed output 92 / Test Anatomy source slide 32 / exact Fall PDF page 31. The source audit records zero decoded build events/chunks and no transition, so this is one static state. Native `p33` retains the editable title, body, callout text/card, percentage, and citation, plus separate editable anatomy and comic pictures and a 0.80-alpha wash. Google import had lost the wash, substituted Arial, wrapped the callout, split the percentage, and generated citation marker `1.`; the native repair restores the wash and Source Sans Pro styles, source-matched callout with editable struck-through “are” and retained “were,” fit for `25%`, and explicit editable citation number `3.`. Native readback at revision `1Y7-W5FRl6TzHw` confirms the exact callout run formatting and 9 pt notes. The latest 297-page Google PDF is 8,066,648 bytes, SHA256 `ed84b074e1a18ab68a394e1f4ed3e179b7eac9aa963dad260ec9e9cad4d20d16`; page 92 was rendered at 150 dpi and compared with exact Fall PDF page 31. The helper’s bulk raster step failed after saving the PDF; the focused page render verified it. See the [Round 262 output 92 review](final-batches/batch-02-round262-test-anatomy-slide32-review.csv) and [tracked native repair generator](repair_batch02_test_anatomy_slide32_native.py). Continue at output 93 / source order 33 / exact Fall PDF page 32.

## Round 261 — Test Anatomy source slide 31, output 91

Output 91 is one static state for Test Anatomy source order 31 / exact Fall PDF page 30; the Keynote records zero build events/chunks and a 2-second Magic Move transition, which is removed from the static Google output. The [tracked native repair generator](repair_batch02_test_anatomy_slide31_native.py) repairs editable image layering, the faded anatomy background, title/body/callout placement, citation layout, and the imported citation number. Google’s automatic list marker rendered `1.` although the exact source says `3.`; the native repair removes the generated bullet and adds an editable `3.` text object. Native readback at revision `b69oZQrIFR7FcA` confirms 297 ordered slides, native `p32` at WIP page 91, and all note runs at 9 pt. The fresh 297-page Google PDF is 8,069,197 bytes, SHA256 `e410544fdd69dc7cc06077de8aa40ab8e05cf0acf2e210644a19a8d7beeeefca`; page 91 was rendered at 150 dpi and inspected against exact Fall PDF page 30 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). The [one-row review map](final-batches/batch-02-round261-test-anatomy-slide31-review.csv) and [356-row live map](final-batches/batch-02-expanded-slide-map.csv) record source/native alignment and evidence. This preliminary pass was superseded after a closer source check found the struck “are” and retained “were”; Round 262 repaired and verified that wording. See the Round 262 correction review above. Continue at output 92 / source order 32 / exact Fall PDF page 31; Batch 2 remains unaccepted.

## Round 260 — previous verified live WIP state

The canonical native WIP was edited in place and read back at revision `0i912R7PZDWh3g`, with 297 ordered slides. The eight Test Anatomy states occupy pages 83–90, ending with retained `p31`. The fresh Google PDF has 297 pages, 8,063,726 bytes, SHA256 `7d490ccc1d08c8d93e1a16d71b14763806a7ac88dc07d4cc88b1aba874516b23`; pages 83–90 were reviewed against exact Fall PDF page 29. The map has 297 contiguous live positions and 59 unintegrated output rows. No permission approval is pending.

## Round 259 — previous verified WIP state

The connected Slides read for native `p30` succeeded and returned the same deck revision `je_Fbhs539Wopw`, with 290 ordered slides. The slide is WIP page 82 / source candidate 29; its title and source picture objects are present and speaker-note runs read 9 pt. The unchanged Round 257 Google PDF remains the latest export: 290 pages, 8,050,311 bytes, SHA256 `1413ef2b8e1090c83bd3f3a44f51c631f6c4b7e1d634746e6da710b60356fbbe`. No new export was needed because the deck was not edited. The page 82 image was visually compared with exact Fall PDF page 28 and matches without a visible difference. Continue at output 83; see the [active diagnostic](final-batches/batch-02-diagnostic.md) and [plan](../PLAN.md).

## Round 258 — previous verified WIP state

Round 258 verified native `p29` at WIP page 81 / source candidate 28, with title/picture objects and 9 pt notes. Google PDF page 81 visually matched exact Fall PDF page 27. The same revision/PDF remains current after Round 259.

## Round 257 — previous verified live WIP state

A fresh project-root listing and exact metadata previously confirmed the canonical WIP ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` and parent folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. Round 257 verified 290 ordered slides at revision `je_Fbhs539Wopw` and reviewed outputs 78–80. Those facts remain current after the Round 258 read; no Drive call in either round returned 404.

## Round 256 — verified project-root access and output 77 PDF review

Fresh Drive metadata readback confirmed project folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, and confirmed the WIP ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` is a native Google Slides file directly inside that folder. Native presentation and slide reads, revision-guarded writes, and a fresh PDF export succeeded; no call returned 404. If a 404 recurs, compare the exact ID in the request with the canonical saved link and fresh project-root metadata before diagnosing access or connection. Correct any copied-ID error and retry a read. Keep the 5.5-second spacing between Drive calls.

On 2026-12-03, the user explicitly authorized a disposable Drive permissions test. A native Google Slides file was created in the project folder using `create_file`, renamed using `update_file`, and permanently deleted using `delete_file`. All three operations succeeded. The test file was `1vIDfR2WCy8ukHqGIrBN1qlbMFJ0YQWGbP2tR-4vTOhY`; the production WIP was not renamed, moved, or deleted. This verifies file creation, rename, and delete access in the project folder despite the connector omitting the corresponding capability fields from metadata.

The Round 256 Google PDF export (288 pages, 8,047,679 bytes, SHA256 `d0b61069ce8f3be830820d2938f5845f9731bc86cf5d4bb411880196e48391c6`) was obtained from the connected Drive export and fetch tools and locally inspected at page 77. The bounded `include_base64: true` compatibility path returned the PDF bytes; no shell or network downloader was used. See the [Round 256 review map](final-batches/batch-02-round256-test-anatomy-slide26-review.csv) and [native repair generator](repair_batch02_test_anatomy_static_slide26_visual.py).

Output 68 / native `p25` is Test Anatomy Keynote source order 24 / exact Fall PDF page 23. The source-node audit confirms zero build events, chunks, or transitions, so preserve one static state. The tracked [title fit](repair_batch02_test_anatomy_slide24_titles.py), [editable olive bullet repair](repair_batch02_test_anatomy_slide24_bullet_colors.py), and [source-aligned bullet text](repair_batch02_test_anatomy_slide24_bullet_alignment.py) repair the existing WIP in place. The two-line headline overflow was corrected while preserving separate editable title, suffix, and superscript number. Source-green second-level bullets were rebuilt as five editable `#4D6600` circles; their text paragraphs have no list glyph and align at the source x=122.6 pt column. The primary Driver/Stub bullets remain native list paragraphs. The footer citation, body text, 3 component boxes, labels, and dashed arrows remain native; no slide image fallback was used.

Fresh native readback confirms 281 WIP slides at revision `eGpJyi6IoVLjAw`, output/page 68 is `p25`, the slide has 29 editable elements and zero image elements, and speaker notes are 9 pt. The fresh Google PDF has 281 pages, 8,037,237 bytes, SHA256 `b389cb68cf41907481ddadf987cddedba737ac9a58ae6d198408d341db2bf0c8`. The export helper saved the PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered page 68, then it was inspected against exact Fall PDF page 23 (source SHA256 `1d41fb6a6f4971dce40a0c90be1c77b4b036900461546c2dd47c6809014697e8`). Title and subtitle one-line wraps, body line breaks and indents, bullet colors, citation, component boxes, labels, and dashed-arrow direction pass focused review. See the [review row](final-batches/batch-02-round254-test-anatomy-slide24-review.csv) and the [356-row source/build map](final-batches/batch-02-expanded-slide-map.csv). The WIP has 281 ordered slides; 75 map rows still lack a live position. Continue at output 69 / source order 25 / exact Fall PDF page 24, with eight cumulative build states. Batch 2 remains unaccepted.

## Round 253 — Test Anatomy static source slide 23, output 67

Output 67 / native `p24` is Test Anatomy Keynote source order 23 / exact Fall PDF page 22. The source-node audit confirms zero build events, zero build chunks, and no transition, so preserve one static state. The [tracked visual repair generator](repair_batch02_test_anatomy_static_slide23_visual.py) removes the import-only blank paragraph and bullet indent, restores 36 pt Source Sans Pro with the source blue/bold “Doubles” run, and aligns a transparent editable text box to the source. A first export revealed that the 450 pt imported box still wrapped “choose”; widening to 480 pt restored the exact three-line headline without moving the editable poster image. Native readback at revision `lCLL2S5MClSgyw` confirms the 2-element slide: editable poster `p24_i497` plus headline `p24_i498`; speaker notes read 9 pt. The fresh Google PDF has 281 pages, 8,093,529 bytes, SHA256 `9addb7288c1e30b44c2e47ec77d22ea9bbffd0e054363b262d2496ec118abc99`; page 67 was locally rendered after the full-deck helper raster step stopped, then compared to exact Fall page 22. Poster brightness/crop and headline placement align closely, with no clipping or overlap. See the [review row](final-batches/batch-02-round253-test-anatomy-slide23-review.csv). The live map remains 281 unique contiguous positions, with 75 of 356 output rows unmapped. Continue at output 68 / source order 24 / exact Fall PDF page 23.

## Round 252 — output 60 Google build expansion, geometry repair, and review — Test Anatomy source slide 22, outputs 60–66

Outputs 60–66 are the seven ordered cumulative states for Keynote source order 22 / exact Fall PDF page 21. The [tracked native repair generator](repair_batch02_test_anatomy_slide22_native.py) duplicates the full final state, removes future list content at exact paragraph boundaries, and repairs the two editable list-box widths after export showed “Easier fault isolation” and “No false negatives” wrapping. State order is arrow, three right-side list paragraphs, then three left-side list paragraphs. Native readback at revision `RQiPY6Q2Y7_XrA` confirms the six clones and retained final slide in WIP pages 60–66, editable title/body/list/arrow/rule, 0.80-alpha editable image wash, and 9 pt notes on every state. The fresh Google PDF has 281 pages, 8,093,493 bytes, SHA256 `83176b49e911e5254184d6c23822fff14198fc872c9348f0f36dd932bed532ff`. The Slides helper saved the valid PDF but failed during full-deck `pdftoppm`; local `pdftoppm` rendered pages 60–66, which were inspected against the exact Fall PDF. The list widths now keep both longest phrases on one source-like line. See the [seven-row review map](final-batches/batch-02-round252-test-anatomy-slide22-review.csv). The 356-row live map now has 281 unique contiguous WIP positions and 75 unmapped rows. No Drive calls returned 404; the current project-root, Slides, and Docs reads succeed. Continue at output 67 / source order 23 / Fall PDF page 22.

## Round 251 — output 59 Google repair and review

Fresh project-root metadata confirmed the canonical WIP ID and parent before the native read and writes. The title still identifies Batch 2 as WIP. The existing WIP remains 275 slides at revision `7v4GirVcHJhUbQ`; native readback, revision-guarded edits, and connected Google PDF export succeeded, with no 404. The 275-page export is 8,078,834 bytes, SHA256 `e2f7ba37686f865f79cc98ab955a4006d7357dab2d1424b1095b9e479f4f7c03`. We rendered and inspected page 59 against exact Fall Test Anatomy PDF page 20. The [tracked repair generator](repair_batch02_test_anatomy_static_slide21_visual.py) and [review row](final-batches/batch-02-round251-test-anatomy-slide21-review.csv) record the editable repair and readback. When a 404 occurs, double-check the exact requested ID against fresh root metadata or the canonical link, correct copied-ID mistakes, and retry a read before diagnosing connector access; continue local work while resolving it.

## Round 237–238 — Correcting the WIP ID

**404 triage rule:** when a Drive or Slides request returns 404, verify the exact file or presentation ID against fresh metadata from the CS 408 project folder or the canonical saved link before retrying. Check spelling, punctuation, and copied IDs in scripts. A malformed ID can look like missing access; one 404 is not evidence that the connector is disconnected. Correct the ID, retry a read, and continue local work while respecting the serial-call interval. Never probe unrelated Drive items. The earlier Round 237 failures came from an extra hyphen in a stale saved presentation ID; checking project-root metadata exposed the canonical ID. Always compare the whole ID character-by-character, not just the title, then retry one read.

The earlier 404 reports came from a malformed saved presentation ID containing an extra hyphen. The project-root listing returned the canonical ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs` with title `CS408 Batch 2 - WIP - needs fixes` and parent folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. On Round 238, Drive metadata and native Slides `get_presentation` both succeeded; Slides readback confirmed 250 slides at revision `84kxTfYwAIxq_w`. The error was the saved link, not a pending connector approval or verified file-level access problem. The canonical link is the only one to use going forward.

The original Round 237 retry used the malformed ID copied from stale scripts and therefore returned 404 without changing the WIP. Round 238 corrected the reference; metadata and native Slides reads then succeeded. The failures were a link typo, not proof of missing Editor access.


## Round 247 — Batch 2 build expansion and page-order check

Native Drive/Slides reads, revision-guarded writes, and a fresh Google PDF export succeeded; no recent call returned 404. Outputs 47–51 were read back and visually reviewed against exact Fall PDF page 16. The 271-page PDF is 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`. The bulk renderer stopped at 58 pages, but pages 47–51 were rendered and inspected. The same round used native order evidence to correct output 9 / `p4` from a duplicate page-8 map position to page 9; all 271 live map positions are now unique and contiguous. See the [Round 247 build review](final-batches/batch-02-round247-test-anatomy-slide17-review.csv) and [order reconciliation](final-batches/batch-02-round247-live-order-reconciliation.csv).

## Round 246 — Batch 2 output 46 export and review

The canonical WIP native read, revision-guarded visual repair, native readback, and fresh connected Google PDF export all succeeded. No recent Drive call returned 404. The PDF is 267 pages, 8,036,380 bytes, SHA256 `c19734c64c6c469ef59dec00b6c790d6cd7f2f19354ee263622c64219212b8fc`. The helper saved the complete PDF but the full-page renderer stopped after 58 PNGs; the page 46 PNG was produced and inspected locally against exact Fall PDF page 15. For 404s, verify the exact ID against fresh metadata or the canonical link before treating it as an access problem. See [Round 246 review map](final-batches/batch-02-round246-test-anatomy-slide16-review.csv).

## Round 245 — Existing Test Anatomy slides 12–15 visual repairs

The canonical root WIP's native reads, revision-guarded write, and export succeeded; no 404 occurred. The full deck is 267 slides, revision `VzQEExqA9eE5Kg`. The four visual repairs move images behind translucent white overlays and restore title/content z-order while keeping the original editable objects. The connected Slides export helper saved a 267-page, 8,036,340-byte PDF (SHA256 `38fc1f38eb649542f17b3bf56f4f93da9160d9ecaf99938407086523993fddd9`). Its full `pdftoppm` stage failed; local focused renders of pages 42–45 succeeded, and all four were compared with exact Fall pages 11–14. No Drive call in these rounds returned 404. The [repair generator](repair_batch02_test_anatomy_static_slides12_15_visual.py) and [review map](final-batches/batch-02-round245-test-anatomy-slides12-15-visual-review.csv) record the edit and evidence.

## Round 243 — Test Anatomy source slide 10 cumulative definition states

Outputs 31–35 are five inserted states before retained output 36 (6/6), all derived from the editable dictionary shape on native `p11`. The [tracked native generator](repair_batch02_test_anatomy_slide10_native.py) clones the actual live element IDs, moves clones individually to preserve source order, trims at verified paragraph boundaries, and restores image/title layering with a white wash over the background and editable content in front. Native readback confirms the six cumulative paragraphs, 9 pt note runs, pages 31–36, and source order. The fresh 267-page Google PDF (8,036,227 bytes; SHA256 `5cd455f32faec02da412418fa3be4e4377ffd1fd049daa4e92988857ff058847`) was inspected on pages 31–36 against exact Fall PDF page 9. The retained final state matches the source. See the [six-output review map](final-batches/batch-02-round243-test-anatomy-slide10-review.csv).

## Round 244 — Test Anatomy source slide 11 cumulative case-anatomy states

Outputs 37–40 are four inserted cumulative states before retained output 41 (5/5), cloned from native `p12` using the freshly enumerated title, image, code, body, and rule IDs. The [tracked generator](repair_batch02_test_anatomy_slide11_native.py) trims the editable five-paragraph text at verified boundaries, removes each empty terminal bullet with `deleteParagraphBullets`, moves the anatomy image behind a pale wash, and brings editable title/code/body/rule to the front. Native readback confirms outputs 37–41 are ordered, all note runs are 9 pt, and the wash has 0.80 alpha. The fresh 267-page PDF listed above was inspected on pages 37–41 against exact Fall PDF page 10; all five states progress title, setup, run, check, cleanup, and final output 41 matches the source. See the [five-output review map](final-batches/batch-02-round244-test-anatomy-slide11-review.csv). The export helper saved the valid PDF but its full-deck `pdftoppm` phase failed; `pdfinfo` confirmed 267 pages and focused local renders of pages 31–41 succeeded.

## Round 242 — Test Anatomy slide 7 paragraph builds

Outputs 22–27 were created from native final state `p8` and moved one at a time before it. Google Slides initially inserts each repeated duplicate immediately after the source, so a batch move list in intended clone order can be rejected as not matching presentation order. Move each clone separately, after structural readback, at the incrementing insertion index; then verify the whole order. The generator uses exact live slide and element IDs. Partial states trim text at paragraph boundaries and preserve the required terminal newline. Native readback confirms cumulative text and 9 pt notes. Output 22 needed `deleteParagraphBullets` on its terminal empty paragraph; inspect rendered PDF because the API object read alone did not reveal the stray bullet. The re-exported page and PDF text confirm only the intended `Last Time:` bullet remains. See the [generator](repair_batch02_test_anatomy_slide7_native.py) and [seven-row review map](final-batches/batch-02-round242-test-anatomy-slide7-review.csv).

## Round 241 — Test Anatomy source slide 5 repair and build insertion
When `duplicateObject.objectIds` is supplied, build its map from IDs returned by a fresh native slide read, recursively including group children and any previously generated page elements. Do not map an assumed numeric ID range: gaps are normal, and the Round 241 attempt that included nonexistent `p6_i318` returned HTTP 400. The corrected map covered the 222 actual source child IDs, after which duplicate, reorder, and future-group deletion succeeded in one revision-guarded batch update.


The WIP's source slide 5 final state, `p6`, contained 23 malformed imported connector objects. Using exact Fall PDF page 5, the tracked [Round 241 repair generator](repair_batch02_test_anatomy_slide5_diagram.py) replaced them with 140 editable curve segments, six editable straight segments, and 23 editable arrowheads. It retained the native title, code, labels, nodes, target, legend, and 9 pt notes. The tracked [first-build generator](repair_batch02_test_anatomy_slide5_first_state.py) duplicated that repaired layout, removed only future group 388, and inserted output 19 before output 20. Native readback at revision `kjixf79Il24qEA` confirms 252 slides, correct order, group 388 absent on page 19, and 9 pt note runs on both states. The connected helper materialized the fresh Google export (252 pages, 7,992,474 bytes, SHA256 `70da1a66a0729c87a79d25b45a7dd04c6c09fc7ca227d80fc24f72cc0ee86243`); its full-deck rendering failed, so local `pdftoppm` rendered pages 19–20 and those were compared with exact Fall page 5. See the [two-output review map](final-batches/batch-02-round241-test-anatomy-slide5-review.csv). The 404 incident was a malformed saved ID; current canonical Drive/Slides access succeeds. The usage helper still exits while opening the Codex CLI status screen; STATUS now records the needed platform approval before its elevated retry.

## Round 239 — Test Anatomy connector repair and export

The corrected generator reconstructs 20 PDF cubic connectors as 140 editable line segments, adds all three straight source connectors as six editable line segments, recreates 23 arrowheads as editable triangles, and deletes the extra malformed imported object `*_i306`. Native readback confirms this object set on outputs 10–18 with no images and no slide-count/order change. A fresh Google export has 250 pages (7,971,638 bytes; SHA256 `0243ddb2199f2c03fafebbb39b4d6204b8dd71a602b914e70825e85a09b6c13f`). The Slides helper materialized the PDF but its full-deck `pdftoppm` stage failed after rendering the first pages; `pdfinfo` confirmed 250 pages and a direct local `pdftoppm -f 16 -l 18` render succeeded. Output 18/WIP page 17 was compared to exact Fall Test Anatomy PDF page 4. When this helper pattern recurs, retain the PDF it already saved and render only affected pages locally; do not export again just to work around the bulk-render failure. See the [Round 239 repair map](final-batches/batch-02-round239-test-anatomy-path-repair.csv).


Keep durable scripts, maps, manifests, and compact reports in Git. Generated
PPTX/PDF/render outputs belong under ignored `out/.build/`; historical local
artifact paths in round records may not exist in a fresh checkout. After
recording visual findings and checksums in durable records, remove disposable
PNG renders/contact sheets; retain repair/source PNGs that active scripts still
consume until they are regenerated or no longer needed.

### 2026-12-02 — Recover render space before retrying the Google export

The first full-PDF materialization failed with only about 716 KB free in the
workspace. After confirming the visual findings were already recorded, 29,083
generated render PNGs under ignored `out/.build/` were removed, freeing about
5.865 GB. No source, PPTX, or PDF was deleted. The connected export and full
297-page render then completed. When workspace space blocks an export, first
check that disposable PNG findings are saved in durable maps/runbooks; remove
only generated PNGs inside ignored `.build` that no active repair script needs,
then re-export and inspect the affected pages. Keep source assets, repair
inputs, PPTX candidates, and PDFs.

Use this guide for the part of the conversion that runs in Google. The
local PPTX and the page map identify the exact test input. A native Google
Slides copy and its PDF record what Google imported for that round. The
Google-import evidence documented here includes Rounds 5–25 and Round 28,
plus full-batch repair/export work in Rounds 29–35. Rounds 37–39 refreshed the
local Batch 1 build map and source repairs; they made no full-batch Slides
write. Round 43 later integrated the mapped build states; Rounds 45–46 record
the final native order and notes verification in the same WIP. Round 58
accepted Batch 1 and started Batch 2; this current state supersedes the older
pending-status snapshots later in the guide. Round 47
completed the first full-deck visual scan; Round 49 recorded the pre-repair
272-page comparison. Round 50 records the previous native fixes; Round 51
records the Introduction build repair, and Rounds 53–56b record the latest native
Fault/Error repairs, export, and full-page review. Rounds 48–50 also
document the verified native Slides comment workflow and follow-up user
confirmation. The current session and Batch 2 WIP checkpoint is in
[Verified for this project](#share-and-connect-the-folder); detailed current page-repair
evidence is in the [Round 191 runbook entry](SLIDE_CONVERSION.md#round-191--input-space-slide-25-output-253-focused-review-passed).
The remaining round records are historical technical evidence; use the current
plan and diagnostic for active work.
Rounds 26–27 expanded the local Batch 1 candidate; Round 28 verified the five
page 2–3 states and three page 27 states in an 8-slide native pilot. Round 29
repaired output pages 2 and 64 directly in the same full WIP. The fresh
142-page Google PDF was inspected against exact Fall cover references; its
native revision and checksum are recorded in that historical checkpoint and in the
[Round 29 runbook entry](SLIDE_CONVERSION.md#round-29--batch-1-cover-photo-and-panels-in-full-wip).
Round 16's Test Anatomy repair
pilot is complete: native readback confirms 38 ordered slides, and all 38
Google PDF pages have close visual review. Its final PDF is 5,101,352 bytes;
the map, contact sheets, and slide 25 repair comparison are saved with the
pilot. Round 12 revision 2 is a technical pilot
for rebuilding four older TCM pages; those pages are not selected for final
content. See the
[readback and visual review](SLIDE_CONVERSION.md#round-12--editable-test-case-minimization-supplement).
An early diagram-editability pilot is
[Round 11 revision 4](SLIDE_CONVERSION.md#round-11--cfg-label-fit-with-original-fonts).
Native text edit/readback was separately verified on a disposable Round 10
copy and on the requested Round 4 deck. A reversible vector-position edit
was also tested on a disposable Round 11 copy; its arrow line-style update
failed. Rounds 17 and 21 verified native `DOT` outline updates on freeform
banner shapes. Round 21 applied the repair to all six slides in a mixed-build
pilot; the evidence and limits are recorded below. The current Batch 1 divider
and grading-table imports are recorded in Rounds 24–25 of the conversion
runbook. Rounds 26–27 expanded the local candidate with page 2–3 and page 27
states. Round 28 verified these eight states in a small native pilot. Round 37
records the 272-slide local candidate and complete 52/52 build dispositions;
Round 39 adds local repairs for Fault/Error PDF pages 24, 61, and 69. The
Round 43 section below records their later structural integration into the
same root WIP and its current intermediate order.

**Connector check before the Round 23 full-deck upload (November 27, 2026):** read-only listing works
for the exact shared project folder. The folder listing returned its `Pilots`
subfolder; a second paced listing returned the pilot presentations. The
visible project root had no batch deck at the time, before the full working
copy was uploaded; the nested
`Pilots` folder includes the Introduction page 4, 6, 15, 17, and 18 build pilots,
the separate page 17 repair pilot, and the Fault/Error page 68 repair pilot. The calls were
serialized with at least six seconds between Drive operations. This supersedes the
earlier transport failure below; it was connector-session behavior, not a
Google permission denial or API rate limit. Continue using one Drive call at a
time and keep the same pacing before larger imports, exports, or readbacks.

## Share and connect the folder

1. Use a dedicated Google account for the slide work. In Drive, keep the
   [CS 408 test folder](https://drive.google.com/drive/folders/16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn)
   set to **Restricted** and share it with that account. **Viewer** is enough
   for inspection. Use **Editor** when the account needs to add or change
   test decks. The connector follows the account's Google permissions,
   including any other files the account owns or can open. Keep the
   dedicated account's access limited to the project.
   [Google Drive folder permissions](https://support.google.com/drive/answer/7166529)
2. In ChatGPT, open **Plugins**, find **Google Drive**, and select **Connect**.
   Sign in as the dedicated account in Google's browser authorization flow.
   Complete any consent prompts there and keep passwords and tokens out of
   the conversation and repository.
   [Google Drive setup in ChatGPT](https://help.openai.com/en/articles/10929079)
3. In Codex, paste the exact folder link and ask **“List the files in this
   folder using Google Drive.”** A successful list verifies folder access
   from that session. Check the native deck's outline separately to verify
   that the session can read Slides.

## If a Codex session cannot open the folder

- Open the link in Drive while signed in to the connected Google account.
  If Google denies access, check the folder share for that account.
- If the folder opens in ChatGPT and Codex reports that Drive is
  unavailable, check that the same ChatGPT workspace has the plugin
  installed and enabled. In the Linux CLI, `codex login status` checks
  the sign-in method and `codex plugin list` checks plugin availability.
  If the session started before installation, retry the same prompt in a
  fresh session launched with `codex -C /home/antoniob/git/cs408`.
  [Codex plugin setup](https://learn.chatgpt.com/docs/plugins)
- Use the folder link directly in the prompt if `/apps` or the **Sources**
  menu is absent. After installation, the connector became available in
  the existing CS 408 session and the plain-link test worked. It required
  no second Google sign-in.
- If the file list succeeds and a Slides action fails, record which
  action failed and its error. Folder listing, outline reads, edits,
  imports, and exports can have different permissions or availability.
  For a large deck, use the presentation outline to check the slide
  count and order. The outline worked for Round 4 after the presentation
  read returned an internal error.
  [Google Drive troubleshooting](https://help.openai.com/en/articles/10929079#troubleshoot-google-drive)

## Historical verified evidence (superseded by Current use above)
Batch 1 is accepted; Batch 2 remains active and unaccepted. Round 247 inserted outputs 47–50 as cumulative states 1/5–4/5 and retained native p18 at output 51 as 5/5; pages 47–51 were reviewed against exact Fall Test Anatomy PDF page 16. The root WIP [CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit) has 271 ordered slides at revision `K7t2tXo2KwBuUA`. The fresh Google PDF has 271 pages, 8,050,232 bytes, SHA256 `199c98f9a96e26de47f12d97bd98ff91bcbab4019d9d334ee6f6fc7f87c8a23b`; pages 47–51 are visually reviewed, notes read at 9 pt, and source objects remain editable. The helper stopped bulk rendering after 58 PNGs, but all five target page images were produced and inspected. Native readback confirms their order. The map now has 271 unique, contiguous live positions; 85 of 356 output rows still lack live WIP positions. Round 247 also corrected output 9 / p4 from a duplicate page-8 assignment to page 9, based on fresh native order readback. No Drive or LibreOffice permission is pending; the sandbox usage run failed at 14:47 while loading Codex `/status`, and the platform-escalated retry at 14:58 timed out; current percentages are unavailable (last successful 97%/100% is historical). Recent canonical Drive reads, writes, and exports succeeded; no recent request returned 404. Continue at output 52. Full-batch review, output 298 exact-source comparison, notes audit, exceptions, and acceptance remain open.

**Round 209 repair/export lesson:** a native font-family readback is insufficient to establish the font the Google PDF actually uses. For output 275, Google retained `Menlo` as an editable family value but exported Times New Roman; the PDF embedded font list exposed that substitution. Project-verified Source Code Pro embedded and matched the source code's horizontal metrics. Also compare the full bounds of a native text-box outline: the imported outline was too wide/tall while its editable text itself was positioned correctly. Hiding only that outline and rebuilding the dashed frame as a separate native rectangle preserved the code and image editability. The final frame was within 4 px of the exact source on all edges. See the [Round 209 review](final-batches/batch-02-round209-slide32-review.csv).

**Earlier same-session checkpoint — 2026-12-01 03:41 Indianapolis:** Google Drive “Allow all tools” and the session-wide project LibreOffice headless authorization were active. A sandbox usage-helper attempt at 03:37 exited while loading the Codex CLI status screen; after STATUS recorded it, the approved platform command flow succeeded at 03:41 with `5h 99% left · weekly 17% left`. At that time, the Batch 2 WIP was revision `GDKEFNGuy3VzUg`, and Round 161 was the latest Google PDF. Later R162–R180 work supersedes that deck state. See the [Round 161 review map](final-batches/batch-02-round161-slide46-review.csv) for the historical evidence.


**Historical authorization-helper record (November 29, 2026):** listing the exact
project folder works, and the native Google Doc `STATUS` has been read and
edited there. The user changed the Google Drive plugin setting to “Allow all
tools”. This setting does not change the working scope: use Drive for this
project only within the documented CS 408 folder. The separate session-wide
authorization for project `libreoffice --headless` commands is active. The
latest sandbox attempt at 02:02 UTC failed while the Codex CLI loaded its
status screen. After STATUS recorded the failure and last successful reading,
the actual platform-escalated `python3 codex_usage.py read` succeeded at
02:13 UTC (`5h 78% left · weekly 66% left`). No permission is currently
pending. The code-usage command escalation is distinct from Drive and
LibreOffice authorization. If the helper fails in a future sandbox run,
update STATUS with the exact blocked action, scope, and last successful
reading before using the platform flow. The helper can succeed through the
platform escalation path even when its sandbox run exits during CLI startup.
Round 52 then ran `python3 codex_usage.py read` successfully at 02:44 UTC in
the sandbox with the approved command prefix (`5h 73% left · weekly 66% left`);
no new permission was requested.
The latest read on 2026-11-29 at 03:14 UTC succeeded the same way:
`5h 70% left · weekly 65% left`.
Historical Round 53 usage reads are recorded above. The latest Round 56b
reading from `python3 codex_usage.py read` succeeded at 2026-11-29 05:49 UTC:
`5h 87% left · weekly 63% left`. An earlier startup attempt exited while the
CLI loaded `/status`; retry succeeded. No permission is pending. Google Drive
“Allow all tools” and session-wide project LibreOffice authorization are
active. If the helper is blocked by the sandbox in a future session, first try
to update `STATUS` with the exact command, scope, and last successful reading,
then use the platform approval flow.

The Round 57 usage refresh succeeded at 2026-11-29 16:32 UTC
(`5h 97% left · weekly 62% left`). The sandbox attempt exited while loading
the Codex CLI status screen. After STATUS recorded the exact command and scope,
`python3 codex_usage.py read` succeeded through the platform's
elevated-command flow. No permission is pending; for future failures, update
STATUS before requesting the real platform approval.

On November 24, 2026, Codex listed **cs_408_ai_editable** and read the
outline of the native
[Round 4 deck](https://docs.google.com/presentation/d/1RsGbPcJJZucpjhRbT1-K3cIYqyC25hCHmqqqOSDw1A8/edit).
It returned **260 slides**. The [Round 4 PDF audit](SLIDE_CONVERSION.md#round-4--checked)
used the manually downloaded Google PDF. In Rounds 5–9, Codex imported
local PPTX files into the shared folder, read back native objects, and saved
Google's PDFs locally. Round 8 revision 2 read back three slides in order;
its Google PDF was 107,450 bytes and matched the control slide pixel for
pixel against Round 4. Keep the first Round 8 import as evidence of the
missing arrowheads and changed line wrapping that motivated revision 2.
Round 9 revision 4 read back six slides and exported a six-page, 144,648-byte
Google PDF. Its controls on slides 98 and 104 matched the Round 4 Google PDF
pixel for pixel. The [final Round 9 deck](https://docs.google.com/presentation/d/1Y2docfCaRugym_wOF2vwq7u3LfXf6fIuK9PDUi93K8o/edit)
and its earlier revisions remain in the shared project folder as examples
of the iterative check. The first render exposed Google-specific graph and
text defects; the final render verifies their repairs. See the
[Round 9 log](SLIDE_CONVERSION.md#round-9--control-flow-graphs) for the
artifact map and results.
Round 10 revision 6 read back four mapped slides and exported a four-page,
281,012-byte Google PDF. Its unchanged slide 153 control matched the Round 4
Google PDF pixel for pixel at 120 dpi. The
[Round 10 deck](https://docs.google.com/presentation/d/1JvHVSP6X4lBrk6EG02cSG-TeDIPwiaDwnpzBI_a-AU4/edit)
and its local artifacts are recorded in the
[Round 10 log](SLIDE_CONVERSION.md#round-10--coverage-diagrams-and-typography).
The connector stream did not return a local workspace path, so the documented
bounded compatibility transfer was used for this small export. No rate limit
occurred.
A Round 11 rev4 import read back three slides in order and exported a
three-page, 242,663-byte Google PDF. The unchanged slide 114 matched the Round
4 Google PDF at 120 dpi. The
[Round 11 deck](https://docs.google.com/presentation/d/1iov7hGZMI1BnyVNWcwwvG-XxcslA4qJCMzatqMORMSA/edit)
and [Round 11 log](SLIDE_CONVERSION.md#round-11--cfg-label-fit-with-original-fonts)
record the exact map and revisions. Calls were serial with at least 5.5
seconds between operations; there was no rate limit. The PDF bytes were
materialized from one fetch response in local chunks.
A Drive inventory on the connected account also found items outside the
shared course folder. For slide work, use only the exact project folder ID
and deck IDs returned by imports; do not inventory unrelated Drive content.

## Run a low-volume connector roundtrip

1. Build a small local PPTX and check its package, expected count, and
   page map before sending anything to Google. In the current Google Drive
   and Slides skills, use the native PowerPoint import action. Pass the
   absolute workspace path, a unique title such as
   `cs408-conversion-pilot-roundN`, and the shared folder's exact ID
   `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn` as `parent_folder_id`. Select
   `native_google_slides` if the action exposes the upload mode.
2. Record the returned deck ID and URL. Verify the MIME type
   `application/vnd.google-apps.presentation` and the location by readback.
   Read the native presentation once for the expected slide count, order,
   and representative native text, picture, and line objects. The Slides
   skill can save this readback to a temporary JSON file for reuse.
   Check a deck's outline if the full read fails on a large presentation.
3. Use the [PDF download paths below](#download-the-google-rendered-pdf).
   Request one Google PDF for the entire pilot and render the pages locally
   with Poppler. Save it beside the input and any local render with the suffix
   `-google.pdf`. Confirm the creator, page count, and mapped page order
   before using it as evidence.
4. Send requests serially. Use the local package and visual checks between
   requests. Plan on one import, one structural read, and one PDF export
   per revision, plus a folder read when needed to confirm placement. Leave
   at least 5.5 seconds between Drive requests for these small pilots; pause
   longer after any slow response or rate-limit signal. Rounds 10 and 11 used
   this pacing and had no rate limit. Never retry a timed-out write until
   checking whether its uniquely titled deck already exists.
   Use the saved PDF for all thumbnails, crops, and text extraction.
   If Google rate-limits a read, honor `Retry-After` when provided.
   Otherwise increase the wait before the next attempt. If a write times
   out, check the folder for its unique title before retrying to avoid
   duplicate native decks.
   This five-second interval is a conservative project pacing rule based on
   our small pilot rounds; it is not a statement of Google's published quota.
5. Compare the saved Google PDF with the exact source and any local
   diagnostic render using the [roundtrip checks](SLIDE_CONVERSION.md#run-and-evaluate-a-google-roundtrip).
   Record the deck link, local PDF, and any failures or fallbacks in the
   matching roundtrip log entry.

## Download the Google-rendered PDF

### Receiver lifetime and timeout findings — 2026-12-28

The project-hosted `slides-stdin-receiver.pl` is intentionally a blocking
TTY protocol endpoint. After it prints `SLIDES_BRIDGE_READY`, it waits for
sequenced `D` records and a final `C` or abort `A` record. It has no internal
wall-clock timeout. EOF, invalid framing, byte-count/hash mismatch, or
explicit abort exits with an error; successful `C` verifies byte count and
SHA-256 before publishing the output. Therefore a receiver can remain asleep
if its caller is interrupted after startup but before the protocol completes.
This is a possible orphan-process mechanism, not evidence that such a process
caused the app-server CPU observed on 2026-12-28.

**Operational timeout rule:** launch future receiver sessions under GNU
`timeout` with a finite total deadline, for example
`timeout --foreground --signal=TERM --kill-after=5s 300s perl ...slides-stdin-receiver.pl ...`.
Use the exact API response byte count and a workspace path for the output; do
not change the receiver's framing. A 300-second deadline bounds the wait even
if the API caller disappears before sending all frames. The wrapper's exit
status is part of the transfer record. If it expires, preserve the partial
stream and receiver output files under the no-deletion rule, mark the transfer
incomplete, and continue with API-verifiable reads or a separately initiated
single export attempt after checking current state. Do not retry automatically.
Round 1848 sent 73 sequenced 120,000-character frames for a 6,522,391-byte
PDF and the receiver committed its expected byte count/hash in about 70
seconds; this successful case does not test the timeout path or prove the
receiver safe from a future stall.

**Quota/loop hypothesis follow-up:** The sequence “a retry/poll loop exhausted
Docs quota” and the reverse sequence “quota errors triggered a repeated
retry/poll loop” are both possible in principle. The earlier STATUS Docs API
read returned one HTTP 429 with `ReadRequestsPerMinutePerProject` metadata.
On 2026-12-28 follow-up, a full native Slides API metadata read of canonical
Batch 6 succeeded (195 slide IDs, revision `Nc9xL0whuzGaKg`), and a fresh
STATUS Docs text read also succeeded. This shows that the earlier 429 was not
a persistent blanket Drive/Slides/Docs outage; it does not establish the
earlier quota's cause, current quota headroom, or a reset time. No repeated
Docs read loop was started by this session.

The process snapshot is a single point in time and contains no API request
history, call counts, retry backoff, or parent/child timing sufficient to
connect the CPU process to Docs quota. The historical `htop` excerpt showed a
Codex app-server at 414% CPU and several receiver/base64 commands dated Dec
25–26; it cannot attribute that CPU to a receiver or a specific API call. The
user later reported killing the old processes. The process view available to
this session is sandbox-scoped and cannot confirm the host process tree from
the `htop` excerpt. Therefore neither
“loop caused quota” nor “quota caused loop” is established; an independent
cause or coincident events also fit the evidence. A blocked receiver waits
for input but does not itself retry Drive API requests, so quota feedback
would require a repeated caller/helper API retry.

For future connector/receiver work, record start/end time, attempt number,
API result (including status and quota reason), and whether a retry or poll is
scheduled. Use one transfer at a time and a finite attempt/deadline budget.
Honor `Retry-After` when supplied; otherwise use bounded exponential backoff
with jitter and a strict retry cap for 429/5xx. Never immediately loop on a
quota response. If call-level telemetry is unavailable, retain that as an
explicit unknown rather than attributing the cause.

The user reported that this had not happened during many days of prior work.
At investigation time, the historical htop excerpt showed a Codex app-server
at 414% CPU and several receiver/base64 commands dated Dec 25–26. The user
then said they believed they had already killed them. The sandbox-scoped
process view in this session cannot establish whether the listed host PIDs
were still active; no process was killed by this session. The htop snapshot
cannot establish which process caused the CPU spike or whether old receiver
entries were still active when first seen.

**Required handling for future API transfers:** use the official Slides
export/render helper and its framed receiver as documented. Keep one transfer
active at a time. Once a receiver reports ready, send all frames and `C`
promptly; do not wait for the receiver before sending data. Add a caller-side
finite deadline to orchestration, covering connector export, receiver startup,
frame transfer, commit marker, and process exit. A reasonable initial deadline
is 120 seconds for startup plus transfer, with a separate 120-second allowance
for the connected export call; choose a larger explicit limit only when the
known payload and throughput justify it. On deadline, report the handle and
last protocol state, send protocol abort `A` if the TTY session is still
available, close its input, then wait briefly for normal exit. Do not start a
second export/receiver until the first process has exited or its state has
been confirmed to the user. Never use an unbounded poll loop, and never kill
unrelated Codex/app-server processes. After completion, record receiver exit
status, committed bytes, and SHA-256. If helper control does not expose a
safe deadline/abort hook, do not improvise process management; document the
limitation and use the existing API-verifiable workflow.

The source helper currently has no built-in timeout, and no receiver was
started by this investigation. The available `exec_command` interface does
support finite `yield_time_ms` but this is only an observation window, not a
termination deadline. A process can continue after an observation timeout.
Any future timeout implementation must distinguish those two concepts and
must not claim that a yielded command was terminated.

**Updated causal assessment — 2026-12-28 17:52 EST / 23:52 CET:** The
user's proposed feedback sequence is plausible: a caller/helper that retries
or polls too aggressively after an API error can consume request quota, and
repeated quota failures can in turn keep a faulty retry loop active. The
reverse sequence is also plausible: excessive requests can first trigger a
429, after which an unbounded retry loop spins. The available records do not
contain timestamped request attempts, retry decisions, quota counters, or
process ancestry linking the two. The 414% CPU app-server entry therefore
supports a runaway orchestration/process hypothesis but does not prove a
Google API loop; the receiver entries in that snapshot were shown sleeping,
and a receiver waiting for framed input cannot make API calls itself. An
unrelated CPU-heavy app-server task plus a separate transient 429 also fits.

The latest live check in this session succeeded through the connected Slides
API: canonical Batch 6 `1qSruKTfKCtJw63vk9K5AHqnebrgeGjGvgO8C3Vvroxo` returned
199 slides at revision `ewbWa8qfOez9cw`. This rules out a current blanket
Slides API outage, but a successful read does not measure quota headroom or
disprove a prior transient quota event. The local process listing available
to this session showed no receiver/export task; it is not a host-wide process
inventory. Root cause and event order remain unknown. Preserve this as a
hypothesis, and capture timestamped API status/reason, attempt number,
caller/receiver PID and parent PID, protocol state, and process exit status
on the next occurrence. Keep one in-flight transfer, enforce the documented
finite deadline, and use bounded backoff/retries.

**Distinguish the observed 429s:** project history includes one earlier
Slides `batchUpdate` 429 with explicit `WriteRequestsPerMinutePerProject`
metadata and a 600 writes/minute limit (Round 133 above). The later STATUS
Docs read 429 carried `ReadRequestsPerMinutePerProject` metadata. Both prove
that quota-limited responses have occurred in this project, but they are
different API methods and different quota classes. Neither response was
captured alongside the user's later high-CPU process snapshot, and neither
provides evidence that this episode's CPU loop caused or followed a quota
limit. So quota involvement is credible, while this episode's causal order
and even whether its 429 was quota-related remain unverified.

### Connected PDF helper recovery for missing mounts

The Slides helper's streamed `include_base64: false` result can contain a `file_uri` without a mounted `workspace_path`. If so, use the documented bounded `include_base64: true` compatibility path through the connected Drive tool. Some connector responses include both the base64 PDF and a stale `file_uri`; remove the stale `file_uri`/`download_url` fields from the in-memory connector result before passing it to the official helper so its validated base64 receiver handles the PDF. Never fetch signed references with shell tools.

**Round 229 recovery:** for the 7.9 MB full-WIP PDF, default fetch returned an unmounted reference; the bounded `include_base64: true` wrapper materialized the PDF. The Slides helper then failed during its bulk `pdftoppm` stage although the 238-page PDF was valid. Verify locally with `pdfinfo`/`pdftotext`, then render affected pages with local `pdftoppm` from the saved PDF. Do not issue repeat exports merely to recover rendering, and never download a user-scoped reference with a shell client.

If wrapping the helper's `tools.exec_command`, pass `tty: true` receiver sessions straight back to the helper. The Perl stdin receiver intentionally stays open while the helper sends framed base64; waiting for that TTY process to exit before sending frames deadlocks the transfer. Poll only ordinary non-TTY commands such as a PDF rasterization session.


**API-only download rule:** retrieve all slide content, thumbnails, exports,
and file bytes through the connected Google Slides/Drive APIs. Never use
`curl`, `wget`, `urllib`, `urlretrieve`, a browser, or another direct URL/network
client to retrieve Drive files, thumbnail content, or signed file references.
A URL returned by an API is not itself an API download method. If an artifact
is too large for one API export/transfer, split it
into contiguous temporary presentation copies through the Slides API and
download each part through the Drive API. Record every part's source slide
range, order, byte count, and hash; validate the parts and reconcile their
combined sequence against the live source map. Keep the canonical WIP and its
conversion batch boundaries unchanged. Preserve temporary Drive copies after
validation. Remove them only during a separate cleanup explicitly requested
by the user, after sharing an exact-path manifest and receiving separate
approval for those exact files. Use shell tools only for local parsing or
rendering after API transfer has materialized the bytes.

The streamed Drive fetch can return a user-scoped `file_uri` without a local
`workspace_path`. That is a connector-to-workspace handoff gap; it does not
authorize downloading the signed reference with a shell client. For oversized
artifacts, continue through API-created slide-range parts small enough for the
connected export path.

**Round 366–367 review-copy retention:** temporary Drive review decks are not
deleted as ordinary work. Record their exact IDs in the current round evidence
and include them in a later explicit cleanup manifest: outputs 54–60 copy
`1k75k5EOQZxg_cqP4uyudvqlyIDAXHN0wMpLZBa-D4uM`; outputs 62–67 copy
`1nhTKFsSUGGbsS5-e4rrw0M9TJhuIS9UQmpFdNPBE5AE`. Their local exports and
renders are under `out/.build/wip-batch-06/round366-order32-current/` and
`out/.build/wip-batch-06/round367-order32-diagnostics/`. Preserve both Drive
copies and all local artifacts until a cleanup is separately requested,
manifested with exact paths/IDs, and approved.

### Verified API-only large-PPTX procedure — Batch 2 Round 443

1. Read the canonical presentation's current revision and ordered slide IDs
   through `google_drive_get_presentation`.
2. Create a temporary copy with `google_drive_copy_file` in the designated
   `Pilots` folder. Never trim the canonical WIP.
3. On the copy, use `google_drive_batch_update_presentation` with
   revision-guarded `deleteObject` requests for every slide outside one
   contiguous source range. Read the copy again and confirm its slide IDs and
   count match the intended range.
4. Fetch a range under 10 MB through `google_drive_fetch` with
   `download_raw_file: true`, PPTX `raw_export_mime_type`, and
   `include_base64: true`. Keep `b64_string` in memory; do not print it or
   copy a signed `download_url` into a shell command.
5. Materialize the API response using the Google Slides skill's
   `slides-stdin-receiver.pl` TTY protocol: sequenced `D` records of at most
   480,000 base64 characters, then `C`; require its committed byte count and
   SHA256. Verify ZIP CRC, slide and notes parts, internal relationships, and
   order against the saved live map.
6. If one range exceeds the limit, split that range into smaller contiguous
   copies and repeat. Keep range files and hashes as evidence. After aggregate
   reconciliation, preserve every local and Drive copy. Do not delete or trash
   any file unless the user separately requests cleanup, receives an exact-path
   manifest, and explicitly approves that exact list.

Round 443 verified all 356 slides in sixteen API-exported parts: 001–040 (6,623,833 bytes on the current API re-fetch), 041–080 (4,566,892), 081–100 (5,283,075), 101–120 (8,574,474), 121–140 (627,463), 141–160 (637,759), 161–180 (4,593,913), 181–200 (1,164,552), 201–220 (4,082,463), 221–240 (1,090,863), 241–260 (904,140), 261–280 (962,802), 281–300 (941,065), 301–320 (705,658), 321–340 (1,555,249), and 341–356 (1,060,583). All sixteen parts pass expected slide/notes counts, ZIP CRC, and internal relationship checks. Fresh Slides API reads confirm all sixteen copies exactly match their original contiguous slide-ID ranges; their ordered aggregate covers every WIP position once. The 081–120 40-slide intermediate measured 11,849,400 bytes, thus required two 20-slide API copies. See the Round 443 split-export record.

### Historical connector investigation — superseded by the mandatory API-only rule

The investigation below preserves dated connector behavior and historical fallback attempts. Any suggestion to use an authenticated browser or directly retrieve a returned file reference is superseded: all slide/PDF bytes must be materialized through connected Drive/Slides API tools. Follow [Mandatory rule: slide and PDF bytes come through the API](#mandatory-rule-slide-and-pdf-bytes-come-through-the-api) and [Verified API-first slide access and download workflow](#verified-api-first-slide-access-and-download-workflow). If API materialization is unavailable, document the blocker and continue with API-verifiable work; do not use a URL fallback.

### Root cause, separated from size limits (historical investigation)

The missing local path is **not caused by a PDF being too large**. The same
`include_base64: false` fetch returned a `file_uri` without `workspace_path`
for both a 74,585-byte Round 12 PDF and a 9,898,674-byte Part 2 PDF. The Drive
tool description says this option streams through `files.download` and returns
a user-scoped file reference without inline bytes. The connector response is
therefore a reference by design; this session does not automatically
materialize every such reference as a local path the renderer can open. The
failure is at the connector-to-workspace handoff, after Drive has produced the
export.

Google's official API docs make two separate guarantees. `files.export` returns
the exported bytes directly and that response is limited to 10 MB. The
`files.download` long-running operation also supports exporting Workspace
documents, including Slides as PDF; it returns an operation and ultimately a
download URI, which the client must retrieve. Google documents polling with
backoff for long-running exports. The connected tool contract specifically
says `include_base64: false` uses `files.download`, that this route is not
subject to the `files.export` 10 MB limit, and that it returns a user-scoped
`file_uri` without inline bytes. Neither Google's API documentation nor the
tool contract promises that this URI will appear as a local `workspace_path`.
So the known cause of the missing path is the transfer/materialization
boundary, not PDF size. The 10 MB cutoff applies to direct `files.export`; the
separate LRO route is the documented option for larger exports. This does not
prove that an LRO export can never fail for another reason. See Google's [export
method](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export),
[download/export guide](https://developers.google.com/workspace/drive/api/guides/manage-downloads),
[long-running operations guide](https://developers.google.com/workspace/drive/api/guides/long-running-operations),
and [files.download method](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/download).

The connected tool surface exposes `google_drive_fetch` and
`google_drive_export_file`, but no separate `operations.get` or
`file_uri`-to-workspace materialization action. Therefore the API-level path
is documented, while completion of the final local transfer still depends on
the connector/helper's API-backed receiver. A browser is not an approved
retrieval fallback. Google's long-running
operation guide says both `files.download` and `operations.get` consume normal
Drive API quota and recommends polling with backoff (for example, ten-second
intervals). Save the operation name and poll it; do not start a duplicate
export just to check progress.

Use this no-curl recovery order, with one export/fetch per deck revision:

1. For a PDF known to be below 10 MB, call the export/render helper once and
   wrap only `google_drive_fetch` to set `include_base64: true`. Do not wrap
   `exec_command` with a generic wait/poll function; the helper uses a TTY
   receiver that must return immediately to accept PDF chunks. Example:

   ```js
   const fetchName = "mcp__codex_apps__google_drive_fetch";
   const smallPdfTools = {
     ...tools,
     [fetchName]: (args) => tools[fetchName]({ ...args, include_base64: true }),
   };
   const result = await exportAndRenderSlides({
     presentationId, outputDir, workspaceRoot, skillRoot,
     pdftoppmPath, dpi: 120, tools: smallPdfTools,
   });
   ```

   This uses the authenticated connector response and local chunk receiver;
   it makes no shell/network request. Never print or persist the base64. The
   verified small-PDF use cases are recorded below.
2. If a full deck's API transfer cannot be materialized locally, create
   temporary contiguous slide-range copies with the Slides API. Export each
   copy through Drive API at a size the connected API path can return. Verify
   each exported package, then reconcile slide IDs, notes, and order across
   all parts against the live full-deck map. Keep temporary validation splits
   separate from delivered batch boundaries and do not change the canonical
   deck. Preserve the temporary copies after validation. Remove them only
   during a separate cleanup explicitly requested by the user, after sharing
   their exact paths and receiving approval for those exact paths.
3. Do not retrieve a Drive or signed file reference with a shell/network
   client. API-level size limits are handled by splitting temporary
   verification copies, not by changing conversion batch boundaries.

The streamed handoff was rechecked on November 24, 2026 against Part 2 rev2.
A fetch with `include_base64: false` returned a 9,898,674-byte PDF as a
`file_uri`, with no local `workspace_path`; streaming works but does not
always materialize a local file. The no-curl solution was then verified on
rev3: one export-and-render-helper fetch with the wrapper above returned a
9,899,270-byte PDF, which the helper wrote locally and rendered to 232 pages.
Do not retry the stream or issue a second export merely to recover that render.

On November 25, 2026, the same `include_base64: false` path again returned a
file reference without `workspace_path` for the four-slide Round 12 rev2
pilot. This is consistent with the option's contract, not a size failure. A
single explicit bounded compatibility fetch with `include_base64: true`
returned the 74,585-byte PDF; the helper's chunk receiver wrote it locally,
and Poppler rendered four pages. The payload was not printed or persisted.
This confirms the small-file compatibility path only. The official LRO route
for a >10 MB Google Slides PDF is documented but has not been tested through
this connector and local materializer. A separate large-file test is not a
project gate. Aim for batch PDFs below 10 MB where whole-topic boundaries
naturally allow; if an actual complete batch exceeds the direct export limit,
use only the current API-only contiguous-copy/export/fetch procedure above.
The former LRO or authenticated-browser retrieval recommendation is
superseded. Keep source decks/topics whole.

For Round 13 (November 25), the known `include_base64: false` behavior was
avoided rather than triggering a second export: the export/render helper was
wrapped for one `include_base64: true` fetch because the local 1.5 MB PPTX was
a small pilot. It returned a 1,017,750-byte Google PDF; the helper wrote it
through its bounded chunk receiver and rendered 62 pages. Native order
readback also returned 62 slides. No payload was printed, no shell network
client was used, and no retry/export loop occurred. This strengthens the
verified small-PDF path; it does not test the >10 MB LRO handoff.

For Round 14 (November 25), a direct `export_file` call and then a
`include_base64: false` fetch both returned file references without a local
`workspace_path`. Because the PDF was known to be below 10 MB, one explicit
compatibility fetch through the documented helper wrapper with
`include_base64: true` materialized the 942,081-byte PDF locally. The helper
rendered all 28 pages; no shell downloader or retry loop was used. This
reconfirmed the small-file route but also used more Drive calls than necessary
because the first direct export/stream attempt preceded the bounded fallback.
For future PDFs known to be below 10 MB, use one helper fetch with
`include_base64: true` from the start. Reserve `include_base64: false` for the
larger-download route and verify how the connector delivers its result.

Round 15's first local PDF attempt stalled because an `exec_command` wrapper
waited for the helper's TTY receiver session to finish before returning
control. The helper was waiting for that receiver to accept streamed PDF
chunks, so both sides waited. The corrected run removed the generic wait
wrapper and retained only the `google_drive_fetch` base64 option wrapper. It
materialized a 4,916,129-byte Google PDF and rendered 38 pages in about
44 seconds. This demonstrates a helper/TTY handoff issue, not a PDF-size
failure. Do not poll the helper's TTY receiver inside the wrapper; for a
separate non-TTY command that returns a `session_id`, polling with
`write_stdin` remains appropriate.

For Round 16 (November 26), the helper's default `include_base64: false`
fetch again returned a file reference without a local `workspace_path`; the
helper therefore stopped before rendering. For the final 5,101,352-byte PDF,
wrap only `google_drive_fetch` to set `include_base64: true`, then let the
helper write the PDF through its bounded receiver. The 72-dpi render completed
all 38 pages. This bounded compatibility fetch is the current workaround for
the missing local path; no `curl` or other shell network client was used.

For the Batch 1 Introduction paragraph-build pilot (November 27), the render
helper's default fetch again returned a PDF file reference with no
`workspace_path`. One bounded compatibility fetch with `include_base64: true`
returned the 69,135-byte, 11-page PDF. It was saved and rendered locally; the
payload was not printed or retained, and no shell/network downloader was used.
This is consistent with the same connector-to-workspace handoff seen on
smaller and larger PDFs, not evidence of a size threshold. The pilot's full
transfer and visual result are recorded in [Round 18](SLIDE_CONVERSION.md#round-18--batch-1-introduction-paragraph-build-pilot).
For future small PDFs, start with one helper fetch wrapped to use
`include_base64: true`; do not first make a default fetch that is expected to
return a local path.

For the second Batch 1 paragraph-build pilot (November 27), the Slides helper
was wrapped from the start to set `include_base64: true`. The single bounded
fetch returned a 65,752-byte, seven-page PDF without a preliminary failed
request. The helper saved and rendered all seven pages, which were visually
reviewed against the Fall Course Grading slide. The local-first repair kept
the hierarchy, colored emphasis, and `~24` line intact. See
[Round 19](SLIDE_CONVERSION.md#round-19--batch-1-course-grading-paragraph-build-pilot).

The same round exposed a separate local-renderer timeout symptom. In the
first 120-dpi render, the helper reported `pdftoppm failed:` after 32 page
images had appeared. The PDF was intact; only pages 33–38 were rendered
locally from that saved file. After the deck changed again, a 72-dpi helper
render completed all 38 pages. This points to the helper's 30-second local
render wait as a likely cause, not a Drive export failure. On a render error,
check the PDF with `pdfinfo`, count the existing page images, and render only
missing pages locally. Do not make another Drive export call unless the deck
has changed. This behavior does not require `curl` and is separate from the
missing `workspace_path` issue.

For Round 17 (November 27), a one-slide Introduction repair pilot was imported
to `Pilots`. One native readback confirmed slide `p1` and editable text. The
final Google export was 39,981 bytes and rendered to one page. Each PDF fetch
used the Slides export/render helper with its bounded `include_base64: true`
compatibility wrapper; no shell downloader was used. Import, native repair,
and export calls were serialized with at least six seconds between them. The
pilot needed a title-size update and one outline-style update after import;
those visual findings are documented in the
[Round 17 runbook entry](SLIDE_CONVERSION.md#round-17--introduction-page-17-repair-pilot).

Historical pilot logs mention a bounded base64 transfer for small files.
That is now a supported helper path only below the standard export limit;
never print or persist the encoded payload. See the current
[Google Drive export/download reference](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/export)
and [files.download reference](https://developers.google.com/workspace/drive/api/reference/rest/v3/files/download).

## Historical manual browser workflow — do not use for this project

This legacy procedure is retained only as historical reference and is not an approved workflow for this project. Do not upload/import, export, or retrieve slide/PDF bytes through the browser. Use the connected Google Drive/Slides API and the API-only transfer procedure at the top of this guide.

1. Open the CS 408 test folder in Drive while signed in to the connected
   account. Upload the local PPTX with **New → File upload**.
2. Open the uploaded file in Google Slides and choose
   **File → Save as Google Slides** to create the native deck. Confirm
   that the new deck is in the intended folder and that its slide count
   and order match the local map. Record the new deck's link.
3. In the native deck, choose **File → Download → PDF Document**. Save
   the file beside the local PPTX and use the round's Google PDF filename.
   Use this same download step if the connector already created the
   native deck and only PDF materialization failed.
   [Google's PowerPoint import guide](https://support.google.com/docs/answer/9310378)

## Verified live text edits

Two separate checks establish that the connected Slides tools can edit native
text and read the result back. This is a narrow capability check: it does not
prove that every object type or visual repair is editable.

### Reversible check on a disposable copy

On November 24, 2026, a disposable copy of the Round 10 pilot was used to
replace one exact sentence with a temporary `[LIVE EDIT TEST]` marker using
the Slides `replaceAllText` request scoped to page object `p2`. The connector
reported one occurrence changed; a read of the same slide found
the marker. The text was then restored with a second exact replacement, and
readback confirmed the original sentence was present once and the marker was
absent. The Round 10 revision 6 deck was not changed by this test.

- [Disposable test copy](https://docs.google.com/presentation/d/1Ug0_a1ZWRf_dV9IpQFy61QKHl7mUHFjjTwRG-KDwxyQ/edit?usp=drivesdk)
- Target was slide object `p2`; the temporary marker was
  `Coverage criteria [LIVE EDIT TEST] define a set of test requirements`.
- The copy was restored to its starting text and left in the shared test
  folder as evidence.

### Requested edit on Round 4

The user then requested a live edit of `cs408-editable-part-01-round4`:
`Instructor: Ben Delaware` → `Instructor: Antonio Bianchi [TODO]`. On
November 24, 2026, the outline placed that text on slide 3, “Administrivia,”
with slide object ID `p2`; outline slide 2 was titled “How” and did not contain
the instructor line. The unique quoted text was used to identify the target.
Only the name substring was replaced using `replaceAllText`, scoped with
`pageObjectIds: ["p2"]`, preserving the adjacent `Instructor:` label. The
update was guarded by `writeControl.requiredRevisionId` set to the fresh
revision `5fo0mb0mhrn8ag`; Google reported `occurrencesChanged: 1` and
returned new revision `NTdMS4sqQbmi2g`. A readback of `p2` at that revision
showed `Instructor: Antonio Bianchi [TODO]` once and `Ben Delaware` zero
times. The user confirmed the edit worked.

- [Round 4 deck](https://docs.google.com/presentation/d/1RsGbPcJJZucpjhRbT1-K3cIYqyC25hCHmqqqOSDw1A8/edit)
- This was an intentional edit to the requested Round 4 deck, not the
  disposable test copy. It was a text-editing test, not a conversion repair.

### Reusable procedure and limits

1. Read the presentation outline and find the target by both content and
   slide position. Do not infer a slide number from a page object ID: the
   Round 4 `p2` object is slide 3, not slide 2. If the stated slide number
   and unique quoted text disagree, report the mismatch and scope the edit
   to the slide containing the exact text.
2. Read the target slide and confirm the exact text, object, and current
   presentation revision. Prefer replacing the smallest unique substring
   when the surrounding text has different styling; scope the request to
   the target slide's `pageObjectId`.
3. Supply `writeControl.requiredRevisionId` from the fresh read so concurrent
   changes fail safely. Stop if `occurrencesChanged` is not exactly one.
4. Read the same slide again and verify the expected new text and absence of
   the old text. Record the new revision. For a conversion experiment, use a
   disposable copy and restore the test edit before handoff.
5. Keep API calls serial, with at least 5.5 seconds between calls for this
   project; wait longer after a slow response. Both text-edit tests used this
   pacing and produced no rate-limit errors.

The tested path proves direct text replacement and exact text readback. It
does not establish safe editing/readback of arbitrary geometry, freeform
paths, image crops, tables, equations, speaker notes, or visually complex
text styling. One imported arrow's position was separately tested below.
Continue testing each object and operation separately in disposable copies.
Record visual fidelity and editability as separate results. To carry a repair
forward, encode its equivalent in the local PPTX or rebuild script so it can
be reproduced on the next import.

## Verified native vector object edit

On November 24, 2026, a disposable copy of Round 11 revision 4 was used to
test whether a native imported arrow could be moved and restored through the
connected Slides API. The original Round 11 deck was not edited.

For future request construction, use Google's official references for
[`presentations.batchUpdate`](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/batchUpdate),
[Slides request types](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/request),
and [transform operations](https://developers.google.com/workspace/slides/api/samples/transform).
The requests below document what this imported object accepted in this test;
they do not imply that every imported object supports the same updates.

- [Disposable Round 11 copy](https://docs.google.com/presentation/d/11gVpZXWyDeTdO7fX1706q5QMS0NlUwhQraFWIju4h_o/edit?usp=drivesdk)
- Copy ID: `11gVpZXWyDeTdO7fX1706q5QMS0NlUwhQraFWIju4h_o`.
- Target slide object: `p2`; initial read revision: `kYc4KVdsm219nw`.
- The slide read back with 33 page elements: 25 shapes and 8 line elements.
  The first orange arrow was `p2_i239`, with transform
  `scaleX=0.04`, `scaleY=0.04`, `translateX=9640391`,
  `translateY=6578798`, `unit=EMU`, and line color `#DD5F36`.

The exact sequence and result:

1. `updateLineProperties` attempted to change the arrow to magenta with
   `writeControl.requiredRevisionId=kYc4KVdsm219nw`. Google returned HTTP 400
   `INVALID_ARGUMENT`: “The object (p2_i239) is not of type LINE.” No change
   was made. The object appeared as a line in readback, so this failure is
   specific to that imported object's compatibility with this update request;
   it does not establish that all line-style edits fail.
2. `updatePageElementTransform` then translated the arrow's X position by
   12,700 EMU (1 pt), using the current revision. Google accepted the write
   and returned revision `e1sT3Ii-0741og`; readback showed the new X position
   `9653091`.
3. A second `updatePageElementTransform`, guarded by that new revision,
   restored the exact original transform. Google returned revision
   `I_JE2Y1ZB-JetQ`; final readback confirmed the original X/Y transforms and
   orange line style.

The reversible position edit and readback passed. The style update did not.
For future geometry edits, use a disposable copy, read the current object and
presentation revision, preserve the full original transform, guard writes
with the fresh revision ID, and read back after both the change and restore.
Keep API calls serial with at least 5.5 seconds between calls; this test
used at least 5.5 seconds and produced no rate-limit response. The copy is
restored and remains in the shared test folder as evidence.

## Part 2 scale import and PDF transfer

On November 24, 2026, the 232-slide editable Part 2 PowerPoint
(`combined slides 261–492`, 16,401,836 bytes) was imported once to the shared
test folder using the native Google Slides conversion flow. The returned
presentation ID is `1CFsmvh6YcpiNkJJye8NR0fP2c_ScFlEAXSc8Mm9Yj3k`:

- [Part 2 scale-validation deck](https://docs.google.com/presentation/d/1CFsmvh6YcpiNkJJye8NR0fP2c_ScFlEAXSc8Mm9Yj3k/edit)

A readback with `presentationId,title,slides(objectId,pageElements(objectId))`
returned 232 slides, object IDs `p1` through `p232`, in order. The slides
contain a range of editable imported objects, not one full-slide picture per
page. This confirms native import and structural count/order only.

The original Google PDF export returned a 9,478,484-byte file reference and
extracted text. Rev2's streamed fetch returned 9,898,674 bytes without a local
path. Rev3 was imported and verified in the same `Pilots` folder:

- [Rev3 native Google deck](https://docs.google.com/presentation/d/1OTrLWNKqwFOokESPsZuoBoqWI6Qjm-7IxiSmsa0f50I/edit)
- Rev3 Google PDF (recorded local artifact: `google-slides-pilot/cs408-editable-part-02-scale-rev3-google.pdf`; may be absent from this checkout)
- [Rev3 source map](google-slides-pilot/cs408-editable-part-02-scale-rev3-map.csv)
- [Rev3 page-by-page visual diff](google-slides-pilot/cs408-editable-part-02-scale-rev3-visual-diff.csv)
- [Panel repair script](google-slides-pilot/repair_part02_contrast_panels.py)

The native readback returned exactly 232 ordered slides, `p1`–`p232`, and
confirmed editable body text on local slides 214 and 216 with white fill
alpha 0.7019608. The rev3 Google PDF has 232 pages. Compared with rev2 at
854 × 640 pixels, 230 pages are pixel-identical; pages 214 and 216 are the
only changes. Both were visually reviewed and their translucent panels now
match the source contrast while keeping text editable. Part 2 visual review
is complete; its scale import remains a pilot, not a final course batch.

The import, structural readback, and PDF export were serial; no rate-limit
response occurred. The resulting deck is a scale-validation artifact, not
one of the final course batches. The whole-topic source choices are complete;
the remaining work is the 16-batch boundary outline and sequential batch
conversion, animation-state handling, and page-by-page verification.

## Pilot and final-batch folder organization

Keep the versioned pilot/reference artifacts under
[`combined/google-slides-pilot/`](google-slides-pilot/README.md). Keep
temporary full-batch PPTX candidates, PDFs, and renders in ignored
`out/.build/batch-NN/`; keep the scripts, compact maps, and editable batch
manifest in Git under `combined/`. Keep exactly the 16 native full-batch WIP
or accepted decks in the shared Drive project root; put temporary,
intermediate, test, review, and diagnostic decks in `Pilots`.

For this slide-conversion project, never create or generate any file outside `/home/antoniob/git/cs408` or its descendants—not even a temporary file in `/tmp`. This includes scratch files, API downloads, exports, logs, caches, and application profiles. Store scratch under ignored `out/.build/`; configure tool output and temporary paths there when required. During ordinary work, retain every file. File removal belongs only to a separate, explicitly requested cleanup: prepare and share an exact-path manifest first, then wait for separate approval before removing only the listed files. Preserve the manifest and verify the approved cleanup. See the [temporary artifact rule](../MANUALLYCONVERT.md#temporary-render-and-export-files).

In Google Drive, use the shared CS408 folder
[`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`](https://drive.google.com/drive/folders/16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn)
for the 16 deliverable batch decks, one per batch. Put each batch at the shared
root level and mark an unfinished deck clearly in its title (for example,
`WIP - needs fixes`). Keep it there while it is improved; rename it as the
accepted batch only after every acceptance check passes. Put every temporary,
intermediate, test, review, and diagnostic presentation in the
[`Pilots` subfolder](https://drive.google.com/drive/folders/1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj).
Keep one native Google Doc titled `STATUS` directly in this same project
folder root, above `Pilots`. It is the live progress report, not a pilot.
Update the same document about hourly during sustained work and after major
milestones, with approvals needed, usage percentages from `codex_usage.py`,
current/near-term work, and the full current manual-conversion list and plan
in the order specified by [`PLAN.md`](../PLAN.md#required-live-status-document).
Place the latest update timestamp on the very first line, before the title or
any other content. Include both Indianapolis local time
(`America/Indiana/Indianapolis`) and Italy local time (`Europe/Rome`), each
with date, time, and timezone/DST abbreviation. Refresh both timestamps on
every update; do not append stale timestamp history. State explicitly when
usage percentages are unavailable.
Set every character, including section headings and the final paragraph mark,
to Arial 8 pt. Bold or italic emphasis is allowed as long as it stays Arial
8 pt.
Put the dual-zone `Last updated:` timestamp first, before the STATUS title.
Before any future permission request, first try to update this Doc with the
exact blocked operation and scope; use the actual platform approval flow only
if the action remains blocked.
Verify its file ID, title, MIME type, and parent folder before each edit, and
keep its Drive URL in the [root README](../../README.md).
The current document is
[STATUS](https://docs.google.com/document/d/1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU/edit),
Drive ID `1TAFn9A9Nkkr8YU8R0Hpfge4Q7MBOvBPT4F7XHiDG9UU`. Readback confirms
the native Google Docs MIME type and parent folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. The OAuth connector rejected
`create_file` with a parent-folder argument; the first version was therefore
imported from a local HTML scratch file through `import_document` with native
Google Docs conversion and the project folder as its parent. Edit future
versions in place with the Docs batch-update action; do not create duplicates.
When reading a tabbed Doc through this connector, do not mix the legacy
`body.content` field mask with the connector's tab-content response; that
combination returns HTTP 400. Read the full document or select content under
`tabs.documentTab.body`. When replacing STATUS, target its verified `tabId`,
preserve the final document newline, and explicitly set `weightedFontFamily`
to Arial and `fontSize` to 8 pt over the complete inserted range. In the
readback observed on 2026-12-03, Docs returned the 8 pt size on every text run
but omitted `weightedFontFamily` even after the explicit update succeeded.
Keep the explicit Arial write; report that native readback confirmed the
content and 8 pt sizes, but do not describe the font family as independently
read-back-verified unless a later response exposes it.
On November 24, 2026, all 17 presentations in the shared root were confirmed
to be pilots or test copies; their parent metadata was read before they were
moved into `Pilots`. New pilot rounds follow the same organization; final
batch decks stay at the shared root, one level above `Pilots`. Keep one
full-size working deck per active batch and improve that native Google Slides
deck in place after the initial import. Keep the local PPTX and maps as the
reproducible source. Use small pilot decks only when testing an unfamiliar
conversion or repair. Complete Batch 1 there before starting Batch 2; continue
in order through all 16 batches. Each batch must pass its native readback and
Google PDF page review before renaming it as accepted. Never place a full-size
working or completed batch deck in `Pilots`.

Before the Round 23 full-deck import on November 27, 2026, the root listing
showed only `Pilots`. The [142-slide working Batch 1 deck](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit)
is now at the shared root, with title `CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`.
Its metadata confirms the shared root as its parent; native outline readback
confirmed 142 ordered slides. Round 25 native readback still confirms all 142
slides; the latest deck revision is `MDNZfA_IWLdgQg`. The current Google PDF
export is 5,233,045 bytes and has 142 pages. The export helper's default streamed fetch returned a file
reference without `workspace_path` even though the PDF was under 10 MB; one
bounded helper fetch with `include_base64: true` materialized it, with no
`curl`. The PDF is
`out/.build/batch-01/round24-grading-cell-style/presentation.pdf` (SHA256
`5b9a067f0c27afe19439008a4e8b291d86de6842da6f692309076cb8b0bdf66d`).
Contact sheets have been reviewed for all pages; full-size follow-up on
flagged pages and repairs remain open. The user reports that a brief visual
check found about 90% looking fine; the deck is not accepted.

The two source-deck separators initially appeared blank after import. Native
readback showed `pageElements: null`, while the local PPTX had two centered
Arial text boxes per divider. The builder had omitted the explicit DrawingML
`a:prstGeom` rectangle element. The
[two-slide corrected pilot](https://docs.google.com/presentation/d/1K9wKFR8PCSwFg1DOCdTAqFPyNwBLojTJfruFe2Jy6Bs/edit?usp=drivesdk)
retained both labels as editable text and rendered them at the local positions.
The current WIP now has those labels on slides 1 and 63, on solid pale-yellow
`#FFF2CC` backgrounds, with 24 pt bold filenames and 28 pt regular topics.
This was a shape-structure issue, not a font substitution.

## Round 25: grading-table import and native repair

The full Batch 1 WIP's output pages 24–25 correspond to Fall Introduction PDF
pages 7–8. A native Google edit restored the 80 pt Source Sans Pro titles, 66
pt Bebas Neue table text, and middle-aligned cells. Page 24 uses adjusted row
heights to match its five-row source table. The 142-page export above was
reviewed at full size on both pages. The
[two-slide Round 25 rev2 import pilot](https://docs.google.com/presentation/d/1zpf9oltsH7I2OY9IrnIrTFKPhKpgb4AnMrFpSLM3A-w/edit?usp=drivesdk)
read back the 66 pt Bebas Neue cells and MIDDLE alignment after PPTX import;
the title face maps to Arial 80 pt. Its PDF and remaining import details are
recorded in the [Round 25 conversion log](SLIDE_CONVERSION.md#round-25--batch-1-course-grading-table-typography).
Small page-level build and repair sets remain
in `Pilots`, including Introduction pages 4, 6, 12, 15, 17, and 18 and the
Fault/Error page 68 repair trials.

## Round 21: mixed-build import and native outline repair

The [Round 21 native Google pilot](https://docs.google.com/presentation/d/1-5fHYWt5-CrwBGVkAwGXopHCW09CvbwHtjs3ZyyL3xE/edit)
is a six-slide subset for Introduction PDF page 17. It was imported directly
to `Pilots`. Native outline readback returned six ordered slides, `p1`–`p6`,
with the response banner first and five questions added cumulatively.

The first PDF export showed that the local PPTX's fine dotted outline was
converted to a coarse dash on the imported banner shape. One
`batch_update_presentation` call applied six `updateShapeProperties` requests,
one per duplicated banner background (`p1_i273` through `p6_i273`), setting
`outline.dashStyle` to `DOT` with a field mask limited to that property and a
`requiredRevisionId` from the preceding read. A following `get_presentation`
readback confirmed `DOT` on all six shapes. The final Google PDF is 47,286
bytes, contains six pages, and was visually checked against the Fall source.
The border is fine dotted; the text and shapes remain native Slides objects.

Use this as the native fallback when a local repair imports with a specific
Google-only shape-property defect. Update only the affected property on every
duplicated state, then export and inspect the complete small pilot again. The
calls were serialized with at least 5.5 seconds between Drive operations.
The PDF was exported with the Slides helper and its bounded compatibility
fetch enabled from the start (`include_base64: true`); it was materialized and
rendered without `curl` or a shell/network downloader.

## Round 22: article-image and editable-headline build

The [Round 22 rev2 native Google pilot](https://docs.google.com/presentation/d/1v2k50MCauNUHFpSalMdhsQTmCK227KzTSJBN8pw2FkU/edit)
contains two cumulative states from Introduction PDF page 18. Native slide
readback confirmed both pages in order and retained the headline as a text
shape. The first state shows the scanned article excerpt; the second adds the
editable headline. This verifies that replacing the screenshot crop with the
Keynote package's image asset locally can preserve the image/text separation
through Google import.

The first Google PDF showed the headline slightly too small and low. A single
revision-guarded native update changed the shape to 31 pt and moved it up
75,000 EMU. A subsequent native readback confirmed both values. The final
Google PDF is 183,530 bytes and two pages; both pages were rendered and
visually reviewed. The headline remains on one line and editable, with a
small residual glyph-height difference from the Fall PDF after Google's font
substitution. The repair did not flatten the title or other slide objects.

For this small PDF, the export helper was run with its `include_base64: false`
setting replaced in memory with `include_base64: true`, then the helper's
chunked receiver wrote the returned bytes to the workspace. This is the
bounded compatibility path for the connector's file reference without a
local path; no `curl`, shell downloader, or extra retry call was used. The
two slides were exported and inspected after the native edit, and Drive calls
were serialized at least 5.5 seconds apart. See the detailed source/build,
local render, and geometry comparison in the
[Round 22 conversion record](SLIDE_CONVERSION.md#round-22--batch-1-introduction-page-18-imageheadline-build).

## Round 23: AI-policy subtitle/list build

The [Round 23 native Google pilot](https://docs.google.com/presentation/d/1muNbqcniyME0GVQnnwVEM2oi2WpGUOapIpsVQ9pnJ88/edit)
contains the two ordered cumulative states from Introduction PDF page 12:
title plus subtitle, then the same content with the policy list revealed.
Native readback confirmed both slides, the four-paragraph editable list on
slide 2, and preserved speaker notes.

The local repair fixed title and subtitle wrapping, overlap with the body, and
missing bullet glyphs by using explicit Arial sizes, fitted text boxes,
paragraph bullets, and measured line spacing. The Google import retained this
layout and line breaks; no Google-native correction was needed. Both PDF pages
were visually reviewed against the Fall source at equal 512 × 384 raster
dimensions. The PDF is 44,489 bytes. See the [Round 23 conversion record](SLIDE_CONVERSION.md#round-23--batch-1-introduction-page-12-ai-policy-build)
for exact build IDs, shape properties, and repair details.

The PDF export used the Slides helper's bounded `include_base64: true`
compatibility path from the outset and its chunk receiver. It required no
`curl`, shell downloader, or preliminary failed fetch. Drive operations were
serialized with at least 5.5 seconds between calls.

## Batch 1 WIP — Round 29 checkpoint (superseded by Round 34)

The full-batch deck remains the same native Slides file in the project root:
[CS408 Batch 1 WIP](https://docs.google.com/presentation/d/1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME/edit),
ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. Current Drive metadata
identifies the native Slides MIME type, project-root parent
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, size 19,262,122 bytes, and title
`CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`. The Slides API
readback returns 142 ordered slides at revision `mEV_c_nCguc_IQ`.

Round 29 repaired output page 2 and output page 64 in place. Native readback of
page 2 confirms the full-slide cover crop plus editable Bebas Neue title and
Roboto Condensed quote text. Page 64 readback confirms the editable
Fault/Error cover title and three quote lines. The fresh Google PDF has 142
pages, is 5,299,986 bytes, and has SHA256
`fb172ef445e150960d683aa3b01cfcfeba5f627ceb2c0172eefde5168359e2c2`. It is
saved in ignored `out/.build/batch-01/wip-round29-after-cover-photo-panels/`;
the affected pages were visually compared with exact Fall PDF page 1 from
each source deck. This same WIP remains unaccepted; the 147-slide local
candidate is not yet integrated. The export used the documented connected
helper and bounded compatibility route. No shell or network downloader was
used.

## Historical Batch 1 WIP — Round 34 (superseded by Round 58 acceptance)

On 2026-11-28, Drive metadata confirmed that the same full-batch WIP remains
in the CS 408 project root: ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, native Slides MIME type,
parent `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, title
`CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`, and size
20,356,502 bytes. Native Slides readback returned revision `2TePmxHN4YTmwg`.
There is one full-batch WIP; it has not been moved to `Pilots` or duplicated.

The fresh Round 34 Google export has 142 pages, is 5,278,199 bytes, and has
SHA256 `f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`.
It is at `out/.build/batch-01/round34-final-review/presentation.pdf`; its
142 pages were rendered at 72 dpi under the same ignored directory. The
export used the Slides helper with one bounded `include_base64: true`
compatibility fetch; no shell or network downloader was used.

Output page 42 maps to Fall Introduction PDF page 16. The fresh export was
visually compared with that exact source after the last native heading edit;
the heading position and size, rotated banner text, three editable white
bullet dots, and banner placement now closely match. Other selected Round
30–34 repairs are listed in the [conversion runbook](SLIDE_CONVERSION.md).
All 76 populated speaker-note text objects in the WIP were set to 8 pt and
native readback confirmed every populated text run at 8 pt; 66 note
placeholders have no text and remain empty. Apply and read back this 8 pt rule
on each later batch without a visual notes review. Full-page source comparison
and build classification remain open; the WIP is not accepted.

## Round 35 checkpoint

The same native WIP remains in the project root, ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, with 142 ordered slides at
native revision `To489WEWXyjpnw`. The Round 34 PDF remains the latest slide
export: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. Round
35 made only a speaker-note formatting change; it did not change slide order
or visible slide content, so the PDF remains current for slide review.

All 273 text runs across 76 populated speaker-note shapes now read back at
8 pt. The other 66 note placeholders have no text. The tracked batch candidate
builder applies explicit 8 pt styling to copied notes. The updated build map
classifies 19 of 52 build-bearing slides; 33 remain. Batch 1 is not accepted;
full-page review, structural reconciliation, and remaining repair work are
open. Continue in the same full WIP and keep Drive operations within the CS
408 project folder, paced at least 5.5 seconds apart.

## Batch 1 checkpoint after Round 36

At the end of Round 36, the same native WIP remained a 142-slide presentation in the project
root, ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, at revision
`To489WEWXyjpnw`. Its latest slide export remains the Round 34 Google PDF:
142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`. No
Google Slides write was made during Round 36, so the native order and PDF remain
unchanged.

The Round 36 ignored local candidate was
`out/.build/batch-01/round36-build-classification/`. It has 228 ordered slides,
a 228-row source/build map, valid ZIP integrity, and a 228-page diagnostic PDF.
Twenty-seven source slides expand into 144 cumulative states; ten
no-expansion decisions retain one static slide each. Thirty-seven of 52
build-bearing slides are classified and 15 remain. The row-by-row build on
Fault/Error PDF page 77 retains both tables as editable tables. All 270
populated local candidate note runs and all 273 populated WIP note runs read
back at 8 pt; no note visual review was done. Batch 1 remains unaccepted.

At that checkpoint, the remaining build classifications, full-page review,
and structural reconciliation were open. The Introduction schedule at Google
output page 26 remains user-owned and untouched. Pace Drive calls at least 5.5
seconds apart and keep work within the CS 408 project folder.

## Batch 1 state at the end of Round 39 (superseded by Round 40)

The WIP is still the single 142-slide native presentation in the project root,
ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. Drive metadata confirms
native Slides MIME type, project-folder parent
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, and size 20,356,502 bytes. Native
presentation readback confirms revision `To489WEWXyjpnw`. The latest Google
PDF remains Round 34: 142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`.

The local candidate in ignored
`out/.build/batch-01/round39-page24-repair/` has 272 ordered slides and map
rows, valid ZIP integrity, and 272 local PDF pages. Its PPTX is 41,741,711
bytes, SHA256
`3fc340887af03f12bd5669a4dbfe5453f5e4ea06714121e48c376df56f96c164`; its
diagnostic PDF is 5,228,469 bytes, SHA256
`86b78b494deac683ab634a181623566c16b373859d1ef00da044b716e145cb53`. All 52
build-bearing slides are classified: 37 expand into 198 cumulative states
and 15 keep one static slide. Its 305 populated note runs read back at 8 pt.
Earlier native readback recorded 273 populated WIP runs; this session's native
API response returned 133 populated runs, all explicitly 8 pt. Sixty-six
placeholders have no text. No speaker notes were visually inspected. Round 39
made no Slides write, so the WIP order and Round 34 PDF are unchanged. Full
local page review is complete; structural integration into the same native
WIP, fresh Google export, native readback, and page-by-page Google review
remain open. Batch 1 is not accepted. Keep the user-owned Introduction
schedule at Google output page 26 untouched. Continue to pace Drive calls at
least 5.5 seconds apart and use Drive only within the CS 408 project folder.

The latest notes-free native text readback was reconciled against the complete
local candidate. The tracked correspondence map covers all 142 current WIP
slides; 14 provisional state assignments were corrected. The companion gap map
records the remaining 130 candidate slides at 32 insertion anchors, and both
maps cover all 272 candidate rows. See the
[correspondence reconciler](reconcile_batch01_wip_candidate.py). This step was
read-only; the WIP remains at revision `To489WEWXyjpnw`.

## Round 40 Drive-state snapshot and insertion pilot (historical)

The same full native WIP remains at the shared project root, with 142 ordered
slides and native revision `81I4pqOtZCYd2A`. Round 40 updated speaker notes
to 9 pt on every slide, including one ordinary-space run in each of the 66
previously empty note bodies. Native readback found 339 runs, all at 9 pt. The
notes-only update did not change visible slide content or order, so the Round
34 142-page Google PDF remains the latest visual export. Do not inspect notes
visually.

The local 272-slide candidate still has 130 map rows to add at 32 insertion
anchors. The corrected 14 source/build mappings are source/map alignments,
not visual repairs. A nine-slide test deck in Drive `Pilots`, ID
`1qz2QdqzzT0m5tlSm1iS2LhOUHAKenZ0UonmSPU9z7R0`, verified duplicate with
child-object ID mapping, delete, and slide reposition requests. Keep the
full WIP in place at the project root and use the pilot only as technical
evidence.

The current Drive permission setting is “Allow all tools”; no approval is
pending. Before any future approval request, first try to update the live
`STATUS` Doc with the exact blocked operation and scope. If that write is
itself blocked, use the platform's real approval flow rather than an ordinary
chat request. Keep Drive operations serial, at least 5.5 seconds apart, and
limited to the CS 408 project folder.

## Batch 1 Drive state after Round 42

The full Batch 1 WIP remains the same native Slides file in the project root,
ID `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`, with 142 slides and
revision `81I4pqOtZCYd2A` at the Round 42 verification. Drive metadata confirms
it remains directly in the project root. No full-WIP write was made during
Round 42. The Round 34 Google PDF remains the latest full export
(142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`).

Round 41 used the connected Slides readback with `presentation.slides` and
`pageElements`, recursively collecting text and element IDs from grouped
objects. Compact presentation-text readback can omit nested group text and
mislead source/build-state alignment. The full readback, exact PDF renders,
and ordered source map together confirm that all source pages are represented;
the 130 current structural gaps are additional build states at 31 anchors.
Thirty map corrections include two exact-source visual overrides: WIP slides
128 and 136 match the final 7/7 states of Fault/Error pages 65 and 73 because
the intermediate diagram masks retain the same element IDs and text. Only
Introduction page 26 remains partial. The overrides are tracked in
`batch-01-wip-visual-alignment-overrides.json`. The same 11-slide pilot in
`Pilots` confirmed cloned grouped-object deletion and editable `deleteText`
operations. Round 42 verified `deleteTableRow` on a duplicated grading-table
slide, and verified `replaceImage` and `createImage` using a local image
sidecar on two small pilot slides. Native readback confirmed the replacement
and created image objects. These are operation tests, not proof of full-batch
visual fidelity. The 130 manifest rows have been classified across hidden
shapes, text paragraphs, drawing-object deletion, picture masks, and table
rows; some rows contain more than one operation type. All target IDs match
the current native slides except that the locally repaired Introduction page
26 diagram image (object `350`) is absent from WIP slide 58. Candidate output
72 contains the required 2048×736 image and its target geometry; create it
only on state 9/9, and skip deletes for that absent object on states 1–7.
The tracked dry-run planner
[`prepare_batch01_wip_state_plan.py`](prepare_batch01_wip_state_plan.py) now
emits 130 duplicates, 617 phase-one edits, and 129 single-slide position
updates for 31 anchors, with 13 local image sidecars. The final planned order
contains 272 unique slide IDs. Pilot checks also found that `deleteText(ALL)`
can leave an empty bullet marker, so the zero-content object at candidate
output 102 is deleted; multi-slide moves must use current deck order, so the
plan uses one-slide position requests in simulated candidate order. No full
WIP write has occurred. Before applying it, re-read the same root deck's
metadata and revision, validate target IDs, and use the exact revision in
`requiredRevisionId`. After each write set, wait at least 5.5 seconds before
another Drive call. Continue using no shell downloader for Drive files or
signed references.

## Batch 1 Drive state after Rounds 45–49

Drive metadata still identifies one native full-batch WIP in the project
root: `1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. Its title remains
`CS408 Batch 1 - WIP - needs fixes - 142 slides (Round 23)`; do not create a
duplicate or rename it while it is unaccepted. A fresh native read returned
272 slides at revision `9XZgOPRlL04Qkg`. The separate 617-request structural
write returned 617 replies. Readback found every planned slide ID exactly
once, including all 130 clones and new Introduction page 26 image
`b1o072_image350` on state 9/9. The user-owned schedule slide is object `p26`;
phase one did not target it.

The WIP was reordered in Round 45. Its native readback at revision
`iFundVtnBZdjXg` confirms all 272 slide IDs exactly match the candidate order;
the schedule object `p26` is at output 29 and its content was not changed. The
Round 34 Google PDF is still the last full export (142 pages, 5,278,199 bytes, SHA256
`f209ce582c79ec0934992b157639c6ead8b53ff237867988ba5e2641cc5f72aa`) and
predates this write. The updated dry-run planner produces a separate reorder
batch with all 272 final slide IDs exactly once: 129 actual moves followed by
143 same-position no-ops. Round 44 sent a same-position request for Pilot
slide `p1` at index 0, and Google accepted it. Readback at revision
`mwVhbcO6V10VyA` returned the original sequence of all 11 Pilot slide IDs.
The fresh Batch 1 WIP readback at revision `9XZgOPRlL04Qkg` contains all 272
expected IDs. The tracked [live-order planner](plan_batch01_wip_reorder.py)
validated the map and simulated 129 moves plus 143 no-ops from that exact
sequence; readback SHA256 is
`d4d1aaf02e0cef3f9d3a9896d1a6aad1653d3c44b896e32e912b4131ea48ac11`, with
the ignored plan at `out/.build/batch-01/round44-reorder-plan.json`. Round 45
applied its 129 moves and 143 no-op requests in one guarded mutation after a
fresh revision check. Native readback confirmed the resulting final order.
Round 46's full native readback at revision `iFundVtnBZdjXg` verified all 272
notes pages and speaker-note objects. All 689 note runs have explicit 9 pt
font size, including 411 blank anchors; no run is missing or differently
sized. The per-slide results are in
[`batch-01-round45-native-note-audit.csv`](final-batches/batch-01-round45-native-note-audit.csv).

Round 47's export is historical. Round 49 exported the pre-repair WIP state at
revision `qVgcaeWdTHOQnw` with the Slides export/render helper. The Round 49 Google PDF
has 272 pages, is 7,882,102 bytes, and has SHA256
`c6ce4c168b8b129318f186120fadff01a2ae8e22352480df03acc17e98701051`. It was
rendered locally and compared on 34 contact sheets against every mapped page
in the exact Fall Introduction and Fault/Error PDFs. The earlier repairs on
outputs 2, 30, 58, and 59 read back as intended; 276 blank bullet paragraphs
were removed from 132 slides and confirmed gone by native readback. The
high-resolution comparison confirmed reversed arrows at output 35, clipped
human figures at output 97, and an incorrect three-frame collage at output
130; output 131 matches its source. Continue following up build sequences at
outputs 64–72, 210–216, and 240–246 and title fit across outputs 166–192.
The user-owned schedule object `p26` is output 29; preserve it unchanged.
Round 50 superseded this visual baseline with the post-repair export and
repairs to outputs 35, 97, and 130. The WIP remains unaccepted until the
remaining review, final exception recording, and acceptance checks are
complete. The full findings are in the
[Round 49 runbook entry](SLIDE_CONVERSION.md#round-49--full-wip-google-export-and-visual-scan)
and [Batch 1 diagnostic](final-batches/batch-01-diagnostic.md).

For a native comment that must appear on a specific slide, use the native
Slides `insertComment` request with the slide page object ID, pass the current
revision, then read the thread back with `get_presentation_comments`. On
2026-11-29 the user confirmed “my test comment 3” is visible on slide 1. Drive
file-level comments did not appear on the slide. The example request and
thread evidence are in [Slides comments](#slides-comments); annotation does
not count as slide repair.

For recursive group readback, the Slides REST field is `elementGroup`; the
connector rejected the guessed field path `pageElements.group.children`.
Request the full presentation resource when an incomplete field mask would
hide nested IDs. See the official
[PageElement and Group schema](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations.pages).

## Slides comments

For a comment that must visibly belong to a particular slide in the Slides
editor, use the native Slides API `presentations.batchUpdate` request
`insertComment`, with the slide's native page `objectId` and the comment text.
Example request body:

```json
{"insertComment":{"content":"Review note","objectId":"p1"}}
```

Read the current presentation and revision first, submit the request through
the connected Slides batch-update tool with the required revision, then read
the thread back with `get_presentation_comments`. The returned page anchor
should identify the intended native slide ID. On 2026-11-28, this was tested
on Batch 1 slide `p1`: native Slides `insertComment` created “my test comment
3”, its thread readback anchored it to page `p1`, and the user confirmed that
the comment was visible on the slide. Thread ID:
`doco.fbHy4JHq9mMdoEYDPEw30A`.

Follow-up confirmation on 2026-11-29: the user again reported seeing “my test
comment 3” in the slide UI. No new comment write was needed for this
confirmation.

Do not use the Drive file-comments tool for a slide-anchored comment. A prior
Drive API comment (“my test comment 2”) was returned as a Drive-level thread
with `anchor: null`; the user could not see it as a slide comment. Google's
[Slides comment guide](https://developers.google.com/workspace/slides/api/guides/comments)
documents the native workflow, and the [Drive comments guide](https://developers.google.com/workspace/drive/api/guides/manage-comments)
explains that comments on Workspace editor files are unanchored. The native
comment changes the presentation revision but does not alter slide content;
do not count comment tests as slide repairs or acceptance evidence.

## Batch 1 Drive state after Round 56b review

Fresh metadata verified the same 272-slide native WIP in the designated
project root, ID
`1EYXO-ZvBcLhUg9-JdA0t6C78sSx6Ki-4OGnIeYM9IME`. The latest native readback
confirmed 272 slides in candidate order at revision `LKa7qE7SnaYQHQ`. The
project-root parent and native Slides type were checked; the displayed title
still says “142 slides (Round 23)”. Do not duplicate, move, or rename the WIP
before acceptance. Output 29, schedule object `p26`, remains user-owned and
unchanged.

The current Google PDF has 272 pages, is 8,082,562 bytes, and has SHA256
`7dc1fafffdb1605f620ec39ac258bc12e9220fe058ec830b6764e3ba7d5a9ccf`. It is
saved under ignored
`out/.build/batch-01/round56b-posttransform-google-export/presentation.pdf`.
That local scratch copy was removed in the 2026-12-03 cleanup; the path above
is historical provenance. Its hash and tracked page-review evidence remain.
The connector's bounded `include_base64: true` compatibility path was used
with the documented `slides-stdin-receiver.pl`; no `curl` or shell/network
downloader was used. If a rendering helper times out after exporting, verify
the saved PDF with `pdfinfo` and render affected page ranges from that same
PDF rather than repeating the Drive call.

Round 54 reviewed outputs 224–225 against exact Fall Fault/Error PDF page 69.
Round 55 repaired outputs 240–246 with the tracked
[`repair_batch01_fault_error_page73_states.py`](repair_batch01_fault_error_page73_states.py),
which removes only later SVG vector layers according to the decoded build
map. This preserves overlapping static paths; the diagram region is
image-backed, while surrounding content and titles remain editable. Round 56
repaired the output 165 thought-cloud image crop using the exact PDF page 36,
then set the Modeling Computations title to one line across outputs 166–192.
After `replaceImage`, native readback must supply the new intrinsic image
dimensions before transforms are computed; the same old scale can misplace or
overflow a different-sized image.

Round 56b inspected all 272 mapped output pages in 34 contact sheets. Exact
Fall PDFs were used for source-page comparison; build variants were checked
against decoded Keynote progression when their PDF contains only the final
state. No new visual defect was identified. The full-page outcomes are in the
[Round 56b review record](final-batches/batch-01-round56b-full-page-review.csv)
and the `round56b_visual_review` column of the
[272-row source/build map](final-batches/batch-01-round39-expanded-map.csv).
Batch 1 remains unaccepted pending its exception and acceptance record.

Round 57 made no Drive write. A fresh full native readback retained revision
LKa7qE7SnaYQHQ and the 272-slide order. The work was local package validation:
it repaired the candidate's missing speaker-note relationships in ignored
build space and reconciled all 272 slides with the current map. The native
Drive WIP and Round 56b Google PDF are unchanged; output 29 / p26 remains the
user-owned exception.

The live native Google Doc `STATUS` is in the project root; refresh it about
hourly and after milestones, read its metadata before editing, and update it
with the exact blocked action/scope before any permission request. Keep the
order and full content requirements in [`PLAN.md`](../PLAN.md#required-live-status-document).

## Historical project state — 2026-11-29, Round 58

Batch 1 is accepted; Batch 2 is active. The accepted Batch 1 deck remains in
the shared project root under the same ID and has 272 slides at revision
`LKa7qE7SnaYQHQ`. The user confirmed output 29 / `p26` is fine and the slide
was not changed during acceptance. Continue the full project through all 16
batches; no temporary approval, tool failure, or missing reference ends the
work. Record the dependency in STATUS, continue independent work, and resume
the dependent operation. No reason is a good reason to stop before all 16
batches pass acceptance.

Google Drive “Allow all tools” and session-wide project
`libreoffice --headless` authorization are active. The usage helper succeeded
through the approved command prefix at 2026-11-29 19:14 UTC with `5h 88% left · weekly
61% left`. The command prefix is approved for this session; no permission is
currently pending. The earlier sandbox `python3 codex_usage.py read` failure
was recorded in STATUS before escalation. For a different future command,
first update STATUS with the exact action and scope before requesting approval.

Round 58 acceptance is metadata-only: the same presentation ID and project
parent were verified after renaming it in place. No slide content changed, so
the already checked 272-page Google PDF remains the visual evidence. See the
[acceptance record](final-batches/batch-01-acceptance.md) and the
[reusable conversion and repair method](SLIDE_CONVERSION.md#batch-1-reusable-conversion-and-repair-method).

## Historical project state — 2026-11-29, Round 59

Batch 1 is accepted; Batch 2 is active and not accepted. The full Batch 2
candidate and generated build-state map are still being prepared. The only
Batch 2 Slides deck is a small `Pilots` test; no full Batch 2 WIP is in the
project root. The [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md)
tracks its maps, repairs, and open issues.

Round 59 verified the editable Input Space source slide 8 repair in a fresh
one-slide Google import. The local repair restores the exact Fall PDF portrait
mask and corrected editable sentence/code geometry. Google substitutes Arial
for Source Sans Pro during import; a revision-guarded native Slides update
restored Source Sans Pro and paragraph spacing in the pilot. Its latest Google
PDF is one page, 313,545 bytes, with SHA256
`29531938f3f3ddd8bde6cb9e4f82664bca79e21b89f7ae79915689a4a38840a6`. This
repair remains to be integrated into the complete candidate/WIP.

Google Drive “Allow all tools” and session-wide project
`libreoffice --headless` authorization are active; no approval is pending. The
usage helper last succeeded at 2026-11-29 15:40:56 Indianapolis time with
`5h 78% left · weekly 59% left`. A later read at 15:42:33 failed because the
Codex CLI exited while loading its status screen; retry the reader at the next
STATUS refresh. Continue using only the designated CS 408 project folder,
keep Drive calls at least 5.5 seconds apart, and update STATUS with an
Indianapolis-local timestamp and its full ordered contents about hourly and
after milestones.

## Historical project state — 2026-11-29, Round 60 (superseded by Round 61)

Batch 1 is accepted; Batch 2 is active and not accepted. There is no full Batch
2 deck in the project root. Its 92-slide static baseline still needs build
classification/expansion and the generated-slide map. The page 8 portrait/text
repair and page 2 agenda/bullet repair are separately verified in small
`Pilots` decks, but neither repair is integrated into the complete baseline.
Page 2's native two-level editable bullets, mixed-style text, and 9 pt notes
were read back from the page 2 pilot; the fresh 2-page Google PDF was inspected
against exact Fall PDF page 2. The [Batch 2 diagnostic](final-batches/batch-02-diagnostic.md)
tracks the remaining slide 3 diagram, table-frame, build-map, and full-WIP work.

The page 2 pilot is
[CS408 Batch 2 Input Space page 2 bullet repair pilot](https://docs.google.com/presentation/d/1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0/edit),
ID `1MFWAcxmrNPD7-sx_JYPfy4NOcRcl2ZwYhm7uYxCe9M0`, native Google Slides,
434,182 bytes, parent `Pilots`
(`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`), revision `dxUNREHTdb0Gyg` on slide
`p2`. Its exported PDF is 2 pages, 47,534 bytes, SHA256
`ca5e9cf25869c1554f942f96dae19026c8c55c489411b4a8d14934310cc38f2c`.
Export used the installed Slides helper and bounded `include_base64: true`
fetch wrapper; no shell/network downloader was used.

Google Drive “Allow all tools” and session-wide project
`libreoffice --headless` authorization are active; no approval is pending. The
usage reader succeeded at `2026-11-29 16:07:27`
(`America/Indiana/Indianapolis`) with `5h 75% left · weekly 59% left`. Keep
Drive calls serial with at least 5.5 seconds between them and use only project
folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`; small tests belong in its `Pilots`
folder. Refresh STATUS about hourly and after milestones, keeping all sections
in required order and the timestamp at the current Indianapolis local time
with the timezone explicitly labeled. Before any future permission request,
first try to update STATUS with the exact blocked operation and scope.

## Historical project snapshot — 2026-11-29, Round 61 (superseded by Round 63)

Batch 1 is accepted; Batch 2 is active and not accepted. A rebuilt 92-slide
static candidate includes the local repairs for Input Space source slides 2,
3, and 8, at outputs 42, 43, and 48. Its source/build map still needs
classification and expansion. No full Batch 2 WIP deck is in the project
root at that checkpoint. Four table frames remain open on source slides 11, 13, 17, and 34
(outputs 51, 53, 57, and 74).

Round 61 repaired the page 3 graph in the small native pilot
[CS408 Batch 2 Input Space slide 3 graph repair v3](https://docs.google.com/presentation/d/14Y-9j4H1kWMH9viZ7MtkX6hjZm0WL-TonhmVLG9ME5Y/edit).
Its latest revision is `gGykbex72iHF7A`, native Google Slides MIME type, and
parent `Pilots` (`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`). The fresh PDF has two
pages, is 100,642 bytes, SHA256
`22fdc6f253372ef1e0fffab0bea74878d0348f2cbc19964af74b7644afe6d394`. The
Slides export/render helper fetched it using the bounded `include_base64: true`
compatibility path; no curl or shell/network downloader was used. Native
readback verified 14 pt Source Sans Pro legend labels and 41 pt bold,
underlined “Last Time”/“Today” headings; both pages were inspected.

The STATUS Google Doc remains the same native file in the project
root. Its refresh at this checkpoint was 2026-11-29 17:09 EST
(`America/Indiana/Indianapolis`), with no Drive or LibreOffice approval
pending. `python3 codex_usage.py read` succeeded at 17:09 Indianapolis time
with `5h 90% left · weekly 57% left`. These values are historical. Continue
using only the project folder, space Drive calls by at least 5.5 seconds, and
update STATUS about hourly and after major milestones in the required order.

## Historical project state — 2026-11-29, Round 63 (superseded by Round 64)

Batch 1 is accepted; Batch 2 is active and not accepted. The full native
92-slide Batch 2 WIP is in the project root as
[CS408 Batch 2 - WIP - needs fixes](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit),
ID `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, revision
`C6Djthxksswvog`. The verified title follows `CS408 Batch 2 - ...`; repair
this same native file in place. Temporary and intermediate presentations,
including full-batch drafts or partial batches, belong in `Pilots`.

After native repairs to output pages 2–3, one fresh export produced a 92-page
Google PDF, 8,036,076 bytes, SHA256
`58b26a2441b9e95d320c66c2c303022cdf7f8254b42435a9d5fde6ae8aa39cf8`. Both
pages were checked against exact Fall PDF pages 1–2. This targeted review is
not full acceptance. Meaningful build states and final mapping remain open;
all pages still need complete post-repair inspection. The latest usage read at
17:48 Indianapolis time was `5h 87% left · weekly 57% left`.

Use Drive only in project folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, pace
calls by at least 5.5 seconds, and export through the documented Slides helper
with bounded `include_base64: true` when the complete PDF is under 10 MB. No
Drive or LibreOffice approval is pending. Refresh STATUS about hourly and after
major milestones, including its required Indy timestamp, Arial 8 pt all-text
format, and prescribed section order.

## Historical project state — 2026-11-29, Round 65 (superseded by Round 69)

Batch 1 is accepted; Batch 2 is active and not accepted. The existing native
Batch 2 WIP remains in the project root under the exact title
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, revision
`C6Djthxksswvog`. Its 92-page Google PDF has targeted review on pages 2–3;
complete post-repair inspection is still open.

A full table readback found 21 empty native tables across 19 output slides:
51–59, 68–69, 74–76, 79–81, 84, and 86. These map to source slides 11–19,
28–29, 34–36, 39–41, 44, and 46. Source slides 39 and 40 each contain two
tables. The selected source/build map and converted PPTX now confirm a
one-to-one match between 21 selected graphic-frame tables and 21 native
Google tables by source page and row/column dimensions. The earlier
four-table and 15-source-table counts were provisional and are corrected.
The tracked 312-cell
[table map](final-batches/batch-02-input-space-table-map.csv) records the
source text and PDF-measured geometry; the request generator is
[`repair_batch02_inputspace_tables.py`](repair_batch02_inputspace_tables.py).
Output pages 51 and 52 visibly lose the source table contents, and some
imported column widths differ from the source. Apply the map to the same WIP,
read back the changed tables, then export and inspect affected pages.

Keep Drive use inside project folder `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`,
space calls at least 5.5 seconds apart, and use the documented Slides helper
for exports; no Drive or LibreOffice approval is pending. The latest usage
reader value was `5h 82% left · weekly 56% left` at 18:30 Indianapolis time.

## Historical project state — 2026-11-29, Round 69 (superseded by Round 74)

Batch 1 is accepted; Batch 2 is active and not accepted. The same native
Batch 2 WIP remains directly in the project root with exact title
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, and current revision
`7ccoMWkQBSbc_g`. Use the title pattern `CS408 Batch <n> - WIP - needs fixes`
for every active full-batch deck. Keep the full deck in the root, repair it in
place, and rename the same file only after acceptance to
`CS408 Batch <n> - accepted - <descriptor>`; never upload a duplicate full
batch. Small tests only belong in `Pilots`.

Round 69's fresh Google PDF came from revision `D8n9wFBGSiVqZA`, has 92 pages,
is 6,806,325 bytes, and SHA256
`123b1e92accc42f10cd9a424e36cb4aa4fdd36ad5e8a7aa0d71cf13ce3c3ea86`. The
documented bounded `include_base64: true` compatibility wrapper was used
because the `include_base64: false` stream returned a file reference without
a mounted `workspace_path`. The helper completed all 92 renders at 72 dpi.
The export is under ignored
`out/.build/batch-02/full-wip-google-round69-portrait-crop-repair/`; no shell
or network downloader was used. Output 52's `OR` labels were adjusted after
this export, so a new PDF is required after the next repair set.

Round 69 confirmed exact Fall photo crops at outputs 51, 53, and 54. The
tracked [`prepare_batch02_inputspace_partition_portraits.py`](prepare_batch02_inputspace_partition_portraits.py)
extracts only those photo regions from the exact source PDF. The native WIP
uses separate Google image objects at the measured source positions; slide
text and tables stay native and editable. All 21 tables are populated with
312 mapped cells and have zero empty cells on native readback. Their full
visual comparison, build expansion, complete page scan, and native notes
readback remain open.

The subsequent output 52 `OR`-label spacing write is at native revision
`7ccoMWkQBSbc_g`; Round 69's PDF predates it. The full WIP is titled exactly
`CS408 Batch 2 - WIP - needs fixes` and must retain the `CS408 Batch <n> -`
prefix. Export a fresh full PDF after the next repair set and inspect every
page before acceptance. At 19:42 Indianapolis time on 2026-11-29, usage was
`5h 76% left · weekly 55% left`; Drive and LibreOffice permissions were active.

## Historical Batch 2 Drive checkpoint — 2026-11-29 20:50 Indianapolis time (superseded by Round 74)

The live Batch 2 native presentation remains in project-root folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn` with ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`. A fresh Slides readback
confirms 92 ordered slides, revision `MMdHUtNxe-uXjg`, and the exact Drive
title `CS408 Batch 2 - WIP - needs fixes`. Keep this title form for active
full-batch decks and repair the existing deck in place.

At that checkpoint, Round 71's PDF was stale for Round 72's native edits to
outputs 74 and 84. The current export and recovery workflow are recorded below.
For PDFs below 10 MB, use the documented Slides render helper with the bounded
`include_base64: true` compatibility wrapper when the streamed reference lacks
a local path. Do not use `curl` or another shell/network downloader, and keep
Drive operations at least 5.5 seconds apart.

The 20:39 sandboxed `python3 codex_usage.py read` attempt exited while loading
the Codex CLI status screen. The failure and previous successful value were
recorded in STATUS before the platform command approval was requested. The
approved read then succeeded at 20:49 Indianapolis time with
`5h 69% left · weekly 54% left`, and STATUS was refreshed with that value.
Google Drive “Allow all tools” and the session-wide project LibreOffice
authorization are active; no approval is currently pending. For any future
command escalation, update STATUS with the exact action and scope first.


## Historical Batch 2 Drive checkpoint — 2026-11-29 21:13 Indianapolis time (Round 74 PDF remains latest; state superseded by Round 75)

The same native Batch 2 presentation remains in the project-root folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, with exact title
`CS408 Batch 2 - WIP - needs fixes`, 92 ordered slides, and latest verified
revision `l-oeZoiXRn3Mfg`. Continue repairs in place.

Round 74 is the current Google export: 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`, under
ignored `out/.build/batch-02/full-wip-google-round74-table-header-repair/`.
The 120 dpi renderer returned 43 pages before its 30-second wait limit; render
the remainder locally from that same saved PDF in bounded chunks. Do not
re-export or download through shell for this renderer timeout. Round 74
confirms output 74 against Fall page 34 and output 84/86 headers/formula
against Fall pages 44/46. For every Google operation, use only the documented
project folder, keep Drive calls serial with at least 5.5 seconds between them,
and use connected tools for reads, edits, uploads, metadata, and PDF exports.
Google Drive “Allow all tools” and session-wide project LibreOffice
authorization are active; no approval is pending. The latest usage helper
read at 21:25 returned `5h 98% left · weekly 53% left`.

## Historical Round 75 local candidate status — 2026-11-29 22:21 Indianapolis time (superseded by Round 76)

No write or export was made to the Batch 2 WIP during Round 75; the STATUS Doc was refreshed separately. The project-root Batch 2 WIP
remains the same 92-slide native file at revision `l-oeZoiXRn3Mfg`; Round 74 is
still its latest Google PDF. The 327-slide Round 90 expanded PPTX and map are
local ignored build artifacts. Do not upload a second full-batch presentation:
reconcile the candidate into the same existing WIP and verify its metadata and
revision immediately before the write. Then pace each Drive call by at least
5.5 seconds, read back native order and changed objects, and export a fresh PDF
through the documented connected helper. Keep small import tests in `Pilots`.

## Historical Round 76 Drive and local-candidate status — 2026-11-29 22:43 Indianapolis time (superseded by Round 77)

The existing native Batch 2 WIP remains in project-root folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, titled
`CS408 Batch 2 - WIP - needs fixes`, with 92 slides at last verified revision
`l-oeZoiXRn3Mfg`. No WIP write or fresh PDF export occurred in Round 76, so
Round 74 remains the latest Google PDF for the live revision. The STATUS Doc
was refreshed separately.

The Round 91 local candidate contains 329 ordered slides and 329 map rows (277
build states, 50 source slides, and two dividers), with 9 pt speaker-note
metadata on every slide. It includes the Input Space slide 8 three-state build
and the source slide 9 arrow repair. It has not been uploaded or reconciled
into the existing WIP. Continue with that same deck; verify exact metadata and
revision immediately before edits, pace every Drive call by at least 5.5
seconds, read back native order and changed objects, export a fresh Google PDF
after each repair set, and keep isolated tests in `Pilots`. Never use `curl` or
another shell/network downloader for Drive content.

## Historical Round 77 project state — 2026-11-29 23:22 Indianapolis time (superseded by Round 78)

Round 92 completed local Batch 2 build mapping and candidate validation; it did
not call Drive to write the WIP or export a new Google PDF. The last verified
WIP metadata in this project record is still the 92-slide deck
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, at revision
`l-oeZoiXRn3Mfg`. Round 74 remains the latest Google PDF for that live deck.
Because Round 92 made no change to it, read exact metadata and revision again
before the next write; do not infer freshness from the title.

The Round 92 local candidate was 356 slides with 356 map rows and 9 pt notes;
the manifest classifies all selected Batch 2 builds and crosswalks resolve all
85 Test Anatomy plus 238 selected Input Space targets. The local PDF is not a
Google export and is not acceptance evidence. Finish local visual repairs,
then repair the same native WIP in place, read back its new order and objects,
and export a fresh Google PDF through the documented no-curl connected helper.
Keep every Drive operation serial with at least 5.5 seconds between calls.

## Historical Round 78 Drive state — 2026-11-30 00:15 Indianapolis time (superseded by Round 79)

The native Batch 2 WIP was rechecked by exact metadata and Slides
readback in the designated project root. Drive reports the title
`CS408 Batch 2 - WIP - needs fixes`, parent folder
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`, and 92 ordered slide IDs. The last fully
logged native revision remains `l-oeZoiXRn3Mfg`; the WIP must be read again for
its current revision immediately before a future write. Round 74 remains the
latest full Google PDF: 92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`. Round 93
made no write to the full WIP and did not export a new full-deck PDF.

The nine-slide Round 93 Input Space slide 17 pilot was
[in `Pilots`](https://docs.google.com/presentation/d/1nTY9AnBM6Qr4YX5A9WP0C8MKyvjg0ok9mjXbGg3Q-bw/edit),
ID `1nTY9AnBM6Qr4YX5A9WP0C8MKyvjg0ok9mjXbGg3Q-bw`. Metadata confirms native
Google Slides MIME type and parent folder
`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`. Its latest readback has nine ordered
slides and revision `KZOpjUYR6RKcWg`. The pilot PDF was exported through the
connected Slides export helper using its bounded `include_base64: true`
compatibility path; no shell/network downloader was used. The inspected PDF is
9 pages, 139,178 bytes, SHA256
`f7ebfd49790396209dbb53a3199d48e43082e588be626cfdec3c4261bc210be6`. A later
native title-font change was confirmed by readback but has not yet had a fresh
PDF export. Keep the pilot in `Pilots`; it is not a full-batch deck.

The Round 93 local candidate had 356 ordered slides/map rows and 9 pt notes.
It remains under ignored `out/.build/` and has not been reconciled into the
existing WIP. Continue using the existing root presentation for the full batch;
do not create a duplicate. Drive calls remain serial with at least 5.5 seconds
between them. Keep PDF export on the documented connected helper route and do
not use `curl` or another shell/network downloader for Drive or signed URLs.

## Historical Round 79 Drive and pilot checkpoint — 2026-11-30 01:07 Indianapolis time

The Batch 2 full WIP remains the existing native presentation
[`CS408 Batch 2 - WIP - needs fixes`](https://docs.google.com/presentation/d/1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs/edit)
in project root `16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. Its last fully logged
readback is 92 slides at revision `l-oeZoiXRn3Mfg`; Round 74 remains the latest
full Google PDF (92 pages, 6,746,826 bytes, SHA256
`2af0d6e3e838de895f207a2dd3162ee6c17cd70dd5a3f7a786b8177603e62f1d`). No
full-WIP write or fresh full export occurred in Round 94. Re-read exact Drive
metadata and revision immediately before the next write.

The latest small slide-17 pilot is
[`Round 94`](https://docs.google.com/presentation/d/1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc/edit),
ID `1F6imTRux8s7g5xLlMLTQ0pGmFr0V8DK0sSSSY7s_BOc`, in `Pilots`
(`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`). Its native readback confirms nine
ordered slides at revision `1pLsxVTH4MD9DQ`, Source Sans Pro text, the
source-matched 36 pt Key Idea, a 920 pt body box, an editable 4×5 table,
preserved bold and underline runs, and 9 pt notes. The fresh Google PDF has
nine pages, 139,266 bytes, SHA256
`0aa5a37f8d26fa3cfb2a7f868fe2c662ea585b11a96c35fd7fbe0edea4411852`; page 9
was visually checked against exact Fall PDF page 17. The latest nine-page
pilot contact sheet has been reviewed across all eight ordered states. The
table grows by column; the Key Idea appears on the final state, matching its
mapped reveal. The pale-blue panel remains visible in earlier states as a
separate static shape.

The Round 94 local candidate has 356 ordered slides and 9 pt note metadata.
It remains an ignored local build artifact and has not replaced or been
reconciled into the full WIP. Google Drive “Allow all tools” and the
session-wide project `libreoffice --headless` authorization are active; no
permission is pending. Keep operations serial with at least 5.5 seconds
between calls, use only the project folder and its `Pilots` subfolder, and
export Google PDFs through the connected helper. Never use a shell/network
downloader for Drive or signed references.


## Historical Round 80 Drive and pilot checkpoint — 2026-11-30 02:08 Indianapolis time

The Batch 2 project-root WIP remains the existing native deck with 92 slides;
Round 74 is still the latest full-batch Google PDF. Round 97's 21-slide pilot
is in `Pilots`, ID `1VwIo3TRKqwXGJ46qrP2UruT5W50DdAyiRSAZXUUofq8`, at revision
`yzoS-V6LRu6U3w`. It contains the editable source divider and the 18 slide-11
states followed by two slide-15 states. Native readback confirms all 19 tables,
all 216 populated cells at Source Sans Pro 28 pt, and notes at 9 pt on all 21
slides. Its fresh PDF is 21 pages, 234,645 bytes, SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`; all
pages were inspected. No full-WIP edit or fresh full export occurred. Before a
future full-deck write, re-read exact metadata and revision and continue using
the same root WIP. Keep Drive calls serial, at least 5.5 seconds apart, and use
the connected export helper rather than a shell downloader.

## Historical Round 81 Drive and pilot checkpoint — 2026-11-30 02:21 Indianapolis time

Round 98's Test Anatomy source-slide-4 repair pilot is verified as a native
Google presentation in the `Pilots` folder, ID
`1OIcgXuq0IKx99wPr2gCh8XfllhitnEtzd2Fx2-RxhiM`. Exact metadata confirms its
pilot parent. It contains the divider plus ten ordered slide states at revision
`CqLAyVoOdrkyoQ`; native readback confirms the stale question prompt is absent,
the source title remains, and all 11 speaker-note runs are 9 pt. The fresh
Google PDF has 11 pages, 157,649 bytes, SHA256
`320a0d63af4e14008cb45c49226e7b9287782aa42a1f8ecc3f80577a4d26a482`. The full
Batch 2 WIP remains unreconciled at 92 slides; Round 74 remains its latest full
Google PDF. Re-read WIP metadata/revision before any write.


## Historical Round 82 Drive and pilot checkpoint — 2026-11-30 02:33 Indianapolis time

The R101 Test Anatomy source-slide-10 pilot is the native Google Slides file
`1DTivP0dB1-JzC8G4fRPsMMBUMrO9-T4MnfKGp7CHE2s` in `Pilots`. It has seven slides
at revision `BngvMDvS6v8zfA`. Its Google PDF is seven pages, 194,869 bytes,
SHA256 `f993803d78422a0ecaa0b54d0a2fe07bfaa0acc05911674a9c9d1c5952a1d5bf`.
The full Batch 2 WIP remains the existing 92-slide root deck; Round 74 remains
its latest full Google PDF. No full-WIP write occurred.


## Historical Round 83 Drive and pilot checkpoint — 2026-11-30 02:37 Indianapolis time

The R102 Test Anatomy source-slide-11 pilot, ID
`1L3zTwfAVVDvMsQxkUxBJCsFqnOpFaHHJSzWubbOVsQQ`, is a six-slide native Google
presentation in `Pilots` at revision `YxUAPdm7s9Bg6A`. Its PDF has six pages,
132,669 bytes, SHA256
`f9611b7598d14f286fd66f36ef9ee22213985beed070ed37b3293c90a1413392`. The
full Batch 2 WIP remains 92 slides; no full-WIP write occurred.


## Round 103 — Test Anatomy overlay pilot

The 7-slide representative pilot is `Batch 2 Round 103 Test Anatomy background pilot`, ID `1NciKO_7lPvQobv8Dv5of7IL2XBKVmxzX6Hvfi0U7fmw`, in the designated `Pilots` folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`. Metadata confirms native Google Slides and that exact parent. Native readback at revision `g8ZEv-MWfeslXg` confirms seven ordered slides and editable text/picture objects. The connected Slides export/render helper used the bounded `include_base64: true` compatibility path. The inspected PDF has seven pages, is 521,902 bytes, and has SHA256 `cec0081fd8a5c2002ecbf467eabbb5d78fbf9f640f0a5341ce3b1ba0db959f1c`. All seven pages were inspected; no shell/network downloader was used. This is a small diagnostic pilot and does not replace the full-batch WIP.


## Round 104b — Input Space cover Google pilot (2026-11-30 03:49 Indianapolis)

The one-slide pilot, ID `1ESeBuh4-7Qcwwssw8oHMg-GKrlJWCvKpimlPhVWeLP4`, is in
`Pilots`. Native readback confirmed the editable 97 pt Bebas Neue title and
the separate picture patch. The connected Slides export/render helper used
the bounded `include_base64: true` compatibility path and produced one Google
PDF page (462,850 bytes, SHA256
`37c3b036b5f2f335bad711bdd66af21a0df0b341de201e9db854dab33c68e6dd`). The
render was visually inspected against exact Fall PDF page 1. The source title,
panel, lower callout, and photo coverage are present. This pilot does not
replace the 92-slide full WIP; no full-WIP write occurred.


## Round 105 — Input Space slide 3 final-state pilot (2026-11-30 04:10 Indianapolis)

The one-slide native pilot is ID
`19jO_l-W33pi1MeOmxzllkNZNXfTHF6Qc__5WtALJgos`, stored in `Pilots`
(`1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`); Drive metadata confirms that exact
parent and native Slides MIME type. Native readback at revision `cflJSEUQkG66fg` confirmed one
slide and seven editable label text runs. The bounded Slides export/render
helper produced a one-page Google PDF (91,461 bytes, SHA256
`dd27ec93c31d5274b7b1f805b05ab562f367b717373772641d63e1b5ac941747`). After a
revision-guarded Source Sans Pro 14 pt update, the PDF was visually inspected
against exact Fall PDF page 3 and all legend labels fit on one line. No
full-WIP write occurred.

The same-session metadata check reconfirmed the active root WIP as
`CS408 Batch 2 - WIP - needs fixes`, ID
`1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, parent
`16vTRNocHa1rlPN1bii_w0b8Ce90XrFbn`. Native readback confirms 92 slides at
revision `l-oeZoiXRn3Mfg`; Round 74 remains its latest full Google PDF.

## Round 106 — Input Space slide 4 repaired-bullet pilot (2026-11-30 04:18 Indianapolis)

The fixed one-slide native pilot is `1OY36zDEZyXSsCzUuyzudZ0Qzi48oBYUdY7kVDOUOMkY`, revision `mUCWbBi1dqDDOg`. Native text readback has exactly six meaningful agenda paragraphs and no whitespace-only bullet paragraphs. The bounded Slides export/render helper produced one Google PDF page, 38,206 bytes, SHA256 `d2d32cbbab9fe5b221e2bdd48339df45f29f18327e29811c1d9fb42821337a67`, inspected against exact Fall PDF page 4. The pilot remains separate in `Pilots`; full-WIP integration is pending. No shell or network downloader was used.


## Round 108 — Input Space slide 7 merged-text pilot (2026-11-30 04:41 Indianapolis)

The two-slide native pilot is ID
`1sqYUa-YzZ-9JffAPds556x3KFXPy55UdsNn4YcZvrSk`. Metadata confirms native
Google Slides and parent folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj` (`Pilots`).
Native readback at revision `5PyEzdWK6PDDmA` confirms two slides, the merged
editable text box, Source Sans Pro 36 pt narrative, Source Code Pro 29 pt code,
and preserved notes. The bounded export/render helper produced a two-page
Google PDF (240,106 bytes; SHA256
`7979116182910a5a00d8a7f43f50340823f6e05be9755ba3e88d748dc3bd3683`); both
pages were inspected against exact Fall PDF page 7. No full-WIP write occurred.

## Round 116 — Input Space slide 14 pilot access and export

The one-slide native pilot `CS408 Batch 2 R116 - Input Space slide 14 - Pilot`
(ID `1-l4dJY16r_N6mHK8BwDD5ftYNly30AT0Bvjlcr5UZQ8`) is in the designated
`Pilots` folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`; exact metadata confirms its
native Slides MIME type and that parent. Native readback confirms one slide at
revision `esFztg0Tx9PFMw`, 21 editable page elements, and 9 pt speaker notes. The
connected Slides export/render helper used its bounded `include_base64: true`
compatibility path and returned one PDF page (120,896 bytes, SHA256
`4cd6dd5ae3b96fc318d85f0f4302aa43a348095e1ae07227956a8f5dd53e750a`). The
page was inspected against exact Fall PDF page 14. No shell or network
PDF-downloader was used; the existing 92-slide root WIP was not changed.


## Round 117 — reuse of the R97 slide-15 pilot

Fresh metadata reconfirmed that the existing R97 native Google Slides pilot
`1VwIo3TRKqwXGJ46qrP2UruT5W50DdAyiRSAZXUUofq8` is inside `Pilots`, and current
native readback reconfirmed revision `yzoS-V6LRu6U3w` with 21 slides. The cached
21-page Google PDF matches its logged SHA256
`8bd4e2de776f8c7de8c65c42de883f854f0e8e5328bbe3ba049742e63a9c8775`; pages
20–21 were re-rendered locally and compared with exact Fall PDF page 15. This
reused existing evidence and made no Drive write or new export.


## Round 121 — Input Space slide 19 pilot, metadata, and PDF

The six-slide native pilot `CS408 Batch 2 R121 - Input Space slide 19 states
226-231 - Pilot`, ID `1bAQ0-Zmo6lmKSwvhSPvuKIM23u2LF1m-R2Y6Zj5kQFo`, is in the
designated `Pilots` folder `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`. Metadata
confirmed the native Slides MIME type and exact parent; the final native
revision is `1gYM_M7VdfKqqA`. The connected export/render helper used its single
bounded `include_base64: true` compatibility fetch; no shell downloader was
used. The fresh six-page Google PDF is 83,674 bytes, SHA256
`79a28c2fd8b68248ad84bf3d8c175568bac6a49ad2902dc23d44413b3df5a736`, and all
six pages were inspected against exact Fall PDF page 19. The existing full WIP
was not edited; its 92-slide Round 74 export remains the latest full-batch
evidence.

## Round 122 pilot export and native geometry repair

The one-slide native pilot `CS408 Batch 2 R122 - Input Space slide 20 - Pilot`
is ID `1VrZxgGYl-kedFafXCGl7x_M6ucANcFx9FXqB0OB8JUA` in the designated
`Pilots` subfolder. Revision-guarded native edits restored two bold text runs
and widened four editable label boxes without changing their center points or
font size. Readback verified revision `J1IyCP7Mxgcy5Q`. The official Slides
export/render helper was used with the bounded `include_base64: true`
compatibility path, writing one PDF page (68,743 bytes, SHA256
`057121c3dd96a3f0f6bcfb471624d6960fb3d093fd5b7afb0d81c3d14cec6e7b`) and
120 dpi render. It was inspected against exact Fall PDF page 20. No shell or
network downloader was used. The existing 92-slide root WIP was unchanged.

## Round 126 pilot and STATUS/usage permission flow

The seven-slide R126 pilot, `CS408 Batch 2 R126 - Input Space slide 21 builds
233-239 - Pilot`, is ID `1v5a149AcaEhp3E8CPFyUz7p9Zphx66RjedYYMyfxem0`. Fresh
metadata confirmed native Slides MIME type and parent `1PHuKHahwY2PxviNWTM2f8kYmb7K-37Dj`
(`Pilots`). The final native revision is `aLGPA0pQmijGxA`. The official
export/render helper used the bounded `include_base64: true` compatibility
fetch and generated seven PDF pages (39,776 bytes, SHA256
`703fb12a832851325ed763ef6defc992d14df9b59b1c7ff14529d50883bc57f2`). All
pages were inspected against exact Fall PDF page 21. The existing 92-slide
root WIP was unchanged.

When `python3 codex_usage.py read` failed in the filesystem sandbox, STATUS
was updated before requesting command escalation. The platform `exec_command`
flow with `sandbox_permissions: "require_escalated"` then ran the exact
project command successfully and returned `5h 91% left · weekly 39% left`.
On 2026-12-01 at 04:23 Indianapolis time, the same read command succeeded in
the sandbox with the already-approved project prefix and returned
`5h 95% left · weekly 16% left`; no new approval was needed. Check the active
permission state and try the approved read first. If a future execution really
requires escalation, update STATUS with that exact command and scope before
using the platform permission flow.
Drive access and session-wide LibreOffice authorization were active; no Drive
or LibreOffice approval was pending. Do not substitute a chat-only request for
the command permission flow. Before any future command escalation, first write
the exact action and scope into the live STATUS Doc; if that Docs update is
itself blocked, use the platform permission flow.

The STATUS Doc's concise field order is permissions, current usage from the
helper, current work/near-term plan, then links to detailed local records. The
user's later request that STATUS was too long supersedes the historical
full-copy instructions above. Use Indianapolis and Italy local times on the
first line, keep text Arial 8 pt, and verify the changed text by Docs API
readback. Do not copy shell warnings or truncated output into STATUS.

## Round 127 pilot export and framed local PDF transfer

The R127 ten-slide pilot's final Google PDF was 142,335 bytes. `functions.exec`
does not support dynamic `import` for the helper module in this environment.
Do not switch to a shell/network downloader or manually paste base64 into a
command. For a small PDF returned inline by the authenticated Drive fetch,
use the skill's `slides-stdin-receiver.pl` framed protocol: prepare a new
`.build` output path, start the receiver in a TTY, wait for its ready marker,
send sequenced `D` frames, then send `C` and require the committed byte count
and SHA256 before rendering. The verified R127 file was 10 pages and had
SHA256 `38f44bd6142a919648220dc731e888d089baa28f09f28de63189677fbea29007`.
An ad-hoc `base64 -d` TTY stream truncated at 139,264 bytes and produced an
invalid PDF; discard such local output and use only the framed receiver. This
route uses the connector response and local renderer, with no network
downloader.

## Round 129 pilot export and bullet-preserving text repair

The two-slide R129 pilot export used the official Slides export/render helper
with its bounded `include_base64: true` compatibility fetch. Its Google PDF
has two pages, is 70,287 bytes, and has SHA256
`300b05d2d608fb3f28b00af098df28fca147e0df3defbba67c6172f1285a1e0b`; it was
rendered and inspected against exact Fall PDF page 24. No shell or network
downloader was used.

For a mixed-format body whose bullet glyph must remain smaller than its
narrative text, apply the complete paragraph's bullet size first (16.2 pt for
the 45% source bullet), then restore the narrative text with separate partial
`updateTextStyle` ranges that do not re-cover the complete paragraph. Set the
source family on both passes. This preserves the bullet glyph size while
changing narrative fonts; native readback should confirm the bullet and run
sizes before exporting again. The R129 pilot kept its pop and text-appearance
build states in order, used 36 pt for the first body paragraph and 34 pt for
the later paragraphs, and remained fully editable without image fallback.

## Round 130 native shape repair and STATUS readback pacing

On output 253, Google kept the callout shape's slanted geometry but imported
its editable text box horizontally. Applying a -13 degree transform with
`scaleX`, `scaleY`, `shearX`, and `shearY` aligned the text with the shape while
keeping it native. The source's text-outline treatment on “Black Box / SUT” is
not represented by Google Slides text styling; a dark-gray editable fill is
the documented visual approximation.

When restoring mixed text after an import, native readback must confirm the
bold/color runs and bullet sizes. R130's first paragraph-wide font updates
flattened mixed bold and enlarged the bullets. Reapplying 16.2 pt to each
complete paragraph, then updating the individual narrative runs separately,
preserved the smaller bullets; bold and foreground colors were restored as
separate targeted ranges before export.

The 2026-11-30 STATUS body update returned a successful Docs revision, but the
following large-document readback received a Docs API rate-limit response with
no `Retry-After` value. Do not replay a successful write. Wait before another
read, then fetch the current revision and verify text/style; continue local
work during the backoff. Keep the project STATUS requirements unchanged: local
Indianapolis time, the required section order, and Arial 8 pt on every
character.

## Round 133 Google Slides write-quota handling

During the four-state Input Space slide 28 pilot, two consolidated
`batchUpdate` writes returned HTTP 429 with quota reason
`WriteRequestsPerMinutePerProject` (600 writes/minute). Pacing calls at least
5.5 seconds apart does not guarantee the project write quota is available;
prior imported decks and earlier batch writes also contribute. Do not repeat a
429 in a tight loop. Read the current presentation revision after the error and
confirm whether it changed. Here it remained `J8RRYzkGi3f7-A`, so neither
emphasis request applied. Continue local validation/documentation and resume
with one small consolidated write after quota recovery, guarded by the fresh
revision. Keep each independent Drive/Slides call serial and paced.

## Round 150 Batch 6 live export freshness

The Batch 6 `batchUpdate` source-frame overlays to `p29` and `p30` succeeded at
revision `N-c72xYF1u-D0g` (04:03 Indianapolis). The first fetch returned an
older cached artifact; a later Drive API fetch at 04:07 returned the current
101-page PDF (4,526,468 bytes, SHA256
`0b9a1a6d4ca3698b0e42197cb29d06b60d68d0c88a48aa1c754c389f1df92efd`). Outputs
61–62 were individually inspected at 120 dpi and compared against exact Fall
pages 28–29: MAE 1.61% and 1.45%, respectively. Round 151 inspection of the
same export also found output 55 renders only two arrows and outputs 54 and 56
are blank, correcting the earlier baseline claim. See the source map and
Round 151 discussion in `SLIDE_CONVERSION.md`. Continue API-only Drive access;
do not use curl or another shell/network downloader.

## Round 180 — native picture frame repair on output 211

The full Batch 2 deck remains the same project-root presentation. Output 211
is WIP page 93 / native slide `p55`; output 210 is page 92 / `r179o210`.
After replacing `p55_i610`, Google readback retained a tiny effective image
frame, and the fresh PDF showed the photo too small. Recreating only the photo
as native image `p55_photo_repaired_r180` with an explicit 2,480,699 ×
3,404,881 EMU size, position `(2,551, 6,347,880)`, and `SEND_TO_BACK` restored
the source crop while preserving editable text, table, labels, and diagram.
The clone's replaced photo retained its correct frame. This is an
object-specific recovery: when `replaceImage` produces a bad result despite
matching transform readback, compare rendered PDF output, then recreate that
picture with explicit size/position and z-order. The fresh full PDF was
exported with the connected Slides helper through its bounded
`include_base64: true` compatibility path; no shell downloader was used. See
the [Round 180 review map](final-batches/batch-02-round180-slide15-review.csv)
and [runbook evidence](final-batches/batch-02-diagnostic.md#round-180--input-space-slide-15-outputs-210211-focused-review-passed).

## Persistent project continuity rule

**I WILL NEVER PAUSE OR STOP THE ACTIVE GOAL:** Continue working toward all 16 batches until every acceptance gate passes. A delayed permission, tool, or source does not end the work; continue independent progress and resume dependent actions when available. If Google Drive rate-limits calls, slow the Drive request pace, keep the required spacing, and continue local work while waiting.


## Round 248 — Native WIP readback and PDF export

The canonical full-batch deck ID was checked against the current project record before the native read, guarded edits, and export. The live root WIP is `1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs`, revision `0J1DPENMxTP74w`; fresh readback returned 275 ordered slides. The connected Google export produced a valid 275-page PDF (8,078,009 bytes, SHA256 `17bff04443545aae9f762d994f974617007fb9619d97fca17d355fe945948e2c`). The helper bulk render failed after saving the PDF; pages 52–56 were rendered locally from that PDF and visually inspected. No Drive call returned 404 in Round 248. When any future Drive call does return 404, verify the exact ID against fresh project-folder metadata or the canonical link, correct a copied-ID mistake, and retry a read before diagnosing connection/access failure.
# File deletion requires an explicit cleanup approval

**Never delete, trash, unlink, or remove any local or Google Drive file unless the user explicitly requests a cleanup, receives the exact full-path manifest, and separately approves deletion of those exact paths.** This applies to every project file, including temporary, failed, empty, duplicate, obsolete, and superseded files. A cleanup proposal or manifest alone is not approval. Delete only paths the user approved; otherwise preserve every file. This rule also applies to Drive copies created for API exports or testing.

## Quota and runaway-process causal order — 2026-12-28 follow-up

The two proposed causal orders are both technically plausible:

1. A request-producing retry loop can consume the project's request quota,
   start receiving 429 responses, and keep running if its retry policy has no
   stop condition or backoff.
2. A quota response can trigger a defective retry/error-handling loop, which
   then continues consuming CPU and may generate additional requests.

The available evidence does not establish either order. Earlier records show
both a Slides write-quota 429 (`WriteRequestsPerMinutePerProject`, 600/min)
and a separate Docs read-quota 429 (`ReadRequestsPerMinutePerProject`), but
they do not provide a timestamped request trace aligned to the user's process
snapshot. The snapshot's 414% CPU process was the Codex app-server; it does
not identify which child or API caller used CPU. The listed PDF receiver
processes wait for input and do not issue Google API requests themselves.

A fresh connected Slides API metadata read on 2026-12-28 succeeded for Batch
6 at revision `BlcqoHiQ6Njp0w` and returned 199 slide IDs. This rules out a
blanket current Slides API outage, but one successful read does not show quota
headroom and cannot rule out a brief earlier quota window. No quota counters,
429 response, receiver process, or API request loop was observed in this
fresh probe. Root cause and causal order remain unknown.

To distinguish the hypotheses on a recurrence, log one operation per line
with timestamp, API action, response status/reason, attempt number, and
elapsed time; cap retries and total elapsed time; use exponential backoff with
jitter only for retryable responses; stop immediately on a non-retryable
error; and give each export receiver a finite deadline. Correlate this trace
with process ancestry and CPU sampling. Do not run parallel export/retry
workers. A 429 should produce a delayed, bounded retry or a stop, never a
tight loop. Keep the raw response and process evidence in the workspace.

**2026-12-28 follow-up:** A metadata-only read of canonical Batch 6 succeeded
at revision `BlcqoHiQ6Njp0w` and returned 199 slide IDs. A workspace process
snapshot showed no active export receiver or API worker; it is not a
host-wide inventory. This confirms current reachability only. It provides no
quota counters and cannot resolve causal order. An API retry loop causing
quota, a quota error triggering a defective loop, and unrelated CPU/quota
events all remain consistent with the evidence.

**2026-12-28/29 bounded-transfer follow-up:** After a revision-guarded Order
11 repair, one canonical PDF export was fetched through the connected Drive
API (199 pages, 6,588,886 bytes). The official framed receiver ran under a
180-second deadline, committed the expected bytes and SHA256, and exited
normally; the resulting PDF was inspected. This did not reproduce the
reported stuck receiver. The transfer did not run an automated retry loop.
It confirms successful API reachability and transfer, not quota headroom or
the causal order of earlier CPU and 429 events. Keep receiver deadlines,
single in-flight exports, attempt/status/timing logging, and bounded backoff
for retryable 429 responses.

**2026-12-28/29 quota-first versus loop-first follow-up:** The user's two
causal orders remain plausible, and the evidence still cannot rank them. The
documented 429s are from different operations and quotas: one Slides
`batchUpdate` write (`WriteRequestsPerMinutePerProject`) and one Docs read
(`ReadRequestsPerMinutePerProject`). No event timestamps or request-attempt
trace tie either 429 to the 414% app-server CPU snapshot. Thus the evidence
does not show that the 429s were produced by a loop involved in that CPU
event, nor that either 429 triggered it. The process excerpt demonstrates a
high-CPU app-server and long-lived receiver/helper children; it does not show
their CPU attribution, parent/child API activity, retry counts, or event
ordering. Receivers waiting for framed data do not independently make Drive
requests. A request loop exhausting quota, a 429 error path spinning, and
separate CPU and quota incidents all remain consistent with what is known.

A new native Slides outline read on 2026-12-28/29 succeeded for the canonical
Batch 6 deck at revision `3pDk3yKHY7oCrw` and returned all 199 slides. This
confirms API reachability at that time only; it does not measure quota
headroom or test the historical CPU incident. Round 1630's single bounded
export completed normally, while Round 1633's successive Pilot PDF exports
returned byte-identical payloads despite changed native geometry. The latter
is evidence of stale export output/cache behavior, not by itself evidence of
quota exhaustion or a retry loop. No automatic API retry loop was used in
these checks.

For the next occurrence, preserve synchronized timestamps for each API
request/response and receiver start/exit, the attempt number and elapsed time,
process ancestry, and per-process CPU samples. A minimal distinguishing
record is: request timestamp/action/status/reason, retry decision and delay,
receiver PID/start/deadline/exit status, and app-server/child PID CPU. Without
that correlation, causal direction must remain unassigned. Continue one
in-flight export at a time, hard receiver deadlines, and bounded backoff; do
not reproduce the suspected loop as a test.

**2026-12-28/29 live check after the user's quota-first/loop-first question:**
At 2026-12-28 22:07 Indianapolis / 2026-12-29 04:07 Italy, a fresh
Google Slides API outline read of canonical Batch 6 succeeded, returned all
199 slides, and reported revision `Z8XSCjO6PJm8-A`. The read produced no 429
or quota-reason error. This verifies API reachability for that request only;
it does not reveal remaining quota or whether quota was exhausted during the
earlier CPU episode. The current workspace process snapshot contained only
the inspection command and no receiver/export worker; because it is a
workspace-scoped view, it cannot establish host-wide process state or explain
the user's earlier snapshot. No process was started or managed for this
check. The two causal orders remain equally unproven: a request loop could
consume quota, or a quota/error path could trigger a loop; separate incidents
also fit. The earlier 414% app-server sample and waiting receiver children
still do not tie a specific API retry loop to the CPU use. Preserve this
uncertainty unless timestamped request/retry logs and process attribution
become available.

**2026-12-29 feedback-loop hypothesis:** The user proposed a combined causal
chain: repeated requests may first have exhausted quota, after which repeated
429 handling could have kept the same worker busy; alternatively, an initial
429 may have triggered a defective retry loop that then generated further
requests. Both are plausible feedback-loop shapes and fit the recorded Docs
read-quota 429 plus the historical high-CPU app-server snapshot. The evidence
does not establish that the high-CPU process made Docs calls, that its child
receivers were API callers, or the order of the events. Receiver processes
waiting for framed stdin cannot create quota-consuming API traffic by
themselves. The recorded successful Slides reads and later Docs read show
recovery/reachability, not the earlier cause or remaining quota. Do not
reproduce either loop; on a future incident capture synchronized API attempt,
status, retry-delay, PID/parent, CPU, and receiver start/deadline/exit records.

**2026-12-28/29 subsequent live check:** At 2026-12-28 22:42 Indianapolis /
2026-12-29 04:42 Italy, a fresh metadata/outline read of canonical Batch 6
through the connected Slides API succeeded, returned 199 slide IDs, and
reported unchanged revision `u3VfNs8V_uJi8w` (modified time
2026-12-29T03:29:18.593Z). It returned no 429 or quota-reason error. A
workspace-scoped process snapshot showed only the inspection command and no
receiver/export worker; it cannot establish host-wide process state. This
checks current API reachability only, not remaining quota or historical
causation. Both user-proposed directions remain plausible: a request loop
could consume quota, or a quota/error response could activate a defective
retry path; unrelated CPU and quota incidents also fit. The current evidence
still lacks synchronized request/retry records and process-level attribution.
No process was started, stopped, or managed for this check.
**2026-12-28/29 causal-order follow-up — 23:14 EST / 05:14 CET:** Round 1638
records a real Docs API read-quota exhaustion (`ReadRequestsPerMinutePerProject`)
for one request window, while the Slides outline read in that check succeeded.
A new connected Slides outline read also succeeded for all 199 Batch 6 slides
at revision `tFryjTA41_O4ew`. This supports a Docs-read quota incident, not a
blanket Drive API outage, and does not measure current quota headroom. It still
cannot establish whether a Docs retry loop consumed quota or a 429 response
activated a defective loop; both sequences and unrelated high CPU remain
possible because there is no synchronized request/retry and process timeline.
Source inspection confirms the official receiver blocks on stdin without its
own deadline, but it does not call Google APIs. A caller-side deadline is
therefore required to prevent an interrupted transfer from leaving a receiver
waiting. No retry loop or receiver was run during this check, and no process
was started/stopped/managed. No Drive file was changed or deleted.

**2026-12-29 01:51 EST / 07:51 CET sampled recovery check:** One connected
Drive API fetch of the native STATUS Doc succeeded and returned its text; one
connected Slides API outline read succeeded for the canonical 199-slide
Batch 6 WIP at revision `2OKl0EwfNsrorA`. The STATUS metadata reports last
modified `2026-12-29T06:14:58.990Z` (01:14 EST / 07:14 CET), and its text
records that same last-update time. Neither current request returned a 429.
This is evidence these sampled read paths were reachable at 01:51, not a
quota-headroom measurement or proof of recovery for every Drive API method.
It also cannot associate the earlier Docs read-quota refusal with the
historical 414% app-server CPU sample. A prior request loop causing quota, a
429-triggered faulty loop, and unrelated incidents remain unranked because
there is no synchronized request/retry/process timeline. No retry,
receiver, process management, or file mutation occurred.
**Follow-up quota/loop evidence — 2026-12-29 02:12 EST / 08:12 CET:** One connected Google Slides outline call for the canonical Batch 6 WIP succeeded: 199 slides, revision `2OKl0EwfNsrorA`. This establishes that this Slides read path is reachable at this time; it does not expose quota headroom or rule out a recent/ongoing rate limit on another API method. The available quota error evidence is a Docs API `read_requests` 429 at 00:00 EST, followed by successful Docs and Slides calls at 00:18 EST and later successful sparse checks. Thus a Docs read-quota window refusal did occur and then cleared for sampled requests, while sampled Slides reads succeeded during the documented 00:00 incident. It was not a blanket Drive API outage.

The user's two proposed causal orders both remain plausible: (1) an excessive Docs/API request loop may have consumed the quota and then kept retrying, or (2) a first quota response may have triggered faulty retry/error handling that amplified requests. A third explanation is that quota exhaustion and high CPU were unrelated. The supplied process snapshot showed the Codex app-server at 414% CPU and several long-lived transfer receiver children, but is a single unsynchronized snapshot: it contains no API attempt timestamps, retry counts, request IDs, rate-limit response times, or attributable per-process CPU history. Receiver processes wait for API-produced bytes on stdin; they do not issue Drive requests themselves. The excerpt therefore cannot establish either causal direction or identify which operation used CPU. The historical nature of the sample also means the live successful call cannot test the former state.

To distinguish these explanations, a future occurrence needs one synchronized, bounded observation record: timestamped API operation and outcome (especially 429/5xx), retry attempt/count and backoff, request/operation ID where exposed, and process/PID/parent plus CPU deltas over the same interval. A single successful API call afterward only establishes reachability then. Until such evidence exists, treat the feedback loop as a credible hypothesis, not a finding. Keep API reads sparse, never retry a 429 automatically, and give response receivers explicit size limits and finite deadlines. Do not start a diagnostic loop or manually manage processes just to test the hypothesis. No slide or Drive file was changed or deleted for this check.

