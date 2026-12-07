#!/usr/bin/env python3
"""Prepare source maps and two-stage manifests for the Batch 13 components."""

from __future__ import annotations

import csv
import json
from pathlib import Path


ROOT = Path(".")
BUILD = ROOT / "out/.build/wip-batch-13/local"
FINAL = ROOT / "out/combined/final-batches"
COMPONENT_BUILD = ROOT / "out/.build/wip-batch-13/components"

KEYNOTE_SOURCES = [
    {
        "key": "06-concurrency-i",
        "source_filename": "06-408st-concurrency.key",
        "topic": "Concurrency Testing I",
        "candidate_pptx": BUILD / "source-pptx/06-408st-concurrency-current-notes-scaffold.pptx",
        "notes_source_pptx": BUILD / "direct-pptx-test/06-408st-concurrency.pptx",
        "audit": BUILD / "source-audits/06-408st-concurrency.csv",
        "expected_active": 33,
    },
    {
        "key": "07-concurrency-ii",
        "source_filename": "07-408st-concurrency.key",
        "topic": "Concurrency Testing II",
        "candidate_pptx": BUILD / "source-pptx/07-408st-concurrency-current-notes-scaffold.pptx",
        "notes_source_pptx": BUILD / "direct-pptx-test/07-408st-concurrency.pptx",
        "audit": BUILD / "source-audits/07-408st-concurrency.csv",
        "expected_active": 40,
    },
    {
        "key": "lab1-introduction",
        "source_filename": "lab1_intro.pptx",
        "topic": "Concurrency Testing Lab Introduction",
        "candidate_pptx": BUILD / "source-pptx/lab1_intro-current-notes-scaffold.pptx",
        "slide_count": 28,
        "alignment_basis": "Complete 4:3-normalized source PPTX; 28 PDF-imported source pages in order",
        "review_status": "Static source page; update or label stale CS503 Spring 2021 screenshots before final acceptance",
    },
    {
        "key": "35-semantic-checker",
        "source_filename": "35-408st-semantic-checker.key",
        "topic": "Semantic/Latent Concurrency-Bug Detection",
        "candidate_pptx": BUILD / "source-pptx/35-408st-semantic-checker-current-notes-scaffold.pptx",
        "audit": BUILD / "source-audits/35-408st-semantic-checker.csv",
        "expected_active": 18,
    },
    {
        "key": "34-verification",
        "source_filename": "34-408st-verification.key",
        "topic": "Verified Distributed Systems",
        "candidate_pptx": BUILD / "source-pptx/34-408st-verification-current-notes-scaffold.pptx",
        "notes_source_pptx": BUILD / "direct-pptx-test/34-408st-verification.pptx",
        "audit": BUILD / "source-audits/34-408st-verification.csv",
        "expected_active": 31,
    },
]

MAP_FIELDS = [
    "reference_pdf_page", "source_pdf_page", "converted_pptx_slide",
    "source_keynote_slide_order", "source_slide_id", "slide_node_id",
    "alignment_basis", "review_status",
]


def keynote_rows(source: dict) -> list[dict[str, str]]:
    with source["audit"].open(newline="", encoding="utf-8") as stream:
        audit_rows = list(csv.DictReader(stream))
    seen: set[int] = set()
    active: list[dict[str, str]] = []
    for row in audit_rows:
        order = int(row["source_slide_order"])
        if order in seen:
            continue
        seen.add(order)
        if row["is_skipped"] == "0":
            active.append({
                "reference_pdf_page": str(order),
                "source_pdf_page": str(order),
                "converted_pptx_slide": str(order),
                "source_keynote_slide_order": str(order),
                "source_slide_id": row["source_slide_id"],
                "slide_node_id": row["slide_node_id"],
                "alignment_basis": "Current Keynote PDF export page and direct PPTX position match source slide order; skip state checked in sequence audit",
                "review_status": "Static source state; builds, imports, and full Google visual review pending",
            })
    if len(active) != source["expected_active"]:
        raise ValueError(
            f"{source['source_filename']}: expected {source['expected_active']} active slides, found {len(active)}"
        )
    return active


def lab_rows(source: dict) -> list[dict[str, str]]:
    return [
        {
            "reference_pdf_page": str(page),
            "source_pdf_page": str(page),
            "converted_pptx_slide": str(page),
            "source_keynote_slide_order": "",
            "source_slide_id": "",
            "slide_node_id": "",
            "alignment_basis": source["alignment_basis"],
            "review_status": source["review_status"],
        }
        for page in range(1, source["slide_count"] + 1)
    ]


def write_map(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=MAP_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    component_manifests = []
    assembly_decks = []
    source_counts = []

    for source in KEYNOTE_SOURCES:
        rows = keynote_rows(source) if "audit" in source else lab_rows(source)
        source_counts.append((source["key"], len(rows)))
        source_map = FINAL / f"batch-13-{source['key']}-source-map.csv"
        assembly_map = FINAL / f"batch-13-{source['key']}-assembly-map.csv"
        write_map(source_map, rows)

        assembled_rows = []
        for position, row in enumerate(rows, start=1):
            assembled_rows.append({**row, "converted_pptx_slide": str(position)})
        write_map(assembly_map, assembled_rows)

        component_path = COMPONENT_BUILD / f"{source['key']}-source-component.pptx"
        component_map = COMPONENT_BUILD / f"{source['key']}-source-component-map.csv"
        component_item = {
            "source_filename": source["source_filename"],
            "topic": source["topic"],
            "candidate_pptx": str(source["candidate_pptx"]),
            "page_map": str(source_map),
            "include_divider": False,
        }
        if source.get("notes_source_pptx"):
            component_item["notes_source_pptx"] = str(source["notes_source_pptx"])
        if source.get("audit"):
            component_item["build_sequence_audit"] = str(source["audit"])
        component_manifests.append((source["key"], component_item))

        assembly_item = {
            "source_filename": source["source_filename"],
            "topic": source["topic"],
            "candidate_pptx": str(component_path),
            "page_map": str(assembly_map),
        }
        if source.get("audit"):
            assembly_item["build_sequence_audit"] = str(source["audit"])
        assembly_decks.append(assembly_item)

    active_source_slides = sum(count for _, count in source_counts)
    if active_source_slides != 150:
        raise ValueError(f"Batch 13 source slide count changed: expected 150, found {active_source_slides}")

    for key, component_item in component_manifests:
        (FINAL / f"batch-13-{key}-component.json").write_text(
            json.dumps({"batch": 13, "status": "Source-only component; merge into official Batch 13 after all components are checked", "decks": [component_item]}, indent=2) + "\n",
            encoding="utf-8",
        )
    (FINAL / "batch-13-assembly.json").write_text(
        json.dumps({"batch": 13, "status": "Merge the five source components in the approved order", "decks": assembly_decks}, indent=2) + "\n",
        encoding="utf-8",
    )
    print("Source slides:", ", ".join(f"{key}={count}" for key, count in source_counts))
    print(f"Batch 13 baseline: {active_source_slides} source slides + {len(KEYNOTE_SOURCES)} dividers = {active_source_slides + len(KEYNOTE_SOURCES)} positions.")
    print(f"Wrote component and assembly maps under {FINAL}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
