#!/usr/bin/env python3
"""Crosswalk Keynote build objects to editable converted-PPTX objects.

This is a locator audit. It follows an animation's drawable reference through
the same slide IWA component, extracts referenced text records and geometry,
and ranks converted objects on that exact source-order slide. It does not decide
whether a build is instructional or generate expansions; visual confirmation
is required before using a proposed shape ID in a repair manifest.
"""

from __future__ import annotations

import argparse
import csv
import re
import struct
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


def text_match_score(source: str, candidate: str) -> float:
    if not source or not candidate:
        return 0.0
    score = similarity(source, candidate)[0]
    normalize = lambda value: re.sub(r"\s+", " ", value).strip().casefold().rstrip("* ")
    source_normal = normalize(source)
    candidate_normal = normalize(candidate)
    if len(source_normal) >= 2 and source_normal in candidate_normal:
        score = max(score, 1.0)
    if len(candidate_normal) >= 12 and candidate_normal in source_normal:
        score = max(score, 0.8)
    source_compact = re.sub(r"[^a-z0-9]+", "", source_normal)
    candidate_compact = re.sub(r"[^a-z0-9]+", "", candidate_normal)
    if len(source_compact) >= 2 and source_compact in candidate_compact:
        score = max(score, 1.0)
    if len(candidate_compact) >= 12 and candidate_compact in source_compact:
        score = max(score, 0.8)
    return score


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def archive_records(component: list) -> dict[int, list[tuple[int, bytes]]]:
    return {archive.identifier: archive.messages for archive in component}


def drawable_bbox(records: dict[int, list[tuple[int, bytes]]], drawable_id: int) -> tuple[float, float, float, float] | None:
    """Read the first four fixed32 geometry values from a drawable record."""
    messages = records.get(drawable_id, [])
    for _, payload in messages:
        values: list[float] = []

        def collect(data: bytes) -> None:
            try:
                fields = protobuf_fields(data)
            except ValueError:
                return
            for field in fields:
                if field.wire == 5 and isinstance(field.value, bytes):
                    values.append(struct.unpack("<f", field.value)[0])
                elif isinstance(field.value, bytes):
                    collect(field.value)

        collect(payload)
        if len(values) >= 4 and all(abs(value) < 2000 for value in values[:4]):
            return tuple(values[:4])  # Keynote points: x, y, width, height.
    return None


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


def pptx_objects(parts: dict[str, bytes], slide_part: str) -> list[dict[str, str]]:
    root = etree.fromstring(parts[slide_part])
    tree = root.find("p:cSld/p:spTree", NS)
    if tree is None:
        return []
    rows: list[dict[str, str]] = []
    object_names = {
        f"{{{P}}}sp": ("text_shape", "p:nvSpPr/p:cNvPr", "p:spPr/a:xfrm"),
        f"{{{P}}}pic": ("picture", "p:nvPicPr/p:cNvPr", "p:spPr/a:xfrm"),
        f"{{{P}}}cxnSp": ("connector", "p:nvCxnSpPr/p:cNvPr", "p:spPr/a:xfrm"),
        f"{{{P}}}grpSp": ("group", "p:nvGrpSpPr/p:cNvPr", "p:grpSpPr/a:xfrm"),
        f"{{{P}}}graphicFrame": ("graphic_frame", "p:nvGraphicFramePr/p:cNvPr", "p:xfrm"),
    }
    for node in tree.iter():
        spec = object_names.get(node.tag)
        if not spec:
            continue
        kind, nv_path, xfrm_path = spec
        nv = node.find(nv_path, NS)
        if nv is None:
            continue
        transform = node.find(xfrm_path, NS)
        if transform is None and kind == "graphic_frame":
            transform = node.find("p:xfrm", NS)
        off = transform.find("a:off", NS) if transform is not None else None
        ext = transform.find("a:ext", NS) if transform is not None else None
        bbox = None
        if off is not None and ext is not None:
            bbox = tuple(round(int(value) / 12700, 4) for value in (
                off.get("x"), off.get("y"), ext.get("cx"), ext.get("cy")
            ))
        text = " ".join(value.strip() for value in node.xpath(".//a:t/text()", namespaces=NS) if value.strip())
        rows.append({
            "pptx_shape_id": nv.get("id", ""),
            "pptx_object_kind": kind,
            "pptx_shape_name": nv.get("name", ""),
            "pptx_bbox": ";".join(f"{value:.4f}" for value in bbox) if bbox else "",
            "pptx_shape_text": text,
        })
    return rows


def geometry_match(bbox: tuple[float, float, float, float] | None,
                   objects: list[dict[str, str]]) -> tuple[dict[str, str], float]:
    if bbox is None:
        return {}, 0.0
    ranked = []
    x, y, width, height = bbox
    for obj in objects:
        if not obj.get("pptx_bbox"):
            continue
        cx, cy, cw, ch = (float(value) for value in obj["pptx_bbox"].split(";"))
        if width <= 0.5 and height <= 0.5:
            # Keynote may store a text or table-cell target as an insertion
            # anchor. Match that point to the smallest PPTX object containing it.
            inside = cx <= x <= cx + cw and cy <= y <= cy + ch
            distance = 0.0 if inside else max(
                max(cx - x, 0.0, x - (cx + cw)),
                max(cy - y, 0.0, y - (cy + ch)),
            )
            area = max(cw, 0.0) * max(ch, 0.0)
            ranked.append((distance, area, obj))
        elif (width > 0.5 and height <= 0.5) or (width <= 0.5 and height > 0.5):
            # LineDrawForLine records can keep horizontal dimensions even
            # when the authored line is vertical. Compare the source bounds
            # in both orientations around its center against the destination.
            source_center_x = x + width / 2
            source_center_y = y + height / 2
            candidates = [bbox, (
                source_center_x - height / 2,
                source_center_y - width / 2,
                height,
                width,
            )]
            distance = min(
                max(abs(left - right) for left, right in zip(candidate, (cx, cy, cw, ch)))
                for candidate in candidates
            )
            ranked.append((distance, cw * ch, obj))
        else:
            candidate = (cx, cy, cw, ch)
            distance = max(abs(left - right) for left, right in zip(bbox, candidate))
            ranked.append((distance, cw * ch, obj))
    if not ranked:
        return {}, 0.0
    ranked.sort(key=lambda item: (item[0], item[1], int(item[2]["pptx_shape_id"] or 0)))
    distance, _, obj = ranked[0]
    return (obj, distance) if distance <= 5.0 else ({}, distance)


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
            object_rows = pptx_objects(pptx_parts, candidate_parts[candidate_position])
            # The slide's build-chunk reference list is playback order.
            # Build-record indexes can differ from that order, especially on
            # slides whose object builds were authored in a separate order.
            rows.sort(key=lambda row: int(row.get("build_chunk_order") or 0))
            for row in rows:
                drawable_id = int(row["drawable_id"])
                source_text = object_text(records, drawable_id)
                source_bbox = drawable_bbox(records, drawable_id)
                geometry_object, geometry_distance = geometry_match(source_bbox, object_rows)
                geometry_is_exact = bool(
                    geometry_object and source_bbox and geometry_distance <= 0.5
                )
                ranked = []
                for candidate in object_rows:
                    score = text_match_score(source_text, candidate["pptx_shape_text"])
                    ranked.append((score, candidate))
                ranked.sort(key=lambda item: (-item[0], int(item[1]["pptx_shape_id"] or 0)))
                best = ranked[0] if ranked else (0.0, {})
                runner = ranked[1] if len(ranked) > 1 else (0.0, {})
                score, shape = best
                is_line_draw = "LineDrawForLine" in row.get("effect", "")
                # DrawnShapeArchive records can carry text from referenced
                # neighboring objects. That text is not evidence that the
                # build event targets the matching text box.
                accepted_shape = shape if score >= 0.35 and not is_line_draw else {}
                text_object_id = accepted_shape.get("pptx_shape_id", "")
                geometry_object_id = geometry_object.get("pptx_shape_id", "")
                table_object = {}
                if not text_object_id and not geometry_is_exact and row.get("delivery") in {"By Column", "By Row"}:
                    tables = [obj for obj in object_rows if obj.get("pptx_object_kind") == "graphic_frame"]
                    if len(tables) == 1:
                        table_object = tables[0]
                resolved_object_id = text_object_id or (
                    geometry_object_id if geometry_is_exact else table_object.get("pptx_shape_id", "")
                )
                resolved_object_kind = accepted_shape.get("pptx_object_kind", "") or (
                    geometry_object.get("pptx_object_kind", "") if geometry_is_exact
                    else table_object.get("pptx_object_kind", "")
                )
                resolved_object_text = accepted_shape.get("pptx_shape_text", "") or (
                    geometry_object.get("pptx_shape_text", "") if geometry_is_exact
                    else table_object.get("pptx_shape_text", "")
                )
                output_rows.append({
                    "source_filename": args.key.name,
                    "source_keynote_slide_order": str(source_order),
                    "source_pdf_page": mapping.get("source_pdf_page", ""),
                    "converted_pptx_slide": str(candidate_position),
                    "slide_component": component_name,
                    "slide_build_order": row.get("slide_build_order", ""),
                    "build_id": row.get("build_id", ""),
                    "build_chunk_order": row.get("build_chunk_order", ""),
                    "build_chunk_index": row.get("build_chunk_index", ""),
                    "build_chunk_archive_id": row.get("build_chunk_archive_id", ""),
                    "chunk_build_id": row.get("chunk_build_id", ""),
                    "chunk_automatic": row.get("chunk_automatic", ""),
                    "chunk_delay_seconds": row.get("chunk_delay_seconds", ""),
                    "chunk_duration_seconds": row.get("chunk_duration_seconds", ""),
                    "drawable_id": str(drawable_id),
                    "delivery": row.get("delivery", ""),
                    "effect": row.get("effect", ""),
                    "keynote_drawable_text": source_text,
                    "keynote_drawable_bbox": (
                        ";".join(f"{value:.4f}" for value in source_bbox)
                        if source_bbox else ""
                    ),
                    "pptx_shape_id": accepted_shape.get("pptx_shape_id", ""),
                    "pptx_object_kind": accepted_shape.get("pptx_object_kind", ""),
                    "pptx_group_shape_id": accepted_shape.get("pptx_group_shape_id", ""),
                    "pptx_shape_text": accepted_shape.get("pptx_shape_text", ""),
                    "pptx_shape_bbox": accepted_shape.get("pptx_bbox", ""),
                    "pptx_geometry_object_id": geometry_object.get("pptx_shape_id", ""),
                    "pptx_geometry_object_kind": geometry_object.get("pptx_object_kind", ""),
                    "pptx_geometry_object_text": geometry_object.get("pptx_shape_text", ""),
                    "pptx_geometry_bbox": geometry_object.get("pptx_bbox", ""),
                    "geometry_bbox_max_delta_pt": f"{geometry_distance:.4f}" if source_bbox else "",
                    "resolved_pptx_object_id": resolved_object_id,
                    "resolved_pptx_object_kind": resolved_object_kind,
                    "resolved_pptx_object_text": resolved_object_text,
                    "object_mapping_method": (
                        "Keynote text match" if text_object_id
                        else "exact geometry <= 0.5 pt" if geometry_is_exact
                        else "unique table frame for row/column build" if table_object
                        else "unresolved"
                    ),
                    "best_text_f1": f"{score:.4f}",
                    "runner_up_shape_id": runner[1].get("pptx_shape_id", ""),
                    "runner_up_text_f1": f"{runner[0]:.4f}",
                    "review_status": (
                        "exact geometry locator; visually verify editable object" if geometry_is_exact and not text_object_id
                        else "line-draw path identity unresolved; text references are not target evidence" if is_line_draw and not geometry_is_exact
                        else "no text located; map visual object manually" if not source_text
                        else "text match below 0.35; map source object manually" if score < 0.35
                        else "text locator only; verify source object and converted shape visually"
                    ),
                })

    columns = [
        "source_filename", "source_keynote_slide_order", "source_pdf_page", "converted_pptx_slide",
        "slide_component", "slide_build_order", "build_id", "build_chunk_order",
        "build_chunk_index", "build_chunk_archive_id", "chunk_build_id", "chunk_automatic",
        "chunk_delay_seconds", "chunk_duration_seconds", "drawable_id", "delivery", "effect",
        "keynote_drawable_text", "keynote_drawable_bbox", "pptx_shape_id", "pptx_group_shape_id",
        "pptx_shape_text", "pptx_shape_bbox", "pptx_object_kind", "pptx_geometry_object_id",
        "pptx_geometry_object_kind", "pptx_geometry_object_text", "pptx_geometry_bbox",
        "geometry_bbox_max_delta_pt", "resolved_pptx_object_id", "resolved_pptx_object_kind",
        "resolved_pptx_object_text", "object_mapping_method", "best_text_f1",
        "runner_up_shape_id", "runner_up_text_f1", "review_status",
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
