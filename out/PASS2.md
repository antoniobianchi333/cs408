# Pass 2 review procedure

**No file deletion outside an approved cleanup — reaffirmed 2026-12-31:** Never delete, trash, unlink, or otherwise remove a local or Google Drive project file during ordinary work, troubleshooting, failed operations, or review. Keep temporary, failed, zero-byte, duplicate, obsolete, and superseded files, including files created by the assistant. Deletion is allowed only after the user explicitly requests a cleanup, receives the exact full-path manifest, and separately approves those exact paths. Then remove only the approved paths and retain the manifest. A cleanup request or list alone is not permission. Do not run `rm`, `unlink`, Drive trash/delete, or any equivalent removal outside that procedure.

**Current Batch 6 status — 2026-12-27 01:02 EST (America/Indiana/Indianapolis) / 2026-12-27 07:02 CET (Europe/Rome):** Canonical WIP has 263 slides at `y-7yLcaqriyUqQ`. Full API notes audit passes all 261 instructional slides after fixes to outputs 193–200, 222, and 223; original notes are preserved and all runs are 9 pt. Visual review reaches output 223. Order 31 source/event reconciliation and outputs 224–263 remain open, as do independent/package checks and acceptance. See the [Round 1338 log](combined/SLIDE_CONVERSION.md#round-1338--notes-format-repair-and-output-201-223-visual-review).

**Mandatory Google Drive access — reaffirmed 2026-12-27:** Only the connected Drive/Slides API tool may retrieve Drive bytes. Never request an API-returned URL separately with a browser, shell, script, `curl`, `wget`, Python/JavaScript network client, or other downloader. The documented receiver may materialize the API response only; it must not fetch the URL itself. If API transfer fails, document the blocker and continue API-verifiable work. See the [full rule](combined/GOOGLE_DRIVE_ACCESS.md#mandatory-google-drive-byte-access-rule).


**File deletion rule:** Outside a user-directed cleanup, delete no files. During cleanup, delete only the exact paths the user reviewed and explicitly approved. This applies to every local and Google Drive project file, including temporary, failed, duplicate, obsolete, and superseded files.

**Direct reminder — 2026-12-22:** The user has repeated this requirement countless times. Never delete any file unless they specifically instruct deletion during an explicit cleanup. First provide the exact full-path list and wait for explicit approval of those paths. A cleanup list alone is not permission. Delete only approved files and preserve every other local and Drive file.

Pass 2 is a second review of a batch that has already passed its conversion acceptance checks. It adds a spoken soundtrack to every instructional slide and independently checks the full deck’s appearance against the current, exact-revision rendering and the mapped source/build evidence. Administrative dividers and announcements keep their existing notes.

## Soundtrack standard

For each non-administrative slide, write a natural script the professor could say aloud, almost verbatim. The script should explain the visible slide state, usually with a concrete example, implication, or useful context beyond the slide. It should be long enough to teach from rather than repeat the bullet text. For progressive builds, explain the objects visible in that particular state. Avoid generic presenter directions and references to elements that have not appeared yet.

Put the script at the start of the speaker notes as `Soundtrack: <spoken text>`, followed by a blank line and an own-line `=====` separator. Preserve all original speaker-note text exactly after the separator. Set every notes run to 9 pt and verify text, suffix, slide order, and font-size metadata through the native Slides API. Never inspect notes visually.

## Review and acceptance

1. Confirm the accepted Drive deck, its current revision, slide map, source PDFs, and prior visual evidence through the connected Drive and Slides APIs and local project records. Keep the same native file ID.
2. Export the live deck through the connected API and render every page inside the project workspace. Check every slide for text clipping, overflow, unusual splits, overlap, misplaced objects, abnormal sizes, and incorrect order. Compare against exact mapped source pages and build states. A prior review or contact sheet alone is not proof of the current rendering.
3. Read the live slide notes from the API, draft and add scripts in controlled revision-guarded batches, and verify exact original note preservation and 9 pt font metadata.
4. Repair concrete graphical defects in the editable Slides objects. Re-export after repair and inspect the complete deck again. Confirm changed pages at full size and verify unchanged page render hashes against the prior reviewed export.
5. Maintain a row for every slide in a review ledger and a complete instructional-slide soundtrack ledger. Record source mapping, native slide and notes object IDs, note font size, current render hash, visual disposition, and any repair.
6. Rename the same Drive file with the suffix `- Pass 2` only after every slide, note, visual comparison, and revision has been checked. Confirm the final title and location through Drive metadata.
7. Update README, PLAN, MANUALLYCONVERT, Drive access instructions, the conversion runbook, the batch acceptance record, and the live STATUS document. Then return to the WIP conversion queue. Do not begin another Pass 2 unless the user requests it.

Keep all generated files inside the project workspace, normally under ignored `out/.build/`. Keep durable maps, ledgers, and documentation tracked under `out/combined/` or the established documentation paths. Never delete, trash, overwrite, or otherwise remove project files during Pass 2 or any ordinary work. Preserve failed, zero-byte, temporary, duplicate, obsolete, and superseded artifacts. File deletion is allowed only in a separate cleanup explicitly requested by the user, after sharing an exact-path manifest and receiving separate approval for that exact list; remove only listed files and keep the manifest. Without both request and exact-list approval, delete nothing. Slide-element removal through the Slides API is a presentation content edit, not project-file deletion.

**User reaffirmation — 2026-12-22:** Do not delete any file unless the user explicitly requests a cleanup, is shown the exact-path list, and then explicitly approves deletion of the listed files. A list by itself does not authorize deletion. This requirement applies to every local and Drive project file, including files created during Pass 2.
