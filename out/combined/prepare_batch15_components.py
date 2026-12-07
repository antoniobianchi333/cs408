#!/usr/bin/env python3
"""Prepare source and merge maps for the Batch 15 WIP components."""

from __future__ import annotations

import csv
import json
from pathlib import Path


BUILD = Path("out/.build/wip-batch-15")
FINAL = Path("out/combined/final-batches")
SOURCES = Path("out/combined/sources.json")

DECKS = [
    {
        "key": "22-static-analysis",
        "source_name": "22-408st-static-analysis",
        "source_filename": "22-408st-static-analysis.key",
        "topic": "Static Analysis I and II",
        "expected_active": 102,
    },
    {
        "key": "31-static-testing-tools",
        "source_name": "31-408st-static-testing",
        "source_filename": "31-408st-static-testing.key",
        "topic": "Static Testing Tools",
        "expected_active": 26,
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


def write_map(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    inventory = {item["name"]: item for item in json.loads(SOURCES.read_text(encoding="utf-8"))}
    components: list[dict[str, str]] = []
    assembly: list[dict[str, str]] = []
    total = 0

    for deck in DECKS:
        record = inventory[deck["source_name"]]
        visible = record["visible_indices"]
        if len(visible) != deck["expected_active"]:
            raise ValueError(f"{deck['source_name']}: expected {deck['expected_active']} active slides, found {len(visible)}")
        source_rows = [
            {
                "reference_pdf_page": "",
                "source_pdf_page": "",
                "converted_pptx_slide": str(index + 1),
                "source_keynote_slide_order": str(index + 1),
                "source_slide_id": "",
                "slide_node_id": "",
                "alignment_basis": "Visible slide indices from the Fall source inventory, mapped to direct Keynote-to-PPTX positions; no paired PDF export is recorded",
                "review_status": "Static WIP baseline; builds, source comparison, and full slide-by-slide visual review pending",
            }
            for index in visible
        ]
        key = deck["key"]
        source_map = FINAL / f"batch-15-{key}-source-map.csv"
        assembly_map = FINAL / f"batch-15-{key}-assembly-map.csv"
        write_map(source_map, source_rows)
        write_map(
            assembly_map,
            [{**row, "converted_pptx_slide": str(position)} for position, row in enumerate(source_rows, 1)],
        )
        candidate = BUILD / "local/source-pptx" / f"{deck['source_name']}.pptx"
        component = BUILD / "components" / f"{key}-source-component.pptx"
        component_map = BUILD / "components" / f"{key}-source-component-map.csv"
        item = {
            "source_filename": deck["source_filename"],
            "topic": deck["topic"],
            "candidate_pptx": str(candidate),
            "page_map": str(source_map),
            "include_divider": False,
        }
        (FINAL / f"batch-15-{key}-component.json").write_text(
            json.dumps(
                {
                    "batch": 15,
                    "status": "Source-only WIP component; merge after component checks",
                    "decks": [item],
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        components.append(
            {
                "key": key,
                "manifest": str(FINAL / f"batch-15-{key}-component.json"),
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
        total += len(source_rows)

    (FINAL / "batch-15-assembly.json").write_text(
        json.dumps({"batch": 15, "status": "Merge the two source-only WIP components in boundary order", "decks": assembly}, indent=2)
        + "\n",
        encoding="utf-8",
    )
    (BUILD / "components/build-components.json").write_text(json.dumps(components, indent=2) + "\n", encoding="utf-8")
    print(f"Batch 15 map: {total} active source slides + {len(DECKS)} dividers = {total + len(DECKS)} WIP positions")
    print("Fall static-analysis source map excludes the 3 hidden Keynote positions recorded in the source inventory.")


if __name__ == "__main__":
    main()
