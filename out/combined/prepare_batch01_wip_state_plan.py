#!/usr/bin/env python3
"""Prepare native Google Slides requests for Batch 1's mapped build states.

This script is a dry-run planner. It reads a compact `get_presentation`
readback, the reconciled WIP/candidate maps, the build manifest, and the local
expanded PPTX. It emits API requests and extracts only the candidate picture
assets needed by those requests under ignored `.build/`. It never calls Drive
or edits a presentation.

The resulting plan must be reviewed before its requests are sent with the
connected Slides tool and a fresh `requiredRevisionId`.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import posixpath
import re
from pathlib import Path
from zipfile import ZipFile

from lxml import etree


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def object_number(object_id: str) -> str:
    match = re.search(r"(?:^|_i)(\d+)$", str(object_id))
    return match.group(1) if match else str(object_id)


def flatten_elements(elements: list[dict], root: dict | None = None, depth: int = 0):
    for element in elements or []:
        top = element if root is None else root
        yield element, top, depth
        yield from flatten_elements(element.get("children", []), top, depth + 1)


def state_score(value: str) -> tuple[float, int]:
    match = re.fullmatch(r"(\d+)/(\d+)", value or "")
    if not match:
        return (-1.0, -1)
    current, total = map(int, match.groups())
    return (current / total if total else -1.0, current)


def resolve_slide_part(archive: ZipFile, output_slide: int) -> str:
    presentation = etree.fromstring(archive.read("ppt/presentation.xml"))
    rels = etree.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    nodes = presentation.findall("p:sldIdLst/p:sldId", NS)
    if output_slide < 1 or output_slide > len(nodes):
        raise ValueError(f"candidate output slide {output_slide} is outside the PPTX")
    target = targets[nodes[output_slide - 1].get(f"{{{R}}}id")]
    return target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("ppt", target))


def picture_asset(archive: ZipFile, slide_part: str, object_id: str) -> tuple[bytes, str, etree._Element]:
    root = etree.fromstring(archive.read(slide_part))
    matches = root.xpath(
        ".//p:pic[p:nvPicPr/p:cNvPr[@id=$sid]]", namespaces=NS, sid=str(object_id)
    )
    if len(matches) != 1:
        raise ValueError(f"candidate slide {slide_part} has {len(matches)} pictures with ID {object_id}")
    picture = matches[0]
    rels_part = posixpath.join(posixpath.dirname(slide_part), "_rels", posixpath.basename(slide_part) + ".rels")
    rels = etree.fromstring(archive.read(rels_part))
    blip = picture.find("p:blipFill/a:blip", NS)
    if blip is None:
        raise ValueError(f"candidate picture {object_id} has no image relationship")
    rid = blip.get(f"{{{R}}}embed")
    relation = next((r for r in rels.findall("rel:Relationship", NS) if r.get("Id") == rid), None)
    if relation is None:
        raise ValueError(f"candidate picture {object_id} has no relationship {rid}")
    target = relation.get("Target")
    media = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(slide_part), target))
    return archive.read(media), Path(media).suffix or ".png", picture


def native_text_range(element: dict, keep_count: int) -> dict | None:
    """Build a Slides TextRange that removes text after the retained paragraphs."""
    text_elements = element.get("textElements", [])
    markers = [item for item in text_elements if item.get("paragraphMarker")]
    if not markers:
        raise ValueError(f"text object {element.get('objectId')} has no paragraph markers")
    paragraphs = []
    for index, marker in enumerate(markers):
        start = marker.get("startIndex")
        if start is None:
            start = markers[index - 1].get("endIndex", 0) if index else 0
        end = marker.get("endIndex")
        if end is None:
            end = markers[index + 1].get("startIndex") if index + 1 < len(markers) else None
        if end is None:
            raise ValueError(f"text object {element.get('objectId')} lacks paragraph end indexes")
        parts = []
        for item in text_elements:
            if "content" not in item:
                continue
            item_start = item.get("startIndex", 0)
            item_end = item.get("endIndex", item_start + len(item["content"]))
            if item_start >= start and item_end <= end:
                parts.append(item["content"])
        paragraphs.append({"start": int(start), "end": int(end), "text": "".join(parts)})
    nonempty = [paragraph for paragraph in paragraphs if paragraph["text"].strip()]
    if keep_count < 0 or keep_count > len(nonempty):
        raise ValueError(
            f"text object {element.get('objectId')} has {len(nonempty)} content paragraphs, "
            f"cannot retain {keep_count}"
        )
    if keep_count == len(nonempty):
        return None
    if keep_count == 0:
        return {"type": "ALL"}
    cut = nonempty[keep_count]["start"]
    end_index = max(int(item.get("endIndex", 0)) for item in text_elements)
    end = end_index - 1  # Preserve Slides' required final paragraph newline.
    if cut >= end:
        return None
    return {"type": "FIXED_RANGE", "startIndex": cut, "endIndex": end}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-readback", type=Path, required=True)
    parser.add_argument("--candidate-map", type=Path, required=True)
    parser.add_argument("--gap-map", type=Path, required=True)
    parser.add_argument("--correspondence", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--candidate-pptx", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--plan", type=Path, required=True)
    args = parser.parse_args()

    native = json.loads(args.native_readback.read_text(encoding="utf-8"))
    candidate_rows = read_csv(args.candidate_map)
    gaps = read_csv(args.gap_map)
    correspondence = read_csv(args.correspondence)
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    if len(native.get("slides", [])) != 142:
        raise ValueError("expected the fresh 142-slide Batch 1 native readback")
    if native.get("revisionId") != "81I4pqOtZCYd2A":
        raise ValueError(f"unexpected WIP revision in readback: {native.get('revisionId')}")
    if len(candidate_rows) != 272 or len(gaps) != 130:
        raise ValueError(f"expected 272 candidate rows and 130 gaps, got {len(candidate_rows)} and {len(gaps)}")
    if [int(row["output_slide"]) for row in candidate_rows] != list(range(1, 273)):
        raise ValueError("candidate map is not in 1..272 output order")

    native_by_id = {slide["objectId"]: slide for slide in native["slides"]}
    if len(native_by_id) != 142:
        raise ValueError("native slide IDs are not unique")
    correspondence_by_source: dict[tuple[str, str], list[dict[str, str]]] = {}
    for row in correspondence:
        correspondence_by_source.setdefault((row["source_filename"], row["source_pdf_page"]), []).append(row)
    expansion_by_source = {
        (entry["source_filename"], str(entry["reference_pdf_page"])): entry
        for entry in manifest.get("expansions", [])
    }
    output_by_source = {int(row["output_slide"]): row for row in candidate_rows}

    args.output_dir.mkdir(parents=True, exist_ok=True)
    asset_dir = args.output_dir / "assets"
    asset_dir.mkdir(parents=True, exist_ok=True)
    requests: list[dict] = []
    image_uris: list[str] = []
    state_records: list[dict] = []
    move_groups: dict[tuple[int, int], list[tuple[int, str]]] = {}
    element_count = 0

    with ZipFile(args.candidate_pptx) as candidate:
        # Duplicate each anchor's rows in descending output order. Slides are
        # inserted immediately after the source slide, so this leaves the
        # clones in final ascending order for the subsequent position request.
        for gap in sorted(gaps, key=lambda row: int(row["candidate_output_slide"]), reverse=True):
            output = int(gap["candidate_output_slide"])
            source_key = (gap["source_filename"], gap["source_pdf_page"])
            source_rows = correspondence_by_source.get(source_key, [])
            if not source_rows:
                raise ValueError(f"no native source slide for candidate output {output}: {source_key}")
            source_row = max(source_rows, key=lambda row: (state_score(row.get("source_build_state", "")), int(row["wip_slide_number"])))
            source_slide_id = source_row["wip_slide_object_id"]
            native_slide = native_by_id.get(source_slide_id)
            if native_slide is None:
                raise ValueError(f"source slide {source_slide_id} is absent from the native readback")

            expansion = expansion_by_source.get(source_key)
            if expansion is None:
                raise ValueError(f"no build expansion for {source_key}")
            state = next((item for item in expansion["states"] if item["label"] == gap["source_build_state"]), None)
            if state is None:
                raise ValueError(f"manifest state {gap['source_build_state']} missing for output {output}")
            operations = state.get("operations", {})

            flattened = list(flatten_elements(native_slide.get("pageElements", [])))
            by_source_number: dict[str, list[tuple[dict, dict, int]]] = {}
            for element, root, depth in flattened:
                by_source_number.setdefault(object_number(element.get("objectId", "")), []).append((element, root, depth))
            for key, matches in by_source_number.items():
                if len(matches) != 1:
                    raise ValueError(f"slide {source_slide_id} has ambiguous source object ID {key}")

            clone_slide_id = f"b1o{output:03d}_slide"
            object_id_map: dict[str, str] = {source_slide_id: clone_slide_id}
            for element, _, _ in flattened:
                old_id = element.get("objectId")
                if not old_id:
                    raise ValueError(f"slide {source_slide_id} contains an object without an ID")
                digest = hashlib.sha1(f"{output}:{old_id}".encode("utf-8")).hexdigest()[:10]
                object_id_map[old_id] = f"b1o{output:03d}_e_{digest}"
            if len(set(object_id_map.values())) != len(object_id_map):
                raise ValueError(f"duplicate generated IDs for candidate output {output}")
            requests.append({"duplicateObject": {"objectId": source_slide_id, "objectIds": object_id_map}})

            def native_target(target_id: str) -> tuple[dict, dict, int] | None:
                matches = by_source_number.get(str(target_id), [])
                if not matches:
                    return None
                return matches[0]

            hidden_roots: set[str] = set()
            removed_zero_text_ids: set[str] = set()
            state_image_paths: list[str] = []
            # Match the local expander's shape_node behavior: a hidden shape
            # inside a group removes that whole top-level group.
            for target_id in operations.get("hidden_shape_ids", []):
                match = native_target(str(target_id))
                if match is None:
                    if source_key == ("01-408st-introduction.key", "26") and gap["source_build_state"] in {"1/9", "2/9", "3/9", "4/9", "5/9", "6/9", "7/9"} and str(target_id) == "350":
                        continue
                    raise ValueError(f"hidden shape {target_id} missing from source slide {source_slide_id}")
                _, root, _ = match
                hidden_roots.add(root["objectId"])

            for target_id, keep_count in operations.get("visible_paragraphs", {}).items():
                match = native_target(str(target_id))
                if match is None:
                    raise ValueError(f"paragraph shape {target_id} missing from source slide {source_slide_id}")
                element, root, depth = match
                if root["objectId"] in hidden_roots:
                    continue
                if int(keep_count) == 0:
                    # Google retains an empty bullet marker after deleteText
                    # ALL, and deleteParagraphBullets then fails because the
                    # shape has no text. The only keep-zero target is a
                    # top-level text-only object, so remove that object.
                    if depth:
                        raise ValueError(f"keep-zero text object {target_id} is grouped; review before deleting")
                    object_id = object_id_map[element["objectId"]]
                    requests.append({"deleteObject": {"objectId": object_id}})
                    removed_zero_text_ids.add(element["objectId"])
                    continue
                text_range = native_text_range(element, int(keep_count))
                if text_range is None:
                    continue
                requests.append({"deleteText": {"objectId": object_id_map[element["objectId"]], "textRange": text_range}})

            for table_id, keep_count in operations.get("visible_table_rows", {}).items():
                match = native_target(str(table_id))
                if match is None:
                    raise ValueError(f"table {table_id} missing from source slide {source_slide_id}")
                element, root, _ = match
                if root["objectId"] in hidden_roots or element["objectId"] in removed_zero_text_ids:
                    continue
                if not element.get("table"):
                    raise ValueError(f"visible_table_rows target {table_id} is not a native table")
                row_count = int(element["table"].get("rowCount", element["table"].get("rows", 0)))
                keep = int(keep_count)
                if keep < 0 or keep > row_count:
                    raise ValueError(f"table {table_id} has {row_count} rows; cannot keep {keep}")
                for row_index in range(row_count - 1, keep - 1, -1):
                    requests.append({"deleteTableRow": {"tableObjectId": object_id_map[element["objectId"]], "cellLocation": {"rowIndex": row_index, "columnIndex": 0}}})

            for root_id in sorted(hidden_roots):
                if root_id not in removed_zero_text_ids:
                    requests.append({"deleteObject": {"objectId": object_id_map[root_id]}})

            for target_id in operations.get("hidden_drawing_object_ids", []):
                match = native_target(str(target_id))
                if match is None:
                    raise ValueError(f"drawing object {target_id} missing from source slide {source_slide_id}")
                element, root, depth = match
                if root["objectId"] in hidden_roots or element["objectId"] in removed_zero_text_ids:
                    continue
                if depth:
                    raise ValueError(f"drawing object {target_id} is nested inside a group; inspect before deletion")
                requests.append({"deleteObject": {"objectId": object_id_map[element["objectId"]]}})

            candidate_slide_part = resolve_slide_part(candidate, output)
            for mask in operations.get("picture_region_masks", []):
                target_id = str(mask["picture_shape_id"])
                match = native_target(target_id)
                if match is None:
                    raise ValueError(f"picture {target_id} missing from source slide {source_slide_id}")
                element, root, _ = match
                if root["objectId"] in hidden_roots or element["objectId"] in removed_zero_text_ids:
                    continue
                image_bytes, extension, _ = picture_asset(candidate, candidate_slide_part, target_id)
                asset_path = asset_dir / f"output-{output:03d}-object-{target_id}{extension}"
                asset_path.write_bytes(image_bytes)
                path = str(asset_path.resolve())
                requests.append({"replaceImage": {"imageObjectId": object_id_map[element["objectId"]], "url": path, "imageReplaceMethod": "CENTER_CROP"}})
                image_uris.append(path)
                state_image_paths.append(path)

            # The locally repaired final Introduction page-26 state includes a
            # diagram image absent from the current state-8 WIP slide.
            if source_key == ("01-408st-introduction.key", "26") and gap["source_build_state"] == "9/9":
                if native_target("350") is not None:
                    raise ValueError("page-26 WIP anchor already contains image 350; review before adding a duplicate")
                image_bytes, extension, picture = picture_asset(candidate, candidate_slide_part, "350")
                asset_path = asset_dir / f"output-{output:03d}-object-350{extension}"
                asset_path.write_bytes(image_bytes)
                path = str(asset_path.resolve())
                xfrm = picture.find("p:spPr/a:xfrm", NS)
                off = xfrm.find("a:off", NS) if xfrm is not None else None
                ext = xfrm.find("a:ext", NS) if xfrm is not None else None
                if off is None or ext is None:
                    raise ValueError("page-26 state-9 image has no explicit transform")
                x, y, width, height = map(int, (off.get("x"), off.get("y"), ext.get("cx"), ext.get("cy")))
                page = native.get("pageSize", {})
                page_w = int(page.get("width", {}).get("magnitude", 0))
                page_h = int(page.get("height", {}).get("magnitude", 0))
                if x < 0 or y < 0 or x + width > page_w or y + height > page_h:
                    raise ValueError("page-26 state-9 image geometry is outside the native slide")
                requests.append({"createImage": {
                    "objectId": f"b1o{output:03d}_image350",
                    "url": path,
                    "elementProperties": {
                        "pageObjectId": clone_slide_id,
                        "size": {"width": {"magnitude": width, "unit": "EMU"}, "height": {"magnitude": height, "unit": "EMU"}},
                        "transform": {"scaleX": 1, "scaleY": 1, "translateX": x, "translateY": y, "unit": "EMU"},
                    },
                }})
                image_uris.append(path)
                state_image_paths.append(path)

            after = int(gap["wip_insert_after_slide"])
            before = int(gap["wip_insert_before_slide"])
            move_groups.setdefault((after, before), []).append((output, clone_slide_id, source_slide_id))
            state_records.append({
                "candidate_output_slide": output,
                "source_filename": gap["source_filename"],
                "source_pdf_page": int(gap["source_pdf_page"]),
                "source_build_state": gap["source_build_state"],
                "source_wip_slide": source_slide_id,
                "clone_slide": clone_slide_id,
                "operation_keys": sorted(operations),
                "removed_zero_text_objects": sorted(removed_zero_text_ids),
                "image_assets": state_image_paths,
            })
            element_count += len(flattened)

    for after, before in move_groups:
        if before != after + 1:
            raise ValueError(f"non-adjacent WIP insertion anchor: after {after}, before {before}")

    # Simulate Google Slides' duplicate behavior: each clone is inserted
    # immediately after its source slide. Then move one clone at a time into
    # its candidate output index. This handles anchors that contain states
    # cloned from both neighboring source slides, and never relies on ordering
    # a non-contiguous multi-slide move.
    current_order = [row["wip_slide_object_id"] for row in sorted(correspondence, key=lambda row: int(row["wip_slide_number"]))]
    for record in state_records:  # same descending-output order as duplicate requests
        source_id = record["source_wip_slide"]
        if source_id not in current_order:
            raise ValueError(f"duplicate source slide {source_id} is missing from simulated order")
        current_order.insert(current_order.index(source_id) + 1, record["clone_slide"])

    gap_clone_by_output = {record["candidate_output_slide"]: record["clone_slide"] for record in state_records}
    wip_by_candidate_output = {int(row["candidate_output_slide"]): row["wip_slide_object_id"] for row in correspondence}
    expected_order = []
    for candidate_row in candidate_rows:
        output = int(candidate_row["output_slide"])
        object_id = gap_clone_by_output.get(output, wip_by_candidate_output.get(output))
        if object_id is None:
            raise ValueError(f"candidate output {output} has no WIP or planned clone object")
        expected_order.append(object_id)
    if len(set(expected_order)) != 272:
        raise ValueError("planned final slide IDs are not unique")

    move_requests = []
    position_records = []
    for output, target_id in enumerate(expected_order, start=1):
        current_index = current_order.index(target_id)
        target_index = output - 1
        if current_index < target_index:
            raise ValueError(
                f"slide {target_id} at current index {current_index} is before target {target_index}; "
                "ascending one-slide positioning would disturb a fixed prefix"
            )
        if current_index > target_index:
            move_requests.append({"updateSlidesPosition": {"slideObjectIds": [target_id], "insertionIndex": target_index}})
            current_order.pop(current_index)
            current_order.insert(target_index, target_id)
            position_records.append({"candidate_output_slide": output, "slide_object_id": target_id, "from_index": current_index, "to_index": target_index})
    if current_order != expected_order:
        raise ValueError("simulated slide positioning did not reach candidate output order")

    # The Slides workflow requires the separate reorder mutation to name every
    # delivered slide ID exactly once. Keep the 129 real moves first, then add
    # same-index no-op requests for slides already at their final position.
    # Those no-ops preserve the sequence established above while giving the
    # live reorder batch one explicit, duplicate-free entry for every output.
    moved_slide_ids = {
        request["updateSlidesPosition"]["slideObjectIds"][0]
        for request in move_requests
    }
    no_op_requests = []
    for output, target_id in enumerate(expected_order, start=1):
        if target_id in moved_slide_ids:
            continue
        target_index = output - 1
        no_op_requests.append({
            "updateSlidesPosition": {
                "slideObjectIds": [target_id],
                "insertionIndex": target_index,
            }
        })
        position_records.append({
            "candidate_output_slide": output,
            "slide_object_id": target_id,
            "from_index": target_index,
            "to_index": target_index,
            "operation": "same_position_no_op",
        })
    position_requests = move_requests + no_op_requests
    positioned_slide_ids = [
        request["updateSlidesPosition"]["slideObjectIds"][0]
        for request in position_requests
    ]
    if len(positioned_slide_ids) != len(expected_order) or set(positioned_slide_ids) != set(expected_order):
        raise ValueError("reorder plan must list every final slide ID exactly once")

    plan = {
        "presentationId": native["presentationId"],
        "revisionId": native["revisionId"],
        "expectedSourceSlideCount": 142,
        "expectedFinalSlideCount": 272,
        "candidateRowCount": len(candidate_rows),
        "gapRowCount": len(gaps),
        "insertionAnchorCount": len(move_groups),
        "sourceElementIdsMapped": element_count,
        "operationRequestCount": len(requests),
        "positionRequestCount": len(position_requests),
        "positionMoveCount": len(move_requests),
        "positionNoopCount": len(no_op_requests),
        "positionRecords": position_records,
        "expectedFinalSlideIds": expected_order,
        "image_uris": image_uris,
        "requests": requests,
        "positionRequests": position_requests,
        "states": sorted(state_records, key=lambda row: row["candidate_output_slide"]),
    }
    args.plan.parent.mkdir(parents=True, exist_ok=True)
    args.plan.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: plan[key] for key in (
        "presentationId", "revisionId", "expectedSourceSlideCount", "expectedFinalSlideCount",
        "gapRowCount", "insertionAnchorCount", "sourceElementIdsMapped", "operationRequestCount",
        "positionRequestCount", "positionMoveCount", "positionNoopCount", "image_uris"
    )}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
