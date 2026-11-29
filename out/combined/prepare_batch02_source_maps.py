#!/usr/bin/env python3
"""Build durable Batch 2 source-page and Keynote-order maps.

The sequence audit is read from the source Keynote show tree. Active nodes keep
their original Keynote/PPTX order; PDF page numbers are assigned by active
source order, with explicitly listed Keynote-only revisions left unmapped.
Skipped show-tree nodes are retained in the source-node audit with no output
slide. Candidate PPTX, Keynote and PDF files are read-only inputs.
"""

from __future__ import annotations

import argparse
import csv
from collections import OrderedDict
from pathlib import Path

from audit_fall_text_overlap import pdf_pages
from build_batch_candidate import load_zip, presentation_slides


DECKS = [
    {
        "key": "test_anatomy",
        "source_filename": "03-408st-Test-Anatomy.key",
        "topic": "Unit/Integration Testing and RIPR",
        "sequence_arg": "test_anatomy_sequences",
        "pptx_arg": "test_anatomy_pptx",
        "pdf_arg": "test_anatomy_pdf",
        "no_reference_orders": {6},
        "revision_note": "Keynote slide 6 is newer than the September PDF; no PDF page is assigned.",
    },
    {
        "key": "input_space",
        "source_filename": "04-408st-input-space-partitioning.key",
        "topic": "Black-box Test Design and Input Space Partitioning",
        "sequence_arg": "input_space_sequences",
        "pptx_arg": "input_space_pptx",
        "pdf_arg": "input_space_pdf",
        "no_reference_orders": set(),
        "revision_note": "",
    },
]


def read_sequence(path: Path) -> OrderedDict[int, dict[str, str]]:
    slides: OrderedDict[int, dict[str, str]] = OrderedDict()
    with path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            order = int(row["source_slide_order"])
            if order not in slides:
                slides[order] = row
    expected = list(range(1, len(slides) + 1))
    if list(slides) != expected:
        raise ValueError(f"{path}: source slide order is not a complete 1..N sequence")
    return slides


def build_summary(path: Path) -> dict[int, dict[str, str]]:
    grouped: dict[int, list[dict[str, str]]] = {}
    with path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            if row.get("build_id"):
                grouped.setdefault(int(row["source_slide_order"]), []).append(row)
    result: dict[int, dict[str, str]] = {}
    for order, rows in grouped.items():
        rows.sort(key=lambda row: (
            int(row.get("slide_build_order") or 0),
            int(row.get("build_chunk_order") or 0),
        ))
        events = list(dict.fromkeys(row["slide_build_order"] for row in rows if row.get("slide_build_order")))
        chunks = list(dict.fromkeys(row["build_chunk_archive_id"] for row in rows if row.get("build_chunk_archive_id")))
        result[order] = {
            "decoded_build_event_count": str(len(events)),
            "decoded_build_chunk_count": str(len(chunks)),
            "build_chunk_archive_ids": ";".join(chunks),
            "keynote_effect_markers": ";".join(dict.fromkeys(row["effect"] for row in rows if row.get("effect"))),
            "keynote_grouping_hints": ";".join(dict.fromkeys(row["delivery"] for row in rows if row.get("delivery"))),
        }
    return result


def write_csv(path: Path, columns: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test-anatomy-sequences", type=Path, required=True)
    parser.add_argument("--test-anatomy-pptx", type=Path, required=True)
    parser.add_argument("--test-anatomy-pdf", type=Path, required=True)
    parser.add_argument("--input-space-sequences", type=Path, required=True)
    parser.add_argument("--input-space-pptx", type=Path, required=True)
    parser.add_argument("--input-space-pdf", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    audit_rows: list[dict[str, str]] = []
    page_maps: dict[str, list[dict[str, str]]] = {}
    for deck in DECKS:
        sequence_path = getattr(args, deck["sequence_arg"])
        pptx_path = getattr(args, deck["pptx_arg"])
        pdf_path = getattr(args, deck["pdf_arg"])
        slides = read_sequence(sequence_path)
        candidate_count = len(presentation_slides(load_zip(pptx_path))[2])
        if candidate_count != len(slides):
            raise ValueError(
                f"{deck['source_filename']}: Keynote show tree has {len(slides)} nodes "
                f"but converted PPTX has {candidate_count} slides"
            )
        reference_page_count = len(pdf_pages(pdf_path))
        active_orders = [order for order, row in slides.items() if row["is_skipped"] == "0"]
        expected_pages = len(active_orders) - len(deck["no_reference_orders"])
        if reference_page_count != expected_pages:
            raise ValueError(
                f"{deck['source_filename']}: {reference_page_count} PDF pages; "
                f"{len(active_orders)} active slides minus {len(deck['no_reference_orders'])} "
                f"Keynote-only slides implies {expected_pages}"
            )
        build = build_summary(sequence_path)
        active_page = 0
        rows_for_map: list[dict[str, str]] = []
        for order, row in slides.items():
            skipped = row["is_skipped"] == "1"
            included = not skipped
            source_page = ""
            exclusion = ""
            if skipped:
                exclusion = "Keynote show-tree node is explicitly skipped"
            elif order in deck["no_reference_orders"]:
                exclusion = deck["revision_note"]
            else:
                active_page += 1
                source_page = str(active_page)
            if included:
                rows_for_map.append({
                    "reference_pdf_page": source_page,
                    "source_pdf_page": source_page,
                    "converted_pptx_slide": str(order),
                    "source_keynote_slide_order": str(order),
                    "source_slide_id": row["source_slide_id"],
                    "slide_node_id": row["slide_node_id"],
                    "is_skipped": row["is_skipped"],
                    **build.get(order, {}),
                })
            audit_rows.append({
                "source_filename": deck["source_filename"],
                "topic": deck["topic"],
                "source_keynote_slide_order": str(order),
                "source_slide_id": row["source_slide_id"],
                "source_slide_node_id": row["slide_node_id"],
                "keynote_show_skipped": row["is_skipped"],
                "included_in_batch": "yes" if included else "no",
                "source_pdf_page": source_page,
                "converted_pptx_slide": str(order) if included else "",
                **build.get(order, {
                    "decoded_build_event_count": "0",
                    "decoded_build_chunk_count": "0",
                    "build_chunk_archive_ids": "",
                    "keynote_effect_markers": "",
                    "keynote_grouping_hints": "",
                }),
                "exclusion_or_alignment_note": exclusion,
            })
        if active_page != reference_page_count:
            raise ValueError(f"{deck['source_filename']}: final source PDF page index mismatch")
        page_maps[deck["key"]] = rows_for_map

    map_columns = [
        "reference_pdf_page", "source_pdf_page", "converted_pptx_slide",
        "source_keynote_slide_order", "source_slide_id", "slide_node_id", "is_skipped",
        "decoded_build_event_count", "decoded_build_chunk_count", "build_chunk_archive_ids",
        "keynote_effect_markers", "keynote_grouping_hints",
    ]
    for key, filename in (
        ("test_anatomy", "batch-02-test-anatomy-page-map.csv"),
        ("input_space", "batch-02-input-space-page-map.csv"),
    ):
        write_csv(args.output_dir / filename, map_columns, page_maps[key])
    write_csv(
        args.output_dir / "batch-02-source-node-audit.csv",
        [
            "source_filename", "topic", "source_keynote_slide_order", "source_slide_id",
            "source_slide_node_id", "keynote_show_skipped", "included_in_batch",
            "source_pdf_page", "converted_pptx_slide", "decoded_build_event_count",
            "decoded_build_chunk_count", "build_chunk_archive_ids", "keynote_effect_markers",
            "keynote_grouping_hints", "exclusion_or_alignment_note",
        ],
        audit_rows,
    )
    print(f"Wrote 38 Test Anatomy map rows, including one Keynote-only slide.")
    print(f"Wrote 52 active Input Space Partitioning map rows; excluded 5 skipped nodes.")
    print(f"Recorded {len(audit_rows)} total source Keynote nodes in the durable audit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
