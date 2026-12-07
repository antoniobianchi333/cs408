#!/usr/bin/env python3
"""Write source and merge maps for the Batch 14 WIP components."""

from __future__ import annotations

import csv
import json
from pathlib import Path


BUILD = Path("out/.build/wip-batch-14")
FINAL = Path("out/combined/final-batches")

DECKS = [
    {
        "key": "10-concurrency",
        "source_filename": "10-408st-concurrency.key",
        "topic": "Concurrency Testing II",
        "count": 29,
    },
    {
        "key": "37-record-and-replay",
        "source_filename": "37-408st-rr.key",
        "topic": "Record and Replay",
        "count": 39,
        "candidate_file": "37-408st-rr-notes-scaffold.pptx",
    },
    {
        "key": "38-deterministic-execution",
        "source_filename": "38-408st-deterministic-execution.key",
        "topic": "Deterministic Execution",
        "count": 48,
    },
]

FIELDS = [
    "reference_pdf_page",
    "source_pdf_page",
    "converted_pptx_slide",
    "source_keynote_slide_order",
    "source_slide_id",
    "slide_node_id",
    "alignment_basis",
    "review_status",
]


def write_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    components: list[dict[str, str]] = []
    assembly: list[dict[str, str]] = []
    total = 0

    for deck in DECKS:
        count = deck["count"]
        rows = [
            {
                "reference_pdf_page": "",
                "source_pdf_page": "",
                "converted_pptx_slide": str(position),
                "source_keynote_slide_order": str(position),
                "source_slide_id": "",
                "slide_node_id": "",
                "alignment_basis": "Original Keynote slide order; no exact PDF export is recorded for this source deck",
                "review_status": "Static WIP baseline; source/build expansion and slide-by-slide visual review pending",
            }
            for position in range(1, count + 1)
        ]
        source_map = FINAL / f"batch-14-{deck['key']}-source-map.csv"
        assembly_map = FINAL / f"batch-14-{deck['key']}-assembly-map.csv"
        write_csv(source_map, rows)
        write_csv(
            assembly_map,
            [{**row, "converted_pptx_slide": str(position)} for position, row in enumerate(rows, 1)],
        )

        candidate = BUILD / "local/source-pptx" / deck.get(
            "candidate_file", f"{Path(deck['source_filename']).stem}.pptx"
        )
        component = BUILD / "components" / f"{deck['key']}-source-component.pptx"
        component_map = BUILD / "components" / f"{deck['key']}-source-component-map.csv"
        item = {
            "source_filename": deck["source_filename"],
            "topic": deck["topic"],
            "candidate_pptx": str(candidate),
            "page_map": str(source_map),
            "include_divider": False,
        }
        (FINAL / f"batch-14-{deck['key']}-component.json").write_text(
            json.dumps(
                {
                    "batch": 14,
                    "status": "Source-only WIP component; merge into the official batch after component checks",
                    "decks": [item],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        components.append(
            {
                "key": deck["key"],
                "manifest": str(FINAL / f"batch-14-{deck['key']}-component.json"),
                "candidate": str(candidate),
                "output": str(component),
                "map_output": str(component_map),
            }
        )
        assembly.append(
            {
                "source_filename": deck["source_filename"],
                "topic": deck["topic"],
                "candidate_pptx": str(component),
                "page_map": str(assembly_map),
            }
        )
        total += count

    (FINAL / "batch-14-assembly.json").write_text(
        json.dumps(
            {"batch": 14, "status": "Merge the three source-only WIP components in boundary order", "decks": assembly},
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (BUILD / "components/build-components.json").write_text(json.dumps(components, indent=2) + "\n", encoding="utf-8")
    (BUILD / "components/build-summary.json").write_text(
        json.dumps({"batch": 14, "source_slides": total, "dividers": len(DECKS), "positions": total + len(DECKS)}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    print(f"Batch 14 map: {total} source slides + {len(DECKS)} dividers = {total + len(DECKS)} WIP positions")


if __name__ == "__main__":
    main()
