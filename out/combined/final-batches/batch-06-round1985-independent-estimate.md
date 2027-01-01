**Historical report:** For live status, see the [README checkpoint](../../../README.md#current-project-status).

# Batch 6 independent visual-fix estimate — Round 1985

**Checked:** 2027-01-01 03:46 EST / 2027-01-01 09:46 CET (America/Indiana/Indianapolis / Europe/Rome)
**Canonical WIP:** 237 slides, live Google Slides API revision `ma90ZV9TcmY2FA`
**Current API PDF:** 237 pages, 6,971,420 bytes, SHA256 `3c0752905f32c350132b01251a31c9f58f27713c6fa53860941ff56066f19d74`

## Estimate

Best effort: **about 15 of 237 slides (6.3%) still have a visible source-fidelity issue.** This is not 15 visibly broken or unreadable layouts: output **82** is the clear correction priority because its code remains gray Arial without syntax colors; outputs **83–96** are readable, fit their frames, retain syntax colors, and have no visible code/number collision in the current render, but still differ from the source font metrics. The estimate is an issue-specific review count, not a Batch 6 completion percentage; narration, source/build chronology, original-note preservation, order/package checks, and acceptance are separate gates.

## Evidence

- Re-read the native Slides API outline after the latest revision-guarded edits: the canonical deck is still 237 slides at `ma90ZV9TcmY2FA`.
- The fresh Google Slides API PDF was received through the documented API receiver and rendered at 120 dpi. Its SHA256 is recorded above. The full-deck contact screens from the independent 237-slide review were rechecked alongside full-size pages 82–96 from this current export. No additional confirmed visual defect emerged outside the known 82–96 group.
- Outputs 83–96 now use Courier New 24 pt on their Original code lines; native API readback confirms the face on all targeted lines, and the fresh Google PDF visibly renders those lines monospaced with syntax colors preserved. The verified row geometry is even and the code panels fit within their frames. Full-size inspection found no overlap or overflow in these 14 states. Their remaining difference is source-font fidelity: selected source uses Menlo/Source Code Pro and yields somewhat different glyph metrics than Courier New. Output 82 remains gray Arial with no syntax coloring and has not received the monospaced repair.
- Source comparison is against selected Fall Mutation Testing PDF pages 26–27 and editable source slides 31–32. Exact source images are retained at `out/.build/wip-batch-06/round1962-authoritative-source-check/page-26.png` and `page-27.png`; the current Google PDF and its 120 dpi renders are in `out/.build/wip-batch-06/round1985-canonical-courier-render/`.
- Calculation: 15 ÷ 237 × 100 = 6.329%, rounded to 6.3%.

## Scope and next work

This count covers confirmed visible source-fidelity fixes only. It does not certify the full batch’s remaining content, build chronology, original notes, professor narration, package/order, or acceptance gates. Batch 6 remains WIP. Continue by correcting output 82’s code runs and syntax styling, then compare outputs 83–96 against source font metrics; export through Slides API and inspect all 15 current pages before closing the estimate.

No files were deleted.
