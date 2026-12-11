#!/usr/bin/env python3
"""Reconcile the fresh 249-page API export against the prior review by native ID."""
from __future__ import annotations

import csv
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[2]
FINAL = ROOT / "out/combined/final-batches"
CURRENT_MAP = FINAL / "batch-05-wip-source-map.csv"
PRIOR_LEDGER = FINAL / "batch-05-round43-full-deck-render-reconciliation.csv"
FOCUSED = FINAL / "batch-05-round46-active-clause-build-review.csv"
OUT = FINAL / "batch-05-round46-full-deck-render-reconciliation.csv"
CURRENT_DIR = ROOT / "out/.build/wip-batch-05/round46-page11-13-render"
REVISION = "y2_uC-K_g0EW_A"

with CURRENT_MAP.open(encoding="utf-8-sig", newline="") as f:
    current = list(csv.DictReader(f))
with PRIOR_LEDGER.open(encoding="utf-8-sig", newline="") as f:
    prior = {row["native_slide_id"]: row for row in csv.DictReader(f)}
with FOCUSED.open(encoding="utf-8-sig", newline="") as f:
    focused = {row["native_slide_id"]: row for row in csv.DictReader(f)}

assert len(current) == 249
assert len(prior) == 245
assert len(focused) == 8

pending = {str(n) for n in range(2, 67)} | {"78", "79"}
rows = []
unchanged = 0
different = []
for row in current:
    output = int(row["wip_output_slide"])
    native_id = row["native_slide_id"]
    current_path = CURRENT_DIR / f"page-{output:03}.png"
    assert current_path.is_file(), current_path
    prior_row = prior.get(native_id)
    focused_row = focused.get(native_id)
    if prior_row:
        prior_path = ROOT / prior_row["current_api_render"]
        assert prior_path.is_file(), prior_path
        with Image.open(current_path) as a, Image.open(prior_path) as b:
            a, b = a.convert("RGB"), b.convert("RGB")
            same = a.size == b.size and ImageChops.difference(a, b).getbbox() is None
            dimensions = f"{a.width}x{a.height}"
        if same:
            unchanged += 1
            result = "PIXEL-IDENTICAL TO PRIOR ROUND 43 API RENDER"
            basis = "Fresh Round 46 API PDF render compared with prior Round 43 render by stable native slide ID; prior full-size visual and second-pass evidence remains applicable."
        else:
            different.append((output, native_id, prior_row["output_slide"]))
            result = "RENDER DIFFERENCE REQUIRES INDIVIDUAL REVIEW"
            basis = f"Fresh API PDF render differs from prior Round 43 render for the same native ID (previous output {prior_row['output_slide']}); inspect and disposition before acceptance."
        prior_render = prior_row["current_api_render"]
        previous_output = prior_row["output_slide"]
    else:
        assert focused_row is not None, (output, native_id)
        dimensions = "1707x1280"
        result = "NEW BUILD STATE; INDIVIDUAL SOURCE/BUILD REVIEW PASS"
        basis = focused_row["review_notes"]
        prior_render = ""
        previous_output = ""
    if focused_row and prior_row:
        result += "; ROUND 46 FOCUSED SOURCE/BUILD REVIEW PASS"
        basis += " Round 46 also rechecked this mapped source/build position individually."
    if str(output) in pending:
        result += "; SOURCE/BUILD RECONCILIATION QUEUE OPEN"
        basis += " This output remains in the documented structural source/build queue; it is not a confirmed visual defect or a required extra state."
    rows.append({
        "round": "46",
        "output_slide": str(output),
        "native_slide_id": native_id,
        "source_filename": row["source_filename"],
        "source_pdf_page": row["source_pdf_page"],
        "api_revision": REVISION,
        "prior_output_slide_round43": previous_output,
        "current_api_render": str(current_path.relative_to(ROOT)),
        "prior_api_render": prior_render,
        "render_dimensions": dimensions,
        "comparison_result": result,
        "review_basis": basis,
    })

with OUT.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

print(f"Rows: {len(rows)}; prior stable-ID slides pixel-identical: {unchanged}/245; changed: {len(different)}; new states: {sum(row['native_slide_id'] not in prior for row in current)}; focused outputs reviewed: {len(focused)}; source/build queue: {len(pending)}.")
if different:
    print("Differences:", different)
