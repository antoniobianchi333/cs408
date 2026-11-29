#!/usr/bin/env python3
"""Crosswalk Keynote build objects to editable converted-PPTX text shapes.

This is a locator audit. It follows an animation's drawable reference through
the same slide IWA component, extracts referenced text records, and ranks
converted text shapes on that exact source-order slide. It does not decide
whether a build is instructional or generate expansions; visual confirmation
is required before using a proposed shape ID in a repair manifest.
"""

from __future__ import annotations

import argparse
import csv
import re
import zipfile
from collections import defaultdict, deque
from pathlib import Path

from lxml import etree

from audit_batch_source_alignment import similarity
from audit_keynote_build_sequences import (
    ASCII_RE,
    Snappy,
    parse_archives,
    protobuf_fields,
    visible_excerpt,
)
from build_batch_candidate import load_zip, presentation_slides


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"p": P, "a": A}
NON_OBJECT_TYPES = {5, 8, 153}  # SlideArchive, BuildArchive, BuildChunkArchive.


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def archive_records(component: list) -> dict[int, list[tuple[int, bytes]]]:
    return {archive.identifier: archive.messages for archive in component}


def object_text(records: dict[int, list[tuple[int, bytes]]], drawable_id: int) -> str:
    queue = deque([drawable_id])
    visited: set[int] = set()
    fragments: list[str] = []
    while queue:
        archive_id = queue.popleft()
        if archive_id in visited or archive_id not in records:
            continue
        visited.add(archive_id)
        for kind, payload in records[archive_id]:
            if kind == 2001:  # KN.TextStorageArchive.
                fragments.extend(
                    raw.decode("utf-8", "replace").strip()
                    for raw in ASCII_RE.findall(payload)
                    if raw.decode("utf-8", "replace").strip()
                )
            if kind in NON_OBJECT_TYPES:
                continue

            def follow(data: bytes) -> None:
                try:
                    fields = protobuf_fields(data)
                except ValueError:
                    return
                for field in fields:
                    if isinstance(field.value, int) and field.value in records:
                        queue.append(field.value)
                    elif isinstance(field.value, bytes):
                        follow(field.value)

            follow(payload)
    return " | ".join(dict.fromkeys(fragment for fragment in fragments if fragment))


def pptx_text_shapes(parts: dict[str, bytes], slide_part: str) -> list[dict[str, str]]:
    root = etree.fromstring(parts[slide_part])
    shapes: list[dict[str, str]] = []
    for shape in root.xpath(".//p:sp", namespaces=NS):
        nv = shape.find("p:nvSpPr/p:cNvPr", NS)
        if nv is None:
            continue
        text = " ".join(
            value.strip()
            for value in shape.xpath(".//a:t/text()", namespaces=NS)
            if value.strip()
        )
        if not text:
            continue
        group_id = ""
        parent = shape.getparent()
        while parent is not None and parent.tag != f"{{{P}}}spTree":
            if parent.tag == f"{{{P}}}grpSp":
                group_nv = parent.find("p:nvGrpSpPr/p:cNvPr", NS)
                if group_nv is not None:
                    group_id = group_nv.get("id", "")
            parent = parent.getparent()
        shapes.append({
            "pptx_shape_id": nv.get("id", ""),
            "pptx_object_kind": "text_shape",
            "pptx_group_shape_id": group_id,
            "pptx_shape_text": text,
        })
    for frame in root.xpath(".//p:graphicFrame", namespaces=NS):
        nv = frame.find("p:nvGraphicFramePr/p:cNvPr", NS)
        if nv is None:
            continue
        text = " ".join(
            value.strip()
            for value in frame.xpath(".//a:t/text()", namespaces=NS)
            if value.strip()
        )
        if text:
            shapes.append({
                "pptx_shape_id": nv.get("id", ""),
                "pptx_object_kind": "graphic_frame",
                "pptx_group_shape_id": "",
                "pptx_shape_text": text,
            })
    return shapes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--key", type=Path, required=True)
    parser.add_argument("--sequence-audit", type=Path, required=True)
    parser.add_argument("--page-map", type=Path, required=True)
    parser.add_argument("--pptx", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    sequence_rows = read_csv(args.sequence_audit)
    page_rows = read_csv(args.page_map)
    page_by_order = {int(row["source_keynote_slide_order"]): row for row in page_rows}
    pptx_parts = load_zip(args.pptx)
    _, _, candidate_slides = presentation_slides(pptx_parts)
    candidate_parts = {position: part for position, _, part in candidate_slides}

    by_slide: dict[int, list[dict[str, str]]] = defaultdict(list)
    for row in sequence_rows:
        if row.get("build_id") and row.get("drawable_id") and row.get("is_skipped") == "0":
            by_slide[int(row["source_slide_order"])].append(row)

    # Load the source IWA components lazily and cache their decoded archives.
    source_components: dict[str, dict[int, list[tuple[int, bytes]]]] = {}
    snappy = Snappy()
    output_rows: list[dict[str, str]] = []
    with zipfile.ZipFile(args.key) as package:
        for source_order, rows in sorted(by_slide.items()):
            mapping = page_by_order.get(source_order)
            if mapping is None:
                raise ValueError(f"source slide {source_order} is not in the page map")
            candidate_position = int(mapping["converted_pptx_slide"])
            source_ids = mapping.get("source_slide_id", "")
            component_name = next((row.get("slide_component", "") for row in rows if row.get("slide_component")), "")
            if not component_name:
                component_name = next(
                    (row["slide_component"] for row in sequence_rows
                     if int(row["source_slide_order"]) == source_order and row.get("slide_component")),
                    "",
                )
            if component_name not in source_components:
                source_components[component_name] = archive_records(
                    parse_archives(package.read(component_name), snappy)
                )
            records = source_components[component_name]
            shape_rows = pptx_text_shapes(pptx_parts, candidate_parts[candidate_position])
            rows.sort(key=lambda row: (
                int(row.get("slide_build_order") or 0),
                int(row.get("build_chunk_order") or 0),
            ))
            for row in rows:
                drawable_id = int(row["drawable_id"])
                source_text = object_text(records, drawable_id)
                ranked = []
                for shape in shape_rows:
                    score = similarity(source_text, shape["pptx_shape_text"])[0] if source_text else 0.0
                    ranked.append((score, shape))
                ranked.sort(key=lambda item: (-item[0], int(item[1]["pptx_shape_id"] or 0)))
                best = ranked[0] if ranked else (0.0, {})
                runner = ranked[1] if len(ranked) > 1 else (0.0, {})
                score, shape = best
                accepted_shape = shape if score >= 0.35 else {}
                output_rows.append({
                    "source_filename": args.key.name,
                    "source_keynote_slide_order": str(source_order),
                    "source_pdf_page": mapping.get("source_pdf_page", ""),
                    "converted_pptx_slide": str(candidate_position),
                    "slide_component": component_name,
                    "slide_build_order": row.get("slide_build_order", ""),
                    "build_id": row.get("build_id", ""),
                    "build_chunk_order": row.get("build_chunk_order", ""),
                    "build_chunk_archive_id": row.get("build_chunk_archive_id", ""),
                    "chunk_build_id": row.get("chunk_build_id", ""),
                    "drawable_id": str(drawable_id),
                    "delivery": row.get("delivery", ""),
                    "effect": row.get("effect", ""),
                    "keynote_drawable_text": source_text,
                    "pptx_shape_id": accepted_shape.get("pptx_shape_id", ""),
                    "pptx_object_kind": accepted_shape.get("pptx_object_kind", ""),
                    "pptx_group_shape_id": accepted_shape.get("pptx_group_shape_id", ""),
                    "pptx_shape_text": accepted_shape.get("pptx_shape_text", ""),
                    "best_text_f1": f"{score:.4f}",
                    "runner_up_shape_id": runner[1].get("pptx_shape_id", ""),
                    "runner_up_text_f1": f"{runner[0]:.4f}",
                    "review_status": (
                        "no text located; map visual object manually" if not source_text
                        else "text match below 0.35; map source object manually" if score < 0.35
                        else "text locator only; verify source object and converted shape visually"
                    ),
                })

    columns = [
        "source_filename", "source_keynote_slide_order", "source_pdf_page", "converted_pptx_slide",
        "slide_component", "slide_build_order", "build_id", "build_chunk_order",
        "build_chunk_archive_id", "chunk_build_id", "drawable_id", "delivery", "effect",
        "keynote_drawable_text", "pptx_shape_id", "pptx_group_shape_id", "pptx_shape_text",
        "pptx_object_kind", "best_text_f1", "runner_up_shape_id", "runner_up_text_f1", "review_status",
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=columns)
        writer.writeheader()
        writer.writerows(output_rows)
    print(f"Mapped {len(output_rows)} selected build chunks to text locators.")
    print(f"Crosswalk: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
