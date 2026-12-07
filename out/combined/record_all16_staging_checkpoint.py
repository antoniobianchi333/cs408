#!/usr/bin/env python3
"""Refresh the Markdown project checkpoints after staging all sixteen WIPs."""

from pathlib import Path


STAMP = "2026-12-06 20:45 EST"
CHECKPOINT = (
    f"**Latest staging checkpoint — {STAMP} (America/Indiana/Indianapolis):** "
    "All 16 batch decks are in the shared Drive root. Batches 1–2 are accepted; "
    "Batches 3–16 remain WIP. [Batch 15](https://docs.google.com/presentation/d/"
    "1GEy7wZRv2MbUB6UUTo7ZaQ5H64k7HegRGsTTY4OcftE/edit) has 130 slides at Slides API "
    "revision `qK5wPGIWwTQS8A`; its full contact-sheet screen logged 78 visible findings. "
    "[Batch 16](https://docs.google.com/presentation/d/"
    "1X-vGsIWGwMJJOCBFvmjSAuiJAw_Ez0MyJaeJll9X1cc/edit) has 83 slides at Slides API "
    "revision `rTo-xEBAkQpMNA`; its 80 dpi contact-sheet screen logged 27 visible findings. "
    "Both remain unaccepted WIP drafts. Resume Batch 3 acceptance review; after it passes, "
    "repair staged batches numerically from Batch 4 and review every slide before acceptance and renaming."
)

FILES = {
    Path("README.md"): "## Current project status — 2026-12-06 20:27 EST Indianapolis time\n\n",
    Path("out/PLAN.md"): "# CS 408 slide conversion plan\n",
    Path("out/MANUALLYCONVERT.md"): "# Manual Keynote PDF exports\n\n",
    Path("out/combined/BATCH_BOUNDARIES.md"): "# Final 16-batch boundaries\n\n",
    Path("out/combined/SLIDE_CONVERSION.md"): "## Current checkpoint — 2026-12-06 20:27 EST\n\n",
    Path("out/combined/GOOGLE_DRIVE_ACCESS.md"): "[Output index](../../README.md) · [Slide conversion runbook](SLIDE_CONVERSION.md)\n",
}


def main() -> None:
    for path, marker in FILES.items():
        content = path.read_text(encoding="utf-8")
        if CHECKPOINT not in content:
            if marker not in content:
                raise SystemExit(f"Expected checkpoint insertion marker missing in {path}")
            content = content.replace(marker, marker + "\n" + CHECKPOINT + "\n", 1)

        content = content.replace("2026-12-06 20:27", STAMP)
        content = content.replace("20:45 EST EST", "20:45 EST")
        content = content.replace(
            "Batches4–14 are staged in the shared Drive root as WIP.",
            "Batches4–16 are staged in the shared Drive root as WIP.",
        )
        content = content.replace("Batches3–14 remain WIP.", "Batches3–16 remain WIP.")
        content = content.replace("Batches4–14 are WIP.", "Batches4–16 are WIP.")
        content = content.replace(
            "Batches15–16 remain to stage, so 14 of 16 are represented.",
            "All 16 are now represented; Batches3–16 remain WIP.",
        )
        content = content.replace(
            "Batches15–16 remain to stage; then resume Batch3 acceptance review.",
            "All 16 are staged; resume Batch3 acceptance review.",
        )
        content = content.replace(
            "Batches15–16 remain to stage.", "All 16 are staged; Batches3–16 remain WIP."
        )
        content = content.replace(
            "Stage Batches15–16 next, then resume Batch3 acceptance review.",
            "Staging all 16 WIPs is complete; resume Batch3 acceptance review next.",
        )
        content = content.replace(
            "Stage Batches15–16 next; then resume Batch3 acceptance review.",
            "Staging all 16 WIPs is complete; resume Batch3 acceptance review next.",
        )
        content = content.replace(
            "Stage Batches 15–16 next, then resume Batch3 acceptance review.",
            "Staging all 16 WIPs is complete; resume Batch3 acceptance review next.",
        )
        content = content.replace(
            "Stage Batches15–16 next.",
            "All 16 WIPs are staged; resume Batch3 acceptance review next.",
        )
        content = content.replace(
            "Stage Batches 15–16 next.",
            "All 16 WIPs are staged; resume Batch3 acceptance review next.",
        )
        content = content.replace(
            "Batches15–16 remain to stage; then resume Batch 3 acceptance review.",
            "All 16 are staged; resume Batch 3 acceptance review.",
        )
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
